---
key: ivarsson2023suspicious
apa: "Ivarsson, J., & Lindwall, O. (2023). Suspicious minds: The problem of trust and conversational agents. *Computer Supported Cooperative Work (CSCW)*, *32*(3), 545–571. https://doi.org/10.1007/s10606-023-09465-8"
authors: "Ivarsson, Jonas; Lindwall, Oskar"
year: 2023
title: "Suspicious Minds: the Problem of Trust and Conversational Agents"
venue: "Computer Supported Cooperative Work (CSCW)"
volume: "32"
issue: "3"
pages: "545–571"
doi: "10.1007/s10606-023-09465-8"
url: "https://link.springer.com/content/pdf/10.1007/s10606-023-09465-8.pdf"
type: article
facets: [F35]
claims: [q9, q8, q6]
role: support
load: load-bearing
read_depth: full_text
object_read: "Springer open-access PDF (CC BY 4.0), 27 pages, fetched by S4 (FETCH_LOG.tsv row, openalex_best_oa_pdf); ~/iit-playground/dxd_animation_local/pdfs/ivarsson2023suspicious/ivarsson2023suspicious.pdf, sha256 51e13be1538fa6d7982b674206567da174afade07fd77eec380a7fd807525025 (recomputed 2026-12-05, matches sha256.txt and FETCH_LOG.tsv); read in full from the single-column text layer ivarsson2023suspicious.txt (sha256 dbb2cb1399d1d780ee558fff28aeaf0d09df4eef18d7c5b9d691038ff7523a25), references skimmed; Crossref record crossref.json"
verified: corrected
verified_against: "Springer OA PDF ivarsson2023suspicious.pdf (sha256 51e13be1…, recomputed, matches sha256.txt), text layer ivarsson2023suspicious.txt (sha256 dbb2cb13…, recomputed); all 15 loci located, pages mapped by per-page pdftotext; §§5–7 read in full; crossref.json; 2026-12-05, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

**Scholarship: an empirical-conceptual essay in ethnomethodology and conversation analysis, on three recorded phone exchanges; no experiment and no outcome measures.** Jonas Ivarsson and Oskar Lindwall ask what happens to understanding and trust when people cannot tell whether the voice on the phone is a person or a bot. They separate two senses of understanding: **interactional** understanding, shown turn by turn in producing a fitting next turn, and **dispositional** understanding, which we ascribe to a party as a capacity (pp. 546, 548–551). A bot can do the first without our granting it the second (p. 550).

**The cases (§5).** (1) Google's 2018 Duplex demonstration, a bot booking a haircut; the salon side shows no sign of noticing, while the developer audience roared with laughter at its "mhm" (pp. 553–555). The authors read the bot's upspeak accent as a way of "not arousing any suspicion", "misdirection in the stage magic presented" (pp. 555–556). (2) A restaurant booking posted online and dissected by commenters as a bot; it was later disclosed that the caller was a **human** (pp. 556–558). Once people knew deception was possible, ordinary talk was heard as artificial: "knowledge about the prospect of deceit is consequential for the interpretation of the actions" (p. 558). (3) Lenny, a set of pre-recorded phrases that keeps telemarketers talking, on the corpus of Sahin et al. (2017) and Relieu et al.; Sahin et al. transcribed 200 calls, and in only 5% of them did the caller explicitly say they realised they were talking to an automated system (p. 559) [S6: was "5% of 200 callers"]. When a caller does re-categorise Lenny as a recording, the conversation loses its point (p. 562).

**Trust and suspicion (§6).** Suspicion is "aspect perception", entertaining an alternative hearing; trust is continuous hearing with stable categories (p. 566). They discuss Woebot, a therapy bot that discloses that it is a bot, and report at second hand an observational study of 36,000 users in which people felt cared for "despite the fact that the tool’s scripts reminded users that Woebot is not a real person" (Darcy et al. 2021) (p. 564).

**Recommendations (§7).** First, design agents that "always self-identify as bots" and declare their limits; a synthetic-sounding voice can help naive users (citing Moore 2017a, 2017b) (p. 567). Otherwise people either accept all voices and are sometimes deceived, or approach every voice with suspicion and mischaracterise real people as artificial, a "steep price" (p. 567). Second, analysts should start from participants' own understanding (pp. 567–568). Neither recommendation is tested here.

Chain link: **AI** only (voice bots and a scripted bot). Stage magic appears once as a metaphor (p. 555).

## What the paper uses it for

- **q9 (what belief in an AI character does) — supports rival answer B (harms; and it turns on knowing), AI link.** The harm they name is social: when deception is possible, suspicion spreads to human talk, and "real persons will be mischaracterized as artificial" (loci 6, 13, 14). Belief that goes unchallenged lets a bot pass (Lenny, locus 8); re-categorisation ends the exchange (locus 9). The Woebot report (locus 10, second-hand) is the one benefit case: a disclosed bot still formed a bond. That is evidence that holding fact (it is a bot) and engagement together is possible; it is the authors' report of Darcy et al., unchecked.
- **q8 (does showing the operator or the machine keep it in mind) — supports answer A as a proposal, untested, AI link.** Self-identification and a synthetic voice are their remedy (locus 12). It concerns disclosing that the party is a machine, not showing an operator. The Woebot passage cuts both ways: disclosure was repeated and users still "felt cared for" (locus 10), which is what answer B would predict for keeping the machine in mind.
- **q6 (how many parties) — more than two, AI link.** They begin from Turing's game "with three parties: a machine (A), a human (B), and an interrogator (C)" (locus 3). In their cases the third parties are overhearing audiences — the developer conference, online commenters, co-workers in the call centre — whose secondary analyses decide what the exchange was (loci 5, 15; pp. 562, 566–567). The deploying company (Google) is named as the party whose announcement "planted" suspicion (p. 558). None of these is an operator who binds the user.
- **Keyword check (text layer, body before references):** "puppet" 0, "animat" 0, "stop motion" 0, "theatre/theater" 0, "fiction" 0, "illusion" 1 ("The illusion of being on the same page is soon shattered", p. 560, of a Lenny call), "character" 16 (mostly "characterized"/"characteristics"; the relevant uses are "the staged character of this call", p. 557, and Sahin et al.'s bots "built as personas", locus 7). "Magic" 1 (locus 4). "Suspension of disbelief" once (locus 2).
- **Cuts against the restart (R34).** Their AI cases turn on **not knowing** the party is a machine. Where users know (most HCI studies, by their account, locus 1), the problem they describe does not arise in the same form. The restart's opacity is about hidden making, not hidden identity; the paper should not borrow their deception findings for a case where the user knows it is talking to an AI.

## Loci

Matched against `ivarsson2023suspicious.txt` (single-column layer). Printed page numbers (journal pp. 545–571; PDF p. *n* = p. 544 + *n*). Inner double quotation marks are changed to curly single quotes; the authors' own single quotes are kept as printed.

1. "users are regularly aware of the fact that assistive technologies are synthetic and machine-based." p. 547.
2. "as well as ‘playing along’ or suspension of disbelief when doing interactions with conversational AIs." p. 548.
3. "was cast like a game of deception with three parties: a machine (A), a human (B), and an interrogator (C)." p. 548.
4. "could be seen as misdirection in the stage magic presented." p. 555.
5. "When replayed at the Google conference, this moment is met with a burst of roaring laughter from the audience." p. 555.
6. "It thus seems that knowledge about the prospect of deceit is consequential for the interpretation of the actions, well beyond what can be gleaned through the turns at talk." p. 558.
7. "bots have regularly been ‘built as personas (an artificial but realistic identity) who produce a recognizable type of conduct from the members of such categories (e.g., an ‘old guy’)’" p. 559 (Sahin et al. 2017, p. 321, as quoted by the authors).
8. "Sahin et al. (2017) reported that in only 5% of their examined calls did the caller explicitly state some realization of talking to an automated system." p. 559.
9. "The new categorization of Lenny as an automated system suddenly rendered the purpose of the conversation senseless." p. 562.
10. "despite the fact that the tool’s scripts reminded users that Woebot is not a real person" p. 564 (Darcy et al. 2021, as quoted by the authors).
11. "In the case of Woebot, the system was designed to adopt a strategy of transparency and to self-identify as a bot." p. 565.
12. "Our first recommendation is to design artificial agents that always self-identify as bots and, if relevant, declare their limitations regarding such human qualities as personal experiences, emotions, or consciousness." p. 567.
13. "This implies that real persons will be mischaracterized as artificial due to our suspicions." p. 567.
14. "Trading in people’s humanity for the sake of a convenient technological interface seems like a steep price to pay." p. 567.
15. "becomes analyzed by overhearing parties as something remarkable—either as a laudable sign of technological progress or as an ethical low-water mark in the exploitation of unknowing recipients." p. 566.

## Caution

- **Kind of evidence.** Three cases from public recordings (a company demo, a staged demo with online comments, one Lenny call plus a published corpus). The 5% figure and the Woebot result are others' findings, reported at second hand and unchecked.
- **Not about characters.** The paper concerns whether a voice is a person or a bot, not engagement with a known fictional character. It bears on q9 only through trust and deception.
- **Remedy untested.** Self-identification and synthetic voice are recommendations; the only evidence offered is the citation to Moore (2017a, 2017b), unchecked.
- **Transcripts.** Several transcript lines are missing from the text layer (line numbers skip); nothing quoted here comes from a transcript.

## Verification

2026-12-05. S6 verifier (Opus 5.5), not the writer. **Verdict: corrected** (one figure restated as printed; one citation made exact).

- **Hash.** sha256 of `ivarsson2023suspicious.pdf` recomputed: 51e13be1…525025, matching `object_read` and `sha256.txt`. The text-layer hash also matches.
- **Record.** `crossref.json`: Jonas Ivarsson and Oskar Lindwall, *Computer Supported Cooperative Work (CSCW)* 32(3), 545–571, DOI 10.1007/s10606-023-09465-8; online 6 April 2023, print September 2023. The `apa` string, volume, issue, pages and DOI match.
- **Pages.** PDF p. *n* = printed 544 + *n*, confirmed by the running heads (PDF p. 3 = 547).
- **Loci.** All 15 found verbatim. Loci 2, 5, 9, 11 and 14 cross a line-end hyphen in the layer. Each is on the page given.
- **Kind of data.** Confirmed from §5's opening (p. 553): "we will describe and analyze three separate phone calls". These are a bot calling a human (the Google Duplex haircut demonstration, 2018), a human calling a human (a staged Duplex-style restaurant booking published by VentureBeat, with the online comments on it), and a human calling a bot (Lenny). §5.3 "will shift the focus from a single conversation to a collection": the Lenny corpus that Sahin et al. (2017) transcribed (200 calls, about 10 minutes on average), from which the authors analyse one call. The analysis is ethnomethodological and conversation-analytic, sequential and categorial, and includes lay "secondary analyses" by commenters and overhearers. There is no experiment and no outcome measure. The card says all of this.
- **Remedy untested.** Confirmed. §7 (p. 567) states the self-identification and synthetic-voice recommendations and offers only the Moore citations ("it has been demonstrated that such non-human voices can be beneficial for naïve users"). The card says so in "What it argues", in the q8 bullet and under Caution. **Changed:** "Moore 2017" became "Moore 2017a, 2017b", as printed.
- **Numbers.** The 5% figure is printed as "in only 5% of their examined calls did the caller explicitly state some realization of talking to an automated system" (p. 559), from 200 transcribed calls. The card's "5% of 200 callers … said they realised" became the printed wording. Woebot: "an observational study including 36,000 Woebot users" (p. 564), at second hand, correct.
- **Claim bullets.** q9 (B, AI link) rests on loci 6, 8–10, 13 and 14 and is fair. Note that the "harm" is to trust in human talk, not to the user who believes. q8 is fair as an untested proposal, and the Woebot point is correctly marked second-hand. q6: the Turing three-party game (locus 3) and the overhearing audiences (locus 15) are as stated; "planted" is on p. 558. The keyword counts agree with my recount: "suspension of disbelief" is hyphenated across a line, so a plain grep finds 0.

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 15 found; three loci read against the card (p. 548, Turing's game "with three parties"; p. 562, the re-categorisation of Lenny; p. 567, the recommendation that agents "always self-identify as bots"); frontmatter against the Crossref record; claim uses.
- Changed: nothing.
- For the author: a conversation-analytic paper on three recorded phone calls and a published corpus. Its harm is suspicion spreading to human talk once a machine can pass. The remedy, self-identification and a synthetic voice, is a proposal with no test. The Woebot passage is second-hand.
