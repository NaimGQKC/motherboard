# The speed-limit hunt

To write each word, an AI model reads all of its weights from memory. So for one answer at a time, top speed is roughly memory speed divided by model size.

This test asks how close ordinary machines get to that limit with llama.cpp, and whether asking for memory a little earlier closes the gap.

- `ask_early.py` adds the "ask early" lines to llama.cpp, behind one switch (`ASK`, bytes ahead; off by default).
- `memory_limit.c` measures how fast the machine can read memory.
- `race.py` races original, placebo and two "ask early" settings in random order. It measures the limit beside every round and checks that the text comes out identical.

The workflow runs it on GitHub's AMD or Intel, ARM and Mac machines. These are shared, so read results as rough.
