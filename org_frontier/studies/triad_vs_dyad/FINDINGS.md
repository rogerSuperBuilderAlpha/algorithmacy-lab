# Findings: triad versus dyad (control C1 failed; stopped as written)

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit 463659db62b5633bd3ca44cc5029a0f96d7fe7c0. All numbers are from `results/results.json`.

## The control that failed
- **C1 (stand-alone dyad closed form phi = (1-p)(1-q) log2(2(1-max(p,q))) against PyPhi, tolerance 1e-6, 35 of 35 required): 34 of 35.** The one miss is (p = 0.02, q = 0.02): PyPhi 1.864815699, formula 0.932407850; the PyPhi value is exactly twice the formula. At the other 34 cells the difference is under 1e-6.
- Pre-registered consequence: the m = 1 extension is not established, the triad/dyad comparison from the laws is void, and no result post is written. This is what I did. There is no post for this study.
- Exact reason for the miss at (0.02, 0.02): not diagnosed. It is a candidate for the follow-up (BACKLOG item 1).

## Reported only as description (these ran after the control failed; not tests of the laws)
| Item | Observed |
|---|---|
| C2 triad closed form (m = 2) matches PyPhi | 35 of 35 (1e-6) |
| C2 tetrad closed form (m = 3) matches PyPhi | 35 of 35 (1e-6) |
| H4 reported family for triad and tetrad matches | 35 of 35 each |
| H1 people-only pair has phi 0 | 35 of 35 |
| H1 in-context dyad equals the stand-alone dyad (1e-9) | **0 of 35** (29 cells differ by more than 0.001) |
| H1 in-context triad of the tetrad equals the stand-alone triad (1e-9) | 13 of 35 |
| H2 triad above best pair, signs as predicted from the stand-alone dyad | 33 of 35 (misses: (0.25, 0.30) and (0.35, 0.02)) |
| H3 tetrad above the in-context triad, as predicted from the stand-alone triad | 18 of 35 |

- Counted directly from the rows: PyPhi's triad is above its best in-context pair in 34 of 35 cells (not at (0.25, 0.30), where an in-context pair scores 0.4757 against the triad's 0.3568), and above the stand-alone dyad in 33 of 35 (not at (0.02, 0.02) or (0.35, 0.02)). The tetrad is above the stand-alone triad in 14 cells, exactly the predicted ones, and above the in-context triad in 31 cells. These are observations; the laws did not predict them correctly for the in-context pairs, so they cannot be called a law-based answer.
- The H1 failures are the finding: a pair cut out of a bigger hub with the other nodes held as background is not the same system as a stand-alone pair, so "the best pair cut from the triad" is not the stand-alone dyad that the laws describe.
- Post-hoc and exploratory (looked at after the run, on this grid, not a test): the in-context hub's cause-side transition probability given the person on, in PyPhi's conditioned cause table, is p + (1-2p)/(1+2p) rather than 1-p (checked at six (p, q) pairs; independent of q). The in-context effect table equals the stand-alone one. If this holds, the cause side of an in-context pair is weaker than the stand-alone one, which fits the observed gaps between in-context and stand-alone pairs being larger at higher p (at q = 0.02: 0.024 at p = 0.08, 0.057 at p = 0.14, 0.097 at p = 0.25, 0.085 at p = 0.35, and 0.0007 at p = 0.02, q = 0.06; not monotone). A fresh-grid pre-registered test is the next study.

## Disclosure
- Before pre-registering I ran `run.py --quick` on two cells. I misread its output (it printed the in-context pair) and wrote in hypotheses.md that the stand-alone dyad mismatched; the erratum in hypotheses.md corrects this. The control still failed on the full grid, for a different cell and a different reason.
- The `--quick` output was changed after the full run to print the stand-alone comparison (a display change only).
