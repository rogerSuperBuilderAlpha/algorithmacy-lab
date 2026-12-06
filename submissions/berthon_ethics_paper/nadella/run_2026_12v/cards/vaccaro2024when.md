---
citekey: vaccaro2024when
title: When combinations of humans and AI are useful: A systematic review and meta-analysis
authors: Vaccaro, Michelle; Almaatouq, Abdullah; Malone, Thomas
year: 2024
doi: 10.1038/s41562-024-02024-1
source_basis: full-text
pages_read: main text in full (Europe PMC XML, no page numbers; cited by section); Methods skimmed; SI not read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RW/vaccaro2024when/fulltext.xml
sha256: 8897f0463f921a2b58c4cecd6e4b98d83b0bc49aa1f49db8a6c5c3dcc3181375
verified: corrected
structure_sections: R1; counter
type: article
venue: Nature Human Behaviour 8(12), 2293-2303
source_url: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11659167/fullTextXML
record_check: crossref https://api.crossref.org/works?query.bibliographic=Vaccaro+Almaatouq+Malone (10.1038/s41562-024-02024-1, 8(12) 2293-2303); preprint 10.31234/osf.io/mk46p not used
facet: RW
supersedes: none
written: 2026-12-05
---

## Summary

Read: main text in full (cited by section); Methods skimmed; supplementary information not read. A preregistered
meta-analysis of 370 effect sizes from 106 experiments (2020 to mid-2023) that report human-only, AI-only and human-AI
performance. On average the human-AI combination beat the human alone (augmentation, g = 0.64) but did worse than the
better of human or AI alone (no synergy, g = −0.23). Losses were concentrated in decision tasks (g = −0.27). Creation
tasks showed a positive, non-significant effect. Combinations lost when the AI alone was better than the human, and
gained when the human was better. Explanations, confidence displays, participant type and division of labour did not
moderate the results. Only three experiments assigned separate subtasks to human and AI in advance.

## Key facts it relies on

- Headline: "it would have been better to use either a human alone or an AI system alone rather than the human–AI systems studied" Main [quote].
- Synergy g = −0.23 (95% CI −0.39 to −0.07); augmentation g = 0.64 (95% CI 0.53 to 0.74). Results, Overall levels of human–AI synergy [paraphrase of figures].
- Decision tasks: "the pooled effect size for human–AI synergy was significantly negative" (g = −0.27). Results, Heterogeneity [quote].
- Relative performance: "when the AI alone outperformed the human alone, substantial performance losses occurred in the human–AI systems" Discussion, Moderating effect of relative human/AI performance [quote].
- Process design: "Only 3 of the 100+ experiments in our analysis explore such processes with a predetermined delegation of separate subtasks to humans and AI" (synergy g = 0.22, not significant). Discussion [quote].
- Non-moderators: "explanation, confidence, participant type and division of labour". Results [quote].

## Critical notes

Peer-reviewed meta-analysis; heterogeneity is very high (I² 97.7% for synergy), and the configurations studied "may not be representative of the ways human–AI systems are configured in practical uses of AI outside the laboratory" (Discussion, limitations), with participants "typically crowdworkers" (Discussion).
It bears on R1 in two directions. It supports moving whole parts of the work into the system: where the system is
better, leaving the person to make the final call made results worse. It also undercuts the common remedy of keeping
the person in the loop with explanations, which did not help on average. It narrows R1 because the evidence for a
designed division of work (system does what it is better at) rests on three experiments. Where the person was
better, keeping the person's work gave gains.

Bearing: supports R1 (handing the person a final check on a better system's output loses performance, Discussion);
narrows R1 (designed divisions of labour barely tested, Discussion); counter (to "human in the loop" as a remedy).
Draft lines: DRAFT_v9 §6 slot R1.

Read by R-3: fulltext.xml re-hashed (match); main text read; 5/5 source quotations exact; figures (106 experiments, 370 effect sizes; g = −0.23, 0.64, −0.27; I² 97.7%; 3 experiments) confirmed. Changed: "the studies are mostly lab tasks" is not stated; replaced by the authors' own limitation (configurations may not represent practice "outside the laboratory"; participants "typically crowdworkers"), both quotations exact. The ">95%" final-decision sentence (Discussion) confirms the "final call" reading (V-2's note). Bearing unchanged.
