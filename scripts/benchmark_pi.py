#!/usr/bin/env python3
"""Real Pi localhost -> service -> Groq end-to-end latency benchmark.

Run on Pi. No API credentials or user question content written to results.
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import platform
import statistics
import subprocess
import time
import urllib.error
import urllib.request

PROMPTS = [
    ("arithmetic", "2+2 bằng bao nhiêu? Trả lời đúng một câu."),
    ("technical", "Giải thích MQTT cho kỹ sư IoT trong đúng 2 câu."),
    ("comparison", "So sánh HTTP và MQTT trong 3 ý ngắn."),
]

def service_properties():
    def call(*args):
        return subprocess.run(args, capture_output=True, text=True, timeout=8).stdout.strip()
    return {
        "active": call("systemctl", "--user", "is-active", "raspi-research-demo.service"),
        "enabled": call("systemctl", "--user", "is-enabled", "raspi-research-demo.service"),
        "linger": call("loginctl", "show-user", os.environ.get("USER", "dungna"), "-p", "Linger"),
        "pid": call("systemctl", "--user", "show", "raspi-research-demo.service", "-p", "MainPID", "--value"),
    }

def memory_info(pid):
    info = {}
    for line in pathlib.Path("/proc/meminfo").read_text().splitlines():
        if line.startswith(("MemTotal:", "MemAvailable:", "SwapTotal:", "SwapFree:")):
            key, val = line.split(":",1)
            info[key] = int(val.strip().split()[0])
    try:
        for line in pathlib.Path(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith(("VmRSS:", "VmHWM:")):
                key,val=line.split(":",1)
                info[key]=int(val.strip().split()[0])
    except (OSError,ValueError):
        pass
    return info

def question(token, prompt):
    req=urllib.request.Request(
        "http://127.0.0.1:8765/v1/chat",
        data=json.dumps({"question":prompt}, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"},
        method="POST")
    start=time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=45) as response:
            result=json.load(response)
            status=response.status
    except urllib.error.HTTPError as error:
        status=error.code
        result={}
    except Exception:
        status="network_error"
        result={}
    elapsed=(time.perf_counter()-start)*1000
    return {"latency_ms":round(elapsed,1),"status":status,
            "success": status==200 and bool(result.get("answer")),
            "answer_chars":len(result.get("answer",""))}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--repeats",type=int,default=3)
    parser.add_argument("--output",default="")
    args=parser.parse_args()
    if args.repeats<1 or args.repeats>10:
        parser.error("1 <= repeats <= 10")
    envfile=pathlib.Path.home()/".config/raspi-research-demo/demo.env"
    env=dict(line.split("=",1) for line in envfile.read_text().splitlines() if "=" in line)
    svc=service_properties()
    if svc["active"]!="active":raise RuntimeError("Pi service inactive")
    tests=[]
    print("BENCHMARK: Pi localhost API to Groq (full answer); no streaming/TTFT",flush=True)
    for label,prompt in PROMPTS:
        for k in range(args.repeats):
            result=question(env["RESEARCH_API_TOKEN"],prompt)
            result.update(category=label,attempt=k+1)
            tests.append(result)
            print(label,k+1,result["latency_ms"],"ms",result["status"],flush=True)
            time.sleep(0.3)
    successes=[x["latency_ms"] for x in tests if x["success"]]
    samples=sorted(successes)
    p95=samples[min(len(samples)-1, max(0, int((len(samples)*0.95+0.999999))-1))] if samples else None
    report={
        "timestamp":dt.datetime.now(dt.timezone.utc).isoformat(),
        "host":platform.node(),
        "architecture":platform.machine(),
        "python":platform.python_version(),
        "network_path":"Pi local HTTP 127.0.0.1 -> Groq external HTTPS",
        "model":env.get("AI_MODEL","openai/gpt-oss-20b"),
        "request_count":len(tests),"success_count":len(successes),
        "success_rate_pct":round(100*len(successes)/len(tests),1),
        "mean_ms":round(statistics.mean(successes),1) if successes else None,
        "median_ms":round(statistics.median(successes),1) if successes else None,
        "p95_nearest_rank_ms":p95,
        "min_ms":min(successes,default=None),"max_ms":max(successes,default=None),
        "service":svc,"memory_kib":memory_info(svc["pid"]), "samples":tests,
        "notes":"Non-streaming complete-answer timings, local client on Pi; not TTFT or Fedora SSH overhead. No wall power meter."
    }
    output=args.output or f"/tmp/pi3-benchmark-{int(time.time())}.json"
    pathlib.Path(output).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print("SUMMARY:",json.dumps({k:report[k] for k in ("request_count","success_count","mean_ms","median_ms","p95_nearest_rank_ms","min_ms","max_ms")},ensure_ascii=False),flush=True)
    print("RESULT_FILE:",output,flush=True)

if __name__=="__main__":
    main()
