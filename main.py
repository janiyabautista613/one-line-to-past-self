"""One line to your past self before that trade.

Writes the single best line to /output/entry.txt (or MAKEFUN_OUTPUT_DIR
when set), per the make.fun program/v1 harness.
"""

import os

LINE = (
    "Hey — it's you, 2:47am, finger hovering over 10x long on SOL at $214 "
    "because the group chat said 'send it': don't. By sunrise you're "
    "liquidated, and the only thing that pumped was your heart rate."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
