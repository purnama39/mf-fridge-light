#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. - entry for @arif-hen on make.fun.

The fridge light speaks: 160 characters or fewer, a concrete leftover,
the excuse made at the door. Writes $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, stdlib-only, no network.
"""
import os

LINE = (
    "3 a.m., the last two spoonfuls of chicken biryani, and you told "
    "yourself it was 'just getting water.' I'm the light. I saw the spoon. "
    "And I'm telling the butter."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert len(LINE) <= 160, "line exceeds 160 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
