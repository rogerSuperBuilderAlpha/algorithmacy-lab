# Failed control: this study stopped as pre-registered

Hypotheses were committed in `aca6ce15`. The run (started 13:02 ET, ten whole-group-only computations on a pool of three) finished its
computations and then stopped on the control in `hypotheses.md`: "q = 0 three-relay reproduces `delay_quorum` d = 3 (OR3 1.0, OR3 r = 0.1
0.729, MAJ3 r = 0.1 0.026981)". Control values printed by the run (its log lines):

| case | control wanted | the run gave |
|---|---:|---:|
| OR3, r = 0, q = 0 | 1.0 | 2.000000 |
| OR3, r = 0.1, q = 0 | 0.729 | 1.458000 |
| MAJ3, r = 0.1, q = 0 | 0.026981 | 0.026981 |

The run exited with "delay_quorum d = 3 control failed for OR3, r=0.0". No results file was written, nothing was scored against
H1–H5, and no analysis was done after the stop. The study is reported as a failed control. `unequal_relays` imports this module's code and
is not registered with it; its status is for the owner to decide.

## Diagnosis (added after `relay_control_diagnosis`)

The follow-up study (hypotheses `f790f096`, results in `../relay_control_diagnosis/`) found the control expectation was wrong: `delay_quorum`
only ever ran one and two relays (d = 0, 1, 2), so "`delay_quorum` d = 3 = 1.0" was an extrapolation, never a computed value. The three-relay
chain at q = 0 gives 2.0 for OR3 at r = 0 on `delay_quorum`'s own transition table and under a full search of all 61,888 cuts. The
original run was not re-scored and has no results file. A re-run would not be blind (its log printed every case), so none has been done.
