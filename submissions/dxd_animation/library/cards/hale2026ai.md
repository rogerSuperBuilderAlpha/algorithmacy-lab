---
key: hale2026ai
apa: "Hale, J., & Gratch, J. (2026). AI mediators regulate emotion and create value in disputes. In *2026 14th International Conference on Affective Computing and Intelligent Interaction (ACII)* (pp. 1–9). IEEE. https://doi.org/10.1109/acii71584.2026.11799230"
authors: "Hale, James; Gratch, Jonathan"
year: 2026
title: "AI Mediators Regulate Emotion and Create Value in Disputes"
venue: "2026 14th International Conference on Affective Computing and Intelligent Interaction (ACII)"
volume: ""
issue: ""
pages: "1–9"
doi: "10.1109/acii71584.2026.11799230"
url: "https://arxiv.org/abs/2609.17933"
type: proceedings
facets: [F27]
claims: [p6, m6, c1]
role: method
load: exists
read_depth: full_text
object_read: "version: arXiv v1 preprint, not the IEEE version of record; p. 1 carries the stamp 'arXiv:2609.17933v1 [cs.HC] 15 Sep 2026'; pdfinfo: 9 pp., Creator 'arXiv GenPDF (tex2pdf:0d14211)', Title matches; no printed page numbers, so locators are PDF pages with section numbers; crossref.json gives ACII 2026, pp. 1–9, authors James Hale and Jonathan Gratch, which agrees with p. 1; whether the arXiv text matches the IEEE text is [unverified]; place: ~/iit-playground/dxd_animation_local/pdfs/hale2026ai/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + crossref.json + sha256.txt), fetched from https://arxiv.org/pdf/2609.17933 (FETCH_LOG.tsv, route arxiv_preprint); date: 2026-12-04; sha256 of the PDF: 34c0e2a280a8faa0721ad528a718e82c0d7ee3bd3820e7f9377c58a8044f4a0d (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: a421a48e3c5572cbd76c09c508dbae32a23698d9c0d86a93bc996dff2b8ac697; sha256 of .ro.txt: 7ad24f43af6b11a0854726885bfc177ee941fa7b9abb04b44e23af2207181f06; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv v1 PDF of 2609.17933 (sha256 34c0e2a2…, recomputed, matches sha256.txt and FETCH_LOG.tsv; stamp arXiv:2609.17933v1, 9 pp.), pp. 3–8 read in full with pdftotext, p. 1 (abstract) and p. 9 (references) in part, p. 2 not read; all 26 loci rechecked per page with whitespace and hyphens normalized; crossref.json; ../PAPER_v3.md §6 (P3b, P6) and §7; triage/RUN7_E.md row 1; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

James Hale (University of Southern California) and Jonathan Gratch (Vanderbilt University) ask whether a language-model mediator regulates emotion and helps disputants find joint gains better than a novice human mediator. The paper has two authors; the run brief's "Hale et al." should read "Hale & Gratch". The design is "a between-subjects experiment, where participants engage in a dispute mediated by a human, AI, or no mediator" (locus 1, abstract, p. 1).

**Task and people.** The dispute is the KODIS buyer–seller scenario: a basketball jersey, a refund (three levels), two negative reviews and apologies (Section IV-A1, p. 3). Each seller allocates 100 points over the issues before the dispute, so integrative potential (IP, one minus the cosine similarity of the two preference vectors) varies by dyad (Section IV-C2, p. 4). The buyer was never a person: "we always assign an LLM (GPT4o) to play the buyer side ... thus, a human participant always plays the seller" (locus 4, p. 3), with fixed buyer preferences of 57/16/14/13 points (footnote 2, p. 3). Prolific supplied "N = 164 as seller disputants, and N = 50 as mediators" (locus 5, p. 3). Human mediators could earn $1.50 to $3.00 extra by the share of IP realized (locus 20, p. 3). The AI mediator was two models: gpt-5-mini rated each turn 1–10 and a rating over seven triggered gpt-5 to write a message, prompted "to act “neutral” and to guide parties to a “voluntary agreement.”" (locus 6, p. 4). Both kinds of mediator "has access to the preferences of each party" (locus 7, p. 4).

**Results.**
- Impasse: AI 47.3%, no mediation 54.3%, human 58.0% (locus 8, p. 5), not significant, χ2(2, N = 164) = 1.262, p = .53 (locus 9, p. 5). Table II (p. 5) gives resolutions/walk-aways of 29/26 (AI), 27/32 (none), 21/29 (human). My computation from those counts: 47.27%, 54.24%, 58.00%, total 164; Table II prints 54.2% where the text prints 54.3%.
- Negative emotion (anger, fear, sadness, coded by an LLM): a time × condition interaction, F(2, 154) = 4.57, p = .01 (locus 26, p. 6); the AI mediator lowered the seller's negative emotion from M = 0.24 to M = 0.18 after its messages, "whereas the human mediator and condition without mediation did not" (locus 10, p. 6). Footnote 12 (p. 6) runs the interaction per emotion: anger p = .07 and fear p = .07 "act as the strongest effects", sadness p = .56. The no-mediation arm has no messages; its before/after points are where gpt-5-mini "would have intervened" (locus 11, p. 5). An error df of 154 with three groups implies 157 analysed dialogues of 164 (my inference from the df; the paper does not say) [unverified].
- Positive emotion (compassion, joy): interaction only a "near trend", F(2, 154) = 2.24, p = .11 (locus 12, p. 6). A within-arm t-test for the AI mediator was significant, t = −2.61, p = .01, M = 0.09 to 0.14 (Section V-B2, p. 6), and the Discussion reports this as the AI mediator increasing positive emotion (Section VI, p. 7) although the interaction was not significant.
- Joint gains (AI vs human mediator only): condition × IP on seller points β = 0.39, p = .04 (locus 13); buyer points β = 0.27, p = .16; joint points β = 0.37, p = .056 (locus 14; all p. 6). The no-mediation arm is not in this model (Section V-C1, p. 6).
- Mediator talk: AI mediators suggested trade-offs at M = 0.38 of opportunities vs 0.07 for humans, t = 8.00, p < .001 (locus 15, p. 7).

**Measurement.** Emotion was coded by GPT-4.1 (locus 21, p. 5). Against 255 human raters on 50 utterances, agreement was moderate for anger (r = .58) and compassion (r = .44) (locus 22), weak for joy, sadness (r = .10) and neutral, and absent for fear (r = .03) (locus 23; all p. 5). Sellers' preferences restated after the dispute correlated ρ = .58 with those stated before (locus 24, p. 3).

**Authors' limits.** No causal mechanism links emotion to joint gains (locus 16); results may not generalize "from human-AI disputes to dyadic human ones" (locus 17); impasse was not changed (locus 18; all p. 7). They read the AI as closer to "evaluative mediation", which "suggests solutions, rather than simply facilitating communication" (locus 19, p. 7), and warn that an AI mediator must not impose a solution (locus 25, p. 8).

## What the paper uses it for

- **P6 (gains larger when the intermediary binds a counterpart): narrows; does not test.** P6 contrasts an intermediary that binds a counterpart with one that advises one person, on P2–P4 outcomes. Here the third party binds no one. It is prompted to be neutral and to seek a voluntary agreement (locus 6), and the authors place it in a tradition that forbids imposing a solution (locus 25). It acts for neither side. The outcomes are emotion and points, not attribution, traced intent or change detection, so P6's fail condition cannot be read from this paper. What it gives a P6 study is a design: a no-intermediary arm, a human- vs AI-intermediary arm, incentive-compatible points from stated preferences (Eq. 1, p. 4), IP as a moderator, and walk-aways scored as zero (Section IV-C1, p. 4) (my reading).
- **"The triad measured in people" (the run brief's phrase) holds only in part.** Each dispute had one person. The counterpart was an LLM confederate (locus 4), and the mediator was a person in one arm only. So the paper measures a person, an AI counterpart and an AI or human third party, and the authors themselves flag the gap to disputes between two people (locus 17).
- **Counter-evidence to read beside the support.** Impasse did not differ (loci 9, 18). The joint-gains result is marginal (p = .056, locus 14), compares AI with human mediators only, and its strongest term is the seller's points. The emotion results rest on LLM coding that tracked human raters moderately for anger and not at all for fear (loci 22, 23); fear is one of the two strongest terms in the negative-emotion interaction (footnote 12, p. 6), and the no-mediation baseline is a counterfactual chosen by a model (locus 11). The positive-emotion interaction is not significant (locus 12).
- **P3b (counterpart learns the private limits) — context only.** Both mediators saw both parties' preferences (locus 7) and the AI used them to propose packages (Table I, p. 5). That is an intermediary holding both sides' private keys, the reverse of P3b's split between private keys and shared notes. The paper does not measure what either disputant learned about the other (my reading).
- **c1 (a moving goal) — weak context.** Preferences restated after the dispute correlated only ρ = .58 with those stated before (locus 24). That fits goals shifting during a choice, but it may equally be noise in a 100-point allocation; the paper does not test which (my reading).
- **Against the triage note** (RUN7_E row 1). The triage read the abstract as "an AI third party between two people" and could not see N. The text contradicts the first point: the buyer was always GPT-4o (locus 4), so no dispute had two people. N is 164 sellers and 50 human mediators (locus 5). The triage's reading that the mediator "advises and has no interest of its own" is borne out for the AI (locus 6). The human mediators, however, were paid by the share of joint gain realized (locus 20), an interest in the joint outcome but not in one side. The triage's "no-intermediary control" exists for impasse, but for emotion it is a model-chosen counterfactual (locus 11), and it is absent from the joint-gains model. DECISIONS.md keeps kobiella2025when in reserve as counter-evidence to this card; I did not read it, and its result is not reported here.

## Loci

PDF page numbers (the arXiv PDF prints none). Each quotation was checked with `grep -F` against one-line copies of `hale2026ai.ro.txt` and of per-page `pdftotext` layers, with whitespace collapsed and end-of-line hyphens joined (scratch script, python3 -I, outside the repo): 26 of 26 found, each on the page given. Typographic quotes as in the source; "χ2", "ρ" and "β" as the text layer renders them.

1. "we conduct a between-subjects experiment, where participants engage in a dispute mediated by a human, AI, or no mediator" Abstract, p. 1.
2. "finding AI mediators perform significantly better than humans at reducing negative emotion" Abstract, p. 1.
3. "we find a marginally significant interaction between IP and condition (AI versus human), indicating LLMs may outperform humans at aiding disputants realize joint gains" Abstract, p. 1.
4. "For simplicity, we always assign an LLM (GPT4o) to play the buyer side, prompting it with similar instructions to what the seller read, and instructing it to speak conversationally – thus, a human participant always plays the seller." Section IV-B2, p. 3.
5. "recruited participants (N = 164 as seller disputants, and N = 50 as mediators)" Section IV-B1, p. 3.
6. "We prompt the model to act “neutral” and to guide parties to a “voluntary agreement.”" Section IV-B3, p. 4.
7. "Notably, the mediator – both AI and human – has access to the preferences of each party, and may use that to facilitate value creation." Section IV-B4, p. 4.
8. "we see the AI (7.1 interventions per dialogue) condition has the lowest impasse rate (47.3%), relative to the no mediation (54.3%) and human mediated (6.2 interventions per dialogue) conditions (58.0%)." Section V-A, p. 5.
9. "However, a Chi-squared test did not yield a significant result for impasse rate (χ2 (2, N = 164) = 1.262, p = .53)." Section V-A, p. 5.
10. "A post-hoc t-test revealed the AI mediator significantly (t = 3.20, p < .01) reduced negative emotions after (M = 0.18, SD = 0.20) sending a message compared to before (M = 0.24, SD = 0.20), whereas the human mediator and condition without mediation did not." Section V-B1, p. 6.
11. "we use gpt-5-mini-2025-08-07 to indicate where it would have intervened" Section V-B, p. 5.
12. "We find a near trend (F (2, 154) = 2.24, p = .11) of an interaction between Mediation Type and Time." Section V-B2, p. 6.
13. "we find a significant interaction between condition and integrative potential (β = 0.39, p = .04)" Section V-C1, p. 6.
14. "Moving to buyer points (β = 0.27, p = .16), we do not see a significant interaction. However, joint points yields a marginally significant interaction (β = 0.37, p = .056)." Section V-C1, p. 6.
15. "finding a significant effect (t = 8.00, p < .001), where the AI mediators send more (M = 0.38, SD = 0.27) trade-off suggestions compared to the human mediators (M = 0.07, SD = 0.10)." Section V-C2, p. 7.
16. "While we do not possess a causal mechanism showing regulating emotion creates joint gains" Section VI, p. 7.
17. "to what extent results generalize from human-AI disputes to dyadic human ones" Section VII, p. 7.
18. "we could not show AI mediators significantly impacted impasse rates" Section VII, p. 7.
19. "this also implies LLM mediators may natively fit more into the camp of evaluative mediation [40], a paradigm where the mediator suggests solutions, rather than simply facilitating communication." Section VI, p. 7.
20. "mediators, in cases of agreement, could earn between $1.50 and $3.00 extra depending on the proportion of integrative potential realized" Section IV-B1, p. 3.
21. "Specifically, we use GPT4.1 to annotate each line of dialogue for six emotion categories relevant to disputes" Section IV-C3, p. 5.
22. "Anger (r = .58, p < .001), and Compassion (r = .44, p = .001)" Section IV-C3, p. 5.
23. "Fear (r = .03, p = .82) does not yield positive correlation" Section IV-C3, p. 5.
24. "Spearman rank correlation yielded a moderate (ρ = .58) average correlation between before and after task preferences" Section IV-A1, p. 3.
25. "an AI mediator must not infringe on those principles, harming one’s self-determination or imposing a solution rather than facilitating a resolution" Section VIII, p. 8.
26. "It also yielded a significant (F (2, 154) = 4.57, p = .01) interaction between time and mediation condition." Section V-B1, p. 6.

## Caution

- **One person per dispute.** The buyer is an LLM confederate in every condition (locus 4). Do not cite this paper as a triad of people. Sellers were told the buyer was AI in the debrief (Section IV-B5, p. 4); the paper does not say what they were told before the dispute, so whether sellers believed they faced a person is [unverified].
- **"Better than humans" is not a between-arm test.** The abstract's "significantly better than humans at reducing negative emotion" (locus 2) rests on the time × condition interaction plus within-arm before/after t-tests (locus 10, locus 26); no direct AI vs human contrast is reported (S6 verifier's reading of Section V-B1).
- **The mediator advises; it binds no one and serves neither side.** It is not P6's interested, binding intermediary (loci 6, 25).
- **Marginal and partial results.** Joint points p = .056 (locus 14), AI vs human only; positive emotion p = .11 (locus 12); impasse p = .53 (locus 9). The abstract's "marginally significant" is accurate; "grows the pie" (Fig. 4 caption, p. 6) is the authors' gloss on that marginal term.
- **LLM-coded outcomes.** Emotion is GPT-4.1 coding with uneven agreement with people (loci 22, 23); trade-off suggestions are LLM-coded too (Section IV-C4, p. 5).
- **Counterfactual baseline.** The no-mediation emotion comparison uses model-chosen points (locus 11).
- **Novice mediators.** The human mediators were crowd workers (Section VII, p. 7).
- **Version.** arXiv v1; the IEEE text was not read.
- **What I read.** The whole paper: abstract, Sections I–VIII, Figs. 1–5 captions and Tables I–III as text (figures not viewed as images), footnotes 1–12, acknowledgments; the reference list was skimmed, not checked entry by entry.

## Verification notes (S6)

- Metadata: crossref.json lists two authors, James Hale (USC) and Jonathan Gratch (Vanderbilt), and gives the title, ACII 2026, pp. 1–9, IEEE and the DOI as on the card. The APA line cites the ACII version of record while the copy read is arXiv v1 (p. 1 stamp "arXiv:2609.17933v1 [cs.HC] 15 Sep 2026"); `object_read` says so. Kept.
- Quotations: all 26 found verbatim on the stated PDF page (per-page pdftotext, whitespace collapsed, line-end hyphens joined); section labels checked against the headings.
- Numbers checked against the text: N = 164 sellers and 50 mediators; $1.50–$3.00; buyer preferences 57/16/14/13 (footnote 2); threshold "over a seven"; impasse 47.3/54.3/58.0% with χ2(2, N = 164) = 1.262, p = .53; Table II 29/26, 27/32, 21/29 (I recomputed 26/55 = 47.3%, 32/59 = 54.2%, 29/50 = 58.0%; Table II prints 54.2% and the text 54.3%, as the card says); F(2, 154) = 4.57 and 2.24; M 0.24 to 0.18; β = 0.39 (p = .04), 0.27 (p = .16), 0.37 (p = .056); t = 8.00, M 0.38 vs 0.07; r = .58, .44, .10, and fear r = .03 (p = .82); ρ = .58. The buyer was always GPT-4o (locus 4, Section IV-B2, p. 3), with debrief text confirming "The buyer was AI." (Section IV-B5, p. 4). The writer's inference of 157 analysed dialogues from an error df of 154 with three groups is arithmetically right (N − 3); it stays labelled as an inference.
- Added (omission): footnote 12's per-emotion interaction results (anger and fear p = .07, sadness p = .56), and the link to the fear coding problem in the counter-evidence bullet.
- Added (omission): the AI-arm positive-emotion t-test (t = −2.61, p = .01) that the authors' Discussion relies on despite the non-significant interaction.
- Added caution: the abstract's "better than humans" claim has no direct between-arm test (verifier's reading); and what sellers believed about the buyer before the debrief is [unverified].
- Characterisation against PAPER_v3 §6: the P6 reading (third party binds no one; outcomes are not P2–P4 outcomes; design value only) and the P3b reading (mediator holds both sides' preferences) are fair and labelled as the writer's. No change.

