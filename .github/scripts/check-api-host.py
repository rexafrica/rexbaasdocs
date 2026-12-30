#!/usr/bin/env python3
"""Fail if the documented API host changes without review.

Run from the repository root. Uses only the standard library so CI needs no
npm install just for this guard.
"""
import pathlib
import re
import sys

EXPECTED_SERVER = "https://api.rexmfbank.com/v1"
EXPECTED_CURL_HOST = "https://api.rexmfbank.com/v1/"

errors = []

openapi = pathlib.Path("openapi.yaml").read_text()
server_urls = re.findall(r"^\s*-\s*url:\s*(\S+)", openapi, re.MULTILINE)
if server_urls != [EXPECTED_SERVER]:
    errors.append(f"openapi.yaml servers must be [{EXPECTED_SERVER}], found {server_urls}")

for path in sorted(pathlib.Path(".").rglob("*.mdx")):
    if "node_modules" in path.parts:
        continue
    for match in re.finditer(r"curl[^\n]*?\s+(https?://[^\s'\"]+)", path.read_text()):
        url = match.group(1)
        if not url.startswith(EXPECTED_CURL_HOST):
            errors.append(f"{path}: unexpected API host in curl example: {url}")

if errors:
    print("API host check failed:")
    for error in errors:
        print(f"  - {error}")
    sys.exit(1)

print(f"API host check OK ({EXPECTED_SERVER})")
