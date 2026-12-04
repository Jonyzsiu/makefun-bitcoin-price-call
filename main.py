"""Bitcoin price call: one number, one case.

Prints a single 272-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026. Standard library only, no
network access, no clock reads: the output is fully deterministic.
"""

FORECAST = (
    "BTC/USD $54,800 at 21:00 WIB (14:00 UTC) on 5 Dec 2026. "
    "After the $59,338-to-$50,730 flush, buyers defended $50,700 "
    "and the bounce is holding above $52,000; expect a measured "
    "rebound that stalls just under the $55,500 resistance. "
    "Risk: a second leg down if $50,700 breaks."
)

assert 1 <= len(FORECAST) <= 280, "forecast must fit the 280-character gate"

print(FORECAST)
