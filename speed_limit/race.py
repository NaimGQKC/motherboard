"""Race the original against "ask early", with a placebo, and score each run against the memory limit measured beside it.

Usage: race.py <build/bin folder> <memory_limit program> <threads> <rounds> <model.gguf>...
"""
import hashlib
import json
import os
import platform
import random
import statistics as st
import subprocess
import sys

bins, limit_prog, threads, rounds, models = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5:]
VERSIONS = {"original": {}, "placebo": {"FAKE": "1"}, "ask1k": {"ASK": "1024"}, "ask4k": {"ASK": "4096"}}


def run(cmd, env):
    r = subprocess.run(cmd, env={**os.environ, **env}, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300)
    if r.returncode:
        sys.exit(f"{cmd} failed: {r.stderr[-1500:]}")
    return r.stdout


def cpu():
    try:
        if platform.system() == "Darwin":
            return run(["sysctl", "-n", "machdep.cpu.brand_string"], {}).strip()
        info = dict(l.split(":", 1) for l in run(["lscpu"], {}).splitlines() if ":" in l)
        flags = set(info.get("Flags", "").split())
        extra = [f for f in ("amx_int8", "avx512_vnni", "avx2", "i8mm", "sve") if f in flags]
        return info.get("Model name", "?").strip() + " " + "+".join(extra)
    except Exception as e:  # a missing name must not stop the race
        return f"unknown ({e})"


def limit():
    return float(run([limit_prog, threads], {}))


def speed(model, env):
    out = run([f"{bins}/llama-bench", "-m", model, "-t", threads, "-r", "1", "-o", "json", "-p", "0", "-n", "24"], env)
    return json.loads(out)[0]["avg_ts"]


def text(model, env):
    out = run([f"{bins}/llama-completion", "-m", model, "-t", threads, "-n", "48", "--temp", "0", "--seed", "1", "-no-cnv", "-p", "The history of Lisbon begins"], env)
    assert len(out) > 60, out
    return hashlib.sha256(out.encode()).hexdigest()[:10]


result = {"cpu": cpu(), "threads": threads, "rounds": rounds, "models": {}}
for model in models:
    size = os.path.getsize(model)
    got = {v: [] for v in VERSIONS}
    share = {v: [] for v in VERSIONS}
    limits = []
    for _ in range(rounds):
        before = limit()
        t = {v: speed(model, VERSIONS[v]) for v in random.sample(list(VERSIONS), len(VERSIONS))}
        now = (before + limit()) / 2
        limits.append(now)
        for v in t:
            got[v].append(t[v])
            share[v].append(100 * t[v] * size / 1e9 / now)
    result["models"][os.path.basename(model)] = {
        "limit": [round(min(limits), 1), round(st.median(limits), 1), round(max(limits), 1)],
        "same_text": len({text(model, VERSIONS[v]) for v in ("original", "ask1k", "ask4k")}) == 1,
        **{v: {"speed": round(st.median(got[v]), 2), "share": round(st.median(share[v])),
               "gain": round(100 * (st.median(a / b for a, b in zip(got[v], got["original"])) - 1)),
               "wins": sum(a > b for a, b in zip(got[v], got["original"]))} for v in VERSIONS}}
    print(json.dumps({os.path.basename(model): result["models"][os.path.basename(model)]}, indent=1), flush=True)
print("RESULT " + json.dumps(result))
if os.environ.get("GITHUB_ACTIONS"):
    print("::notice title=speed-limit::" + json.dumps(result))
