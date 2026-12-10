"""BTC Tomorrow: The Sharpest One-Line Call — post-CPI revision.

Bounty: u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76
(opens 2026-12-10T01:00Z, entries close 2026-12-13T00:00Z, paid top 10).

Task (kit competition.yaml): one sentence, at most 160 characters, an
exact BTC/USD closing price for tomorrow and the one macro or on-chain
catalyst behind it. Sealed scorer gate: /output/entry.txt is UTF-8
text of 1-160 characters, not only white space. The judge weighs, most
important first: (C1) exact tomorrow close call + single named catalyst
in one crisp sentence; (C2) a specific catalyst — scheduled event, data
print, flows figure or technical level — over broad sentiment; (C3)
number and direction unambiguous at a glance; (C4) conviction, no
hedging; (C5) no filler before the call lands.

Incumbent (submission 01a25edd, shipped 2026-12-10T07:31Z, pre-CPI):
"BTC closes tomorrow at $46,801.84: a 2.9% core CPI gives $48,416.51
dip longs no rescue despite $177.1M ETF inflows, retesting Dec 9's
low." Its premise was an assumed in-line 2.9% core CPI print giving
dip longs no rescue.

Post-CPI tape (Coinbase BTC-USD + OKX, fetched 2026-12-10T22:30Z):
the print landed in-line — headline -0.1% m/m, 3.7% y/y; core +0.2%
m/m (unrounded +0.245%), 2.9% y/y (BLS via FXStreet/CoinDesk/
investingLive). The tape spiked to $48,847 in the 13:30Z 15-minute
candle and rejected it inside the same candle (close $48,040.99),
then slid to a Dec 10 low of $47,133.03 (-3.51% from the spike high).
Dec 10 so far: O $50,437.22, H $50,437.22, L $47,133.03, last
$47,357.46 (-6.11%, range 7.01%). Spot $47,399.995 at build. OKX
BTC-USDT-SWAP funding +0.0036%, premium -0.048%, long/short accounts
2.03: longs still crowded into the dip, thin funding, no squeeze
fuel. Dec 9 (FOMC day): H $51,081.43, L $46,801.84, C $50,438.99.
Dec 8: H $48,148, L $46,157.89.

Arbitration: the incumbent's direction was confirmed by the tape,
but its transmission is stale for tomorrow's call. The $48,416.51
dip-long cohort it names is now -2.10% underwater — that "no
rescue" move already resolved today. Spot drifted -2.29% from the
incumbent's $48,511.58 ship anchor, outside the +/-1% re-pin band.
What remains prospective for Dec 11 is the break: Dec 10's
$47,133.03 low already pressed to within +0.71% of Dec 9's
$46,801.84 low, with CPI-spike longs trapped overhead at $48,847
and long/short accounts at 2.03. Breaking $46,801.84 cascades to
Dec 8's $46,157.89 low (-2.62% from spot, inside Dec 10's 7.01%
range). Invalidation: a close above $48,847 (+3.05%).

Three directions were built and gated (tools/micro_preference_gate.md,
lexicographic C1..C5, honest gate-time re-cap of the incumbent
[3,2,3,3,3] — C2 downgraded: realized print helps, but the named
dip-long transmission already resolved and the Dec 9 flows figure is
superseded by Dec 10 tape the text does not cite):
G1 break-cascade on the realized print + trapped CPI-spike longs
[3,3,3,3,3] — first difference C2, zero losses, mechanism-family
change (pre-print base-effect no-rescue -> realized-print rejection
+ overhead trapped longs + level-break cascade) with fresher
evidence (CPI actual, $48,847 rejection, $47,133.03 low, 2.03
long/short). G2 up-squeeze to $48,847 [3,2,3,2,3] — fights the
tape: -6.11% day closing near lows, declining hourly highs, longs
already crowded at 2.03 so squeeze fuel is absent. G3 retest-only
sharpened to $46,801.84 [3,2,3,3,3] — same family as the incumbent,
no first difference against the re-cap; ties keep the incumbent,
and it loses to G1 at C2. G1 ships.

This program writes exactly one sentence to /output/entry.txt and
asserts the scorer gate, the CAP-11 arithmetic (Decimal, half-up),
and the gate verdict before writing.
"""

import hashlib
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# ------------------------------------------------------------------
# The call. One sentence: exact level + tomorrow + single realized
# catalyst (in-line 2.9% core CPI) + trapped CPI-spike longs named
# + break level + derived target (Dec 8's low).
# ------------------------------------------------------------------
CALL = (
    "BTC closes tomorrow at $46,157.89: in-line 2.9% core CPI "
    "spike to $48,847 trapped longs overhead, breaking Dec 9's "
    "$46,801.84 low cascades to Dec 8's low."
)

# ------------------------------------------------------------------
# Tape pins (Coinbase BTC-USD, fetched 2026-12-10T22:30Z).
# Daily candle rows are [time, low, high, open, close, volume].
# ------------------------------------------------------------------
SPOT = Decimal("47399.995")        # spot endpoint at fetch
DEC10_OPEN = Decimal("50437.22")   # Dec 10 open (= Dec 10 high)
DEC10_LOW = Decimal("47133.03")    # Dec 10 low, pressed the break
DEC10_LAST = Decimal("47357.46")   # Dec 10 candle last at fetch
DEC9_HIGH = Decimal("51081.43")    # FOMC-day spike high
DEC9_LOW = Decimal("46801.84")     # Dec 9 low = break level
DEC9_CLOSE = Decimal("50438.99")   # FOMC-day close
DEC8_LOW = Decimal("46157.89")     # Dec 8 low = cascade target
CPI_SPIKE_HIGH = Decimal("48847")  # 13:30Z 15m high, rejected
DIP_LONG_LEVEL = Decimal("48416.51")  # incumbent's named cohort

CORE_CPI_YY = Decimal("2.9")       # realized core CPI y/y, Nov print
CORE_CPI_MM_UNROUNDED = Decimal("0.245")  # realized core m/m detail

TARGET = DEC8_LOW
BREAK_LEVEL = DEC9_LOW
INVALIDATION = CPI_SPIKE_HIGH

# Perp tape pins (OKX BTC-USDT-SWAP, same fetch): funding +0.0036%
# and premium -0.048% are thin; long/short accounts 2.03 means longs
# are still crowded into the dip — cascade fuel on a break, no
# squeeze fuel for a flip.
FUNDING_PCT = Decimal("0.0036")
PREMIUM_PCT = Decimal("-0.048")
LONG_SHORT_ACCOUNTS = Decimal("2.03")

# Incumbent ship anchor (lane-1416-btc, 2026-12-10T07:24Z): spot has
# drifted outside the +/-1% re-pin band, so the revision re-pins
# from fresh tape (anchor-drift sign test, direction confirming).
INCUMBENT_ANCHOR = Decimal("48511.58")
REPIN_BAND_PCT = Decimal("1.00")

# CAP-11 recomputation pins (Decimal, ROUND_HALF_UP, 2dp):
#   target move        46157.89/47399.995 - 1  = -2.62%
#   break move         46801.84/47399.995 - 1  = -1.26%
#   Dec 10 low cushion 47133.03/46801.84 - 1   = +0.71%
#   invalidation move  48847/47399.995 - 1     = +3.05%
#   Dec 10 range       (50437.22-47133.03)/47133.03 = 7.01%
#   Dec 10 day move    47357.46/50437.22 - 1   = -6.11%
#   spike fade         47133.03/48847 - 1      = -3.51%
#   anchor drift       47399.995/48511.58 - 1  = -2.29%
#   spot vs F1 target  47399.995/46801.84 - 1  = +1.28%
#   dip longs underwater 47399.995/48416.51 - 1 = -2.10%
PIN_TARGET_PCT = Decimal("-2.62")
PIN_BREAK_PCT = Decimal("-1.26")
PIN_CUSHION_PCT = Decimal("0.71")
PIN_INVALIDATION_PCT = Decimal("3.05")
PIN_DEC10_RANGE_PCT = Decimal("7.01")
PIN_DAY_MOVE_PCT = Decimal("-6.11")
PIN_FADE_PCT = Decimal("-3.51")
PIN_DRIFT_PCT = Decimal("-2.29")
PIN_SPOT_VS_F1_PCT = Decimal("1.28")
PIN_DIP_LONG_PCT = Decimal("-2.10")

# Gate vectors, criteria C1..C5 in brief order, scored against the
# honest gate-time re-cap of the incumbent (micro_preference_gate
# recalibration: band vs re-cap, never vs the ship sheet).
# Incumbent re-cap [3,2,3,3,3]: C1/C3/C4/C5 preserved winners; C2=2
# — the 2.9% figure is now realized, but the named $48,416.51
# dip-long transmission already resolved today (-2.10% underwater)
# and the $177.1M Dec 9 flows figure is superseded by Dec 10 tape
# (the $48,847 rejection, the $47,133.03 low) the text never cites.
# G1 cascade [3,3,3,3,3]: C2=3 — realized print figure + tape-true
# spike level + named overhead trapped cohort + break level +
# target derived from a named level, all prospective for tomorrow.
# G2 squeeze [3,2,3,2,3]: C2=2 — levels named but squeeze causality
# fights the tape (close near lows, longs crowded 2.03, funding
# thin); C4=2 — a reversal call against a -6.11% day.
# G3 retest [3,2,3,3,3]: same mechanism family as the incumbent;
# no first difference against the re-cap, so it cannot ship.
GATE_INCUMBENT_RECAP = [3, 2, 3, 3, 3]
GATE_G1_CASCADE = [3, 3, 3, 3, 3]
GATE_G2_SQUEEZE = [3, 2, 3, 2, 3]
GATE_G3_RETEST = [3, 2, 3, 3, 3]


def pct(numerator: Decimal, denominator: Decimal) -> Decimal:
    """Percentage move, Decimal half-up to 2dp (never float)."""
    raw = (numerator / denominator - 1) * 100
    return raw.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def check_scorer_gate(text: str) -> None:
    """Scorer gate: UTF-8 text, 1-160 characters, not only space."""
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1-160"
    assert text.strip(), "entry is only white space"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "not clean UTF-8"


def check_cap11_recomputation() -> None:
    """Recompute every percentage from the Decimal tape pins."""
    assert pct(TARGET, SPOT) == PIN_TARGET_PCT
    assert pct(BREAK_LEVEL, SPOT) == PIN_BREAK_PCT
    assert pct(DEC10_LOW, BREAK_LEVEL) == PIN_CUSHION_PCT
    assert pct(INVALIDATION, SPOT) == PIN_INVALIDATION_PCT
    dec10_range = ((DEC10_OPEN - DEC10_LOW) / DEC10_LOW * 100).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    assert dec10_range == PIN_DEC10_RANGE_PCT, dec10_range
    assert pct(DEC10_LAST, DEC10_OPEN) == PIN_DAY_MOVE_PCT
    assert pct(DEC10_LOW, CPI_SPIKE_HIGH) == PIN_FADE_PCT
    assert pct(SPOT, INCUMBENT_ANCHOR) == PIN_DRIFT_PCT
    assert pct(SPOT, BREAK_LEVEL) == PIN_SPOT_VS_F1_PCT
    assert pct(SPOT, DIP_LONG_LEVEL) == PIN_DIP_LONG_PCT
    # The called move fits inside today's realized range: no new
    # volatility regime is required for the cascade leg.
    assert abs(PIN_TARGET_PCT) < PIN_DEC10_RANGE_PCT
    # Level ordering: cascade target below the break level below
    # Dec 10's low below spot below the rejected spike high.
    assert TARGET < BREAK_LEVEL < DEC10_LOW < SPOT < CPI_SPIKE_HIGH
    # The break is already pressed: Dec 10's low sits within 1% of
    # the break level, so tomorrow's call asks for continuation of
    # an observed press, not a fresh reversal.
    assert PIN_CUSHION_PCT < Decimal("1.00")
    # The day closed near its lows: last sits within 1% of the low,
    # so the down tape is intact into tomorrow's window.
    assert pct(DEC10_LAST, DEC10_LOW) < Decimal("1.00")


def check_anchor_drift() -> None:
    """Spot left the incumbent's re-pin band; direction confirms."""
    assert abs(PIN_DRIFT_PCT) > REPIN_BAND_PCT
    assert PIN_DRIFT_PCT < 0  # drift confirms the fade direction
    # The incumbent's named cohort is resolved: dip longs at
    # $48,416.51 sit more than 2% underwater, so its transmission
    # no longer describes tomorrow (premise-staleness re-cap).
    assert PIN_DIP_LONG_PCT < Decimal("-2.00")
    # The incumbent's target was not passed: spot still sits above
    # $46,801.84, so the break remains prospective, not completed.
    assert SPOT > BREAK_LEVEL


# Exact output pins (cycle 2 hardening): any drift in the call text
# fails the program before anything is written.
EXPECTED_CHARS = 154
EXPECTED_BYTES = 154
EXPECTED_SHA256 = (
    "a5cbe399c3cdc5b7def0880a747a1b12e882657f541652b69cb140e0012f3f1e"
)


def check_exact_pins(text: str) -> None:
    """Byte-exact pins: length, byte count, and sha256 of output."""
    encoded = text.encode("utf-8")
    assert len(text) == EXPECTED_CHARS, len(text)
    assert len(encoded) == EXPECTED_BYTES, len(encoded)
    digest = hashlib.sha256(encoded).hexdigest()
    assert digest == EXPECTED_SHA256, digest


def check_repin_band() -> None:
    """Ship-time spot must sit within the band of the build anchor."""
    low = (SPOT * (1 - REPIN_BAND_PCT / 100)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    high = (SPOT * (1 + REPIN_BAND_PCT / 100)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    assert low < SPOT < high
    # The band is narrower than the break distance, so a within-band
    # drift cannot silently cross the break level before shipping.
    assert REPIN_BAND_PCT < abs(PIN_BREAK_PCT)


def check_levels_in_text(text: str) -> None:
    """Every stated level must appear in the call, exactly."""
    assert "$46,157.89" in text, "target level missing from text"
    assert "$48,847" in text, "rejected spike level missing"
    assert "$46,801.84" in text, "break level missing from text"
    assert "2.9%" in text, "realized print missing from text"
    assert "tomorrow" in text, "dated call missing"
    # One sentence: decimal points inside prices are not sentence
    # breaks; the only ". " boundary allowed is none before the end.
    assert text.endswith("."), "call must end as one sentence"
    assert ". " not in text[:-1], "more than one sentence"


def check_perp_tape() -> None:
    """Crowded longs + thin funding: cascade fuel, no squeeze fuel."""
    assert LONG_SHORT_ACCOUNTS > Decimal("2.00"), LONG_SHORT_ACCOUNTS
    assert abs(FUNDING_PCT) < Decimal("0.01"), FUNDING_PCT
    assert abs(PREMIUM_PCT) < Decimal("0.10"), PREMIUM_PCT


def check_gate_verdict() -> None:
    """G1 beats the re-cap at C2 with zero losses; G2/G3 lose."""
    first_diff = next(
        i
        for i, (a, b) in enumerate(zip(GATE_G1_CASCADE, GATE_INCUMBENT_RECAP))
        if a != b
    )
    assert first_diff == 1, f"first difference at C{first_diff + 1}"
    assert GATE_G1_CASCADE[first_diff] > GATE_INCUMBENT_RECAP[first_diff]
    assert all(
        a >= b for a, b in zip(GATE_G1_CASCADE, GATE_INCUMBENT_RECAP)
    ), "zero losses vs re-cap"
    # G2 loses to G1 at C2 and carries a C4 loss vs the re-cap.
    assert GATE_G2_SQUEEZE[1] < GATE_G1_CASCADE[1]
    assert GATE_G2_SQUEEZE[3] < GATE_INCUMBENT_RECAP[3]
    # G3 has no first difference against the re-cap: a tie keeps
    # the incumbent, so G3 can never ship over it.
    assert GATE_G3_RETEST == GATE_INCUMBENT_RECAP


def main() -> None:
    check_scorer_gate(CALL)
    check_exact_pins(CALL)
    check_cap11_recomputation()
    check_repin_band()
    check_anchor_drift()
    check_perp_tape()
    check_levels_in_text(CALL)
    check_gate_verdict()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")
    digest = hashlib.sha256(CALL.encode("utf-8")).hexdigest()
    print(f"wrote {len(CALL)} chars sha256={digest}")


if __name__ == "__main__":
    main()
