"""Race the two layouts, for writing and for reading a prompt."""
import hashlib
import json
import os
import random
import statistics as st
import subprocess
import sys

work, cores = sys.argv[1], sys.argv[2]
V = {"original": {}, "placebo": {"FAKE": "1"}, "write_first": {"WRITE_FIRST": "1"}, "write_first_ask512": {"WRITE_FIRST": "1", "ASK": "512"}}


def run(cmd, env):
    return subprocess.run(cmd, env={**os.environ, **env}, capture_output=True, text=True, check=True, stdin=subprocess.DEVNULL, timeout=300).stdout


out = {}
for m in ("Q4_K_M", "Q4_0", "Q8_0"):
    f = f"{work}/{m}.gguf"
    texts = {v: hashlib.sha256(run([work + "/b/bin/llama-completion", "-m", f, "-t", cores, "-n", "60", "--temp", "0", "--seed", "1", "-no-cnv", "-p", "The history of Lisbon begins"], V[v]).encode()).hexdigest() for v in V}
    out[m] = {"same_text": {v: texts[v] == texts["original"] for v in V}}
    for job, args, rounds in (("writing", ["-p", "0", "-n", "24"], 7), ("reading", ["-p", "256", "-n", "0"], 4)):
        R = [{v: json.loads(run([work + "/b/bin/llama-bench", "-m", f, "-t", cores, "-r", "1", "-o", "json"] + args, V[v]))[0]["avg_ts"] for v in random.sample(list(V), len(V))} for _ in range(rounds)]
        out[m][job] = {v: [round(st.median(r[v] for r in R), 1), round(100 * (st.median(r[v] / r["original"] for r in R) - 1)), f"{sum(r[v] > r['original'] for r in R)}/{rounds}"] for v in V}
print(json.dumps(out, indent=1))
print("::notice title=two-limits::" + json.dumps(out))
