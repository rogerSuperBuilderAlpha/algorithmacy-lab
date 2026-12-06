---
citekey: bastani2025generative
title: Generative AI without guardrails can harm learning: Evidence from high school mathematics
authors: Bastani, Hamsa; Bastani, Osbert; Sungu, Alp; Ge, Haosen; Kabakcı, Özge; Mariman, Rei
year: 2025
doi: 10.1073/pnas.2422633122
source_basis: full-text
pages_read: Whole article text (abstract, introduction, tool design, study design, results, mechanism analysis, discussion, footnotes); SI Appendix not read. Correction notice PNAS 122(34) e2518204122 read (affiliation only)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RP/bastani2025generative/full.txt
sha256: 29c50e80ee973983ce17ee6da507cbb9424f4b891ad7fe5fce081fef51508758
verified: corrected
structure_sections: R4; R1; counter
type: article
venue: Proceedings of the National Academy of Sciences 122(26), e2422633122
source_url: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12232635/fullTextXML (PMC12232635, publisher version, CC BY-NC-ND 4.0; text extracted locally to full.txt)
record_check: crossref https://api.crossref.org/works/10.1073/pnas.2422633122 (title, Bastani/Bastani/Sungu/Ge/Kabakcı, PNAS 122(26) e2422633122, 25 Jun 2025) matches; Europe PMC lists the correction PMC12403119 (author affiliation only, read)
facet: RP
supersedes: none
written: 2026-12-05
---

## Summary

Read in full (article text; the SI Appendix was not read). The article has no page numbers, so locators are section or paragraph descriptions. In a preregistered randomized field experiment at a high school in Turkey (fall 2023-24), nearly a thousand mathematics students did practice problems with one of three supports: a plain GPT-4 chat interface like ChatGPT ("GPT Base"), a GPT-4 tutor whose prompt gave hints rather than answers and carried teacher-supplied solutions and common errors ("GPT Tutor"), or textbooks and notes only. Both AI arms raised practice scores (48% and 127%). On a later exam taken without any aid, GPT Base students scored 17% lower than the control group; GPT Tutor students were statistically indistinguishable from control. Interaction logs showed GPT Base students asking for and copying answers, using the tool as a "crutch". Students in the GPT Base arm did not perceive that they had learned less. The authors conclude that "decision-makers must be cautious about design choices underlying generative AI deployments to preserve skill learning" (Abstract), and that the safeguards they built are labour-intensive and still leave the tutor passive.

## Key facts it relies on

- Design: "we provide nearly a thousand high school math students with access to generative AI tutors" [quote] (Abstract)
- Arms: one tutor "mimics a standard ChatGPT interface", called GPT Base, and one has "prompts designed to safeguard learning", called GPT Tutor [quote] (Abstract)
- Assisted performance: "48% improvement in grades for GPT Base and 127% for GPT Tutor" [quote] (Abstract)
- Unassisted performance: "when access is subsequently taken away, students actually perform worse than those who never had access (17% reduction in grades for GPT Base)" [quote] (Abstract)
- Guardrails: "These negative learning effects are largely mitigated by the safeguards in GPT Tutor." [quote] (Abstract)
- What the guardrails were: the prompt "instructs GPT-4 to provide hints to the student without directly giving them the answer" and supplies teacher-provided correct solutions and common mistakes; "This problem-specific construction is labor-intensive" [quote] (tool design paragraph, the one that opens on the custom math tutoring program)
- GPT Tutor on the exam: performance "was statistically indistinguishable from that of the control arm, and the point estimate was smaller by an order of magnitude (−0.004)" [quote] (Results, paragraph beginning "In stark contrast")
- Mechanism: students use GPT Base as a crutch "by asking for and copying solutions, but they use GPT Tutor in more substantive ways like asking for help" [quote] (Introduction, main results paragraph; the source puts crutch in quotation marks)
- Perception: students "do not perceive any reduction in their learning or subsequent performance as a consequence of copying solutions" [quote] (Introduction, main results paragraph)
- Limit stated by the authors: "GPT Tutor remains passive, responding to students when they ask questions but failing to proactively engage students with the material." [quote] (Discussion)
- Preregistration: the study was preregistered with unassisted exam outcomes as the primary analysis. [paraphrase] (Results, preregistration paragraph)

## Critical notes

Merged by R-3: RW's lost card on this work (RW.md row 30) is merged here as the second Bearing line, checked against RP's full.txt; RW's copy (LOCAL/RW/bastani2025generative/fulltext.txt, sha256 eff3e253...) is a different extraction of the same Europe PMC XML (PMC12232635) with the same words.

Peer-reviewed journal article (PNAS), randomized, preregistered. It is the strongest evidence found in this facet that how an AI tool is built decides whether its users gain or lose competence: the same model, with a prompt that gives hints instead of answers and carries teacher-supplied solutions and common mistakes, "largely mitigated" the 17% loss (Abstract; "essentially eradicated", Introduction, main results paragraph). That is evidence for scaffolding built into the tool, and for R1's design-side remedy.

What it does not show. (1) The guardrailed tutor was built by researchers with teachers, not by the firm that sells the model; nothing here shows that a seller will build or offer such scaffolding, and the plain chat interface that harmed learning is the one modelled on the product students already use (Introduction). (2) The guardrailed tutor produced no gain over textbooks on the unassisted exam (−0.004), so scaffolding here prevented harm rather than adding competence. (3) Short-term exam outcomes, one school, one subject; the authors flag that long-term learning was not measured, though they add that the "crutch" mechanism "suggests that both types of learning would be negatively impacted" (footnote ‡). (4) The safeguards were labour-intensive and problem-specific, which bears on the cost of any duty to scaffold.

The finding that users did not perceive their loss bears on F2 and F8 in context: a person cannot be expected to demand the support she does not know she lacks.

Bearing: supports R4 and R1 (design of the tool, not the person's effort, decided whether unassisted competence was lost; Abstract, Results); narrows R4 (the scaffolded tool only matched the no-AI control, Results; built by researchers and teachers, not the vendor, tool design paragraph); counter (the default product-like interface harmed learning, Abstract).

Bearing (RW's reading, merged by R-3): R1; counter. The plain chat interface ("GPT Base") lowered later unaided exam scores by 17% against control (Abstract; Results, "In stark contrast"), so a system that does the work for the person can cost her the skill: a caution on R1. A design guardrail, not training, "largely mitigated" the harm (Abstract): both AI arms were shown the same "short instructional video introducing our tool and illustrating prompts designed to aid learning" (Experimental Design, paragraph on arms), and only the prompt design differed.

Draft lines: DRAFT_v9 R4 slot (L729-735); R1 slot (L708-713) in context; F2 (L293-307, "None of the fifteen voices ... withholds the competence to use the tool", L306-307) bears on whether offering the tool is offering competence.

Read by R-3: full.txt re-hashed (match) and read whole; 16/16 source quotations exact. Merged RW's reading as a second Bearing line (R1; counter), each point checked in full.txt; `structure_sections` already carried R1, so unchanged. Changed: "removed the 17% learning loss" → the authors' "largely mitigated", and the guardrail now named as hints plus teacher-supplied solutions (Experimental Design; footnote †), since the prompt did both; the Summary's "design choices decide whether generative AI helps or harms" → the Abstract's own sentence (GPT Tutor did not help on the exam, −0.004); footnote ‡ now gives the authors' lean towards harm (V-2's note). Added from Experimental Design that both AI arms saw the same instructional video, which is what makes "design, not training" traceable. Bearing direction unchanged (supports and narrows R4/R1; counter); the merged line adds an R1 caution.
