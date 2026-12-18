# Gating the orchestrator keeps the human in the loop better than watching the tool directly

*2026-12-18*

When an AI orchestrator delegates work to a specialist agent and writes to an external tool, there are two standard ways to keep a human in the loop. You can put an **approval gate** on the orchestrator, or you can give the human **direct visibility and intervention** on the external tool state itself.

We tested both levers—separately and together—in a 4-node exact Integrated Information Theory (IIT 4.0) model: Human Principal (`H`), Orchestrator (`O`), Specialist Sub-Agent (`S`), and External Environment / Tool State (`E`), swept across 75 settings (`g, m ∈ {0.0, 0.25, 0.5, 0.75, 1.0}`) and three tool-execution rules: strict approval (`AND`), discrepancy-triggered escalation (`XOR`), and consensus (`MAJ`), at baseline noise `ε = 0.05`.

## What we found

- **Full autonomy expels the human, and strict rules drop the specialist too.** When both human channels are off (`g = 0, m = 0`), the human is excluded from every multi-node complex (`0%` of 48 states). Under discrepancy escalation (`XOR`), the autonomous `{O, S, E}` triad captures **100% (16/16)** of states at `1.5879` bits. Under strict approval (`AND`) and consensus (`MAJ`), however, `{O, S, E}` captures only `50%` (`4/8`) and `33.3%` (`4/12`) of positive states—the rest collapse into the `{O, E}` pair.
- **Orchestrator gating beat direct tool access—refuting our prediction.** We predicted direct `H ↔ E` observability and intervention (`m`) would outperform orchestrator gating (`g`). The data went the opposite way in two of three rules. Under `AND`, orchestrator gating kept `H` inside the winning complex on **29.7%** of states versus **7.8%** for direct tool access. Under `XOR`, orchestrator gating kept `H` in **37.5%** of states versus **15.6%** for direct access (at `g = 0, m = 1`, `H` inclusion dropped to `0%` because `{O, E}` captured all 16 states). Direct access won on `H` inclusion only under `MAJ` (`21.9%` vs `12.5%`), where neither single channel produced any 4-node integration (`Φ_4 = 0`). Because the orchestrator is the causal hub connecting specialist and tool, gating the hub anchors the human more effectively than bypassing it.
- **Half-delegation creates a deep trough.** Blending autonomous and human-gated policies at `(0.5, 0.5)` cut 4-node integration by **66.4%** (`AND`), **97.2%** (`XOR`), and **100.0%** (`MAJ`) compared with full coupling at `(1.0, 1.0)`.
- **Both channels together are super-additive.** Neither channel alone produced a single 4-node winning complex in any rule (`0%` at both `(1, 0)` and `(0, 1)`). Turning both on at `(1.0, 1.0)` boosted 4-node integration by **2.19×** in `AND` (`0.1032` bits), **7.24×** in `XOR` (`1.5085` bits, **100%** 4-node capture), and lifted `MAJ` from `0` to `0.1252` bits.
- **Five PyPhi 4.0 software issues logged.** Running the sweep on pinned PyPhi `b78d0e342` (`PRECISION = 13`) exposed negative `sia.phi` on `18.84%` (`1,320/7,008`) of calls that broke node-relabeling invariance on `19/27` negative pairs (vs `0/24` positive pairs), an `18.8×`–`21.0×` slowdown with `12` spurious negative states when `cm=None` is passed at `(0, 0)`, a `12.8×`–`104.4×` ghost-edge slowdown at `g = 1e-6` with up to `0.6030` bits of error at `PRECISION = 6`, `30/144` `NullPhiStructure` `.node_indices` `AttributeError`s from `maximal_complex()`, and `4.42%` silent partition ties.

## Why it matters

If you want a human genuinely integrated into a multi-agent tool-use loop rather than reduced to a passive log reader, neither half-hearted probabilistic review nor bypassing the orchestrator is enough. Gating the orchestrator hub outperforms direct environment access alone, and true 4-node human–agent–tool integration emerges only when orchestrator gating and direct environment observability work together under discrepancy-sensitive rules.

Full numbers, controls, pre-registered hypotheses, and PyPhi audit: [`FINDINGS.md`](../../org_frontier/studies/multi_agent_llm_tool_orchestrator_n4/FINDINGS.md).
