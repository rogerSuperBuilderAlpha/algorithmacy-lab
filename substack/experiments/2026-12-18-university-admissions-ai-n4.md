# Holistic Review Rescues Applicants from Algorithmic Screening, But Only Difference-Sensitive Review Unifies the Committee

*Exact IIT 4.0 study of a 4-actor university admissions system (`S`, `O`, `A`, `F`) across 123 networks and 20,701 exact `sia` evaluations.*

Universities increasingly pair automated application scorers with holistic faculty review committees. The promise is simple: let an algorithm filter high-volume metrics, and let a faculty committee pull up strong applicants whose context a score misses.

We tested that promise directly using exact Integrated Information Theory 4.0 (`pyphi.new_big_phi.sia()`) on a 4-node binary admissions model:
- **Applicant (`S`)** — submits holistic context and portfolio signals
- **Admissions Officer (`O`)** — first-reader evaluating the dossier
- **Automated Application Scorer (`A`)** — algorithmic GPA/test predictor
- **Faculty Committee (`F`)** — conducts holistic pull-up overrides and rubric calibration

We swept automated filtering weight `a in {0.0, 0.25, 0.5, 0.75, 1.0}` against holistic committee pull-up `h in {0.0, 0.25, 0.5, 0.75, 1.0}` across three aggregation rules (`AND`, `XOR`, `MAJ`) at `eps = 0.05`, plus noise sweeps (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`) and deterministic corners (`eps = 0.0`). All hypotheses (`H1-H6`) and controls (`C1-C3`) were pre-registered before running PyPhi.

## 1. Automated Filtering Locks Out Both Applicants and Faculty Early

Without holistic pull-up (`h = 0.0`), the Admissions Officer and Automated Scorer close into a self-reinforcing `{O, A}` loop. By `a = 0.75`, `{O, A}` uniquely wins `100.00%` of states across all three rules, expelling both Applicant `S` (`0.00%`) and Faculty Committee `F` (`0.00%`). At `(a = 1.0, h = 0.0)`, whole-system `Phi_4` is `0.000000` bits and `{O, A}` holds `1.671429` bits of isolated dyadic integration.

## 2. Holistic Pull-Up Brings Humans Back—But Fractures `AND` and `MAJ` Committees

Adding full holistic pull-up under full automation `(a = 1.0, h = 1.0, eps = 0.05)` restores both `S` and `F` above `50%` inclusion in all three rules (`H2` supported):
- **`XOR`:** `S = 100.00%`, `F = 100.00%`, unique 4-node `{S, O, A, F}` wins = `50.00%` (`mean Phi_4 = 0.416703` bits; `100.00%` at `eps = 0.0`).
- **`AND`:** `S = 68.18%`, `F = 81.82%`, unique 4-node wins = `0.00%` (`mean Phi_4 = 0.047140` bits). Instead of unifying, the system splits into competing dyads: `63.64%` `{S, F}`, `18.18%` `{O, A}`, `9.09%` `{O, F}`.
- **`MAJ`:** `S = 60.00%`, `F = 80.00%`, unique 4-node wins = `0.00%` (`mean Phi_4 = 0.094279` bits), splitting `40.00%` `{S, F}`, `20.00%` `{O, A}`, `20.00%` `{O, F}`, `20.00%` `{S, O, F}`.

Across the entire 75-cell main grid, mean clamped `Phi_4` strictly orders `XOR (0.043419) > AND (0.012696) > MAJ (0.009824)` bits (`XOR / MAJ = 4.42x`, `H4` supported).

## 3. One Pre-Registered Hypothesis Refuted: Noise-Assisted Majority Review

We pre-registered `H5` expecting all 9 noise-sweep curves to decay monotonically to `0.0` at `eps = 0.50`. Eight of nine did—and all nine hit `0.0` at `eps = 0.50`—but the pure human majority-vote triad `(a = 0.0, h = 1.0, MAJ)` **refuted** `H5`. At `eps = 0.0`, majority voting locks into consensus fixed points with `mean max Phi = 0.000000` bits. Adding moderate judgment noise *increases* integration: `0.137861` (`eps = 0.01`) -> `0.144067` (`0.05`) -> **`0.147779` bits (`0.15`)**, before falling to `0.110633` (`0.30`) and `0.000000` (`0.50`). A little interpretive noise breaks consensus lock-in in a majority-vote committee.

## 4. Standing PyPhi 4.0 Upstream Audit

All `9/9` PyPhi 4.0 (`b78d0e342`) audit probes reproduced while all `77` PyPhi files stayed byte-for-byte untouched on disk, including `3,518` raw negative `sia.phi` calls (min `-2.195871` bits), `40` raw relabeling asymmetries up to `0.885991` bits, `74/75` networks mutated by `sbn2sbs -> sbs2sbn` drift (`380` false edges), and a `29.77x` slowdown from `cm=None`.

*Full code, pre-registration, and exact JSON results: [`org_frontier/studies/algorithmic_university_admissions_holistic_n4/`](../../org_frontier/studies/algorithmic_university_admissions_holistic_n4/).*
