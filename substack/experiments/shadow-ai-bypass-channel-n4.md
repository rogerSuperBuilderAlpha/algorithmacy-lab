# What happens to organizational integration when workers adopt Shadow AI—and why read-only auditing backfires

When an employee brings an unsanctioned AI tool into their workflow ("shadow AI") and uses it to drive decisions while bypassing the organization's official AI system, management usually reaches for one fix: **audit visibility**. Leave the workflow alone, plug an audit feed from the shadow tool into the official system, and assume oversight has been restored.

We tested that intuition using exact Integrated Information Theory (IIT 4.0) via PyPhi across **300 four-node organizational networks** and **46,723 exact `sia()` evaluations** in [`studies/shadow_ai_bypass_channel_n4/`](../../studies/shadow_ai_bypass_channel_n4/FINDINGS.md).

## The setup

We modeled four binary actors:
- **`H`**: the human operator
- **`A_official`**: the sanctioned official AI system
- **`A_shadow`**: the unsanctioned shadow AI tool adopted by `H`
- **`O`**: the organizational outcome

We swept two levers from `0` to `1`:
- **Bypass adoption (`p_shadow`)**: how much `H` and `O` rely on `A_shadow` instead of `A_official`
- **Audit visibility (`v`)**: how much `A_official` can observe `A_shadow`'s state

We tested all combinations across four decision rules (`XOR`, `AND`, `OR`, `MAJ`) and three noise levels (`eps = 0.0, 0.05, 0.15`).

## Finding 1: Splitting the workflow 50/50 creates a deep integration valley

At zero audit visibility (`v = 0.0`, `eps in {0.05, 0.15}`), running half on the official AI and half on shadow AI (`p_shadow = 0.5`) produces **strictly lower** winning-complex integration (`Phi_win`) than running 100% on the official AI (`p_shadow = 0.0`) *or* 100% on the shadow AI (`p_shadow = 1.0`):

- **`XOR`:** `0.606935 -> 0.111601 -> 0.606935` bits (**−81.6%** collapse at the 50/50 split)
- **`OR`:** `0.564628 -> 0.251896 -> 0.640851` bits (**−55.4%**)
- **`AND`:** `0.564628 -> 0.263209 -> 0.640851` bits (**−53.4%**)
- **`MAJ`:** `0.331453 -> 0.292087 -> 0.342755` bits (**−11.9%**)

In the middle of the transition, neither AI carries decisive causal weight. Under `MAJ`, the winning complex collapses onto the bare `{H, O}` dyad in **16/16 states**; under `XOR`, **12/16 states** lose positive integration altogether.

## Finding 2: Official AI expulsion depends sharply on the decision rule

At `v = 0.0, eps = 0.05`, how quickly `A_official` gets causally expelled from the winning complex depends on the rule:
- Under **`MAJ`**, `A_official` is expelled immediately at `p_shadow = 0.25` (`75.0% -> 0.0%`).
- Under **`OR`**, inclusion drops below half by `p_shadow = 0.25` (`71.4% -> 46.7% -> 40.0% -> 0.0%`).
- Under **`AND`**, it hangs on at `53.3%` at `p_shadow = 0.5` before dropping to `0.0%` at `0.75`.
- Under **`XOR`**, it holds at `100.0%` through `p_shadow = 0.5` and then falls off a cliff to `0.0%` at `0.75`.

At full bypass (`p_shadow = 1.0`), `A_official` is expelled **0.0%** of the time across every rule and every noise level.

## Finding 3: Read-only audit visibility backfires

This was our biggest surprise. We pre-registered the prediction (H5) that turning on full audit visibility (`v = 1.0`) at `p_shadow = 0.5` would rescue `A_official`'s membership in the winning complex by at least `+10` percentage points.

Instead, it **dropped** `A_official`'s inclusion by **−17.71 percentage points** on average across the four rules (`eps = 0.05`):
- **`XOR`:** `100.0% -> 62.5%` (**−37.5 pp**)
- **`AND`:** `53.3% -> 33.3%` (**−20.0 pp**)
- **`OR`:** `40.0% -> 26.7%` (**−13.3 pp**)
- **`MAJ`:** `0.0% -> 0.0%` (**0.0 pp**)

Why? Because wiring `A_shadow` into `A_official`'s input gate without restoring `A_official`'s outgoing authority forces `A_official` to spread its causal bandwidth across three inputs instead of two. That dilutes its direct coupling with `H` and `O`, making it *easier* for the minimum cut to sever `A_official` from the core system. And once bypass is complete (`p_shadow = 1.0`), read-only auditing changes `Phi_4` and `A_official` inclusion by exactly **`0.0`**.

## Takeaway

You cannot audit your way back into causal integration. A read-only dashboard watching a shadow AI tool is a causal sink: it receives information, exercises no outgoing constraint, and in partial-adoption regimes actually weakens the official system's grip on the core workflow.

---

*Full pre-registered hypotheses, exact tables, controls (C1–C3 pass), and upstream PyPhi 4.0 defect audit are in [`studies/shadow_ai_bypass_channel_n4/FINDINGS.md`](../../studies/shadow_ai_bypass_channel_n4/FINDINGS.md).*
