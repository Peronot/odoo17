#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p logs
: > logs/hospital_odoo.log
echo "Cleared logs/hospital_odoo.log"
