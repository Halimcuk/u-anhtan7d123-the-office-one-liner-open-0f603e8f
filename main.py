"""Write the competition entry: one office joke to entry.txt.

Deterministic, standard library only, no network access.
The joke turns on the office fridge: a yoghurt outlives its owner.
"""

import os
import shutil
import sys

ENTRY = (
    "Someone labelled a yoghurt in the office fridge \"DO NOT TOUCH - Dave\". "
    "Dave left in 2024. The yoghurt has since outlasted three managers, "
    "a rebrand, and my will to live. HR says it now counts as headcount."
)

MIN_CHARS = 1
MAX_CHARS = 280


def resolve_output_dir():
    """Resolve the output directory, preferring MAKEFUN_OUTPUT_DIR."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        "entry length %d outside allowed range %d-%d" % (len(line), MIN_CHARS, MAX_CHARS)
    )

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
