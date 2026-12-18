# Findings — Free-Riding, Sabotage, and Defection in Mediated Collectives (n = 4)

- **Study:** `org_frontier/studies/coalition_sabotage_free_riding_n4/`
- **Branch:** `study/dec17-sabotage-freeriding-n4`
- **Run summary:** 81 exact IIT-4.0 networks (81 × 16 states × 11 subsets `|S| >= 2` = 14,256 subsystem evaluations) in **47.59 s** (`--jobs 2`).
- **Instrument & disclosures:** Exact IIT 4.0 via PyPhi pinned at `b78d0e342` (Python 3.13) with stub `graphillion` (exact subset/partition enumeration; no graphillion fast-path used). All numbers trace directly to `results/results.json`, `results/summary.csv`, `results/run_output.txt`, and `results/pyphi_audit.json`.

## Executive Summary

Does an active saboteur stay bound inside a mediated collective while a free-rider drops out? **It depends sharply on the collective's aggregation rule.**

1. **Pure free-riding (`s = 0`) always expels the defector, but damages each rule differently:** Across all three rules (`Quorum-2of3`, `Unanimous-AND`, `Division-of-Labor-XOR`), a single coin-flip free-rider drives `max_state Φ_4(PABC) = 0.000000` and removes `C` from `top_ties` in `0/16` states. In `Unanimous-AND`, the cooperating triad `{P, A, B}` survives intact at `1.895420` bits; in `Quorum-2of3`, `{P, A, B}` survives weakly at `0.077687` bits (beaten by `PA`/`PB` at `0.2718` bits); in `Division-of-Labor-XOR`, the free-rider acts as a one-time pad and annihilates every subset to `0.000000`.
2. **Adversarial integration (`s = -1`) is exact in parity coordination, but breaks 4-node integration in conjunctive and majority coordination:**
   - In `Division-of-Labor-XOR`, inverting peer `C` (`s = -1.0`) is an exact causal symmetry: `max_state Φ_4(PABC) = 0.243911` bits (and `mean_pos = 0.060978`), matching full cooperation (`s = +1.0`) to 12 decimal places, with `PABC` winning as the unique maximal complex in `4/16` states. Even **two** active saboteurs (`s_B = s_C = -1.0`) keep `Φ_4(PABC) = 0.243911`.
   - In `Unanimous-AND`, full cooperation binds the 4-node collective at `2.709829` bits (`s = +1.0`), decaying smoothly across `s ∈ {0.75, 0.50, 0.25}` (`0.6691 → 0.4159 → 0.1910`), but **any** active sabotage (`s < 0`) collapses `Φ_4(PABC)` to `0.000000`. Unlike a free-rider, however, the saboteur is not expelled: `C` stays bound in an adversarial dyad `{P, C}` (`0.964477` bits, `3/16` states in `top_ties`). With **two** saboteurs (`s_B = s_C = -1.0`), the two saboteurs align with *each other* against `P` and form a **saboteur triad `{P, B, C}` at `1.895420` bits**, pushing the lone cooperator `A` out to a dyad!
   - In `Quorum-2of3`, the 4-node collective never integrates even under full cooperation (`Φ_4(PABC) = 0.000000` for all `s ∈ [-1, +1]`), because 2-of-3 majority voting leaves every single voter redundant in unanimous states. Yet sabotage still separates from free-riding at the dyad level: `s = 0` expels `C` (`0/16` states), whereas `s = -1` restores `{P, C}` to `top_ties` in `8/16` states (`0.2718` bits).
3. **Constant free-riders (`const0`, `const1`) fail to rescue `XOR` under IIT 4.0 cause-repertoire marginalization:** Across all 6 `(rule, const)` cells, `max_state Φ_4(PABC) = 0.000000`, and `max_state Φ_4(PAB)` is identical to the coin-flip free-rider (`0.077687` Quorum, `1.895420` AND, `0.000000` XOR). Because IIT 4.0 conditions `PAB`'s effect repertoire on background state `C_t` (both `0` and `1` remain reachable at `ε = 0.01`) and marginalizes `PAB`'s cause repertoire over a uniform prior on `C_{t-1}`, even a constant free-rider acts as a one-time pad on `P`'s cause repertoire in `Division-of-Labor-XOR`.
4. **Platform input quarantine cleanly expels the saboteur and rescues `XOR`:** Removing `C` from `P`'s aggregation rule (`AND_AB`, `OR_AB`, `XOR_AB`) while `s_C = -1.0` drives `Φ_4(PABC) = 0.000000`, expels `C` from `top_ties` in `0/16` states across `3/3` rules, and restores `{P, A, B}` to `1.898808` (`AND_AB`/`OR_AB`) and `0.487773` (`XOR_AB`, unique maximal complex in `8/16` states), with zero difference (`0.0`) between `s_C = -1.0` and `s_C = 0.0`.

## Hypothesis & Control Verdicts

| ID | Verdict | Summary & Key Numbers |
|---|---|---|
| **H1** | **Refuted (R)** | Free-rider expulsion held `3/3` (`whole_max_phi = 0.0`, `C_in_top = 0/16`) and `XOR` collapsed (`PAB = 0.0`), and `AND` survived (`PAB = 1.895420`), but `Quorum-2of3` `PAB = 0.077687` fell below the preregistered `> 0.10` threshold. |
| **H2** | **Refuted (R)** | Adversarial 4-node integration held strongly in `Division-of-Labor-XOR` (`0.243911` bits, `PABC` in `top_ties` `4/16` states), but failed in `Unanimous-AND` (`0.000000`) and `Quorum-2of3` (`0.000000`). |
| **H3** | **Supported (S)** | `Division-of-Labor-XOR` showed exact `s = +1 ↔ -1` symmetry (`max_diff = 0.0`, `mean_diff = 0.0`), while `Unanimous-AND` dropped by `100.0%` (`2.709829 → 0.000000`). |
| **H4** | **Refuted (R)** | Monotonicity in `|s|` held for `3/3` rules (including trivial flatness on `Quorum-2of3`), but `s = 0` was a *strict* global minimum only in `Division-of-Labor-XOR` (`Unanimous-AND` was flat at `0.0` for all `s ≤ 0`; `Quorum-2of3` was flat at `0.0` everywhere). |
| **H5** | **Refuted (R)** | `whole_max_phi = 0.0` held `6/6`, but `PAB(const0) == PAB(const1) == PAB(s=0)` across all 3 rules (`1.895420` AND, `0.077687` Quorum, `0.000000` XOR) due to IIT-4.0 background conditioning and uniform cause-repertoire marginalization. |
| **H6** | **Refuted (R)** | (a) Two saboteurs kept `Φ_4(PABC) > 0.10` only in `XOR` (`0.243911`), not `≥ 2/3` rules (though `Unanimous-AND` formed a `1.895420`-bit saboteur triad `PBC`). (b) Quarantine expelled `C` `3/3` (`0/16` states) and restored `AND_AB/OR_AB` to `1.898808` and `XOR_AB` to `0.487773` (just below the preregistered `0.50` bar at `ε = 0.01`). |
| **C1** | **PASS** | Positive `Φ_4` and `A ↔ B` symmetry matched to `0.0` bits across all 6 node-reversal control cells. Raw negative `Φ_4` differed by up to `3.593950` bits (logged in PyPhi audit). |
| **C2** | **PASS** | All-free-rider null (`s_A = s_B = s_C = 0.0`) yielded exact `0.0` across all 11 subsets in `3/3` rules. |
| **C3** | **FAIL** | At `ε = 0.10`, `s = 0` stayed `0.0` in `3/3` rules, and `Division-of-Labor-XOR` stayed `0.190538 > 0.05` at `s = -1`, but `Quorum-2of3` and `Unanimous-AND` remained `0.0` at `s = -1` (mirroring `ε = 0.01`). |

**Tally:** `H1 R, H2 R, H3 S, H4 R, H5 R, H6 R` (1 Supported, 5 Refuted; Controls: `C1 PASS, C2 PASS, C3 FAIL`).

## Key Quantitative Tables

### Block 1: Single-Peer Alignment Sweep (`ε = 0.01`)

| `s_C` | Quorum `Φ(PABC)` | Quorum `C_top` | AND `Φ(PABC)` | AND `C_top` | XOR `Φ(PABC)` | XOR `C_top` |
|---:|---:|---:|---:|---:|---:|---:|
| `-1.00` | `0.000000` | `8/16` | `0.000000` | `3/16` | `0.243911` | `4/16` |
| `-0.75` | `0.000000` | `0/16` | `0.000000` | `2/16` | `0.243908` | `4/16` |
| `-0.50` | `0.000000` | `0/16` | `0.000000` | `2/16` | `0.243903` | `4/16` |
| `-0.25` | `0.000000` | `0/16` | `0.000000` | `2/16` | `0.078241` | `4/16` |
| `0.00` | `0.000000` | `0/16` | `0.000000` | `0/16` | `0.000000` | `0/16` |
| `+0.25` | `0.000000` | `0/16` | `0.190956` | `2/16` | `0.078241` | `4/16` |
| `+0.50` | `0.000000` | `0/16` | `0.415878` | `2/16` | `0.243903` | `4/16` |
| `+0.75` | `0.000000` | `0/16` | `0.669125` | `2/16` | `0.243908` | `4/16` |
| `+1.00` | `0.000000` | `8/16` | `2.709829` | `4/16` | `0.243911` | `4/16` |

### Block 3 & Block 4: Two-of-Three Defectors & Platform Quarantine (`ε = 0.01`)

- **Two saboteurs (`s_B = s_C = -1.0`):**
  - `Division-of-Labor-XOR`: `Φ(PABC) = 0.243911`, `top = {"PABC": 4}`.
  - `Unanimous-AND`: `Φ(PABC) = 0.000000`, `Φ(PBC) = 1.895420`, `top = {"PA": 3, "PB": 3, "PC": 3, "PBC": 1}` (saboteur triad!).
  - `Quorum-2of3`: `Φ(PABC) = 0.000000`, `top = {"PA": 8, "PB": 8, "PC": 8}`.
- **Two free-riders (`s_B = s_C = 0.0`):**
  - `Quorum-2of3`: `top = {"PA": 8}`; `Unanimous-AND`: `top = {"PA": 4}`; `Division-of-Labor-XOR`: `top = {}` (total collapse).
- **Input-side quarantine (`s_C = -1.0` and `s_C = 0.0`):**
  - `AND_AB` & `OR_AB`: `Φ(PABC) = 0.000000`, `Φ(PAB) = 1.898808`, `C_in_top = 0/16`, `top = {"PA": 6, "PB": 6, "PAB": 2}`.
  - `XOR_AB`: `Φ(PABC) = 0.000000`, `Φ(PAB) = 0.487773`, `C_in_top = 0/16`, `top = {"PAB": 8}`.
  - Exact invariance to `s_C`: `max_state |Φ(PAB | s_C=-1) - Φ(PAB | s_C=0)| = 0.0` across all 3 quarantined rules.

## Mandatory PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

Across 81 cells (PyPhi `b78d0e342`), we logged **1,411** negative `sia.phi` events across **65/81** cells (minimum `-4.307221` bits on `C1_Unanimous-AND_s-1.00_rev_e0.01`, state `1000`, subset `PABC`), **1,196** `StateUnreachableError` events (on `ε = 0.0` deterministic cells), **1,031** whole-system cause-tie states, and **360** effect-tie states. Notably, in Block 1, negative `φ_s` events occurred at virtually identical rates in sabotage (`s < 0`: **313**) and cooperation (`s > 0`: **315**), vs **40** at `s = 0`.

1. **`PYPHI-NEG-SYM-01` (High) — `pyphi/new_big_phi/__init__.py:297-413` (short-circuit loop lines `345-395`):**
   Negative `sia.phi` short-circuiting breaks node-relabeling permutation symmetry (`(P,A,B,C) → (C,B,A,P)`) on **6/6** C1 control cells (up to **3.593950 bits** raw spread on `Unanimous-AND, s = -1.0`, and **0.724417 bits** on `Quorum-2of3, s = -1.0`, state `0000`). Positive `Φ_4` matched to `0.0` bits in all 6/6 cells.
2. **`PYPHI-MC-TIES-02` (Medium) — `pyphi/new_big_phi/__init__.py:578-582`:**
   `maximal_complex()` silently dropped tied maximal complexes on **166** reachable tied states across our grid and returned `NullPhiStructure` on **96** unreachable deterministic states (instead of raising `StateUnreachableError` as `Subsystem()` does).
3. **`PYPHI-VAL-BYPASS-04` (Medium) — `pyphi/subsystem.py:67-149` (lines `111-113`) & `pyphi/tpm.py:697-699`:**
   Setting `pyphi.config.VALIDATE_SUBSYSTEM_STATES = False` is silently bypassed on deterministic anti-correlated TPMs (`Unanimous-AND, s = -1.0, ε = 0.0, state = (0,0,0,0)`), because `_backward_tpm` unconditionally raises `StateUnreachableError`.
4. **`PYPHI-UNREACH-PICKLE-03` (Low) — `pyphi/exceptions.py:13-19`:**
   `StateUnreachableError` lacks `__reduce__`, so pickling across multiprocessing workers double-wraps its message: `"The state The state (0, 0, 1, 0) cannot be reached in the given TPM. cannot be reached in the given TPM."`.

## Reproduction

```bash
PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.coalition_sabotage_free_riding_n4.study --jobs 2
# Fast CI check (~10s):
/workspace/obgs-venv/bin/python ci/reproduce.py coalition-sabotage-free-riding-n4-quick
```
