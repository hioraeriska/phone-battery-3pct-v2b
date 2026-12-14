"""Last words from a phone battery at three percent."""

import os
from pathlib import Path


def battery_line() -> str:
    opening = "Tell Jonah the 2:47 a.m. flashlight hunt for his keys"
    middle = "which were in his hand, cost us everything."
    closing = "I'm at 3%. The keys send regards."
    return f"{opening}, {middle} {closing}"


if __name__ == "__main__":
    line = battery_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
