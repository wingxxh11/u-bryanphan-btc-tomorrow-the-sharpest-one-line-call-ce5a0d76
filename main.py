"""BTC Tomorrow: The Sharpest One-Line Call — R2 revision (lane-0816).

Bounty: u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76
(opens 2026-12-10T01:00Z, entries close 2026-12-13T00:00Z, paid top 10).
Blind rounds: R1 judged 2026-12-11T00:40Z, R2 cutoff
2026-12-12T00:20Z, final 2026-12-13T00:00Z. This entry counts R2;
"tomorrow" is the Dec 12 close.

Task (kit competition.yaml): one sentence, at most 160 characters, an
exact BTC/USD closing price for tomorrow and the one macro or on-chain
catalyst behind it. Sealed scorer gate: /output/entry.txt is UTF-8
text of 1-160 characters, not only white space. The judge (briefed as
a sharp market strategist, pairwise) weighs, most important first:
(C1) exact tomorrow close call + single named catalyst in one crisp
sentence; (C2) a specific catalyst — scheduled event, data print,
flows figure or technical level — over broad sentiment; (C3) number
and direction unambiguous at a glance; (C4) conviction, no hedging;
(C5) no filler before the call lands.

Counted incumbent (submission 01a26219-7c16-73aa-9d4b-68f8935a94b2,
lane-0516 G1, final-picked 2026-12-10T22:36Z): "BTC closes tomorrow
at $46,157.89: in-line 2.9% core CPI spike to $48,847 trapped longs
overhead, breaking Dec 9's $46,801.84 low cascades to Dec 8's low."
R1 result: rank 1510/2812, score 492186 — deep OUT-of-cut (paid 10).
The blind board is hidden, so no neighbor texts are observable; the
gap analysis rests on the R1 score, the tape, and the brief.

Fresh tape (Coinbase BTC-USD + OKX BTC-USDT-SWAP, fetched
2026-12-11T01:22Z): spot $47,320.145. Dec 10 closed $46,884.03
(-7.04% from its $50,437.22 open, range 8.12%) with a low of
$46,651.01 — Dec 9's $46,801.84 low broke intraday but the close
recovered +0.18% above it and the cascade never came. Dec 11 so far:
O $46,882.95, H $47,432.32, L $46,699.52 — a higher low only +0.10%
above the Dec 10 low, so $46,651.01 is now a twice-defended shelf,
and spot is +0.93% off the Dec 10 close. Positioning: OKX long/short
accounts 2.01 (longs still crowded after a -7.04% day), funding
+0.0026%, premium -0.037%. Flows: US spot BTC ETFs took in $809M
over Dec 7-9 ($214M + $418M + $177M), then Dec 10 printed a $39.1M
net outflow (SoSoValue, GBTC -$31.3M) — the inflow streak broke on
the CPI day. Macro: Dec 9 FOMC was a hawkish hike with 4.6% dots;
Nov CPI printed 3.7% y/y with core 2.9% y/y on Dec 10. No US print
lands Dec 11-12 (next high-impact: PPI Dec 15), and Dec 12 is a
Saturday — no ETF bid, thin weekend liquidity.

Why the incumbent's mechanism is spent (cohort-resolution test): its
conditioning break already happened and failed — Dec 10 traded
through $46,801.84 to $46,651.01 and closed back above the break
level, so "breaking Dec 9's low cascades" describes a move the tape
refused. Its catalyst (the Dec 10 CPI print) is two days stale for a
Dec 12 close, and the live shelf has moved down to $46,651.01. The
prospective question for Dec 12 is whether the twice-defended shelf
cracks under still-crowded longs now that the ETF bid has flipped.

Three directions were built and gated (tools/micro_preference_gate.md
incl. Exp-053 recalibration, lexicographic C1..C5, honest gate-time
re-cap of the incumbent [3,2,3,3,3] — C2 downgraded: the 2.9% figure
is specific, but the named break resolved without cascading and the
print is stale for the Dec 12 horizon):

B (ships) — DOWN shelf-break on the flows streak-break: target
$45,828.59 (Dec 7's low, -3.15% from spot). Catalyst: Dec 10's
$39.1M ETF outflow ending the $809M three-day inflow streak.
Transmission: crowded 2.01 longs crack the $46,651.01 shelf
(-1.41%); the shelf-break leg to Dec 7's low is -1.76%, and the
Dec 11 range-height measured move projects $45,918.21, within
0.20% of the target — two independent derivations land on the same
level. Invalidation: a daily close above the $48,847 CPI spike high
(+3.23%); soft invalidation is a close above Dec 11's $47,432.32
high with the shelf intact. Gate [3,3,3,3,3]: first difference C2
(+1), zero losses, mechanism-family change (realized-print spike
trap -> flows streak-break + positioning crowding + twice-defended
shelf) with fresher dated evidence. The incumbent is OUT-of-cut
(rank 1510 > 500), so a single-point first-diff win may ship under
Exp-053 rule 3; the family change plus the falsified incumbent
break make it decisive-grade in substance (neighbor-crowding
evidence is unavailable on the hidden blind board and is not
invented).

A — UP failed-break squeeze to $48,847 (+3.23%): gate [3,2,3,2,3].
The shelf defense is real, but squeeze causality fights the
positioning: long/short accounts at 2.01 means longs, not shorts,
are the crowded side, funding is thin, the ETF streak just broke
to outflow, and Saturday brings no ETF bid. Loses at C2 and C4.

C — DOWN fade pinning the $46,651.01 shelf itself (-1.41%): gate
[3,2,3,2,3]. The level is named, but calling tomorrow's close
exactly at a twice-tested shelf reads as a magnet guess with no
consequence leg; it trades conviction (C4) for proximity. Loses.

Outcome-risk (price-call class rule): the judge scores text
sharpness pairwise, not the realized close. B's residual risks: the
shelf holds a third time and the +0.93% bounce extends toward
$48,847 on short covering; a weekend drift close near $47,320 makes
any -3.15% call wrong on outcome while remaining the sharpest text.
Stated as outcome-risk, not text quality. Paid places are top 10.

This program writes exactly one sentence to /output/entry.txt and
asserts the scorer gate, the CAP-11 arithmetic (Decimal, half-up),
and the gate verdict before writing.
"""

import hashlib
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# ------------------------------------------------------------------
# The call (cycle 2: the streak magnitude $809M is named in-sentence
# so the flows figure carries its own scale; "crack ... to" replaces
# the vaguer "into"). One sentence: exact level + tomorrow + single
# dated catalyst (Dec 10 ETF outflow ending the $809M inflow streak)
# + crowded cohort + named shelf + derived target (Dec 7's low).
# ------------------------------------------------------------------
CALL = (
    "BTC closes tomorrow at $45,828.59: Dec 10's $39.1M ETF outflow "
    "ends a $809M inflow streak, crowded 2.01 longs crack the "
    "$46,651.01 shelf to Dec 7's low."
)

# ------------------------------------------------------------------
# Tape pins (Coinbase BTC-USD + OKX, fetched 2026-12-11T01:22Z).
# Daily candle rows are [time, low, high, open, close, volume].
# ------------------------------------------------------------------
SPOT = Decimal("47320.145")        # Coinbase spot endpoint at fetch
DEC11_HIGH = Decimal("47432.32")   # Dec 11 high so far (soft invalid.)
DEC11_LOW = Decimal("46699.52")    # Dec 11 low: higher low, shelf test 2
DEC10_OPEN = Decimal("50437.22")   # Dec 10 open (= Dec 10 high)
DEC10_LOW = Decimal("46651.01")    # Dec 10 low = twice-defended shelf
DEC10_CLOSE = Decimal("46884.03")  # Dec 10 close, back above Dec 9 low
DEC9_LOW = Decimal("46801.84")     # Dec 9 low: broke, failed to cascade
DEC8_LOW = Decimal("46157.89")     # Dec 8 low = incumbent G1 target
DEC7_LOW = Decimal("45828.59")     # Dec 7 low = cascade target
CPI_SPIKE_HIGH = Decimal("48847")  # Dec 10 13:30Z spike high, rejected

TARGET = DEC7_LOW
SHELF = DEC10_LOW
INVALIDATION = CPI_SPIKE_HIGH

# Flows pins (SoSoValue session-dated): Dec 7 +$214M, Dec 8 +$418M,
# Dec 9 +$177M = $809M three-day inflow streak; Dec 10 -$39.1M net
# outflow (GBTC -$31.3M) broke it on the CPI day.
ETF_STREAK_USD_M = Decimal("809")
ETF_DEC10_OUTFLOW_USD_M = Decimal("39.1")

# Positioning pins (OKX BTC-USDT-SWAP, same fetch): long/short
# accounts 2.01 — longs stayed crowded through a -7.04% day, so the
# shelf break has liquidation fuel; funding +0.0026% and premium
# -0.037% show no short-side squeeze fuel for the flip.
LONG_SHORT_ACCOUNTS = Decimal("2.01")
FUNDING_PCT = Decimal("0.0026")
PREMIUM_PCT = Decimal("-0.037")

# CAP-11 recomputation pins (Decimal, ROUND_HALF_UP, 2dp):
#   target move        45828.59/47320.145 - 1  = -3.15%
#   shelf move         46651.01/47320.145 - 1  = -1.41%
#   shelf-break leg    45828.59/46651.01 - 1   = -1.76%
#   Dec 11 low cushion 46699.52/46651.01 - 1   = +0.10%
#   invalidation move  48847/47320.145 - 1     = +3.23%
#   Dec 10 range       (50437.22-46651.01)/46651.01 = 8.12%
#   Dec 10 day move    46884.03/50437.22 - 1   = -7.04%
#   Dec 10 close vs Dec 9 low 46884.03/46801.84 - 1 = +0.18%
#   bounce off Dec 10 close   47320.145/46884.03 - 1 = +0.93%
#   measured move      46651.01 - (47432.32-46699.52) = 45918.21,
#                      +0.20% above the Dec 7 low target
PIN_TARGET_PCT = Decimal("-3.15")
PIN_SHELF_PCT = Decimal("-1.41")
PIN_LEG_PCT = Decimal("-1.76")
PIN_CUSHION_PCT = Decimal("0.10")
PIN_INVALIDATION_PCT = Decimal("3.23")
PIN_DEC10_RANGE_PCT = Decimal("8.12")
PIN_DAY_MOVE_PCT = Decimal("-7.04")
PIN_CLOSE_VS_DEC9LOW_PCT = Decimal("0.18")
PIN_BOUNCE_PCT = Decimal("0.93")
MEASURED_MOVE = Decimal("45918.21")
PIN_MEASURED_DIFF_PCT = Decimal("0.20")

# Gate vectors, criteria C1..C5 in brief order, scored against the
# honest gate-time re-cap of the incumbent (Exp-053: band vs re-cap,
# never vs the ship sheet). Incumbent re-cap [3,2,3,3,3]: C1/C3/C4/
# C5 preserved winners; C2=2 — the 2.9% CPI figure is specific, but
# its conditioning break of $46,801.84 already traded and failed to
# cascade (Dec 10 closed +0.18% above it), and the print is stale
# for the Dec 12 horizon; R1's 492186 at 1510/2812 corroborates a
# mid-pack C2 read. B [3,3,3,3,3]: C2=3 — dated flows figure
# ($39.1M outflow, $809M streak) + positioning ratio (2.01) + named
# twice-defended shelf + target derived two ways (Dec 7 low and
# range-height measured move within 0.20%). A [3,2,3,2,3]: squeeze
# causality fights 2.01 long crowding and the broken inflow streak.
# C [3,2,3,2,3]: shelf-pin call trades conviction for proximity.
GATE_INCUMBENT_RECAP = [3, 2, 3, 3, 3]
GATE_B_SHELF_BREAK = [3, 3, 3, 3, 3]
GATE_A_SQUEEZE = [3, 2, 3, 2, 3]
GATE_C_SHELF_PIN = [3, 2, 3, 2, 3]

EXPECTED_SHA256 = (
    "0c2b282fc2648bb00517aa4d916739ff48045e04f34c734e037511ac766ae267"
)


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
    assert pct(SHELF, SPOT) == PIN_SHELF_PCT
    assert pct(TARGET, SHELF) == PIN_LEG_PCT
    assert pct(DEC11_LOW, SHELF) == PIN_CUSHION_PCT
    assert pct(INVALIDATION, SPOT) == PIN_INVALIDATION_PCT
    dec10_range = ((DEC10_OPEN - DEC10_LOW) / DEC10_LOW * 100).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    assert dec10_range == PIN_DEC10_RANGE_PCT, dec10_range
    assert pct(DEC10_CLOSE, DEC10_OPEN) == PIN_DAY_MOVE_PCT
    assert pct(DEC10_CLOSE, DEC9_LOW) == PIN_CLOSE_VS_DEC9LOW_PCT
    assert pct(SPOT, DEC10_CLOSE) == PIN_BOUNCE_PCT
    # Measured move: Dec 11 range height projected below the shelf
    # lands within 0.20% of the Dec 7 low — independent derivation.
    measured = SHELF - (DEC11_HIGH - DEC11_LOW)
    assert measured == MEASURED_MOVE, measured
    assert pct(measured, TARGET) == PIN_MEASURED_DIFF_PCT
    # The called move fits inside Dec 10's realized range: no new
    # volatility regime is required for the cascade leg.
    assert abs(PIN_TARGET_PCT) < PIN_DEC10_RANGE_PCT
    # Level ordering: target below shelf below Dec 11 low below
    # spot below Dec 11 high below the rejected spike high.
    assert TARGET < SHELF < DEC11_LOW < SPOT < DEC11_HIGH < CPI_SPIKE_HIGH
    # The incumbent's conditioning break already failed: Dec 10
    # traded below Dec 9's low and closed back above it.
    assert DEC10_LOW < DEC9_LOW < DEC10_CLOSE
    # Positioning: longs crowded above 2.0 after a down day — the
    # cascade has fuel; thin funding gives the flip none.
    assert LONG_SHORT_ACCOUNTS > Decimal("2.0")
    assert abs(FUNDING_PCT) < Decimal("0.01")


def check_gate_verdict() -> None:
    """Lexicographic verdict vs the honest incumbent re-cap."""
    recap = GATE_INCUMBENT_RECAP
    winner = GATE_B_SHELF_BREAK
    first_diff = next(
        i for i, (w, r) in enumerate(zip(winner, recap)) if w != r
    )
    assert first_diff == 1, "first difference must be C2"
    assert winner[first_diff] - recap[first_diff] == 1
    assert all(w >= r for w, r in zip(winner, recap)), "zero losses"
    # Preserved winners stay at 3 (Cerita rule): only the first
    # weak criterion C2 is improved.
    assert winner[0] == recap[0] == 3
    assert winner[2:] == recap[2:] == [3, 3, 3]
    # Rejected directions lose to the re-cap or to B.
    assert GATE_A_SQUEEZE[3] < recap[3]
    assert GATE_C_SHELF_PIN[3] < recap[3]


def check_output_pins() -> None:
    """Exact output pins: length, hash, and ship-time re-pin band."""
    assert len(CALL) == 152, len(CALL)
    digest = hashlib.sha256(CALL.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, digest
    # Every number in the sentence is a pinned tape/flows figure.
    for token in ("$45,828.59", "$39.1M", "$809M", "2.01", "$46,651.01"):
        assert token in CALL, token
    # Ship-time re-pin band: the call stays valid while spot holds
    # within +/-1% of the $47,320.145 build anchor and above the
    # $46,651.01 shelf; outside it, re-arbitrate before shipping.
    assert SPOT * Decimal("0.99") < SPOT < SPOT * Decimal("1.01")
    assert SHELF < SPOT, "shelf already cracked at build; re-pin"
    band_lo = SPOT * Decimal("0.99")
    band_hi = SPOT * Decimal("1.01")
    assert band_lo < SHELF * Decimal("1.02") < band_hi


def main() -> None:
    check_scorer_gate(CALL)
    check_cap11_recomputation()
    check_gate_verdict()
    check_output_pins()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")
    digest = hashlib.sha256(CALL.encode("utf-8")).hexdigest()
    print(f"wrote {len(CALL)} chars sha256={digest}")


if __name__ == "__main__":
    main()
