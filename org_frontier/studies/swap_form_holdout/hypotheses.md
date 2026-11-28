# Hypotheses: fresh holdout for whole Φ = (1 − η)^n · W(0, ε) (written before any Φ was computed for these cases)

## What is being tested

`swap_state_switch` found, after seeing its results, that for party flip rate ε above reading noise η the whole Φ of the
group equals (1 − η)^n · W(0, ε), where W(0, ε) is the whole Φ with no reading noise and flip rate ε (its own run) and n is
the number of parties. It matched 27 of 27 cases and the five misses of `noise_swap`, but had no fresh holdout, no n above 5,
and was never tried on votes other than OR_n and AND_n. This study is that holdout: noise values not used before, and two
non-extreme votes. Whole Φ = largest Φ of the whole group over reachable states (IIT 4.0, PyPhi pin `b78d0e342`);
model and noise function as in `swap_state_switch` (`dummy_party_noise.noisy_tpm`).

## What I saw while choosing this design (disclosed)

I re-read `swap_state_switch/FINDINGS.md` and its backlog. I computed no Φ for any case below. Earlier grids used
η ∈ {0.025, 0.10, 0.20} and ε ∈ {0.30, 0.375, 0.425, 0.475} (OR3, OR4, AND3, AND4) and a few OR5 values (ε = 0.25, 0.30, 0.35); none of the η or ε values below was used.

## Cases (all with ε > η)

- **Set P, extreme votes.** OR3 and OR4: η ∈ {0.05, 0.15, 0.25} × ε ∈ {0.31, 0.33, 0.44} (9 each). AND3: η ∈ {0.05, 0.15} × ε ∈ {0.31, 0.44} (4).
  OR5: η ∈ {0.05, 0.15} × ε ∈ {0.31, 0.33} (4). 26 cases in all, each also needs the matching W(0, ε) run.
- **Set Q, non-extreme votes** (the backlog item; the swap law failed on these in `noise_swap`): MAJ3 (weights 1,1,1 quota 2) and
  (1,1,2) quota 2, η ∈ {0.05, 0.15} × ε ∈ {0.31, 0.44}: 8 cases.

## Predictions

- **H1 (form on extreme votes).** (1 − η)^n · W(0, ε) equals the measured whole Φ to relative 1e-9 in all 26 Set P cases (OR3 9, OR4 9, AND3 4, OR5 4). Predicted: 26 of 26.
- **H2 (mirror).** AND3 whole Φ equals OR3 whole Φ at the same (η, ε) to relative 1e-9 in all 4 shared cases. Predicted: 4 of 4.
- **H3 (quiet state decides).** The strongest state of W(η, ε) is the quiet state (every node 0 for OR_n; every node 1 for AND3) in all 26 Set P cases,
  as it was in all 27 earlier cases. Predicted: 26 of 26.
- **H4 (non-extreme votes).** On Set Q the form hits in at least 5 of the 8 cases, and in every case where it misses, the measured whole Φ is at least the form's value (relative 1e-9).
- **H5 (n = 5).** The form hits in all 4 OR5 cases specifically (a stricter subset of H1, since n = 5 was only tested at three points before).

H1 and H5 are scored as separate counts. Refuted predictions will be reported as refuted. Anything noticed in the results afterwards will be labelled post-hoc.
