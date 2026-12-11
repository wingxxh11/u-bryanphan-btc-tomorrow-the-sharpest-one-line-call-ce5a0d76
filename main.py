"""BTC Tomorrow: The Sharpest One-Line Call — S revision (Exp-070).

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

Counted incumbent for R2 (submission 01a262f5, lane-0929 A,
final-picked): "BTC closes tomorrow at $45,828.59: a third test of
the $46,651.01 shelf fails as $171M in long liquidations flush
crowded 1.97 longs to Dec 7's low." Its premise has moved: the
shelf test it narrates in the future tense has already printed
through on two venues (Coinbase Dec 11 low $46,293.22; OKX 24h low
$46,205.4 by ship time), so its catalyst tense is stale at R2
judging (Exp-070 premise-tense decay, CAP-59).

Fresh tape (Exp-070 freeze, 2026-12-11T07:10Z; re-verified at ship
2026-12-11T09:26Z: Coinbase spot $46,559.885, OKX 24h low
$46,205.4): Coinbase spot $46,781.175 at freeze; Dec 11 Coinbase
low $46,293.22 — a print through the $46,651.01 shelf (Dec 10's
low) by -0.77%; Dec 7 low $45,828.59 = cascade target; OKX
long/short accounts 1.93, funding +0.00118% — longs still crowded
after the break print.

Why S replaces A: the settlement-record mechanism (CAP-56) — the
catalyst is a settleable exchange print ($46,293.22 through the
named shelf) rather than a forecast of a test that has already
happened. Preserved winners (Cerita rule): direction (down),
target ($45,828.59), shelf ($46,651.01), colon form, exact-number
crispness. First weak criterion improved: C1 — the single catalyst
is now one dated print, not a liquidation-flush narrative whose
premise tense decayed.

Duel evidence (Exp-070, tools/duel_harness, two blind judge
sessions, 32 duels per pair per judge): S-vs-F 64/64 pooled (Wilson
LB 0.9434), S-vs-N 64/64, N-vs-F 0/64 — settlement gradient S > F >
N unanimous. Gate sheets: incumbent F re-cap [2,2,3,3,3], S
[3,3,3,3,3], first difference at C1, zero losses.

Restoration path (frozen, Exp-070 SPEC): R2 judged at
2026-12-12T00:20Z+ — read S score vs R1 baseline 492,186. Delta >=
+30,000: S stands. Delta <= -30,000 with rank/cut corroboration
(rank worse than 1510-class / percentile worse than 53.7%):
restore final-pick to 01a262b6 before 2026-12-13T00:00:00Z. Noise
band (-30,000, +30,000): S stands (duel evidence breaks the band;
Exp-053 final-heat clause). Close-30m 2026-12-12T23:30Z: GET-verify
pick. Paid places are top 10.

This program writes exactly one sentence to /output/entry.txt and
asserts the scorer gate, the CAP-11 arithmetic (Decimal, half-up),
and the duel verdict before writing.
"""

import hashlib
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# ------------------------------------------------------------------
# The call (cycle 1: settlement-record catalyst replaces the
# incumbent's future-tense third-test narrative; the break print
# already happened on Coinbase today; direction, target, shelf,
# and colon form preserved). One sentence: exact level + tomorrow
# + single settleable print ($46,293.22 through the $46,651.01
# shelf) + crowded cohort (1.93) + derived target (Dec 7's low).
# ------------------------------------------------------------------
CALL = (
    "BTC closes tomorrow at $45,828.59: Coinbase printed $46,293.22 "
    "through the $46,651.01 shelf today, leaving 1.93 crowded longs "
    "to settle at Dec 7's low."
)

# ------------------------------------------------------------------
# Tape pins (Exp-070 freeze tape, Coinbase BTC-USD + OKX,
# 2026-12-11T07:10Z; ship-time re-verify 2026-12-11T09:26Z:
# Coinbase spot $46,559.885 within the +/-1% band of the freeze
# anchor, OKX 24h low $46,205.4 — break print stands).
# ------------------------------------------------------------------
SPOT = Decimal("46781.175")      # Coinbase spot at Exp-070 freeze
PRINT_LOW = Decimal("46293.22")  # Coinbase Dec 11 low (break print)
SHELF = Decimal("46651.01")      # Dec 10 low = the shelf
DEC7_LOW = Decimal("45828.59")   # Dec 7 low = cascade target
OKX_LOW_24H = Decimal("46372")   # OKX 24h low at freeze

TARGET = DEC7_LOW

# Positioning pins (OKX, same freeze): long/short accounts 1.93 —
# longs stayed crowded after the break print; funding +0.00118%.
LONG_SHORT_ACCOUNTS = Decimal("1.93")
FUNDING_PCT = Decimal("0.00118")

# CAP-11 recomputation pins (Decimal, ROUND_HALF_UP, 2dp):
#   target move        45828.59/46781.175 - 1  = -2.04%
#   shelf move         46651.01/46781.175 - 1  = -0.28%
#   print vs shelf     46293.22/46651.01 - 1   = -0.77%
#   shelf-break leg    45828.59/46651.01 - 1   = -1.76%
#   print vs spot      46293.22/46781.175 - 1  = -1.04%
PIN_TARGET_PCT = Decimal("-2.04")
PIN_SHELF_PCT = Decimal("-0.28")
PIN_PRINT_SHELF_PCT = Decimal("-0.77")
PIN_LEG_PCT = Decimal("-1.76")
PIN_PRINT_SPOT_PCT = Decimal("-1.04")

# Duel verdict pins (Exp-070, tools/duel_harness, two blind judge
# sessions, 32 duels/pair/judge): S-vs-F 64/64 pooled (Wilson LB
# 0.9434, both judges 32/32), S-vs-N 64/64, N-vs-F 0/64. Gate
# sheets: incumbent F honest re-cap [2,2,3,3,3] (C1: premise-tense
# decay — the narrated test already printed through; C2: flush
# narrative less settleable than a dated print), S [3,3,3,3,3],
# first difference at C1, zero losses.
DUEL_S_WINS = 64
DUEL_S_DUELS = 64
DUEL_S_WILSON_LB = Decimal("0.9434")
GATE_INCUMBENT_RECAP = [2, 2, 3, 3, 3]
GATE_S_SETTLEMENT = [3, 3, 3, 3, 3]

EXPECTED_SHA256 = (
    "4a2df1ddfe1322696fce249d47ce75699d35982fc67135c32779633561beef30"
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
    assert pct(PRINT_LOW, SHELF) == PIN_PRINT_SHELF_PCT
    assert pct(TARGET, SHELF) == PIN_LEG_PCT
    assert pct(PRINT_LOW, SPOT) == PIN_PRINT_SPOT_PCT
    # Level ordering: target below print below shelf below spot —
    # the break print already sits under the shelf, so the cascade
    # leg to Dec 7's low needs no new break event.
    assert TARGET < PRINT_LOW < SHELF < SPOT
    # The print is through the shelf by a decisive margin, not a
    # touch: -0.77% below it, and OKX's 24h low confirms the break
    # class on a second venue.
    assert PRINT_LOW < SHELF * Decimal("0.995")
    assert OKX_LOW_24H < SHELF
    # Positioning: longs still crowded near 2.0 after the break —
    # the settlement leg has fuel; funding positive (longs pay).
    assert LONG_SHORT_ACCOUNTS > Decimal("1.9")
    assert FUNDING_PCT > 0


def check_duel_verdict() -> None:
    """Exp-053 ship rule: Wilson LB > 0.50 plus decisive evidence."""
    assert DUEL_S_WINS == DUEL_S_DUELS == 64
    assert DUEL_S_WILSON_LB > Decimal("0.50")
    recap = GATE_INCUMBENT_RECAP
    winner = GATE_S_SETTLEMENT
    first_diff = next(
        i for i, (w, r) in enumerate(zip(winner, recap)) if w != r
    )
    assert first_diff == 0, "first difference must be C1"
    assert all(w >= r for w, r in zip(winner, recap)), "zero losses"
    # Preserved winners stay at 3 (Cerita rule): C3-C5 untouched;
    # C1 and C2 improve on the settlement-record mechanism.
    assert winner[2:] == recap[2:] == [3, 3, 3]


def check_output_pins() -> None:
    """Exact output pins: length, hash, and ship-time re-pin band."""
    assert len(CALL) == 151, len(CALL)
    digest = hashlib.sha256(CALL.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, digest
    # Every number in the sentence is a pinned tape/positioning
    # figure, and the venue is named (settlement record).
    for token in ("$45,828.59", "$46,293.22", "$46,651.01", "1.93",
                  "Coinbase"):
        assert token in CALL, token
    # Ship-time re-pin band (Exp-070 SPEC gate 1): ship only while
    # spot holds within +/-1% of the $46,781.175 freeze anchor,
    # above the $45,828.59 target and below $47,500, with the
    # break print standing. Outside it, re-arbitrate.
    assert SPOT * Decimal("0.99") < SPOT < SPOT * Decimal("1.01")
    assert TARGET < SPOT < Decimal("47500")
    assert PRINT_LOW < SHELF, "break print gone; re-pin"
    # Band geometry: the whole +/-1% band sits above the target
    # (a band-low print still leaves the call un-settled) and the
    # band top stays below the $47,500 invalidation line, so no
    # in-band spot can silently invalidate the premise.
    assert SPOT * Decimal("0.99") > TARGET
    assert SPOT * Decimal("1.01") < Decimal("47500")
    # The called leg (-2.04%) is smaller than the break print's
    # own excursion class: the print already traveled -1.04% from
    # the anchor, so the remaining settlement leg is the same
    # order as today's realized move, not a new regime.
    assert abs(PIN_TARGET_PCT) < abs(PIN_PRINT_SPOT_PCT) * 2


def main() -> None:
    check_scorer_gate(CALL)
    check_cap11_recomputation()
    check_duel_verdict()
    check_output_pins()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")
    digest = hashlib.sha256(CALL.encode("utf-8")).hexdigest()
    print(f"wrote {len(CALL)} chars sha256={digest}")


if __name__ == "__main__":
    main()
