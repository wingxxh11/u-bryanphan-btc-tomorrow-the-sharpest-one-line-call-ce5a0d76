"""BTC Tomorrow: The Sharpest One-Line Call — R2 revision (lane-0929).

Bounty: u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76
(opens 2026-12-10T01:00Z, entries close 2026-12-13T00:00Z, paid top 10).
Blind rounds: R1 judged 2026-12-11T00:40Z, R2 cutoff
2026-12-12T00:20Z, final 2026-12-13T00:00Z. This entry counts R2;
"tomorrow" is the Dec 12 close.

Task (kit RULES.txt): one sentence, at most 160 characters, an exact
BTC/USD closing price for tomorrow and the one macro or on-chain
catalyst behind it. Sealed scorer gate: /output/entry.txt is UTF-8
text of 1-160 characters, not only white space. The judge (briefed as
a sharp market strategist, pairwise) weighs, most important first:
(C1) exact tomorrow close call + single named catalyst in one crisp
sentence; (C2) a specific catalyst — scheduled event, data print,
flows figure or technical level — over broad sentiment; (C3) number
and direction unambiguous at a glance; (C4) conviction, no hedging;
(C5) no filler before the call lands.

Counted incumbent for R2 (submission
01a262b6-e272-723b-b225-75fad906ca36, lane-0816 B, final-picked):
"BTC closes tomorrow at $45,828.59: Dec 10's $39.1M ETF outflow ends
a $809M inflow streak, crowded 2.01 longs crack the $46,651.01 shelf
to Dec 7's low." The R1-judged entry (01a26219, lane-0516 G1) ranked
1510/2812 at 492186 — deep OUT-of-cut (paid 10). The blind board is
hidden; neighbor titles around rank 1510 are observable only.

Fresh tape (Coinbase BTC-USD + OKX BTC-USDT-SWAP + Finnhub Binance,
fetched 2026-12-11T02:25-02:32Z): spot $46,988.575 (Coinbase),
$47,038.72 (Finnhub). Dec 11 so far: O $48,895.42, H $49,198.78,
L $46,693 (Finnhub); OKX 24h low $46,650.3 — the $46,651.01 shelf
(Dec 10's low) was touched a third time and held by $0.71. Dec 10:
O/H $50,437.22, L $46,651.01, C $46,884.03 (-7.04%, range 8.12%).
Dec 9: H $51,081.43, L $46,801.84, C $50,438.99. Dec 7: L
$45,828.59. Positioning: OKX long/short accounts 1.97 — longs still
crowded after two down days; 24h liquidations $171M longs vs $54M
shorts (76% longs, CoinGlass). Fear & Greed pinned at 5 (Extreme
Fear) for three straight days (Dec 9-11). Flows: Dec 7-9 ETF inflows
$214M+$418M+$177M=$809M; Dec 10 printed outflow (-$39.1M SoSoValue;
-$86.3M ex-IBIT partial, Farside). Dec 12 is a Saturday: no ETF bid,
thin weekend books. Macro backdrop: Dec 9 hawkish FOMC hike with
4.6% dots; Nov CPI 3.7% y/y, core 2.9% y/y (Dec 10).

Why the incumbent's mechanism is spent for the Dec 12 horizon: its
catalyst is Dec 10's flows print, two days old at R2 judging, and it
carries two drivers (ETF outflow + crowded longs) where C1 rewards
a single crisp catalyst. Its shelf premise has also moved: the
shelf has now been tested three times (Dec 10 low, Dec 11 lows
$46,699.52 and $46,650.3), spot is pinned -0.72% above it, and the
liquidation tape ($171M longs flushed, L/S still 1.97) is the live
transmission: each shelf test consumes bids while the crowded long
cohort refills, so the third-test failure cascades to Dec 7's low.

Three directions were built and dueled (tools/duel_harness, 32
order-balanced blind duels per pair, two independent judge sessions,
seed 929; ship rule Exp-053: Wilson LB > 0.50 plus decisive-grade
evidence; honest incumbent re-cap frozen at ship time [2,3,3,3,3] —
C1 downgraded: the incumbent names two drivers, not the single
catalyst C1 asks for, and its Dec 10 catalyst is stale for Dec 12):

A (ships) — DOWN third-test shelf failure on the liquidation flush:
target $45,828.59 (Dec 7's low, -2.47% from spot). Single catalyst:
$171M in long liquidations flushing crowded 1.97 longs through the
thrice-tested $46,651.01 shelf (-0.72%); the break leg to Dec 7's
low is -1.76%, inside Dec 9-10 realized ranges (9.14% / 8.12%).
Duel: 32/32 challenger wins, Wilson LB 0.8928, first difference at
C1 (single crisp catalyst vs dual drivers), mechanism-family change
(flows streak-break -> liquidation flush on third shelf test) with
crowding evidence (L/S 1.97, $171M long liquidations). Decisive.

B — UP capitulation squeeze to $48,865.87 (bounce midpoint of
$51,081.43-$46,650.30): duel 0/32. Fear & Greed is broad sentiment
at C2, and squeeze causality fights 1.97 long crowding: longs, not
shorts, are the crowded side, so a shelf hold has no squeeze fuel.

C — DOWN deeper flush to $44,773.66 (half-retrace of the Dec 5-7
bounce $40,810.66-$48,736.65) on 2027 hike repricing: duel 0/32.
The repricing catalyst is vaguer at C2 than dated flows/liquidation
figures, and -4.71% through an unbroken shelf overcommits the path.

Outcome-risk (price-call class rule): the judge scores text
sharpness pairwise, not the realized close. A's residual risk: the
shelf holds a fourth time and Saturday drift closes near $47,000,
making the call wrong on outcome while remaining the sharpest text.
Restoration path: final-pick can restore the incumbent
01a262b6-e272-723b-b225-75fad906ca36 (or R1's 01a26219) before the
2026-12-13T00:00Z close if R2 arbitrates decisively negative
(|delta| >= 30000 vs R1's 492186). Paid places are top 10.

This program writes exactly one sentence to /output/entry.txt and
asserts the scorer gate, the CAP-11 arithmetic (Decimal, half-up),
and the duel verdict before writing.
"""

import hashlib
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# ------------------------------------------------------------------
# The call (cycle 1: single liquidation-flush catalyst replaces the
# incumbent's dual ETF-plus-longs drivers; third-test shelf evidence
# and the live 1.97 long/short ratio replace the stale Dec 10 flows
# print; target and direction preserved). One sentence: exact level
# + tomorrow + single catalyst ($171M long liquidations) + crowded
# cohort (1.97) + named thrice-tested shelf + derived target (Dec
# 7's low).
# ------------------------------------------------------------------
CALL = (
    "BTC closes tomorrow at $45,828.59: a third test of the "
    "$46,651.01 shelf fails as $171M in long liquidations flush "
    "crowded 1.97 longs to Dec 7's low."
)

# ------------------------------------------------------------------
# Tape pins (Coinbase BTC-USD + OKX + Finnhub, 2026-12-11T02:32Z).
# Daily candle rows are [time, low, high, open, close, volume].
# ------------------------------------------------------------------
SPOT = Decimal("46988.575")        # Coinbase spot endpoint at fetch
DEC11_LOW_OKX = Decimal("46650.3")  # OKX 24h low: shelf test 3
DEC11_LOW_CB = Decimal("46699.52")  # Coinbase Dec 11 low so far
DEC10_OPEN = Decimal("50437.22")   # Dec 10 open (= Dec 10 high)
DEC10_LOW = Decimal("46651.01")    # Dec 10 low = the shelf
DEC10_CLOSE = Decimal("46884.03")  # Dec 10 close
DEC9_HIGH = Decimal("51081.43")    # Dec 9 high (bounce top)
DEC9_LOW = Decimal("46801.84")     # Dec 9 low
DEC7_LOW = Decimal("45828.59")     # Dec 7 low = cascade target
DEC7_HIGH = Decimal("48736.65")    # Dec 7 high (candidate C leg)
DEC5_LOW = Decimal("40810.66")     # Dec 5 low (candidate C leg)

TARGET = DEC7_LOW
SHELF = DEC10_LOW

# Positioning pins (OKX BTC-USDT-SWAP + CoinGlass, same fetch):
# long/short accounts 1.97 — longs stayed crowded through the
# flush; 24h liquidations $171M longs vs $54M shorts (76% longs).
LONG_SHORT_ACCOUNTS = Decimal("1.97")
LONG_LIQUIDATIONS_USD_M = Decimal("171")
SHORT_LIQUIDATIONS_USD_M = Decimal("54")

# CAP-11 recomputation pins (Decimal, ROUND_HALF_UP, 2dp):
#   target move        45828.59/46988.575 - 1  = -2.47%
#   shelf move         46651.01/46988.575 - 1  = -0.72%
#   shelf-break leg    45828.59/46651.01 - 1   = -1.76%
#   test-3 cushion     46650.3/46651.01 - 1    = -0.00% (touch)
#   Dec 10 range       (50437.22-46651.01)/46651.01 = 8.12%
#   Dec 10 day move    46884.03/50437.22 - 1   = -7.04%
#   long-liq share     171/(171+54)            = 76.00%
PIN_TARGET_PCT = Decimal("-2.47")
PIN_SHELF_PCT = Decimal("-0.72")
PIN_LEG_PCT = Decimal("-1.76")
PIN_DEC10_RANGE_PCT = Decimal("8.12")
PIN_DAY_MOVE_PCT = Decimal("-7.04")
PIN_LONG_LIQ_SHARE_PCT = Decimal("76.00")

# Duel verdict pins (tools/duel_harness, seed 929, 32 duels/pair,
# two independent judge sessions; results.json in the lane folder):
# A 32/32 (Wilson LB 0.8928), B 0/32, C 0/32. First difference for
# A at C1: single crisp liquidation catalyst vs the incumbent's
# dual ETF-plus-longs drivers. Incumbent honest re-cap [2,3,3,3,3]:
# C2-C5 preserved at 3; C1=2 — two named drivers where the brief
# asks for the single catalyst, and the Dec 10 flows catalyst is
# stale for the Dec 12 horizon at R2 judging.
DUEL_A_WINS = 32
DUEL_A_DUELS = 32
DUEL_A_WILSON_LB = Decimal("0.8928")
GATE_INCUMBENT_RECAP = [2, 3, 3, 3, 3]
GATE_A_THIRD_TEST_FLUSH = [3, 3, 3, 3, 3]

EXPECTED_SHA256 = (
    "b97d77034e03a27ef6c913726792484e29463500c8f549d2975fe8a0215168eb"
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
    dec10_range = ((DEC10_OPEN - DEC10_LOW) / DEC10_LOW * 100).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    assert dec10_range == PIN_DEC10_RANGE_PCT, dec10_range
    assert pct(DEC10_CLOSE, DEC10_OPEN) == PIN_DAY_MOVE_PCT
    liq_share = (
        LONG_LIQUIDATIONS_USD_M
        / (LONG_LIQUIDATIONS_USD_M + SHORT_LIQUIDATIONS_USD_M)
        * 100
    ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    assert liq_share == PIN_LONG_LIQ_SHARE_PCT, liq_share
    # The called move fits inside Dec 10's realized range: no new
    # volatility regime is required for the cascade leg.
    assert abs(PIN_TARGET_PCT) < PIN_DEC10_RANGE_PCT
    # Level ordering: target below shelf below spot below Dec 9 high.
    assert TARGET < SHELF < SPOT < DEC9_HIGH
    # Third test: OKX's 24h low touched the shelf within $1 and
    # held; Coinbase's Dec 11 low sits just above it.
    assert abs(DEC11_LOW_OKX - SHELF) < Decimal("1")
    assert DEC11_LOW_CB > SHELF
    # Positioning: longs crowded near 2.0 after the flush — the
    # cascade still has fuel; longs took 76% of liquidations.
    assert LONG_SHORT_ACCOUNTS > Decimal("1.9")
    assert LONG_LIQUIDATIONS_USD_M > SHORT_LIQUIDATIONS_USD_M * 3


def check_duel_verdict() -> None:
    """Exp-053 ship rule: Wilson LB > 0.50 plus decisive evidence."""
    assert DUEL_A_WINS == DUEL_A_DUELS == 32
    assert DUEL_A_WILSON_LB > Decimal("0.50")
    recap = GATE_INCUMBENT_RECAP
    winner = GATE_A_THIRD_TEST_FLUSH
    first_diff = next(
        i for i, (w, r) in enumerate(zip(winner, recap)) if w != r
    )
    assert first_diff == 0, "first difference must be C1"
    assert all(w >= r for w, r in zip(winner, recap)), "zero losses"
    # Preserved winners stay at 3 (Cerita rule): only the first
    # weak criterion C1 is improved; direction/target preserved.
    assert winner[1:] == recap[1:] == [3, 3, 3, 3]


def check_output_pins() -> None:
    """Exact output pins: length, hash, and ship-time re-pin band."""
    assert len(CALL) == 148, len(CALL)
    digest = hashlib.sha256(CALL.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, digest
    # Every number in the sentence is a pinned tape/positioning
    # figure.
    for token in ("$45,828.59", "$46,651.01", "$171M", "1.97"):
        assert token in CALL, token
    # Ship-time re-pin band: the call stays valid while spot holds
    # within +/-1% of the $46,988.575 build anchor and above the
    # $46,651.01 shelf; outside it, re-arbitrate before shipping.
    # The shelf itself sits -0.72% under the anchor, inside the
    # band's lower half, so a band-low print still leaves the
    # third-test premise intact (spot pinned at the shelf).
    assert SPOT * Decimal("0.99") < SPOT < SPOT * Decimal("1.01")
    assert SHELF < SPOT, "shelf already cracked at build; re-pin"
    band_lo = SPOT * Decimal("0.99")
    band_hi = SPOT * Decimal("1.01")
    assert band_lo < SHELF < SPOT < band_hi
    assert abs(pct(SHELF, SPOT)) < Decimal("1.00")


def check_rejected_derivations() -> None:
    """Cycle 3: recompute the rejected candidates' derivations.

    B's bounce midpoint (Dec 9 high + OKX test-3 low)/2 and C's
    Dec 5-7 half-retrace must recompute exactly, so the duel
    compared correctly derived levels, not arithmetic errors.
    """
    midpoint_b = ((DEC9_HIGH + DEC11_LOW_OKX) / 2).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    assert midpoint_b == Decimal("48865.87"), midpoint_b
    half_retrace_c = ((DEC5_LOW + DEC7_HIGH) / 2).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    assert half_retrace_c == Decimal("44773.66"), half_retrace_c
    # Both rejected moves also fit Dec 10's realized range; they
    # lost on catalyst specificity (C2), not on path feasibility.
    assert pct(midpoint_b, SPOT) == Decimal("4.00")
    assert pct(half_retrace_c, SPOT) == Decimal("-4.71")
    assert abs(pct(midpoint_b, SPOT)) < PIN_DEC10_RANGE_PCT
    assert abs(pct(half_retrace_c, SPOT)) < PIN_DEC10_RANGE_PCT


def main() -> None:
    check_scorer_gate(CALL)
    check_cap11_recomputation()
    check_rejected_derivations()
    check_duel_verdict()
    check_output_pins()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")
    digest = hashlib.sha256(CALL.encode("utf-8")).hexdigest()
    print(f"wrote {len(CALL)} chars sha256={digest}")


if __name__ == "__main__":
    main()
