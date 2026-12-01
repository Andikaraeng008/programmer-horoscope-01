"""Funniest One-Line Programmer Horoscope: one forecast line."""

import os

LINE = "Scorpio: your Friday deploy will outlive your weekend, your on-call pager, and the 3 engineers who approved it from the pub."


def main():
    # Gate self-check: the sealed scorer requires 1 to 159 characters.
    if not 1 <= len(LINE) <= 159:
        raise ValueError("line is %d characters, outside the 1-159 gate" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
