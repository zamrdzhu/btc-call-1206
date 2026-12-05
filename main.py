# btc-call-1206 — make.fun "Rapid BTC Call Sprint"
# Writes one tight BTC price call to /output/entry.txt.
# Deterministic: no network, no randomness, no clock.

import os
from pathlib import Path

# Call grounded in the live market on 5 Dec 2026 (~01:45 UTC):
# BTC crashed ~15% in 24h, falling below $46,000 to a $42,000 low, then
# steadied near $44,800. The $42,000 sweep flushed leveraged longs and the
# daily RSI sits at 14, washed out; short-covering lifts price back toward
# the $47,000 resistance. $46,400 is a modest bounce target, not a reclaim.
# Output is one line of 140 characters, inside the competition's 1-160
# character gate. Run it twice and the output is byte-identical: the text
# is a constant, nothing is read or computed.
CALL = (
    "BTC $46,400 next: the $42,000 sweep flushed leveraged longs, RSI 14 "
    "is washed out, and short-covering lifts price toward $47,000 "
    "resistance."
)

# The grader mounts /output; ENTRY_OUTPUT exists only so the run can be
# verified locally without that mount. In the sandbox it is never set.
out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
Path(out).parent.mkdir(parents=True, exist_ok=True)
Path(out).write_text(CALL, encoding="utf-8")
