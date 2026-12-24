"""ARM: let WRITE_FIRST=1 pick the weight layout with the faster writing loop, instead of the one with faster prompt reading."""
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "ggml/src/ggml-cpu/repack.cpp"
s = p.read_text()
a = s.index("if (cur->type == GGML_TYPE_Q4_0) {")
old = "ggml_cpu_has_neon() && ggml_cpu_has_matmul_int8()"
n = s[a:].count(old)
assert n >= 3, n
s = s[:a] + s[a:].replace(old, old + ' && !getenv("WRITE_FIRST")')
p.write_text("#include <cstdlib>\n" + s)
print(n, "choices patched")
