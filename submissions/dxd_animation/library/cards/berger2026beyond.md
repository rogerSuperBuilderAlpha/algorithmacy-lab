---
key: berger2026beyond
apa: "Berger, J., Analytis, P. P., Satopää, V., & Kurvers, R. H. J. M. (2026). *Beyond AI advice—independent aggregation boosts human–AI accuracy* (arXiv:2603.29866v2). arXiv. https://doi.org/10.48550/arXiv.2603.29866"
authors: "Berger, Julian; Analytis, Pantelis P.; Satopää, Ville; Kurvers, Ralf H. J. M."
year: 2026
title: "Beyond AI advice—independent aggregation boosts human–AI accuracy"
venue: "arXiv (cs.HC)"
volume: ""
issue: ""
pages: ""
doi: "10.48550/arXiv.2603.29866"
url: "https://arxiv.org/abs/2603.29866"
type: preprint
facets: [F25]
claims: [p5, m5, p3]
role: support
load: exists
read_depth: full_text
object_read: "version: arXiv v2 preprint, 38 PDF pages with printed page numbers equal to PDF pages; p. 1 carries the stamp 'arXiv:2603.29866v2 [cs.HC] 2 Apr 2026' and the date line 'April 3, 2026'; csl.json (DataCite) gives version 2 and CC BY-SA 4.0; no venue is printed; main text pp. 1–14 (Discussion pp. 13–14), Methods pp. 15–22, references pp. 22–27, Supplementary Tables S1–S4 and Figs S1–S8 pp. 28–38; place: ~/iit-playground/dxd_animation_local/pdfs/berger2026beyond/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + csl.json + sha256.txt), fetched from https://arxiv.org/pdf/2603.29866 (FETCH_LOG.tsv, route arxiv_preprint); date: 2026-12-04; sha256 of the PDF: 47b087e1de54fdeed9d8e20285bb8f0a5ea1459c1d20b78267dbb9f9c23cf1d8 (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: 6d20ff6bf964f13fe0e0ed6ca73243b3bac0e9c280e43e98246cf22710922893; sha256 of .ro.txt: 8dbd71788f6bfff7704b850e9047efcbbea511103fc18e2e515cc98c3af00bd0; the OSF data and code were not opened; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv v2 PDF (sha256 47b087e1…, recomputed, matches sha256.txt) with its .ro.txt (8dbd7178…) and layout .txt (6d20ff6b…), pp. 1–14, 21–22, 28–29 read and p. 11 (Fig. 4) viewed at 120 and 300 dpi; csl.json (DataCite; no crossref.json or provenance.txt held); ../PAPER_v3.md §5.2, §6 (P0, P5a–c), §7.4; triage/RUN7_C.md row 2; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Julian Berger, Pantelis Analytis, Ville Satopää and Ralf Kurvers (Max Planck Institute for Human Development, University of Southern Denmark, INSEAD, TU Berlin) compare two ways of combining a person and an AI on binary judgments. In the usual "AI-as-advisor" set-up the person sees the AI's answer and then decides; the authors call this a "procedural weakness" because "By placing the human decision after the AI’s output, the onus is on the human to adequately distinguish between accurate and inaccurate AI advice" (locus 3, p. 2). Their alternative is the hybrid confirmation tree (HCT): "The HCT elicits a human judgment and an AI judgment independently of each other. If they agree, that decision is accepted. If not, a second human breaks the tie." (locus 2, abstract, p. 1).

**Data.** No new experiment. The authors re-analyse 10 published datasets (skin cancer, colonoscopy, beer and book review sentiment, hotel-review deception, deepfakes, news headlines, rearrest): "over 41,000 judgments made by 1,229 human decision-makers across 3,220 cases" (locus 27, p. 3). The HCT is constructed, not run: for each case they take the AI's answer and "all possible pairwise permutations of two human decision-makers (unaided by AI advice)" (locus 4, p. 3). The AI-as-advisor score is what people in the original studies actually decided with AI advice.

**Main results.**
- The HCT beat the AI-as-advisor approach "in all datasets, with improvements ranging from 0.2 to 6.6 percentage points" (locus 5, p. 3); pooled, by 4.45 points (HDI 3.73–5.27) (locus 6, p. 3). Table S1 (p. 28) shows the beer-review dataset without credible practical significance (p. 3).
- Against AI advice with explanations (16 conditions, four datasets) the HCT "was more accurate in 11 of 16 comparisons" (locus 7, p. 5); it was worse in three, all from the deception dataset, where people alone were near chance (p. 5; locus 28).
- The gain holds for low, mid and high performers: 8, 3.2 and 1.9 points (p. 6).
- The cost: a second person is needed whenever the first disagrees with the AI. The Results give "22% (book reviews) to 49% (deception detection)" (locus 19, p. 5), the Discussion "20–49%" (locus 20, p. 13). Table S2 (p. 28) lists 1.20 decision makers for expert colonoscopy and 1.22 for book reviews, so the Discussion's 20% matches the table and the Results sentence names the wrong minimum (the layout text layer prints each row and its value on one line, so the pairing is read, not inferred).

**Mechanism.** AI was correct 77% of the time across datasets (locus 26, p. 8). Disagreement arose in about 33% of cases (locus 32, p. 8). In the advisor set-up, "when the AI judgment was in disagreement and correct (21% of all cases), humans only adopted it in 34% of cases" (locus 8), while they kept their correct answer against wrong advice in 80% (locus 9). The HCT's independent tiebreaker agreed with a correct AI in 71% (locus 33) but rejected incorrect AI advice "in only 47% of cases" (locus 10) (all p. 8). So the HCT wins by catching more correct AI answers, and loses on wrong ones (locus 25, p. 8).

**The signal detection model** (pp. 9–12). Following Langer et al. (2024), the authors treat advice-taking as detection: "We labeled the rate with which humans follow correct AI advice the hit rate (HR) and the rate with which they follow incorrect AI advice as the false alarm rate (FAR)" (locus 11, p. 9), both "conditional on disagreement between the human’s initial decision and the AI recommendation" (locus 23, p. 21). d′ = z(HR) − z(FAR) and c = −½[z(HR) + z(FAR)], equal variance (Methods, p. 21). Here d′ is the ability to tell correct from incorrect advice, and c is "an advice-taker’s general tendency to accept or reject AI advice, regardless of its quality" (locus 12, p. 10), positive c meaning the person tends to reject advice (p. 10). The model assumes "that humans do not change their mind when their own choice agrees with the AI choice" (locus 22, p. 9). For the three between-subjects datasets, HR and FAR are not observed per person; they are inferred "by comparing the decisions of humans in the no-AI (control) group with decisions from humans receiving AI advice" (locus 24, pp. 21–22), with rates set to zero where people moved away from the advice (p. 22).

The analytic results (Fig. 4A, p. 11) show that the answer depends on human and AI accuracy: where AI is much better than people, "liberal acceptance of AI advice could outperform the HCT because the benefit of following the more accurate AI outweighed the cost of following occasional errors" (locus 16, p. 10). Empirically, all datasets sat where the HCT was predicted to win, and "there were stark differences in discrimination ability and response bias across datasets" (locus 29, p. 12). The model predicted the winner "In 37 out of 41 comparisons" (locus 31, p. 12). In the deception data, people were held back by low reliance as well as low discrimination: "Simply taking more AI advice (i.e., lowering the response bias) ... would have allowed the AI-as-advisor approach to perform as well as or better than the HCT" (locus 18, p. 12). Explanations brought no consistent gain in discrimination: "Though one might expect an overall increase in discrimination ability and a lower response bias for the XAI-as-advisor as compared to regular AI, there were no clear overall patterns across the datasets" (locus 14, p. 12). Nor did low performers take more advice: "This result suggests that AI advice is not used adaptively when presented directly" (locus 15, p. 12).

The summary: "Humans cannot discriminate well enough between accurate and inaccurate AI advice and are conservative advice-takers" (locus 13, p. 13). The Discussion adds a deskilling argument: "the HCT may be one way to safeguard human cognition from too much AI influence" (locus 21, p. 14).

Read from the Fig. 4B plot (p. 11; my reading of point positions against the axis ticks, approximate, ±0.1): empirical d′ runs from about −0.4 (DeVerna, headlines) to about 1.5 (Vodrahalli, skin cancer; Bansal, beer reviews), with most datasets between 0.1 and 1.1; c is positive (advice-rejecting) in all ten, from about 0.1 (both colonoscopy sets) to about 1.8 (Vodrahalli). The paper gives no table of the per-dataset d′ and c values [unverified beyond the plot].

## What the paper uses it for

- **P5 and §7.4's scoring (d′ and c): supports, with a caveat on what d′ means.** The paper's central diagnostic is exactly the split PAPER_v3 P5a and §7.4 rely on: reliance moves (c) and the ability to tell right from wrong output (d′) are separate, and low d′, together with too little reliance on advice, is what limits aided accuracy (p. 3; loci 1, 13). This supports scoring sensitivity and bias, not reliance alone. Two cautions for §7.4. (1) Berger et al.'s d′ is defined on following or rejecting advice *given disagreement* (locus 23), and for three datasets it is inferred from group differences (locus 24), not observed per person; §7.4's d′ is detection of planted errors in a reply. The formulas are the same; the event being detected is not (my reading). (2) Sign conventions differ across papers: here positive c means rejecting advice (p. 10). §7.4 should state its own convention.
- **P5a (manner raises reliance without discrimination): narrows.** The paper tests no manner manipulation. What it adds is that more reliance is not in itself harm. People in these datasets were conservative (locus 13), and where AI beats people a liberal bias can beat the HCT even at low d′ (loci 16, 18). So a manner effect that raises reliance would lower decision quality only where the AI is often wrong relative to the person; P5a's outcome has to be scored as d′ and accuracy, not as reliance alone (my reading).
- **P5b (decision craft raises discrimination): cuts against the easy version and raises the bar.** The nearest thing to decision craft in the pool is the explanation conditions (16, from Bansal et al., Lai & Tan, Chanda et al.); they produced "no clear overall patterns" of higher d′ (locus 14) and the HCT still won 11 of 16 (locus 7). The improvement the paper reports comes from changing the *procedure* (an independent judgment before the AI's, and a tiebreaker), not the display. None of the explanation conditions stages output at decision units, so this does not test P5b; it shows that explanation-style display has a weak record on d′ in these data (my reading).
- **Action move / P3 (the person sets keys first): weak, indirect support.** The HCT's first step, a judgment made before seeing the AI's, resembles the action move's commitment fixed before generation, and it is the step that protects independence (loci 2, 21). Two limits: the HCT's gain also needs a second person (locus 20), which has no place in the commuter's triad; and the HCT was never run with live participants (locus 4), so whether people asked to commit first keep their independence is not shown here (my reading).
- **m5 (dissociation between character and decision craft): context only.** No character or persona manipulation.
- **Against the triage note** (RUN7_C row 2). The triage, from the abstract, called it "For P5's measure; mixed for P5b". The text bears this out. What the abstract hid: the HCT results are a re-analysis with constructed pairs, not an experiment (locus 4); the SDT parameters are conditional on disagreement and partly inferred (loci 23, 24); and the model itself says reliance can be too low as well as too high (loci 16, 18), which qualifies any reading of reliance as the harm.

## Loci

PDF page numbers, which equal the printed page numbers. Each quotation was checked with a scratch script (python3 -I, outside the repo) that collapses whitespace and searches both the whole `berger2026beyond.ro.txt` and per-page pdftotext layers: 33 of 33 found, each on the page given. Typographic quotes and dashes as in the source. In the body's quotation of locus 18 the ellipsis is mine; the list gives the full sentence.

1. "people cannot discriminate well enough between correct and incorrect AI advice" Abstract, p. 1.
2. "The HCT elicits a human judgment and an AI judgment independently of each other. If they agree, that decision is accepted. If not, a second human breaks the tie." Abstract, p. 1.
3. "By placing the human decision after the AI’s output, the onus is on the human to adequately distinguish between accurate and inaccurate AI advice." Introduction, p. 2.
4. "For every case in every dataset, we tested the accuracy of the HCT by considering the AI advice and generating all possible pairwise permutations of two human decision-makers (unaided by AI advice)." Results, p. 3.
5. "The HCT outperformed the AI-as-advisor approach in all datasets, with improvements ranging from 0.2 to 6.6 percentage points (Fig. 1B)." Results, p. 3.
6. "Pooling across all datasets, the HCT improved over the AI-as-advisor approach by 4.45 percentage points (95% highest density interval [HDI] 3.73–5.27)" Results, p. 3.
7. "the HCT was more accurate in 11 of 16 comparisons with the XAI-as-advisor approach (Table S3)" Results, p. 5.
8. "Consequently, when the AI judgment was in disagreement and correct (21% of all cases), humans only adopted it in 34% of cases." Results, p. 8.
9. "Humans generally ignored the erroneous advice and stuck to their initial correct choice in 80% of cases." Results, p. 8.
10. "the tiebreaker rejected incorrect AI advice in only 47% of cases" Results, p. 8.
11. "We labeled the rate with which humans follow correct AI advice the hit rate (HR) and the rate with which they follow incorrect AI advice as the false alarm rate (FAR)." Signal detection model, p. 9.
12. "The response bias represents an advice-taker’s general tendency to accept or reject AI advice, regardless of its quality." Signal detection model, p. 10.
13. "Humans cannot discriminate well enough between accurate and inaccurate AI advice and are conservative advice-takers" Discussion, p. 13.
14. "Though one might expect an overall increase in discrimination ability and a lower response bias for the XAI-as-advisor as compared to regular AI, there were no clear overall patterns across the datasets." Empirical validation, p. 12.
15. "This result suggests that AI advice is not used adaptively when presented directly." Empirical validation, p. 12.
16. "liberal acceptance of AI advice could outperform the HCT because the benefit of following the more accurate AI outweighed the cost of following occasional errors." Signal detection model, p. 10.
17. "our model correctly predicted whether the HCT outperforms the" Empirical validation, p. 12.
18. "Simply taking more AI advice (i.e., lowering the response bias), which is much more accurate than humans on their own, would have allowed the AI-as-advisor approach to perform as well as or better than the HCT." Empirical validation, p. 12.
19. "The HCT triggered tiebreaking rates in 22% (book reviews) to 49% (deception detection) of cases (Table S2)." Results, p. 5.
20. "This happens in 20–49% of cases across our datasets (Table S2)." Discussion, p. 13.
21. "the HCT may be one way to safeguard human cognition from too much AI influence." Discussion, p. 14.
22. "We assumed that humans do not change their mind when their own choice agrees with the AI choice" Signal detection model, p. 9.
23. "Both rates are conditional on disagreement between the human’s initial decision and the AI recommendation." Methods, p. 21.
24. "we inferred acceptance behavior by comparing the decisions of humans in the no-AI (control) group with decisions from humans receiving AI advice." Methods, pp. 21 and 22 (the sentence appears twice).
25. "when AI was incorrect, the performance of the HCT suffered more than the performance of both the AI-as-advisor approach" Results, p. 8.
26. "Given that AI was correct 77% of the time across all datasets, the benefits from the correct AI advice outweigh the costs of the incorrect AI advice." Results, p. 8.
27. "Altogether, we analyzed over 41,000 judgments made by 1,229 human decision-makers across 3,220 cases (Table 1)." Results, p. 3.
28. "except when human accuracy was at the level of a coin flip" Introduction, p. 2.
29. "Furthermore, there were stark differences in discrimination ability and response bias across datasets." Empirical validation, p. 12.
30. "We therefore developed a simple analytical model that tests the theoretical limits of both strategies" Signal detection model, p. 9.
31. "In 37 out of 41 comparisons" Empirical validation, p. 12.
32. "Disagreement arose in about 33% of cases averaged across our 10 datasets." Results, p. 8.
33. "When the AI judgment was correct, the tiebreaker agreed with it in 71% of the cases" Results, p. 8.

## Caution

- **Preprint, v2.** Not peer reviewed as far as the PDF shows; no venue printed.
- **Re-analysis, not an experiment.** The HCT is computed from pairs of unaided judgments drawn from published studies (locus 4). Nobody was asked to judge independently knowing a tiebreaker would follow. The AI-as-advisor arm is observed behaviour; the HCT arm is a counterfactual.
- **d′ and c are conditional and partly inferred.** Both are computed only on disagreement cases (locus 23); for Bansal et al., Lai & Tan and DeVerna et al. they come from group-level differences with negative rates set to zero (locus 24, p. 22). They are estimates of what advice-takers did on average, not per-person SDT measures.
- **Inconsistent minimum tiebreak rate.** 22% (p. 5) vs 20% (p. 13); Table S2 supports 20% (my reading).
- **Per-dataset d′ and c are shown only as plot points** (Fig. 4B, p. 11); the values I give are read off the plot and approximate. DeVerna's point sits left of d′ = 0, so in that between-subjects dataset the inferred rates put following wrong advice above following right advice (plot reading).
- **What I read.** pp. 1–22 in full (main text and Methods), the supplementary table captions and Tables S1–S2 as text, the Fig. S1–S8 captions, and page images of p. 11 (Fig. 4). The reference list (pp. 22–27) was not checked entry by entry; Table S3–S4 values were not read. The OSF data were not opened.

## Verification notes (S6)

- All 33 loci and every body quotation found verbatim in `berger2026beyond.ro.txt` (whitespace joined), each on the page given. Metadata matches csl.json (authors, 2026, DOI, version 2); p. 1 stamp reads "arXiv:2603.29866v2 [cs.HC] 2 Apr 2026". Hashes recomputed and match. The source folder holds csl.json, not crossref.json, and no provenance.txt.
- Tiebreak rates confirmed: Results "22% (book reviews)" (p. 5) vs Discussion "20–49%" (p. 13); Table S2 (p. 28) gives 1.20 (colonoscopy, experts), 1.22 (book reviews), 1.49 (deception). The layout layer prints each row with its value on one line, so I replaced the writer's "rows and values listed in the same order" hedge with that fact.
- **Fig. 4B values corrected.** The writer's "d′ roughly between 0 and 1.3; c positive in most" does not match the plot. Read against the axis ticks at 300 dpi: d′ runs from about −0.4 (DeVerna) to about 1.5 (Vodrahalli; Bansal beer), and c is positive in all ten datasets (about 0.1 to 1.8). Body and Caution updated, with the DeVerna negative-d′ point noted.
- Characterisation: "low d′ is what limits aided accuracy" omitted the paper's second reason, too little reliance (p. 3: "they do not rely on AI advice enough"); added. "Explanations did not help discrimination" softened to "no consistent gain", matching "no clear overall patterns" (p. 12), which covers both d′ and bias.
- Confirmed as written: d′/c computed on disagreement cases only (p. 21); inferred from control-vs-advice group means with negative or >1 ratios set to zero for the three between-subjects datasets (Bansal, Lai & Tan, DeVerna; p. 21); positive c = rejecting advice (p. 10); 77%, 33%, 21%, 34%, 80%, 13%, 71%, 47%; 4.45 [3.73–5.27]; 0.2–6.6; 11 of 16; 8 / 3.2 / 1.9 points (p. 6); 37 of 41; Table S1 beer PS = 0.229; 41,000 / 1,229 / 3,220.
- Directions against PAPER_v3 (P5 measure supports with caveat; P5a narrows; P5b not tested; action move weak) are fair and labelled as the writer's reading.
