---
key: jaidka2026why
apa: "Jaidka, K., & Cai, M. (2026). Why we believe chatbots: Trust calibration as a design problem. *Frontiers in Psychology*, *17*, Article 1935527. https://doi.org/10.3389/fpsyg.2026.1935527"
authors: "Jaidka, Kokil; Cai, Mengxuan"
year: 2026
title: "Why we believe chatbots: trust calibration as a design problem"
venue: "Frontiers in Psychology"
volume: "17"
issue: ""
pages: "Article 1935527"
doi: "10.3389/fpsyg.2026.1935527"
url: "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1935527/pdf"
type: article
facets: [F35]
claims: [q9, q8, q0, q6]
role: support
load: load-bearing
read_depth: full_text
object_read: "Frontiers open-access PDF (CC BY), 14 pages, fetched by S4 (FETCH_LOG.tsv row, openalex_best_oa_pdf); ~/iit-playground/dxd_animation_local/pdfs/jaidka2026why/jaidka2026why.pdf, sha256 b71cc597b89c03e60b1ff7fbdf50735d242c0671df380ba61e1b50a9d3f90fc7 (recomputed 2026-12-05, matches sha256.txt and FETCH_LOG.tsv); two-column, so I made a reading-order layer on 2026-12-05 with pdftotext -raw, jaidka2026why.ro.txt (sha256 d48c74a8d7e3a0b25094c29f79c0f9d97d81626f5e322f21e8cc32b80c0c46f0), in the same local folder; body pp. 1–12 and end matter read in full, references skimmed; Crossref record crossref.json"
verified: corrected
verified_against: "Frontiers OA PDF jaidka2026why.pdf (sha256 b71cc597…, recomputed, matches sha256.txt); layout layer jaidka2026why.txt and reading-order layer jaidka2026why.ro.txt (hashes recomputed; ro matches the card); all 16 loci matched verbatim with spaces in a default-mode pdftotext extraction made in the session scratchpad (not under the repo) and with spaces ignored in the ro layer; pages mapped per page; reference list checked for Chapekis 2025; crossref.json; 2026-12-05, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

**Scholarship: a conceptual synthesis (article type "Hypothesis and Theory") with eight testable propositions; no new data.** Kokil Jaidka and Mengxuan Cai (National University of Singapore) argue that users trust LLM chatbots on "surface qualities such as fluency, confidence, and speed", that this trust is **miscalibrated** in both directions — overtrust (misuse) and distrust (disuse) — and that miscalibration "is a design problem before it is a user problem" (pp. 1–2). They define trust in a chatbot as "a user’s willingness to accept and act on its outputs without independent verification" (p. 3). "Belief" in their title means accepting answers, not believing in a character.

**Diagnosis.** Fluent, confident answers persuade (fluency bias; CASA heuristics) while the process stays hidden: "users are given strong cues to believe and weak means to check" (p. 2). Transparency features exist but are inert: in a passive tracking study of 900 United States adults they cite (Chapekis 2025), users who met an AI-generated summary clicked a cited source in it in 1% of visits (p. 2). [S6] The reference list gives Chapekis 2025 as a Pew Research Center short read, "Google Users are less Likely to Click on Links When an AI Summary Appears in the Results"; the in-text citation prints it as "(Chapekis, Frontiers in Psychology 2025)". The data concern AI summaries in Google search results, not chatbot conversations. Overtrust is also affective: they cite users of a mental-health chatbot reporting attachment and wellbeing benefits without being able to verify it (Fitzpatrick et al. 2017), and companionship bonds irrespective of accuracy (Skjuve et al. 2021) (p. 4). Overtrust and distrust "often coexist within the same person" (p. 4).

**Typology.** Ability to verify × motivation to verify gives four positions (fig. 1), and "a profile is therefore a position, not an identity" (p. 5).

**Two families of remedy.** *Interpretability affordances* (pp. 5–7): source transparency, rationale generation (only paired with sources and presented "as a useful account and not as a faithful report"), uncertainty expression, interactive scrutiny, progressive disclosure. All "wait for the user to act" (p. 7). *Engagement mechanisms* (pp. 7–9; Table 1): cooling-off periods, engagement gates, dialogue scaffolds, adaptive friction, social verification signals, commitment prompts. Friction is off by default and triggered only when a query is high-stakes **and** behaviour suggests uncritical acceptance; every step is skippable (p. 9). Reason's Swiss cheese model is the frame: layers cover each other's holes (p. 9). The propositions define a calibration gap C (mean confidence minus proportion correct) and predict, among other things, that friction past calibration backfires (P6) and that for distrusting users friction makes things worse (P8) (pp. 9–11). They say "every mechanism must be treated as an empirical hypothesis" (p. 9).

**Who deploys it.** "Deliberate design … presupposes a deployer"; friction runs against platforms' engagement metrics, so they look to regulation (the EU AI Act) and institutional procurement; calibrated trust is "a shared product" of designers, educators, regulators and buyers (p. 11).

Funding: Singapore Ministry of Education; no conflict of interest declared; the authors declare generative AI was used "to improve language and readability only" (end matter).

Chain link: **AI** only.

## What the paper uses it for

- **q9 (what belief in an AI does) — supports rival answer B (it depends; harms in both directions), AI link; stretches if read as "belief in a character".** Overtrust leads to acting on fabricated or wrong answers (their cited cases: bromide poisoning after a dietary suggestion, fabricated legal citations, p. 3); distrust cuts users off from help (p. 4). The benefit side is affective: reported wellbeing and companionship despite no verification (locus 8, second-hand). Their object is trust in outputs; they do not discuss fictional characters (keyword check below).
- **q8 (does showing the workings keep them in mind) — supports rival answer B for passive showing, answer A only for engaged showing, AI link.** Shown sources are "seldom consulted" (locus 5; the evidence is a Pew short read on AI summaries in Google search results, not on chatbots, so carrying it to chatbots is the authors' step [S6]), and the problem is "the inertness, not the absence, of transparency" (locus 4). Their remedy is to build checking into the exchange (loci 13, 14). The forcing-function result they cite (Buçinca et al. 2021, locus 13) and first-person hedges (locus 12) are the only tested pieces, both second-hand; their own mechanisms are untested proposals.
- **q0 (do order, pace and display change what people detect and choose) — weak support for answer A, second-hand, AI link.** Delay and forcing reduce overreliance (locus 13), and display fluency raises judged truth (Reber & Schwarz 1999, p. 2; a rating, which answer B would discount). Cooling-off periods are a pacing intervention they propose but have not tested.
- **q6 (parties) — more than two, AI link.** Beyond user and chatbot they name the deployer, platform engagement metrics, regulators, institutional buyers and educators (loci 15, 16). The platform's interest runs against the user's (friction costs engagement, p. 11).
- **Keyword check (layout layer, body before references):** "puppet" 0, "animat" 0, "stop motion" 0, "theatre/theater" 0, "illusion" 0, "fiction" 0 (the single hit is in a reference), "character" 1 ("These characteristics persist", p. 2). No mention of puppetry, animation, theatre or fiction.
- **Cuts against the restart (R34).** Their opacity is about verifying answers, and their remedy is the opposite of an animator's: interrupt fluency and make the user check (friction, gates). If the restart says designers should apply an animator's craft to keep the illusion running smoothly, this paper argues that smooth fluency is the problem.

## Loci

Matched against the reading-order layer `jaidka2026why.ro.txt` with whitespace ignored (the -raw layer drops spaces between words on many lines), and each quotation's opening words checked with `grep -F` in the layout layer `jaidka2026why.txt`, which keeps the spaces. Printed page numbers ("Frontiers in Psychology 0*n*"; PDF page = printed page). No locus contains inner quotation marks.

1. "This article treats miscalibration as a design problem and develops a framework for recalibrating user trust." Abstract, p. 1.
2. "we state eight testable propositions that link each intervention to the users it serves." Abstract, p. 1.
3. "users are given strong cues to believe and weak means to check." p. 2.
4. "The problem this article addresses is therefore the inertness, not the absence, of transparency" p. 2.
5. "Behavioral data confirm that sources are shown but seldom consulted." p. 2.
6. "We define trust in a chatbot as a user’s willingness to accept and act on its outputs without independent verification." p. 3.
7. "Conversational fluency activates such heuristics." p. 4.
8. "Fitzpatrick et al. (2017) found that users of a mental health chatbot reported emotional attachment and wellbeing benefits despite having no means of verifying its responses." p. 4.
9. "The two failures do not belong to two separate groups of users. They often coexist within the same person." p. 4.
10. "User effort alone cannot close a gap that design has created." p. 4.
11. "Therefore, a single design misstep can produce both miscalibrations." p. 6.
12. "First-person hedges reduce overreliance more effectively than generic third-person disclaimers (Kim et al., 2024)." p. 7.
13. "showed that cognitive forcing functions, such as delaying the AI’s recommendation or asking the user to answer before seeing it, reduce overreliance more effectively than explanations do, though at a measurable cost to satisfaction." p. 7 (Buçinca et al. 2021, as reported).
14. "Finally, every mechanism must be treated as an empirical hypothesis." p. 9.
15. "Deliberate design, in turn, presupposes a deployer, and a framework of this kind must say who that would be." p. 11.
16. "Calibrated trust in chatbots is therefore a shared product." p. 11.

## Caution

- **No new data.** Every empirical statement is a citation (Chapekis 2025, a Pew Research Center short read on Google search, mis-cited in the text as *Frontiers in Psychology* [S6]; Fitzpatrick et al. 2017; Buçinca et al. 2021; Kim et al. 2024; the authors' own Jaidka et al. 2026 experiment), unchecked here.
- **Recent and fast.** Received 12 July 2026, accepted 21 August, published 8 September 2026 (front matter). Hypothesis-and-theory article in an open-access mega-journal.
- **Text layer.** The -raw layer loses inter-word spaces on many lines, so a plain `grep -F` of a whole quotation can fail on it; see the Loci note for how each was matched.
- **"Believe" ≠ belief in a character.** Do not cite for q9 as evidence about users' beliefs in an AI persona.

## Verification

2026-12-05. S6 verifier (Opus 5.5), not the writer. **Verdict: corrected.** The source behind "seldom consulted" is now identified, and the q8 bullet marks the stretch.

- **Hash.** sha256 of `jaidka2026why.pdf` recomputed: b71cc597…f90fc7, matching `object_read` and `sha256.txt`. The ro-layer hash also matches.
- **Record.** `crossref.json`: Kokil Jaidka and Mengxuan Cai, *Frontiers in Psychology* 17, article number 1935527, no issue, DOI 10.3389/fpsyg.2026.1935527, published 8 September 2026, journal-article. The `apa` string, volume, article number and DOI match. The front matter gives received 12 July, revised 16 August, accepted 21 August, published 8 September 2026.
- **Loci and the two layers.** All 16 are verbatim on the pages given (PDF page = printed page). The ro layer drops spaces, and its line-end hyphens break locus 7 ("heuris-tics"). The layout layer sets the two columns side by side, so whole sentences cannot be matched in it. I therefore matched every locus, with spaces, in a default-mode `pdftotext` extraction written to the session scratchpad (outside the repo). All 16 matched. The ro layer, with spaces ignored, matched 15; the 16th fails only at the hyphen.
- **Kind of work.** "TYPE Hypothesis and Theory" is in the front matter. It is a conceptual synthesis with eight propositions and no new data (the abstract, locus 2; p. 9, locus 14). Correct.
- **"Seldom consulted."** The passage (p. 2) reads: "Behavioral data confirm that sources are shown but seldom consulted. In a passive tracking study of 900 United States adults, users who encountered an AI-generated summary clicked a cited source within it in only 1% of visits, and clicked any result link about half as often as users who saw no summary (Chapekis, Frontiers in Psychology 2025)." The reference list gives "Chapekis, A. (2025). Google Users are less Likely to Click on Links When an AI Summary Appears in the Results. Washington, DC: Pew Research Center". It is a Pew short read about Google search, not a *Frontiers* article and not about chatbots. **Changed:** "What it argues", the q8 bullet and Caution now say this. Pew was not opened; this rests on the paper's own reference list.
- **"Believe."** Correctly glossed. Trust is defined as "a user's willingness to accept and act on its outputs without independent verification" (p. 3, locus 6). "Believe" in the body means accepting fluent outputs: "people believe smoothly presented information more readily" (p. 2), "strong cues to believe" (p. 2), "asked to believe systems they cannot interrogate" (p. 5). It never means believing in a character. "fiction" appears only in a reference title (Dahl et al., "Large legal fictions"), and "character" only in "characteristics".
- **Other statements checked.** Bromide poisoning (Eichenberger et al. 2025, p. 3). Fitzpatrick et al. 2017 and Skjuve et al. 2021 (p. 4). Reber and Schwarz 1999, on fonts judged more truthful (p. 2). "a position, not an identity" (p. 5). EU AI Act and procurement (p. 11). The generative-AI statement ("to improve language and readability only"). All as stated.
- **Claim bullets.** q9 (B; outputs, not characters) is fair and flags its own stretch. q8 is fair once the evidence's scope is added (above). q0 is weak and second-hand, as the bullet says; Reber and Schwarz measured judged truth, which is a rating. q6 rests on loci 15 and 16 and p. 11. Fair.

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 14 found, 2 found with spaces lost (the reading-order layer drops spaces), 1 not-found (the running header pattern in the card's note); two loci read against the card (p. 2, "sources are shown but seldom consulted"; p. 2, "the inertness, not the absence, of transparency"); frontmatter against the Crossref record; claim uses.
- Changed: nothing.
- For the author: a conceptual paper. Every empirical statement in it is a citation, and the one behind "seldom consulted" is a Pew note on AI summaries in search results, not on chatbots; the article's own reference misattributes it. Read the cited studies before the paper repeats any of their findings. "Believe" here means accepting an answer, not believing in a character.
