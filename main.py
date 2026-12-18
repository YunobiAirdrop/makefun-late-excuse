#!/usr/bin/env python3
"""Entry for the make.fun one-line late-excuse bounty.

Running this prints nothing; it writes the single excuse line to
``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` when unset).
The output is fixed text, so every run produces identical bytes.
"""

import os
from pathlib import Path

# Final excuse, revised from the smart-lock draft: that gag was already
# spent on an earlier late-excuse bounty, and it had no collateral damage.
# This version is one witnessed incident told straight to the boss --
# a confession (keys locked in at 8:03), countable irreversible cost
# ($85 paid, then the locksmith's own tools locked inside too), a precise
# 41-minute wait, and a two-word consequence to close. 158 characters,
# inside the bounty's 160-character cap.
EXCUSE = (
    "Sorry, Mr. Chen: I locked my keys in my car at 8:03, paid a "
    "locksmith $85 to open it, then he locked his own tools inside. "
    "We waited 41 minutes. Still locked."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
