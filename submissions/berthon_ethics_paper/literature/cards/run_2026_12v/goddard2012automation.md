---
citekey: goddard2012automation
title: Automation bias: a systematic review of frequency, effect mediators, and mitigators
authors: Goddard, Kate; Roudsari, Abdul; Wyatt, Jeremy C
year: 2012
doi: 10.1136/amiajnl-2011-000089
source_basis: full-text
pages_read: whole article (PMC HTML, no page numbers; cited by section heading)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RW/goddard2012automation/page.html
sha256: 1e4bba10dbee3becd206112f5d3f9c7dc3a9be2a8f2e878de4f9bcd2efc1c19e
verified: corrected
structure_sections: R1; counter
type: article
venue: Journal of the American Medical Informatics Association 19(1), 121-127
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751/
record_check: crossref https://api.crossref.org/works/10.1136/amiajnl-2011-000089
facet: RW
supersedes: none
written: 2026-12-05
---

## Summary

Read in full (PMC copy; cited by section because the HTML carries no page numbers). A systematic review of automation
bias (over-reliance on decision support) and automation-induced complacency, mainly in healthcare, drawing on 74 of
13,821 retrieved papers. A small pooled analysis of four clinical studies found that wrong advice from a decision
support system raised the risk of a wrong decision by 26%. Mediators include experience, trust and confidence,
workload, task complexity and time pressure. Mitigators are of two kinds: implementation factors (training, user
accountability) and system design factors (where advice sits on the screen, updated confidence levels, giving
information rather than commands). The review finds that design can cause the bias as well as reduce it: prominent
advice is followed more often when wrong. Evidence on training is mixed. The authors conclude that the evidence is enough "to imply that it is a consistent effect", though it "is postulated frequently but lacks clear empirical evidence" (Overall conclusion).

## Key facts it relies on

- Scope: "Of 13 821 retrieved papers, 74 met the inclusion criteria." Abstract [quote].
- Size of the effect: erroneous advice was followed more in decision-support groups than in controls, and "when in error the CDSS increased the risk of an incorrect decision being made by 26%" (risk ratio 1.26, 95% CI 1.11 to 1.44, four pooled studies). Findings [quote].
- "Mitigators of AB included implementation factors such as training and emphasizing user accountability, and DSS design factors such as the position of advice on the screen" Abstract [quote].
- Design can increase the bias: Berner et al. found that "prominent incorrect advice is more likely to be followed". Automation bias avoidance, Design of DSS [quote].
- Training is mixed: it may help recognise system error, "However, Parasuraman et al cite a Mosier et al" study implying training had no impact on automation bias; complacency is more clearly reduced by training than automation bias. Automation bias avoidance, Implementation factors [quote and paraphrase].
- Status displays (information) make imperfect systems less likely to cause the bias than command displays, which cut out a step in the decision. Design of DSS [paraphrase].
- "It is postulated frequently but lacks clear empirical evidence." Overall conclusion [quote].

## Critical notes

A peer-reviewed systematic review in a medical informatics journal; 2012, so it predates generative AI. The 26% figure
rests on four pooled studies. It counts against a strong form of R1 in two ways. First, moving judgement into a system
creates a new failure mode (the person follows the system when it is wrong). Second, the review lists training among
the mitigators, so it does not show that training the person is useless. It supports a narrower R1: how the system is
designed (information rather than command, low prominence, live confidence) changes how much of the work stays with
the person, and design is the lever with the clearer evidence here (drafter's reading). On prominence the evidence is split: Berner et al. found prominent wrong advice followed more, but Singh et al. found central vs peripheral location "made no difference" to complacent performance (Design of DSS).

Bearing: narrows R1 (design moves work but can create over-reliance; training has a mixed, not null, record); counter
(automation bias as a cost of moving work into the system).
Draft lines: DRAFT_v9 §6 slot R1 (Bainbridge anchors and the held row "help built into the system").

Read by R-3: page.html re-hashed (match); Abstract, Findings, Automation bias avoidance (Implementation factors; Design of DSS) and Overall conclusion read in context; 7/7 source quotations exact. V-2's OVERSTATED wording applied after checking: the Summary now gives both halves of the Overall conclusion ("enough ... to imply that it is a consistent effect"; "postulated frequently but lacks clear empirical evidence"). Added Singh et al.'s null result on screen location beside Berner's, since the card listed "low prominence" as a design lever. Bearing unchanged.
