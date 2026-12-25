# Stage 4 Outline: academia-workflow-paper

Mode: paper. Effort: short. Stage: 4, Research Writer. Written Friday, December 25, 2026 (ET).

Contract: ARCHITECTURE.md section 4.5. The outline lists each planned section, its job, and the upstream claim ids it uses. Claim ids C01 to C22 are Stage 1 claims with Stage 2 marks. S numbers are Stage 2 external sources. P1 to P5 are Stage 3 propositions. L is a line in ARCHITECTURE.md, d a decoded profile line.

## Planning decisions

1. Title without a subtitle, following the brief (00_BRIEF.md L18, L36).
2. Structure for a scholarly methodology short paper: Abstract, 1 Introduction, 2 Baseline, 3 Design, 4 Independence, 5 Neighboring systems, 6 Algorithmacy boundary with the Stage 3 comparative table, 7 Limitations and conclusion, References.
3. Citation placement: APA 7 parenthetical citations at the end of the sentence. The brief attributes this rule to repo CLAUDE.md (00_BRIEF.md L20). Stage 2 found no APA rule in CLAUDE.md and traced the parity rule to the coordinator profile d36 and ARCHITECTURE L373 (02_RESEARCH_SYNTHESIS.md section 4.2). The dispatch sets placement at the end of the sentence, matching Roger's December 5, 2026 instruction recorded by Stage 2. The manuscript follows the dispatch and does not repeat the brief's attribution.
4. Sources: only Stage 2 sources with a verified record and read content. Dropped: S02 Ahrens (UNVERIFIED), S07 (record only, fetch returned 503), S03 (record only, content through a secondary page). ABS sources support only what Stage 2 reports from their abstracts.
5. Local design sources: ARCHITECTURE.md and the live bot profiles are the object of the paper. They are cited as unpublished documents, with line pins, because the inputs are unpaginated (01_DECONSTRUCTION.md page note). Lab files are cited by repository path.
6. Voice: solo author, so first person singular where a stance is stated.
7. Quotations: each verbatim quotation is listed below with its Stage 1 or Stage 2 pin. Roger's December 19, 2026 definitions are quoted verbatim from Stage 3 section 1.

## Planned sections

### Title
Job: name the object, a staged file backed workflow, without a subtitle.
Claim ids: C21.

### Abstract (about 150 to 200 words)
Job: state the problem in earlier practice, describe the design, state the independence distinction, state the boundary with algorithmacy, and state that no evaluation has been run.
Claim ids: C02, C03, C05, C10, C18, C19. Stage 2 section 7.1. Stage 3 section 3.1, P3.

### 1. Introduction
Job: open from Roger's request and the workflow as built, state what the paper describes, state the contribution in the narrow form Stage 2 and Stage 3 proposed, give the research questions, and give a roadmap.
Claim ids: C01 (partly supported, dated), C02, C21. Stage 2 section 7.1 contribution gap. Stage 3 section 3.1 and 3.3.
Questions: (a) How does the pipeline divide and check the work of producing a scholarly manuscript? (b) What kind of independence does that division provide? (c) Does the workflow bear on algorithmacy?

### 2. The baseline: how earlier pieces were made
Job: report the baseline audit, correct C04, and state the design problems the pipeline answers.
Claim ids: C03 (supported), C04 (contested: literal curly quote count holds, conclusion does not; reviews used straight quotes, 103 straight quoted strings, 90 matched in source, 12 of six words or more), C05 (partly supported; process history UNVERIFIED), C06 (supported, three of four), C07 (supported, with Stage 2 caution), C22 (PR #1892).
Quotation: "The four reviews contain zero curly-quoted passages." ARCHITECTURE L50, Stage 1 claim table C04.

### 3. The design of the pipeline
Job: describe the roster, the sequential flow, the file contract, the gates, the modes, and the bounded revision loop. Name the lab ancestors of the gate design. Note the costs of the design.
Claim ids: C02, C09 (reading stops before critique; splitting across bots is an extension of Adler and Van Doren), C10, C11 (partly supported, line pins), C12, C13, C14, C18.
Sources: S01, S04, S13, S14, S17. Lab: org_frontier/protocol/RESEARCH_PROTOCOL.md L22 to L23; sentence-by-sentence/STAGES.md L4 to L5.
Quotations: "Stages run one at a time. No parallel fan-out." ARCHITECTURE L179, Stage 1 section 4.2. "The auditor must be a different bot from the writer, and it checks against sources, not against the writer's own summary." ARCHITECTURE L121, Stage 1 section 4.2. "done means the page shows it, not that the session says so." STAGES.md L4 to L5, Stage 1 section 7 and Stage 3 section 2.

### 4. Three layers of independence
Job: separate role, context, and error independence; state that the pipeline documents role independence and supports context separation through files; state that error independence is undocumented. Use the C04 episode as one illustration, not a measurement.
Claim ids: C05, C18. Stage 2 section 6.1 items 1, 2, 5. Stage 3 section 4.3, P3.
Sources: S08, S11, S15, S21, S22, S25, S26.

### 5. Neighboring systems and the contribution
Job: state each neighboring system at its strongest, then say where the contribution is narrower. Present the paper as a design description, not an evaluation.
Claim ids: Stage 2 sections 5.1, 5.2, 7.1.
Sources: S05, S06, S19, S20, S23, S24, S25, S30.

### 6. A boundary with algorithmacy
Job: quote Roger's December 19, 2026 definitions, present the Stage 3 comparative table, argue that the production workflow is an instrumented literate practice, keep algorithmacy separate from legibility, keep the later submission relation open, and state the propositions as conceptual.
Claim ids: C19, C20. Stage 3 sections 1, 4.1, 4.2, 4.4, 6, 7. P1, P2, P4, P5.
Quotations: the oracy, literacy, and algorithmacy definitions and "Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem." Theorist profile d3, d4, d5, d9, Stage 3 section 1. Lab essay competence definition, literacy_or_algorithmacy.md L162 to L164, Stage 1 section 4.1 and Stage 3 section 1. "The surface lies." literacy_or_algorithmacy.md L182, Stage 1 section 7 and Stage 3 section 2.
Lab analogies, marked as in silico: mediated_or_irreducible.md L51 to L54, L117 to L120; STRUCTURAL_FINDINGS.md L32 to L37.

### 7. Limitations and conclusion
Job: list limits (no evaluation, undocumented models, self reference, compact search, unpaginated pins, one revision bound), name rival explanations, state what the paper establishes and what it does not, and end on the open empirical questions.
Claim ids: C13. Stage 2 sections 7.2 and 10. Stage 3 sections 7 and 8.

### References
Job: APA 7 list with one to one parity.
