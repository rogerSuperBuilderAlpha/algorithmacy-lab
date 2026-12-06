---
key: biswas2026belief
apa: "Biswas, S., Erlei, A., & Gadiraju, U. (2026). Belief updating and delegation in multi-task human–AI interaction: Evidence from controlled simulations. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–23). ACM. https://doi.org/10.1145/3772318.3790775"
authors: "Biswas, Shreyan; Erlei, Alexander; Gadiraju, Ujwal"
year: 2026
title: "Belief Updating and Delegation in Multi-Task Human–AI Interaction: Evidence from Controlled Simulations"
venue: "Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI ’26)"
volume: ""
issue: ""
pages: "1–23"
doi: "10.1145/3772318.3790775"
url: "https://arxiv.org/abs/2602.01986"
type: proceedings
facets: [F27]
claims: [p4, m3]
role: support
load: exists
read_depth: full_text
object_read: "version: arXiv v1 preprint, not the ACM Digital Library file; p. 1 carries the stamp 'arXiv:2602.01986v1 [cs.HC] 2 Feb 2026' beside an ACM-template reference block ('CHI ’26, April 13–17, 2026, Barcelona, Spain', 'ACM ISBN 979-8-4007-2278-3/2026/04', the DOI, CC BY 4.0) and the template note 'Please use nonacm option or ACM Engage class to enable CC licenses'; pdfinfo: 23 pp., Creator 'arXiv GenPDF (tex2pdf:57610bf)', CreationDate 2 Feb 2026; no printed page numbers, so locators are PDF pages with section numbers; crossref.json gives the same three authors, title, pp. 1–23, published 2026-04-13; whether the arXiv text matches the version of record is [unverified]; place: ~/iit-playground/dxd_animation_local/pdfs/biswas2026belief/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + crossref.json + openalex.json + sha256.txt), fetched from https://arxiv.org/pdf/2602.01986 (FETCH_LOG.tsv, route openalex_location_pdf); date: 2026-12-04; sha256 of the PDF: f6a954c160b0cd221478e6018377134980ce3a936504a51abd49ab1a07fece65 (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: ef2d7b3b2e8592f6c4553e02793d5ccbb339fa0017a012f93b0f94f4a477091e; sha256 of .ro.txt: 00972befd5e4db68c00beb437dcf0b348abe8e02f6dab164dbd583ec6e250ba9; the OSF preregistration, materials and instructions were not opened; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv v1 PDF of 2602.01986 (sha256 f6a954c1…, recomputed, matches sha256.txt and FETCH_LOG.tsv; stamp arXiv:2602.01986v1, 23 pp.); pp. 4–5, 8–10, 12, 14 and appendix pp. 17–18 (Tables 6–10) read in full with pdftotext; pp. 1–3, 6–7, 11 and 13 checked for the loci, Table 4 and the passages the card relies on; all 30 loci rechecked per page (locus 5 by hand across the p. 4/5 break); crossref.json; ../PAPER_v3.md §6 (P4a–P4c) and §7.5; triage/RUN7_E.md row 4; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Shreyan Biswas (TU Delft), Alexander Erlei (Göttingen) and Ujwal Gadiraju (TU Delft) ask how people form, carry over and act on beliefs about one AI's accuracy when they use it for several tasks of different reliability. They report "a preregistered experiment (𝑁 = 240, 7,200 trials)" (locus 1, abstract, p. 1), with the preregistration on OSF (Section 4, p. 6; not opened).

**Design.** Three tasks — grammar error detection, travel planning and visual question answering — "each with fixed, domain-typical accuracy levels" (locus 2, p. 1): "AI performance was pre-scripted to fixed levels at the task level: grammar error detection at 30%, travel planning at 60%, and VQA at 90% accuracy." (locus 5, pp. 4–5). Task order was fully counterbalanced (locus 6, p. 5), so every participant met all three accuracy levels in sequence. Each task had 10 trials, with errors placed at random within the block (locus 7, p. 5). A tutorial preceded each task (locus 9, p. 5). On every trial the participant chose to delegate or answer, then saw the AI's answer, their own answer and the ground truth (locus 8, p. 5). They then reported a posterior belief that the AI would be right on the next trial (0–100), their self-confidence and two trust items (Section 3.1 and Table 1, pp. 5–7). At the start of each task they also gave counterfactual priors: what they would believe after one correct or one incorrect answer (Table 1, p. 7). The authors describe the design as one that "systematically manipulates ground-truth accuracy across three controlled tasks with the same AI partner" (locus 28, p. 4), so as to see whether priors carry over "even when the true reliability changes" (locus 10, p. 4). The sample was 240 of 293 submissions (locus 24, p. 5).

**Results.**
- **H1, carry-over (pp. 8–9).** A 10-point higher posterior at the end of one task predicted a 3.0-point higher prior in the next (locus 11), β = 0.296, SE = 0.043 (locus 12); pooled OLS gave 0.432 (Table 6, p. 17). Previous objective accuracy added nothing once posteriors were in the model (locus 13). On average priors were slightly below the previous posterior, a non-significant −2.56 (locus 29), with significant upward resets for travel (+7.36) and VQA (+9.03) relative to grammar (Table 10, p. 18).
- **H2, updating within a task (p. 9).** "the pooled regression yielded 𝜎ˆ = 0.52 (𝑆𝐸 = 0.06, 𝑝 < .001, 𝑁 = 3,430 updates; Table 3)" (locus 14), and 0.47–0.49 under other policies (locus 30; Table 3). Here σ = 1 would be Bayesian. The normative step is computed per participant from a Beta prior fitted to that participant's own counterfactual priors (locus 15, p. 7). Because those can fail quality checks, there are three preregistered policies (locus 16, p. 7). The strict policy keeps 3,430 updates and the hybrid policies 6,560, so strict retains about 52% (my computation from Table 3).
- **H3, beliefs and delegation (p. 10).** Lagged belief predicted delegation (β ≈ 1.6–1.8 in logit; Section 5.3).
- **H4, confidence (p. 10).** Lagged self-confidence lowered delegation (β = −1.08 alone), and did so "even after controlling for belief" (locus 18).
- **H5, trait trust (p. 11).** Propensity to trust automation predicted higher priors: 8.43 points per scale point (Table 4, p. 11).

**Authors' reading and limits.** People "do not reset beliefs between tasks" and update "at roughly half the normative Bayesian rate" (loci 3, 4, p. 1). Designers should not assume users recalibrate for each task (locus 22, p. 12) and may need "contextual performance cues" (locus 23, p. 12). Accuracy was fixed within tasks (locus 20), and the authors ask for "dynamic or stochastic accuracy trajectories" in future work (locus 21; both p. 14). Feedback was immediate and complete on every trial (Section 6.6, p. 14).

## What the paper uses it for

- **Announced or unannounced change (the brief's question).** The paper measures neither updating after an announced change of accuracy nor updating after an unannounced change inside an ongoing task. Within each task, accuracy never changed (loci 5, 7, 20), so H2's σ̂ ≈ 0.5 describes learning a fixed rate, not tracking a change. The change it does contain sits at the task boundaries. True accuracy moves between 30%, 60% and 90% (locus 5) at a point the participant can see, since the task changes and a tutorial intervenes (locus 9). Yet the text nowhere reports that participants were told the accuracy would differ, or that the AI was the same one [unverified: the instructions are on OSF, not read]. If they were not told, the H1 result is the closest thing to an *unannounced change of the rule coinciding with an announced change of context*; if they were, it is an announced one. The paper's text does not settle which. It is measured as the prior entering the new task, before any evidence (Section 4.1, p. 6). There is no arm with a cue, an announcement or a bounded update (my reading).
- **P4c (bounded, backward-compatible updates give better calibration than unbounded updates announced by a cue): supports the premise; does not test the proposition.** Two results favour bounding a change first. People who learn from results alone learn slowly: about half the step their own counterfactuals imply (loci 14, 30), even with full feedback on every trial (locus 8). And beliefs formed under one regime colour the next: β = 0.296 to 0.432 (loci 11, 12). After an unbounded change, then, beliefs will lag the new rule, which is the cognition move's reason for keeping old cases stable (my reading). The authors' own remedies are cues and disclosures: "contextual performance cues" (locus 23), separate task framings (Section 6.1, p. 12) and performance histories such as "8/10 factual responses verified this session" (Section 6.2, p. 12). P4c ranks a cue below bounding; none is tested. P4c's measure is the match between confidence and accuracy. Here the nearest quantity is belief about the AI's accuracy against its scripted accuracy, which is not the same as confidence in one's own judgment (my reading).
- **Counter-evidence to read with the support.**
  1. Within a person, the carry-over is not detected. In the participant fixed-effects model the previous posterior's coefficient is 0.041 (SE 0.050), "n.s. effect: 𝑝 = .414." (locus 19, Table 9, p. 18). The main text never cites Table 9. One reading is that much of H1 reflects stable individual optimism, which H5 also shows (Table 4), rather than spillover from the last task (my reading). A limit on that reading: the model has 480 observations from 240 participants, two task transitions each, so after demeaning little within-person variation is left, and a null here is weak evidence of no effect (S6 verifier's reading).
  2. Resetting is partial, not absent: priors rose significantly entering travel and VQA (+7.36, +9.03; Table 10, p. 18), the two higher-accuracy tasks.
  3. The abstract's "roughly half the normative Bayesian rate" (locus 4) is relative to each participant's own stated counterfactual updates (locus 15). Under the strict policy it is estimated on 3,430 updates, 52% of the 6,560 in the hybrid policies (my computation from Table 3); the lenient and hybrid policies give 0.47–0.49 (locus 30). It is not a rate relative to the evidence alone.
- **§7.5 limit (learning an operator's habits over a long relationship).** Supports the paper's decision to leave it outside the propositions, and adds a reason to doubt unaided learning: 10 trials per task with perfect feedback still left updating at about half the benchmark (loci 7, 14). Nothing here runs longer than one session.
- **m3 (intuitive governance tracking).** Narrows it. If tracking a rule from results is this slow under ideal feedback, the competency depends on the environment keeping cues valid, which is what the bounded update is for (my reading).
- **Against the triage note** (RUN7_E row 4). The triage wrote that "Reliability was fixed per task, so no rule changed during the study." The first half is right; the conclusion is not. Accuracy changed between tasks for every participant (loci 5, 6), and H1 is built on that change (locus 10). The triage's "about half as fast as the evidence warrants" should instead say that updates were about half the step implied by each participant's own counterfactual priors (locus 15). The triage's verdict that the paper cuts against a fast feel of results stands, with the counter-evidence above.
- **An inconsistency in the source on confidence.** The introduction says delegation was predicted "not by their self-confidence once beliefs were controlled" (locus 17, p. 2). The results say confidence predicted less delegation "even after controlling for belief" (locus 18, p. 10). The summary table calls H4 "Partially supported (only robust when beliefs are controlled)" (locus 27, p. 12). The results and the table agree that confidence matters once beliefs are controlled; the introduction's sentence contradicts both. The table's "only" also sits poorly with the results: confidence alone predicted less delegation too (β = −1.08, SE = 0.32, p = .001, pooled GEE; Section 5.4, p. 10). Only the pre-task (trial 1) model was null (β = −0.23, p = .710).

## Loci

PDF page numbers (no printed page numbers). Each quotation was checked with `grep -F` against one-line copies of `biswas2026belief.ro.txt` and per-page `pdftotext` layers, with whitespace collapsed and end-of-line hyphens joined (scratch script, python3 -I, outside the repo). The reading-order layer is detected as binary by `file`, so `grep -a` was used. 28 of 30 were found by the script, and its page lookup failed for locus 18, which a direct `grep -a -F` placed on p. 10. Two quotations needed a hand check. Locus 5 runs across the page break from p. 4 to p. 5, with a running head between; each half was found on its page. In locus 23 the reading-order layer drops the hyphen of a line-final "domain-" ("domainspecific"); the layout layer `biswas2026belief.txt` prints "domain-" at the line end (line 796). Mathematical italic letters (𝑁, 𝛽, 𝑆𝐸, 𝑝, 𝜎) and "−" are as the text layer renders them.

1. "We report a preregistered experiment (𝑁 = 240, 7,200 trials)" Abstract, p. 1.
2. "each with fixed, domain-typical accuracy levels" Abstract, p. 1.
3. "participants do not reset beliefs between tasks: priors in a new task depend on posteriors from the previous task, with a 10-point increase predicting a 3–4 point higher subsequent prior" Abstract, p. 1.
4. "belief updating follows the Bayesian direction but is substantially conservative, proceeding at roughly half the normative Bayesian rate" Abstract, p. 1.
5. "AI performance was pre-scripted to fixed levels at the task level: grammar error detection at 30%, travel planning at 60%, and VQA at 90% accuracy." Section 3, pp. 4–5.
6. "Task order was fully counterbalanced so that each task (and thus its associated accuracy level) appeared equally often in first, second, and third position." Section 3, p. 5.
7. "Each task consisted of 10 trials. AI errors were randomly positioned within the block while preserving the block-level accuracy target." Section 3.1, p. 5.
8. "After submission, participants received feedback showing the AI’s answer, their own answer (if provided), and the correct ground truth." Section 3.1, p. 5.
9. "Before beginning each task, they also had to go through a tutorial of the task to help familiarize themselves with the task and the task interface" Section 3.1, p. 5.
10. "This allows us to isolate whether and how participants carry over accuracy priors across tasks (H1), even when the true reliability changes." Section 2.4, p. 4.
11. "a 10-point higher posterior in the previous task predicts a 3.0-point higher prior in the subsequent task" Section 5.1, p. 8.
12. "(𝛽 = 0.296, 𝑆𝐸 = 0.043, 𝑝 < .001; Table 2)" Section 5.1, p. 9.
13. "Substituting the previous task’s objective AI accuracy instead of participants’ posterior beliefs produced no significant effect" Section 5.1, p. 9.
14. "the pooled regression yielded 𝜎ˆ = 0.52 (𝑆𝐸 = 0.06, 𝑝 < .001, 𝑁 = 3,430 updates; Table 3)" Section 5.2, p. 9.
15. "that reveal each participant’s expected shift after a single correct vs. incorrect outcome" Section 4.2, p. 7.
16. "Because counterfactual priors can fail quality checks (out-of-range, monotonicity violation, degeneracy), we implemented three preregistered QC policies" Section 4.2, p. 7.
17. "Delegation was strongly predicted by users’ beliefs about AI accuracy but not by their self-confidence once beliefs were controlled (H3–H4)." Section 1, p. 2.
18. "Confidence negatively predicted delegation (𝛽 = −1.54, 𝑆𝐸 = 0.34, 𝑝 < .001) even after controlling for belief" Section 5.4, p. 10.
19. "n.s. effect: 𝑝 = .414." Appendix, Table 9, p. 18.
20. "Second, task accuracy was experimentally fixed at predetermined levels (low for grammar, moderate for travel, high for VQA)." Section 6.6, p. 14.
21. "Future work should explore dynamic or stochastic accuracy trajectories to capture how people respond to uncertainty and inconsistency in AI performance." Section 6.6, p. 14.
22. "Designers should therefore avoid assuming that users recalibrate their expectations for each task." Section 6.1, p. 12.
23. "systems may need to provide contextual performance cues (e.g., domain-specific reliability indicators or accuracy dashboards)" Section 6.1, p. 12.
24. "In total, we collected 293 submissions. Of these, 18 participants failed comprehension checks and 35 violated integrity requirements" Section 3.2, p. 5.
25. "Per-task regressions (grammar, travel, VQA) and distributions of individual-level slopes further confirmed this pattern (Appendix ??)." Section 5.2, p. 9.
26. "Delegation was operationalized as a binary reliance decision" Abstract, p. 1.
27. "Partially supported (only robust when beliefs are controlled)" Table 5 (H4 row), p. 12.
28. "By contrast, our design systematically manipulates ground-truth accuracy across three controlled tasks with the same AI partner" Section 2.4, p. 4.
29. "priors were on average slightly lower than the preceding posterior (intercept −2.56, 𝑝 = .204)" Section 5.1, p. 9.
30. "With the lenient policy, the updating coefficient was 𝜎ˆ = 0.47 (𝑆𝐸 = 0.05, 𝑝 < .001, 𝑁 = 5,670)." Section 5.2, p. 9.

## Caution

- **No change within a task, no cue anywhere.** It is not a test of P4a, P4b or P4c; it bears on their premise.
- **Ideal feedback.** Ground truth after every trial (locus 8); the authors note many real uses lack it (Section 6.6, p. 14). Learning in deployment is likely slower, not faster (my reading).
- **Delegation is binary and one-shot** (locus 26), not multi-turn work with an agent.
- **Scripted AI.** Answers were pre-scripted, not generated (Section 6.6, p. 14).
- **Benchmark depends on self-reports.** The Bayesian step is fitted from each participant's counterfactual priors (locus 15), and the strict policy keeps about half of the updates (my computation).
- **Within-person carry-over is not detected** (locus 19), which the main text does not report. With two transitions per participant, the fixed-effects model has little power (S6 verifier's reading).
- **Rough edges in this version.** A broken cross-reference, "Appendix ??" (locus 25); the template note on p. 1 shows it is not the ACM file. The Fig. 2a caption (p. 10) gives the clustered pooled coefficient as β = 0.425, SE = 0.046 (Table 7, the model that also includes objective accuracy), while the text gives 0.432, SE = 0.045 (Table 6); both tables are on p. 17. Cite 0.432 from Table 6 for the pooled OLS without objective accuracy.
- **What I read.** The main text in full (pp. 1–14: abstract, Sections 1–7, Tables 1–5, figure captions; figures not viewed as images) and appendix Tables 6–12, 14–16 and the top of Table 17 as text. Tables 13 and 18–20 were read only through the main text's citations of them; appendix figures not viewed. The reference list was not checked entry by entry; the OSF materials were not opened.

## Verification notes (S6)

- Metadata matches crossref.json: three authors in order (Biswas, Erlei, Gadiraju), title, Proceedings of the 2026 CHI Conference, pp. 1–23, ACM, published 2026-04-13. Version confirmed from the PDF: p. 1 stamp "arXiv:2602.01986v1 [cs.HC] 2 Feb 2026", pdfinfo 23 pp. The APA line cites the version of record; `object_read` says the arXiv v1 was read. Hashes recomputed and match.
- Quotations: 29 of 30 found verbatim on the stated page by script; locus 5 confirmed by hand ("…pre-scripted to fixed levels at the task level: grammar" ends p. 4, "error detection at 30%, travel planning at 60%, and VQA at 90% accuracy." opens p. 5). This text layer is read as binary by grep, so searches used `grep -a`.
- Numbers checked: N = 240 of 293 (18 + 35 excluded); 10 trials per task; 30/60/90%; β = 0.296 (SE 0.043) in Table 2 and the text; pooled OLS 0.432 (SE 0.045) in Table 6, p. 17; objective accuracy β = 0.018, p = .459; intercept −2.56 (SE 2.02, p = .204), travel +7.36, VQA +9.03 (Table 10, p. 18); σ̂ = 0.52 (SE 0.06, N = 3,430), 0.47 lenient (N = 5,670), 0.47/0.49/0.49 hybrid (N = 6,560) in Table 3, p. 9; 3,430/6,560 = 52.3% (recomputed); delegation β ≈ 1.6–1.8; confidence −1.08 alone, −1.54 with belief; TiA 8.43 (SE 1.44; Table 4, p. 11). Table 9, p. 18: β = 0.041, SE 0.050, "n.s. effect: 𝑝 = .414."; I searched the main text (pp. 1–14) for "Appendix 9", "fixed-effect" and "demeaned" and found no reference to Table 9, so "the main text does not report it" holds.
- The p. 2 vs p. 10 / Table 5 contradiction is confirmed: p. 2 says delegation was predicted "not by their self-confidence once beliefs were controlled"; p. 10 says confidence predicted delegation "even after controlling for belief"; Table 5, p. 12, says "Partially supported (only robust when beliefs are controlled)". Added that the table's "only" is itself at odds with the significant confidence-only GEE (−1.08, p = .001).
- Announced/unannounced: the statement that the paper measures neither an announced change nor an unannounced within-task change is correct. Accuracy is fixed within each 10-trial block (loci 5, 7, 20), and no cue, announcement or bounded-update arm exists. I searched the main text for what participants were told about the AI's identity or accuracy and found nothing. The card's sentence calling H1 an "unannounced change" depended on that unverified premise, so it is now conditional.
- Softened "the carry-over disappears" to "is not detected", and added a limit (verifier's reading): the fixed-effects model has two transitions per person (480 = 240 × 2).
- Made the 52% figure exact (3,430 of the 6,560 hybrid-sample updates) and widened the authors' remedies beyond one cue (Section 6.2, p. 12, performance histories; Section 6.1, separate task framings).
- Added a source inconsistency: the Fig. 2a caption gives 0.425 (Table 7), the text 0.432 (Table 6).
- P4c and §7.5 readings: fair and labelled as the writer's; the card says correctly that belief about the AI's accuracy is not the same as P4c's confidence–accuracy match.

