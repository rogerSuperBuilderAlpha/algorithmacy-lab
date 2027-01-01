# Stage 1 Deconstruction: Guo, Wu, Hartline, and Hullman (2024)

Project: /workspace/guo-ai-reliance-review/
Mode: book-review (a single paper reviewed for a Substack audience), full effort
Stage: 1 (Deep Reader)
Prepared: December 31, 2026 (ET)

Label key: QUOTE marks verbatim source wording with its page. SOURCE marks a statement drawn from the source or its metadata. LAB marks material read from rogerSuperBuilderAlpha/algorithmacy-lab. INFERENCE marks a reading or computation by Stage 1. PROPOSAL marks a suggestion for later stages.

Formatting note: The paper prints en dashes in page ranges and curly quotation marks around a few terms. To keep this file free of dashes, every quotation below is taken from a span that contains no dash, and curly quotation marks inside quoted spans are rendered as straight quotation marks. Formulas are transcribed in plain ASCII from the rendered PDF pages and labeled VISUAL TRANSCRIPTION. Quotations are checked by script against the PDF text extracted with pdftotext and against the reading-order text, with whitespace, line-break hyphenation, and apostrophe style normalized.

## 1. Bibliographic Record

SOURCE:
- Authors, in the order printed on the PDF title page: Ziyang Guo, Yifan Wu, Jason Hartline, and Jessica Hullman, all listed at Northwestern University (p. 1). Crossref lists the third author of the published version as Jason D. Hartline.
- Title: A Decision Theoretic Framework for Measuring AI Reliance (p. 1). The title has no subtitle, so nothing is dropped.
- APA 7 reference for the reviewed version: Guo, Z., Wu, Y., Hartline, J., & Hullman, J. (2024). *A decision theoretic framework for measuring AI reliance* (arXiv:2401.15356v5). arXiv. https://doi.org/10.48550/arXiv.2401.15356
- APA 7 reference for the published version, if distinguished: Guo, Z., Wu, Y., Hartline, J. D., & Hullman, J. (2024). A decision theoretic framework for measuring AI reliance. In *The 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 221-236). Association for Computing Machinery. https://doi.org/10.1145/3630106.3658901
- Version: arXiv:2401.15356v5 [cs.AI], stamped 25 Sep 2025 (p. 1). The arXiv API lists primary category cs.AI and secondary category cs.HC, first publication January 27, 2024, and last update September 25, 2025, 02:06 UTC (September 24, 2025, 10:06 PM ET).
- Publication: FAccT 2024, Rio de Janeiro, Brazil. The ACM reference block on p. 1 gives the venue, the dates June 3-6, 2024, and the DOI 10.1145/3630106.3658901. Crossref confirms the title, DOI, pages 221-236, and the four authors.
- DataCite resolves 10.48550/arXiv.2401.15356 to the same title and the same four authors, publication year 2024.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0), as recorded in the brief from the saved arXiv abstract page. Keep source/ local under the standing rule.
- Length: 27 PDF pages. Printed page numbers equal PDF page numbers on pp. 1-27.
- Keywords printed on p. 1: Machine learning, reliance, decision making, rational decision-maker.

### Source File Hash Checks

| File | Expected prefix | Computed SHA-256 | Result |
| --- | --- | --- | --- |
| source/guo_2024_ai_reliance.pdf | a9b73567 | a9b73567ca96ab3de533b9fd93f71e07ac58aa2ef5302bdcd7c53b7a7f0e9188 | MATCH |
| source/guo_2024_ai_reliance.page-marked.txt (layout) | 885b5d72 | 885b5d72fd10ba46f45e77acc70d7ffa90402c9a380373352444b6af4e2ff739 | MATCH |
| source/guo_2024_ai_reliance.reading-order.page-marked.txt | 87444a88 | 87444a88da501ea986ec19307ed5018b75c4297264c03320c22a0452aafc56bd | MATCH |
| source/arxiv_2401.15356_abs.html | none given | d2e83efe88c4c06633f6f7aa185347f7873f6b2738d2b22143a77af931cdf3e7 | recorded |
| source/guo2024decision.md (context card, not evidence) | none given | a0233008b93033acc0cc0ae20a7ac211fd765a0cbe3a2a3be2ca92ac6d34f3f6 | recorded |
| pipeline/00_BRIEF.md | 1614bc8f | 1614bc8f3da218fed6a7ffcb2264c83ca5e4312ad5b1fa750f1d9553d8c32609 | MATCH |

SOURCE: Theory files read for grounding, hashes matching the brief: stark_vanden_broeck_2024_unimore.pdf (07f909bd...) and its text extract (96ed578f...), reyna_brainerd_2023_europepmc.xml (abc78429...), peters_2006_pubmed_abstract.xml (27a42136..., ABSTRACT ONLY).

### Known Issues

1. SOURCE: Formulas and figures. All 27 pages were rendered with pdftoppm (110 dpi, with 150 and 200 dpi crops for figure legends and panels) and inspected as images: pp. 1-27. Formula transcriptions, table contents, figure legends, and figure annotations below come from those images. The extracted texts split fractions, drop hats, and scatter subscripts.
2. SOURCE: Printed slips. The affiliation is printed "Northwestern Univerisity" four times in the author block and four times in the contact footnote (p. 1). The ACM reference block prints "Yifan wu" (p. 1), and the contact footnote also prints "Yifan wu" (p. 1). Recorded as printed slips P1 and P2 in Section 11.2.
3. SOURCE: Placeholder dates. P. 26 prints "Received 20 February 2007; revised 12 March 2009; accepted 5 June 2009". These dates predate the paper. The same line appears in arXiv v1-v4. Recorded as P3.
4. SOURCE: Appendix C figure references. C.3, on Fogliato et al., cites Figure 8 three times (p. 26), and C.2, on Lai and Tan, cites Figure 8 three times (p. 25). The caption of Figure 8 reads "Estimated payoffs of the experiment data in Bansal et al. [3]." (p. 25). Figure 9 is captioned for Lai and Tan (p. 26) and Figure 10 for Fogliato et al. (p. 27). Quoted in T1. Not resolved.
5. SOURCE: Version. arXiv lists five versions: v1 (January 27, 2024, 24 pages), v2 (February 18, 2024, 26 pages), v3 (May 8, 2024, 26 pages), v4 (May 12, 2024, 26 pages), and v5 (September 25, 2025, 27 pages). v1 and v2 are titled "A Statistical Framework for Measuring AI Reliance"; v3-v5 carry the current title. v3 and v4 print "26 pages" in the ACM reference block; v5 prints "27 pages". A word-level comparison of v4 and v5 found substantive text changes, listed in Section 1.1. The published proceedings PDF was not obtained: the ACM PDF URL returned an HTML page (HTTP 403) to the download request. Differences between v5 and the 16-page proceedings version are UNVERIFIED. All page citations here are arXiv v5 pages.

### 1.1 Version Comparison (v4 against v5)

SOURCE: The following differences were found by comparing the layout text of arXiv v4 (May 12, 2024) with arXiv v5. They matter because v5 was posted after the June 2024 conference, and the proceedings text may follow v3 or v4.
- Assumption (1), p. 3. v4: the human "makes their own prediction about each instance prior to seeing the AI recommendation for that instance." v5: "The human has an inner model of the data-generating process that enables them to make their own prediction about each instance." (p. 3). The v5 wording drops the explicit timing clause.
- Introduction, p. 2. v4 says the conventional definition confounds forming correct beliefs about the probability that the AI is correct "and that of making the optimal decision about whether to follow the AI conditional on one's beliefs." v5 says "conditional on the observed information (i.e., posterior beliefs)" (p. 2).
- Introduction, p. 2. v4 includes a sentence on the case where the human correctly perceives the AI's accuracy but uses the wrong decision rule because of a different utility function. v5 replaces that passage with the sentence ending "better design of incentivations [22], or better information display such as explantions [3]" (p. 2).
- Footnote 1, p. 4, on the rational benchmark as an upper bound and on explanations as a garbling, is new in v5.
- Footnote numbering. In v4 the model-estimation footnote is footnote 1 and the upper bound footnote is footnote 2. In v5 they are footnotes 2 and 3 (pp. 8-9), and the supplementary materials footnote is footnote 4 (p. 9).
- Discussion, p. 16. v5 adds the sentence on information display using "information of human accuracy before receiving AI [25, 32]".
- References. v5 adds [22] Li, Hartline, Shan, and Wu (2022), "Optimization of scoring rules".
- Appendix B, p. 23. v5 adds the note that feature x is included in the binary-adoption signals in Table 4 because the recommendations in Lai and Tan are binary.
- Figure placement differs, so page locations of figures differ between v4 and v5.
- INFERENCE: Claims that rest on assumption (1), on footnote 1, or on the wording of prior and posterior beliefs may depend on the version. Whether the proceedings version matches v4 or v5 is UNVERIFIED.

## 2. Coverage Log

SOURCE: 27 of 27 pages read cover to cover from the layout page-marked text, cross-checked with the reading-order text, with all 27 pages rendered and inspected as images.

| Unit | Pages | Read |
| --- | --- | --- |
| Title, authors, affiliations, arXiv stamp | 1 | yes |
| Abstract, CCS concepts, keywords, ACM reference format | 1 | yes |
| 1 Introduction | 1-2 | yes |
| 2 Formulating Assumptions for Studying Reliance | 3 | yes |
| 3 Definition of Reliance | 3-4 | yes |
| 3.1 Rational Decision-Maker | 4-5 | yes |
| 3.2 Behavioral Decision-Maker | 5-6 | yes |
| 4 Applying the Framework to AI Reliance Studies | 6-8 | yes |
| 5 Demonstration | 9 | yes |
| 5.1 On Human Prediction with Explanations and Predictions of Machine Learning Models (5.1.1, 5.1.2) | 9-10 | yes |
| 5.2 Does the Whole Exceed its Parts? (5.2.1, 5.2.2) | 10-13 | yes |
| 5.3 The Impact of Algorithmic Risk Assessments on Human Predictions and its Analysis via Crowdsourcing Studies (5.3.1, 5.3.2) | 13-15 | yes |
| 6 Discussion | 16-17 | yes |
| 6.1 Limitations | 17 | yes |
| Acknowledgments | 17 | yes |
| References [1]-[38] | 17-19 | yes |
| Appendix A The Algorithms for Calculations in the Framework (Algorithms 1-7) | 20-22 | yes |
| Appendix B Formalized Decision Tasks (Tables 2-5) | 23-24 | yes |
| Appendix C The Results of Demonstrations Using Discretized Signal Approximation (C.1, C.2, C.3) | 25-27 | yes |
| Footnotes 1-4 | 4, 8, 9 | yes |
| Table 1 | 3 | yes |
| Tables 2 and 3 | 23 | yes |
| Tables 4 and 5 | 24 | yes |
| Figure 1 | 6 | yes |
| Figure 2 | 10 | yes |
| Figure 3 | 11 | yes |
| Figure 4 | 12 | yes |
| Figure 5 | 13 | yes |
| Figure 6 | 14 | yes |
| Figure 7 | 15 | yes |
| Figure 8 | 25 | yes |
| Figure 9 | 26 | yes |
| Figure 10 | 27 | yes |
| Placeholder date line | 26 | yes |

Counts:
- Pages: 27 of 27.
- Main sections: 6 of 6 (Sections 1-6), with 12 of 12 numbered subsections (3.1, 3.2, 5.1, 5.1.1, 5.1.2, 5.2, 5.2.1, 5.2.2, 5.3, 5.3.1, 5.3.2, 6.1).
- Appendices: 3 of 3 (A-C), with subsections C.1-C.3.
- Units in the log: 34 of 34 read, counting front matter, references, footnotes, tables, and figures.
- Figures: 10 of 10. Tables: 5 of 5. Algorithms: 7 of 7. Footnotes: 4 of 4.
- Formal items: 4 numbered definitions, plus the displayed definitions of the rational baseline, rational benchmark, value of rational complementation, behavioral performance, mis-reliant rational benchmark, reliance loss, and discrimination loss, registered in Section 5.
- References: 38 of 38 listed.

## 3. Structural Reading and Outline

### 3.1 Classification

SOURCE: A conceptual and methodological paper with a formal framework and three reanalyses of published experiments. It defines reliance in statistical decision theory, derives benchmarks, and applies them to data from Lai and Tan [21], Bansal et al. [3], and Fogliato et al. [12].

### 3.2 What the work is about as a whole

SOURCE: The paper argues that the conventional definition of appropriate reliance, accepting the AI recommendation when it is correct and rejecting it when it is not, "lacks formal statistical grounding and can lead to contradictions" (p. 1, abstract). QUOTE: "We propose a formal definition of reliance, based on statistical decision theory, which separates the concepts of reliance as the probability the decision-maker follows the AI's recommendation from challenges a human may face in differentiating the signals and forming accurate beliefs about the situation." (p. 1). The framework compares observed performance with a rational baseline and a rational benchmark and splits the gap into reliance loss and discrimination loss (pp. 4-6).

### 3.3 Outline in order

1. SOURCE: Abstract (p. 1). States the problem with the conventional definition, the proposed definition, the framework, and the demonstrations.
2. SOURCE: 1 Introduction (pp. 1-2). Motivates AI-advised decision making by complementary performance, notes that human-AI teams often underperform the AI alone, states the conventional definition, gives the contradiction example, separates prior beliefs from posterior beliefs, objects that the conventional measure is binary, and previews the three demonstrations.
3. SOURCE: 2 Formulating Assumptions for Studying Reliance (p. 3). Two assumptions: the human has an inner model and makes their own prediction; the human consults the AI recommendation before deciding. Defines "human recommendation" as the human prediction before interaction with the AI recommendation.
4. SOURCE: 3 Definition of Reliance (pp. 3-4). Three roles: human recommender, AI recommender, decision-maker. Five elements of a decision task (Table 1). Definition 1 of the reliance level.
5. SOURCE: 3.1 Rational Decision-Maker (pp. 4-5). Derived binary-adoption task, rational baseline, rational benchmark, value of rational complementation, Definition 2 of the appropriate reliance level.
6. SOURCE: 3.2 Behavioral Decision-Maker (pp. 5-6). Behavioral performance, Definitions 3 and 4 of under-reliance and over-reliance, the mis-reliant rational benchmark, reliance loss, discrimination loss, and Figure 1.
7. SOURCE: 4 Applying the Framework to AI Reliance Studies (pp. 6-8). A hypothetical recidivism experiment, estimation of each quantity, upper and lower bounds for large signal spaces, and bootstrapping.
8. SOURCE: 5 Demonstration (pp. 9-15). Three reanalyses, each with experiment design and analysis, with payoff plots (Figures 2, 4, 6) and quantile and reliance plots (Figures 3, 5, 7).
9. SOURCE: 6 Discussion (pp. 16-17). Restates the contribution, relates it to strategy-graded reliance, contrasts payoff space with action space, discusses design implications, and states the scope of the three-role setup.
10. SOURCE: 6.1 Limitations (p. 17). Binary adoption may not suit continuous recommendation spaces; more fine-grained losses may exist.
11. SOURCE: Acknowledgments and References (pp. 17-19).
12. SOURCE: Appendix A (pp. 20-22). Algorithms 1-7.
13. SOURCE: Appendix B (pp. 23-24). Tables 2-5 formalizing the decision tasks.
14. SOURCE: Appendix C (pp. 25-27). Discretized-signal approximations of the three demonstrations, Figures 8-10.

### 3.4 Problems the work tries to solve

SOURCE:
- The conventional definition of appropriate reliance lacks formal statistical grounding and can lead to contradictions (pp. 1-2).
- The conventional definition confounds forming correct beliefs with choosing optimally given the observed information (p. 2).
- The conventional definition is binary and ignores how close the probabilities of being correct are (p. 2).
- Reliance measured in action space ignores payoff magnitudes (pp. 5, 16).
- Without benchmarks, studies have limited ability to judge how good reliance is (p. 16).

## 4. Interpretive Reading: Key Terms in the Authors' Own Definitions

| Term | Authors' definition or usage | Page | Label |
| --- | --- | --- | --- |
| AI-advised decision making | QUOTE: "a human decision-maker has access to the recommendation of an artificial intelligence (AI system) and can choose whether or not to follow it" | 1 | QUOTE |
| Complementary performance | QUOTE: "the human-AI team can outperform the AI or the human alone" | 1 | QUOTE |
| Appropriate reliance, conventional | QUOTE: "submitting the AI recommendation when it is correct and not submitting it when it is not correct" | 1 | QUOTE |
| Human recommendation | QUOTE: "We use human recommendation to refer to the human prediction prior to interaction with the AI recommendation." | 3 | QUOTE |
| Three roles | QUOTE: "a human recommender, an AI recommender, and a decision-maker" | 3 | QUOTE |
| Reliance level | Definition 1: the conditional probability that the decision-maker chooses the AI recommendation, conditional on the AI recommendation differing from the human recommendation | 4 | SOURCE |
| Derived binary-adoption decision task | A task that "limits the rational decision-maker to making a final decision by selecting between the human recommendation and the AI recommendation" | 4 | QUOTE |
| Rational benchmark | QUOTE: "the maximum payoff that can be expected from a behavioral decision-maker, i.e., the benchmark for complementary performance" | 4 | QUOTE |
| Rational baseline | QUOTE: "the maximum payoff that can be expected from the behavioral decision-maker when they must choose between always going with either the AI or the human recommender" | 4 | QUOTE |
| Value of rational complementation | QUOTE: "the expected improvement in payoff to a rational decision-maker that the joint human+AI setting provides over the better of either the AI or the human alone" | 4 | QUOTE |
| Appropriate reliance level | Definition 2: the rational decision-maker's reliance level on the AI, conditional on the recommendations differing | 5 | SOURCE |
| Behavioral performance | Expected score of the behavioral decision-maker's action | 5 | SOURCE |
| Under-reliance | Definition 3: behavioral reliance level below the appropriate reliance level | 5 | SOURCE |
| Over-reliance | Definition 4: behavioral reliance level above the appropriate reliance level | 5 | SOURCE |
| Mis-reliant rational benchmark | QUOTE: "the best score an decision-maker with a given reliance level" could attain with perfect perception of the relative probabilities | 6 | QUOTE |
| Reliance loss | QUOTE: "the loss from over- or under-relying on the AI, defined as (R − Rm )/Δ" | 6 | QUOTE, with the printed minus signs rendered as hyphens |
| Discrimination loss | QUOTE: "the loss from not accurately differentiating the instances where the AI is better than the human from the ones where the human is better than the AI, defined as (Rm − B)/Δ" | 6 | QUOTE, with the printed minus sign rendered as a hyphen |
| Strategy-graded reliance | Attributed to Fok and Weld: appropriate reliance determined from relative expected performance of the human and the AI | 16 | SOURCE |
| Outcome-graded reliance | Attributed to Fok and Weld: based on acceptance of AI advice conditioned on its post hoc correctness | 16 | SOURCE |
| Rational agent | Used in the captions of Figures 3, 5, and 7 for the rational decision-maker of the framework | 11, 13, 15 | SOURCE |

INFERENCE: The authors' "rational decision-maker" and "rational agent" are modeling constructs defined by expected payoff maximization under a scoring rule. They are attributed to the authors and carry no claim about minds.

## 5. Formal Register

SOURCE: Every item below was checked against the rendered page image. VISUAL TRANSCRIPTION marks a formula transcribed from the image. QUOTE marks caption or prose wording.

### 5.1 Assumptions, roles, and notation

- SOURCE: Assumption (1), p. 3: QUOTE: "The human has an inner model of the data-generating process that enables them to make their own prediction about each instance."
- SOURCE: Assumption (2), p. 3: QUOTE: "The human consults the AI recommendation prior to making their decision."
- SOURCE: Table 1, p. 3, "Notation for original decision task and derived binary-adoption decision task in our framework." VISUAL TRANSCRIPTION:
  minus Payoff-related state: original theta = ground truth y in Y; derived theta-hat = (y, y^H, y^AI).
  minus Data generating model: feature values x from feature space X; (x, y) ~ pi(X x Y); (x, y^H) ~ pi^H(X x Y); (x, y^AI) ~ pi^AI(X x Y).
  minus Action: original a in Y; derived a-hat in {0 = human, 1 = AI}.
  minus Signal: original v = {x, y^AI}; derived v-hat = {x, y^H, y^AI}.
  minus Scoring rule: original S(a, theta); derived S-hat(a-hat, theta-hat) = S(y^H, y) if a-hat = human, and S(y^AI, y) if a-hat = AI.
  minus SOURCE: The text introduces the five elements with the printed spelling "a data genertaing model" (p. 3).

### 5.2 Definitions

- Definition 1 (Reliance), p. 4. QUOTE: "The reliance level 𝛾 of any decision-maker on the AI is defined as the conditional probability". VISUAL TRANSCRIPTION: gamma = Pr[a = y^AI | y^AI != y^H]. QUOTE: "that the decision-maker chooses the AI recommendation, conditional on the AI recommendation". SOURCE: The prose before it says QUOTE: "the reliance level cannot be defined when the human makes the same recommendation as the AI." (p. 4).
- Definition 2, p. 5. QUOTE: "The appropriate reliance level 𝛾 𝑟 is the rational decision-maker's reliance level on the AI". VISUAL TRANSCRIPTION: gamma^r = Pr[a^r = 1 | y^AI != y^H]. QUOTE: "Note that the appropriate reliance level maximizes the expected score of the decision." (p. 5).
- Definition 3, p. 5. QUOTE: "When 𝛾 𝑏 < 𝛾 𝑟 , the behavioral decision-maker under-relies on the AI."
- Definition 4, p. 5. QUOTE: "When 𝛾 𝑏 > 𝛾 𝑟 , the behavioral decision-maker over-relies on the AI."

### 5.3 Benchmarks, baseline, and losses

- Rational baseline, p. 4. QUOTE: "The rational baseline is the expected performance of the rational decision-maker without access to the signal on a randomly chosen decision task from the experiment." VISUAL TRANSCRIPTION: R_empty = max over a-hat of E_{pi(theta-hat)}[S-hat(a-hat, theta-hat)] = max over a-hat of E_{pi(theta-hat)}[S(y^{a-hat}, y)]. SOURCE: "This is the better of the two scores achieved by the human alone and the AI alone." (p. 4).
- Rational benchmark, p. 4. QUOTE: "The rational benchmark is the expected performance of the rational decision-maker with the signal on a randomly chosen decision task from the experiment." VISUAL TRANSCRIPTION: R = max over a^r(.) of E_{pi(v-hat, theta-hat)}[S-hat(a^r(v-hat), theta-hat)]. SOURCE: The maximization index is printed as "ra(·)" under the display (p. 4), confirmed visually.
- Footnote 1, p. 4. QUOTE: "The expected performance of a rational decision-maker who has access to" y^H, y^AI, and x "is an upperbound on the behavioral decision-maker." QUOTE: "Though some explanations of 𝑦𝐴𝐼 may also be available to behavioral decision-maker, they are a garbling of 𝑥 and 𝑦𝐴𝐼 and won't change the rational decision-maker's action."
- SOURCE: P. 5: QUOTE: "The rational benchmark upperbounds the expected performance of any behavioral decision-maker in the experiment."
- Value of rational complementation, p. 5. QUOTE: "The value of rational complementation is the increase in payoff over the rational baseline when the rational decision-maker sees the signal." VISUAL TRANSCRIPTION: Delta = R minus R_empty. SOURCE: Normalized scores set the baseline to 0 and the benchmark to 1; the example comparison is (B_alpha minus B_beta)/Delta (p. 5).
- Behavioral performance, p. 5. VISUAL TRANSCRIPTION: B = E_{pi(v, a^b, theta)}[S(a^b, theta)].
- SOURCE: Motivation for payoff space, p. 5: QUOTE: "Simply evaluating the reliance level by comparing to the best reliance level ignores the close payoffs achieved by all reliance levels and leads to misleading conclusions."
- Mis-reliant rational benchmark, p. 6. QUOTE: "The expected score of a rational decision-maker with reliance level 𝛾:". VISUAL TRANSCRIPTION: R^m(gamma) = max over a^r(.) of E_{pi(v-hat, theta-hat)}[S-hat(a^r(v-hat), theta-hat)], subject to Pr[a^r = 1 | y^AI != y^H] = gamma. SOURCE: The maximization index is printed as "ra(·)" (p. 6), confirmed visually.
- Reliance loss, p. 6. VISUAL TRANSCRIPTION: (R minus R^m)/Delta.
- Discrimination loss, p. 6. VISUAL TRANSCRIPTION: (R^m minus B)/Delta. QUOTE: "Since Rm and B have the same reliance level and accept the same percentage of AI recommendations, the difference in the decisions of Rm and the decisions of B lies entirely in accepting the AI recommendations at different instances." (p. 6). QUOTE: "Rm always accepts the top 𝑥% AI recommendations ranked by performance advantage over human recommendations, but B may not." (p. 6).
- Figure 1, p. 6. VISUAL TRANSCRIPTION: a line from R_empty on the left through B and R^m to R on the right; the segment from B to R^m is labeled Discrimination loss, the segment from R^m to R is labeled Reliance loss, and the brace from R_empty to R is labeled Delta. QUOTE: "Fig. 1. An example of the composition of the quantities defined in our framework." SOURCE: QUOTE: "B must be equal to or lower than the rational benchmark R." QUOTE: "Rm must fall between B and R." (p. 6). QUOTE: "If B is higher than the rational baseline R∅" then "we say B fulfills the requirement of complementary performance." (p. 6).

### 5.4 Estimation (Section 4 and Appendix A)

- SOURCE: Hypothetical design, pp. 6-7: 200 humans, 20 trials each, two explanation conditions of 100, a first batch without AI and a second batch with AI, $0.5 per correct decision on the second batch, 4000 decision observations.
- SOURCE: Upper bound, p. 7: the rational benchmark computed on the empirical joint distribution, "treating the empirical distribution as the true data generating model". Called overfitting.
- SOURCE: Lower bound, pp. 7-8: coarsen the signal space into finite discrete signals, for example by k-means, and choose the number of clusters by cross-validation balancing expected payoff and generalization error.
- SOURCE: Posterior, p. 8. VISUAL TRANSCRIPTION: pi(theta-hat | v-hat) = pi(theta-hat, v-hat) / pi(v-hat).
- SOURCE: Mis-reliant rational benchmark estimation, p. 8: rank the signals in a participant's trials by the difference between the posterior expected payoff of the AI recommendation and that of the human recommendation, and accept the AI recommendation for the top gamma^b fraction.
- SOURCE: Uncertainty, p. 8: bootstrap. QUOTE: "For each iteration in bootstrapping, we sample from the 4000 observations, and run the four algorithms on the ratio of the sample."
- Footnote 2, p. 8. QUOTE: "When we estimate the joint behavior by a model, how good the estimates of behavioral performance are will depend on how well the model predicts the behavioral data."
- Footnote 3, p. 9. QUOTE: "We use the upper bound (overfit) method to approximate the rational benchmarks and the mis-reliant rational benchmark". QUOTE: "We confirmed our conclusions from this approach using the approximation of the rational benchmark with discretized signals in Appendix C."
- Footnote 4, p. 9. Supplementary materials with code and data at the OSF link printed there.
- Algorithm 1, Rational baseline, p. 20. VISUAL TRANSCRIPTION: for each action in {0, 1}, average S-hat(action, theta-hat) over rows; R_empty = max{payoff_0, payoff_1}.
- Algorithm 2, Calculating the empirical distribution, p. 20. VISUAL TRANSCRIPTION: count co-occurrences of theta-hat_i and v-hat_i and normalize.
- Algorithm 3, Discretizing signals using the cluster generated by K-means, p. 21.
- Algorithm 4, Rational benchmark, p. 21. VISUAL TRANSCRIPTION: for each row compute the posterior, choose action = argmax over a in {human, AI} of the posterior expected S-hat, add the realized payoff, and average.
- Algorithm 5, Behavioral performance, p. 21. VISUAL TRANSCRIPTION: draw the action from pi(a^b | theta, v); the payoff line is printed "payoff ← payoff + S(action, 𝜃));" with an extra closing parenthesis.
- Algorithm 6, Mis-reliant rational benchmark, p. 22. VISUAL TRANSCRIPTION: split data by participant; sort each participant's trials by the posterior payoff advantage of AI over human; compute gamma^b as a sum of indicators 1[a^b_j = y^AI_j & y^AI_j != y^H_j]; assign AI to the first gamma^b positions and human to the rest. INFERENCE: As printed, gamma^b is a count, while the assignment "{AI} j ∈ {1,...,𝛾 𝑏}" reads it as a count of positions; the indicator also omits the case where the behavioral action equals the AI recommendation while that recommendation equals the human recommendation, and it does not divide by the number of disagreement trials. Recorded as notation point P12, not resolved.
- Algorithm 7, Quantifying uncertainty, p. 22. VISUAL TRANSCRIPTION: for i in [T], sample D-tilde, compute the four quantities. The last call is printed "Mis-reliant rational baseline", and the rational baseline call passes pi(theta-hat), which Algorithm 1 does not list as an input. Recorded as P13.

### 5.5 Formalized decision tasks (Appendix B)

- Table 2, p. 23, hypothetical recidivism experiment. VISUAL TRANSCRIPTION: y in {0, 1}; signal v = {x, y^AI, e(y^AI)}; derived signal v-hat = {x, y^H, y^AI}; S(a, theta) = 0.5 x 1[a = theta].
- Table 3, p. 23, Bansal et al. [3]. VISUAL TRANSCRIPTION: y in {A, B, C, D}; S(a, theta) = 1[a = theta]. Caption printed "Table 3. Bansal et al. [3] decicion task under our framework." The derived action is printed "a ∈ {0 = human, 1 = AI}" without a hat.
- Table 4, p. 24, Lai and Tan [21]. VISUAL TRANSCRIPTION: y ~ Bernoulli(0.5); S(a, theta) = 1[a = theta]. SOURCE: Note on p. 23: QUOTE: "Note that the feature 𝑥 is included in the binary-adoption signals in Table 4 because 𝑦 𝐻 and 𝑦𝐴𝐼 in Lai and Tan [21] are both binary-valued, which makes the signal space too small to generate a meaningful benchmark."
- Table 5, p. 24, Fogliato et al. [12]. VISUAL TRANSCRIPTION: binary decision task a in {0, 1}; probabilistic decision task a in [0, 1]; S(a, theta) = 1 minus (a minus theta)^2, printed with a squared term; the derived scoring rule lines are printed with S-hat.

### 5.6 Theorems, propositions, lemmas

SOURCE: The paper states no theorems, propositions, lemmas, or corollaries. Its formal statements are Definitions 1-4 and the displayed definitions in Sections 5.3-5.5.

## 6. Reanalysis Register: Lai and Tan, Bansal et al., and Fogliato et al.

SOURCE: The paper reports its reanalyses in prose and in density plots. No table prints numeric payoff values, reliance levels, or loss values. The readings below record the authors' prose claims and visual readings of the plots. Visual readings are approximate and labeled VISUAL READING; they are not printed numbers.

### 6.1 Lai and Tan [21], Section 5.1 (pp. 9-11), Appendix C.2 (pp. 25-26)

| Id | Item | Record | Page | Label |
| --- | --- | --- | --- | --- |
| RA1 | Conditions | SOURCE: The text says Lai and Tan "proposed seven conditions" and then lists nine items: no information from the AI, only example-based explanation, only highlight-feature explanation, only heatmap explanation, only predicted label, predicted label with random heatmap explanation, predicted label with example-based explanation, predicted label with heatmap explanation, and predicted label with accuracy. The reanalysis uses "the five conditions including AI information". Figures 2 and 9 show five rows: No explanation, Random heatmap, Examples, Heatmap, Accuracy. | 9, 10, 26 | SOURCE, VISUAL READING |
| RA2 | Original conclusions | QUOTE: "AI-advised decisions were better when the AI system interfered more with the human decision-maker's process, and trust in the AI recommendation increased with more AI-based information." Ranking from worst to best: no predicted label, only predicted label, predicted label with random heatmap explanation, predicted label with example-based explanation, predicted label with heatmap explanation, predicted label with accuracy. | 9 | QUOTE, SOURCE |
| RA3 | Baseline dominance | QUOTE: "the rational baseline dominates almost all other quantities in our framework except the rational benchmark, including the behavioral performance and the mis-reliant rational benchmark across all explanation conditions" | 9 | QUOTE |
| RA4 | Small value of complementation | QUOTE: "the rational benchmark only improves marginally over the rational baseline, i.e., the rational decision-maker does not gain much from access to human recommendations" | 9 | QUOTE |
| RA5 | Design finding | QUOTE: "the experimental design was poorly suited for studying complementary performance, because the AI consistently outperforms the human." | 9 | QUOTE |
| RA6 | Loss comparison | QUOTE: "the condition with heatmap explanations and the condition directly providing model accuracy show similar reliance loss (Figure 2C) but the discrimination loss in the latter is smaller than the former." | 9 | QUOTE |
| RA7 | Figure 2 legend | VISUAL READING: pink "Rational baseline (human alone)", orange "Behavioral performance", blue "Mis-reliant benchmark", green "Rational baseline", black "Rational benchmark". The green rational baseline lies to the right of behavioral performance in every row, and the pink human-alone baseline lies to the left. Axis ticks run from 0.5 to 0.9. Annotation C: "The reliance loss between the explanation conditions is not signiﬁcantly different due to large uncertainty." | 10 | VISUAL READING |
| RA8 | Figure 3 | VISUAL READING: panel A plots the posterior payoff advantage of AI over human by signal quantile; it stays near 1 for about the first quarter of quantiles, falls to 0 before the midpoint, stays at 0 across a wide middle range, and drops to about -1 near the right end. Dashed lines mark "AI > Human" and "Human > AI". Panel B shows behavioral reliance levels for the five conditions, all centered well left of the right dashed line; the arrow labeled "The appropriate reliance level" spans between the two dashed lines. | 11 | VISUAL READING |
| RA9 | Appendix C.2 | QUOTE: "the rational baseline dominates all other quantities defined by our framework except the rational benchmark". QUOTE: "the explanations can improve the behavioral performance and the reliance, as shown in Figure 8C." Figure 9 is the Lai and Tan discretized plot (p. 26). | 25, 26 | QUOTE, SOURCE |

### 6.2 Bansal et al. [3], Section 5.2 (pp. 10-13), Appendix C.1 (p. 25)

| Id | Item | Record | Page | Label |
| --- | --- | --- | --- | --- |
| RA10 | Design | SOURCE: Four explanation conditions: no explanation, explanation for the most confident AI recommendation, explanations for the top-2, and adaptive top-1 or top-2; between subjects; tasks sentiment classification and LSAT; only LSAT analyzed. The AI's accuracy was controlled to be comparable to the humans'. | 10 | SOURCE |
| RA11 | Original conclusions | QUOTE: "AI-advised decision making achieved complementary performance (i.e., a higher payoff than expected of the human or AI alone), and presenting explanations to the human-AI team led to no observable performance improvements using null hypothesis significance testing (NHST) with 𝛼 = 0.05." The authors speculated that people over-relied on the AI when explanations were provided. | 11 | QUOTE, SOURCE |
| RA12 | Room for improvement | QUOTE: "despite the behavioral decision-makers achieving complementary performance, there is still considerable room for improvement" | 11 | QUOTE |
| RA13 | Above baseline, small share of benchmark | QUOTE: "The behavioral payoff surpasses the rational baseline, as shown in all rows representing different explanation conditions in Figure 4." QUOTE: "the behavioral decision-makers only improve a small proportion over the rational baseline (Figure 4)." | 12 | QUOTE |
| RA14 | NHST | QUOTE: "we corroborate the authors' conclusion that there are no significant improvements for explanation conditions over the no explanation condition." | 12 | QUOTE |
| RA15 | Reliance not main source | QUOTE: "despite the over-reliance shown by the original paper, poor reliance itself is not the main source of loss." QUOTE: "the behavioral decision-makers' reliance levels across all conditions are higher than the optimal reliance level in expectation represented by the rational benchmark" | 12 | QUOTE |
| RA16 | Reliance loss minor | QUOTE: "the mis-reliant rational benchmarks across all conditions are very close to the rational benchmark, such that reliance loss is very minor compared to the total behavioral losses." | 12 | QUOTE |
| RA17 | Discrimination loss main | QUOTE: "the behavioral decision-makers have substantially lower performance compared to the rational benchmark due to large discrimination loss (i.e., accepting the AI recommendations for the wrong instances)" | 12 | QUOTE |
| RA18 | Design suggestion | QUOTE: "explanations could give information on the joint distribution of AI recommendation and the ground truth, i.e., 𝜋 (𝑦𝐴𝐼 , 𝑦) rather than focusing on describing only the decision rule of AI, e.g., as in LIME [27] or SHAP [24]." | 13 | QUOTE |
| RA19 | Figure 4 | VISUAL READING: legend pink "Human alone", green "Rational baseline (AI alone)", orange "Behavioral performance", blue "Mis-reliant benchmark", black "Rational benchmark". Rows Explain-Top-1, Explain-Top-2, Adaptive, No explanation. In each row human alone is leftmost near 0.58, rational baseline near 0.65, behavioral performance near 0.68-0.70, and the mis-reliant and rational benchmarks near 0.86-0.88. Annotation A marks the value of rational complementation; C says reliance loss takes a small proportion; D says discrimination loss is the main source of loss. Axis ticks 0.6 to 0.9. | 12 | VISUAL READING |
| RA20 | Figure 5 | VISUAL READING: panel A falls from about 1 to 0 within the first third of quantiles, stays at 0 until near the right end, then drops below 0. Panel B shows behavioral reliance levels centered near the left dashed line at about 0.30, with the no explanation point slightly to its right. | 13 | VISUAL READING |
| RA21 | Appendix C.1 | QUOTE: "the results also show considerable room for improvement to achieve to the rational benchmark, as shown in Figure 8A and B." QUOTE: "the reliance loss is modest to the behavioral loss, while the discrimination loss is the main source of loss, as shown in Figure 8C and D." | 25 | QUOTE |

### 6.3 Fogliato et al. [12], Section 5.3 (pp. 13-15), Appendix C.3 (p. 26)

| Id | Item | Record | Page | Label |
| --- | --- | --- | --- | --- |
| RA22 | Design | SOURCE: Anchoring versus non-anchoring; anchoring participants see the question with the AI recommendation; non-anchoring participants predict before seeing it and then revise. Reports a probability from 0 to 100% and a binary choice. | 14 | SOURCE |
| RA23 | Original conclusions | SOURCE: The reported probability did not uniformly map to the binary decision; no clear differences between anchoring and no anchoring on accuracy, false positive rate, false negative rate, positive predicted values, or AUC. | 14 | SOURCE |
| RA24 | Probability versus binary | QUOTE: "people are better at the probability task than the decision task." QUOTE: "the behavioral performance for the probability task is much higher than the behavioral performance for the binary decision task (Figure 6)." | 14 | QUOTE |
| RA25 | Human only baseline | QUOTE: "the behavioral performance is higher than the performance of the human only baseline in the probabilistic task while they perform similarly in the decision task, as shown in Figure 6B." | 14 | QUOTE |
| RA26 | Baselines differ by condition | QUOTE: "the rational baselines and the rational benchmarks differ for each task between the anchoring and the no anchoring conditions, suggesting a need to reconsider Fogliato et al. [12]'s conclusion about the similarity between anchoring and no anchoring." QUOTE: "the rational baseline in the anchoring condition is slightly higher than in the non-achoring condition." | 15 | QUOTE |
| RA27 | Relative performance | QUOTE: "the behavioral decision-makers have better relative performance in the non-anchoring condition than the anchoring condition when compared to the rational baseline and the rational benchmark." | 15 | QUOTE |
| RA28 | Reliance closer without anchoring | QUOTE: "the behavioral decision-makers' reliance is closer to the appropriate reliance under the non-anchoring condition than the anchoring condition in both tasks." QUOTE: "the reliance loss" is "lower for the no anchoring condition, while the discrimination loss" is "slightly higher." | 15 | QUOTE |
| RA29 | Figure 6 | VISUAL READING: legend pink "Human alone", orange "Behavioral performance", blue "Mis-reliant benchmark", green "Rational baseline (AI alone)", black "Rational benchmark". Binary task rows lie between about 0.55 and 0.68; probabilistic task rows lie between about 0.72 and 0.83. Annotation C: "The non-anchoring condition has less reliance loss than the anchoring condition." Axis ticks 0.55 to 0.80. | 14 | VISUAL READING |
| RA30 | Figure 7 | VISUAL READING: binary task panel A falls to 0 near quantile 0.28 and stays at 0 until near 0.9; the appropriate reliance arrow spans that interval; behavioral reliance points lie left of about 0.25. Probabilistic panel A declines smoothly and crosses 0 near 0.5; behavioral points lie near 0.2, left of the appropriate reliance line. | 15 | VISUAL READING |
| RA31 | Appendix C.3 | QUOTE: "the behavioral performance exceeds the performance of human predictions in the probabilistic decision task while acts the same in the binary decision task (Figure 8B)." QUOTE: "the anchoring effect condition can improve the reliance loss over the non-anchoring effect condition, as shown in Figure 8C." Figure 10 is the Fogliato discretized plot, and its annotation C reads "The non-anchoring condition has less reliance loss than the anchoring condition." | 26, 27 | QUOTE, VISUAL READING |
| RA32 | Appendix C summary | QUOTE: "All the conclusions analyzed under the results of approximation using discretized signals corroborate with the conclusions we get in Section 5." | 25 | QUOTE |

Counts: 32 reanalysis items (RA1-RA32): Lai and Tan 9, Bansal et al. 12, Fogliato et al. 10, appendix summary 1.

## 7. Argument Structure

1. SOURCE: Premise. AI-advised decision making is preferred to retain human control, and its motivation is complementary performance, yet teams often underperform the AI alone (p. 1).
2. SOURCE: Target. Appropriate reliance is "typically defined as submitting the AI recommendation when it is correct and not submitting it when it is not correct" (p. 1).
3. SOURCE: Objection. That definition lacks formal statistical grounding and leads to contradictions: a team that beats the human but not the AI is read as under-relying, while studies find the loss comes from accepting inaccurate recommendations, read as over-reliance (p. 2).
4. SOURCE: Diagnosis. The definition confounds prior beliefs about the probability that the AI is correct with the optimal choice given observed information, and it is binary (p. 2).
5. SOURCE: Proposal. Define reliance as the probability of following the AI recommendation, conditional on disagreement, and evaluate errors in payoff space against a rational benchmark and baseline (pp. 2, 4-5).
6. SOURCE: Construction. The appropriate reliance level is the rational decision-maker's reliance level; under-reliance and over-reliance are defined relative to it; the mis-reliant rational benchmark separates reliance loss from discrimination loss (pp. 5-6).
7. SOURCE: Application. Estimate the quantities from experimental data, with upper and lower bounds when signals are nearly unique and bootstrap uncertainty (pp. 6-8).
8. SOURCE: Demonstration. In Lai and Tan, the design leaves little room for complementary performance (p. 9). In Bansal et al., complementary performance is achieved but far from the benchmark, and discrimination loss, not reliance loss, is the main source (pp. 11-12). In Fogliato et al., probability reports outperform binary decisions, and non-anchoring shows lower reliance loss (pp. 14-15).
9. SOURCE: Conclusion. Benchmarks let researchers locate the upper bound of complementary performance and separate sources of behavioral loss (p. 16). The authors qualify that actions improving one loss will likely affect the other (p. 16), and that the binary-adoption formalization may not suit continuous recommendations (p. 17).

## 8. Claim Table

SOURCE: "Solved or unsolved" records whether the authors treat the problem addressed by the claim as settled in the paper. It is not an evaluation.

| Id | Claim | Verbatim quotation | Page | Evidence | Warrant | Qualifier | Solved or unsolved |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | The conventional definition of appropriate reliance lacks formal statistical grounding and can lead to contradictions. | "the current definition of appropriate reliance used in such research lacks formal statistical grounding and can lead to contradictions" | 1 | Contradiction example: teams that beat the human but not the AI read as under-reliance, while studies locate loss in accepting wrong AI recommendations | Accepting correct advice and rejecting incorrect advice mixes belief formation with choice | "can lead to" | Treated as established by the example |
| C2 | Human-AI teams often underperform the AI alone. | "many studies have shown that human-AI teams under-perform the AI alone in tasks" | 1 | Citations [3, 4, 6, 14, 18, 20, 21, 30] | Prior empirical studies | "many studies" | Reported from literature |
| C3 | The conventional definition confounds two challenges. | "confounds two challenges a human may face in an AI-advised decision-making: that of forming correct beliefs about the probability that the AI is correct (i.e., prior beliefs)" | 2 | Contrast of remedies: accuracy on held-out data versus cognitive forcing or display design | Different sources of error call for different remedies | none stated | Treated as established |
| C4 | Without separation, analysis may misinterpret poor results. | "Without a definition that allows separation of different sources of performance loss, the analysis might misinterpret the reasons behind seemingly poor experiment results" | 2 | Examples of follow-up actions | Misattributed causes lead to less relevant remedies | "might" | Treated as a risk |
| C5 | The conventional definition is binary and misses payoff differences. | "Another issue with the conventional definition of appropriate reliance is that it is a binary measure." | 2 | Cases A and B, similar versus very different probabilities | Over-reliance matters more when probabilities differ greatly | "Intuitively" | Treated as established |
| C6 | Reliance should be characterized in a continuous payoff space. | "We argue that the concept of reliance should be characterized within a continuous payoff space to allow for more fine-grained assessment." | 2 | Argument from C5 | Payoff space measures how big an error is | none stated | Proposal carried out in Sections 3-5 |
| C7 | The framework rests on two assumptions. | "The human consults the AI recommendation prior to making their decision." | 3 | Section 2 | Without them reliance is hard to conceive, and the human's own prediction enables the benchmark | none stated | Assumed |
| C8 | Reliance is a conditional probability defined only when recommendations differ. | "the reliance level cannot be defined when the human makes the same recommendation as the AI." | 4 | Definition 1 | When recommendations agree, following either gives the same action | none stated | Defined |
| C9 | The rational benchmark is the benchmark for complementary performance. | "the benchmark for complementary performance" | 4 | Definition of rational benchmark | A rational Bayesian decision-maker who perfectly perceives the information | Footnote 1 calls it an upper bound | Defined |
| C10 | The rational baseline is the minimum threshold for complementary performance. | "The rational baseline represents the minimum threshold for achieving complementary performance, i.e., the baseline for complementary performance." | 4 | Better of human alone and AI alone | Without signals only prior beliefs are available | none stated | Defined |
| C11 | The value of rational complementation scales comparisons. | "The value of rational complementation provides a scale for comparing expected performance" | 5 | Normalization example | Lift from access to signals | none stated | Defined |
| C12 | The appropriate reliance level maximizes expected score. | "Note that the appropriate reliance level maximizes the expected score of the decision." | 5 | Definition 2 | Rational choice | none stated | Defined |
| C13 | Comparing reliance levels alone can mislead when payoffs are close. | "Simply evaluating the reliance level by comparing to the best reliance level ignores the close payoffs achieved by all reliance levels and leads to misleading conclusions." | 5 | Extreme case where both recommenders are uninformative | Equal payoffs make reliance levels equivalent | "extreme case" | Treated as established |
| C14 | Behavioral loss splits into reliance loss and discrimination loss. | "We separate the behavioral decision-maker's loss in score into two sources: loss from mis-reliance, and what we term discrimination loss" | 5 | Mis-reliant rational benchmark | Same reliance level isolates differences in which instances receive the AI recommendation | Limitations note more fine-grained losses may exist (p. 17) | Defined; finer split left open |
| C15 | Reliance loss is measured in payoff space. | "We measure reliance loss in payoff space rather than assessing the deviation from the optimal reliance level." | 6 | Contrast with action space | Payoff accounts for how big an error is | none stated | Defined |
| C16 | The rational benchmark can be bounded when signals are nearly unique. | "We approximate the rational benchmark by designing an upperbound and a lowerbound." | 7 | Overfitting argument; discretization argument | Empirical best response overfits; discretization can only decrease expected performance | Lower bound needs cross-validation | Treated as solved by approximation |
| C17 | The demonstrations use the upper bound method. | "We use the upper bound (overfit) method to approximate the rational benchmarks and the mis-reliant rational benchmark" | 9 | Footnote 3; Appendix C | Conclusions confirmed with discretized signals | none stated | Treated as checked |
| C18 | In Lai and Tan the rational baseline dominates behavioral performance. | "the rational baseline dominates almost all other quantities in our framework except the rational benchmark" | 9 | Figure 2 | AI consistently outperforms the human | "almost all" | Treated as shown |
| C19 | The Lai and Tan design was poorly suited for studying complementary performance. | "These findings suggest that the experimental design was poorly suited for studying complementary performance, because the AI consistently outperforms the human." | 9 | Figure 2A | Small gap between baseline and benchmark | "suggest" | Treated as shown |
| C20 | Accuracy information reduces discrimination loss relative to heatmap explanations. | "the discrimination loss in the latter is smaller than the former" | 9 | Figure 2 | Accuracy informs the joint distribution of AI recommendation and ground truth | "presumably" (p. 10) | Suggested |
| C21 | In Bansal et al. there is considerable room for improvement despite complementary performance. | "there is still considerable room for improvement, shown as the distance between the behavioral performance and the rational benchmark (Figure 4A and B)." | 11-12 | Figure 4 | Benchmark upper bounds performance | none stated | Treated as shown |
| C22 | Explanations gave no significant improvement in Bansal et al. | "we corroborate the authors' conclusion that there are no significant improvements for explanation conditions over the no explanation condition." | 12 | NHST as in the original study | Same test | none stated | Treated as corroborated |
| C23 | In Bansal et al. poor reliance is not the main source of loss. | "poor reliance itself is not the main source of loss." | 12 | Figure 4C | Mis-reliant benchmarks close to the rational benchmark | "in expectation" | Treated as shown |
| C24 | Discrimination loss is the main source of loss in Bansal et al. | "due to large discrimination loss (i.e., accepting the AI recommendations for the wrong instances), as shown in Figure 4D." | 12 | Figure 4D | Low reliance loss | none stated | Treated as shown |
| C25 | Explanations could target discrimination rather than overall trust. | "this could suggest that the explanations be designed specifically to help users distinguish the intance where the AI is expected to succeed from those where the AI is expected to fail" | 12 | Low reliance loss with large discrimination loss | Design should address the larger loss | "could suggest" | Suggested |
| C26 | People are better at the probability task than the binary decision task in Fogliato et al. | "we find that people are better at the probability task than the decision task." | 14 | Figure 6, same payoff scale | Proper scoring rule for probabilities | none stated | Treated as shown |
| C27 | Anchoring and non-anchoring differ in baselines and benchmarks. | "suggesting a need to reconsider Fogliato et al. [12]'s conclusion about the similarity between anchoring and no anchoring." | 15 | Figure 6A | Absolute performance can mislead when baselines differ | "suggesting" | Treated as shown |
| C28 | Reliance is closer to appropriate under non-anchoring. | "the behavioral decision-makers' reliance is closer to the appropriate reliance under the non-anchoring condition than the anchoring condition in both tasks." | 15 | Figure 6C | Reliance loss lower for no anchoring | none stated | Treated as shown; C.3 wording differs (T2) |
| C29 | Deciding alone first can improve reliance but not necessarily discrimination. | "can improve their reliance, but not necessarily help them distinguish between the signals" | 15 | Figure 6C | Discrimination loss slightly higher | "not necessarily" | Suggested |
| C30 | The framework identifies the upper bound of complementary performance. | "our work enables researchers to identify the upper-bound of complementary performance and how far the human-AI team is from this optimal attainable performance.context" | 16 | Benchmarks | Rational benchmark | none stated | Treated as contributed |
| C31 | The paper defines strategy-guided reliance unambiguously. | "We unambigously define strategy-guided reliance and show how to calculate optimal reliance and disentangle sources of behavioral loss." | 16 | Relation to Fok and Weld | Decision theoretic definition | none stated | Treated as contributed |
| C32 | Prior work evaluated reliance in action space only. | "Our framework enables evaluating reliance in payoff space, in contrast to prior work which has evaluated reliance in action space only [3, 28, 35]." | 16 | Citations | Action space neglects payoff sensitivity | none stated | Treated as contributed |
| C33 | Actions on one loss likely affect the other. | "in practice actions taken to improve one form of loss will likely affect the other." | 16 | Authors' concession | Losses are linked in behavior | "likely" | Qualified |
| C34 | The framework applies when the human recommender and decision-maker are the same person. | "Our framework can be applied to situations where the human is both making a recommendation and making the final decision" | 17 | Three-role setup | Roles can coincide | Without constraints, ignoring or anchoring on the AI causes inaccurate measurement | Qualified |
| C35 | Binary adoption may not suit continuous recommendations. | "this may not be suitable for every real world case." | 17 | Regression example | Final decision may differ from both recommendations | "may" | Unsolved; future work |
| C36 | Discrimination loss has two possible causes. | "discrimination loss can be caused by two possible reasons: misidentifying the probability that the AI is correct or misidentifying the probability that the human is correct." | 17 | Limitations | Different remedies | none stated | Unsolved; future work |
| C37 | Discretized approximations corroborate Section 5. | "All the conclusions analyzed under the results of approximation using discretized signals corroborate with the conclusions we get in Section 5." | 25 | Figures 8-10 | Lower bound approximation | none stated | Treated as checked |

Counts: 37 claims (C1-C37).

## 9. Full Reference List with Verification Status

SOURCE: 38 entries, pp. 17-19, transcribed from the rendered pages. Verification used Crossref (API or DOI content negotiation, which returns Crossref metadata), the arXiv API, and OpenAlex as a secondary check. VERIFIED means title and authors matched a Crossref or arXiv record. Notes record differences between the printed entry and the record.

| Ref | Entry as printed (short form) | Page | Identifier found | Status | Notes |
| --- | --- | --- | --- | --- | --- |
| [1] | Ashoori and Weisz. 2019. In AI We Trust? Factors That Influence Trustworthiness of AI-infused Decision-Making Processes. arXiv:1912.02675 | 17 | arXiv:1912.02675 | VERIFIED (arXiv) | Title and authors match. |
| [2] | Bansal, Nushi, Kamar, Weld, Lasecki, and Horvitz. 2019. Updates in Human-AI Teams. AAAI 33(01), 2429-2437. DOI 10.1609/aaai.v33i01.33012429 | 17 | DOI 10.1609/aaai.v33i01.33012429 | VERIFIED (Crossref) | Match. |
| [3] | Bansal, Wu, Zhou, Fok, Nushi, Kamar, Ribeiro, and Weld. 2021. Does the Whole Exceed its Parts? CHI '21, Article 81, 16 pages. DOI 10.1145/3411764.3445717 | 17 | DOI 10.1145/3411764.3445717 | VERIFIED (Crossref) | Match. |
| [4] | Buçinca, Lin, Gajos, and Glassman. 2020. Proxy tasks and subjective measures can be misleading in evaluating explainable AI systems. IUI '20, 454-464. DOI 10.1145/3377325.3377498 | 17 | DOI 10.1145/3377325.3377498 | VERIFIED (Crossref) | Match. |
| [5] | Buçinca, Malaya, and Gajos. 2021. To trust or to think. PACM HCI 5, CSCW1, 1-21. | 17 | DOI 10.1145/3449287 | VERIFIED (Crossref) | Crossref title is the main title only; the printed subtitle matches OpenAlex. |
| [6] | Bussone, Stumpf, and O'Sullivan. 2015. The Role of Explanations on Trust and Reliance in Clinical Decision Support Systems. ICHI, 160-169. DOI 10.1109/ICHI.2015.26 | 17 | DOI 10.1109/ICHI.2015.26 | VERIFIED (Crossref) | Match. |
| [7] | Chen, Johnson, Topin, Plumb, and Talwalkar. 2022. Use-case-grounded simulations for explanation evaluation. NeurIPS 35, 1764-1775. | 17 | DOI 10.52202/068431-0129 | VERIFIED (Crossref) | Match. |
| [8] | Chen, Liao, Vaughan, and Bansal. 2023. Understanding the role of human intuition on reliance in human-AI decision-making with explanations. PACM HCI 7, CSCW2, 1-32. | 17 | DOI 10.1145/3610219 | VERIFIED (Crossref) | Match. |
| [9] | Chouldechova. 2017. Fair prediction with disparate impact. Big data 5(2), 153-163. | 18 | DOI 10.1089/big.2016.0047 | VERIFIED (Crossref) | Match. |
| [10] | Dressel and Farid. 2018. The accuracy, fairness, and limits of predicting recidivism. Science advances 4(1), eaao5580. | 18 | DOI 10.1126/sciadv.aao5580 | VERIFIED (Crossref) | Match. |
| [11] | Feng and Boyd-Graber. 2019. What can AI do for me? IUI '19, 229-239. DOI 10.1145/3301275.3302265 | 18 | DOI 10.1145/3301275.3302265 | VERIFIED (Crossref) | Match. |
| [12] | Fogliato, Chouldechova, and Lipton. 2021. The impact of algorithmic risk assessments on human predictions and its analysis via crowdsourcing studies. PACM HCI 5, CSCW2, 1-24. | 18 | DOI 10.1145/3479572 | VERIFIED (Crossref) | Match. |
| [13] | Fok and Weld. 2023. In Search of Verifiability. arXiv preprint arXiv:2305.07722. | 18 | arXiv:2305.07722 | VERIFIED (arXiv) | arXiv title and authors match. OpenAlex also lists an AI Magazine version, 45(3), 317-332, 2024. |
| [14] | Green and Chen. 2019. The principles and limits of algorithm-in-the-loop decision making. PACM HCI 3, CSCW, 1-24. | 18 | DOI 10.1145/3359152 | VERIFIED (Crossref) | Match. |
| [15] | Hase and Bansal. 2020. Evaluating explainable AI: Which algorithmic explanations help users predict model behavior? arXiv preprint arXiv:2005.01831. | 18 | arXiv:2005.01831; DOI 10.18653/v1/2020.acl-main.491 | VERIFIED (arXiv and Crossref) | Cited as an arXiv preprint; also published at ACL 2020, 5540-5552. |
| [16] | Hoff and Bashir. 2015. Trust in automation. Human factors 57(3), 407-434. | 18 | DOI 10.1177/0018720814547570 | VERIFIED (Crossref) | Crossref issued year is 2014 (online first); printed year 2015 matches volume 57. |
| [17] | Horne, Nevo, O'Donovan, Cho, and Adalı. 2019. Rating reliability and bias in news articles. ICWSM 13, 247-256. | 18 | DOI 10.1609/icwsm.v13i01.3226 | VERIFIED (Crossref) | Match. |
| [18] | Jacobs, Pradier, McCoy Jr, Perlis, Doshi-Velez, and Gajos. 2021. How machine-learning recommendations influence clinician treatment selections. Translational psychiatry 11(1), 108. | 18 | DOI 10.1038/s41398-021-01224-x | VERIFIED (Crossref via DOI content negotiation) | Match. |
| [19] | Jiang, Kim, Guan, and Gupta. 2018. To trust or not to trust a classifier. NeurIPS 31. | 18 | arXiv:1805.11783 | VERIFIED (arXiv) | arXiv title and authors match; OpenAlex lists NeurIPS 31, 5541-5552. |
| [20] | Kononenko. 2001. Machine learning for medical diagnosis. Artificial Intelligence in medicine 23(1), 89-109. | 18 | DOI 10.1016/S0933-3657(01)00077-X | VERIFIED (Crossref) | Match. |
| [21] | Lai and Tan. 2019. On human predictions with explanations and predictions of machine learning models: A case study on deception detection. FAT*, 29-38. | 18 | DOI 10.1145/3287560.3287590 | VERIFIED (Crossref) | Match. |
| [22] | Li, Hartline, Shan, and Wu. 2022. Optimization of scoring rules. EC '22, 988-989. | 18 | DOI 10.1145/3490486.3538338 | VERIFIED (Crossref) | Match. Added in v5. |
| [23] | Liu, Lai, and Tan. 2021. Understanding the effect of out-of-distribution examples and interactive explanations on human-ai decision making. PACM HCI 5, CSCW2, 1-45. | 18 | DOI 10.1145/3479552 | VERIFIED (Crossref) | Match. |
| [24] | Lundberg and Lee. 2017. A Unified Approach to Interpreting Model Predictions. NeurIPS 30, 4765-4774. | 18 | arXiv:1705.07874 | VERIFIED (arXiv) | arXiv title and authors match. |
| [25] | Ma, Lei, Wang, Zheng, Shi, Yin, and Ma. 2023. Who should i trust: Ai or myself? CHI '23, 1-19. | 18 | DOI 10.1145/3544548.3581058 | VERIFIED (Crossref) | Match. |
| [26] | Ott, Choi, Cardie, and Hancock. 2011. Finding deceptive opinion spam by any stretch of the imagination. arXiv preprint arXiv:1107.4557. | 18 | arXiv:1107.4557 | VERIFIED (arXiv) | arXiv title and authors match; arXiv journal reference gives ACL 2011, 309-319. |
| [27] | Ribeiro, Singh, and Guestrin. 2016. "Why should i trust you?" Explaining the predictions of any classifier. KDD, 1135-1144. | 18 | DOI 10.1145/2939672.2939778 | VERIFIED (Crossref) | Match. |
| [28] | Schemmer, Kuehl, Benz, Bartos, and Satzger. 2023. Appropriate reliance on AI advice: Conceptualization and the effect of explanations. IUI, 410-422. | 18 | DOI 10.1145/3581641.3584066 | VERIFIED (Crossref) | Match. |
| [29] | Schoeffer, Jakubik, Voessing, Kuehl, and Satzger. 2023. On the Interdependence of Reliance Behavior and Accuracy in AI-Assisted Decision-Making. arXiv preprint arXiv:2304.08804. | 18 | arXiv:2304.08804; DOI 10.3233/FAIA230074 | VERIFIED (Crossref) | The current arXiv record carries the later title "AI Reliance and Decision Quality: Fundamentals, Interdependence, and the Effects of Interventions" and a journal reference to JAIR 82 (2025), 471-501. The printed title matches the 2023 Frontiers in Artificial Intelligence and Applications record. |
| [30] | Vaccaro and Waldo. 2019. The effects of mixing machine learning and human judgment. Commun. ACM 62(11), 104-110. | 18 | DOI 10.1145/3359338 | VERIFIED (Crossref) | Match. |
| [31] | Wang, Yang, Abdul, and Lim. 2019. Designing theory-driven user-centric explainable AI. CHI '19, 1-15. | 18 | DOI 10.1145/3290605.3300831 | VERIFIED (Crossref) | Match. |
| [32] | Wang, Lu, and Yin. 2022. Will you accept the AI recommendation? WWW '22, 1697-1708. | 18 | DOI 10.1145/3485447.3512240 | VERIFIED (Crossref) | Match. |
| [33] | Wang and Yin. 2021. Are explanations helpful? IUI, 318-328. | 18 | DOI 10.1145/3397481.3450650 | VERIFIED (Crossref) | Match. |
| [34] | Wu, Guo, Mamakos, Hartline, and Hullman. 2023. The Rational Agent Benchmark for Data Visualization. arXiv preprint arXiv:2304.03432. | 18 | arXiv:2304.03432 | VERIFIED (arXiv) | arXiv spells the third author "Michails Mamakos", as printed. OpenAlex lists an IEEE TVCG version, 30(1), 338-347, with "Michalis Mamakos". |
| [35] | Yang, Huang, Scholtz, and Arendt. 2020. How do visual explanations foster end users' appropriate trust in machine learning? IUI, 189-201. | 18 | DOI 10.1145/3377325.3377480 | VERIFIED (Crossref) | Match. |
| [36] | Yin, Vaughan, and Wallach. 2019. Understanding the effect of accuracy on trust in machine learning models. CHI '19, 1-12. | 19 | DOI 10.1145/3290605.3300509 | VERIFIED (Crossref) | Match. |
| [37] | Yu, Berkovsky, Conway, Taib, Zhou, and Chen. 2016. Trust and reliance based on system accuracy. UMAP '16, 223-227. | 19 | DOI 10.1145/2930238.2930290 | VERIFIED (Crossref) | Match. |
| [38] | Zhang, Liao, and Bellamy. 2020. Effect of confidence and explanation on accuracy and trust calibration in AI-assisted decision making. FAT* '20, 295-305. | 19 | DOI 10.1145/3351095.3372852 | VERIFIED (Crossref) | Match. |

Counts: 38 of 38 listed; 38 VERIFIED; 0 UNVERIFIED. Version notes: [13], [15], [26], [29], and [34] are cited as arXiv preprints and have later or parallel published versions.

## 10. Scope Flags

- S1. SOURCE: The framework assumes access to the human's own prediction before interaction with the AI recommendation (p. 3). Studies without that measurement fall outside the stated assumptions.
- S2. SOURCE: The derived task limits the final decision to selecting between the human recommendation and the AI recommendation (p. 4). The authors note this may not suit continuous recommendation spaces (p. 17).
- S3. SOURCE: The reliance level is undefined when the human and AI recommendations agree (p. 4).
- S4. SOURCE: The rational benchmark is computed with access to y^H, y^AI, and x; explanations are treated as a garbling of x and y^AI (footnote 1, p. 4).
- S5. SOURCE: The demonstrations use the upper bound (overfit) approximation (footnote 3, p. 9). Appendix C reports the discretized approximation.
- S6. SOURCE: Only the LSAT task of Bansal et al. is analyzed (p. 10).
- S7. SOURCE: Only five Lai and Tan conditions are analyzed (p. 9).
- S8. SOURCE: Results are bootstrap distributions shown as densities; no numeric estimates are printed in tables (pp. 10-15, 25-27).
- S9. SOURCE: The authors concede that actions improving one loss will likely affect the other (p. 16).
- S10. SOURCE: The three-role setup can coincide in one person, but ignoring or anchoring on the AI causes inaccurate measurement (p. 17).
- S11. SOURCE: Only two losses are identified; finer losses may exist (p. 17).
- S12. SOURCE: The reanalyzed data were provided by the original authors (p. 17).
- S13. SOURCE: v5 differs from v4 in assumption (1), footnote 1, and introduction wording (Section 1.1). Proceedings differences are UNVERIFIED.
- S14. SOURCE: Every page carries the footer "Manuscript submitted to ACM", including v5 posted in September 2025.
- S15. INFERENCE: The rational decision-maker is a normative benchmark defined by expected payoff; it is not a description of a human or machine mind.
- S16. SOURCE: The scoring rules differ across studies: 0.5 times correctness in Table 2 (p. 23), correctness in Tables 3 and 4 (pp. 23-24), and 1 minus (a minus theta)^2 in Table 5 (p. 24). Payoff values are therefore not on one common scale across studies.
- S17. SOURCE: The paper's "trust" language appears in reporting the original studies, for example "trust in the AI recommendation increased" (p. 9). The framework itself measures reliance level.
- S18. SOURCE: Lab results cited in Section 13 are in-silico results about small Boolean models, with a validation gap to real organizations.

Counts: 18 scope flags (S1-S18).

## 11. Tensions, Passages to Test, and Printed Slips

### 11.1 Tensions and passages to test

- T1. Appendix C figure references. C.2 (Lai and Tan) says "as shown in Figure 8A" and "as shown in Figure 8C" (p. 25). C.3 (Fogliato et al.) says "(Figure 8B)", "as shown in Figure 8A", and "as shown in Figure 8C" (p. 26). The caption reads "Fig. 8. Estimated payoffs of the experiment data in Bansal et al. [3]." (p. 25). Figure 9 is captioned "Estimated payoffs of the experiment data in Lai and Tan [21]." (p. 26), and Figure 10 "Estimated payoffs of the experiment data in Fogliato et al. [12]." (p. 27). INFERENCE: The references in C.2 and C.3 point to the Bansal figure. The same references appear in v2, v3, and v4; v1 used Figure 5 for all three. Not resolved.
- T2. Anchoring and reliance loss. P. 15: the reliance loss "is lower for the no anchoring condition". Figure 6 annotation C: "The non-anchoring condition has less reliance loss than the anchoring condition." (p. 14). C.3: "the anchoring effect condition can improve the reliance loss over the non-anchoring effect condition, as shown in Figure 8C." (p. 26). Figure 10 annotation C repeats the non-anchoring wording (p. 27). Not resolved.
- T3. Appropriate reliance as a point or a span. Definition 2 defines a single probability (p. 5). Figures 3, 5, and 7 label "The appropriate reliance level" with an arrow spanning the interval between the dashed lines "AI > Human" and "Human > AI" (pp. 11, 13, 15). To test: whether ties create a range of payoff-maximizing reliance levels.
- T4. Over-reliance wording in Bansal et al. P. 12 says "despite the over-reliance shown by the original paper" and that behavioral reliance levels "are higher than the optimal reliance level". Figure 5B places the behavioral points near the left dashed line (p. 13, visual reading). To test against the plotted intervals.
- T5. Lai and Tan condition count. "proposed seven conditions" is followed by nine listed items, and "five conditions including AI information" are analyzed (p. 9).
- T6. Explanations and reliance in Lai and Tan. C.2 says "the explanations can improve the behavioral performance and the reliance, as shown in Figure 8C." (p. 25). Figure 2 annotation C says "The reliance loss between the explanation conditions is not signiﬁcantly different due to large uncertainty." (p. 10). To test whether these statements concern the same quantity.
- T7. Assumption (1) across versions. v5 drops the v4 clause "prior to seeing the AI recommendation for that instance" (Section 1.1). To test whether the benchmark requires the prediction to precede exposure to the AI.
- T8. Strategy terms. P. 16 uses "strategy-graded reliance" for Fok and Weld and "strategy-guided reliance" for the authors' own definition in the same paragraph.
- T9. Complementarity criterion. P. 6 says B fulfills complementary performance if it exceeds the rational baseline. P. 9 finds the baseline dominates behavioral performance in Lai and Tan. To test how the criterion applies when the baseline is the AI alone.
- T10. Version and publication. v5 (27 pages, September 2025) postdates FAccT 2024 (16 pages, June 2024). Proceedings differences are UNVERIFIED.

Counts: 10 tensions (T1-T10).

### 11.2 Printed slips and notation points

- P1. "Northwestern Univerisity" (p. 1, author block and contact footnote).
- P2. "Yifan wu" (p. 1, ACM reference block and contact footnote).
- P3. "Received 20 February 2007; revised 12 March 2009; accepted 5 June 2009" (p. 26).
- P4. "a data genertaing model" (p. 3).
- P5. "explantions" (p. 2).
- P6. "better design of incentivations" (p. 2).
- P7. "defendent" (pp. 6, 7, 23, 24).
- P8. "performance.context" (p. 16).
- P9. "from the the process" (p. 16).
- P10. "themis-reliant" and "no explantion condition" (p. 25).
- P11. "the probabilistic decision task the the binary decision task" (p. 26); "non-achoring" (p. 15); "intance" (p. 12); "unambigously" (p. 16); "intepretation" (p. 16); "decicion" (Table 3 caption, p. 23); "cummulative" (captions, pp. 11, 13, 15).
- P12. Algorithm 6 computes gamma^b as a sum of indicators and uses it as a position index (p. 22). See Section 5.4.
- P13. Algorithm 7 calls "Mis-reliant rational baseline" and passes pi(theta-hat) to the rational baseline (p. 22). Algorithm 5 prints an extra closing parenthesis (p. 21).
- P14. "run the four algorithms on the ratio of the sample" (p. 8).
- P15. "an decision-maker" (pp. 4, 6).
- P16. The maximization index under the rational benchmark and mis-reliant rational benchmark displays is printed "ra(·)" (pp. 4, 6).
- P17. The citation list on p. 16 repeats reference 3 and uses en dash ranges; quoted here without the dashes: "[1, 3, 3-12, 15-17, 19, 23, 33, 36-38]". The en dashes are printed in the source.
- P18. Figure 2 legend labels both the pink human-alone series and the green series "Rational baseline", with "(human alone)" only under the pink label (p. 10, visual). Figures 4, 6, 8, 9, and 10 label the rational baseline "(AI alone)".

Counts: 18 printed slips and notation points (P1-P18).

## 12. Algorithmacy Leads (Page Pins Only; No Stage 3 Analysis)

Roger's December 19, 2026 definitions (ARCHITECTURE.md, lines 423-429): oracy is navigating an ostensive, parochial, directly dyadic environment; literacy is navigating a symbolic, representational, moderated dyadic environment; algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Algorithmacy is not legibility.

- L1. Three roles: human recommender, AI recommender, decision-maker (p. 3).
- L2. Human recommendation as the prediction before interaction with the AI recommendation (p. 3).
- L3. Explanations as a garbling of x and y^AI (footnote 1, p. 4).
- L4. Discrimination loss and differentiating signals (pp. 5-6).
- L5. Accuracy information and the joint distribution of AI recommendation and ground truth (pp. 9-10).
- L6. Explanations designed to help distinguish where the AI is expected to succeed or fail (pp. 12-13).
- L7. Anchoring and deciding alone first (pp. 14-15).
- L8. Strategy-graded and outcome-graded reliance (p. 16).
- L9. Payoff space versus action space (p. 16).
- L10. Same person as recommender and decision-maker (pp. 16-17).
- L11. Binary adoption and continuous recommendation spaces (p. 17).

## 13. Lab Context (rogerSuperBuilderAlpha/algorithmacy-lab)

LAB: Read through the GitHub connector (cursor-github get_file_contents and get_git_tree) at contrib 1e41b0c3669844f88dad537db72a54a21f74d71d, the merge of PR #1914. Not cloned. dissertation/ not touched. Connections are leads, not verdicts.

| Path | Ref | What was read |
| --- | --- | --- |
| MAP.md | 1e41b0c3 | Entry documents and directory index |
| llms.txt | 1e41b0c3 | Token-light brief; literacy versus algorithmacy framing |
| OVERVIEW.md | 1e41b0c3 | Triadic versus dyadic verdict; four programs; validation gap |
| CLAUDE.md | 1e41b0c3 | House style and dissertation spine |
| org_frontier/essays/literacy_or_algorithmacy.md | 1e41b0c3 | Literacy as reading the interface; algorithmacy as coordinating through a mediating system |
| org_frontier/essays/studying_algorithmacy.md | 1e41b0c3 | Method for deciding which competence a form demands |
| org_frontier/essays/committed_determination_synthesis.md | 1e41b0c3 | Synthesis across six exact Phi studies |
| org_frontier/STRUCTURAL_FINDINGS.md | 1e41b0c3 | Eight structural findings; surface does not decide the verdict |
| foundations/explainability_disclosures_and_legibility_illusion_in_triads/FINDINGS.md | 1e41b0c3 | Performative legibility lowers human agency share |
| foundations/ai_explanation_rationalization_and_human_trust_in_triads/FINDINGS.md | 1e41b0c3 | Faithful explanations and human agreement |
| foundations/human_calibration_and_automation_bias/FINDINGS.md | 1e41b0c3 | Automation bias, confirmation-biased reliance, contrarian regimes |
| foundations/explainable_ai_transparency_and_rationale_channels/FINDINGS.md | 1e41b0c3 | Rationale channels and human share |
| foundations/transparency_legibility_audit/FINDINGS.md | 1e41b0c3 | Passive explainer and legibility fallacy |
| foundations/algorithmic_opacity_and_human_observability_in_triads/FINDINGS.md | 1e41b0c3 | Opacity and human observability |
| foundations/intent_specification_and_idempotent_integration_in_triads/README.md | 1e41b0c3 | Competencies of algorithmacy |
| foundations/intent_specification_and_idempotent_integration_in_triads/FINDINGS.md | 1e41b0c3 | Intent specification and idempotent integration runs |
| foundations/asymmetric_cooption_phase_diagram/README.md | 1e41b0c3 | Cooption phase diagram layout |
| foundations/asymmetric_cooption_phase_diagram/FINDINGS.md | 1e41b0c3 | Asymmetric cooption setup |
| foundations/counterfactual_accountability/FINDINGS.md | 1e41b0c3 | Accountability frameworks on canonical triads |
| submissions/organizing-intelligence-review/06_FINAL.md | 1e41b0c3 | Prior merged review, consistency lead |
| submissions/cooptation-and-algorithmacy/06_FINAL.md | 1e41b0c3 | Prior merged review on cooptation, consistency lead |

Directory listings consulted at the same ref: org_frontier/essays, org_frontier/reviews, org_frontier/thinkers, submissions, foundations, org_frontier/studies, and the full recursive tree.

Counts: 21 lab paths read, plus 7 directory or tree listings.

### 13.1 Leads

- LAB: foundations/human_calibration_and_automation_bias/FINDINGS.md models ASYMMETRIC_AUTOMATION_BIAS, CONFIRMATION_BIASED_RELIANCE, and ALGORITHM_AVERSION_CONTRARIAN. Lead for reliance as a behavioral pattern in a triad.
- LAB: foundations/explainability_disclosures_and_legibility_illusion_in_triads/FINDINGS.md reports that performative legibility lowers human agency. Lead for the paper's discussion of explanations (pp. 9-13), keeping algorithmacy distinct from legibility.
- LAB: foundations/transparency_legibility_audit/FINDINGS.md reports a passive explainer does not reduce the algorithmic stack. Lead for explanation effects.
- LAB: org_frontier/STRUCTURAL_FINDINGS.md: "The surface does not decide the verdict." Lead for whether a human and an AI recommendation form a dyad or a mediated triad.
- LAB: No study directory name in org_frontier/studies contains "reliance". Unmerged PRs were not used.

## 14. Standing Theory Files

SOURCE: Read for grounding only.
- Stark and Vanden Broeck (2024), Principles of Algorithmic Management, full text. Platform coordination has a Möbius form, and the text credits Stark and Pais (2020) and Watkins and Stark (2018) for "Möbius-like topology".
- Reyna and Brainerd (2023), full text XML, on numeracy and gist. Located by section, no pages.
- Peters et al. (2006), ABSTRACT ONLY. The abstract reports that highly numerate individuals are more likely to retrieve and use appropriate numerical principles.

## 15. Verification Notes

- SOURCE: Quotations were checked by script against pdftotext output of the v5 PDF, the layout page-marked text, and the reading-order text, normalizing whitespace, line-break hyphenation, and apostrophe and quotation mark style. The file contains 247 double-quoted spans.
- SOURCE: 215 spans match the v5 text directly.
- SOURCE: 11 spans fail direct matching against the v5 text layer but match arXiv v4 text. Four of them are explicitly attributed to v4 in Section 1.1. The other five are v5 wording whose extraction is split by displayed math, interrupted by a page break, or drawn as figure graphics: the rational benchmark sentence (p. 4), the sentence split across pp. 11-12, the phrase "prior to seeing the AI recommendation for that instance" inside the v4 quotation (two occurrences), and the Figure 6 and Figure 10 annotation "The non-anchoring condition has less reliance loss than the anchoring condition." (four occurrences). Each was confirmed on the rendered v5 page image.
- SOURCE: 21 spans are confirmed outside the v5 text layer. The v1 and v2 title "A Statistical Framework for Measuring AI Reliance" (two occurrences) was confirmed in the v1 and v2 PDFs. Figure legend labels (three occurrences) were confirmed on the rendered images of pp. 10, 12, and 14. Notation spans "ra(·)" (four occurrences), the Algorithm 5 line, the Algorithm 6 index, and the Table 3 action set were confirmed on the rendered images of pp. 4, 6, 21, 22, and 23. The arXiv title of reference [29] was confirmed in the arXiv API record, and "Michalis Mamakos" (two occurrences) in the OpenAlex record for reference [34]. The lab sentence was confirmed in org_frontier/STRUCTURAL_FINDINGS.md, and "Möbius-like topology" (two occurrences) in the Stark and Vanden Broeck text. "Solved or unsolved" (two occurrences) is a column label, not a source quotation. The p. 16 citation list is quoted with hyphens in place of its printed en dashes.
- SOURCE: Total confirmed: 247 of 247. Page pins were checked for 53 spans that carry a page in the same sentence. Four mismatches are graphics-only, notation, or column-label spans, each confirmed on the rendered page named.
- SOURCE: The context card was not used as evidence.
- SOURCE: The context card was not used as evidence.
- INFERENCE: Visual readings of figures are approximate and are labeled as such.
