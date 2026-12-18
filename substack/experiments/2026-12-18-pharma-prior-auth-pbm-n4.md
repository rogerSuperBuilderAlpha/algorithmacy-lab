# When an insurer automates prior authorization, peer-to-peer appeals bring doctors back in—but still leave the AI outside the core

When a pharmacy benefit manager (PBM) puts an automated AI tool between a prescribing doctor and a medical director, who actually forms the decision-making core of the system?

We tested this in a four-node Integrated Information Theory (IIT 4.0) model using PyPhi: **Patient (`P`)**, **Prescribing Physician (`D`)**, **Automated Prior-Auth AI (`A`)**, and **Insurer/PBM Medical Director (`M`)**. We swept two governance levers across a 5 x 5 grid for three decision rules (`AND`, `XOR`, `MAJ`) at 5% channel noise (`eps = 0.05`), plus a noise sweep and deterministic anchors—123 unique four-node systems and 21,648 exact `sia()` calculations in total, with all three controls passing.

## 1. Full automation without appeal locks clinicians out—almost everywhere

When prior authorization is fully delegated to the AI with no peer-to-peer physician appeal (`a = 1.0, r = 0.0, eps = 0.05`):
- Under **`AND`** and **`XOR`**, the insurer–AI pair `{A, M}` is the sole winning complex on **100.0%** of positive-`Phi` states (4/4 for `AND`, 8/8 for `XOR`). Both the patient (`P`) and prescribing physician (`D`) drop to **0.0%** inclusion.
- Under **`MAJ`**, however, `{A, M}` wins **75.0%** (12/16) of states while the patient–physician pair `{P, D}` holds onto the remaining **25.0%** (4/16). Because our pre-registered threshold required at least 80% across all three rules, **H1 was refuted** by that majority-rule exception.

## 2. Peer-to-peer appeals restore doctors to 100%—without making a single four-part whole

Turning on full peer-to-peer physician appeal (`a = 1.0, r = 1.0, eps = 0.05`) immediately restores prescribing physician `D` inclusion to **100.0%** across all three rules (**H2 supported**), and whole-system `Phi_4` rises to `0.196381` bits under `XOR` and `0.047140` bits under `AND`.

Yet our third prediction (**H3**) was also **refuted**: at full appeal `(a = 1.0, r = 1.0)`, **0.0%** of states produce a unique four-node `{P, D, A, M}` complex under any rule. Once the doctor can appeal directly to the medical director, the human clinical core (`{P, D, M}` or `{P, D}`) integrates more tightly on its own than the four-node system that includes the AI.

Where does genuine four-node integration actually appear? Only at *partial* appeal: at `a = 1.0, r = 0.75`, `XOR` peaks at `0.217028` bits with **25.0%** unique four-node wins (and `AND` reaches **11.11%**). Under `MAJ`, a unique four-node complex never forms anywhere on the 25-cell grid (**0.0%**).

## 3. Rule ordering and noise decay hold cleanly

- Across the 75-cell main grid (`eps = 0.05`), mean clamped `Phi_4` strictly orders **`XOR (0.045576) > AND (0.022074) > MAJ (0.004588)`** bits (**H4 supported**).
- Raising channel noise from `eps = 0.01` to `0.50` decays `Phi_4` monotonically to `0.0` across all three rules on both lock-in and appeal anchors (**H5 supported**).

## 4. Eight upstream PyPhi 4.0 issues reproduced along the way

Following our standing lab rule to audit PyPhi during every run (with `site-packages/pyphi/` untouched, verified by identical pre/post SHA-256), we reproduced **8 of 9** targeted upstream PyPhi 4.0 issues (**H6 supported**), including **4,333** negative raw `sia.phi` calls (min `-3.129337` bits), a **26.03x** slowdown under `cm=None` and **114.34x** slowdown from a single `1e-9` ghost edge, **59/75** networks mutated by `sbn2sbs -> sbs2sbn` round-trip drift (**186** false edges), **40/144** singleton returns and **8/144** relabeling flips in `maximal_complex()`, and **32/63** asymmetric matrices from `_cut_matrices(4, symmetric=True)`.

Full code, exact CSV/JSON outputs, and audit reproducers live in [`studies/algorithmic_pharmaceutical_formulary_pbm_n4/`](../../studies/algorithmic_pharmaceutical_formulary_pbm_n4/).
