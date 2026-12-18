# When Automated Desk-Reject Expels Both the Author and the Referee

Academic journals increasingly rely on automated screening tools to filter submissions for scope, plagiarism, papermill signatures, and basic integrity before a manuscript ever reaches a peer referee. The promise is speed and cleaner editorial queues. The structural risk is harder to see: when an editor delegates desk screening to an algorithm without a strong referee override loop, who is actually part of the decision system?

To test this directly, we built a 4-node Integrated Information Theory (IIT 4.0) model of journal peer review in [`org_frontier/studies/algorithmic_journal_peer_review_triage_n4/`](../../org_frontier/studies/algorithmic_journal_peer_review_triage_n4/): Author (`U`), Handling Editor (`E`), Automated Desk-Reject Screener (`A`), and Peer Referee (`R`). We swept desk-triage automation (`a` from `0.0` to `1.0`) against editorial/referee override (`r` from `0.0` to `1.0`) across three local decision rules (`AND`, `XOR`, `MAJ`) and six noise levels, running **135 unique networks** and **22,574 exact PyPhi 4.0 `sia()` evaluations**.

## 1. Automation Expels Author and Referee Before Reaching 100%

When editorial and referee override is turned off (`r = 0.0`, `eps = 0.05`), shifting triage from manual to automated drives a sharp boundary shift. At `a = 0.0`, the handling editor and author form a human dyad `{U, E}` (`U = 100%`, `A = 0%`, `R = 0%`). By `a = 0.75`—well before full automation—all three decision rules snap completely to the algorithmic-editorial dyad `{E, A}`, driving both Author `U` and Peer Referee `R` to **0.00% inclusion** and collapsing 4-node integration `Φ_4` to **0.000000 bits**.

At `(a = 1.0, r = 0.0)`, `{E, A}` uniquely wins **100% of all positive-$\Phi$ states** (`4/4` for `AND`, `8/8` for `XOR`, `4/4` for `MAJ`). Strictly speaking, this refuted our pre-registered `H1` because we had set the bar at `16/16` of *all* states, whereas symmetric 2-node rules only produce positive `Φ` on states consistent with the shared rule. The institutional mechanism—complete expulsion of `U` and `R` once automation crosses `0.75`—held without exception.

## 2. Override Brings Humans Back, But the Decision Rule Decides Whether the System Unifies

Restoring full editorial and referee override at `(a = 1.0, r = 1.0, eps = 0.05)` brings both Author `U` and Peer Referee `R` back above 50% inclusion across every rule (`H2` supported): `100.00%` under `XOR` and `AND`, and `83.33%` under `MAJ`.

Yet the three decision rules integrate the four actors very differently:

- **`XOR` (complementary, non-redundant checks):** Unifies all four actors `{U, E, A, R}` on **16/16 (100.00%)** of states with `mean Φ_4 = 2.262697` bits.
- **`AND` (strict unanimous gatekeeping):** Integrates all four actors on its single positive-$\Phi$ state (`1/1`, `(1, 1, 1, 1)`, just **6.25%** of all states; `mean Φ_4 = 0.188558` bits). Because that single positive state was a 4-node win (`100%` of positive states), it technically refuted our pre-registered `H3` bar (`< 50%` of positive states), even though 15 of 16 states had zero integration.
- **`MAJ` (majority voting):** Fractures into competing sub-coalitions—`{U, E, A, R}` (2 states), `{E, A}` (1), `{U, R}` (1), and ties between `{E, A}` and `{U, R}` (2)—yielding only **33.33%** (`2/6` positive states) unique 4-node wins and `mean Φ_4 = 0.158807` bits.

Across the full 75-cell main grid, mean 4-node integration strictly ordered **`XOR (0.135086) > AND (0.030055) > MAJ (0.007045)` bits** (`H4` supported).

## 3. A Surprise in Traditional Peer Review: Noise Breaks Consensus Lock-In

We expected noise to always reduce integration (`H5`). Eleven of twelve noise curves did decay smoothly to `0.0` at `eps = 0.50`. The one exception was traditional 3-node peer review under majority vote—`(a = 0.0, r = 1.0, MAJ)`—which refuted `H5`. At zero noise (`eps = 0.0`), majority voting locks `{U, E, R}` into unanimous consensus attractors with **0.000000 bits** of integration. Adding small execution noise breaks that lock-in: `mean max Φ` rises to `0.137861` bits at `eps = 0.01`, `0.144067` at `0.05`, and peaks at **0.147779 bits** at `eps = 0.15` before falling to `0.110633` (`0.30`) and `0.000000` (`0.50`). A little friction keeps a majority-rule review committee from freezing.

## 4. What Our Experiment Caught Inside PyPhi 4.0

Following our standing rule to audit the instrument after every run, we reproduced **9/9 upstream PyPhi 4.0 defects** (`H6` supported, logged in `results/pyphi_audit.json` with exact `file:line` locations). Most notably, reversing the node labels `(U, E, A, R) -> (R, A, E, U)` on an exactly isomorphic TPM (`max |ΔTPM| = 0.0`) flipped clamped `Φ` on subsystem `{U, R}` by **0.876872 bits** (`+0.876872` vs `-0.012264` → `0.0`) in `(1.0, 1.0, MAJ, 0.05)`, alongside 4,780 negative raw `sia.phi` calls, 74/75 `infer_cm()` round-trip mutations (246 false edges), a `19.92×` `cm=None` slowdown, and live `StateUnreachableError` pickle message doubling inside `ProcessPoolExecutor`.

Every number in this post is reproducible in under 10 seconds via `ci/reproduce.py journal-peer-review-triage-n4-quick`.
