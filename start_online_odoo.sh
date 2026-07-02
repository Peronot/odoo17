#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
LOG_DIR="$ROOT/logs"
ODOO_PID_FILE="$LOG_DIR/odoo-online.pid"
TUNNEL_PID_FILE="$LOG_DIR/tunnel-online.pid"
ODOO_LOG="$LOG_DIR/odoo-online.log"
TUNNEL_LOG="$LOG_DIR/tunnel-online.log"
ODOO_URL="http://127.0.0.1:8099/web"

mkdir -p "$LOG_DIR"

is_running() {
    local pid_file="$1"
    [[ -f "$pid_file" ]] && kill -0 "$(cat "$pid_file")" 2>/dev/null
}

if ! is_running "$ODOO_PID_FILE"; then
    cd "$ROOT"
    setsid nohup .venv/bin/python odoo-bin -c weblearns.conf --log-handler=:INFO >"$ODOO_LOG" 2>&1 </dev/null &
    echo "$!" >"$ODOO_PID_FILE"
fi

for _ in {1..30}; do
    if curl -fsS -o /dev/null -I "$ODOO_URL" 2>/dev/null; then
        break
    fi
    sleep 1
done

if ! curl -fsS -o /dev/null -I "$ODOO_URL"; then
    echo "Odoo did not start. Check $ODOO_LOG"
    exit 1
fi

if ! is_running "$TUNNEL_PID_FILE"; then
    : >"$TUNNEL_LOG"
    setsid nohup "$ROOT/tools/cloudflared" tunnel --url http://127.0.0.1:8099 >"$TUNNEL_LOG" 2>&1 </dev/null &
    echo "$!" >"$TUNNEL_PID_FILE"
fi

for _ in {1..30}; do
    public_url="$(grep -Eo 'https://[a-z0-9-]+\.trycloudflare\.com' "$TUNNEL_LOG" | tail -1 || true)"
    if [[ -n "${public_url:-}" ]]; then
        echo "Local:  http://127.0.0.1:8099/web"
        echo "Online: $public_url/web"
        exit 0
    fi
    sleep 1
done

echo "Tunnel started, but URL was not ready yet. Check $TUNNEL_LOG"
exit 1
