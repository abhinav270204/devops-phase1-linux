#!/usr/bin/env python3
import json
import sys

REPORT_FILE = "scan-report.json"
BLOCKING_SEVERITIES = {"CRITICAL", "HIGH"}

with open(REPORT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Scanning report for image: {data['image']}")

blocking = [
        item for item in data["findings"]
        if item["severity"] in BLOCKING_SEVERITIES

]

if blocking:
    print(f"[FAIL] Found {len(blocking)} blocking vulnerabilities:", file=sys.stderr)
    for vuln in blocking:
        print(
            f" - {vuln['severity']}: {vuln['id']} in {vuln['pkg']} (fix: {vuln['fixed']})",
            file=sys.stderr,
        )
    sys.exit(1)

print("[OK] No CRITICAL or HIGH vulnerabilities found.")
sys.exit(0)

