---
citekey: anthropic2026response
title: Response to NIST CAISI Request for Information: Security Considerations for Artificial Intelligence Agents (Docket No. NIST-2025-0035)
authors: Anthropic
year: 2026
doi: null
source_basis: partial-text
pages_read: pp. 1-3, 6 (lines 248-258 only), 7-12, 15-16, 18-19 of 19 (PDF page numbers; the text file splits pages at form feeds, confirmed with pdftotext -f/-l for pp. 10, 12, 18, 19); the whole text was searched for "93", "%", "permission", "approv", "consent", "deployer", "log", "affected", "third part"
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GV/anthropic2026response/letter.pdf
sha256: 4655cbb7113c38bf2fc6ca67e4ddb22d90dbe2a297544f351b3dc4df85c574e9
verified: corrected
structure_sections: voice; F3; F4; E7; E11; correction; counter
type: regulatory comment letter
venue: letter to the Center for AI Standards and Innovation, NIST, U.S. Department of Commerce, dated 9 March 2026, "Submitted via regulations.gov"; 19 pp.
source_url: https://www-cdn.anthropic.com/43ec7e770925deabc3f0bc1dbf0133769fd03812.pdf
record_check: publisher's own PDF, fetched 2026-12-03 (200, application/pdf, 19 pp.); p. 1 gives date 9 March 2026, addressee CAISI/NIST, "Re: Request for Information: Security Considerations for Artificial Intelligence Agents", "Docket No. NIST-2025-0035"; PDF title metadata "NIST RFI on Agentic Security"; no formal title on the letter, title built from the Re: line; regulations.gov docket copy not fetched
facet: GV
supersedes: none
written: 2026-12-03
---

## Summary

Read: pp. 1-3, 7-12, 15-16 and 18-19 of 19 and one passage of p. 6, chosen by searching the text; pp. 4-5, most of 6, 13-14 and 17 (incident definitions, threat vectors, defence detail, standards governance) not read. Anthropic answers a NIST request for information on agent security. It frames the problem as balancing security against innovation and warns against rules that lock in design patterns. It treats agent security as a property of four layers (model, tools, harness, environment) and says the harness and environment, not the model, decide what an agent can do when something goes wrong. It describes three oversight behaviours: the model surfacing uncertainty (16.4% of turns on the most complex tasks), presenting a plan before execution (Plan Mode), and flagging high-impact and irreversible actions (pp. 10-11); legible work in progress (Claude Cowork) is given as a "related but distinct pattern" (pp. 10-11). It names "consent fatigue" as the risk when an agent takes hundreds of actions and says oversight must shift to plan review, model-surfaced uncertainty and flagging irreversible actions, "without abandoning per-action approval where it still proves useful" (p. 12). Its empirical section reports that experienced users auto-approve about twice as often as new users but interrupt more, and concludes that oversight has moved rather than fallen. Government is asked to support and invest in measurement, benchmarks and shared definitions (pp. 17-19: "supporting organizations building standardized benchmarks", "further investment in reusable evaluation environments", "working toward shared definitions and metrics"). The parties named are developers, deployers, users, consumers, website owners and government; the letter has no passage on a person an agent acts upon who is not its user.

## Key facts it relies on

- Date and addressee: "March 9, 2026", "Center for AI Standards and Innovation", "Docket No. NIST-2025-0035" [paraphrase of p. 1 letterhead fields]
- Against per-action approval as the norm: "If every action requires human approval, much of the efficiency benefit disappears, and the person might as well do the task directly." [quote] (p. 7)
- "The goal is not unsupervised agents but well-designed oversight, where humans set direction, review outputs, and intervene when something goes wrong, rather than approving each intermediate step." [quote] (p. 7)
- Government's role: "facilitating an ecosystem where developers, deployers, and consumers have the information they need to make sound security decisions." [quote] (p. 7)
- Four layers: "Agent security is a property of the whole system, not just the model." [quote] (p. 9); "What an agent can do when something goes wrong is determined by the harness and the execution environment, not by the model." [quote] (p. 9)
- Model-surfaced uncertainty: "On the most complex tasks, Claude asks for clarification on 16.4% of turns, more than twice the rate on minimal-complexity tasks." [quote] (p. 10; source given as Anthropic, "Measuring Agent Autonomy", n. 19)
- Plan review is "not a replacement for per-action approval, which remains an important control" [quote] (p. 10)
- The record lives in the harness: it is "the natural home for observability and verification, the logging, hooks, and transcript records that let a reviewer or an automated monitor understand what the agent did and why." [quote] (p. 11)
- Consent fatigue: "When an agent is taking hundreds of actions per session, the risk is consent fatigue, where users habituate to clicking through approval prompts and the control stops providing the check it was designed to provide." [quote] (p. 12). Stated as a risk; no rate or percentage is given.
- Deployers' established practices include "maintaining audit logs that support incident investigation" [quote] (p. 6)
- "Experienced users auto-approve roughly twice as often as new users and also interrupt Claude more often mid-execution." [quote] (p. 18); "Oversight has not decreased, it has moved." [quote] (p. 18)
- "This points toward investing in interruptibility and legibility over ever-more-granular permission prompts." [quote] (p. 19)
- Gatekeeping on the open web: "Individual website owners should decide how agents interact with their content." [quote] (p. 16)

## Critical notes

Anthropic-authored; corroborate. Interested source as well: a firm commenting to a regulator on rules for its own products. The 16.4% (p. 10) and the "roughly twice as often" auto-approval finding (p. 18) come from Anthropic's own "Measuring Agent Autonomy" (nn. 2, 19, 24): no independent corroboration found. Limits: partial reading (13 of 19 pages, one of them in part); the unread pages were searched, not read.

GEMINI checks (detail in facets/GV.md §5): the figure "93% of permission prompts approved without reading" is not in this letter (whole-text search for "93" and for "%": the only percentage in the letter is 16.4%). Gemini also calls this "Anthropic's April 2026 NIST filing"; the letter is dated 9 March 2026 (p. 1). The nearest passage is the consent-fatigue sentence (p. 12), which names the risk and gives no figure. The 93% figure has no primary in this run, but it has one in the library: Anthropic, "How we built Claude Code auto mode: a safer way to skip permissions", 25 Mar 2026, carded as literature/cards/dxd_foundation/anthropic2026how.md, whose opening reads "Claude Code users approve 93% of permission prompts" (exact in the saved page, dxd_foundation_local/pdfs/G/web/automode.html, checked by R-1). It is a rate of approvals, not of approvals "without reading": Gemini's "without reading" is not in that primary. It is Anthropic-authored too. Gemini's "clarification sought on 16.4% of complex turns" holds against p. 10 ("On the most complex tasks ... 16.4% of turns"). "All four layers working together" is not in this letter (it frames "four layers", p. 9); that phrase is in anthropic2026trustworthy.

Bearing: supports F3 and E7 (records sit in the harness the developer or deployer runs, p. 11; the reader of the record is "a reviewer or an automated monitor", not the person acted on). Supports E11 by the firm's own account of consent fatigue (p. 12). Supports F4 in part: oversight is moved from per-step approval to the user's direction and intervention (p. 7, p. 18), so the burden of noticing stays with the user. Correction: plan review, model-surfaced uncertainty and flagging irreversible actions (pp. 10-12) move part of the check onto the artifact. Counter: the letter asks for shared benchmarks and published findings (pp. 8, 19), which would make agent security legible to outsiders.

Gives the person on the receiving end: tool no (not addressed); competence no; control no for the person acted on (controls are for users, deployers and website owners, pp. 7, 10, 16); record partial (logging and transcript records exist in the harness, p. 11, and deployers keep audit logs, p. 6, but none is stated as available to the person acted on); recourse no (nothing stated).

Corrected by the read (R-1), 3 Dec 2026: (1) The Summary named the third of the "Three behaviors" (p. 10) as legible work in progress; the letter's third is "Flagging high-impact and irreversible actions" (p. 11), and work made legible while it runs is "a related but distinct pattern" (p. 10). (2) The Summary dropped the letter's qualifier that oversight shifts "without abandoning per-action approval where it still proves useful" (p. 12); restored. (3) V-1's note applied: "fund" is now "support and invest in", the letter's own terms (pp. 17-19). (4) The 93% figure: the note said it "has no primary in this run"; corrected to point to the library's Anthropic primary (anthropic2026how), with the wording checked in its saved page. (5) The correction locator for the three behaviours now reads pp. 10-12. All quotations exact in a fresh pdftotext of the hashed PDF; "93" occurs nowhere in the letter and its only percentage is 16.4%.
