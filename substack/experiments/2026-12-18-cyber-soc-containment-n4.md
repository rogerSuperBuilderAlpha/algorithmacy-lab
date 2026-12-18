# When Autonomous Cyber Containment Locks Out the Analyst—and When a Human Veto Actually Works

Security operations centers are handing more of incident response to autonomous SOAR and EDR engines. When an endpoint looks compromised, the software can isolate the host or revoke credentials in seconds, reporting straight up to executive incident command.

That raises a basic coordination question: when autonomous containment is switched on, does the security team still function as one four-party unit—Service Owner (`O`), Tier-2 Security Analyst (`H`), Autonomous SOAR/EDR Engine (`A`), and CISO / Incident Commander (`C`)—or does it collapse into a closed machine–executive pair that leaves the humans on the outside? And if you add a human-in-the-loop veto, does it actually put the team back together?

We tested this directly using exact Integrated Information Theory (IIT 4.0) calculations in PyPhi (`b78d0e342`) across **135 network configurations** and **23,760 exact `sia()` evaluations** in [`org_frontier/studies/algorithmic_cyber_soc_incident_response_n4/`](../../org_frontier/studies/algorithmic_cyber_soc_incident_response_n4/FINDINGS.md). All three controls passed, and all six pre-registered hypotheses were supported.

---

## 1. Without a Veto, Autonomous Containment Captures the Core Early

We swept automated containment delegation `a` from `0.0` (traditional human SOC) to `1.0` (full autonomous containment) and human-in-the-loop veto `v` from `0.0` to `1.0` across three decision rules: consensus (`AND`), difference-sensitive review (`XOR`), and majority (`MAJ`), at baseline noise `eps = 0.05`.

When the analyst has no veto (`v = 0.0`), the SOAR engine and CISO (`{A, C}`) do not wait for full automation to take over:

- Under **`XOR`** and **`MAJ`**, `{A, C}` already wins **100.0%** of positive states at halfway delegation (`a = 0.50`), dropping both the Tier-2 Analyst (`H`) and the Service Owner (`O`) to **0.0%** inclusion.
- Under **`AND`**, `{A, C}` reaches **87.5%** at `a = 0.50` and **100.0%** by `a = 0.75`.
- At full autonomous containment without veto (`a = 1.0, v = 0.0`), `{A, C}` is the unique winning complex on **16/16 (100.0%)** of positive states across all three rules, with **0.0%** inclusion for both `O` and `H`.

The analyst and the service owner are still receiving alerts and isolation commands, so on an org chart they look connected. Causally, however, they have become pure sinks: nothing they do feeds back into the engine–commander core.

---

## 2. A Human Veto Brings the Analyst Back—But Rarely Restores a Four-Party Whole

What happens when we keep full autonomous containment (`a = 1.0`) and turn on a full human-in-the-loop veto (`v = 1.0`)?

Every rule restores the Tier-2 Security Analyst (`H`) above 50% inclusion:
- **`XOR`:** `H = 100.0%` (8/8 positive states)
- **`MAJ`:** `H = 55.6%` (5/9 positive states)
- **`AND`:** `H = 53.8%` (7/13 positive states)

But look at whether the four roles actually fuse into one four-node complex `{O, H, A, C}`:

| Rule at `(a=1.0, v=1.0, eps=0.05)` | Mean `Φ_4` (bits) | Unique 4-node `{O,H,A,C}` | `O` (Service Owner) Inclusion | Winning Sub-Complexes |
|---|---:|---:|---:|---|
| **`XOR`** | **0.436225** | **100.0% (8/8)** | **100.0%** | `OHAC: 8` |
| **`AND`** | 0.086841 | **0.0% (0/13)** | 38.5% | `AC: 6, OHC: 5, HA: 2` |
| **`MAJ`** | 0.000000 | **0.0% (0/9)** | 22.2% | `AC: 4, HA: 3, OHC: 2` |

Under **`AND`** and **`MAJ`**, giving the analyst a veto prevents total machine–executive capture, but it does **not** create a unified four-party system. The system fragments state by state into competing two- and three-node pockets (`{A, C}`, `{O, H, C}`, `{H, A}`), and the Service Owner (`O`) is still left outside the core most of the time.

Only **`XOR`**—where each party's disagreement genuinely flips the containment outcome—unifies all four roles into a single irreducible `{O, H, A, C}` complex on 100% of positive states. Across the entire 75-cell main grid, mean clamped `Φ_4` strictly orders **`XOR (0.076064 bits) > AND (0.032722 bits) > MAJ (0.000612 bits)`**, and across all six noise-sweep curves (`eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`), `Φ_4` decays smoothly and monotonically to `0.0` at `eps = 0.50`.

---

## 3. What We Logged Upstream for PyPhi 4.0

Following our standing practice of auditing PyPhi during real experimental runs, we reproduced **8/8** concrete upstream issues in PyPhi `b78d0e342` on these Cyber SOC networks (full reproducers and `file:line` locations in [`results/pyphi_audit.json`](../../org_frontier/studies/algorithmic_cyber_soc_incident_response_n4/results/pyphi_audit.json)):

- **3,588 negative raw `sia.phi` calls** (down to `-1.494593` bits), paired with 44 raw node-relabeling asymmetries up to `1.111812` bits.
- **`20.32x` slowdown** (and `0.661528`-bit raw `phi` drift) when `cm=None` defaults to a dense all-ones connectivity matrix.
- **`20.87x` slowdown** from a single `1e-9` floating-point perturbation injecting 3 ghost edges into `ExplicitTPM.infer_cm()`.
- **`73/75` networks mutated** (`273` false edges injected into `infer_cm()`) by `2.22e-16` float drift from `sbn2sbs -> sbs2sbn` round-tripping.
- **`maximal_complex()`** returning **21** one-node singletons and flipping tied winners on **10/96** states under node relabeling, plus returning `NullPhiStructure` without `.node_indices` on zero-`Φ` states.
- **`ExplicitTPM.conditionally_independent()`** raising `ValueError` on valid 2D state-by-node TPMs, and **`StateUnreachableError`** doubling its message text across `pickle`.

---

## Practical Takeaway

A "human-in-the-loop" checkbox on an autonomous cyber containment pipeline is not enough by itself. Without a veto, autonomous SOAR/EDR delegation locks the analyst and service owner out of the decision core by halfway delegation. Even with a full veto, if the escalation logic works like a threshold or majority vote, the service owner remains marginalized and the team fragments into sub-loops. Keeping all four roles genuinely integrated requires a decision rule where disagreement from the analyst and service owner actually changes the containment outcome.
