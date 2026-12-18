# When Automated Gatekeepers Run a Data Commons, Peer Federation Alone Cannot Bring Back the Human Steward

*Experiment date: 2026-12-18 · Study: [`studies/algorithmic_open_data_commons_governance_n5/`](../../studies/algorithmic_open_data_commons_governance_n5/)*

Many open-data platforms are moving toward automated privacy and access gatekeepers: APIs that enforce differential-privacy budgets, screen researcher queries, and log telemetry automatically. A natural governance question follows: if we add peer-to-peer federation among data contributors on top of an automated gatekeeper, do contributors and human stewards remain part of the system's causal core—or does the automated gatekeeper–researcher loop still capture it?

To test this formally, we built a 5-node exact Integrated Information Theory (IIT 4.0) model of an algorithmic data commons: two symmetric Data Contributors (`C1`, `C2`), a Human Steward (`S`), an Automated Access/Privacy Gatekeeper (`A`), and a Downstream Researcher (`R`). We swept gatekeeper centralization (`g ∈ [0, 1]`) against contributor peer-federation (`f ∈ [0, 1]`) across three coordination rules (`AND`, `XOR`, `MAJ`) and five noise levels, running **87 networks** and **24,384 exact `pyphi.new_big_phi.sia()` calls** (PyPhi pinned commit `b78d0e342`).

## What Happened

1. **Centralized gatekeeping without federation (`g = 1, f = 0`) shuts out the entire commons (H1 supported).** Across all three coordination rules, the automated gatekeeper–researcher dyad `{A, R}` uniquely won **100%** of positive-`Φ` states. Both contributors and the human steward had **0.0%** inclusion in the maximal complex, and 5-node whole-system integration `Φ_5` was identically **0.0 bits**.
2. **Adding full peer federation (`g = 1, f = 1`) leaves the human steward excluded—and fails contributors under majority rule (H2 refuted).** We predicted that full peer federation would keep human steward `S` excluded (since `S` acts only as an audit sink without outgoing governance leverage) while restoring contributors `C1, C2` to at least 50% inclusion across all rules. Steward `S` did stay at **0.0%** across all three rules. Contributors recovered under `XOR` (**100%**) and `AND` (**70.8%**), **but under `MAJ` (majority voting), contributors reached only 38.5%** while `{A, R}` still uniquely won **61.5%** of positive states.
3. **Whole-system 5-node integration `Φ_5` exists only in the hybrid interior (H3, H4, H5 supported).** On both governance boundaries (`g = 0` and `g = 1`), `Φ_5 = 0.0` bits. Five-node integration peaked strictly in the hybrid zone (`0 < g < 1, f > 0`): `XOR` peaked at `0.043899` bits (`(g=0.5, f=1.0)`), `AND` at `0.018858` bits (`(0.5, 1.0)`), and `MAJ` at `0.002402` bits (`(0.75, 0.5)`). Mean `Φ_5` ordered strictly `XOR (0.012524) > AND (0.006396) > MAJ (0.000550)` bits and decayed monotonically to `0.0` at `eps = 0.50`. Yet even at the peak, the full 5-node commons uniquely won only **6.3%** of positive states under `XOR` and **0.0%** under `AND` and `MAJ`.

## What We Found in PyPhi 4.0 Along the Way (H6 Supported)

Auditing pinned PyPhi `b78d0e342` during the `n = 5` run reproduced **6 of 7** probed upstream issues (logged with exact `file:line` and minimal reproducers in `results/pyphi_audit.json`):
- Defaulting to `cm=None` caused a **45.62× slowdown** on a single `n = 5` state (`25` dense edges vs `5` minimal edges).
- Exact `sia()` returned **3,771 negative raw `phi` values** (min `-1.663327` bits).
- `sbn2sbs → sbs2sbn` round-trip drift (`2.22e-16`) mutated **all 39/39** main-grid networks, injecting **299 false edges** into `ExplicitTPM.infer_cm()`.
- Despite exact `C1 ↔ C2` TPM mirror invariance (`max_diff = 0.0`), PyPhi `sia.phi` exhibited **20 mirror-symmetry breaks** up to `0.338668` bits.
- `NullPhiStructure` omitted `.node_indices`, and `_cut_matrices(5, symmetric=True)` yielded **992/1,023 (96.97%) asymmetric matrices**.

---

*Reproduce the quick verification gate locally with:* `python ci/reproduce.py algorithmic-data-commons-governance-n5-quick`
