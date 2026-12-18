---
key: graf2025more
apa: "Graf, B., Müller, R., Ellwart, T., & Antoni, C. H. (2025). More or less? Effects of different levels of automation of a software agent on information overload, workload, and stress perceptions. *Computers in Human Behavior Reports*, *19*, Article 100727. https://doi.org/10.1016/j.chbr.2025.100727"
authors: "Graf, Benedikt; Müller, Rebecca; Ellwart, Thomas; Antoni, Conny Herbert"
year: 2025
title: "More or less? Effects of different levels of automation of a software agent on information overload, workload, and stress perceptions"
venue: "Computers in Human Behavior Reports"
volume: "19"
issue: ""
pages: "100727"
doi: "10.1016/j.chbr.2025.100727"
url: ""
type: article
facets: [F3, F12]
claims: [c4, c6]
role: contrast
load: load-bearing
read_depth: abstract
object_read: "version: abstract only, OpenAlex record W4411584704 (Crossref record has authors, volume 19, August 2025, licence CC BY-NC 4.0, no abstract); place: ~/iit-playground/cmr_algorithmacy_local/pdfs/graf2025more/openalex.json and crossref.json; date read: 2026-12-18; sha256: not recorded for the JSON records; full text not read: the article is gold OA but its copies are on sciencedirect.com (not fetched per the run's rule), research.tue.nl (Cloudflare challenge, not bypassed) and Göttingen Research Online (403); Consensus get_full_text returned no text"
verified: corrected
verified_against: "OpenAlex W4411584704 abstract (rebuilt from the inverted index); Crossref record incl. licence; 2026-12-18"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Abstract only (OpenAlex). Graf, Müller, Ellwart and Antoni ask how the automation level of a software
agent affects stress and technostrain, and whether lower workload and information overload mediate the
effect. In a pre-registered randomized within-subject experiment, 108 people worked with a software
agent at four automation levels in random order and rated overload, workload, stress and technostrain
after each level. Information overload (η² = .55), workload (η² = .71), stress (η² = .63) and
technostrain (η² = .48) all fell as automation rose. Stress and technostrain fell through lower workload
(β = −.56) and not through lower information overload (β = .06, p = .331). They conclude that
organizations can use higher agent automation to reduce technostrain.

**Strain-study record.** Design: pre-registered within-subject experiment, four automation levels,
randomized order. Strain measure: rated stress and technostrain (instruments and validation not in the
abstract). Use volume: fixed by design. Supervision or mode: automation level manipulated; what the
participant had to check or supervise at each level is not in the abstract. Setting and sample: 108
participants; task and population not described in the abstract.

## What the paper uses it for

- **c4 (supervising automation is costly).** **Contrast**: in a software-agent task (the abstract does
  not describe the task), more automation meant less rated stress, not more. Counts against reading c4 as "more automation, more
  supervisory strain". Whether higher levels left participants a checking role is unknown from the
  abstract, so it cannot yet say whether supervising was light or absent.
- **c6 (rival accounts).** **Contrast** in favour of the workload account: the effect ran through
  workload, which is the rival that SOURCE calls too uniform (W5).

## Loci

None (abstract card).

## Caution

- Abstract only; full text is OA but every reachable copy was blocked or disallowed. Goes to
  BROWSER_LIST (open the ScienceDirect PDF in a browser).
- The abstract prints "p < 001" (decimal point missing) for the four η² results; the card gives
  the η² values only.
- OpenAlex lists an OSF registration (10.17605/osf.io/pv4tr); FETCH_LOG shows osf.io/pv4tr returned a
  non-PDF page; not read.

## Verification

- 2026-12-18, verifier V4 (subagent; ran on Opus 5.5, not Fable). Verdict: **corrected**.
- Checked: no quotations in Loci (abstract card); 9 numbers against the OpenAlex abstract (108, four
  levels, η² .55/.71/.63/.48, β −.56, β .06 with p = .331, the "p < 001" misprint); the conclusion
  ("organizations can use automation of software agents to reduce technostrain"); 9 bibliographic
  fields against Crossref (four authors, 2025, title, venue, volume 19, article 100727, DOI, CC BY-NC
  4.0 vor licence dated 2025-06-17).
- Changed: "office-type agent task" removed; the abstract does not describe the task, as the card's own
  strain-study record says.
