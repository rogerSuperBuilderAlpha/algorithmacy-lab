# PyPhi 2.0 Study: Institutional Memory and Delayed Feedback

This study tests whether the way an institution records and uses its past affects system integration. Write-only compliance logs record decisions without feeding them back. Reciprocal memory records decisions and returns those records to later decisions. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b81).

## Design

- Active units 0 .. m - 1 form a 3-parent Mobius ring: unit u reads (u, (u + 1) mod m, (u + m//2) mod m).
- Memory register m + j copies active unit idx_j = j. Registers are contiguous and nested as r grows, and unit 0 is recorded whenever r > 0.
- Every unit flips its output independently with epsilon = 0.05, including memory registers.
- A memory register holds the source unit's value from one transition earlier. An active decision that reads the register therefore depends on the source two transitions earlier (tau = 2). The study evaluates the one-step Markov transition of the joint active and register state; it does not compute powers of the TPM.
- Scales:
  - m = 4, r in {0, 1, 2, 4}: n = 4, 5, 6, 8, all EXACT. maximal_complex() and complexes() are computed for n = 4, 5, 6 and skipped for n = 8.
  - m = 8, r in {0, 1, 2, 4, 8}: n = 8, 9, 10, 12, 16. n = 8 is EXACT; n >= 9 uses UPPER_BOUND.
- Regimes:
  1. memoryless_baseline (r = 0): the active ring alone.
  2. write_only_audit_log: active units keep the baseline ring, and no active unit reads a register.
  3. closed_loop_delayed_feedback: active unit idx_j replaces its antipodal parent with its own register m + j.
  4. cross_peer_institutional_memory: active unit (idx_j + m//2) mod m replaces its antipodal parent idx_j with register m + j, which stores the previous value of that same peer.
- For the same m and r, write-only systems have 3m + r directed edges and feedback systems have 3m + 2r. Active units always have fan-in 3.
- Mechanisms: deliberative_parity (odd parity) and conformist_majority (majority). Both are evaluated at every size.
- States: d = 0 is all-1. d = 1 flips active unit 0 to 0 while every memory register remains 1, creating a discrepancy between the present and the stored past. Only these two states are evaluated.
- Each primary row records whole-system phi_s, partition_score, the selected cut, certification, and specified-state ties. PyPhi selects the minimum by the normalized partition_score. A null analysis has partition_score = null.
- Controls: IIT_4_0_2023 whole-system values for all m = 4 conditions, and an evenly spaced placement idx_j = j * (m // r) for the two feedback regimes under deliberative parity at m = 4, r = 2.
- Total: 92 primary evaluations, 40 formalism controls, and 4 placement controls. The script runs in a single process and clears PyPhi caches after each evaluation. big_phi is not computed.

## Results under Deliberative Parity

Cells show phi_s (partition_score). The r = 0 row repeats the shared memoryless baseline across columns.

m = 4 (EXACT):

| r | n | State | Write-only log | Closed-loop self-memory | Cross-peer memory |
|---|---|---|---|---|---|
| 0 | 4 | d = 0, 1 | 0.2960 (0.2263) | 0.2960 (0.2263) | 0.2960 (0.2263) |
| 1 | 5 | d = 0, 1 | 0.0000 (null) | 0.3700 (0.0717) | 0.3700 (0.1194) |
| 2 | 6 | d = 0, 1 | 0.0000 (null) | 0.4440 (0.0524) | 0.4440 (0.0851) |
| 4 | 8 | d = 0, 1 | 0.0000 (null) | 0.5920 (0.0267) | 0.5920 (0.0384) |

m = 8 (n = 8 EXACT; n >= 9 UPPER_BOUND):

| r | n | State | Write-only log | Closed-loop self-memory | Cross-peer memory |
|---|---|---|---|---|---|
| 0 | 8 | d = 0, 1 | 0.5920 (0.0636) | 0.5920 (0.0636) | 0.5920 (0.0636) |
| 1 | 9 | d = 0, 1 | 0.0000 (null) | 0.3524 (0.0160) | 0.6660 (0.0252) |
| 2 | 10 | d = 0 | 0.0000 (null) | 0.3348 (0.0101) | 0.5849 (0.0108) |
| 2 | 10 | d = 1 | 0.0000 (null) | 0.3348 (0.0101) | 0.0000 (0.0000) |
| 4 | 12 | d = 0, 1 | 0.0000 (null) | 0.5004 (0.0106) | 0.8880 (0.0200) |
| 8 | 16 | d = 0, 1 | 0.0000 (null) | 0.4076 (0.0052) | 0.8151 (0.0087) |

1. Write-only logging gives whole-system phi_s = 0 in all 28/28 write-only evaluations across both mechanisms. Every one has null reason NO_STRONG_CONNECTIVITY.
2. Closed-loop self-memory gives positive phi_s in 14/14 deliberative evaluations. Cross-peer memory gives positive phi_s in 13/14.
3. At m = 4, both feedback regimes increase phi_s monotonically under IIT_4_0_2026, from 0.2960 without memory to 0.5920 with four registers, at both states. Their phi_s values are equal, while cross-peer memory has the higher partition_score at every r > 0. Both feedback regimes have a lower partition_score than the memoryless baseline at every register count and at both sizes.
4. At m = 8, closed-loop self-memory stays positive but remains below the memoryless baseline (0.5920) at every r. Cross-peer memory exceeds that baseline at r = 1, 4, and 8 in both states. At r = 8, cross-peer memory gives 0.8151, exactly twice the closed-loop value 0.4076.
5. The only deliberative difference between d = 0 and d = 1 occurs at m = 8, r = 2, under cross-peer memory: phi_s falls from 0.5849 at d = 0 to 0.0000 at d = 1. That graph is still strongly connected, PyPhi reports a specified-state tie, and the returned null reasons are empty. The recorded partition_score is also zero.

## Maximal Complexes at n = 4, 5, 6

Deliberative parity, identical at d = 0 and d = 1:

| r | n | Regime | Maximal complex | Complex phi |
|---|---|---|---|---|
| 0 | 4 | memoryless_baseline | [0, 1, 2, 3] | 0.2960 |
| 1 | 5 | write_only_audit_log | [0, 1, 2, 3] | 0.2960 |
| 1 | 5 | closed_loop_delayed_feedback | [0, 1, 2, 3, 4] | 0.3700 |
| 1 | 5 | cross_peer_institutional_memory | [0, 1, 2, 3, 4] | 0.3700 |
| 2 | 6 | write_only_audit_log | [0, 1, 2, 3] | 0.2960 |
| 2 | 6 | closed_loop_delayed_feedback | [0, 1, 2, 3, 4, 5] | 0.4440 |
| 2 | 6 | cross_peer_institutional_memory | [0, 1, 2, 3, 4, 5] | 0.4440 |

Under deliberative parity, write-only logs leave the active core [0, 1, 2, 3] intact with the same phi as the memoryless baseline, and exclude every register. Both feedback regimes unify all active units and all registers into one complex in 8/8 feedback evaluations.

Under conformist majority, whole-system phi_s = 0 in all 46/46 primary evaluations, up to n = 16. No majority condition has a complex at d = 0 among the small systems. At d = 1:
- Memoryless baseline: [3] (0.0740).
- Write-only log, r = 1: [3] (0.0740).
- Write-only log, r = 2: [2] (0.0740).
- Closed-loop self-memory, r = 1 and r = 2: [0, 4] (0.1480).
- Cross-peer memory, r = 1 and r = 2: [3] (0.0740).

No write-only register belongs to any complex under either mechanism.

## Controls

The following deliberative-parity values at m = 4 are phi_s under IIT_4_0_2023 and are identical at d = 0 and d = 1.

| r | Memoryless baseline | Write-only log | Closed-loop self-memory | Cross-peer memory |
|---|---|---|---|---|
| 1 | 2.2627 | 0.0000 | 0.7165 | 1.4330 |
| 2 | 2.2627 | 0.0000 | 0.6807 | 1.3614 |
| 4 | 2.2627 | 0.0000 | 0.6143 | 1.2287 |

Write-only logging is zero under both formalisms, and both feedback regimes remain positive under both. The amplification over the memoryless baseline occurs only under IIT_4_0_2026: under IIT_4_0_2023, every feedback condition at m = 4 is below the memoryless baseline. Cross-peer memory is exactly twice closed-loop self-memory under IIT_4_0_2023. Conformist majority also has phi_s = 0 in all 20 m = 4 evaluations under IIT_4_0_2023.

Placement control, m = 4, r = 2, deliberative parity, IIT_4_0_2026; cells show phi_s (partition_score), identical at d = 0 and d = 1:

| Regime | Contiguous registers [0, 1] | Spaced registers [0, 2] |
|---|---|---|
| closed_loop_delayed_feedback | 0.4440 (0.0524) | 0.4110 (0.0316) |
| cross_peer_institutional_memory | 0.4440 (0.0851) | 0.4440 (0.0411) |

## Certification and Ties

All 136/136 whole-system evaluations returned specified_state_certified = None, meaning that PyPhi compared all candidate states. This includes 48/48 primary UPPER_BOUND evaluations. Some conditions still contain specified-state ties: 38/92 primary evaluations, of which 8 are deliberative parity and 30 are conformist majority, and 23 are UPPER_BOUND evaluations. All of these returned within the study runtime.

## Reproduction

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_temporal_delay_memory_integration/study.py
/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_temporal_delay_memory_integration
```
