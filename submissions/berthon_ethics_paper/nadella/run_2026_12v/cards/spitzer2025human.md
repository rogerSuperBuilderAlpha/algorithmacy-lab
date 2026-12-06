---
citekey: spitzer2025human
title: Human Delegation Behavior in Human-AI Collaboration: The Effect of Contextual Information
authors: Spitzer, Philipp; Holstein, Joshua; Hemmer, Patrick; Vössing, Michael; Kühl, Niklas; Martin, Dominik; Satzger, Gerhard
year: 2025
doi: 10.1145/3710999
source_basis: partial-text
pages_read: pp. 1-4 (abstract, introduction, contributions); p. 9 (recruitment); p. 12 (performance results); pp. 16-17 (discussion opening); pp. 19-20 (limitations, conclusion). Pages are the arXiv v3 manuscript's own (footer "Manuscript submitted to ACM")
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RG/spitzer2025human/arxiv.pdf
sha256: 907c68faa733423c49528707fb3608d00421371f031cedd2858fb474ca7d7e0f
verified: corrected
structure_sections: R5; R1; counter
type: journal article (read as author's arXiv v3 manuscript, 9 Jan 2025, not the version of record)
venue: Proceedings of the ACM on Human-Computer Interaction 9(2), 1-28 (2025)
source_url: https://arxiv.org/pdf/2401.04729
record_check: openalex https://api.openalex.org/works/doi:10.1145/3710999 (title, first author Spitzer, PACM HCI 9(2) 1-28, 2025; arXiv 2401.04729 listed as submitted version); dl.acm.org PDF served a bot challenge, not fetched further
facet: RG
supersedes: none
written: 2026-12-05
---

## Summary

Read: introduction, design summary, recruitment, main performance result, discussion opening, limitations and conclusion (partial-text, from the arXiv manuscript). In a between-subjects online experiment (240 US participants on Prolific), people predicted whether a person earned more than $50,000 and could delegate individual instances to an AI. Groups received no contextual information, information on the data distribution, information on the AI's performance, or both. Only the group with both kinds of information had significantly higher human-AI team performance than the control; either kind alone did not help significantly. With both kinds of information, perceived AI efficacy and perceived instance difficulty mediated the effect on team performance, and people delegated instances more often when they found them difficult (p. 4); the authors note, citing prior work, that low self-efficacy may lead to over-delegation (p. 2). The task is a structured-data income classification (pp. 9, 20), not a consumer configuring an agent.

## Key facts it relies on

- Effective delegation requires people to assess their own capabilities and the AI's for the task at hand. [paraphrase] (p. 1, abstract)
- Providing contextual AI information increases cognitive load. [paraphrase] (p. 17)
- "providing contextual information based on either data distribution or AI performance does not significantly increase human-AI team performance." [quote] (p. 3); "only when provided with both types of contextual information, the human-AI team performance can be increased considerably." [quote] (p. 4; the sentence runs across the page break)
- 240 participants recruited through Prolific, from the United States. [paraphrase] (p. 9)
- Participants with both types of information "significantly outperform the control group (𝑝 = .0026)"; one type alone showed no significant improvement (p = .3738). [paraphrase with figures] (p. 12)
- "low self-efficacy may lead to over-delegation" [quote] (p. 2)
- The authors expect their method may not carry to "unstructured data such as images or text." [quote] (p. 20, limitations)

## Critical notes

Read from the arXiv v3 manuscript; wording and pages may differ from the version of record in PACM HCI (journal of the CSCW/CHI community; peer reviewed). ACM's PDF was behind a bot challenge; a library user would find it under the DOI. Not an interested source. Online task on Prolific (p. 9); stakes not stated in the pages read; effect measured as team accuracy, not as harm avoided by the person.

For R5: the evidence says what a person needs at the moment of delegation is information about the AI's performance and about the task, supplied with the decision, and that one piece alone is not enough. That supports the moment of delegation as the place where help acts, but the help is information built into the interface, not teaching; it sits closer to R1 (work moved into the design) than to a training remedy. It also gives a mild counter: the gain needed both kinds of information at once, and the authors report added cognitive load from contextual AI information, though not from contextual data information (p. 17), so more information at that moment is not free. The manuscript describes Pinski, Adam and Benlian (2023, CHI) two ways on pp. 16-17: as showing that AI knowledge "improves human-AI delegation", and once as showing that such information "does not positively impact the delegation performance". That source was not opened (ACM bot challenge); the lead should not rely on either description without reading it.

Bearing: narrows R5 (help at the moment of delegation works as information in the interface, not as instruction); supports R1; counter (a single kind of information did not significantly improve team performance, p. 12).
Draft lines: 737-739 (R5 slot); 782-791 (declared envelope: inform users of the agent's range of actions).

Read by R-2 (5 Dec 2026): arxiv.pdf re-hashed (match); pp. 1-12, 16-17, 20 extracted and read; all 5 source quotations exact (the pp. 3-4 one across the page break). Changed: the Summary's "self-efficacy, perceived AI efficacy and perceived instance difficulty shaped delegation" now follows p. 4 (AI efficacy and difficulty mediate the effect of both kinds of information; people delegate more when they find instances difficult); "low self-efficacy can lead to over-delegation" is cited prior work (p. 2); "structured workplace-style" becomes "structured-data income classification"; "lab task with low stakes" becomes an online Prolific task, stakes not stated; the added cognitive load is from contextual AI information only, not data information (p. 17); the two Pinski descriptions are on pp. 16-17; the Bearing's counter now says team performance (p. 12), not delegation. Bearing direction unchanged.
