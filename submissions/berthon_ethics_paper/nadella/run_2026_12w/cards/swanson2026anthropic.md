---
citekey: swanson2026anthropic
title: Anthropic Education Report: The AI Fluency Index
authors: Swanson, Kristen; Bent, Drew; Ludwig, Zoe; Dakan, Rick; Feller, Joe
year: 2026
doi: null
source_basis: full-text
pages_read: whole page (introduction; "Measuring AI fluency"; iteration section; "When creating outputs, users become more directive but less evaluative"; advice; "Limitations"; "Looking ahead"; BibTeX; acknowledgements; footnotes and appendix notes)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WM/anthropic2026fluency/page.html
sha256: 55424849b14532b45aad31218849e518704f937e54371938708195be0c3671ed
verified: true
structure_sections: F4; R3; method
type: firm research report (web page)
venue: Anthropic Education Report, published 23 February 2026; served at academy.claude.com (anthropic.com/research/AI-fluency-index redirects there)
source_url: https://academy.claude.com/tutorials/the-ai-fluency-index
record_check: no DOI. The page's own BibTeX (@online swanson2026aifluency) gives the five authors, title, date 2026-02-23 and URL; "Originally published February 23, 2026" on the page. Requested https://www.anthropic.com/research/AI-fluency-index, redirected to the academy URL; text extracted to page.txt
facet: WM
supersedes: none
written: 2026-12-05
---

## Summary

Read in full. Anthropic coded 9,830 multi-turn Claude.ai conversations from one week in January 2026 for 11 of the 24
behaviours in the 4D AI Fluency Framework (developed by Dakan and Feller with Anthropic), the 11 visible in chat. In
the 12.3% of conversations that produced artifacts (code, documents, apps), users did more to direct the model at the
outset (clarifying goals, specifying formats, giving examples) but less to evaluate the result (identifying missing
context, checking facts, questioning reasoning). The report offers three explanations without choosing: polished
outputs discourage scrutiny; artifact tasks need less factual precision; or users evaluate outside the chat, which
the method cannot see. It states that the sample skews to early adopters, covers one week and one platform, and
omits all behaviours about responsible use of outputs.

## Key facts it relies on

- Sample: Anthropic used its privacy-preserving tool to "study 9,830 conversations that included several back-and-forths with Claude on Claude.ai during a 7-day window in January 2026" ("Measuring AI fluency"; page.txt l. 16) [quote]
- Share with artifacts: "12.3% of conversations in our sample involved artifacts, including code, documents, interactive tools, and other outputs" (section "When creating outputs..."; l. 25) [quote]; n = 1,209 with artifacts against 8,621 without (figure caption, l. 28) [paraphrase]
- More directive: "these conversations are more likely to see users clarify their goal (+14.7pp), specify a format (+14.5pp), provide examples (+13.4pp), and iterate (+9.7pp) compared to non-artifact conversations" (l. 26) [quote]
- Less evaluative: "in conversations where artifacts are created, users are less likely to identify missing context (-5.2pp), check facts (-3.7pp), or question the model's reasoning by asking it to explain its rationale (-3.1pp)" (l. 27) [quote]
- Explanation 1, polish: "It might be that Claude is creating polished, functional-looking outputs, for which it doesn't seem necessary to question things further" (l. 29) [quote]
- Explanation 2: "it's also possible that artifact conversations involve tasks where factual precision matters less than aesthetics or functionality" (l. 29) [quote]
- Explanation 3: "Or users might be evaluating artifacts through channels we can't observe" (l. 29) [quote]
- Sample limit: "these users likely skew towards early adopters who are already comfortable with AI" ("Limitations", l. 38) [quote]
- Coverage limit: "All behaviors related to the responsible and ethical use of AI outputs occur outside of these conversations, and are not captured." ("Limitations", l. 39) [quote]

## Critical notes

- Anthropic-authored; corroborate. A firm's analysis of its own users' conversations with its own product, measured
  by a framework developed "in collaboration with Anthropic" (l. 14). Not peer-reviewed. No independent replication
  of the artifact finding was found. Partial corroboration of the direction only: lee2025impact (CHI 2025, Microsoft
  Research authors, self-report) finds higher confidence in GenAI associated with less critical thinking;
  fernandes2026ai (Computers in Human Behavior) finds users overestimate their AI-assisted performance. Neither tests
  artifacts or polish. The OECD notes the same worry about "polished final products" in assessment
  (oecd2026digital, p. 48), without data.
- Lead 42 found as stated, with a qualification: "polished-artifact finding" is one of three explanations the report
  offers and does not test; the measured finding is directive up, evaluative down in artifact conversations, by 3 to
  5 percentage points on the evaluative side.
- Effect sizes are small on the evaluative side (-3.1 to -5.2 points) and binary per conversation; no significance
  tests are reported on the page.
- For R3: it is an observational measure of behaviour in use, at the system, by the supplier. That is the kind of
  measure R3 asks for (what a person does with the system in place, DECISIONS D11) but held and run by the firm,
  which D4's guard assigns away from the supplier. It measures the principal (the user), not a person the system acts
  on.
- Bearing: supports F4b in part (fluency judged by what users do, a better measure than credentials, yet run by the
  supplier on its own platform); narrows R3 (a working in-use measure exists, but supplier-held and blind to the
  responsible-use behaviours); method.
- Draft lines: L418-426 (F4b, the credential and the record of trainings), L743-747 (R3 slot), L774 (Table 3,
  competence row, "measure what the person acted on can do").
