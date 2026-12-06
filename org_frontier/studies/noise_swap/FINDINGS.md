# The swap law for reading noise and party flips held in 11 of 16 cases with flips above reading noise, and failed at the widest gaps

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses were committed first (`1de844b3`, `hypotheses.md`), including the
disclosed fact that I had seen three stored OR3 values suggesting the law. Law tested: W(η, ε) = (1 − min(η, ε))^n
W(max(η, ε), 0), where η is the reading noise, ε the party-side flip rate and W the whole Φ. 7 rules, 62 cases, no
exploration runs, control gate passed. Results: `results/results.json`, `results/posthoc.json`.

**Scores: H4 and H5 supported; H1, H2 and H3 refuted.**

- **H1 REFUTED (18 of 20).** OR3 and AND3 satisfy the law at 9 of 10 ordered pairs each. The miss, both rules, is
  (η, ε) = (0.15, 0.45): whole Φ 0.042148 against 0.009021 predicted (4.67 times larger).
- **H2 REFUTED (9 of 12).** OR4, AND4 and OR5 miss at (0.05, 0.35): OR4 and AND4 0.220134 against 0.007582 (29.0 times),
  OR5 0.169916 against 0.002516 (67.5 times). The other nine hit, to 1e-9 relative.
- **H3 REFUTED (11 of 16).** The swapped value W(ε, η) equals W(η, ε) at 11 of 16 pairs; the five exceptions are the
  same five (η, ε) pairs as above.
- **H4 SUPPORTED (0 of 4 symmetric).** MAJ3 and (1,1,2) q2 are not symmetric at either pair. MAJ3 at (0.05, 0.35): 0.013632
  against 0.025862 when swapped; at (0.15, 0.25): 0.032616 against 0.035648. (1,1,2) q2: 0.013143 against 0.018112, and
  0.021270 against 0.023464.
- **H5 SUPPORTED.** OR3 at (0.05, 0.35): g measured 0.408760109, formula 0.408760109 (this is one of the hits).

## Post-hoc (found after the run, from `results/posthoc.json`; not pre-registered)

- When the reading noise is the larger one (η > ε), the law held at 16 of 16 ordered pairs: whole Φ = (1 − ε)^n W(η, 0),
  the already known law. When ε > η it held at 11 of 16, with misses only at the largest gaps tried (ε − η = 0.30).
- The measured whole Φ was at least the law's value at 32 of 32 ordered pairs. Every miss is above the law, never below;
  the law behaves like a floor that another term overtakes when ε is large against η. What that term is, I do not know.
- OR3 hit at (0.05, 0.35) but OR4, AND4, OR5 missed at the same pair, and OR3 missed at (0.15, 0.45). So where the law
  fails depends on n as well as on η and ε. Only three misses' worth of data; no rule is offered.
- Non-extreme rules: the swapped value (flip rate 0.05, reading noise 0.35) is larger than the unswapped in all four cases,
  by factors 1.10 to 1.90.

## Limits

Seven rules, one flip model (symmetric party flips), noise values on a 0.05 … 0.45 grid in steps of 0.10, n ≤ 5. The failing
cases are five of the 32 ordered pairs; the law is untested between 0.05-spaced values not on this grid. The "swap law" is a description of
11 of 16 cases, not an explanation.

## Reproduce

```sh
python org_frontier/studies/noise_swap/run.py --quick   # CI, ~5 s
python org_frontier/studies/noise_swap/run.py --write   # about 5 minutes on 8 cores
python org_frontier/studies/noise_swap/posthoc.py --write
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` / `posthoc.py` or stored in `results/`. No human review is claimed.
