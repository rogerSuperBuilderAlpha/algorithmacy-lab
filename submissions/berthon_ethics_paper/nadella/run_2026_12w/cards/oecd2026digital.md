---
citekey: oecd2026digital
title: OECD Digital Education Outlook 2026: Exploring Effective Uses of Generative AI in Education
authors: OECD
year: 2026
doi: 10.1787/062a7394-en
source_basis: partial-text
pages_read: printed pp. 3 (executive summary), 20-21 (ch. 1, Figure 1.5 and note), 40 and 42 (ch. 2 opening and the Bastani passage), 48 (ch. 2, process feedback), 78 (ch. 3, tutors as practice aids), and the copyright page (licence, ISBN); printed page = PDF page minus 2; nothing else read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WM/oecd2026digital/oecd2026deo.pdf
sha256: 4b5a5de7ce3f5e818a92046a5dc33b8d4c26400a02b11033230bec7b1341037c
verified: true
structure_sections: F4; R3; correction; counter
type: report (intergovernmental organisation)
venue: OECD Publishing, Paris, 19 January 2026; 247 pp.; ISBN 978-92-64-91530-5 (PDF); CC BY 4.0
source_url: https://historia1imagen.cl/wp-content/uploads/2026/02/digital-education-outlook-2026-ocde.pdf
record_check: crossref https://api.crossref.org/works/10.1787/062a7394-en ("OECD Digital Education Outlook 2026", issued 2026-01-19, book). oecd.org returned a Cloudflare challenge (403), not circumvented; the copy read is a third-party mirror whose PDF metadata reads Title "OECD Digital Education Outlook 2026 (EN)", Creator "OECD Publishing Systems", created 12 Jan 2026, and whose pages carry the DOI, the ISBNs and the CC BY 4.0 licence. Quoted on that basis; recheck against oecd.org before use
facet: WM
supersedes: none
written: 2026-12-05
---

## Summary

Read in part, at the passages that use Bastani et al. and on measurement. The OECD's 2026 Outlook reviews research on
generative AI in education and its central message is that general-purpose tools can raise task performance without
learning, while tools built for teaching do better. It uses the Bastani et al. field experiment in Türkiye as its lead
example in the executive summary, in chapter 1 (Figure 1.5), chapter 2 and chapter 3, citing it variously as the 2024
SSRN working paper and the 2025 PNAS article. Its renderings differ from each other and, in two places, from the
study: the executive summary says students performed 17% worse once access was removed, which holds for the GPT Base
arm only; chapter 3 says the tutor arm did not get "the artificial performance boost seen in the base group", which
contradicts the 127% the study reports for the tutor arm and the OECD's own executive summary. Chapter 2 names the
"conflation of learning and performance" as a research problem and argues that assessment should look at how
students work, since GenAI makes polished final products easy.

## Key facts it relies on

- Executive summary: "a field experiment in Türkiye found that while access to GPT-4 improved short-term performance – by 48% with the standard interface, and by 127% with a tutoring version designed to support learning – students performed 17% worse once access was removed" (p. 3) [quote]
- Chapter 1, text: "students who used the general-purpose GPT scored lower than those studying on their own" and "The students who used the educational chatbot performed about as well as their self-study peers." (p. 20, citing Bastani et al. 2024) [quote]
- Chapter 1, Figure 1.5 note: "during closed-book exams, students who had used the base (or general-purpose) version of GPT-4 performed 17% worse than those who never had access" (p. 21; source line cites the 2024 SSRN working paper) [quote]
- Chapter 2: "students who used a standard chatbot akin to ChatGPT performed worse (17% lower performance) than the control group once access to the chatbot was removed" (p. 42, citing Bastani et al. 2024) [quote]
- Chapter 3: students with the base model "performed 48% better during practice but 17% worse on subsequent independent exams" (p. 78) [quote], which the chapter calls a phenomenon termed the Crutch Effect (p. 78) [paraphrase]; the tutor "mitigated this harm but did not yield the artificial performance boost seen in the base group" (p. 78, citing Bastani et al. 2025) [quote]
- Chapter 2 on method: the field must avoid problems "such as conflation of learning and performance" (p. 40) [quote]
- Chapter 2 on assessment: "As students can now easily use GenAI tools to produce polished final products, it becomes increasingly important to assess how students engage with the learning process, rather than focusing solely on the end result." (p. 48) [quote]
- Licence: "This work is made available under the Creative Commons Attribution 4.0 International licence." (copyright page, PDF p. 4) [quote]

## Critical notes

- An intergovernmental report, not peer-reviewed; the OECD is one of the paper's voices (Table 2), so this is also an
  object of study. The study it cites is carded (bastani2025generative, PNAS, read in full in run_2026_12v).
- Correction to lead 44, on the OECD's use of Bastani, checked against bastani2025generative: (1) the +48% and -17%
  figures are right for GPT Base (Bastani abstract: "48% improvement in grades for GPT Base and 127% for GPT Tutor";
  "17% reduction in grades for GPT Base"); (2) the executive summary's "students performed 17% worse" drops the arm,
  since the tutor arm was not harmed; (3) chapter 3's claim that the tutor gave no performance boost is wrong: the
  study reports 127% for GPT Tutor during practice, the largest boost of the three arms, as does the OECD's own p. 3;
  (4) "Crutch Effect" is the OECD's label; Bastani's text says students use GPT Base as a "crutch" (run_2026_12v
  RP/bastani2025generative/full.txt, opening sections and Discussion), without the capitalised term; (5) the OECD cites the 2024 working paper in chs. 1-2 and the
  2025 PNAS article in ch. 3.
- Bears on the DRAFT_v10 flag at L658 (Table 2 grades the OECD as making F4b): this report names the conflation of
  learning and performance as an error and recommends assessing process, which is evidence against grading the OECD as
  counting the wrong thing, at least in this text. It is still a report on what tools do to learners, not a measure of
  what a person acted on can do.
- Mirror copy: the licence permits redistribution; identity rests on DOI, ISBN and producer metadata. The lead should
  recheck the quoted pages against oecd.org's copy when reachable.
- Bearing: supports R3 (an intergovernmental body names the learning-versus-performance conflation and asks for
  process measures); counter to Table 2's F4b grade for the OECD (L650, L658), which should be rechecked; correction
  (lead 44: the OECD misstates Bastani's tutor result on p. 78 and drops the arm on p. 3).
- Draft lines: L650 (Table 2, F4b row, OECD cell), L658 (the K37 flag), L743-747 (R3 slot), L774 (Table 3,
  competence row).
