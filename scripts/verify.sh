#!/usr/bin/env bash
set -euo pipefail
envfile="$HOME/.config/raspi-research-demo/demo.env"
systemctl --user is-active --quiet raspi-research-demo.service
echo "SERVICE: active"
loginctl show-user "$USER" -p Linger || true
python3 - "$envfile" "${1:-}" <<'PY'
import json, pathlib, sys, urllib.error, urllib.request
env=dict(line.split("=",1) for line in pathlib.Path(sys.argv[1]).read_text().splitlines() if "=" in line and not line.startswith("#"))
host="http://127.0.0.1:8765"
with urllib.request.urlopen(host+"/health",timeout=5) as resp:
    data=json.load(resp)
assert data.get("status")=="ok" and data.get("inference")=="cloud"
print("HEALTH: OK")
req=urllib.request.Request(host+"/v1/chat",data=b'{"question":"2+2?"}',
                           headers={"Content-Type":"application/json"}, method="POST")
try:
    urllib.request.urlopen(req,timeout=5)
except urllib.error.HTTPError as error:
    assert error.code == 401
    print("AUTH: HTTP 401 PASS")
else:
    raise RuntimeError("Unauthenticated request was accepted")
if sys.argv[2]=="--no-live":
    print("GROQ: SKIPPED (offline mode)")
elif not env.get("AI_PROVIDER_API_KEY"):
    print("GROQ: SKIPPED (API key missing)")
else:
    req.add_header("Authorization", "Bearer "+env["RESEARCH_API_TOKEN"])
    with urllib.request.urlopen(req,timeout=45) as resp:
        data=json.load(resp)
    assert data.get("answer","").strip()
    print("GROQ: PASS")
    print("MODEL:", data.get("model","unknown"))
    print("ANSWER:", data["answer"][:180])
PY
pid="$(systemctl --user show raspi-research-demo.service -p MainPID --value)"
if [[ "$pid" =~ ^[1-9][0-9]*$ ]]; then
  ps -p "$pid" -o pid=,rss=,etime=,comm= | sed 's/^/PROCESS: /'
fi
free -h | head -3
