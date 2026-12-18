# O03 construct boundary — findings

A pre-registered exact IIT-4.0 study testing the construct boundary between **algorithmacy**
(irreducibly triadic coordination: whole-system `Φ_MIP > 1e-9` over reachable states and maximal
complex `{W, S, C}`) and **directive algorithmic management** (a two-sided command hub `W' = S, C' = S`).
381 3-party Boolean and stochastic coordination systems were evaluated with PyPhi pinned at `b78d0e342`
(`/workspace/obgs-venv/bin/python`, stub `graphillion` disclosed). Both validation controls passed
(`C1 PASS`, `C2 PASS`). **Four of seven pre-registered hypotheses were supported and three were refuted**
(`tally: H1 R, H2 S, H3 S, H4 R, H5 S, H6 R, H7 S`). Every refutation sharpened the boundary.

Reproduce full run: `python -m org_frontier.studies.o03_construct_boundary.study`
Fast CI check: `python -m org_frontier.studies.o03_construct_boundary.study --quick`

## Headline result (H7 supported): algorithmacy and directive management are not equivalent

In 3-party Boolean models, the exact IIT-4.0 algorithmacy predicate (`Φ_MIP > 0` and full `{W, S, C}` core)
is **strictly non-equivalent** to directive algorithmic management (Family D2):

- **Directive control is not necessary for algorithmacy:** **56** non-directive joint-determination systems
  across `ND-Auto` (36/100), `ND-Peer` (12/100), and `ND-Cycle-Joint` (8/10) achieve `Φ_MIP > 0` with full
  core `{W, S, C}` without `W' = S, C' = S` command. Including pure routed cycles (`ND-Cycle-Pure`, 8/8),
  64 non-directive arrangements are irreducibly triadic with full core.
- **Directive control is not sufficient for algorithmacy:** **10 of 16** two-sided directive command hubs
  (`D2`) collapse to `Φ_MIP = 0` and fail to form a `{W, S, C}` core.

| Family | Description | Systems | `max Φ_whole > 0` | `any_full_core` | `best_core == {W,S,C}` | Max `Φ` |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| **D2** | Two-sided directive hub (`W'=S, C'=S, S'=f(W,C)`) | 16 | 6 | 6 | 6 | 2.000000 |
| **D1a** | One-sided binding (`W'=S, C'=±W, S'=f(W,C)`) | 20 | 20 | 20 | 16 | 2.000000 |
| **D1b** | One-sided binding (`W'=S, C'=h(W,C), S'=f(W,C)`) | 100 | 60 | 44 | 20 | 2.000000 |
| **ND-Auto** | Autonomous strict mediation (no `W↔C`, `W'=g(W,S), C'=g(C,S)`) | 100 | 48 | 40 | 36 | 2.000000 |
| **ND-Peer** | Direct peer + co-determining third (`W'=g(C,S), C'=g(W,S)`) | 100 | 92 | 44 | 12 | 6.000000 |
| **ND-Cycle-Pure** | Pure copy/negation cycles (`W'=±C, S'=±W, C'=±S`) | 8 | 8 | 8 | 8 | 2.000000 |
| **ND-Cycle-Joint** | Joint-determination routed cycles (`W'=C, C'=S, S'=f(W,C)`) | 10 | 10 | 10 | 8 | 2.000000 |

## What the three refutations revealed

### 1. H1 refuted — parity directive gates survive synchronization (`6/16` D2 triadic, not `4/16`)

We predicted only the 4 symmetric conjunctive/disjunctive directive gates (`AND, OR, NAND, NOR`) would survive
directive synchronization (`W = C` on reachable states) and that `XOR` and `XNOR` would collapse. In fact,
**6 of 16** D2 systems are triadic with full core `{W, S, C}`: `AND, OR, NAND, NOR` (`Φ = 2.000000`) **and**
`XOR, XNOR` (`Φ = 0.500000`). Although reachable states have `W = C`, IIT-4.0 cause-effect repertoires evaluate
counterfactual interventions on `W` and `C` independently; `XOR` and `XNOR` remain sensitive to both parties.
All **4 asymmetric joint gates** (`W∧¬C, ¬W∧C, ¬W∨C, W∨¬C`) and all **6 constant/unilateral gates** collapse
to `Φ = 0` (`10/16` collapsed).

### 2. H4 refuted — adding a direct peer channel crowds `S` out of the major complex (`12/100` ND-Peer vs. `36/100` ND-Auto)

We predicted `ND-Peer` (direct `W ↔ C` channel plus co-determining third `S`) would produce `> 50/100` full-core
triads. Instead, **92/100** `ND-Peer` systems have `max Φ_whole > 0` and **44/100** have `{W, S, C}` as the maximal
complex in at least one state, but only **12/100** have `{W, S, C}` as the global highest-`Φ` core (reaching
`Φ = 6.000000` for `AND/AND`, `OR/OR`, `NAND/A_AND_NOT_B`, `NOR/A_OR_NOT_B`, and `Φ = 1.5–2.0` for `XOR/XNOR`
pairings). When `W` and `C` coordinate directly, the `{W, C}` dyad frequently achieves higher `Φ` than the full
triad and excludes `S` from the major complex. By contrast, in **`ND-Auto`** (no direct `W ↔ C` edge, neither
party commanded by `S`), **36/100** systems have full core `{W, S, C}`—including **10/10** joint gate rules when
party autonomy is `XOR` or `XNOR` (`H3` supported).

### 3. H6 refuted in part — directive control destroys asymmetric-veto `Φ` completely, but reduces `XOR` by 3x rather than >5x

In the stochastic directive-control sweep (`g_ND = XOR`, `ε = 0.01`, `α ∈ [0, 1]` mixing non-directive peer+gate
toward directive command `W'=S, C'=S`):

- **Conjunctive gate (`W ∧ C`):** preserves triadic `Φ` across the sweep (`α=0: 1.912460` -> `α=1: 1.898808`,
  full core `{W, S, C}` at both ends; exact `ε=0`: `2.000000 -> 2.000000`).
- **Asymmetric veto gate (`W ∧ ¬C`):** **increasing directive control collapses triadic `Φ` monotonically to zero**
  (`α=0: 1.912460` with full core `{W, S, C}` -> `α=0.1: 0.730099` -> `α=0.25: 0.420078` -> `α=0.5: 0.202506` ->
  `α=0.75: 0.184905` -> `α=0.9: 0.071059` -> `α=1.0: 0.000000`; exact `ε=0`: `2.000000 -> 0.000000`).
- **Parity gate (`W ⊕ C`):** directive control drops `Φ` by **3.03x** (`α=0: 1.477798` -> `α=1.0: 0.487773`;
  exact `ε=0`: `1.500000 -> 0.500000`), missing H6's `> 5x` threshold because parity survives at `Φ = 0.5`.

## Scope questions resolved (H2 and H5 supported)

- **One-sided binding (`D1`, H2 supported):** `16/20` systems in `D1a` (`W'=S, C'=±W, S'=f(W,C)`) and `20/100` in
  `D1b` (`W'=S, C'=h(W,C), S'=f(W,C)`) — **36/120** total — achieve `Φ_MIP > 0` with full core `{W, S, C}`.
  Within exact IIT-4.0 Boolean models, one-sided binding is not structurally excluded from the triadic form.
- **Joint-determination routed cycles (`ND-Cycle`, H5 supported):** All **8/8** pure copy/negation cycles and
  **8/10** joint-determination routed cycles (`W'=C, C'=S, S'=f(W,C)`, where `S` never directly binds `W`)
  achieve full core `{W, S, C}` (`OR, NOR, XOR, XNOR` at `Φ = 2.000000`; the 4 asymmetric gates at
  `Φ = 0.415037`; only `AND` and `NAND` yield best core `{S, C}` despite `any_full_core = True`).

## Limits

These results establish formal non-equivalence on 3-party Boolean and stochastic TPM models of coordination.
They do not validate human behavioral competence or field coding (which `O03_CONSTRUCT_BOUNDARY.md` keeps
separate from model verdicts).

## PyPhi upstream issue audit (standing rule)

Running this study surfaced **three concrete upstream PyPhi issues** in installed PyPhi (`b78d0e342`,
`pyphi/new_big_phi/__init__.py`):

1. **Dead-code bug in `sia()` (`pyphi/new_big_phi/__init__.py:345-357`):** Inside `if partitions is None:`,
   line 347 checks `if partitions == "GENERAL":` instead of `if partition_scheme == "GENERAL":`. Because
   `partitions` is guaranteed `None` there, `is_disconnecting_partition` never executes; on a 3-node network
   `partition_scheme="GENERAL"` evaluates 64 unfiltered partitions instead of the 47 disconnecting partitions.
2. **Permutation-symmetry-breaking negative `sia.phi` (`pyphi/new_big_phi/__init__.py:381-394`):** Because
   `MapReduce` uses `shortcircuit_func=utils.is_falsy` (which stops on the first partition with `phi <= 0`),
   exact `W ↔ C`-symmetric stochastic TPMs return different negative `sia.phi` values on mirror states:
   e.g., `Graded:AND:a=0.25` (`ε=0.01`) has 4 negative cuts with true minimum `-0.467089009367`, yet `sia`
   returns `-0.145246009584` at `(1,1,0)` and `-0.467089009367` at `(0,1,1)`.
3. **Silent tie-dropping in `maximal_complex()` (`pyphi/new_big_phi/__init__.py:578-582`):** `maximal_complex`
   uses Python's `max(...)` without recording ties (unlike `sia`), silently returning the first tied complex in
   generator order. On `Graded:XOR:a=0.90` (`ε=0.01`, `W ↔ C`-symmetric), both `('S','C')` and `('W','S')` tie
   at `0.676390497105` at states `(1,0,0)` and `(0,0,1)`, yet `maximal_complex` returns `('S','C')` on both.
