---
citekey: hunt2026guards
title: "Who Guards the Border? The Verificationist Account of Human Judgment over AI Outputs, Reconstructed and Steelmanned"
authors: Hunt, Roger B. III
year: 2026
doi: null
arxiv: null
alphaxiv: 2612.verificationist-human-judgment-ai-outputs
journal: "alphaXiv (AI Track), submitted 30 Dec 2026; PDF carries arXiv submission stamp arXiv:submit/8478287 [cs.HC], 4 Dec 2026"
programs: [cognition]
pdf_status: ACQUIRED
source_basis: full-text
oa_source: alphaxiv
source_url: https://www.alphaxiv.org/abs/2612.verificationist-human-judgment-ai-outputs
sha256: bfe7230a9422ffadbbb0e7bd42f5f2ebc11700dfd1b059a0ed1fcce59aaebf82
pdf_path: literature/pdfs/hunt2026guards.pdf
verified: true
generated_run: 2026-12-30
corpus_status: "Manuscript already in repo at submissions/royce_sigma/paper2/ (drafts v1, v2, v3; v3 is the latest); no reference card exists yet"
recommended_repo_path: org_frontier/research/cognition/literature/cards/hunt2026guards.md
---

# Who Guards the Border? (Hunt, 2026)

- alphaXiv: https://www.alphaxiv.org/abs/2612.verificationist-human-judgment-ai-outputs
- alphaXiv PDF: https://www.alphaxiv.org/abs/2612.verificationist-human-judgment-ai-outputs.pdf (26 pages; byte-identical to /workspace/alphaxiv-upload/arxiv_8478287.pdf)
- arXiv: no public arXiv identifier. The PDF is stamped "arXiv:submit/8478287", and the arXiv dashboard screenshot shows that submission "on hold".
- Repo: submissions/royce_sigma/paper2/, with v3 under submissions/royce_sigma/paper2/v3/main.tex.

## Summary

Paper 2 of the Royce System Sigma series. It takes the verificationist account of human oversight (the model generates Y, a human verifies Y against an external standard) in its strongest form, reconstructs its three arguments in standard form from named proponents, and checks each premise against the literature.

Findings, as stated in the paper:

- None of the three arguments is valid as stated.
- Argument I (truth gatekeeping) depends on an unstated assumption, Premise E: checking an output costs a human less than producing one unaided.
- Argument II (reasonableness auditing) succeeds only because its third premise already asserts its conclusion.
- Argument III (terminal ratification) moves from premises showing a human veto is permissible to the conclusion that ratification is optimal and exhaustive.
- Premise E supports Argument I directly and underpins the debate branch of Argument II and the efficiency rationale for Argument III. Legal and accountability grounds for human oversight do not rely on it.
- Evidence supports Premise E only for tasks whose outputs carry cheap certificates of correctness, and skill decay may erode that advantage over time.
- Appendix B gives an expected-cost model of checking: review pays only when the losses it prevents outweigh the cost of checking plus the cost of false alarms.

The repairs split the account in two:

- Proposition 1 (bounded verificationism): humans should check outputs against certificates where they do so more accurately than cheaper verifiers and the prevented loss exceeds the cost; where an output cannot be assessed directly, humans should assess the arguments for and against it against a norm that some identifiable party is accountable for defining.
- Proposition 2 (human decision, outside verificationism): in domains of discretion, the human decides, gives reasons, and has the competence, information, and standing to change the outcome. The machine output is advice.

Both surviving positions share one unexamined premise: judgment begins only after a finished candidate Y arrives. The paper leaves that premise for the next paper in the series.

## Key facts it relies on

- Search window: 3 to 4 December 2026, across Consensus, Crossref, OpenAlex, the arXiv API, and OpenCitations; forward-citation tracking screened 222 unique works citing five anchor papers (Appendix A).
- Table 2 records the status of each premise after reconstruction, marking premises "Assumed" when cited by users but not tested.
- Footnote 1 audits figures from Paper 1: r = 0.01, 36.6%, 8.5%, and d = 0.72 come from one convenience survey of 153 users (Pyae, 2026, preprint); the roughly 90% retention figure was not found in its attributed source, the nearest being a modal retainment index of about 0.87 (Dell'Acqua et al., 2026, HBS Working Paper 24-013, App. C).
- Section 9 cites the CJEU SCHUFA judgment (2023) that an automated credit score can itself be a decision under GDPR Article 22(1) when a third party draws strongly on it, as evidence that the decisive step can occur upstream of the human reviewer.

## alphaXiv review notes

- alphaXiv lists the paper under the "AI Track", submitted 30 Dec 2026, CC BY 4.0, v1. The page says "No overview yet". This review is based on the full PDF.
- Strengths: careful charity to opponents; explicit validity, support, and scope tests; a clear separation between what survives inside verificationism and what survives only by leaving it. The expected-cost model makes Premise E testable.
- Caveats: the paper is a logical and literature reconstruction, not new empirical measurement. Its conclusion is deliberately limited: it identifies the shared "finished Y" premise but does not yet argue against it.

## Critical notes from the literature

- The paper itself concedes ground that Paper 1 tried to hold: within its proper boundaries, verificationism succeeds.
- It notes related pushback that keeps the post-hoc unit of judgment, including Salloch and Eriksen (2024) on patients as "epistemic partners in the interpretation" of clinical decision-support outputs, and Omar and AlAhmad (2026), who draw on Peirce.

## Why add to algorithmacy-lab corpus

- It is the series paper that pins down exactly what is wrong with dyadic oversight and what survives. For the foundations program it marks the boundary between checking a finished output (dyadic) and shaping the space of actions before an output exists (triadic, interpretive).
- It supplies a literature-grounded map of the oversight debate (reliance research, scalable oversight and debate, administrative law, delegation economics) that later lab writing can cite through one card.
- It documents the audit of Paper 1's empirical figures, which matters for accuracy in anything that cites the series.
- Connection to existing repo work: submissions/royce_sigma/paper2/ and submissions/royce_sigma/paper2_litreview/.
- Follow-up it unlocks: formalize the "judgment begins after Y arrives" premise as a modeling choice, and compare a workflow where the human sets the objective and the option set before generation with one where the human only ratifies Y. Not yet run.
- Ingestion note: the manuscript is already in the repo, so ingestion means adding a reference card and pointer.

## Key topics covered

verificationism; human-in-the-loop; Premise E; evaluation versus generation; truth gatekeeping; reasonableness auditing; terminal ratification; scalable oversight; debate; bounded verificationism; administrative law; delegation; unit of judgment; SCHUFA; Royce System Sigma series.
