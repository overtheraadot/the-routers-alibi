#!/usr/bin/env python3
"""The Router's Alibi — one funny line from a WiFi router.

Writes the router's excuse to entry.txt in $MAKEFUN_OUTPUT_DIR if set,
else /output if it exists, else ./out.
Pure Python 3 standard library, deterministic, no network, no reads
outside this repository.
"""

import os

# The joke: the microwave — a real 2.4 GHz interferer — sabotages the
# router mid-call, and the burrito, unlike the call, stays connected.
ENTRY = (
    "Sorry \u2014 the microwave reheated your burrito and nuked my signal "
    "in the same spin. I dropped the call; the burrito stayed connected."
)


def output_path():
    """Resolve the output directory per the competition contract."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("out", "entry.txt")


def main():
    line = ENTRY
    assert isinstance(line, str)
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
