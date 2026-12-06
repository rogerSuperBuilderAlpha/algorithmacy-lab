# Why quota (3,2) gives exactly the same Φ as (3,1)

Fixed before this study's computation (Nov 28, 2026).

## Gap

`other_quota_pairs` found, after the run, that "and"/"or" readers with quota pair (3,2) give exactly the whole Φ of (3,1) in all 8 cells, and that (1,3) equals (1,2) in
the "and" cells and for "or" at e = 0.0 and 0.1 but not at 0.5 and 0.9. Its backlog items 1 and 2 ask why.

## What I saw before writing this (disclosure)

In the stored `other_quota_pairs` results, in every cell where (3,1) and (3,2) have any state with φ above 1e-9, all such states have L = 0, and their φ values are
equal to 1e-12 between the two quotas. Per-state φ values elsewhere (negative ones) differ. I have not computed any cut-level number except one smoke test of the `--quick` code before committing: for "or" e = 0.1, state 10000, both quotas give full-group φ 0.005782 and the picked cut does not cut L → S. That cell is therefore not blind for H1.

## Idea (to be tested)

At a state with L = 0 the mediator S reads its quota from the table for L = 0, which is the same (3) in both pairs. The other quota (q_t, used when L = 1) enters only
when a cut replaces L by a coin, i.e. when the cut includes the connection L → S. So: if the cut PyPhi picks does not cut L → S, the quota q_t cannot matter, and the whole Φ
is equal. When it does cut L → S (as in "or" at e = 0.5 and 0.9 for (1,2) versus (1,3)), the two quotas can differ.

## Model

Exactly the `noisy_readers` model (`noisy_readers.run.learner_tpm`, r = 0.1), nodes S, P1, P2, P3, L = 0..4. For each cell I take the state with the largest full-group φ in the stored
`other_quota_pairs` results (cells with no positive state are skipped and counted as equal). For that state I run PyPhi's `sia` and evaluate every partition with
`evaluate_partition`. "Cuts L → S" means entry [4][0] of the partition's cut matrix is 1.

Controls (a gate; the run stops as written otherwise): `sia` full-group φ at the chosen state reproduces the stored value (to 1e-9) for every cell.

## Outcomes (threshold 1e-12 for equality unless stated)

Cells: pairs (3,1)/(3,2) and (1,2)/(1,3); readers "and" and "or"; e = 0.0, 0.1, 0.5, 0.9. Cells with whole Φ above 1e-9 are called positive.

- H1: in every positive (3,1)/(3,2) cell, the cut PyPhi picks does not cut L → S, for both quotas, and it is the same cut for both quotas.
- H2: in every positive (3,1)/(3,2) cell, all partitions that do not cut L → S have the same φ in the two quotas.
- H3: in every positive (3,1)/(3,2) cell, at least one partition that cuts L → S has a different φ in the two quotas (so the equality is not because the quotas are irrelevant).
- H4: in the positive (1,2)/(1,3) cells where the whole Φ is equal (all positive cells at e = 0.0 and 0.1, and "and" at 0.9), the picked cut does not cut L → S for either quota; in "or" at e = 0.5 and 0.9, where it differs, at least one of the two picked cuts cuts L → S.
- H5: in every positive cell of both pairs, all partitions that do not cut L → S have equal φ across the two quotas.

The result is scored as stated; a refuted outcome is reported as refuted. Post-hoc findings are labelled.
