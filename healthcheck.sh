#!/usr/bin/env bash
set -euo pipefail
THRESHOLD=85
FAILED=0
echo "=== Host Health Check: $(hostname) ==="
if systemctl is-active --quiet docker; then
echo "[OK] Docker service is running"
else
echo "[FAIL] Docker service is NOT running" >&2
FAILED=1
fi

DISK_USAGE=$(df / | awk 'NR==2 {print $5}' | tr -d '%')
if [ "$DISK_USAGE" -lt "$THRESHOLD" ]; then
echo "[OK] Disk usage is ${DISK_USAGE}% (threshold: ${THRESHOLD}%)"
else
echo "[FAIL] Disk usage is ${DISK_USAGE}% (>= ${THRESHOLD}%)" >&2
FAILED=1
fi

if [ "$FAILED" -ne 0 ]; then
exit 1
fi
exit 0
