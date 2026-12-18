# Half an Executive Bypass Collapses 98% of Whole-Hierarchy Integration

*Exact IIT 4.0 measurements across 105 four-node escalation chains (`21,452` exact `sia()` calls) show how skipping middle management rewires who actually holds the decision—and how small doses of noise can rescue a gated majority hierarchy.*

---

## Why This Model Matters

Most formal models of algorithmic coordination treat the human side as symmetric: two people feeding one algorithm, or one manager overriding one score. Real organizations are rarely flat. Decisions move through an asymmetric escalation chain: a **Proposer (`P`)** drafts a move, a **Middle Manager (`M`)** mediates between the proposer and leadership, an **Algorithmic Risk Gate (`A`)** screens proposals and manager inputs at gate strength `g`, and an **Executive Veto (`E`)** makes the final call—either through the normal hierarchy (`b = 0.0`) or by bypassing middle management directly (`b = 1.0`).

We tested this 4-node asymmetric topology in `org_frontier/studies/asymmetric_veto_escalation_triad_n4/` using exact Integrated Information Theory (IIT 4.0) via PyPhi `b78d0e342`. Every parameter combination was evaluated over all 11 multi-node subsets and all 16 system states, after pre-registering six falsifiable hypotheses (`H1–H6`) and three controls (`C1–C3`) before running a single line of PyPhi code.

## Four Findings That Stand Out

1. **Full executive bypass expels middle management cleanly (H1 supported).**
   At `b = 1.0` (`eps = 0.05`), Middle Manager `M` drops to **`0.0%`** winning-complex inclusion across every rule (`AND`, `XOR`, `MAJ`), whether the algorithmic gate is off or on. With the gate off `(g = 0.0, b = 1.0)`, the organization collapses 100% onto the direct `{P, E}` dyad. With the gate on `(g = 1.0, b = 1.0)`, `XOR` snaps 16/16 onto the 3-node algorithmic bypass triad `{P, A, E}` (`1.386519` bits), while `AND` and `MAJ` split between `{P, E}` and `{P, A}`.

2. **Even half a bypass destroys whole-hierarchy integration (H4 supported).**
   At full gated hierarchy `(g = 1.0, b = 0.0, eps = 0.05)`, `XOR` integrates all four roles `{P, M, A, E}` on 16/16 states at **`2.262697` bits**. Moving halfway to executive bypass (`b = 0.50`) slashes 4-node `Phi_4` by **98.2%** down to **`0.039702` bits** and drops Middle Manager `M`'s inclusion from `100.0%` to **`6.25%`** (just 1 of 16 states). `AND` (`0.103536 -> 0.037107` bits, `-64.2%`) and `MAJ` (`0.017284 -> 0.007145` bits, `-58.7%`) fall sharply too. You do not need a formal reorganization to hollow out middle management—opening a 50% executive back-channel already does almost all the damage.

3. **Turning on the algorithmic gate does not automatically bind it into the hierarchy under `AND` or `MAJ` (H2 refuted).**
   We predicted that setting `g = 1.0, b = 0.0` would pull the Algorithmic Risk Gate `A` into at least 80% of winning complexes across all three rules. That prediction failed. Under `XOR`, `A` enters 100% of winning complexes and builds a 4-node whole. Under `AND` (`A = 66.67%`) and `MAJ` (`A = 37.50%`), human dyads (`{M, E}` and `{P, M}`) still out-integrate the gated system on a large share of states. Across all 45 main-grid networks, 4-node `Phi_4` strictly orders **`XOR (0.200861) > AND (0.022204) > MAJ (0.004402)`** bits (H3 supported).

4. **A tiny amount of noise rescues a gated majority hierarchy (H5 refuted).**
   Eleven of twelve corner noise curves decay monotonically to `0.0` at `eps = 0.50`. The lone exception is the gated majority hierarchy `(g = 1.0, b = 0.0, MAJ)`, where adding 1% noise (`eps = 0.01`) lifts mean winning `Phi` from `0.216145` bits at `eps = 0.0` to **`0.320966` bits** (`+48.5%`) by unlocking states that deterministic majority voting cannot reach.

## Upstream PyPhi 4.0 Audit (H6 supported: 8/9 defects reproduced)

Running this study on unmodified PyPhi `b78d0e342` (all 77 `site-packages/pyphi/**/*.py` files SHA-256 verified unchanged) reproduced **8 of 9** upstream software-engineering issues worth filing upstream:
- `1,182 / 21,452` negative raw `sia.phi` calls (min `-2.445275` bits) and `67 / 2,112` raw node-relabeling asymmetries up to `0.996661` bits (`0` clamped asymmetries) in `pyphi/new_big_phi/__init__.py:297-413`.
- `ExplicitTPM(tpm_2d).conditionally_independent()` crashing with a `ValueError` shape broadcast error (`(16,4)` vs `(2,2,2,2,4)`) in `pyphi/tpm.py:329-347`.
- `StateUnreachableError` firing live `147` times during `eps = 0.0` sweeps and doubling its message upon `pickle` round-trip in `pyphi/exceptions.py:13-19`.
- `maximal_complex()` returning `80 / 192` 1-node singletons and flipping winners under node reversal on `1 / 192` states (`pyphi/new_big_phi/__init__.py:578-582`), alongside `11` live `NullPhiStructure` `AttributeError`s (`pyphi/new_big_phi/__init__.py:519-526`), `Network(tpm, cm=None)` inflating 9 structural edges to 16 (`pyphi/network.py:58-75, 94-106`), and `_cut_matrices(4, symmetric=True)` returning `32 / 63` asymmetric matrices (`pyphi/partition.py:721-745`).
- Notably, `ExplicitTPM.infer_cm()` (`pyphi/tpm.py:478-488`) had `0 / 45` mutations on this study's 2D state-by-node TPMs.

---

*Code, pre-registered hypotheses, full JSON outputs, and reproduction check live in [`org_frontier/studies/asymmetric_veto_escalation_triad_n4/`](../../org_frontier/studies/asymmetric_veto_escalation_triad_n4/).*
