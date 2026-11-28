# Follow-up hypotheses (fixed before the follow-up cells were computed)

Written after the first full run of `run.py` (hypotheses commit `4f2ab137`) and before any of the cells listed below were computed.
The first run refuted H3, H4 and H8 as written (results in `results/results.json` at that point; summarised in FINDINGS). I looked at the
refuted cells and saw that the parity people-side numbers at high noise equal the conjunctive formula F(m, q), so I fitted one
repair after seeing those 32 cells; it is tested here on cells never computed.

## The repair (fitted after seeing the first run, disclosed)

For parity with people noise q, m = n − 1, a = (1 − q)^m, F(m, q) = m · a · (1 + log2(1 − q)), e = min(a, F(m, q)):

- effect φ = e;
- cause φ = system φ = 2^(2−n) · e / (a + q^m).

For m = 1 (n = 2), F(1, q) = g(q) is always below a, so the hub with one person gives g(q). The two expressions cross where
m(1 + log2(1 − q)) = 1, that is at q* = 1 − 2^(1/m − 1): 0.292893 (m = 2), 0.370039 (m = 3), 0.405396 (m = 4), 0.425651 (m = 5).

## Predictions (parity hub, people noise, all-ones state; tolerance 1e-6 absolute)

New cells: (n, q) = (3, 0.282893), (3, 0.302893), (4, 0.360039), (4, 0.380039), (5, 0.395396), (5, 0.415396), (6, 0.415651), (6, 0.435651)
(branch cells); (2, 0.23), (3, 0.23), (2, 0.26), (3, 0.26), (2, 0.40), (3, 0.40); (3, 0.373), (4, 0.373), (4, 0.409), (5, 0.409), (5, 0.429), (6, 0.429).

- **H10.** In all 20 new cells the repair holds for effect φ, cause φ and system φ.
- **H11.** In the eight branch cells the effect φ equals a below q* (the four lower rates) and equals F(m, q) above q* (the four upper rates).
- **H12 (the first person).** Adding the first person to the two-node pair raises parity system φ above a threshold: the repair gives the equation
  φ(3) = φ(2) at q = 0.242792 (solved numerically). Predicted signs of φ(3) − φ(2): negative at q = 0.23, positive at 0.26 and at 0.40 (3 checks).
- **H13 (the largest ratios).** The ratio φ(n + 1)/φ(n) is largest near the rates where the branch switches; predicted values (repair, to 1e-6):
  φ(4)/φ(3) = 0.838824 at q = 0.373, φ(5)/φ(4) = 0.722016 at 0.409, φ(6)/φ(5) = 0.664958 at 0.429. All three are below 1.

## Also fixed here

- The first run's grid left out the cells H9 needed for its sign checks (q = 0.19, 0.21, 0.24, 0.26, 0.30, 0.36); `run.py` now includes them and
  the whole grid was rerun. This is a grid omission in `run.py`, not a change to H9.
