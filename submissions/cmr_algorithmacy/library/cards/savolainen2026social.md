---
key: savolainen2026social
apa: "Savolainen, I., Osma, T., Grönroos, R., Heiskari, M., & Oksanen, A. (2026). Social comparison contributes to work exhaustion in the context of workplace AI use: A three-wave follow-up study of Finnish workers. *SSM - Population Health*, *35*, Article 101945. https://doi.org/10.1016/j.ssmph.2026.101945"
authors: "Savolainen, Iina; Osma, Teijo; Grönroos, Roope; Heiskari, Moona; Oksanen, Atte"
year: 2026
title: "Social comparison contributes to work exhaustion in the context of workplace AI use: A three-wave follow-up study of Finnish workers"
venue: "SSM - Population Health"
volume: "35"
issue: ""
pages: "101945"
doi: "10.1016/j.ssmph.2026.101945"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC13380092/"
type: article
facets: [F2, F12]
claims: [c1, c2, c6]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: PMC JATS XML of the version of record (PMC13380092, CC BY, Elsevier; volume 35, article 101945; epub dated 29 Jun 2026 in the XML); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/savolainen2026social/PMC13380092.xml (sha256 756c62c20461974ef8dd5d7577161d50d948ee4dc6498fb61243156f497e5575) and text layer savolainen2026social.txt (sha256 3d6b1b96a4cf68984aaabd2121f0645db9dc461ff8b62b2163206fd9f60320e8), fetched 2026-12-18 by the earlier W2 agent from NCBI eutils (provenance.txt); date read: 2026-12-18; read in full from abstract to conclusions, Tables 1–4 as flattened text"
verified: corrected
verified_against: "PMC JATS XML PMC13380092 (sha256 756c62c2…f497e5575, rehashed) via savolainen2026social.txt; Crossref record; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full from the PMC XML. No page numbers in this version; locators are section headings.

Savolainen, Osma, Grönroos, Heiskari and Oksanen (Tampere University) follow a quota sample of employed
Finns aged 18–65 from Norstat's online panel across three waves: fall 2024 (N = 2,109), spring 2025
(n = 1,680), fall 2025 (n = 1,479) (Methods). They ask whether AI use at work, perceived AI readiness
and social comparison orientation predict work exhaustion, using within–between (hybrid, Mundlak)
multilevel models that separate within-person change from stable differences.

Findings. **AI use at work was not associated with exhaustion**, within or between persons (Table 3:
within β = 0.09, P = 0.547; between β = −0.16, P = 0.765). AI readiness went with lower exhaustion
between persons (β = −1.41, P < 0.001) and, in the second model, within persons (β = −0.02,
P = 0.002). Social comparison orientation went with higher exhaustion within (β = 0.02, P = 0.001) and
between persons (β = 0.20, P < 0.001). No AI use × readiness or AI use × social comparison
interaction was significant in the primary models. In an exploratory analysis "not reported in the main
tables", among people above the mean in social comparison, the AI use × social comparison interaction
was positive within persons (β = 0.05, P = 0.035), not between persons (Results). The authors say this
was not preregistered and call for caution (Discussion). They conclude that "frequent AI use at work may
not inherently increase job demands or strain" (Discussion).

**Strain-study record.** Design: three-wave panel, six months apart, 18 months in all; contemporaneous
within–between multilevel regression; no lagged effects (the authors flag this). Strain measure: the
five emotional-exhaustion items of the Maslach Burnout Inventory (0–6, ω 0.92–0.93); validated. Use
volume: one item on frequency of AI use at work (0 never to 5 several times a day), dichotomized to daily
vs less; "AI" in general (virtual assistants, chatbots, NLP models named as tool types). Supervision or
checking: **not measured**; the authors note the frequency item "cannot distinguish between routine and
more task-specific or critical use". Setting and sample: national panel of Finnish workers, quotas on
age, gender and region; 50% men; mean age 42.6.

## What the paper uses it for

- **c2 (supervision, not use volume, drives the strain).** Mixed. Against a use-volume account: in a
  large three-wave panel, how often people use AI does not predict exhaustion. That null is consistent
  with the claim that use volume is not what strains. But it gives the claim no positive support: the
  study never measures supervision or checking, so it cannot say what does strain.
- **c1 (the asymmetry exists).** Weak support from a contrast work: the exploratory subgroup result
  (AI use relates to exhaustion only for people high in social comparison) is a case of the same use
  bringing different strain to different people. It is exploratory and not preregistered.
- **c6 (existing accounts each explain part).** Support. A dispositional account (social comparison)
  and a resource account (AI readiness) each explain some of who is strained; this is a rival to the
  supervision account that the article must meet.
- **Counts against** any claim that AI use as such exhausts workers, and against SOURCE's premise
  where it leans on use frequency. It does not count against the supervision mechanism, which it does
  not test.
- **Gap A.** Does not close it (no checking measure).

## Loci

All matched against `savolainen2026social.txt` (text layer of PMC13380092.xml, sha256 above).

- "Frequent AI use at work was not associated with work exhaustion, whereas social comparison tendency showed robust associations with greater exhaustion at both the within- (β = 0·02, [95% CI 0·01 to 0·04], P = 0·001) and between-person (B = 0·20, [95% CI 0·15 to 0·25], P < 0·001) levels." (Abstract, Findings)
- "However, exploratory analyses suggested that among employees with high social comparison tendencies, frequent AI use at work was associated with elevated exhaustion (B = 0·05, [95% CI 0·00 to 0·09], P = 0·035)." (Abstract, Findings)
- "According to the hybrid model testing H1a, H1b, neither AI readiness nor AI use at work showed significant direct within-person associations with work exhaustion." (Results)
- "As an exploratory analysis not reported in the main tables, we examined whether associations differed among individuals with higher-than-average levels of social comparison orientation." (Results)
- "The results indicate that frequent AI use at work may not inherently increase job demands or strain." (Discussion)
- "These findings should be interpreted with caution as they were not part of the preregistered analyses and may reflect patterns specific to the sample." (Discussion)
- "In addition, the single-item frequency measure of AI use at work does not capture qualitative differences in how AI tools are used." (Limitations and future directions)

## Caution

- **DECISIONS §7, conflict 1: resolved from the text.** S2A was right: the primary models show no
  association between AI use and exhaustion (Abstract; Results; Table 3; Discussion). S2B's quotation
  "frequent AI use at work was associated with elevated exhaustion (B = 0·05 …)" is the abstract's
  exploratory subgroup sentence with its opening clause ("among employees with high social comparison
  tendencies") cut off. It must never be cited as a main effect.
- **Reporting inconsistencies in the source.** The abstract labels the between-person estimates "B"
  and Results labels the same numbers "β". The abstract gives the exploratory estimate a 95% CI of
  0.00 to 0.09; Results gives only β and P and says it held within persons, not between. In Table 4 the
  within-person AI use term is β = 0.02, P = 0.053, close to the threshold; the authors do not discuss
  it.
- **"Preregistered".** The hypotheses were preregistered on the Open Science Framework, osf.io/s7g46,
  "before data collection was finalized" (end of the hypotheses section, before Methods); H3 was
  restated from a general moderation hypothesis. The exploratory subgroup analysis was not
  preregistered. [Verifier V2 corrected this bullet; it had said no registry identifier appears.]
- **Follow-up length.** Three waves (fall 2024, spring 2025, fall 2025) at six-month intervals span
  about 12 months, yet the Discussion opens "This nation-wide study with 18 months of follow-up". The
  card's "18 months in all" repeats the authors' figure; treat it as unresolved.
- **Year and volume.** Crossref lists the DOI; the XML gives volume 35 and collection date 2026. The
  stored abstract in `s2a_parsed` was the source for DECISIONS; this card supersedes that abstract-only
  depth.

## Verification

- 2026-12-18, verifier V2 (Claude Opus 5.5 subagent; the brief's label is "Fable subagent"). Verdict:
  **corrected**.
- Checked: 7 of 7 quotations verbatim in the text layer under the stated headings (XML and text-layer
  sha256 recomputed and match); 30 numbers against the text and Tables 1, 3 and 4 (N = 2,109 /
  1,680 / 1,479; 50% men; mean age 42.6; five MBI items, 0–6, ω 0.92–0.93; frequency item 0–5,
  daily vs less; Table 3 within AI use β 0.09 P 0.547, between −0.16 P 0.765, readiness −1.41
  P < .001; Table 4 readiness within −0.02 P 0.002, between −0.16 P < .001, social comparison 0.02
  P 0.001 and 0.20 P < .001, AI use within 0.02 P 0.053; exploratory β 0.05 P 0.035 with abstract CI
  0.00–0.09); 9 bibliographic fields against Crossref (5 authors, year, title, venue, volume 35, no
  issue, article 101945, DOI, issued 2026-09).
- Changed: (1) the "Preregistered" Caution bullet: the OSF identifier osf.io/s7g46 is in the text,
  so the card's "no registry identifier appears" was wrong. (2) Added a bullet on follow-up length:
  the authors say 18 months, while three waves six months apart span about 12.
