# Does Connecting Two Platforms Actually Connect Their Users?

When people argue for federated social networks—ActivityPub, Bluesky relays, open protocols—the pitch is straightforward: tear down the walled gardens, connect the servers, and users on different instances will finally share one integrated public square.

We tested that claim on an exact 5-node Integrated Information Theory (IIT 4.0) model: two users (`U1`, `U2`), their two servers (`S1`, `S2`), and a shared protocol relay (`R`). We swept 33 exact systems across walled-garden isolation, relay-mediated federation (`S1 <-> R <-> S2`), direct peer-server federation (`S1 <-> S2`), and hybrid federation, under three message-propagation rules (`AND`, `XOR`, `MAJ`) at 5% channel noise ($10{,}368$ exact `sia` evaluations, 209.1 seconds).

## Connecting the servers usually creates a server club that leaves users out

In a walled garden ($f = 0, p = 0$), the network fractures cleanly: 100% of integrated states live inside local user–server silos (`{U1, S1}` or `{S2, U2}`), with 0% cross-instance user co-inclusion and 0% relay participation.

Turn on relay-mediated federation ($f > 0, p = 0$) and something surprising happens under both `AND` and `MAJ`: **cross-instance user co-inclusion stays at 0.0% across every single coupling strength.** Instead of uniting `U1` and `U2` into a 5-node whole, raising the relay coupling pulls integration out of the local user–server pairs and locks it inside an **infrastructure-only core** (`{S1, R, S2}`, excluding both users). At full relay coupling ($f = 1.0$), infrastructure capture hits **28.1%** under `AND` and **56.2%** under `MAJ`, while full 5-node integration stays at **0.0%**.

Cutting out the relay and connecting the servers directly (`S1 <-> S2`, $f = 0, p > 0$) doesn't fix `AND` or `MAJ` either. Cross-instance user co-inclusion is still **0.0%** across the board—the servers simply form a tighter 2-node peer dyad (`{S1, S2}`) that excludes both users (18.8% `AND`, 37.5% `MAJ` at $p = 1.0$).

## Only synergistic (`XOR`) coordination bridges users—and direct peer federation gets there faster

Under parity (`XOR`), the picture flips. Across all 10 federated architectures, `XOR` averages **25.94%** cross-instance user co-inclusion and **0.1026 bits** of connected-whole integration ($2.65\times$ `AND`, $5.54\times$ `MAJ`).

Even for `XOR`, architecture matters:
- **Relay federation** hits an infrastructure-capture valley at $f = 0.50$ (31.2% server–relay capture, 0% user co-inclusion) before snapping to 43.8% 5-node integration at $f = 0.75$ and 50.0% at $f = 1.0$.
- **Direct peer federation** skips the infrastructure-capture valley entirely (0.0% infra capture at every $p$), reaches user co-inclusion earlier (12.5% at $p = 0.50$, 50.0% at $p = 0.75$ and $p = 1.0$), and edges out relay federation on whole-system integration (0.2277 vs. 0.2253 bits).
- **Splitting the difference** with half-strength relay and half-strength peer ($f = p = 0.50$) under `XOR` cuts user co-inclusion down to 3.1% and brings back 21.9% infrastructure capture.

The lesson for protocol design is plain: **interoperability at the server layer is not integration at the user layer.** Without a rule that makes each server genuinely sensitive to differences across its local user and remote peers, federating servers just builds a tighter infrastructure loop that leaves end-users on the outside looking in.

## Bonus: a 1.5-ULP PyPhi 4.0 bug caught by our mirror-symmetry control

Our pre-registered mirror-symmetry control (`(U1, S1) <-> (U2, S2)`) caught a critical upstream bug in PyPhi 4.0 (`pyphi/subsystem.py:1015-1054`): `Subsystem.intrinsic_information()` checks ties with exact float64 `==` instead of `resolve_ties`. On `relay MAJ (f=1.0, p=0.0)` in the exact palindrome state `(1,0,1,0,1)`, a $1.665 \times 10^{-16}$ rounding difference drops a mathematically exact cause-state tie and flips `sia.phi` across zero from **`+0.130423` bits** on `(U1, S1, R)` to **`-0.048867` bits** on its exact mirror `(R, S2, U2)`. We logged this alongside four other $n = 5$ PyPhi 4.0 issues—including a $674.9\times$ ghost-edge slowdown and a 100% deterministic `maximal_complex()` bias toward `{S2, U2}` on mirror ties—in `results/pyphi_audit.json`.

*Study code, exact CSV/JSON outputs, and PyPhi 4.0 audit: [`org_frontier/studies/protocol_vs_platform_federation_n5/`](../../org_frontier/studies/protocol_vs_platform_federation_n5/).*
