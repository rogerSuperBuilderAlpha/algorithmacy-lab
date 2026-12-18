---
key: feng2026from
apa: "Feng, Z., Afroz, S., & Sarma, A. (2026). From gains to strains: Modeling developer burnout with GenAI adoption. In *Proceedings of the IEEE/ACM 48th International Conference on Software Engineering* (pp. 125–136). ACM. https://doi.org/10.1145/3786581.3786934"
authors: "Feng, Zixuan; Afroz, Sadia; Sarma, Anita"
year: 2026
title: "From Gains to Strains: Modeling Developer Burnout with GenAI Adoption"
venue: "ICSE-SEIS '26 (Proceedings of the IEEE/ACM 48th International Conference on Software Engineering)"
volume: ""
issue: ""
pages: "125–136"
doi: "10.1145/3786581.3786934"
url: "https://arxiv.org/abs/2510.07435"
type: proceedings
facets: [F2]
claims: [c1, c6]
role: support
load: exists
read_depth: partial
object_read: "version: arXiv preprint 2510.07435v2 (3 Jan 2026), carrying the ICSE-SEIS '26 ACM reference format; not the ACM typeset version; place: ~/iit-playground/cmr_algorithmacy_local/pdfs/feng2026from/feng2026from.pdf, read through feng2026from_reading_order.txt (added by W4); fetched from arxiv.org per FETCH_LOG.tsv; date read: 2026-12-18; sha256 (PDF): 351a98983ce971fe466a77ab073bf93e186146593eaa89e69cc42513c45404ca"
verified: verified
verified_against: "arXiv v2 PDF (sha256 351a9898…5404ca, rehashed), page by page with pdftotext; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read: abstract; survey design and participants (§4); RQ1 results; limitations; §8 Concluding Remarks
and Implications. Not read: related work, EFA and measurement-model details, RQ2 results in full,
qualitative coding tables.

Feng, Afroz and Sarma survey 442 developers (688 responses; 398 men) and model burnout with JD–R in
PLS-SEM. Job demands (organizational pressure to use AI, workload) go with higher burnout (β = 0.398);
job resources (autonomy, learning resources) with lower (β = −0.360); positive AI perception with lower
(β = −0.246); R² for burnout 0.398. Open answers describe intensification ("I'm expected to do more
now"), lost apprenticeship, and **hidden collaboration costs**: reviewers inherit the work of checking
colleagues' AI output. They advise KPIs that count verification costs and protected time for juniors to
review AI output with peers.

**Strain-study record.** Design: cross-sectional survey, PLS-SEM, embedded qualitative strand. Strain
measure: burnout, four statements adapted from Trinkenreich et al. (exhaustion, cynicism, efficacy/job
insecurity); not a standard inventory. Use volume: frequency of AI use collected in section one; not
shown entering the burnout model in the parts read. Supervision or checking: not measured; it appears
in open-ended answers and the authors' interpretation. Setting and sample: 442 software developers
across organizations, recruited by email invitation.

## What the paper uses it for

- **c1 (the asymmetry exists).** Weak support: demands raise and resources lower burnout under the
  same adoption; it does not compare workers at equal use volume.
- **c6 (existing accounts each explain part).** Support: a JD–R account in which checking AI output is
  named only qualitatively. It also bears on **c10** informally (not tagged): the checking burden falls
  on the colleague who reviews, which is the triadic case. Gap A stays open after this paper.

## Loci

Matched against feng2026from_reading_order.txt; page = PDF page of the arXiv v2 file.

- p. 1 (abstract): "We first surveyed 442 developers across diverse organizations, roles, and levels of experience."
- p. 3 (§4): "AI-usage experience (frequency of AI use in software development work, adapted from [86])"
- p. 7 (RQ1): "Job Demands (i.e., organizational pressures and workload intensification) are positively associated with burnout (𝛽 = 0.398, 𝑝 < .001)."
- p. 9 (limitations): "Our hypotheses in this study propose associations between different constructs in the JD-R model rather than causal relationships, as the present study is a cross-sectional sample study [97]."
- p. 10 (§8.1): "While authors may save time by pasting in AI outputs, reviewers inherit the burden of checking quality, correcting errors, and editing down verbosity"
- p. 10 (§8.2): "AI is shifting the type of work from creation towards curation and oversight, which is cognitively demanding and requires in-depth technical expertise, but is harder to track."
- p. 10 (§8.2): "Key Performance Indicator (KPI) should explicitly account for both the new capabilities AI affords and the verification costs it introduces."

## Caution

- **Version.** Read the arXiv v2; the ACM version of record (pp. 125–136 per Crossref) was not
  compared. Crossref dates it 2026-04-12 (print) and 2026-07-07 (online). DECISIONS §7 item 16 (arXiv vs
  proceedings) resolved: same paper, both exist.
- Burnout items are adapted and include job insecurity under efficacy.
- 90% men; no country breakdown read.

## Verification

- 2026-12-18, verifier V4 (subagent; ran on Opus 5.5, not Fable). Verdict: **verified** (no change).
- Checked: 7 of 7 quotations verbatim, each on the stated PDF page and section (pp. 1, 3, 7, 9, 10 in
  8.1 and 8.2); 10 numbers and facts (688 responses, 442 retained, 398 men = 90.05%, β = 0.398, −0.360,
  −0.246, R² = 0.398, four adapted burnout statements from Trinkenreich et al., the "I'm expected to do
  more now" answer, explicit time for juniors to review AI output with peers); 8 bibliographic fields
  against Crossref (three authors, 2026, title, proceedings title, pages 125–136, DOI, print 2026-04-12,
  online 2026-07-07). The ACM typeset version was not compared, as the card says.
- Note, no change made: recruitment was by email invitation through 56 open-source communities plus
  data-science and professional groups (p. 4); "across organizations" in the card is the abstract's
  wording and is not wrong.
