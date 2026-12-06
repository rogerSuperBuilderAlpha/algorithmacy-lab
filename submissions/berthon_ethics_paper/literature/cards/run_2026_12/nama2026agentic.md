---
citekey: nama2026agentic
title: Agentic literacy debt: a structural problem the AI literacy field has not yet named
authors: Nama, Rohith
year: 2026
doi: 10.1007/s43681-026-01152-w
source_basis: full-text
pages_read: pp. 1-8 of 9 (pagination of the arXiv copy, the author's accepted manuscript; text and declarations); p. 9 and the rest of the reference list were not read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12/S1/nama2026agentic/nama_arxiv_2605.27396.pdf
sha256: 744825d4d031daf6d308781e9d3b775071e1a79f6b9e2b98cdd05a8819efc785
verified: corrected
structure_sections: novelty; F4; F2; E11; E7; correction
type: article
venue: AI and Ethics 6(3), article 291, a Correspondence (June 2026; online 6 May 2026); read as arXiv 2605.27396v1, the author's accepted manuscript
source_url: https://arxiv.org/pdf/2605.27396
record_check: crossref https://api.crossref.org/works/10.1007/s43681-026-01152-w (title, Nama, Rohith, AI and Ethics 6(3), print 2026-06); arXiv API id 2605.27396v1 (same title and author, 2026); OpenAlex lists the arXiv copy as the submitted version of this DOI
facet: S1
supersedes: none
written: 2026-12-02
---

## Summary

Read in full as the arXiv copy (the author's accepted manuscript), pp. 1-8; the version of record in AI and Ethics was not opened, so wording and pages may differ there. The paper argues that AI-literacy frameworks assume a person who reads an output and then decides, and that agents which act on a person's behalf break three of their assumptions: that the person can evaluate, can reverse, and stays in control (p. 2). It names the result "agentic literacy debt": a deficit that grows when agents are deployed at scale without the means for users to understand, supervise and contest what the agents do (pp. 2-3). The debt is said to compound through habituation to opaque delegation, through chains of interacting agents, and through organizations that never build the capacity (p. 3). Its central ethical claim is an asymmetry: deploying organizations incur the debt and users, patients and citizens pay it (pp. 1, 3). The paper holds that curriculum reform alone cannot close the gap, because curricula change over years and products over months, and because the gap is built into authorization flows and logs (p. 5). It lists six "principal-side" competencies and asks engineers to treat design defaults as literacy interventions (pp. 6-7). It calls its evidence illustrative, drawn from adjacent domains (p. 4).

## Key facts it relies on

- The debt "is incurred by the organizations that deploy agents but paid by the users, patients, and citizens on whose behalf the agents act". [quote] (p. 1, Abstract)
- "It demands a reframing of AI literacy as a governance capability, not an evaluative one." [quote] (p. 1, Abstract)
- Of users whose agents were manipulated by injected instructions: "The users did nothing wrong by the standards of current AI literacy." [quote] (p. 2)
- "This asymmetry between who creates the debt and who pays for it is what makes agentic literacy debt an AI ethics problem rather than merely an educational one." [quote] (p. 3)
- The evidence sections "should be read as illustrative rather than as systematic evidence". [quote] (p. 4)
- UNESCO's 2024 AI Competency Framework for Students, the Meta AI Literacy Scale and the AI Literacy Heptagon are said to include no competency for delegation, oversight or accountability attribution for autonomous agents. [paraphrase] (p. 5)
- The authorization flow by which a user grants an agent access to email, calendar or accounts is described as typically a single "Allow" button with no scope granularity, no explanation and no visible means of revocation; action logs are designed for developers. [paraphrase] (p. 5)
- "The literacy gap is not only conceptual. It is designed in [17]." [quote] (p. 5)
- The EU AI Act's art. 4 is described as the first binding AI-literacy obligation, and its guidance is said not to specify what literacy means where the human governs autonomous action. [paraphrase] (p. 6)
- The six competencies: delegation, oversight, accountability attribution, attack-surface awareness, agent-specific informed consent, calibrated trust. [paraphrase] (p. 6)
- Engineers are asked "to recognize that design defaults are literacy interventions whether or not they are intended as such". [quote] (p. 7)
- "The default authorization flow for every major agentic platform today presents users with a single undifferentiated permission grant." [quote] (p. 7)
- The paper says its concept "does not imply that education alone can resolve the risks of agentic AI". [quote] (p. 7)

## Critical notes

- UNVERIFIED against the version of record: every quotation and page number above is from the arXiv copy (v1), the author's accepted manuscript. The published article in AI and Ethics 6(3) has no open copy that I could reach; the publisher's record carries no CC licence.
- A short conceptual commentary with no data of its own (declarations, p. 7). The figures it cites on fraud, markets and internet use come from other sources and were not checked here; the paper itself says they do not measure harms from agents (p. 4). Its statement of what art. 4 requires was not checked against the Act for this card.
- The author declares an affiliation with Amazon and that the paper was written in a personal capacity (p. 7). The paper says AI tools were used for language and structure (p. 8).
- The remedy stays with the user's literacy more than with the artifact. Six competencies are asked of the user, the "principal" (p. 6). The closing section faults three design defaults (a single undifferentiated permission grant, an action log invisible to the user, irreversible actions executed before they are reported) and asks engineers to treat user literacy as a first-class design objective (p. 7). It does not prescribe the opposite defaults in so many words; the remedies it names are transparency-by-design that embeds literacy into agent interactions, AI tutoring, and micro-learning at the point of risk (p. 7). The paper does not say who is owed these or who enforces them.
- It makes no historical argument. The only precedent it draws on is Ladson-Billings's "education debt" and Petrozzino's "ethical debt" (p. 3); literacy's history does not appear (file searched for "histor" and "print").
- Corrected by V-2: the version read is relabelled from "arXiv preprint" to the author's accepted manuscript in `pages_read`, `venue`, the Summary's first sentence and the first note above. The file says so itself: "This arXiv version is the author's accepted manuscript." [quote] (p. 8, Publication note). `venue` now carries the article number (291), the article type and the online date, from Crossref and the publisher's page for the DOI (which labels the item a Correspondence, published 06 May 2026, volume 6, article number 291). The publisher's page shows only the abstract to this client; it matches the manuscript's abstract except that "This paper names" reads "This correspondence names" there, so the two abstract quotations above stand in the version of record and the body quotations remain UNVERIFIED against it.
- Corrected by the Fable read (S1): the note on the remedy and the bearing's last clause said the paper moves work onto the artifact ("scoped permissions, visible logs, and no irreversible action before report"). The paper faults the three defaults and frames them as "literacy interventions"; it does not prescribe their opposites, and its named remedies aim at the user's literacy (p. 7). Both lines now say so. The Summary's "curriculum reform cannot close the gap" gained the paper's "alone" (p. 5). V-2's FIX (the version label) is confirmed against the Publication note on p. 8. V-2's statement about the publisher's page was also checked: the page for the DOI, fetched at the Fable read on 3 Dec 2026 with a generic client (abstract only; the rest is behind a subscription), prints "Correspondence", "Published: 06 May 2026", volume 6, article number 291, and "This correspondence names"; the two abstract quotations stand there word for word, and none of the seven body quotations is on the page.
- Bearing: narrows (novelty) and supports (F4, E11). It states in print, before this paper, that agents make user-side AI literacy insufficient and that the cost of the missing competence falls on the people the agents act for. It gives a named source for the single-button permission grant (E11) and for design defaults as decisions that settle whether users can govern their agents. The `correction` tag holds only in part: the paper treats those defaults as literacy interventions and keeps the remedy on the user's side (pp. 6-7). It does not compare any of this with literacy's distribution.
