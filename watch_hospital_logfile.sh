#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p logs
touch logs/hospital_odoo.log

exec tail -n 0 -f logs/hospital_odoo.log
