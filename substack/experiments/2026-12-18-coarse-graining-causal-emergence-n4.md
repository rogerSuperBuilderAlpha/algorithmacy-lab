# Merging two redundant AI agents quadruples whole-system integration and brings the human back in

*Study: [`org_frontier/studies/coarse_graining_causal_emergence_n4/`](../../org_frontier/studies/coarse_graining_causal_emergence_n4/)*

When two AI sub-agents sit between a human decision-maker and an organizational outcome, does treating them as a single combined intermediary produce **causal emergence** — more integrated information ($\Phi$) at the macro level than at the micro level?

We tested this directly in exact IIT 4.0 across **180 networks** (45 four-node micro networks on $(H, A_1, A_2, O)$ and 135 exact three-node coarse-grained macro networks on $(H, A_{\text{macro}}, O)$ under `OR`, `AND`, and `XOR` lumping; **15,599 exact `sia()` calls**).

### The core finding: a split between whole-system and winning-complex emergence

At full coupling ($c = 1.0$) and 5% channel noise ($\epsilon = 0.05$), lumping two symmetric `AND`-rule AI sub-agents under an `AND` macro-map **quadruples full-system integration**:

- **Micro 4-node whole $(H, A_1, A_2, O)$:** $\Phi_{\text{full}} = 0.047140$ bits
- **Macro 3-node whole $(H, A_{\text{macro}}, O)$:** $\Phi_{\text{full}} = 0.188558$ bits (**4.00x**, $\Delta\Phi_{\text{full}} = +0.141419$ bits)

For majority-rule (`MAJ`) mediators, the contrast is even starker: the 4-node micro whole scores **0.000000 bits** at every noise level, while coarse-graining under `OR` or `AND` yields an irreducible 3-node triad scoring **0.084550 bits** at $\epsilon = 0.05$ (**0.109680 bits** at $\epsilon = 0.00$). Across all 135 macro networks, **38** exhibit strict full-system causal emergence ($\Delta\Phi_{\text{full}} > 0$).

Yet when we compare **winning complexes** ($\Phi_{\text{win}}$, where the micro system is allowed to shrink to a sub-complex), only **3 of 135** macro networks beat the micro winning complex — all at the noiseless corner $\epsilon = 0.00$ (`AND`/`AND`: $0.125000 \to 0.250000$; `MAJ`/`OR` and `MAJ`/`AND`: $0.069173 \to 0.109680$). Why? Because at $\epsilon = 0.05$, the micro `AND` network's winning complex is an internal sub-complex that **excludes the human completely** ($\Phi_{\text{win}} = 0.208929$, human inclusion **0.0%**).

### Coarse-graining pulls the human back into the winning complex

In every macro network with positive $\Phi$, the winning complex is the entire triad $(H, A_{\text{macro}}, O)$, so human inclusion jumps to **100.0%**:

- **`AND` rule ($c = 1.0, \epsilon = 0.05$):** Human inclusion rises from **0.0% to 100.0%** (+100.0 pp) under `AND`-lumping.
- **`MAJ` rule ($c = 1.0, \epsilon = 0.05$):** Human inclusion rises from **66.7% to 100.0%** (+33.3 pp) under `OR` or `AND`-lumping.
- **`XOR` rule ($c = 1.0, \epsilon = 0.05$):** Human inclusion stays at **100.0%** under `OR` or `AND`-lumping, while $\Phi$ drops from $0.416703$ to $0.231180$ bits because parity rules have no redundant micro-structure to merge.

### The wrong coarse-graining destroys everything

Lumping the two AI sub-agents with parity (`XOR`: $A_1 \oplus A_2$) collapses synchronized states $(0,0)$ and $(1,1)$ into the same macro state `0`. At $c = 1.0, \epsilon = 0.05$, `XOR` macro-lumping drives $\Phi_{\text{macro}}$ to **0.000000 bits** on every micro-rule (`AND`, `XOR`, and `MAJ`).

### What we logged upstream in PyPhi 4.0

Running on unmodified PyPhi 4.0 (`b78d0e342`, `0/77` files modified) reproduced **8** distinct upstream defects logged in `results/pyphi_audit.json`, including **67** `ConditionallyDependentError` rejections when passing exact coarse-grained $8 \times 8$ state-by-state macro TPMs directly to `pyphi.Network()`, **2,839** unclamped negative `sia.phi` values (down to `-2.321526`), **481** `StateUnreachableError` exceptions with pickle message doubling, and **124** raw C2 node-relabeling asymmetries (`0` clamped asymmetries).
