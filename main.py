# One-line programmer horoscope: a single forecast, written to the entry file.
import os
from pathlib import Path

FORECAST = "Aries: the stars say the pager will wake you at 4 a.m. for a service you never heard of, owned by a team that no longer exists."


def emit():
    chars = len(FORECAST)
    if chars < 1 or chars > 159:
        raise SystemExit("forecast is %d chars, gate is 1-159" % chars)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORECAST, encoding="utf-8")


emit()
