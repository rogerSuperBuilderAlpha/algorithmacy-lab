# institutional_memory_turnover_n4 — findings

Hypotheses: `hypotheses.md` (commit `0c2bfab7`, pushed before `study.py` existed).
Outputs: `results/results.json`, `results/summary.csv`, `results/pyphi_audit.json` from
`/workspace/obgs-venv/bin/python -m org_frontier.studies.institutional_memory_turnover_n4.study --write --jobs 2`
(144 cells, 136 unique TPMs, 163.49 s).
Instrument: exact IIT 4.0 `pyphi.new_big_phi.sia` on PyPhi `1.2.1.dev1470+gb78d0e342` (default
`PRECISION = 13`, `PARALLEL = False` inside workers, one-file `graphillion` stub disclosed—whole-system
`sia` does not call `graphillion`). Four nodes `(S, J, P, M)`, baseline noise `ε = 0.05`.

## Controls

- **C1 (Exogenous `M` in A1): PASS.** All 36 A1 cells have `Φ_max(sub) = 0` for every subset containing `M`, and `Φ_max(SJP) > 0` at `p_turn = 0.0` (`1.533412` AND, `0.438603` XOR).
- **C2 (Panel identity at `p_turn = 0.0`): PASS.** `max_tpm_diff = 0.0`, `max_phi_diff = 0.0` across all 8 `(arch, rule)` pairs.
- **C3 (`{P, M}` turnover invariance in A3): PASS.** `Φ_max(PM)` has exact spread `0.0` across all 9 `p_turn` values in all 4 `(panel, rule)` series (`0.806345` AND, `0.000000` XOR).

## Hypothesis Verdicts (1 supported, 5 refuted)

| H | Verdict | Key Evidence |
|---|---|---|
| **H1** | **REFUTED** | In A3, `PM` captures `top_ties` at `p_turn* = 0.35` ONLY in `(AND, SJ_sym)` (`0.806345`, persisting through `p_turn = 1.0`). In `(AND, J_only)`, stable Senior `S` keeps `SPM` (`1.477393`) strictly above `PM` (`0.806345`) at every `p_turn >= 0.20`. Under `XOR`, `Φ(PM) = 0` identically in both panels. |
| **H2** | **SUPPORTED** | Both A2 and A4 keep `top_ties` **100% human-inclusive (64/64 cells)** for all `p_turn < 1.0` (`Φ(PM) = 0` throughout). Under `AND`, A2 preserves full 4-node `SJPM ∈ top_ties` to strictly higher `p_turn` than A3 in BOTH panels: `0.20` vs `0.10` in `J_only`, and **`0.85` vs `0.10`** in `SJ_sym`. |
| **H3** | **REFUTED** | Under `J_only`, A4 never exceeds A2 in `whole_phi(SJPM)` (0/8 checks). Under `AND`, A2 leads A4 at `p_turn = 0.00–0.35` (`1.508465` vs `0.754232` at `0.00`; `1.259682` vs `0.682779` at `0.20`) and matches A4 at `0.50–0.85` (`0.561790, 0.301647, 0.137948`). Under `XOR`, A2 and A4 have identical `whole_phi` at every `p_turn` (`0.833406 → 0.079261`). In A4, `M` feeds only `S`, creating a cheap `{SJP, M}` cut (`0.754232`), while concentrating massive integration in the human-platform triad `SJP` (`4.600235` at `p = 0.00`). |
| **H4** | **REFUTED** | Two genuine surprises: (1) **Non-monotonic rebound** in A2 `(AND, SJ_sym)`: `whole_phi` falls `1.508465 → 1.140344` (`p = 0.20`), then **jumps +0.178853 bits to `1.319197` at `p = 0.35`** when the MIP switches from 2-part `{JP, SM}` to 3-part `{S, J, PM}`. (2) **Symmetric turnover paradox**: `whole_phi(SJ_sym) > whole_phi(J_only)` in **18/42 interior cells** (A2 AND `p ≥ 0.35`, A2 XOR `p ≥ 0.35`, A3 AND `p ≥ 0.20`, A3 XOR `p = 0.85`, A4 XOR `p ≥ 0.35`) because asymmetric `J_only` turnover creates a cheap 2-part `{J, SPM}` cut isolating the lone weak node `J`. |
| **H5** | **REFUTED** | At `p_turn = 0.0`, `AND > XOR` in A2 (`1.508465` vs `0.833406`) and A3 (`1.861354` vs `0.219893`); `XOR > AND` only in A4 (`0.833406` vs `0.754232`). However, the retention half of H5 held **6/6 (100%)**: `XOR` keeps `SJPM ∈ top_ties` all the way to `p_turn = 0.85` in all 6 `(A2/A3/A4 × panel)` series. |
| **H6** | **REFUTED** | At `p_turn = 1.0` in `J_only`, `whole_phi(SJPM) = 0.000000` in **8/8** cells as predicted, and under `AND` all survival predictions hold (`SPM > 0` in A2 `0.793929`, A3 `1.477393`, A4 `0.793929`; A1 `SP = 0.825703`; in `SJ_sym`, only A3 `PM = 0.806345` survives). Under `XOR`, however, **all** subsets excluding `J` (`SPM`, `SP`, `PM`) collapse to `Φ = 0.000000` identically. |

## Core Mechanistic Findings

### 1. Platform-memory takeover in A3 requires BOTH human turnover AND conjunctive (`AND`) rules
In A3 (`P' = g3(S, J, M), M' = P, S' = P, J' = P`), the platform-memory core `PM` is causally insulated from
human turnover (`Φ_max(PM) = 0.806345` at every `p_turn ∈ [0, 1]` under `AND`).
- When **only Junior turns over (`J_only`, AND)**, the Senior–Platform–Memory triad `SPM` remains intact at
  `Φ_max(SPM) = 1.477393`, strictly above `PM` (`0.806345`). At `p_turn = 0.20`, the maximal complex shifts
  from `SJPM` (`1.861085` at `p = 0.10` → `0.571502` at `p = 0.20`) to `SPM`, never to `PM`.
- When **both Senior and Junior turn over (`SJ_sym`, AND)**, `SPM` and `SJP` both decay with `p_turn`,
  and `PM` captures the unique maximal complex at exact grid threshold **`p_turn* = 0.35`** (`0.806345` vs
  `SJP = 0.792910`, `SJPM = 0.753285`, `SPM = 0.475259`), remaining the sole surviving complex at
  `p_turn = 1.00`.

### 2. Shared playbook (A2) vs mutual apprenticeship (A4) under `AND`
- **A2 (Shared playbook)** keeps `M` coupled to both `S` and `J` without creating a `P ↔ M` loop (`Φ(PM) = 0`).
  In `J_only`, `SJPM` is the unique maximal complex at `p_turn = 0.05–0.20` (`1.445239 → 1.259682`), before
  handing off to the Senior–Playbook dyad `SM` (`0.834923 → 0.834302`) at `p_turn = 0.35–1.00`. In `SJ_sym`,
  `SJPM` is the unique maximal complex across the entire interior range **`p_turn = 0.20–0.85`** (`1.140344 → 1.319197 → 0.164812`).
- **A4 (Mutual apprenticeship)** concentrates integration inside the direct human-platform triad `SJP`
  (`Φ_max(SJP) = 4.600235` at `p = 0.00`, `1.419729 → 1.106995` at `p = 0.05–0.20` in `J_only`, and
  `2.772169 → 0.173517` across `p = 0.05–0.85` in `SJ_sym`). Because `M` feeds only `S`, the 4-node cut
  `{SJP, M}` caps `whole_phi(SJPM)` at `0.754232`; in `J_only`, `SM` (`0.834955 → 0.834302`) takes over at
  `p_turn = 0.35–1.00`.

### 3. The XOR one-time-pad collapse of background-conditioned subsets
Why do `SPM`, `SP`, and `PM` all score `Φ = 0.000000` under `XOR` (even at `p_turn = 0.0`) while scoring
`0.7939–1.4774` under `AND`? In IIT 4.0, computing the cause repertoire of a subset (say `PM` in A3)
marginalizes over the unconstrained prior states of background nodes `S(t-1), J(t-1)`. Under `XOR`
(`P' = S ^ J ^ M`), averaging over a uniform background bit `J(t-1)` acts as a cryptographic one-time pad:
`P(P' = 1 | M) = 0.5` identically, erasing `P`'s backward causal trace of `M` so cutting `M → P` loses zero
cause information (`φ_c = 0 ⇒ Φ = 0`). Under `AND` (`P' = S & J & M`), marginalizing over uniform `S, J`
still leaves `P(P' = 1 | M = 1) = 0.275` vs `P(P' = 1 | M = 0) = 0.05` (a 5.5:1 ratio; 10:1 when only `J` is
marginalized), preserving strong cause information and positive `Φ`.

### 4. Symmetric turnover beats asymmetric turnover for whole-system `Φ`
In 18/42 interior `(arch, rule, p_turn)` pairs, `whole_phi(SJ_sym) > whole_phi(J_only)` (e.g., A2 AND at
`p_turn = 0.35`: `1.319197` vs `0.790686`; A3 AND at `p_turn = 0.20`: `1.044498` vs `0.571502`; A4 XOR at
`p_turn = 0.35`: `0.590579` vs `0.295772`). When only `J` turns over, `J` becomes a single weak link that a
2-part cut `{J, SPM}` can cheaply sever. When both `S` and `J` turn over equally, no single node is uniquely
cheap to peel off, pushing the MIP to a 3-part partition `{S, J, PM}` with higher raw `Φ`—extending the
lab's earlier `asymmetric_party_noise` finding to 4-node organizational turnover.

## Standing PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

Audited against `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (commit `b78d0e342`):

1. **HIGH — Dead code bug in `sia()` general-partition filter (`pyphi/new_big_phi/__init__.py:350–352`)**:
   Inside `if partitions is None:` (line 350), line 352 checks `if partitions == "GENERAL":` instead of
   `if partition_scheme == "GENERAL":`. That branch is unreachable dead code, so `partition_scheme="GENERAL"`
   never applies `is_disconnecting_partition`.
2. **HIGH — Negative-`Φ` short-circuiting and permutation-symmetry breaking (`pyphi/new_big_phi/__init__.py:381–394`)**:
   `MapReduce(..., shortcircuit_func=utils.is_falsy)` stops at the first partition with `phi <= 0` instead of
   finding the true minimum or clamping to `0`. Across our 144 cells, this produced **2,259 negative-`Φ`
   evaluations across 132/144 cells** (min `-1.663327408`). Reversing node order `(S,J,P,M) → (M,P,J,S)`
   breaks permutation symmetry on 3/5 tested events:
   - `A1 AND J_only p=0.00 state=0110 subset=SJPM`: `-0.131150260` vs `0.000000000` (`|Δ| = 0.131150260`).
   - `A1 AND J_only p=0.00 state=1000 subset=SJP`: `-0.544108912` vs `-0.328566043` (`|Δ| = 0.215542869`).
3. **MEDIUM — `maximal_complex()` silently drops tied maximal complexes (`pyphi/new_big_phi/__init__.py:578–582`)**:
   `maximal_complex()` calls Python's `max(irreducible_complexes(...))`, returning one arbitrary subset with
   `len(mc.ties) == 1` and discarding all other tied subsets. Across our 144 cells, **50 / 1,134 positive states**
   had multi-subset ties; on 8/8 audited cases (e.g., `A1 AND J_only p=0.00 state=1100`, where `SP` and `JP`
   tie at `0.146069556`), `maximal_complex()` returned only `JP` and silently dropped `SP`.
4. **MEDIUM — Silent `system_intrinsic_information` tie selection (`pyphi/new_big_phi/__init__.py:371–372`)**:
   Across 2,304 `SJPM` evaluations, `system_intrinsic_information` had **1,963 cause-state ties** and **768
   effect-state ties** (plus 82 partition-level `sia.ties` events), silently choosing one state without warning.
5. **LOW — Packaging/ergonomics (`pyphi/__init__.py`, Python 3.13 `graphillion`)**:
   `pyphi` commit `b78d0e342` omits `pyphi.__version__` (`AttributeError`), and `graphillion` fails to build
   on Python 3.13 Linux despite never being invoked by `new_big_phi.sia`. (Default `PRECISION = 13` vs `6`
   showed zero `> 1e-5` jumps on our 4 audited boundary cells.)
