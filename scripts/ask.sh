#!/usr/bin/env bash
# Run on Raspberry Pi; localhost API key remains on device.
set -euo pipefail
python3 - "$HOME/.config/raspi-research-demo/demo.env" "$@" <<'PY'
import json, pathlib, sys, urllib.request, urllib.error
env=dict(line.split("=",1) for line in pathlib.Path(sys.argv[1]).read_text().splitlines() if "=" in line)
question=" ".join(sys.argv[2:]).strip() or input("Question: ").strip()
if not question: raise SystemExit("Empty question")
payload=json.dumps({"question":question},ensure_ascii=False).encode()
request=urllib.request.Request("http://127.0.0.1:8765/v1/chat",data=payload,
 headers={"Authorization":"Bearer "+env["RESEARCH_API_TOKEN"],"Content-Type":"application/json"},method="POST")
try:
    with urllib.request.urlopen(request,timeout=45) as resp:
        print(json.load(resp).get("answer","No answer"))
except urllib.error.HTTPError as error:
    print(f"API HTTP {error.code}: check service or Groq account",file=sys.stderr)
    raise SystemExit(1)
PY
