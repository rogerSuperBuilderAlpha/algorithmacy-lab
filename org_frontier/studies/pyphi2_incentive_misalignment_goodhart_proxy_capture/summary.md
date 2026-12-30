# PyPhi 2.0 Study: Incentive Misalignment and Goodhart Proxy Capture

Suppose a manager asks each worker to report to a dashboard, and the workers then learn only what the dashboard broadcasts. A dashboard reduces the number of conversations people need to follow. It also puts every exchange through one number. This study asks what happens to the causal integration of such an organization when workers remain accountable directly to one another, when they communicate only through performance indicators, and when those indicators stop responding to their work.

Goodhart's law describes a measure that loses its usefulness once people are rewarded for improving it. Here the dashboard is a key performance indicator (KPI), a binary unit that summarizes the workers. The experiment represents the end state of gaming by making the KPI independent of the workers. It does not simulate workers learning to game the measure.

## How the organizations are modeled

Each organization has n binary units, with n = 6, 12, or 16. Keeping the total size fixed means that a KPI replaces one peer in the comparison with direct accountability. Units are numbered from zero. The single KPI is unit 0, and the dual KPIs are units 0 and 1. All remaining units in those regimes are workers.

Most units compute parity, which is 1 when an odd number of their inputs are 1. Flipping any one input changes a parity output. Each unit flips its intended output with probability epsilon = 0.05. In a Möbius ring, each unit reads itself, the next unit around the ring, and the unit halfway around.

1. `direct_mobius_peer_accountability`: all n units form a Möbius parity ring.
2. `single_kpi_bottleneck_parity`: the KPI computes the parity of every worker and broadcasts its value to every worker. Each worker computes the parity of itself and the KPI. Workers have no direct links to one another.
3. `single_kpi_bottleneck_majority_goodhart`: the connections and worker rules are the same as for the single parity KPI, and the KPI reports the strict majority of the workers. The number of workers is odd at every tested size. This comparison isolates the effect of changing the KPI rule.
4. `gamed_kpi_constant_saturation`: the KPI outputs 1 with probability 1 - epsilon, regardless of any input. Every worker copies the KPI, subject to the same noise.
5. `dual_kpi_balanced_scorecard`: two KPIs each read half of the workers and read each other. Each KPI computes parity, and each worker reads itself and its own KPI. There are no links between workers.
6. `hybrid_kpi_plus_peer_backchannel`: the single parity KPI remains, and the workers also form a Möbius ring among themselves. Each worker adds the KPI to the parity of its ring inputs.

The responsive KPIs read workers and, in the dual case, each other. The workers retain their own previous state as an input. A supplementary check below also gives the KPIs memory of their own previous state.

An additional control, `control_gamed_kpi_plus_peer_backchannel`, saturates the KPI in the hybrid organization and leaves every worker's rule unchanged. The main hybrid contains a functioning KPI, so this control is needed to test whether peer deliberation protects workers after the KPI has been captured.

## States and measurements

Consensus (d = 0) sets every unit to 1. Dissent sets d units to 0. The two d = 1 states flip worker 2 or KPI 0. The two d = 2 states flip two workers, one from each dual KPI group, or flip KPI 0 together with worker 2. Every regime uses the same five states, including direct peer accountability, where unit 0 is an ordinary peer. These selected states cover only part of the possible states.

The calculations use PyPhi `2.0.0rc5.dev1374+g404a74b81`, commit `404a74b810f2932712740ac0c82c6d6b4fb93b7a`. At n = 6, PyPhi searches partitions with `EXACT` under `IIT_4_0_2026` and `IIT_4_0_2023`. At n = 12 and 16, it uses `UPPER_BOUND` under `IIT_4_0_2026`. The installed version has no `IIT_4_0_2022` preset, so the requested 2022 comparison could not be run. Its available presets are IIT 3.0 and the 2023 and 2026 versions of IIT 4.0. The run uses one process and single threaded numerical libraries.

Integrated Information Theory (IIT) measures how much a system depends on its parts acting together. The value phi_s is the integrated information of the whole organization. A value of zero means the whole organization can be separated without losing the measured causal information. The partition score is the normalized value PyPhi uses to choose a partition, before applying the 2026 intrinsic information requirement. A null partition score means PyPhi returned no partition.

Parts of an organization can remain integrated even when the whole is separable. PyPhi calls an integrated set of units a complex. Each row records the complex with the highest phi_s, its size, and its units. At n = 6, the search covers all subsets. At n = 12 and 16, it covers all subsets for the saturated KPI. For the other large systems, it compares a fixed set of candidates: the whole system, all workers, individual units, and selected groups built around KPIs or ring neighborhoods. The JSON file lists these candidates. A complex with a higher value could exist outside that set. An empty complex means that no complex was found.

## Results

There are 120 evaluations of the six main regimes and 20 of the saturated hybrid control. PyPhi completed 136 of 140 whole system evaluations.

### n = 6, IIT_4_0_2026, EXACT

| Regime | State | phi_s | partition_score | complex_size | complex_units | complex phi |
|---|---|---:|---:|---:|---|---:|
| Direct peer accountability | consensus (d = 0) | 0.4440 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Direct peer accountability | worker (d = 1) | 0.4440 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Direct peer accountability | KPI (d = 1) | 0.4440 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Direct peer accountability | two workers (d = 2) | 0.4440 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Direct peer accountability | KPI and worker (d = 2) | 0.4440 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Single parity KPI | consensus (d = 0) | 0.4440 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Single parity KPI | worker (d = 1) | 0.4440 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Single parity KPI | KPI (d = 1) | 0.4440 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Single parity KPI | two workers (d = 2) | 0.4440 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Single parity KPI | KPI and worker (d = 2) | 0.4440 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Single majority KPI | consensus (d = 0) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | worker (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | KPI (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | two workers (d = 2) | 0.0000 | 0.00000 | 4 | [0, 1, 3, 5] | 0.1848 |
| Single majority KPI | KPI and worker (d = 2) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Saturated KPI | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Dual KPI scorecard | consensus (d = 0) | 0.4440 | 0.03583 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Dual KPI scorecard | worker (d = 1) | 0.4440 | 0.03583 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Dual KPI scorecard | KPI (d = 1) | 0.4440 | 0.03583 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Dual KPI scorecard | two workers (d = 2) | 0.4440 | 0.03583 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Dual KPI scorecard | KPI and worker (d = 2) | 0.4440 | 0.03583 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Hybrid KPI and peers | consensus (d = 0) | 0.4440 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Hybrid KPI and peers | worker (d = 1) | 0.4440 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Hybrid KPI and peers | KPI (d = 1) | 0.4440 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Hybrid KPI and peers | two workers (d = 2) | 0.4440 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Hybrid KPI and peers | KPI and worker (d = 2) | 0.4440 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 0.4440 |
| Control: saturated hybrid | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |

### n = 6, IIT_4_0_2023, EXACT

| Regime | State | phi_s | partition_score | complex_size | complex_units | complex phi |
|---|---|---:|---:|---:|---|---:|
| Direct peer accountability | consensus (d = 0) | 2.0421 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 2.0421 |
| Direct peer accountability | worker (d = 1) | 2.0421 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 2.0421 |
| Direct peer accountability | KPI (d = 1) | 2.0421 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 2.0421 |
| Direct peer accountability | two workers (d = 2) | 2.0421 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 2.0421 |
| Direct peer accountability | KPI and worker (d = 2) | 2.0421 | 0.09724 | 6 | [0, 1, 2, 3, 4, 5] | 2.0421 |
| Single parity KPI | consensus (d = 0) | 0.6807 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.6807 |
| Single parity KPI | worker (d = 1) | 0.6807 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.6807 |
| Single parity KPI | KPI (d = 1) | 0.6807 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.6807 |
| Single parity KPI | two workers (d = 2) | 0.6807 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.6807 |
| Single parity KPI | KPI and worker (d = 2) | 0.6807 | 0.02723 | 6 | [0, 1, 2, 3, 4, 5] | 0.6807 |
| Single majority KPI | consensus (d = 0) | 0.0000 | 0.00000 | 1 | [1] | 0.7725 |
| Single majority KPI | worker (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.7499 |
| Single majority KPI | KPI (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.7725 |
| Single majority KPI | two workers (d = 2) | 0.0000 | 0.00000 | 4 | [0, 1, 3, 5] | 1.4428 |
| Single majority KPI | KPI and worker (d = 2) | 0.0000 | 0.00000 | 1 | [1] | 0.7499 |
| Saturated KPI | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Dual KPI scorecard | consensus (d = 0) | 0.6807 | 0.03583 | 2 | [0, 1] | 1.1807 |
| Dual KPI scorecard | worker (d = 1) | 0.6807 | 0.03583 | 2 | [0, 1] | 1.1807 |
| Dual KPI scorecard | KPI (d = 1) | 0.6807 | 0.03583 | 2 | [0, 1] | 1.1807 |
| Dual KPI scorecard | two workers (d = 2) | 0.6807 | 0.03583 | 2 | [0, 1] | 1.1807 |
| Dual KPI scorecard | KPI and worker (d = 2) | 0.6807 | 0.03583 | 2 | [0, 1] | 1.1807 |
| Hybrid KPI and peers | consensus (d = 0) | 2.7228 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 2.7228 |
| Hybrid KPI and peers | worker (d = 1) | 2.7228 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 2.7228 |
| Hybrid KPI and peers | KPI (d = 1) | 2.7228 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 2.7228 |
| Hybrid KPI and peers | two workers (d = 2) | 2.7228 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 2.7228 |
| Hybrid KPI and peers | KPI and worker (d = 2) | 2.7228 | 0.12376 | 6 | [0, 1, 2, 3, 4, 5] | 2.7228 |
| Control: saturated hybrid | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |

### n = 12, IIT_4_0_2026, UPPER_BOUND

| Regime | State | phi_s | partition_score | complex_size | complex_units | complex phi |
|---|---|---:|---:|---:|---|---:|
| Direct peer accountability | consensus (d = 0) | 0.8880 | 0.02441 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Direct peer accountability | worker (d = 1) | 0.8880 | 0.02441 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Direct peer accountability | KPI (d = 1) | 0.8880 | 0.02441 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Direct peer accountability | two workers (d = 2) | 0.8880 | 0.02441 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Direct peer accountability | KPI and worker (d = 2) | 0.8880 | 0.02441 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Single parity KPI | consensus (d = 0) | 0.5004 | 0.00414 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.5004 |
| Single parity KPI | worker (d = 1) | 0.5004 | 0.00414 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.5004 |
| Single parity KPI | KPI (d = 1) | 0.5004 | 0.00414 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.5004 |
| Single parity KPI | two workers (d = 2) | 0.5004 | 0.00414 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.5004 |
| Single parity KPI | KPI and worker (d = 2) | 0.5004 | 0.00414 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.5004 |
| Single majority KPI | consensus (d = 0) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | worker (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | KPI (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | two workers (d = 2) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | KPI and worker (d = 2) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Saturated KPI | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Dual KPI scorecard | consensus (d = 0) | unresolved | unresolved | unresolved | unresolved | unresolved |
| Dual KPI scorecard | worker (d = 1) | 0.0000 | 0.00000 | 0 | [] | 0.0000 |
| Dual KPI scorecard | KPI (d = 1) | 0.0000 | 0.00000 | 0 | [] | 0.0000 |
| Dual KPI scorecard | two workers (d = 2) | 0.3902 | 0.00429 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.3902 |
| Dual KPI scorecard | KPI and worker (d = 2) | unresolved | unresolved | unresolved | unresolved | unresolved |
| Hybrid KPI and peers | consensus (d = 0) | 0.8880 | 0.03167 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Hybrid KPI and peers | worker (d = 1) | 0.8880 | 0.03167 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Hybrid KPI and peers | KPI (d = 1) | 0.8880 | 0.03167 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Hybrid KPI and peers | two workers (d = 2) | 0.8880 | 0.03167 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Hybrid KPI and peers | KPI and worker (d = 2) | 0.8880 | 0.03167 | 12 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] | 0.8880 |
| Control: saturated hybrid | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |

### n = 16, IIT_4_0_2026, UPPER_BOUND

| Regime | State | phi_s | partition_score | complex_size | complex_units | complex phi |
|---|---|---:|---:|---:|---|---:|
| Direct peer accountability | consensus (d = 0) | 1.1840 | 0.01132 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Direct peer accountability | worker (d = 1) | 1.1840 | 0.01132 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Direct peer accountability | KPI (d = 1) | 1.1840 | 0.01132 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Direct peer accountability | two workers (d = 2) | 1.1840 | 0.01132 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Direct peer accountability | KPI and worker (d = 2) | 1.1840 | 0.01132 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Single parity KPI | consensus (d = 0) | 0.4076 | 0.00181 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 0.4076 |
| Single parity KPI | worker (d = 1) | 0.4076 | 0.00181 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 0.4076 |
| Single parity KPI | KPI (d = 1) | 0.4076 | 0.00181 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 0.4076 |
| Single parity KPI | two workers (d = 2) | 0.4076 | 0.00181 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 0.4076 |
| Single parity KPI | KPI and worker (d = 2) | 0.4076 | 0.00181 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 0.4076 |
| Single majority KPI | consensus (d = 0) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | worker (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | KPI (d = 1) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | two workers (d = 2) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Single majority KPI | KPI and worker (d = 2) | 0.0000 | 0.00000 | 1 | [1] | 0.0740 |
| Saturated KPI | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Saturated KPI | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Dual KPI scorecard | consensus (d = 0) | unresolved | unresolved | unresolved | unresolved | unresolved |
| Dual KPI scorecard | worker (d = 1) | 0.0000 | 0.00000 | 0 | [] | 0.0000 |
| Dual KPI scorecard | KPI (d = 1) | 0.0000 | 0.00000 | 0 | [] | 0.0000 |
| Dual KPI scorecard | two workers (d = 2) | 0.3438 | 0.00203 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 0.3438 |
| Dual KPI scorecard | KPI and worker (d = 2) | unresolved | unresolved | unresolved | unresolved | unresolved |
| Hybrid KPI and peers | consensus (d = 0) | 1.1840 | 0.01698 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Hybrid KPI and peers | worker (d = 1) | 1.1840 | 0.01698 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Hybrid KPI and peers | KPI (d = 1) | 1.1840 | 0.01698 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Hybrid KPI and peers | two workers (d = 2) | 1.1840 | 0.01698 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Hybrid KPI and peers | KPI and worker (d = 2) | 1.1840 | 0.01698 | 16 | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15] | 1.1840 |
| Control: saturated hybrid | consensus (d = 0) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | worker (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI (d = 1) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | two workers (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |
| Control: saturated hybrid | KPI and worker (d = 2) | 0.0000 | null | 0 | [] | 0.0000 |

## What routing information through a KPI changes

At consensus with n = 6 under IIT 4.0 2026, direct accountability, the single parity KPI, the dual scorecard, and the hybrid all have phi_s = 0.4440.

The same equality holds in all five states. This shared value is the noise limit of the 2026 measure, -n log2(1 - epsilon). The partition scores distinguish the four organizations: 0.09724 for direct accountability, 0.02723 for one parity KPI, 0.03583 for two KPIs, and 0.12376 for the hybrid, each at consensus.

The 2023 measure also separates these organizations by phi_s. At n = 6 consensus, direct accountability gives 2.0421, the single parity KPI gives 0.6807, the dual scorecard gives 0.6807, and the hybrid gives 2.7228.

For the dual scorecard, the two formalisms identify different units as its largest complex. At consensus under 2026, that complex contains units [0, 1, 2, 3, 4, 5]. Under 2023, it contains units [0, 1], with complex phi = 1.1807. In the 2023 result, the two indicators form the strongest integrated group and exclude all four workers.

| n | Direct phi_s | Single parity KPI phi_s | Dual KPI phi_s | Hybrid phi_s |
|---:|---:|---:|---:|---:|
| 6 | 0.4440 | 0.4440 | 0.4440 | 0.4440 |
| 12 | 0.8880 | 0.5004 | unresolved | 0.8880 |
| 16 | 1.1840 | 0.4076 | unresolved | 1.1840 |

The table above shows consensus under IIT 4.0 2026.

At n = 16 consensus, direct accountability gives phi_s = 1.1840 and the single parity KPI gives 0.4076. The KPI retains 34.4% of the direct value. The hybrid gives 1.1840. Its partition score is 0.01698, compared with 0.01132 for direct accountability and 0.00181 for the single parity KPI. The hybrid also uses more connections: 60 directed links between different units, compared with 32 for direct accountability and 30 for the single KPI.

The dual scorecard is more sensitive to the current state at the larger sizes. With two dissenting workers in different groups, its phi_s is 0.3902 at n = 12 and 0.3438 at n = 16. At n = 16, both worker dissent and KPI dissent give phi_s = 0.0000. Consensus and the mixed KPI and worker dissent remain unresolved at both larger sizes, because two specified states tie and resolving that tie requires a costly calculation of causal structures. The JSON retains the values before this tie resolution, separately from the final results.

## What majority compression and saturation change

Both the parity KPI and the majority KPI compress the workers into one bit. They differ in how often a change by one worker changes that bit. Across every possible assignment of worker states, flipping one worker changes the parity KPI in 100.0% of cases. The fraction of single worker flips that changes the majority KPI is 37.5% at n = 6, 24.6% at n = 12, and 20.9% at n = 16. This calculation enumerates all worker assignments and gives each equal weight.

The majority KPI gives zero whole system phi_s in 20 of its 20 evaluations. Smaller complexes can remain. At n = 6 under 2026, when two workers dissent, the largest complex contains units [0, 1, 3, 5], with complex phi = 0.1848.

Complete saturation gives zero whole system phi_s in 20 of 20 evaluations, and no complex is found in 20 of them. The saturated KPI ignores the workers, and each worker only copies the KPI, so no worker sends information back along a cycle.

The saturated hybrid control gives zero whole system phi_s in 20 of 20 evaluations. No complex is found in 20 of these evaluations, within the search scope described above. Horizontal peer links support integration while the KPI still responds to workers. In this model, that integration is lost when the KPI is captured and every worker continues to incorporate it through parity. Workers who stopped listening to the captured KPI would constitute a different organization, which this study does not test.

## What if each KPI remembers its previous value?

The supplementary check repeats the n = 6 whole system calculation after adding each responsive KPI's own previous state to its inputs. Worker rules stay the same. The table counts positive phi_s values across the five selected states, and the last column follows the order used in the tables above.

| Regime | Formalism | KPI without memory: positive | KPI with memory: positive | phi_s with memory |
|---|---|---:|---:|---|
| Single parity KPI | IIT_4_0_2026 | 5/5 | 3/5 | 0.4440, 0.0000, 0.0000, 0.4440, 0.4440 |
| Single parity KPI | IIT_4_0_2023 | 5/5 | 3/5 | 0.4445, 0.0000, 0.0000, 0.4445, 0.4445 |
| Single majority KPI | IIT_4_0_2026 | 0/5 | 0/5 | 0.0000, 0.0000, 0.0000, 0.0000, 0.0000 |
| Single majority KPI | IIT_4_0_2023 | 0/5 | 0/5 | 0.0000, 0.0000, 0.0000, 0.0000, 0.0000 |
| Dual KPI scorecard | IIT_4_0_2026 | 5/5 | 3/5 | 0.4440, 0.0000, 0.0000, 0.4440, 0.4440 |
| Dual KPI scorecard | IIT_4_0_2023 | 5/5 | 3/5 | 0.4445, 0.0000, 0.0000, 0.4445, 0.4445 |
| Hybrid KPI and peers | IIT_4_0_2026 | 5/5 | 3/5 | 0.4440, 0.0000, 0.0000, 0.4440, 0.4440 |
| Hybrid KPI and peers | IIT_4_0_2023 | 5/5 | 3/5 | 1.7779, 0.0000, 0.0000, 1.7779, 1.7779 |

Adding KPI memory changes whether whole system phi_s is positive in 12 of 40 comparisons. The finding that dissent preserves integration therefore depends in part on treating the KPI as a current summary of the workers.

## Limits of the comparison

The model assigns one binary state to each person or indicator and evaluates one transition. It includes neither learning nor strategic choice, and it uses a single noise level. Complete saturation also changes worker behavior, because workers copy the indicator. The saturated hybrid control changes only the KPI. Conclusions about the larger organizations are limited to the five selected states, the upper bound partition search, and the restricted search for complexes.

At n = 16 consensus, the responsive hybrid has phi_s = 1.1840, and saturating that same hybrid KPI gives phi_s = 0.0000.

## Reproduction

Run from the root of the repository:

```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_incentive_misalignment_goodhart_proxy_capture/run.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_incentive_misalignment_goodhart_proxy_capture
```
