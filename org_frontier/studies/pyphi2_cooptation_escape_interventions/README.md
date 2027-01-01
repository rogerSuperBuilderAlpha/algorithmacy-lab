# Minimal Structural Interventions to Escape Coercive Cooptation (n = 6)

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Main Results
Starting from pure Threat and pure Blackmail 6-unit platforms (`controllers=[0,1]`, `intermediaries=[2,3]`, `workers=[4,5]`; micro `phi_s = 0`, macro `[[0,1]]`, AC asymmetry `+1.00`):
- **Interventions that FAIL to break controller-only capture:** `worker_solidarity` (symmetric worker-worker coupling without upward feedback) and `single_w_to_m` (stopping at the intermediary) both leave macro collapsed onto `[[0, 1]]` (`tiers = 1`).
- **Exact minimal structural threshold:** Closing at least **one upward feedback loop into a controller** (`single_m_to_c` on Threat & Blackmail, or `single_w_to_c` on Blackmail) immediately breaks controller-only macro capture (`[[0, 1]] → [[0, 2]]` or `[[0, 4]]`, `tiers = 2`).
- **3-tier macro unification under Threat:** `audit_intermediary` (independent audit channel reading worker 4 and reporting to controller 0) jumps directly to a **3-tier macro complex `[[0, 2], [4]]` (`0.2664`, `tiers = 3`, AC asymmetry `+1.00 → +0.51`)**.
- **Whole-system micro `phi_s > 0`:** Requires closing upward feedback on both controller channels (`dual_direct_w_to_c`: `0.0418` on Threat, macro `[[0, 4], [1, 5]]` at `0.3926`; `full_upward_feedback`: `0.0109` Threat / `0.0044` Blackmail, AC asymmetry `+0.16 / +0.03`).

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
