# coalition_exit_voice_loyalty — Backlog

1. **Stateful / Bidirectional Voice Channel (`V` with memory & direct party feedback):** In this study, deterministic stateless `V` peeled off `WCPV` at zero cost (0/164 cells with `whole_phi > 0`). Test whether giving `V` institutional memory (self-persistence) and direct visibility to `W, C` (e.g., public grievance/reputation board affecting party trust) creates genuine 4-node `WCPV` integration.
2. **Positive-Clamped Loyalty × Voice Phase Diagram on `WCP`:** Run a fine grid ($\Delta l = 0.05$, $\Delta v = 0.05$) focused on the `CP|WP -> WCP` dyad-to-triad fusion boundary discovered here around $l = 0.75$ to locate the exact critical loyalty threshold $l^*(e, v)$.
3. **Upstream PyPhi PRs:**
   - Fix `StateUnreachableError.__reduce__` in `pyphi/exceptions.py:13-19` so multiprocessing workers preserve clean exception messages.
   - Fix `if partitions == "GENERAL":` $\to$ `if partition_scheme == "GENERAL":` in `pyphi/new_big_phi/__init__.py:351` so the disconnecting-partition filter is not dead code.
   - Add permutation-invariant negative-$\Phi$ handling / clamping option in `new_big_phi.sia`.
