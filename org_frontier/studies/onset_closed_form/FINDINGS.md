# onset_closed_form (FS-40) — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), at most 2 workers,
every PyPhi evaluation cached to disk. **Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does
not use it. Hypotheses committed first (`9390cd45`); Amendment 1 committed (`c70dc444`) after the first run and before the corrected
prediction was tested. Run 1 output: `results/run_output_attempt1.txt`; run 2 (509.8 s, same script plus the amendment section, cached PyPhi values
reused): `results/run_output.txt`, `results/results.json`.

**Pre-registered scores: H1 REFUTED, H2 REFUTED, H3 SUPPORTED, H4 SUPPORTED, H5 REFUTED (2 of 5 supported).**
**Amendment: A1 PASS (12/12, a fitted check), A2 PASS (10/10), A3 SUPPORTED (new rule (2,2,1,1,1) q2 predicted inside a fresh bisection).**

## The answer

The onset is the point where PyPhi's *specified effect state* of the whole system switches from 0…0 (S stays 0) to 10…0 (S flips to 1).
Not a closed form: it is one transcendental equation in η, solved numerically (bisection to 1e-13).

With n voters, truth table t and input noise η, from state 0…0:

- p1(η) = Σₓ t(x) · η^|x| · (1 − η)^(n − |x|)  — chance S reads a "yes" when every voter is actually 0;
- f = Σₓ t(x) / 2ⁿ — the share of 1s in the table;
- **onset η* solves  p1 · [log2(p1 / f) + 1] = (1 − p1) · [log2((1 − p1) / (1 − f)) + 1]**;
- just above η*, Φ = p1 · log2(p1 / f) (negative because p1 < f there): the S-alone cut, effect side.

The two sides are the intrinsic effect information of the two candidate next states. The "+1" is the voters: they all copy S, so in the
unconstrained (uniform-input) repertoire they are perfectly correlated and "all voters 0 next" has probability 1/2, worth 1 bit whatever n is.
Since the equation involves the table only through f, the switch happens at a fixed p1*(f): tables with the same f cross at the same p1
(1of2 and (2,1,1,1) q2, both f = 0.75: p1* = 0.65078; 2of4 and (3,2,1,1) q3, f = 0.6875: 0.61197).

## What was pre-registered, and what failed

I derived the equation with **+ n** instead of + 1 (treating the voters' unconstrained next states as independent, 2⁻ⁿ). That version put every
root 0.03–0.10 too low (H1 REFUTED, last column below). H2's 9 PyPhi term checks: 8 matched, but 1of4 at η = 0.25 failed (PyPhi specified 00000,
the + n version said 10000). H5 failed for the same reason: PyPhi was positive at the 0.01-grid points either side of the wrong predictions.
H3 held exactly: at the upper end of all 12 brackets PyPhi's Φ equals p1 · log2(p1 / f) (10 published values to 9 decimals; the two (3,2,1,1)
tables freshly computed: −0.160970245 and −0.102738905). H4 held: the 5 self-dual tables have f = 1/2, and the equation has no root below 0.5.

Every PyPhi term check had p_uncut = p1, p_cut = f, selectivity = p1 and Φ = p1 · log2(p1 / f) (within 1e-9) wherever Φ < 0.

Solving each published bracket end for the constant gave values from 0.99953 to 1.00033 (n = 2…5): it is 1. Amendment 1 records this and the
corrected equation before testing it on new rules. Its fit to the 12 brackets (A1) is therefore a consistency check, not a test.

## Predicted vs bracket

| table | n | f | corrected η* (+1) | published bracket | | pre-registered η* (+n) |
|---|---:|---:|---:|---|---|---:|
| 1of2 | 2 | 0.750000 | 0.409062235 | (0.409053, 0.409062] | inside | 0.374618470 |
| 1of3 | 3 | 0.875000 | 0.357989281 | (0.357988, 0.357998] | inside | 0.288499673 |
| 1of4 | 4 | 0.937500 | 0.320830270 | (0.320830, 0.320840] | inside | 0.231411045 |
| 2of4 | 4 | 0.687500 | 0.451808471 | (0.451807, 0.451816] | inside | 0.415408663 |
| (2,1,1) q2 | 3 | 0.625000 | 0.459929629 | (0.459922, 0.459932] | inside | 0.434342284 |
| (2,1,1,1) q2 | 4 | 0.750000 | 0.426717458 | (0.426709, 0.426719] | inside | 0.373359199 |
| (3,2,1,1) q2 | 4 | 0.812500 | 0.395245001 | (0.395244, 0.395254] | inside | 0.324210159 |
| (3,2,1,1) q3 | 4 | 0.687500 | 0.442093477 | (0.442090, 0.442100] | inside | 0.398337180 |
| 1of5 | 5 | 0.968750 | 0.291647825 | (0.291641, 0.291650] | inside | 0.192166328 |
| 2of5 | 5 | 0.812500 | 0.416772830 | (0.416768, 0.416777] | inside | 0.353264356 |
| (2,1,1,1,1) q2 | 5 | 0.843750 | 0.398633733 | (0.398633, 0.398643] | inside | 0.323999668 |
| (2,1,1,1,1) q3 | 5 | 0.625000 | 0.469249350 | (0.469248, 0.469258] | inside | 0.442235510 |

Brackets from #1460 ((3,2,1,1) tables) and #1472 (others; the six four-and-fewer-voter tables were re-bisected there and match #1460); the
containment test uses the unrounded #1472 endpoints where available.

## New rules (A3)

| rule | predicted η* | fresh PyPhi bracket (width ≤ 1e-5) | Φ at lower / upper end | verdict |
|---|---:|---|---|---|
| (2,2,1,1,1) q2 | 0.376718620 | (0.376708984, 0.376718750] | +0.008478 / −0.184431 | inside |
| (3,1,1,1,1) q2 | 0.398633733 | (0.398632813, 0.398642578] | +0.007979 / −0.173409 | inside — but see note |

Note: (3,1,1,1,1) q2 has the same truth table as (2,1,1,1,1) q2 (the heavy voter alone meets the quota in both), which I noticed only after
committing the amendment, so it is not a new test; its fresh bracket and Φ equal #1472's. **The single genuinely new test is (2,2,1,1,1) q2**, and it
passed. At both upper ends the MIP is the S-alone cut with effect φ negative and cause φ positive (0.071581, 0.050433).

## Limits

Scope: state 0…0 of low-quota tables (high-quota tables follow by duality at 1…1). One genuinely new rule tested. The equation's onset is the
specified-state switch; it assumes, as every case here showed, that at the switch the S-alone cut becomes the MIP.

Reproduce: `python -m org_frontier.studies.onset_closed_form.study --quick` (formula checks plus one PyPhi check, seconds);
`--compute --jobs 2` for everything (about 8.5 minutes on a busy box; cached).
