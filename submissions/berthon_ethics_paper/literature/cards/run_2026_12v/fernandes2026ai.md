---
citekey: fernandes2026ai
title: AI makes you smarter but none the wiser: The disconnect between performance and metacognition
authors: Fernandes, Daniela; Villa, Steeven; Nicholls, Salla; Haavisto, Otso; Buschek, Daniel; Schmidt, Albrecht; Kosch, Thomas; Shen, Chenxinran; Welsch, Robin
year: 2026
doi: 10.1016/j.chb.2025.108779
source_basis: partial-text
pages_read: arXiv v2 pdf pp. 1-3, 5, 11, 17, 19; R-2 also read pp. 6 and 15 (abstract, introduction and contributions, SNAIL measure, Study 1 correlation table, Study 2 correlation table, discussion of AI literacy)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RM/fernandes2026ai/fernandes_arxiv.pdf
sha256: 63705bc8dee7e68428991c341a37d1aee0a1bf55acaa3323f2822209cb8c03f9
verified: corrected
structure_sections: R3; F4; method
type: article
venue: Computers in Human Behavior 175, 108779 (version of record not read); text read is arXiv:2409.16708v2 (5 Jan 2025), titled "Performance and Metacognition Disconnect when Reasoning in Human-AI Interaction"
source_url: https://arxiv.org/pdf/2409.16708
record_check: crossref https://api.crossref.org/works/10.1016/j.chb.2025.108779 (title, nine authors, CHB 175, 108779, CC BY 4.0); openalex doi lookup lists arXiv 2409.16708 as a location; key reused from references.bib (entry fernandes2026ai, note says quotations are from the arXiv version); no existing card found in CARD_INDEX
facet: RM
supersedes: none
written: 2026-12-05
---

## Summary

Read in part, from the arXiv v2 preprint (arXiv:2409.16708v2, 5 Jan 2025), not the journal version; every figure below is the preprint's and is unchecked against the Computers in Human Behavior version of record. In Study 1, 246 US participants recruited on Prolific (274 recruited, p. 5) solved 20 Law School Admission Test logical-reasoning items with ChatGPT-4o; their scores rose about three points over a norm sample, but they overestimated their scores by about four points, and the usual Dunning-Kruger pattern disappeared. AI literacy was measured afterwards with the self-report SNAIL scale (technical understanding, critical appraisal, practical application). All three SNAIL factors correlated with mean confidence and none with task performance; the technical-understanding factor (and in Study 2 also critical appraisal) correlated with overestimation (Tables 2 and 4, pp. 11, 17). The abstract says participants "with more technical knowledge of AI were more confident but less precise in judging their own performance" (p. 1). Study 2 (N = 452, with an incentive for accurate self-assessment and its own no-AI group) replicated the pattern.

## Key facts it relies on

- Study 1 (N = 246) used AI on 20 LSAT problems; performance improved by three points against a norm population while "participants overestimated their performance by four points" [quote] (arXiv p. 1, abstract)
- "higher AI literacy was linked to less accurate self-assessment" [quote] (arXiv p. 1, abstract)
- AI literacy was measured with the 31-item SNAIL self-report scale at the end of the study. [paraphrase] (arXiv p. 5)
- Study 1 correlations of SNAIL with task performance: technical understanding −0.06, critical appraisal 0.06, practical application 0.06, none marked significant; SNAIL factors correlated positively with mean confidence. [paraphrase] (arXiv p. 11, Table 2)
- Authors' caution: "Note that these correlations are rather small and should thus be interpreted with caution" [quote] (arXiv p. 11)
- Study 2 correlations of SNAIL with performance: −0.04, 0.08, 0.12, none marked significant. [paraphrase] (arXiv p. 17, Table 4)
- "Participants with higher AI literacy were less accurate in self-assessments, contradicting the assumption that AI literacy improves metacognitive monitoring" [quote] (arXiv p. 19)

## Critical notes

Peer-reviewed journal article (Computers in Human Behavior), but the version read is the arXiv preprint v2, which carries an "unpublished working draft" watermark and a different title; the published version was not reachable (Elsevier text API returned HTTP 429 twice; logged BLOCKED). This card rests on arXiv v2 only: no figure or wording on it has been checked against the Computers in Human Behavior version of record, and each must be before use. The AI-literacy measure is self-report, so the preprint's finding is that self-reported AI literacy did not correlate with performance, correlated with mean confidence, and (technical understanding in both studies, critical appraisal in Study 2) correlated with overestimation; it says nothing about tested AI literacy. The Study 2 table note gives df = 243 while Study 2's N = 452 was split into AI and no-AI groups (p. 15, not otherwise read); whether Table 4 covers the AI group only is not stated on p. 17, so the df may or may not be an error. Online task (LSAT logic) with a US Prolific sample (p. 5; Study 2, p. 15). Corroborates markus2025objective (self-report unrelated to tested AI literacy) and jin2025glat (self-report did not predict AI-assisted performance).
Bearing: supports R3 (self-reported AI literacy did not predict what people did with AI) and supports F4 (self-assessed AI skill did not track performance; its technical-understanding factor went with less accurate self-assessment; preprint tables only). Tags: R3, F4, method.
Draft lines: DRAFT_v9 §6 slot R3; §3 F4b.

Read by R-2 (5 Dec 2026): fernandes_arxiv.pdf re-hashed (match); pp. 1-3, 5, 6, 11, 15, 17, 19 extracted and read; all 4 source quotations exact (the abstract ones once spaces are restored). This card rests on arXiv:2409.16708v2 (5 Jan 2025) only; none of its figures has been checked against the Computers in Human Behavior version of record, and the Summary and Critical notes now say so. Applied V-2's OVERSTATED narrowing: Table 2 (p. 11) has only technical understanding correlating with overestimation (ΔEP 0.21**; CA 0.10, PA 0.05), Table 4 (p. 17) TU 0.20**, CA 0.14*, PA 0.09; all three factors correlate with mean confidence in both tables and none with performance. The Summary now says only that. Also changed: "recruited online" → Prolific, 274 recruited (p. 5); the "likely copy error" claim about df = 243 is withdrawn, because Study 2's 452 were split into AI and no-AI groups (p. 15) and Table 4 may cover the AI group only; the F4 Bearing phrase "the most self-assured are the least calibrated" is replaced by what the tables show. Bearing direction unchanged (supports R3, F4).
