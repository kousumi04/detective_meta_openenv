#!/usr/bin/env bash
set -euo pipefail

trap 'echo "FAILED"' ERR

API_BASE_URL="${API_BASE_URL:-http://127.0.0.1:7860}"

status_code="$(curl -s -o /dev/null -w "%{http_code}" -X POST "${API_BASE_URL}/reset")"
[ "${status_code}" = "200" ]

docker build .
openenv validate

echo "PASSED"
