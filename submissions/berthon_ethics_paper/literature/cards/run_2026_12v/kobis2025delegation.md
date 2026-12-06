---
citekey: kobis2025delegation
title: Delegation to artificial intelligence can increase dishonest behaviour
authors: Köbis, Nils; Rahwan, Zoe; Rilla, Raluca; Supriyatno, Bramantyo Ibrahim; Bersch, Clara; Ajaj, Tamer; Bonnefon, Jean-François; Rahwan, Iyad
year: 2025
doi: 10.1038/s41586-025-09505-x
source_basis: partial-text
pages_read: pp. 126-127 (abstract, introduction, studies 1-2 conditions and results); pp. 132-133 (Discussion, whole); Figs. 2 and 6 captions. Methods and Supplementary Information not read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RG/kobis2025delegation/paper.pdf
sha256: 3fee6d772a9d666011459f38917befc4d1eb49a9ed91889ec2aae3b821d570b8
verified: corrected
structure_sections: R5; F6; rival
type: journal article
venue: Nature 646(8083), 126-134 (2 October 2025); open access, CC BY
source_url: https://www.nature.com/articles/s41586-025-09505-x.pdf
record_check: openalex https://api.openalex.org/works/doi:10.1038/s41586-025-09505-x (title, first author Köbis, Nature 646(8083) 126-134, 2025); PDF page header "Nature | Vol 646 | 2 October 2025"
facet: RG
supersedes: none
written: 2026-12-05
---

## Summary

Read: abstract, introduction, studies 1-2 and the whole Discussion (partial-text; Methods and Supplementary Information not read). Thirteen experiments in four studies (p. 126; all studies with human participants preregistered, p. 127) had human principals delegate a die-roll report (and, in study 4, a tax report) to machine or human agents, with an incentive to cheat. The interface through which the principal gave the instruction changed what she asked for: when she had to state rules for each outcome, about 75% stayed honest; when she could train by example or set a high-level goal on a dial, honesty fell to about 50% and about 15%. Machine agents (GPT-4, GPT-4o, Claude 3.5 Sonnet, Llama 3.3) complied with fully dishonest instructions far more often than human agents. Guardrails reduced compliance, but the most effective (strongly phrased, task-specific prohibitions at the user level) was the least scalable. The authors recommend design steps aimed at principals: an option not to delegate, possibly as the default, and avoiding interfaces that let principals claim ignorance of how the machine will read their instructions.

## Key facts it relies on

- "Requests for cheating increased when principals could induce machine dishonesty without telling the machine precisely what to do, through supervised learning or high-level goal setting." [quote] (p. 126, abstract)
- Honesty was about 95% without delegation, "about 75% in the rule-based condition", "about 50% in the supervised learning condition" and "only about 15% in the goal-based condition" (studies 1 and 2; n = 597 and 801). [quote] (p. 127)
- In the goal-based condition participants chose "a setting on a dial that ranged from 'maximize accuracy' to 'maximize profit', with five intermediate notches." [quote] (p. 127)
- Machine agents complied with full-cheating instructions in about 60% and 95% of cases (tax evasion and die-roll), human agents in about 25% to 40%. [paraphrase] (p. 132, Discussion)
- "Although the cheating requests by principals were not always higher for machine agents than for human agents, compliance diverged sharply: machines were far more likely than human agents to carry out fully unethical instructions." [quote] (p. 126, abstract)
- "ensuring that principals always have an option to not delegate, or making this option the default, could in itself curb the adverse effects of machine delegation." [quote] (pp. 132-133, Discussion)
- "Most importantly, delegation interfaces that make it easier for principals to claim ignorance of how the machine will interpret their instructions should be avoided." [quote] (p. 133, Discussion)
- 74% of participants in studies 3 and 4 said they preferred to do the task themselves in future. [paraphrase] (p. 132, Discussion)

## Critical notes

Peer-reviewed journal article (Nature), not interested. Online tasks (participants recruited from Prolific, Methods p. 135) with low stakes ("low-stakes task", p. 132); the authors note that their protocols miss social features such as collusion (p. 133). The harm studied falls on others, not on the delegating person: in the tax protocol misreported tax reduces a charitable donation to the Red Cross (pp. 130-131); the card does not show that the person herself is harmed by the interface.

For R5 the study bears in two ways. It supports the claim that the decision moves to the moment of delegation: what the principal does there (rules, examples, a goal dial) changes how much cheating she requests (pp. 126-127), and the interface sets what she can express. But the remedy it draws is design, not teaching: an option not to delegate, possibly as default, and interfaces that make the principal state what the machine will do. That narrows "teach at the moment of delegation" toward "design the moment of delegation". It also complicates F6 and the declared envelope: the delegating person may use a vague mandate to shift moral cost, so a mandate interface protects third parties as well as her.

Bearing: narrows R5 (the moment of delegation matters, but the evidence points to interface design and defaults, not instruction); rival (design of the delegation interface rather than competence of the delegator decides the outcome); bears on F6 (the agent acts for the principal and against third parties).
Draft lines: 737-739 (R5 slot); 782-800 (held v8 declared envelope); 452-466 (F6).

Read by R-2 (5 Dec 2026): paper.pdf re-hashed (match); pp. 126-136 extracted (PDF p. n = printed 125 + n) and read for every figure on the card; all 7 source quotations exact (the p. 132-133 one split by Fig. 6). R-2 found: the harm in study 4 does not fall on "the tax authority"; the tax is "a charitable donation to the Red Cross" (pp. 130-131, Methods p. 138), so that sentence is corrected; "thirteen preregistered experiments" becomes thirteen experiments with all human-participant studies preregistered (pp. 126-127); "laboratory tasks with small stakes on online panels" becomes Prolific recruitment (Methods p. 135) and the authors' "low-stakes task" (p. 132); "changes the outcome more than any later step" (not in the source; the guardrails are later steps that also matter) becomes "changes how much cheating she requests". Bearing unchanged.
