"""Add "ask for memory early" (software prefetch) to llama.cpp's CPU code, behind one switch.

ASK=0 or unset: same behaviour as the original. ASK=4096: ask 4096 bytes ahead.
Usage: ask_early.py <llama.cpp folder>
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "ggml/src/ggml-cpu"
HEADER = '''// added by ask_early.py
#include <stdlib.h>
#include <stddef.h>
#if defined(__GNUC__)
#pragma GCC diagnostic ignored "-Wunused-function"
#endif
static inline long ask_ahead(void) { static long v = -1; if (v < 0) { const char * e = getenv("ASK"); v = e ? atol(e) : 0; } return v; }
static inline void ask_early(const void * p, size_t n) {
    const long a = ask_ahead();
    if (a > 0) for (size_t o = 0; o < n; o += 64) __builtin_prefetch((const char *) p + a + o, 0, 3);
}
'''
LOOP = re.compile(r"^(\s*)for \((?:int|int64_t)? ?(\w*)(?: = 0)?; (\w+)(?: \+ 1)? < nb; [^)]*\) \{$")
report = {}


def functions(lines, start):
    """Yield (name, first line, last line) of top-level functions whose first line matches `start`."""
    for i, line in enumerate(lines):
        m = start.search(line)
        if m and not line.startswith((" ", "\t")):
            end = next(j for j in range(i, len(lines)) if lines[j] == "}")
            yield m[1], i, end


def patch(path, start, pointer):
    lines = path.read_text().split("\n")
    add = {}
    for name, a, b in functions(lines, start):
        body = "\n".join(lines[a:b])
        for i in range(a, b):
            m = LOOP.match(lines[i])
            if m:
                code = pointer(body, m[3], lines[i])
                if code:
                    add[i] = m[1] + "    " + code
                    report[f"{path.parent.name} {name}"] = report.get(f"{path.parent.name} {name}", 0) + 1
    out = []
    for i, line in enumerate(lines):
        out.append(line)
        if i in add:
            out.append(add[i])
    path.write_text(HEADER + "\n".join(out))


def packed(body, var, line):
    m = re.search(r"\bb_ptr\b", body) or re.search(r"\bq[456]_ptr(?=\[b\])", body)
    if not m:
        return None
    p = m[0] if f"{m[0]}++" in body else f"({m[0]} + {var})"
    return f"ask_early({p}, sizeof(*{m[0]}));"


def rows(body, var, line):
    if "++x0" in line:
        return "ask_early(x0, sizeof(*x0)); ask_early(x1, sizeof(*x1));"
    return f"ask_early(x + {var}, sizeof(*x));" if re.search(r"\* (GGML_RESTRICT )?x = ", body) else None


for arch in ("x86", "arm"):
    patch(root / f"arch/{arch}/repack.cpp", re.compile(r"void ((?:ggml_)?gemv_\w+)\("), packed)
    patch(root / f"arch/{arch}/quants.c", re.compile(r"^void (ggml_vec_dot_q(?:4_K|6_K|8_0)_q8_\w+)\("), rows)

# Intel's AMX unit has its own code: ask line by line, next to each read of model memory
p = root / "amx/mmq.cpp"
lines = p.read_text().split("\n")
a = next(i for i, l in enumerate(lines) if "struct tinygemm_kernel_vnni<block_q8_0, block_q4_0" in l)
b = next(i for i, l in enumerate(lines) if "#define LAUNCH_TINYGEMM_KERNEL_VNNI" in l)
read = re.compile(r"= _mm512_loadu_si512\((?:\(const __m512i \*\))?\(?(b_ptr \+ k \* (?:32|64)|b_qs|b_qh(?: \+ k_group \* 64)?)\)")
out = []
for i, l in enumerate(lines):
    m = read.search(l) if a <= i < b else None
    if m:
        out.append(re.match(r"\s*", l)[0] + f"ask_early({m[1]}, 1);")
        report["amx"] = report.get("amx", 0) + 1
    out.append(l)
p.write_text(HEADER + "\n".join(out))
print(report)
