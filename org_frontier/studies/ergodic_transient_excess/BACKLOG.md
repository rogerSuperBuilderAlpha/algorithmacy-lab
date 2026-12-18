# ergodic_transient_excess — follow-up backlog

1. Pre-register a targeted O14 follow-up testing the post-hoc discovery: the transient-shifted cycle remainder `(T - τ(x)) mod p` and its constructive/destructive interference with `D_trans(x)` (both `gap_cyc_only` and `gap_party - gap_trans_only` showed strong out-of-sample signal on Panel B, AUC 0.6831 and 0.6996).
2. Open upstream PyPhi PR fixing the dead-code bug `if partitions == "GENERAL":` -> `if partition_scheme == "GENERAL":` at `pyphi/new_big_phi/__init__.py:352`, plus an issue on silent state-tie Φ spread (max 1.0 bit across 15/142 Boolean forms).
