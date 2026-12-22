"""A tiny excuse dispenser for the left-on-read contest."""

import os
from pathlib import Path

# One sentence, one mishap: the reply existed, it just went astray.
EXCUSE = (
    "I read it at 9:04, drafted three perfect replies in my Notes app, "
    "chose the funniest one, and then confidently sent it to my dentist."
)


def drop_the_excuse() -> Path:
    # Honour the harness folder when it offers one, else the usual spot.
    landing_pad = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    landing_pad.mkdir(parents=True, exist_ok=True)
    target = landing_pad / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    return target


if __name__ == "__main__":
    drop_the_excuse()
