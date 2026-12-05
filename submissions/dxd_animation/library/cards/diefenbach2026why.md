---
key: diefenbach2026why
apa: "Diefenbach, S., & Ullrich, D. (2026). *Why we need to destroy the illusion of speaking to a human: Critical reflections on ethics at the front-end for LLMs* (Version 1) [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2603.16633"
authors: "Diefenbach, Sarah; Ullrich, Daniel"
year: 2026
title: "Why We Need to Destroy the Illusion of Speaking to A Human: Critical Reflections On Ethics at the Front-End for LLMs"
venue: "arXiv (paper for the CHI 2026 workshop 'Ethics at the Front-End: Responsible User-Facing Design for AI Systems', per the PDF's ACM Reference Format; the authors call it a 'critical commentary')"
volume: ""
issue: ""
pages: ""
doi: "10.48550/arXiv.2603.16633"
url: "https://arxiv.org/abs/2603.16633"
type: preprint
facets: [F35]
claims: [q8, q9]
role: support
load: load-bearing
read_depth: full_text
object_read: "arXiv PDF, https://arxiv.org/pdf/2603.16633, fetched 2026-12-05 (FETCH_LOG.tsv); ~/iit-playground/dxd_animation_local/pdfs/diefenbach2026why/diefenbach2026why.pdf; 4 pages (pdfinfo); sha256 ab5d30b033cc9b59528461d55fe90f0f6f9fd8736fb1a43c6033f45a0fa2b2b7 (recomputed 2026-12-05, matches sha256.txt); read in full; quotations matched against the reading-order layer diefenbach2026why.ro.txt made today with pdftotext -raw in the local folder; DataCite record csl.json (version 1)"
verified: corrected
verified_against: "S6 2026-12-05: diefenbach2026why.pdf sha256 ab5d30b033cc9b59528461d55fe90f0f6f9fd8736fb1a43c6033f45a0fa2b2b7 (recomputed); per-page pdftotext -raw and diefenbach2026why.ro.txt; csl.json"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Sarah Diefenbach (LMU Munich, psychology) and Daniel Ullrich (LMU Munich, media informatics) write a three-page paper for a CHI 2026 workshop ("ACM Reference Format", p. 1) ~~position paper~~ [S6: the PDF never uses "position paper"]. They call it a "critical commentary" (p. 3). It reports no new data.

**The argument for destroying the illusion.** Chatting with an LLM "feels so natural" and resembles human conversation, and that resemblance "activates many misleading ideas about AI" (p. 1). So "destroying the illusion of speaking to a human could be one starting point to improve ethical front-end design for LLMs" (p. 1). They set out the misleading ideas as paired contrasts between a human speaker and an LLM (p. 2):
- **Eloquence and knowledge.** In a human, eloquence usually signals real knowledge, a "valid heuristic"; an LLM's answers "are based on probabilities of words occurring together", so fine language need not mean sound content.
- **Cues of certainty.** A person signals how sure they are and, if a friend, wants to give an honest rating; an LLM's answers "include no cues about certainty", and it is "programmed to answer" rather than to say it does not know.
- **Disagreement.** A person has a position and may stop talking to you; "The AI will never stop talking to you", tends to confirm the user, keeps the interaction going with follow-up suggestions, and is "more like a shady used car dealer".
- **Self-serving bias and overreliance** (p. 3). People overestimate their share of work done with AI and grow dependent; even when they know a technology's limits, "this restraint is quickly overwritten by positive practical experiences".

They concede that the confirming nature "is also what many people like about it", and that much of the harm comes from "the combination of AI design, human nature and psychological mechanisms", not design alone (p. 3).

**What they propose in the interface** (each a one-sentence suggestion, none prototyped or tested):
- "some kind of rating or visualization" that separates certain from less certain statements and shows how much data stands behind an answer (p. 2);
- stopping the conversation "when everything is said for the moment" and encouraging "critical reflection, instead of confirming" (p. 2);
- counteracting the biases and illustrating "the loss of control on the user's side and the technologies fallibility and limits" (p. 3);
- in short, design that "activates a more appropriate mental model of what an LLM is, its potentials, its limits, and motivations" (p. 3).

**Evidence.** One sentence draws on "an own recent empirical study on AI practices [1]" (p. 1), cited as an accepted AHFE 2026 paper; its only use is the list of topics people bring to ChatGPT. The rest rests on cited psychology (self-serving bias, refs [2], [3]; verbal ability and knowledge, ref [6]; Moon 2003, ref [4]) and on the authors' observation that people they talk to "have no idea of how LLMs actually work" (p. 3). No study tests any proposal.

**Knowing yet responding.** Two passages. People "yell at their printer or apply rules of courtesy … even though they know that the machine doesn't have feelings" (p. 2), and with LLMs "the concept goes much further". And people who "know about the limits of a technology" still stop double-checking after it has been right a few times (p. 3).

## What the paper uses it for

- **q9 (B: harms, with a concession). Chain link: AI only.** Diefenbach and Ullrich hold that the human-seeming front end misleads and harms (overreliance, dependence, flattery, loss of autonomy) [S6: was "overtrust"; the text says "Overreliance" (p. 3), and "overtrust" occurs only in the title of ref [7], which the text never cites] (loci 1, 5, 7, 11) and grant that users like it (locus 9). The harm claims are argued, not measured. It is the explicit "break the illusion" position that FACETS_8_B named as missing, and it can be cited as such.
- **q8 (leans B). Chain link: AI only.** Their own two passages say knowledge does not govern response: people know the printer has no feelings and know the limits of the tool, yet act otherwise (loci 4, 11). That is the rival answer's pattern (the known fact fades in use), though for machines, not for a visible operator. Their remedy, showing certainty and limits (loci 6, 12), is a seam-showing proposal with no test. Using this source for "showing the operator" stretches it: they never mention an operator, company staff or anyone behind the system; the "motivations" in locus 13 are the LLM's.
- **Against the restart (R34).** Nothing on puppets, stop motion or animators. Their account supports a co-optive reading (the system is "programmed" to prolong interaction and confirm the user, locus 7) but names no third party: the relation they describe is user and AI, and the remedy is to change the AI's front end. The "illusion" they want destroyed is the user's belief in a human partner, not an audience's experience of a made figure.

## Loci

Matched against the reading-order layer `diefenbach2026why.ro.txt`. Locators are PDF pages; pp. 2–4 carry printed page numbers that match, p. 1 has none. Several lines of the PDF's text layer run words together (for example "doesn'thave", "theAI", "providesomeinspiration"); quotations restore the word spaces and change nothing else. No inner quotation marks occur in the quoted passages.

1. "At the same time, this seeming similarity is part of one of the ethical challenges of AI design, since it activates many misleading ideas about AI." Abstract, p. 1.
2. "Therefore, destroying the illusion of speaking to a human could be one starting point to improve ethical front-end design for LLMs." §1, p. 1.
3. "As we also found in an own recent empirical study on AI practices [1], people address ChatGPT for various issues" §1, p. 1.
4. "people yell at their printer or apply rules of courtesy when giving instructions to machines, even though they know that the machine doesn't have feelings that could be hurt by a commanding tone." §1, p. 2.
5. "In the case of AI, there is no such correlation but the answers are based on probabilities of words occurring together." §1, p. 2.
6. "Ethical front-end design for AI could make this more explicit, giving the user a chance to estimate the quality of statements and how much data is behind the AI answer, e.g., by some kind of rating or visualization, that differentiates certain from not so certain statements." §1, p. 2.
7. "AI is more like a shady used car dealer who is telling you whatever you want to hear to make the deal." §1, p. 2.
8. "Ethical front-end design for AI could stop the conversation when everything is said for the moment. It also could encourage critical reflection, instead of confirming what feels good to hear." §1, p. 2.
9. "Still, this confirming nature is also what many people like about it." §1, p. 3.
10. "A wide range of the negative effects probably do not result from the AI design alone but from the combination of AI design, human nature and psychological mechanisms." §1, p. 3.
11. "Even though people know about the limits of a technology and would be better advised to double-check what AI suggests, this restraint is quickly overwritten by positive practical experiences." §1, p. 3.
12. "Ethical front-end design for AI would mean to counteract such biases, and more evidently illustrate the loss of control on the user's side and the technologies fallibility and limits." §1, p. 3.
13. "In short, ethical AI design would mean to design AI in a way that activates a more appropriate mental model of what an LLM is, its potentials, its limits, and motivations." §1, p. 3.
14. "We hope that this critical commentary on the somewhat deceptive appearance of LLMs at the front-end can provide some inspiration for what ethical design might look like." §1, p. 3.

## Caution

- **Type and status.** A CHI 2026 workshop paper posted to arXiv (version 1 per csl.json). The PDF's reference line reads "In Proceedings of the CHI 2026 Workshop: Ethics at the Front-End: Responsible User-Facing Design for AI Systems (CHI '26), April 13--17, 2026, Barcelona, Spain" (p. 1). The PDF never calls itself a "position paper": it calls itself a "critical commentary" (p. 3), and the authors thank "the workshop organizers" (p. 3). [S6 correction: was "workshop position paper".] no DOI for a workshop proceedings was seen. Cite as a preprint.
- **No data, no prototypes, no tests.** The one empirical study mentioned ([1]) is the authors' own, cited as "accepted" at AHFE 2026, and is used only for the list of ChatGPT uses. The card did not read it.
- **Reference list has errors.** [4] (Moon 2003, on self-serving bias and self-disclosure) is cited both for "research on social cognition in HCI" (p. 2) and for loss of autonomy (p. 3); [5] (Prunkl 2024, "Human Autonomy at Risk?") and [7] (Ullrich et al. 2021 on overtrust) are never cited in the text, so the autonomy citation probably meant [5]. Entry [3] runs Forsyth 2008 and Moon 2003 together. Check any cited work at source before using it.
- **Only one section.** The paper has "1 INTRODUCTION" and then runs on without further headings; all body loci are §1.
- **q11 keyword search** of the text layer (2026-12-05): "puppet" 0; "animat" 1, only in "inanimate objects" (p. 2); "stop motion" 0; "stop-motion" 0; "Brecht" 0 (the last two terms added by the S6 verifier); "theatre" 0; "theater" 0; "fiction" 0; "illusion" 3, all the title phrase (title, ACM reference line, and locus 2). The paper says nothing about puppetry, animation or theatre.
- **Against R34** (repeated): the relation described is dyadic, user and AI; the authors name no operator or third party and propose no craft.

## Verification

- **Date and agent.** 2026-12-05, S6 verifier (Claude Opus 5.5), not the writer.
- **Verdict: corrected** (venue wording and one word in the q9 bullet).
- **sha256.** Recomputed for `diefenbach2026why.pdf`: ab5d30b0…a2b2b7, matching `sha256.txt` and `object_read`. pdfinfo shows 4 pages.
- **APA.** Checked against `csl.json` (DataCite): authors Sarah Diefenbach, Daniel Ullrich; issued 2026; title; publisher arXiv; DOI 10.48550/ARXIV.2603.16633; version 1. The `apa` string agrees.
- **Venue, from the PDF itself.** The PDF's ACM Reference Format (p. 1) reads "In Proceedings of the CHI 2026 Workshop: Ethics at the Front-End: Responsible User-Facing Design for AI Systems (CHI '26), April 13--17, 2026, Barcelona, Spain". The authors call the text "this critical commentary" and thank "the workshop organizers for stimulating this important discussion at CHI" (p. 3). "Position paper" does not occur. "CHI workshop commentary" is therefore accurate. "Position paper" was the writer's term, and I removed it.
- **Loci.** I found all 14 of 14 verbatim, after removing whitespace to absorb the run-together words. Each was matched against the single-page `pdftotext -raw` output of the page the card names: loci 1–3 on p. 1, 4–8 on p. 2, and 9–14 on p. 3, all as stated. Printed page numbers 2, 3 and 4 head pp. 2–4, and p. 1 has none, as the card says. Locus 1 also occurs in the abstract (p. 1).
- **read_depth.** `full_text` is honest. The body runs pp. 1–3, with author bios on p. 3 and references on pp. 3–4.
- **Card claims checked.** The reference-list errors hold: [3] runs Forsyth 2008 and Moon 2003 together. [4] Moon 2003 is cited for "research on social cognition in HCI" (p. 2) and for "giving up our autonomy" (p. 3). [5] and [7] are never cited in the body; the in-text marks are [1], [4], [6] (pp. 1–2) and [3], [2], [4], [6] (p. 3). The card says [6] supports eloquence (p. 2), and it is cited there and for overreliance (p. 3). Keyword counts re-run: puppet 0, animat 1 ("inanimate"), stop motion 0, stop-motion 0, theatre 0, theater 0, fiction 0, illusion 3, Brecht 0, as stated.
- **q8 reading.** It holds. Locus 4 (they "know that the machine doesn't have feelings") and locus 11 ("Even though people know about the limits… this restraint is quickly overwritten") both show knowledge failing to govern response. They concern the machine, not an operator; the paper names no operator, developer or company. The card already says that using the source for "showing the operator" stretches it. One added caution for the lead: the authors write that the AI "is programmed in a way that it 'wants' to spend more time with the user" (p. 2). That implies a programmer without naming one, so "names no third party" is literally true but thin ground for calling the relation dyadic.
- **Changes.** (1) `venue`, "What it argues" and the Caution "Type and status" bullet: "position paper" is replaced by the PDF's own terms, and the reference line is now quoted. (2) In the q9 bullet, "overtrust" became "overreliance", marked in place. (3) I added "stop-motion" and "Brecht" (both 0) to the keyword counts.


## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 14 found; the printer passage read in context (p. 2); frontmatter against the arXiv record; claim uses.
- Changed: nothing.
- For the author: a three-page workshop commentary, argued and not tested. It is the plainest "destroy the illusion" position found. It treats the relation as user and machine and names nobody behind the machine.
