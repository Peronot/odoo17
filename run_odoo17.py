import os
import re
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
ODOO_PID_FILE = LOG_DIR / "odoo-online.pid"
TUNNEL_PID_FILE = LOG_DIR / "tunnel-online.pid"
ODOO_LOG = LOG_DIR / "odoo-online.log"
TUNNEL_LOG = LOG_DIR / "tunnel-online.log"
ODOO_URL = "http://127.0.0.1:8099/web"
TUNNEL_PATTERN = re.compile(r"https://[a-z0-9-]+\.trycloudflare\.com")
ODOO_COMMAND = [
    str(ROOT / ".venv/bin/python"),
    "-u",
    "odoo-bin",
    "-c",
    "weblearns.conf",
    "--log-handler=:WARNING",
    "--log-handler=werkzeug:WARNING",
]


def is_running(pid_file):
    pid = read_pid(pid_file)
    if pid is None:
        pid_file.unlink(missing_ok=True)
        return False
    return True


def read_pid(pid_file):
    if not pid_file.exists():
        return None
    try:
        pid = int(pid_file.read_text().strip())
        os.kill(pid, 0)
        if is_zombie(pid):
            return None
    except (OSError, ValueError):
        return None
    return pid


def is_zombie(pid):
    stat_path = Path("/proc") / str(pid) / "stat"
    try:
        fields = stat_path.read_text().split()
    except OSError:
        return False
    return len(fields) > 2 and fields[2] == "Z"


def start_background(command, pid_file, log_file):
    log_file.parent.mkdir(parents=True, exist_ok=True)
    log_handle = log_file.open("ab")
    process = subprocess.Popen(
        command,
        cwd=ROOT,
        stdin=subprocess.DEVNULL,
        stdout=log_handle,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    pid_file.write_text(str(process.pid))
    return process.pid


def start_foreground(command):
    return subprocess.Popen(
        command,
        cwd=ROOT,
        stdin=None,
        stdout=None,
        stderr=None,
        start_new_session=True,
    )


def stop_background(pid_file, name):
    pid = read_pid(pid_file)
    if pid is None:
        pid_file.unlink(missing_ok=True)
        return

    print(f"Stopping {name}...")
    try:
        os.killpg(pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    except OSError:
        os.kill(pid, signal.SIGTERM)

    deadline = time.time() + 10
    while time.time() < deadline:
        if read_pid(pid_file) is None:
            pid_file.unlink(missing_ok=True)
            return
        time.sleep(0.5)

    try:
        os.killpg(pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    except OSError:
        os.kill(pid, signal.SIGKILL)
    pid_file.unlink(missing_ok=True)


def stop_services():
    stop_background(TUNNEL_PID_FILE, "online tunnel")
    stop_background(ODOO_PID_FILE, "Odoo")


def wait_for_process(process):
    try:
        return process.wait()
    except KeyboardInterrupt:
        print()
        stop_process(process, "Odoo")
        return 130


def stop_process(process, name):
    if process.poll() is not None:
        return
    print(f"Stopping {name}...")
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        return
    except OSError:
        process.terminate()

    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        except OSError:
            process.kill()
        process.wait()


def is_odoo_ready():
    request = Request(ODOO_URL, method="GET")
    try:
        with urlopen(request, timeout=10):
            return True
    except HTTPError as exc:
        return exc.code in {200, 301, 302, 303}
    except (OSError, TimeoutError, URLError):
        return False


def wait_for_odoo(timeout=300):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if not is_running(ODOO_PID_FILE):
            return False
        if is_odoo_ready():
            return True
        time.sleep(2)
    return False


def read_public_url():
    if not TUNNEL_LOG.exists():
        return None
    matches = TUNNEL_PATTERN.findall(TUNNEL_LOG.read_text(errors="ignore"))
    if not matches:
        return None
    return matches[-1]


def wait_for_public_url(timeout=45):
    deadline = time.time() + timeout
    while time.time() < deadline:
        public_url = read_public_url()
        if public_url:
            return public_url
        time.sleep(1)
    return None


def print_public_url_when_ready(timeout=45):
    public_url = wait_for_public_url(timeout=timeout)
    if public_url:
        print()
        print(f"Online: {public_url}/web")
        return
    print()
    print("Online tunnel started, but URL is not ready yet.")
    print(f"Check log: {TUNNEL_LOG}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(line_buffering=True)

    signal.signal(signal.SIGTERM, lambda *_args: raise_keyboard_interrupt())
    LOG_DIR.mkdir(exist_ok=True)
    os.chdir(ROOT)

    print("Starting Odoo 17...")
    print("Odoo logs and errors will be shown here in the Run terminal.")
    print()

    if is_running(ODOO_PID_FILE) or is_running(TUNNEL_PID_FILE):
        print("Stopping old background Odoo/tunnel processes before starting a clean run...")
        stop_services()

    if not is_running(TUNNEL_PID_FILE):
        TUNNEL_LOG.write_text("")
        start_background(
            [str(ROOT / "tools/cloudflared"), "tunnel", "--url", "http://127.0.0.1:8099"],
            TUNNEL_PID_FILE,
            TUNNEL_LOG,
        )

    print()
    print(f"Local:  {ODOO_URL}")
    print()
    print("Starting foreground Odoo process now. Press CTRL-C or PyCharm Stop to stop it.")
    print("-" * 72)

    threading.Thread(target=print_public_url_when_ready, daemon=True).start()
    process = start_foreground(ODOO_COMMAND)
    ODOO_PID_FILE.write_text(str(process.pid))
    try:
        return wait_for_process(process)
    finally:
        ODOO_PID_FILE.unlink(missing_ok=True)
        stop_background(TUNNEL_PID_FILE, "online tunnel")


def raise_keyboard_interrupt():
    raise KeyboardInterrupt


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print()
        print("Stopped.")
        stop_services()
        raise SystemExit(130)
