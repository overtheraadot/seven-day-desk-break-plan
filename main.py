#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry (program/v1).

Writes one stretch-focused seven-day desk-break plan for office workers
to entry.txt. Pure Python 3 stdlib, no network, no reads outside this repo,
deterministic.
"""
import os
import sys

PLAN = """Seven-Day Desk-Break Plan - 5 min or less, no equipment. Each day ends: look far away 20s, then 3 slow breaths.

Day 1 - Neck (mid-morning): chin tucks x10, ear-to-shoulder 20s each side, neck rolls x4 each way.
Day 2 - Shoulders (before lunch): shoulder rolls x10 each way, overhead reach 20s, cross-body stretch 20s each side.
Day 3 - Upper back (mid-afternoon): seated twist 20s each side, hands clasped behind back, chest open 20s, cat-cow x8.
Day 4 - Hips (mid-morning): figure-four 30s each leg, ankle circles x10 each foot, march in place 30s.
Day 5 - Wrists & hands (before lunch): wrist circles x10 each way, fingers spread 10s, prayer stretch 20s, shake hands 10s.
Day 6 - Legs (mid-afternoon): calf raises x15, seated leg extensions x10 each leg, hamstring stretch 20s each leg.
Day 7 - Full-body reset (end of day): neck rolls x4, shoulder rolls x10, seated twist 20s each side, overhead reach 20s, shake out limbs 20s.
Sit tall, feet flat. Stop if anything hurts."""


def main():
    text = PLAN.strip()
    assert 1 <= len(text) <= 1000, f"plan must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "plan must not be only whitespace"
    for day in range(1, 8):
        assert f"Day {day} - " in text, f"missing Day {day}"
    assert len([l for l in text.splitlines() if l.startswith("Day ")]) == 7, "must have exactly one routine per day"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
