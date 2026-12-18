# When an AI Prior-Art Screener Enters Patent Examination, an Appeal Board Is Not Enough to Keep Everyone in the Room

*Study: [`studies/algorithmic_patent_examination_prior_art_n4/`](../../studies/algorithmic_patent_examination_prior_art_n4/FINDINGS.md) · Exact IIT 4.0 (`PyPhi b78d0e342`) · 111 systems, 18,392 sweep `sia()` calls*

Patent offices are adopting AI prior-art search and screening tools to help examiners handle growing claim volumes. The standard governance answer is straightforward: keep a human examiner in the loop, and give the inventor a strong appeal and amendment channel before an administrative board.

We tested that design directly as a four-party causal system—**Inventor (`I`)**, **Patent Examiner (`E`)**, **AI Prior-Art Screener (`A`)**, and **Appeal Board (`B`)**—using exact Integrated Information Theory 4.0 (`Φ`) across `111` networks. We swept two levers from `0.0` to `1.0`: **AI screening deference (`s`)** and the **applicant appeal/amendment channel (`r`)**, under three coordination rules: conjunctive agreement (`AND`), adversarial contrast (`XOR`), and three-input majority vote (`MAJ`).

Before running a single PyPhi call, we committed six falsifiable hypotheses (`H1`–`H6`). Three held and three broke—and the three that broke tell the real story.

---

## What Happens When You Close One Door

First, we checked the two pure boundary designs at baseline channel noise (`eps = 0.05`):

- **Full AI deference, no appeal channel (`s = 1.0, r = 0.0`):** The Inventor is pushed completely out of the causal core—`0.0%` inclusion across `AND`, `XOR`, and `MAJ`. We predicted the remaining office loop `{E, A, B}` would form a unified 3-node triad on at least `75%` of active states across all three rules (`H1`). That failed. Only `XOR` formed a unique `{E, A, B}` triad (`100.0%`, `8/8` positive states). Under `AND` (`14.3%`, `2/14`) and `MAJ` (`0.0%`, `0/12`), the institutional loop split into dyads, led by the Examiner–Board pair `{B, E}`.
- **No AI deference, full appeal channel (`s = 0.0, r = 1.0`):** The exact mirror happened. The AI Screener dropped to `0.0%` inclusion across all three rules, as expected, but the human triad `{I, E, B}` held together on `100.0%` (`8/8`) of positive states only under `XOR`—collapsing to `14.3%` (`2/14`) under `AND` and `0.0%` (`0/12`) under `MAJ` (`H2` refuted).

Even when an institution excludes an outsider cleanly, consensus-like rules (`AND`, `MAJ`) rarely bind the remaining three parties into a single irreducible triad. They fall back to two-party pairs.

---

## Does a Full Appeal Channel Bind All Four Parties Together?

Next, we turned both levers all the way up (`s = 1.0, r = 1.0, eps = 0.05`): full AI screening deference paired with a full applicant appeal and amendment channel. All four nodes are strongly connected in the wiring diagram.

We predicted (`H3`) that Inventor inclusion would recover to at least `50%` across all three rules, with at least one rule reaching `50%` unique 4-node binding while `MAJ` stayed below `25%`. Again, the data surprised us:

| Rule at `(s = 1.0, r = 1.0, eps = 0.05)` | Mean `Φ_4` (bits) | Inventor `I` Inclusion (any) | Unique 4-Node `{I,E,A,B}` | Top Winning Core |
|---|---:|---:|---:|---|
| **`XOR`** (adversarial contrast) | `0.416703` | `100.0%` | `100.0%` (`8/8`) | `{I, E, A, B}` |
| **`AND`** (conjunctive agreement) | `0.094279` | `53.8%` (`7/13`) | `0.0%` (`0/13`) | `{B, I}` (`38.5%`) |
| **`MAJ`** (majority vote) | `0.000000` | `44.4%` (`4/9`) | `0.0%` (`0/9`) | `{B, E}` (`33.3%`) |

`H3` was refuted because under `MAJ`, Inventor inclusion recovered to only `44.4%`—and `MAJ` never produced a positive 4-node `Φ_4` anywhere on the entire 5×5 grid. Under `AND`, even though the Inventor rejoined over half of active states, the system never formed a unique 4-node complex (`0/25` cells across the entire grid). Only `XOR`—where each party's disagreement actually flips the downstream state—bound all four actors into a single irreducible core (`4/25` grid cells, peaking at `100.0%` at `(1.0, 1.0)`).

Across all 25 `(s, r)` grid cells at `eps = 0.05`, mean 4-node integration ordered cleanly as **`XOR (0.055372 bits) > AND (0.017642 bits) > MAJ (0.000000 bits)`** (`H4` supported), and all `6/6` noise sweeps from `eps = 0.01` to `0.50` decayed monotonically to `0.0` (`H5` supported).

---

## Seven Upstream PyPhi 4.0 Issues Caught Along the Way

Following our standing lab rule to audit PyPhi itself during real experiments, we logged **7 of 8** probed upstream issues on unmodified PyPhi `b78d0e342` (`H6` supported; full details and `file:line` reproducers in `results/pyphi_audit.json`):

- **`4,185` negative `sia.phi` values** out of `18,392` sweep calls, reaching `-4.930333` bits (`pyphi/new_big_phi/__init__.py:297-413`).
- **`254` false edges** injected into `ExplicitTPM.infer_cm()` across `68/75` main-grid networks after a `sbn2sbs → sbs2sbn` round-trip due to `1.11e-16` floating-point drift (`pyphi/convert.py:278-391`, `pyphi/tpm.py:478-488`).
- **`16.866×` slowdown** and `1.111812` bits of `sia.phi` drift when passing `cm=None` instead of an explicit structural connectivity matrix (`pyphi/network.py:58-75`).
- **`40/64` 1-node singleton complexes** returned by `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`).
- `ExplicitTPM.conditionally_independent()` crashing with a shape-broadcast `ValueError` on valid 2D state-by-node TPMs (`pyphi/tpm.py:329-347`).
- `NullPhiStructure` omitting `.node_indices` on zero-`Φ` states (`pyphi/new_big_phi/__init__.py:519-526`).
- `StateUnreachableError` duplicating its error message when unpickled across `multiprocessing.Pool` workers (`pyphi/exceptions.py:13-19`).

---

## Takeaway

Wiring an appeal board into an AI-assisted patent office is not enough on its own to make the four-party process hang together. Under majority voting or conjunctive sign-off, the Inventor can sit inside the formal flowchart while the actual causal core breaks into two-party fragments—or stays inside the Examiner–Board pair. Only when the decision rule preserves real adversarial sensitivity (`XOR`) does the full four-party examination system integrate as a whole.
