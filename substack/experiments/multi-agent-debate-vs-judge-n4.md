# When AI Debaters Lock Out the Human Judge

*Study:* [`studies/multi_agent_debate_vs_judge_n4/`](../../studies/multi_agent_debate_vs_judge_n4/)  
*Date:* 2026-12-18

A popular safety and decision-design intuition says: if you put two AI agents in a structured debate in front of a human judge, their disagreement should sharpen the whole decision system and keep the human in charge.

We tested that claim with exact Integrated Information Theory (IIT 4.0) calculations across **213 four-node networks** (**39,936 exact `sia()` evaluations**) modeling two AI agents ($A_1, A_2$), a human judge ($H$), and a decision outcome ($O$). We compared three architectures across debate coupling strength $d \in [0, 1]$ and judge feedback $f \in [0, 1]$:

1. **Independent parallel advisors** ($d = 0$, $A_1 \perp A_2$)
2. **Adversarial debate** ($A_1$ takes the contrarian opposite of $A_2$, $1 - A_2$)
3. **Cooperative consensus** ($A_1$ reinforces $A_2$) — plus a dialectical **XOR debate** sensitivity check ($A_1 \oplus A_2$).

## The Core Result: Strong AI Debate Builds an Echo Chamber That Expels the Judge

Turning up inter-AI debate coupling $d$ from $0.00$ to $1.00$ produced a sharp, monotonic split between **whole-system integration** ($\Phi_4$) and **local winning-complex integration** ($\Phi^*$):

- **Independent advisors ($d = 0$) won overall.** They averaged $\Phi_4 = 0.090780$ bits, kept the human judge inside the winning complex **64.2%** of the time, and produced **0.0%** autonomous AI dyad capture.
- **As debate coupling $d$ increased, whole-system $\Phi_4$ collapsed** — dropping **88.9%** in adversarial debate ($0.090780 \to 0.010035$ bits) and **80.7%** in cooperative consensus ($0.090780 \to 0.017561$ bits).
- **At the same time, the winning complex $\Phi^*$ nearly tripled** ($0.271346 \to 0.767447$ bits in adversarial debate) — because the two AI agents $\{A_1, A_2\}$ locked into a tightly integrated sub-complex that captured **82.9%** of states at $d = 1.00$ and pushed human judge inclusion down to **17.1%**.
- **At pure unsteered debate ($d = 1.0, f = 0.0$)**, both adversarial and cooperative debate yielded $\Phi_4 = 0.000000$, **100.0%** AI dyad lock-in ($\Phi^* = 1.671429$ bits), and **0.0%** human judge inclusion across every judge aggregation rule (`XOR`, `MAJ`, `AND`).

## What Surprised Us (4 of 6 Pre-Registered Hypotheses Refuted)

Only **H1** (autonomous AI lock-in at $d = 1, f = 0$) and **H6** (noise regularization and clamped relabeling symmetry) survived. Four intuitive hypotheses failed:

- **Adversarial debate did not beat cooperative consensus overall (H2 refuted).** Pooled across the $d > 0$ grid, cooperative consensus averaged $\Phi_4 = 0.042832$ vs $0.029169$ for adversarial debate (1.47× higher). Why? Under an `AND` judge, contrarian negation ($1 - A_2$) starves the joint agreement state ($0.010460$ vs $0.055577$). Adversarial debate only won under a **majority-vote (`MAJ`) judge** ($0.022090$ vs $0.010329$, 2.14×), where mild contrarian tension ($d = 0.25, f = 0.0$) reached $\Phi_4 = 0.229902$ bits — +21.9% above independent `MAJ`.
- **Adversarial debate did not beat independent advisors even with strong judge feedback (H3 refuted).** At $f \ge 0.50$, independent advisors outperformed moderate-to-strong adversarial debate on both $\Phi_4$ ($0.052216$ vs $0.023234$, 2.25×) and human inclusion ($66.7\%$ vs $53.9\%$).
- **Judge feedback only partially rescues strong adversarial debate (H4 refuted).** Raising $f$ from $0$ to $1$ at $d = 1.0$ monotonically lifted human inclusion in every rule (`XOR`: $0 \to 62.5\%$, `MAJ`: $0 \to 50.0\%$, `AND`: $0 \to 25.0\%$), but failed to restore nonzero $\Phi_4$ under adversarial `MAJ` or `AND` (both remained $0.000000$).
- **The judge rule hierarchy reversed outside adversarial debate (H5 refuted).** `XOR > MAJ > AND` held only in adversarial debate; both cooperative consensus and independent advisors followed `XOR > AND > MAJ`.

## Practical Takeaway for Human–AI Governance

If two AI agents talk to each other more strongly than they respond to the human decision-maker, it does not matter whether they are arguing or agreeing: either way, their tight mutual loop forms the system's real causal core and sidelines the human judge. Keeping advisors independent ($d = 0$) — or limiting contrarian cross-talk to light tension ($d \approx 0.25$) under a majority-vote judge — preserves both whole-system integration and human agency.

All data, controls (C1–C3 pass), and our read-only PyPhi 4.0 defect audit (8/10 upstream bugs reproduced, `0/77` library files modified) are archived in [`studies/multi_agent_debate_vs_judge_n4/FINDINGS.md`](../../studies/multi_agent_debate_vs_judge_n4/FINDINGS.md).
