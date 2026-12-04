"""Bitcoin Price Call: One Number, One Case — the entry program.

A short forecast for Bitcoin's price at 21:00 WIB (14:00 UTC) on
5 December 2026: $55,000. The call rests on live CoinGecko data
fetched 2026-12-04 13:53 UTC (21:53 CST): BTC $52,265, 24h change
-0.55%, 24h volume $97.1B, after a slide from $58,890 (Dec 3 open)
to a $50,445 low. Price is already 3.6% off the low while the 24h
change is nearly flat, so sellers are exhausted; half the slide
back is $54,668, rounded to the $55,000 level. The invalidation
is a named level ($50,445, the recent low) and the room is
quantified: the call needs just a 5.2% bounce from $52,265.

Deterministic: the same forecast on every run. Python 3.13 stdlib
only, no network, no input files.
"""

import os
from pathlib import Path

FORECAST = (
    "BTC $55,000 at 21:00 WIB (14:00 UTC) Dec 5. $52,265 now: down "
    "11.2% from $58,890, but up 3.6% off the $50,445 low on $97B "
    "volume, and the 24h change is only -0.55%. Half the slide back "
    "is $54,668, so $55,000. Wrong if $50,445 breaks."
)


def write_entry() -> Path:
    """Write the forecast to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = FORECAST.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"forecast is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("forecast must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read the file back: a partial write or encoding slip must fail loudly
    # here instead of shipping a corrupt entry to the grader.
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")
    print(f"wrote {target} ({len(text)} chars)", flush=True)
    return target


if __name__ == "__main__":
    write_entry()
