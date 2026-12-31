---
citekey: hunt2026beyond
title: "Beyond the Epistemic Customs Officer: Josiah Royce's System Sigma and the Interpretive Architecture of Human-AI Judgment"
authors: Hunt, Roger B. III
year: 2026
doi: null
arxiv: null
alphaxiv: 2612.royce-system-interpretive-human-ai-judgment
journal: "alphaXiv (alphaXiv Exclusive), submitted 30 Dec 2026; PDF carries arXiv submission stamp arXiv:submit/8377723 [cs.HC], 16 Nov 2026"
programs: [cognition]
pdf_status: ACQUIRED
source_basis: full-text
oa_source: alphaxiv
source_url: https://www.alphaxiv.org/abs/2612.royce-system-interpretive-human-ai-judgment
sha256: 32f4e9eed0c17660ace305aa8d50f15bddce35c072cd3ddf2fc1fdae4e58b689
pdf_path: literature/pdfs/hunt2026beyond.pdf
verified: true
generated_run: 2026-12-30
corpus_status: "Manuscript already in repo at submissions/royce_sigma/main.tex; no reference card exists yet"
recommended_repo_path: org_frontier/research/cognition/literature/cards/hunt2026beyond.md
---

# Beyond the Epistemic Customs Officer (Hunt, 2026)

- alphaXiv: https://www.alphaxiv.org/abs/2612.royce-system-interpretive-human-ai-judgment
- alphaXiv PDF: https://www.alphaxiv.org/abs/2612.royce-system-interpretive-human-ai-judgment.pdf (21 pages; byte-identical to the local upload copy /workspace/alphaxiv-upload/arxiv_8377723.pdf)
- arXiv: no public arXiv identifier. The PDF is stamped "arXiv:submit/8377723", and the arXiv dashboard screenshot in /workspace/alphaxiv-upload shows that submission "on hold".
- Repo: the manuscript source is already committed at submissions/royce_sigma/main.tex (commit 84c5bbaf6, 4 Dec 2026).

## Summary

The paper argues that current human-AI oversight treats the human as an "epistemic customs officer": the model produces a candidate output Y, and the human checks Y against a mental model, a ground-truth corpus T, or a norm of reasonableness R, then accepts or rejects it. Hunt reads this as dyadic matching, which Josiah Royce called perception and conception, and contrasts it with judgment as triadic interpretation, in which A interprets B to C.

The alternative is Royce's System Sigma, where logic is "the general science of order" over the modes of action open to a purposive agent. The paper sets out the O-relation (mutual incompatibility), the E-relation (compatibility), the F-relation (asymmetrical serial order), and the Boolean-ring T-relation, plus Royce's six laws. It then uses Sheffer's 1908 critique, as reported by Scanlan and by Pratt, to argue that an asymmetrical F-relation cannot be derived from symmetrical O-relations alone: someone must choose the origin and record which alternatives were closed off. Hunt assigns that choice to the human.

The formal core is Theorem 5.3. In a parameter Pk with N atomic states, a commitment beta spanning k states, and a contrarian AI mode q spanning m states disjoint from beta, the non-empty modes r incompatible with q number 2^(N-m) - 1. Of these, exactly 1 is beta itself, 2^(N-k-m) - 1 conflict with beta (forming a mutually exclusive triad O(beta q r)), and 2^(N-k-m)(2^k - 1) - 1 are novel modes compatible with beta. The paper's worked example (N = 10, m = 2, 255 candidates) gives 127 conflicting, 127 novel compatible, and 1 identity when k = 1. Parameter compression plus a compatibility filter based on Kempe's betweenness (Law 5) removes the conflicting resultants.

From this the paper builds a five-phase protocol: translate outputs into modes of action; map O-collections and find resultants; map compatibilities relative to an explicit parameter; enact the F-relation and keep a Foreclosure Ledger of the chosen origin, the mediator, the sacrificed alternatives, and the parameter shifts that would reopen them; and hand the result to a downstream interpreter. A clinical AI triage case study with m = 4 bits (N = 16 states) works through the protocol.

## Key facts it relies on

- Theorem 5.3 counts, as stated in the paper: candidates 2^(N-m) - 1; conflicting false resultants 2^(N-k-m) - 1; novel compatible resultants 2^(N-k-m)(2^k - 1) - 1. For N = 10, m = 2: k = 1 gives 127/127/1; k = 2 gives 63 conflicting and 191 novel compatible; k = 3 gives 31 and 223. For N = 8, k = 2, m = 2: 63 candidates, 15 conflicting, 47 novel compatible.
- The repo's series plan (submissions/royce_sigma/SERIES_PLAN.md) records that these counts, P1 = {0, 2, 3, 7, 8, 10, 11, 15}, and beta = {9, 11, 13, 15} were checked by brute-force computation on 3 Dec 2026 and matched the paper.
- Case study: beta = {w09, w11, w13, w15}; under parameter P1 the feasible set shrinks to N1 = 8 states; w10 is filtered as the conflicting false resultant; the verified resultants are r* = {w11, w15}.
- Empirical figures cited in the abstract: trust and verification uncorrelated at r = 0.01 (95% CI [-0.15, +0.17], p = 0.90); satisfaction-control gap d = 0.72; roughly 90% retention of model-generated proposals.

## alphaXiv review notes

- alphaXiv lists the paper as "alphaXiv Exclusive", submitted 30 Dec 2026, license CC BY 4.0, v1. The page says "No overview yet", so there is no alphaXiv AI overview or discussion to draw on. This review is based on the full PDF.
- Strengths: a precise formal vocabulary (O, E, F relations) for saying what a single AI recommendation hides, namely the alternatives that were ruled out and who chose the starting point. Theorem 5.3 is a clean counting result, and the Foreclosure Ledger is a concrete design proposal.
- Caveat on the empirical figures: the second paper in the series, "Who Guards the Border?", states in a footnote that r = 0.01, 36.6%, 8.5%, and d = 0.72 come from one convenience survey of 153 users published as a preprint (Pyae, 2026), and that the roughly 90% retention figure "was not found in its attributed source" (the nearest figure there is a modal retainment index of about 0.87). The footnote says the corrections "are recorded in the revision of the first paper". The alphaXiv PDF still contains the original figures, and so does submissions/royce_sigma/main.tex on contrib. Any card or citation should not lean on these figures.
- The series plan also flags Law 5's wording ("If A ≠ B (so that O(A B) holds)") as treating inequality as if it implied incompatibility.
- Scope: the formalism is a design and philosophical proposal with one illustrative case study. It is not an empirical test of the protocol.

## Critical notes from the literature

- Paper 2 of the same series narrows the critique: a bounded verificationism survives for tasks with cheap certificates of correctness, and the remaining target is the shared assumption that judgment begins only after a finished candidate Y arrives. Read the two papers together.
- The formal apparatus is Boolean (modes of action as subsets of atomic states). It describes the structure of choices, not causal integration, so it complements rather than replaces the lab's IIT 4.0 measures.

## Why add to algorithmacy-lab corpus

- It is Roger's own foundational statement of triadic interpretation as the alternative to dyadic verification, and it is now public on the alphaXiv profile set up on 30 Dec 2026. The corpus should hold a reference card for it so other submissions can cite a stable record.
- Direct link to triadic forms: the paper's central object, the mutually exclusive triad O(beta q r), is a three-way incompatibility among the user's commitment, the AI output, and a candidate resultant. That is a formal triad in the logical sense, and it gives the foundations program a second, Roycean vocabulary for "three terms that cannot be reduced to pairwise checks".
- Connection to existing repo work: submissions/royce_sigma/ holds the source and the series plan; submissions/royce_sigma/paper2/ holds Paper 2. The card would link the public alphaXiv record to those sources.
- Follow-up it unlocks: (1) encode the case study's 16-state action space and the triad O(beta q w10) as a small Boolean system and ask whether the lab's exact-Phi classifier treats the human's choice of origin as a third party in the coordination; (2) test whether the Foreclosure Ledger changes outcomes in a modeled workflow, compared with single-recommendation ratification. Neither has been run; both would need to be run in the repo before any result is cited.
- Ingestion note: because the manuscript is already in the repo, ingestion means adding a reference card and a pointer, not re-adding the paper. Flag the figure caveat above in the card.

## Key topics covered

Josiah Royce; System Sigma; modes of action; O-relation; E-relation; F-relation; Boolean ring; Kempe betweenness; Law 5; Sheffer critique; triadic interpretation; Community of Interpretation; verificationism; human-AI oversight; Foreclosure Ledger; moral crumple zone; Degeneration-of-Thought; multi-agent debate.
