"""Run two_limits at several "ask early" distances, then see how the whole model scales with cores."""
import glob
import json
import os
import subprocess
import sys

work, cores = sys.argv[1], int(sys.argv[2])
lib = os.path.abspath(sorted(glob.glob(work + "/b/bin/libggml-cpu.*"))[0])
out = {"memory_limit": {}, "loops": {}, "model": {}}


def run(cmd, **env):
    return subprocess.run(cmd, env={**os.environ, **env}, capture_output=True, text=True, check=True, timeout=600).stdout


for t in {1, cores}:
    out["memory_limit"][t] = float(run([work + "/limit", str(t)]))
for ask in (0, 256, 512, 1024, 2048):
    for line in run([work + "/two", lib, str(cores)], ASK=str(ask)).splitlines():
        d = json.loads(line)
        out["loops"].setdefault(d["loop"], {})[ask] = [d["near_1core"], d["memory_1core"], d["memory_all"]]
for m in ("Q4_K_M", "Q4_0", "Q8_0"):
    for extra in ([], ["--repack", "0"]):
        r = json.loads(run([work + "/b/bin/llama-bench", "-m", f"{work}/{m}.gguf", "-t", ",".join(map(str, range(1, cores + 1))), "-p", "0", "-n", "16", "-r", "3", "-o", "json"] + extra))
        out["model"][m + (" plain layout" if extra else "")] = [round(x["avg_ts"], 1) for x in r]
print(json.dumps(out, indent=1))
print("::notice title=two-limits::" + json.dumps(out))
