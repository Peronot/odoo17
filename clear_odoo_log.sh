#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p logs
: > logs/odoo.log
echo "Cleared logs/odoo.log"
