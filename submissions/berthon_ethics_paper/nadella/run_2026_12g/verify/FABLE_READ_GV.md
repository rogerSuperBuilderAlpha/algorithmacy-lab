# FABLE_READ_GV: the read of facet GV (the voices: firms, heads of firms, their terms), run_2026_12g

*Agent-written (reader R-1, Claude, 3 Dec 2026). The read was done on Opus 5.5 because the Fable model was at
its usage limit. The author has not reviewed it and none of the text is his. Nothing here is written for the
manuscript. The reader drafted and verified none of these cards.*

## How each card was read

- **Order.** Each card was read against its saved source, and then V-1's row in `VERIFY_V-1.md` (lines 52-63)
  was read.
- **Hash.** The sha256 of the file at each card's `local_path` was recomputed: 12 of 12 match. The second
  hashed file of `microsoft2026product` (`changes.html`) also matches.
- **Text.** For HTML sources, quotations were searched in the reader's own tag-stripped text of the hashed
  `page.html`, not only in the drafter's `page.txt`. For the two PDFs, the reader ran `pdftotext` again
  (layout and raw) on the hashed PDF and read the cited pages from that. Whitespace, curly quotes and dashes
  were normalised; nothing else.
- **Locators.** Paragraph, line, item and section locators were recounted against the source (Amodei both
  essays, Altman P1-P9, Pichai P1-P42, the Anthropic post's page.txt lines 49-113, the Hassabis question
  headings, the Microsoft section headings and change-log dates, the PDF pages).
- **After the edits.** The functions of `tools/precheck.py` were imported and run on the 12 cards without
  writing any file: fields ok, sha256 match, and every Key-fact quotation found (143 of 143). Quoted strings
  elsewhere in the cards that are not in the card's own source are all one of: Gemini's words (labelled as
  such), the card's earlier wording quoted in a correction note, or a quotation from another source checked
  against that source (below).
- **Requests.** None. No network request, no git command, no browser. Edits were made only to the 12 cards
  and this file.
- `verified` values: `true` (nothing changed), `corrected` (V-1 or this read changed the card; the card says
  what under Critical notes, "Corrected by the read (R-1)"), `rejected` (moved to `cards/_rejected/`).

**The 93% figure.** Two cards (anthropic2026response, anthropic2026trustworthy) tested Gemini's "93% of
permission prompts approved without reading" and found it in neither source; the response card added that it
"has no primary in this run". The library holds a primary: `literature/cards/dxd_foundation/anthropic2026how.md`
(Anthropic, "How we built Claude Code auto mode: a safer way to skip permissions", 25 Mar 2026, S2 confirmed).
The reader opened that card's saved page, `~/iit-playground/dxd_foundation_local/pdfs/G/web/automode.html`, and
found in the standfirst, exact: "Claude Code users approve 93% of permission prompts", with "Published Mar 25,
2026". It is an approval rate. "Without reading" is not in the primary, so Gemini's wording fails while the
number holds. Both cards now say so; the source is Anthropic-authored.

## Rows

| citekey | verdict | passages opened (file and locator) | what changed |
|---|---|---|---|
| altman2026people | corrected | `page.html` (tag-stripped) and `page.txt`: byline and date; P1-P9 entire. Nine Key-fact quotations exact at P1, P2, P3, P5, P6, P7 (two), P8, P9. For the office: `operationhope2026ai/page.txt` lines 298 ("Sam Altman, CEO and Co-founder of OpenAI") and 524 ("co-chaired by OpenAI CEO Sam Altman"). For the cross-reference: `amodei2026pace2/page.txt`, Voluntary Actions, final paragraph (perplexity measure). | (1) V-1's OVERSTATED applied: "OpenAI's chief executive and president" and "two firm heads" are not on the page. Altman's office now rests on operationhope2026ai; Brockman's office is on no saved page and is labelled UNVERIFIED. (2) The Summary called the post's "people" and "humanity" collective throughout; P2 names "individual agency". Added, with no mechanism stated. |
| amodei2026pace | corrected | `page.html` and `page.txt`: the whole essay. Introduction paras 1-8 and the three listed steps; "Why Pace?" para 1 and four areas; "Embedded Evaluators" (three benefits, three access items); "Pacing Within Democracies" paras 1-6 and three listed steps; "Global Pacing" Levels 1-4; "Bottom Line"; footnote 1. Ten quotations exact; every locator recounted. Part 2's closing Proposed-Principles paragraph for the office. | (1) V-1's optional point applied: "regulation binding all frontier firms" is "all US frontier AI companies" ("Pacing Within Democracies", para 2). (2) "never with the person" was stronger than the text, which does not address the person; narrowed. (3) The office is not stated in this essay; now sourced to Part 2 ("as Anthropic’s CEO"). |
| amodei2026pace2 | corrected | `page.html` and `page.txt`: the whole essay. Introduction paras 1-10 (para 8: White House Accord); Proposed Principles opening line, items 1-5, general points 1-5, closing paragraph; Voluntary Actions paras 1-2, items 1-5, six bullets, closing two paragraphs; Going Forward paras 1-2; footnotes 1-8. Fourteen quotations exact. | (1) The receiving-end line had "published risk content" (Voluntary Actions item 1); the item promises to "work toward sharing the key content with the public". Corrected. (2) Added to the notes: the essay calls most voluntary steps "experiments or individual actions rather than permanent commitments" (Voluntary Actions, para 2). (3) V-1's count: `pages_read` now gives seven paragraphs in Proposed Principles. |
| anthropic2026response | corrected | `letter.pdf`, fresh pdftotext: pp. 1, 2, 6, 7, 8, 9, 10, 11, 12, 16, 17, 18, 19 read whole. Sixteen Key-fact quotations exact at pp. 6, 7 (three), 9 (two), 10 (two), 11, 12, 16, 18 (two), 19. Whole-text search: "93" absent; the only percentage is 16.4%. `automode.html` standfirst for the 93% figure. | (1) The Summary named the third of the "Three behaviors" (p. 10) as legible work in progress; the letter's third is "Flagging high-impact and irreversible actions" (p. 11), and legibility while running is "a related but distinct pattern" (p. 10). (2) Restored the qualifier "without abandoning per-action approval where it still proves useful" (p. 12). (3) V-1's note applied: "fund" is now "support and invest in" (pp. 17-19). (4) The 93% figure has a primary in the library (above); the note no longer says it has none. (5) The correction locator is now pp. 10-12. |
| anthropic2026trustworthy | corrected | `page.txt` lines 40-115 (the whole post), each line locator checked: 61, 63-69, 71, 75, 79, 81, 91, 99, 105, 107, 109, 111. Quotations checked in the tag-stripped `page.html`. "93" absent. For the cross-check: `anthropic2026response` p. 17 (CAISI pre-deployment evaluations). | (1) V-1's optional point applied: three principles are walked through and two "run through each" (line 75). (2) "Every party the post addresses is a user, customer, developer or enterprise" left out the industry, standards bodies, governments and policymakers addressed at lines 103-113. The person acted on does appear, once, as the recipient in an example ("sending someone an invitation", line 79). Both narrowed. (3) Line 105, "none are independently verified", concerns companies' own test methods; the notes had it cover the firm's tests in general, and the firm's own letter reports CAISI pre-deployment testing (p. 17). Narrowed. (4) Pointer to the 93% primary added. |
| google2025how | corrected | `page.html` (tag-stripped) and `page.txt`: the whole post; headings "Autonomous defense: CodeMender", "Doubling down on research…", "Securing AI agents", "Going forward…" confirmed in the HTML; both bylines and titles. Seven Key-fact quotations exact. Searched the page for "operator": absent. For comparison: run_2026_11 card `google2025secure_agents`, Summary. | The Summary, bearing and receiving-end line said the "human controller" is "the operator". The post says agents "must have well-defined human controllers" and never says who; "operator" is not on the page. All three now say the post does not name the controller, and point to google2025secure_agents, where the controller is the user who controls the agent. The feedback-route sentence now states what the post shows. V-1's record_check fix kept. |
| hassabis2024transcript | corrected | `page.html` and `page.txt`: the header line (recorded 6 Dec 2024); all 26 question headings; the answers on real impact, open science, diversity, possibilities, benefits for everyone, concerns, hopes. Eleven Key-fact quotations exact. For the office: run_2026_12 `V2/hassabis2026ai/hassabis2026ai.txt`, P1 ("cofounder and CEO of DeepMind"). Searched the transcript for train/skill/literac/educat/teach: no hit bearing on public training. | (1) "The speaker heads Google DeepMind" was not on the page; it now rests on the page's "At Google DeepMind, we’ve tried…" and "we started DeepMind" and on the Daedalus source of card hassabis2026ai. (2) A fifth answer bearing on distribution ("open sourced, freely for the world to use", "over two million researchers") was added, and serves as the locator for "without charge". (3) "developers' control" narrowed: the answer's "we" is unspecified. |
| microsoft2026data | corrected | `page.html` (tag-stripped) and `page.txt`: the whole page, every section heading listed in `pages_read`. Sixteen Key-fact quotations exact. | V-1's OVERSTATED confirmed and applied: the page says "certain Microsoft Copilot scenarios provide other mitigations, such as filters to help prevent workplace harms" and "We restrict…" ("How does Copilot block harmful content?"). The bearing's "forbids" is now V-1's "restrict, in certain scenarios" wording; the Summary carries "certain Copilot scenarios". |
| microsoft2026product | corrected | `ForOnlineServices.html`/`.txt`: Using the Online Services; Acceptable Use Policy; Copilot Credits; Responsible Use of Microsoft AI Services (whole); High-Risk Use (whole); Medical Device Disclaimer; Changes to and Availability; Use of Content for Training; Output Content; Customer Copyright Commitment (five conditions). `changes.html`/`.txt`: entries 1 May, 1 July, 1 Aug, 15 Nov 2026. Nineteen Key-fact quotations exact; both sha256 match. | (1) The Summary and bearing said a person who is not the customer appears "only" as an end user or as "the rights of others". The High-Risk Use clause names "any person" and requires the customer to keep "the safety of people, property, and the environment" at a reasonable, appropriate and legal level. Added to both places, with the duty placed on the customer. (2) The copyright defence carries five conditions; the Summary now says the safety-systems condition is one of them. |
| openai2025korea | corrected | `blueprint.pdf`, fresh pdftotext (layout and raw): pp. 2, 15, 17, 18, 19, 21, 22, 24 and 25 (Stargate passages), 27. Eleven Key-fact quotations exact. The p. 18 layout shows the "Growing demand for AI literacy" Education row at the top of p. 18, continuing the p. 17 table ("Window of opportunity for action"); the card's p. 18 locator holds. | (1) The bearing read the paper as support for E9 (provider capture) with one counter. Page 22, which the drafter skimmed, asks for a roadmap that "mitigates the risks associated with overdependence or strategic vulnerabilities" in partnerships with global AI developers. That is now in the Counter; E9 stands, since the remedy proposed is still adoption through frontier providers (pp. 18-19). (2) The "AI nation package" is hedged ("could evolve into", p. 27); the Summary now says so. |
| operationhope2026ai | corrected | `page.html` (tag-stripped) and `page.txt`: Background and Vision (whole paragraph, including "December 11, 2023"); council description; focus areas (the "eight (8)" line and thirteen headings, recounted); Methodological Approach; the ten principles (recounted); Council’s Intended Outcomes; AILP3® notice; In the News (three items); members (twelve, recounted). Ten Key-fact quotations exact. | The Summary said "Its stated deliverable is" AILP3®. The page calls it "a deliverable", and the Intended Outcomes list others (ethics guidelines and best practices). Now "One stated deliverable", with its announcement at the 2024 HOPE Global Forum (AILP3® notice). V-1's date fix kept. |
| pichai2026ai | corrected | `page.html` (tag-stripped) and `page.txt`: editor's note; the speech P1-P42 recounted ("Why bold?" is P14); headings "New era of discovery", "Act bold", "Be responsible" (before P26), "Work through this moment together"; byline. Thirteen Key-fact quotations exact. | V-1's optional wording applied to the receiving-end line: "tool yes" rested on P26-P29 (access stated as a duty, infrastructure investment); the tools that reach persons are at P18 (AlphaFold database "open to the world") and P23 (forecasts to "millions of farmers"), now cited. Nothing else changed. |

## Counts

true 0 · corrected 12 · rejected 0.

## For the lead

- The repo's CLAUDE.md asks every session to branch and push before editing. This read ran no git command, as
  its brief requires; the card edits are in the working tree only.
- Offices: Brockman's office (altman2026people) is UNVERIFIED in this run. Hassabis's office now rests on a
  run_2026_12 source, not on a page saved in this run.
- No card here was rejected. The changes of most weight for the argument are the E9 counter on openai2025korea
  (p. 22), the High-Risk Use duty on microsoft2026product, the unnamed "human controller" on google2025how,
  and the third oversight behaviour on anthropic2026response.
