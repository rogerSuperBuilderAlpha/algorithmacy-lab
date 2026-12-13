# platform_competency_noise — hypotheses (fixed before any script exists)

**Question.** `platform_competency_triad` (#1407, now in contrib) found, at noise 0.1, that the worker
joins the system only when Specifying Intent (worker → arbiter) and Interpreting the verdict
(arbiter → worker) are both present, and that Keeping Track (worker self-loop) adds Φ only when the
arbiter's rule is XOR. Is that pattern specific to noise 0.1?

**Cases (fixed).** The same model as `platform_competency_triad` (nodes A arbiter, P worker, C counterpart;
rules and connections exactly as in that study's `run.py`), all 8 competency sets × arbiter AND/XOR,
at noise η ∈ {0.01, 0.05, 0.2, 0.3, 0.4} (η = 0.1 is the earlier study and is rerun as the control).
Φ is the exact IIT 4.0 system Φ (`new_big_phi.sia`), maximum over all 8 states. 6 noise levels × 16 cases.

**Hypotheses.**

- **H1.** At every η, every competency set other than S+I and S+I+K has Φ = 0.
- **H2.** At every η, S+I and S+I+K have Φ > 0 under both arbiter rules.
- **H3.** Under AND, adding Keeping Track to S+I changes Φ by zero (to 1e-9) at every η.
- **H4.** Under XOR, adding Keeping Track to S+I raises Φ at every η.
- **H5.** For S+I under AND, Φ falls as noise rises (strictly decreasing across the six levels).

**Control.** C1: the η = 0.1 rows reproduce `platform_competency_triad` exactly (1.155438 AND and
0.376945 XOR for S+I; 1.155438 and 0.618190 for S+I+K). C2: gate-irrelevant cases (no S) match across AND and XOR.

Every number in the write-up comes from `run.py` output. Refutations will be stated plainly.
