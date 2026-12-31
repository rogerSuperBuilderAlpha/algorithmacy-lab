# Hypotheses

The expected numbers are the PyPhi 2.0 control table already published in this repository from the run at `134a8f31` (tag `v2.0.0rc4`) and reconfirmed at `799c4e67` (version `2.0.0rc5.dev78`), at `e2085e6e` (version `2.0.0rc5.dev170`), at `bfaef1f1` (version `2.0.0rc5.dev191`), at `929093f0` (version `2.0.0rc5.dev206`), at `07793e66` (version `2.0.0rc5.dev246`), at `edbc1750` (version `2.0.0rc5.dev311`), at `ce6ca31e` (version `2.0.0rc5.dev332`), at `f796ecdd` (version `2.0.0rc5.dev333`), at `a52dde98` (version `2.0.0rc5.dev334`), at `0b1f8d5f` (version `2.0.0rc5.dev335`), at `bffcf18e` (version `2.0.0rc5.dev338`), and at `4abcfc99` (version `2.0.0rc5.dev1400`). This re-run asks whether `wmayner/pyphi` `main` at `00b5adaf4f7520ea19333448cc9076f7f73bf366` (version `2.0.0rc5.dev1415+g00b5adaf4`) still returns that table under `pyphi.iit4_2023` and `pyphi.iit4_2026`.

1. The binary conjunctive triad at (1, 1, 1) and p = 0 has φ_s = 2.000000 and structure Φ = 12.000000 under `iit4_2023`.
2. The ternary conjunctive triad at (2, 2, 2) and ε = 0 has φ_s = 3.169925 under `iit4_2023`.
3. A deterministic gate has φ_s = 0 under `iit4_2026`.
4. The noise curves, the majority tie count of 4, and the ternary (1, 1, 1) values in `FINDINGS.md` match the published table at six decimals.
5. The classifier's structural verdicts on its built-in controls are unchanged when `sia().phi` is system φ under `formalism="IIT_4_0_2023"`.

A mismatch at six decimals refutes the corresponding item. Archived studies stay on `b78d0e342`. New studies use `00b5adaf`.
