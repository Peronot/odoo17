#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p logs

exec ./venv/bin/python odoo-bin \
    -c weblearns-logfile.conf \
    -d Test
