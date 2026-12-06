# Spare voters: testing three after-the-fact observations on rules not yet run

Fixed before any computation for this study. Nothing here has been run or probed. The rules and cells are listed in `spec.py`.

## Gap

`threshold_hub_laws` predicted a positive φ for majority and "any yes" hubs with commit noise p and people noise q and found φ = 0 in all 94 cells. It left three observations that I made *after* seeing the misses, so they are not yet tested (its FINDINGS P1–P3; `threshold_hub_laws/BACKLOG.md` items 1–3). This study states each as a prediction on rules that study did not run.

## The observations, as predictions

Setting: k-of-m threshold hub (the hub says yes iff at least k of its m people said yes; each person copies the hub), commit noise p flips the hub's output, people noise q flips each person's copy; whole system at the all-ones state; exact IIT 4.0 φ, PyPhi pin `b78d0e342`, Cut P and Cut H as in `two_noises_conjunctive`; tolerance 1e-9 for "zero", 1e-6 for matches.

- Spare rules (k < m): (m, k) = (2,1), (6,1), (6,2), (6,3), (6,4), (6,5); p in {0.05, 0.15}, q in {0.02, 0.25}: 24 cells.
- Control rules (k = m, the "all yes" hub): (3,3), (6,6) at the same p, q: 8 cells. For these the conjunctive laws predict effect φ = min(V_P, V_H) and cause φ = min(V_P, V_H)/D (`two_noises_conjunctive`, `conjunctive_cause_law`); example predictions: (3,3) at p = 0.05, q = 0.02: effect 2.277791, cause 1.861610; (3,3) at p = 0.15, q = 0.25: effect 0.629292, cause 0.757043; (6,6) at p = 0.05, q = 0.02: effect 3.273947, cause 0.901428; (6,6) at p = 0.15, q = 0.25: effect 0.363222, cause 0.197866 (all from `spec.control_predict`).

## Predictions

- **H1 (spare voter makes whole φ zero).** In all 24 spare cells, effect φ and system φ are 0 (at most 1e-9). 24 of 24.
- **H2 (which cut).** In the 16 spare cells with 2 ≤ k ≤ 5 and m = 6, the minimum effect cut is exactly one person's outgoing links, and it is person 1's (the cut matrix has row 1 equal to ones off the diagonal and every other row zero). In the 8 cells with k = 1 (m = 2 or 6) the minimum effect cut involves the outgoing links of at least two nodes. 24 of 24.
- **H3 (cause state).** In all 32 cells the specified cause state is the hub on plus the first k people on and the rest off ([1]·(k+1) then [0]·(m − k)). 32 of 32.
- **H4 (cause φ).** Cause φ is positive (above 1e-9) in every cell with k ≥ 2 (16 spare cells and 8 control cells) and zero (at most 1e-9) in every cell with k = 1 (8). 32 of 32.
- **H5 (controls replicate).** In the 8 control cells effect φ and cause φ equal the conjunctive laws' predictions, and the cause state and effect state are all-ones. 8 of 8 for effect, 8 of 8 for cause.
- **H6 (a constant ratio, P3).** For the 4 spare rules with 2 ≤ k ≤ 5 at m = 6, the quantity is the ratio of observed cause φ to the min(V_P, V_H)/D formula of `threshold_hub_laws/laws.py`. At each p the ratio at q = 0.25 equals the ratio at q = 0.02 to within 1e-4 (relative). 8 of 8 (4 rules × 2 values of p). In the earlier study I looked at this only at p = 0.05 for 4-of-2 and 4-of-3 (and at q = 0.4 for 4-of-3 it did not hold).

## What would count as refutation

Any miss refutes a hypothesis; I report how many held per rule, and the misses. Anything worked out afterwards is post-hoc and labelled so. The m = 6 rules (seven nodes) are larger than any earlier threshold-hub run, which is deliberate: it tests whether the observations survive a size they were not seen at.

## Exploration disclosed

None for this study. The three observations come from reading the results of `threshold_hub_laws`.
