---
key: garousi2026human
apa: "Garousi, V. (2026). Human oversight and overload: Two hidden and costly burdens of AI-assisted software engineering [Preprint]. arXiv. https://arxiv.org/abs/2606.05770"
authors: "Garousi, Vahid"
year: 2026
title: "Human Oversight and Overload: Two Hidden and Costly Burdens of AI-Assisted Software Engineering"
venue: "arXiv"
volume: ""
issue: ""
pages: "8"
doi: ""
url: "https://arxiv.org/abs/2606.05770"
type: preprint
facets: [F1, F7, F13]
claims: [c3, c8, c9]
role: contrast
load: exists
read_depth: full_text
object_read: "version: arXiv 2606.05770 v1, submitted 4 Jun 2026 (8 pp.; PDF title metadata 'Hidden Burdens of AI SE'); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/garousi2026human/garousi2026human.pdf and .txt, from https://arxiv.org/pdf/2606.05770 (provenance.txt; re-downloaded 2026-12-18, hash identical), with the abstract page arxiv_abs.html; sha256 a641428d68104847d457fe44fbbed411fb9c8ffafd02aa11bd3a08a353bda486; date read: 2026-12-18. Read in full, including the reference list."
verified: verified
verified_against: "garousi2026human.pdf/.txt (sha256-matched; pdftotext reading order) and arxiv_abs.html; V5, 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read in full (arXiv v1). Page numbers are the preprint's own.

Garousi calls the piece a "column" that sits between opinion and research (p. 1). It synthesises eight
sources found in a rapid review in summer 2025: seven practitioner blogs and posts and one academic
study (Table 1, p. 2), plus the author's own industry projects. It names two hidden burdens of
AI-assisted software engineering. The **oversight burden** is "the cumulative effort required to review,
validate, repair, and integrate AI-generated artifacts" (p. 2); it scales with artifact size and scope,
and practitioners report that it can exceed the effort AI saves (p. 3). **Cognitive overload** is the
mental strain of evaluating, filtering and refining many AI suggestions: more micro-decisions, more
context switching between prompting and reviewing (p. 4). Net productivity depends on the balance
between generation speed and human validation capacity (pp. 4–5; Figure 2 is explicitly conceptual).

It offers eight heuristics (Table 2, p. 6): for oversight, scope-constrained prompting, explicit review
budgeting, tagging AI-generated code and senior review for architecture- or security-critical code; for
overload, capped prompt iterations, separating drafting from reviewing, controlling suggestion volume
and rotating AI-intensive tasks. It reports that three academia–industry projects (UK, Türkiye,
Azerbaijan) are applying them, and that at team level "lightweight coordination patterns are emerging":
tagging, senior-review thresholds, and retrospectives that sometimes discuss AI review effort (p. 7).
It suggests prompt iterations, review time per artifact and discarded suggestions as proxies for
cognitive strain in future studies (p. 4). It reports no measurement of its own.

## What the paper uses it for

- **c3 (checking AI output is labour).** Support: it defines oversight as cumulative effort and says
  review shifts the bottleneck from writing to reviewing (pp. 2–3). Evidence is practitioner opinion.
- **c9 (managers lack evidence-based levers).** Support: its levers come from experience and are not
  tested; the author says empirical validation at scale is still needed (p. 7).
- **c8 (coordination and work-design levers).** Contrast, partial: some of its levers are
  coordination devices among people (code tagging as a shared artifact, senior-review thresholds as a
  role and rule, review budgets, retrospectives), and it names them "coordination patterns" (p. 7). It
  does not derive them from any coordination or work-design theory.

**Bearing on the gaps (late addition, as asked).**
- **Gap A: no.** No data. It proposes proxies for checking load (p. 4) but measures nothing and
  relates nothing to a strain scale.
- **Gap B: narrows only slightly.** It gives job- and team-level remedies for oversight burden and
  cognitive overload in knowledge work (software engineering), which B1–B3 already found in other
  grey sources. It does not cite Bainbridge or supervisory control (no hits in the text), and it
  makes none of the three-point contrast. B's residue stands.
- **Gap D: narrows the lever-content side, not the source-theory side.** It already prescribes
  team-level coordination devices aimed partly at "mental strain" (p. 6, Table 2 preamble) and
  fatigue (rotation heuristic). Gap D of record (levers derived from Okhuysen and Bechky's integrating
  conditions, with burnout, exhaustion or overload as the diagnosed outcome) survives: no coordination
  theory, no diagnosis of strain as a failure of accountability, predictability or common
  understanding. For D3a it is not a controlled study and has no strain scale.

## Loci

Matched against `garousi2026human.txt` (sha256 above); preprint page numbers.

- "This is not a purely opinion piece, nor is it a conventional research article. It sits between the two: a structured synthesis that combines evidence from practitioner experiences in the grey literature with insights drawn from the authors’ own recent AI-in-software-engineering projects." (p. 1)
- "Eight sources were included in the evidence base. Seven came from practitioners—blogs, LinkedIn posts, and other forms of grey literature—and one was an academic paper." (p. 2)
- "We define the oversight burden as the cumulative effort required to review, validate, repair, and integrate AI-generated artifacts into production-quality systems." (p. 2, section 3)
- "We define cognitive overload as the mental strain created by evaluating, filtering, and iteratively refining AI-generated suggestions." (p. 4, section 4)
- "At the team level, lightweight coordination patterns are emerging." (p. 7, section 8)
- "Keep track of the time and energy spent reviewing and repairing AI outputs." (p. 7, section 9)

## Caution

- **Author name.** arXiv metadata: "Garousi, Vahid". The PDF byline prints "Vəhid Gəruslu", with
  Queen's University Belfast and Azerbaijan Technical University (p. 1). Same person by the email
  addresses printed; cite as on arXiv.
- **"We" with one author.** The text says "we" and "the authors" throughout; only one author is
  listed.
- **Venue.** It calls itself a column, but the arXiv record I read names no journal and no comment
  field. A published version may exist elsewhere; not searched.
- **Evidence tier.** Seven of eight sources are practitioner posts (Table 1); its claims are
  "illustrative rather than exhaustive" by its own account (p. 2). Not a strain study: no design,
  sample or measure.
- **Not on BROWSER_LIST.** Open on arXiv.

## Verification

2026-12-18, verifier V5 (Fable subagent). Verdict: **verified** (no change).

- Bibliographic fields checked (5): author "Garousi, Vahid" and title (arXiv `citation_*` tags),
  submitted 4 Jun 2026, arXiv URL, 8 pp. The byline "Vəhid Gəruslu" with Queen's University Belfast
  and Azerbaijan Technical University is on p. 1; the biography on p. 8 gives "Vahid Garousi". PDF
  sha256 matches.
- Loci: 6 of 6 occur verbatim at the stated pages and sections (sections 3, 4, 8 and 9 confirmed by
  heading positions).
- Numbers checked (6): eight sources (seven practitioner, one academic, p. 2); summer 2025; eight
  heuristics in Table 2 (p. 6); three projects (UK, Türkiye, Azerbaijan, p. 7); Figure 2 explicitly
  conceptual (pp. 5–6); "illustrative rather than exhaustive" (p. 2). Zero hits for "Bainbridge" and
  "supervisory".
- Uses: c3, c8 (partial contrast) and c9 are fair; the gap bearings are supported. `read_depth:
  full_text` is honest.
