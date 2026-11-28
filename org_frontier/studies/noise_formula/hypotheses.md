# A closed formula for the unanimous-state numbers, and why the two placements pair up

Fixed before this study's computation.

## Gap

`unanimous_repertoires` (post "The two kinds of error match only going forward, and only up to 20%") found,
for OR3 at 0000 and 1-of-4 at 00000, that the coordinator-side cause φ equals the people-side effect φ,
and said so was "not a claimed law". Its `BACKLOG.md` item 1 asks for this to be written down as a
hypothesis and tested on other rules and other rates. This study does that for the whole family
"any yes among n people" (n = 2 to 6), with a formula that can be checked, not just a match between two numbers.

## Where the formula comes from (disclosed)

Before writing this file I read the stored numbers in `unanimous_repertoires/results/results.json`
(OR3 and 1-of-4, r = 0.2 and 0.4, both placements; no new run). In every one of those eight rows, the
repertoire value p equals (1 − r)^n or 1 − (1 − r)^n, the partitioned value q equals 2^(−n) or
1 − 2^(−n), and each stored φ equals p · log2(p / q) with the stored selectivity as p for the effect side.
For the people-side cause values, the stored selectivity equals (1 − r)^n / ((1 − r)^n + r^n) in all four
rows (for example 0.512/0.52 = 0.9846153846 for n = 3, r = 0.2). The formulas below were read off those
eight rows and are tested here on cases never computed: n = 2, 5 and 6, r = 0, 0.05, 0.1, 0.3 and 0.45,
and the all-yes rule.

## Setup

Same models as `placement_equality` and `unanimous_repertoires`: node S plus n parties; S commits "1 if
any (or all) of the n parties' states is 1" and every party copies S. Mediator placement: S misreads each
party independently with probability r. Party placement: each party miscopies S with probability r. The
state analysed is the unanimous default: all nodes 0 for "any yes", all nodes 1 for "all yes". PyPhi pin
`b78d0e342`, `new_big_phi.sia` on the whole system. System φ is the smaller of cause φ and effect φ. All
values are the raw numbers PyPhi returns, including negatives.

## Formulas to be tested

Let a = (1 − r)^n and F(n, r) = n · a · (1 + log2(1 − r)).

- **F1 (people-side effect).** Effect φ under party placement equals F(n, r).
- **F2 (people-side cause).** Cause φ under party placement equals [a / (a + r^n)] · n · (1 + log2(1 − r)).
- **F3 (coordinator-side cause).** Cause φ under mediator placement equals F(n, r).
- **F4 (the pairing).** From F1 and F3: mediator cause φ equals party effect φ.

## Predictions (each scored on a stated count of cells)

Grid for H1–H4: "any yes" with n = 2, 3, 4, 5 and r in {0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.45}; 28 cells per
placement. Tolerance 1e-6 absolute for every comparison.

- **H1.** F1 holds in 28 of 28 party-placement cells. As a control, at r = 0 the value is exactly n.
- **H2.** F2 holds in 28 of 28 party-placement cells.
- **H3.** F3 holds in 28 of 28 mediator-placement cells, including r = 0.4 and 0.45, where the
  minimum partition for the mediator placement is not the complete cut.
- **H4.** Mediator cause φ equals party effect φ in 28 of 28 cells (follows from H1 and H3).
- **H5 (all yes).** For the all-yes rule at 1…1 with n = 2, 3, 4 and the same r values (21 cells per
  placement), cause φ and effect φ equal the "any yes" values in the same cell to 1e-9 (bit-flip duality).
- **H6 (where the match of system φ ends).** Under mediator placement, effect φ equals F(n, r) in 12 of 12
  cells with r in {0.05, 0.1, 0.2} for n = 2, 3, 4, 5, and is strictly smaller than F(n, r) in 8 of 8
  cells with r in {0.4, 0.45}. The r = 0.3 cells (4 cells) are not predicted; they are reported as found.
- **H7 (the minimum partition).** Under mediator placement, the minimum information partition is the
  complete cut (every node alone) for r ≤ 0.2 in all 16 cells with r in {0, 0.05, 0.1, 0.2} (n = 2..5),
  and has two parts (S alone versus all parties together) in all 8 cells with r in {0.4, 0.45}.
- **H8 (coordinator-side effect, two-part cut).** In every mediator cell where the reported minimum
  partition has two parts, effect φ equals p′ · log2(p′ / q′) with p′ = 1 − (1 − r)^n and q′ = 1 − 2^(−n).
- **H9 (n = 6).** For "any yes" with six parties at r = 0.1 and r = 0.3, party placement, F1 and F2 hold
  (4 values) and mediator cause φ equals F(6, r) (2 values). If a seven-node run takes longer than
  20 minutes it is stopped and reported as not run.
- **H10 (r = 0 control).** At r = 0 both placements give system φ exactly n for n = 2..5 (matches
  `weighted_quorum` H1b "core φ = |R|").

## What would count as refutation

Any cell outside the 1e-6 tolerance counts against the hypothesis that covers it; the cell is listed in
FINDINGS. A hypothesis with even one miss is reported as refuted, with the number of cells that hold.

## Exploration disclosed

Only the eight stored rows above were read before this file was written. Nothing in this study was run before
this file was committed.
