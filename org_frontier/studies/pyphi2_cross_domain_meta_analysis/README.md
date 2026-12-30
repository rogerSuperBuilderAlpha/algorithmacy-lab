# Cross-Domain Governance Meta-Analysis (24 Domains, PR #187 IIT 4.0)

Programmatically aggregates the verified `results/summary.json` outputs of **24 distinct institutional governance domains** studied on PyPhi 2.0 (PR #187, `IIT_4_0_2026`), spanning cooptation, gig platforms, supply chains, clinical AI, financial clearinghouses, recommenders, content moderation, credit recourse, OSS governance, peer review, smart cities, AI oversight, whistleblowers, antitrust, algorithmic collusion, federalism, liquid democracy, multi-agent LLM orchestration, adaptive AI tutoring, DAOs, smart grids, workplace bossware, herding cascades, and regulatory capture.

## Key Cross-Domain Findings

1. **Universal Coercive Collapse:** **24/24 (100.0%)** domains exhibit exact `phi_s = 0.000000` under one-way coercive capture at `n = 6`, and **24/24 (100.0%)** exclude lower-tier / public stakeholders from the winning macro complex.
2. **Universal Reciprocal Recovery:** **24/24 (100.0%)** domains achieve strictly positive whole-system `phi_s > 0` under reciprocal deliberative co-governance at `n = 6`, delivering a mean lift of **+0.581582** (median **+0.62474**) over nominal/consultative/weak-override regimes (where **10/24** still collapse to `phi_s = 0`).
3. **Dissent-Resilience Law (`d = 1` at `n = 6`):** Single-dissent survival rate jumps from **0.0%** (coercive) and **0.0%** (nominal/conformist) to **37.5%** (deliberative co-governance).
4. **Large-`n` Persistence (`n = 20` `UPPER_BOUND`, 23 domains):** Coercive zero-rate = **100.0%**, deliberative positive-rate = **100.0%**, deliberative `d = 1` survival = **56.5%**, mean lift over nominal = **+0.124876** (median **+0.025968**).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_cross_domain_meta_analysis/study.py
```
