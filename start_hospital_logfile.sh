#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p logs

exec ./venv/bin/python odoo-bin \
    -c weblearns.conf \
    -d Test \
    --logfile=logs/hospital_odoo.log \
    --log-handler=odoo.addons.hospital_management:DEBUG
