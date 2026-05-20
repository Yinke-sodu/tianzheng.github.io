#!/usr/bin/env python3
import json
import os
import sys
import urllib.request


api_key = os.environ.get("WEREAD_API_KEY")
if not api_key:
    sys.exit("WEREAD_API_KEY is not set")

payload = {
    "api_name": "/readdata/detail",
    "mode": "annually",
    "baseTime": 1767225600,
    "skill_version": "1.0.3",
}

body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
request = urllib.request.Request(
    "https://i.weread.qq.com/api/agent/gateway",
    data=body,
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    },
    method="POST",
)

with urllib.request.urlopen(request, timeout=30) as response:
    data = response.read()

out_path = "/Users/tianzheng/Downloads/weread-2026.json"
with open(out_path, "wb") as f:
    f.write(data)

print(f"Saved {len(data)} bytes to {out_path}")
