# onset_other_states — hypotheses (fixed before any code of this study)

Date: 13 Dec 2026. Follows #1480 (onset_derivation: the input-noise onset from state 0…0), #1486 (cut_normalization_derivation) and
#1490 (cut_tie_structure). This study derives what the specified states, the intrinsic information (ii), the onset and the
weakest cut look like from other current states of the hub-and-voters network, and tests the derivation against exact PyPhi.

**What was looked at before writing this file.** The code and findings of #1480, #1486 and #1490 (their `derive.py`, `cuts.py`,
`predict.py` and `FINDINGS.md`), and one `uptime` call. No run of any kind has been made for this study: no scouting run, no
PyPhi call, and no formula evaluated by code. Everything below was derived by hand from the definitions in `derive.py`.

## Setting

Node 0 = S (the hub), nodes 1…n = voters; N = n + 1. S' = [rule on the voters as read through independent flips of probability η];
every voter' = S. For a rule with table t over n voters, P(x; η) = P(S' = 1 | voters x) = Σ_y t(y) η^d(x,y) (1−η)^(n−d(x,y)), f = share of 1s
in t. The 13 rules are those of #1480 (η* values below). For all 13, t is monotone, t(0…0) = 0 and f > 1/2.

**States.** A current state is (s0, x), s0 the hub value, x the voters. A voter' always equals S, so a state whose voters are not all
equal has no possible cause (every cause has probability 0); this study uses only states whose voters all equal one value v:
- **O** = (0, 0^n) — the control, #1480's state;
- **A** = (1, 1^n) — all ones;
- **B** = (1, 0^n) — hub 1, voters 0 (mixed);
- **C** = (0, 1^n) — hub 0, voters 1 (mixed).

## Derivation (what the code will implement)

Write G(p) = p·[log2(p/f) + 1] − (1−p)·[log2((1−p)/(1−f)) + 1] (the equation of #1480 is G(P(0^n; η)) = 0).

**Effect side.** From (s0, v^n) the next state has voters all = s0 and S' = a, with probability P_a = P(v^n; η) for a = 1 and 1 − P(v^n; η)
for a = 0. So the only effect states with positive probability are (a, s0^n), a ∈ {0, 1}. The unconstrained probability (mean over all
current states) of (a, b^n) is f/2 for a = 1 and (1−f)/2 for a = 0 whatever b is (the voters copy S, so they carry one bit).
Hence ii_e(a) = P_a·[log2(P_a / f_a) + 1] with f_1 = f, f_0 = 1−f, and the specified effect state is (a*, s0^n) with
a* = 1 iff G(P(v^n; η)) > 0. It depends on the voters' value v only, not on s0.

**Cause side.** p(s | c) = [c0 = v]·P_{s0}(y), y = the voters of c, P_1 = P, P_0 = 1 − P. So the specified cause state is
(v, y*) with y* = 1^n if s0 = 1 (maximizes P) and y* = 0^n if s0 = 0 (maximizes 1 − P), for every η in (0, 0.5). The
probability is p_c = P(1^n; η) if s0 = 1 and 1 − P(0^n; η) if s0 = 0; Z = Σ_c p(s|c) = 2^n·f (s0 = 1) or 2^n·(1−f) (s0 = 0);
p_unc(s) = Z / 2^N; ii_c = (p_c / Z)·log2(p_c / (Z / 2^N)). It depends on s0 only, not on v.

**No onset from v = 1.** P(1^n; η) ≥ f for η in (0, 0.5) (monotone rule: decreases from 1 to f), and G is increasing with G(f) = 2f − 1 > 0,
so G(P(1^n; η)) > 0 throughout: the specified effect state of A and C is (1, s0^n) at every η in (0, 0.5). **No onset exists from A or C.**
**From v = 0 (O and B) the effect side is identical,** so the onset equation is #1480's and **η*(B) = η*(O)** for each rule: below it the
effect state is (0, s0^n), above it (1, s0^n).

**Cuts.** Take cuts that sever the voter → S inputs of the voters in M (M ≠ ∅) and no S → voter connection. With the specified states
fixed, the cut probability of the specified effect state is g_e(M) = mean over x_M ∈ {0,1}^M of P_{a*}(x_M, v elsewhere), and of the specified
cause state g_c(M) = mean over y_M of P_{s0}(y_M, y* elsewhere); the voter terms are unchanged. So
φ_e(M) = p_e·log2(p_e / g_e(M)),  φ_c(M) = (p_c / Z)·log2(p_c / g_c(M)),  φ(M) = min(φ_c(M), φ_e(M)),
with p_e = P_{a*}. Two cuts carry each M: **out(M)** (each voter in M its own part, cut outward: |M|·n severed connections, |M|(n−1) of them
voter → voter) and **s(M)** (only the voter → S connections of M: |M| severed). The normalized values are φ(M)/(|M|·n) and φ(M)/|M|.
**Predicted weakest cut(s):** the cut(s) of these two families with the smallest normalized value, ties within 1e-12 of the normalized value;
predicted Φ = the largest φ among the tied cuts (PyPhi's tie rule: smallest normalized φ, then largest φ). Positive φ(M) favours out(M),
negative φ(M) favours s(M).

## Predictions

Test points: the 13 rules at η*(O) − 5e-6, η*(O) + 5e-6, 0.15, 0.25, 0.45 for the specified-state checks (H1, H2; PyPhi `system_intrinsic_information`,
all n ≤ 5); for the full PyPhi `sia` checks (H4–H8) the 8 rules with n ≤ 4 at the same 5 values of η and states A, B, C.
η*(O) values (#1480, from its FINDINGS): 1of2 0.409062235, 1of3 0.357989281, 1of4 0.320830270, 2of4 0.451808471, (2,1,1) q2 0.459929629,
(2,1,1,1) q2 0.426717458, (3,2,1,1) q2 0.395245001, (3,2,1,1) q3 0.442093477, 1of5 0.291647825, 2of5 0.416772830, (2,1,1,1,1) q2 0.398633733,
(2,1,1,1,1) q3 0.469249350, (2,2,1,1,1) q2 0.376718620; the code re-derives them from G and the test uses its own root.

- **H1 (specified states).** At every test point, PyPhi's specified cause and effect states equal the derived ones, for A, B, C: effect (a*, s0^n)
  with a* from G; cause (v, y*). In particular C's states are cause (1, 0^n) and effect (1, 0^n) at every η; A's are (1, 1^n) and (1, 1^n); B's cause is (0, 1^n)
  and its effect is (0, 1^n) below and (1, 1^n) above η*(O).
- **H2 (ii).** At every test point PyPhi's cause ii and effect ii equal the derived ii_c and ii_e within 1e-12, for A, B, C.
- **H3 (no onset from A and C; same onset from B).** (a) For all 13 rules, G(P(1^n; η)) > 0 on the grid η = 0.0005 + 0.001·k (k = 0…498): A and C have no onset.
  (b) For B, PyPhi's effect state is (0, 1^n) at η*(O) − 5e-6 and (1, 1^n) at η*(O) + 5e-6 for all 13 rules, and the derived η*(B) equals the derived η*(O) and
  #1480's published value within 1e-9.
- **H4 (sign of Φ).** For the 8 rules with n ≤ 4: PyPhi's Φ is > 0 at all test points of A and C (no sign change at η*(O)), and for B it is > 0 at η*(O) − 5e-6 and < 0
  at η*(O) + 5e-6 (and at 0.45 where 0.45 > η*(O)).
- **H5 (B above the onset).** For B at η*(O) + 5e-6 and at 0.45 where above the onset (n ≤ 4): the weakest cut is the voter → S-only cut of all voters (n severed
  connections) and Φ = p1·log2(p1 / f), p1 = P(0^n; η), the value of state O, within 1e-12 (PyPhi's cut matrix equals that cut).
- **H6 (the cut formula).** At every full-PyPhi test point (8 rules × A, B, C × 5 η), the predicted tie set of the formula above equals, as a set of cut matrices,
  the tied minimizers (within 1e-12) of the full derived list of all system partitions (22 to 1061 cuts, `cuts.py`, no PyPhi), and the predicted Φ equals that list's Φ within 1e-12.
- **H7 (PyPhi's choice).** At the same points PyPhi's `sia` cut matrix is a member of the predicted tie set and PyPhi's `sia.phi` equals the predicted Φ within 1e-12.
  (This study does not predict which member of a tie PyPhi returns.)
- **H8 (A is cause-bound).** For state A, φ_c(M) ≤ φ_e(M) for every M at all test points (because g_c = g_e, p_c = p_e and Z = 2^n f ≥ 1), so φ(M) = φ_c(M).

## Controls

- **C1.** The derived float TPM (`cuts.py`) equals `input_tpm` to 1e-15 for all 13 rules at η = 0.25 and 0.45.
- **C2.** At state O the derived closed forms (effect state, ii, cause state) equal PyPhi's at η*(O) − 5e-6, η*(O) + 5e-6 for all 13 rules, and the derived η*(O) equals #1480's
  published values within 1e-9 (this is #1480 re-run through this study's code).

## Call rules

Each hypothesis is SUPPORTED or REFUTED by its exact criterion; a failed control stops the run. A refuted hypothesis is reported as refuted with the numbers. Any
change to a criterion after this file is committed is written below as an Amendment with its reason, committed before the full run is scored.

## Amendment 1 (written after a first `--quick` run, which stopped at control C2 before any hypothesis was scored; committed before the full run)

The first quick run showed two things, both mine.
1. **Code bug (not a hypothesis change).** `eta_star` in `closed.py` bisected in the wrong direction (the same slip as #1486's H5), so its η*(O) was off by about 6e-5, the O-state control C2 failed, and the
   probes at "η* ± 5e-6" were not at η* ± 5e-6. Fixed; the full run uses the corrected root.
2. **The family of cuts in the cut formula was wrong.** The cut "s(M)" (only the voter → S connections of a proper subset M, |M| severed) is not a system partition in PyPhi's SET_UNI/BI list: a part M cut outward also
   severs M → the other voters. Only M = all voters gives n severed connections with no voter → voter ones. The right lower-count cut for a set M is **group(M)** (the voters of M as one part, cut outward: |M|·(N − |M|) severed,
   normalized value φ(M)/(|M|(N − |M|))). In the quick run this made the formula's prediction wrong, and PyPhi's cut absent from the predicted set, for state B above the onset on (2,1,1) q2 and (2,1,1,1) q2
   (PyPhi's Φ there was −0.070149 and −0.133072, the formula's −0.044296 and −0.062212).
   **Scoring:** H6 and H7 are scored as pre-registered (family out(M) and s(M)) and reported as such. The corrected family out(M) and group(M) is scored as **H6a** and **H7a**, with the same criteria; they are
   post-hoc corrections, not pre-registered predictions, and are reported as that. H1–H5 and H8 are unchanged. Nothing about the other predictions was seen in the quick run beyond what is stated here
   (the quick run printed the predicted and PyPhi values for 1of2, (2,1,1) q2 and (2,1,1,1) q2 at three probe pairs; states and Φ matched the formula everywhere except B above the onset for the last two).

A second quick run after both fixes (same 3 rules, 27 full-PyPhi points) was also seen before the full run: controls C1 and C2 passed, H1–H5 and H8 held, H6 and H7 as pre-registered failed at the 3 points of state B above the
onset (24 of 27), and H6a and H7a held at 27 of 27. The full run adds the other 5 rules with n ≤ 4, the n = 5 rules for the specified-state checks, and the 0.15 and 0.45 probes; the verdicts on those have not been seen.
