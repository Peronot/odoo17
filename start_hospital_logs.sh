#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
exec ./venv/bin/python odoo-bin \
    -c weblearns.conf \
    -d Test \
    --log-handler=odoo.addons.hospital_management:DEBUG
