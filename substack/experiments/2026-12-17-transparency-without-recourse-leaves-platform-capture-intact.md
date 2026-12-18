# Transparency without recourse leaves platform capture intact

*2026-12-17 · study: `org_frontier/studies/asymmetric_observability_opacity_n4/`*

Most AI governance proposals treat an opaque platform like a foggy window: add an explanation dashboard, publish an audit log, make the system legible, and the power imbalance should dissolve. Roger Hunt's algorithmacy framework makes the opposite bet—**algorithmacy is not legibility**. Seeing how a platform coordinates you does not change the structure of coordination unless you can act on what you see.

To test that claim directly, we built a four-part model with a User (`U`), a Platform (`P`), a Counterparty (`C`), and an Audit/Transparency Channel (`T`), and measured exact IIT 4.0 integration across 153 parameter settings (26,928 exact calculations in PyPhi `1.2.1.dev1470+gb78d0e342`, with the lab's disclosed stub `graphillion`). We varied three independent dials: how opaque the platform is to each side, how faithfully the audit channel mirrors the platform, and how much actionable recourse each side has to route its next move through the audit channel instead of taking the platform's signal at face value.

## What we found

- **Read-only transparency changes nothing.** When the audit channel mirrors the platform with anywhere from 0% to 100% fidelity—but neither side can act on it—the audit channel never enters any integrated group (0 of 36 settings). Every positive integration score for the `{U, P, C}` triad and every winning complex across all 576 state checks stays 100% unchanged. Making the platform legible leaves triadic capture completely intact.
- **Actionable recourse crosses a sharp tipping point—and opacity moves it earlier.** Once both sides can act on a faithful audit channel, the platform-exclusive `{U, P, C}` triad shrinks monotonically to zero across all 9 rule-and-opacity series, and audited groups containing `T` take over at a clean threshold: 60% recourse weight when the platform is clear or mildly opaque, dropping to **40% recourse weight** across all three platform rules (`AND`, asymmetric `U ∧ ¬C`, and `XOR`) when platform opacity rises to 50%. Opacity weakens the platform's direct hold faster than it weakens the audited loop.
- **Recourse through a broken audit channel backfires.** When the audit channel is pure noise (0% fidelity), granting recourse never builds an audited group (0 of 6 controls) and simply erodes existing coordination.
- **Full recourse does not always create one happy four-party system.** At 100% bilateral recourse, only synergistic brokerage (`XOR`) fuses all four nodes into a single irreducible governance group (8 of 8 active states, `0.4829` bits). Under conjunctive (`AND`) and asymmetric rules, the system instead splits into two competing three-node audited coalitions (`{U, P, T}` and `{P, C, T}` at `1.9118` bits each), beating the four-node whole.
- **Partial unilateral recourse has a latency catch.** When the platform is opaque to the user (50%) but clear to the counterparty (0%), giving only the user partial recourse (70%) still leaves the user excluded from the winning complex on 8 of 12 `AND` states—slightly *more* than when the counterparty gets recourse (7 of 12). The counterparty's direct two-step loop with the platform outcompetes the user's longer three-step loop through the audit channel until recourse becomes full.

## What we found in PyPhi itself

Inspecting PyPhi on read-only observer nodes turned up two sharp upstream bugs: (1) a `3.33 × 10⁻¹⁶` rounding difference in `backward_tpm()` while marginalizing out a read-only audit node flipped PyPhi's raw `sia.phi` by **`0.9375` bits** (`0.0` to `-0.9375`) on 21 negative-`Φ` states, and (2) `Network(tpm)` without an explicit connectivity matrix defaults to an all-ones graph, disabling strong-connectivity short-circuiting on read-only observers (**52.5×** slower at `r = 0`, and **255×** slower on a `10⁻¹²` floating-point ghost edge even with `infer_cm()`).

## Bottom line

Visibility is not agency. An explanation layer that cannot feed back into decisions leaves the platform's triadic grip untouched. Only actionable recourse breaks the platform-exclusive triad—and even then, whether you get unified four-party governance or rival audited factions depends on the platform's underlying coordination rule.
