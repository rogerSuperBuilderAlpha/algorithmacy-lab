# G: verification of Gemini report Q6 and Q7 (4 Dec 2026)

Scope: Gemini report `gemini/GEMINI_REPORT_2026-12-04.md` §Q6 (lines 175–183) and §Q7 (lines 185–203), against Paper 1 `main.tex` lines 190–198.
Every quotation below was copied from a file fetched in this task. Downloads: `/private/tmp/claude-501/s/162770708013/scratchpad/src/run2/G/`.
Page locators: "p." = page number printed on the page; "PDF p." = page index in the PDF file where no number is printed or where the two differ.
Nothing here enters a draft before the lead author hand-checks it.

---

## 1. Paper 1's five uncited figures

| # | Figure | Paper 1 wording (main.tex) | Source found | Exact source wording + locator | Status | Discrepancies with Paper 1 |
|---|---|---|---|---|---|---|
| 1 | Trust–verification null | l.192: "dispositional trust and verification behavior show no statistically detectable association ($r = 0.01$, 95\% CI $[-0.15, +0.17]$, $p = 0.90$)" | Pyae (2026), arXiv:2607.24761v1 | §IV.B, p. 3: "The Pearson correlation was r = .01, 95% CI [−.15, +.17], p = .90." Also §I, p. 1: "(r = .01, 95% CI [−.15, +.17], p = .90)" | TRACED | Numbers match. "among regular users": Pyae says "frequent chatbot users" (N = 153, convenience sample, 56.2% aged 18–24, 69.9% students, §III.A p. 2). Pyae frames this as ruling out "moderate or larger negative linear relationships" only (§IV.B p. 3). |
| 2 | 36.6% creative ideas, 8.5% rarely verify; "routine epistemic governance" | l.192: "Verification operates instead as routine epistemic governance, with 36.6\% of users checking even creative ideas and only 8.5\% rarely verifying." | Pyae (2026) | §IV.E "What Gets Verified", p. 4: "Creative ideas were verified by 36.6%, and only 8.5% reported rarely verifying." Phrase in title (p. 1), abstract (p. 1), §V.A heading (p. 4), §VI (p. 6). | TRACED | 36.6% also appears in Table I (p. 3) as %4–5 for C1 Trust, and §IV.A p. 3: "Just over one-third (36.6%) agreed they trust chatbot outputs". Cite §IV.E for the creative-ideas figure. |
| 3 | v_bal; scaling and RLHF make models more persuasive | l.194: "Formal verifiability evaluations ($v_{\text{bal}}$) indicate that model scaling and reinforcement learning from human feedback (RLHF) make models far more persuasive while leaving error detectability flat or actively worse on incorrect answers; neither stylistic rephrasing nor calibrated confidence expressions help human raters catch mistakes." | Zhu et al. (2026), arXiv:2604.04418v2 | §1, p. 2: "Post-training and model scaling greatly improve accuracy but do not change or worsen verifiability. This degradation is concentrated on wrong answers, exactly where verifiability matters most." §9, p. 9: "current training paradigms produce models that grow more persuasive as they become more capable, without a corresponding increase in error detectability." | PARTLY | See item 2 below: "RLHF" (paper tests DPO), "far more persuasive" (paper: "grow more persuasive", conclusion only, not measured), "human raters" (raters are LLM judges). |
| 4 | ~90% of output retained | l.196: "participants in related ChatGPT evaluations retained roughly 90\% of the model's generated output" | Nearest: Dell'Acqua et al. (2023), HBS WP 24-013, Appendix C | PDF p. 50 (Appendix C "Retainment", unnumbered): "The mode of average retainment is approximately 0.87, for context such a retainment value for a singular answer is quite high and can be obtained by changing a few words." | PARTLY (nearest figure only; no "90%" retention figure found) | No source prints "roughly 90%" of output retained. 0.87 is the *mode* of a per-subject similarity index (1 − normalized Damerau-Levenshtein distance), on the creative task, in the same BCG study, not "related evaluations". The Cybernetic Teammate's "90%" is a *similarity threshold*, not a retention rate (item 3 below). |
| 5 | Satisfaction–control gap | l.198: "a medium-to-large \emph{satisfaction--control gap} ($d = 0.72$): users report high task satisfaction when approving or editing chatbot outputs, yet report much lower felt agency and perceived control because their interventions carry no persistent structural consequence." | Pyae (2026) | §IV.D, p. 4: "The paired difference was robust (M_diff = 0.88, 95% CI [0.69, 1.08], t(152) = 8.88, p < .001, Cohen's d = 0.72)." "medium-to-large": abstract p. 1 and §V.C p. 5. | TRACED (number); PARTLY (gloss) | "Quantitative studies" (plural): one study. Satisfaction was measured globally (G1 task facilitation + G2 enjoyment), not "when approving or editing". The "because" clause is Pyae's interpretation, not a measured result: §V.C p. 5 "The gap suggests that consequentiality is what is currently missing"; §V.D p. 5 says perceived control "depends on a property our instruments do not measure directly". |
| (5b) | Lee & See continuum | l.192: "The standard reliance-calibration model, inherited from \citet{lee2004trust}, assumes that trust and verification sit at opposite ends of a single continuum." | Pyae (2026) §I; not in Lee & See | Pyae §I p. 1: "The dominant logic, inherited from work on trust in automation, treats trust and verification as endpoints of a single continuum" [cites 4, 5, 8]. Lee & See manuscript: no "continuum"; nearest at ms p. 21 and p. 24 (item 4 below). | NOT FOUND in Lee & See; TRACED to Pyae | Paper 1 attributes Pyae's characterization to Lee & See. Pyae itself calls it an "implicit assumption, carried into subsequent literature" (§II.A p. 2). |

---

## 2. Per-item entries

### Item 1. Pyae (2026), arXiv:2607.24761

**Record** (arXiv API `export.arxiv.org/api/query?id_list=2607.24761` and abs page, fetched 4 Dec 2026):
- Title: "Verification Without Distrust: Reframing User-Side Oversight as Routine Epistemic Governance in Everyday Human-Chatbot Interaction"
- Author: Aung Pyae (single author; PDF p. 1: International School of Engineering, Chulalongkorn University, Thailand)
- Versions: v1 only. Submission history: "[v1] Sun, 31 May 2026 14:12:11 UTC (368 KB)"; API `<published>2026-05-31T14:12:11Z`
- Categories: cs.HC (primary), cs.AI. No comments, journal_ref or DOI field on the abs page or in the API record.
- Date conflict: the arXiv record itself gives 31 May 2026 for an id in the 2607 (July 2026) series. Gemini copied the record correctly. I cannot explain the mismatch from the record. For BibTeX use `eprint = {2607.24761}`, `year = {2026}`, and the record's date. UNVERIFIED: why the id and the date disagree.
- DOI 10.48550/arXiv.2607.24761: given by Gemini; not resolved in this task (UNVERIFIED).

**Design and N** (§III.A p. 2): "We conducted a cross-sectional mixed-methods online survey (quantitative scaled items + open-ended prompts), recruiting via convenience sampling from technology-oriented online communities." "The final sample (N = 153)". Sensitivity samples: compliant N = 146 (p. 3); quality-screened N = 148 (§III.C p. 3). Single 5-point Likert items; trust item "I generally trust the chatbot's answers"; verification item "Before I act on chatbot information, I double-check it" (§III.B p. 3).

**Quotations** (PDF has 6 pages, two columns; page = printed/PDF page, identical):
- Null, §IV.B p. 3: "The Pearson correlation was r = .01, 95% CI [−.15, +.17], p = .90. Spearman's rank correlation confirmed the pattern: ρ = −.08, p = .33." Same numbers in §I p. 1. Not in the abstract (Gemini said abstract; the abstract carries no numbers).
- Compliant subsample, §IV.B p. 3: "The eligibility-compliant subsample (N = 146) reproduced the result (r = −.03, p = .70)."
- Screened subsample, §III.C p. 3: "The trust–verification null is preserved (r = −.12, 95% CI [−.28, +.04], p = .14; ρ = −.15, p = .06)".
- "routine epistemic governance": abstract p. 1 "We reframe user-side oversight as routine epistemic governance compatible with trust"; §V.A heading p. 4 "Verification as Routine Epistemic Governance"; §V.A p. 4 "verification is better understood as routine epistemic governance — the ongoing maintenance of well-grounded belief through habitual checking"; §VI p. 6 repeats the abstract sentence.
- 36.6% / 8.5%, §IV.E p. 4: "On a multi-select item (“What kinds of outputs do you always verify?”) participants most commonly reported checking factual content (68.0%), numbers (51.6%), and work-related output (47.7%). Creative ideas were verified by 36.6%, and only 8.5% reported rarely verifying."
- 36.6% elsewhere: Table I p. 3, row "C1 Trust 3.20 0.85 3 36.6%" (column %4-5); §IV.A p. 3 "Just over one-third (36.6%) agreed they trust chatbot outputs; 16.3% disagreed."
- d = 0.72, §IV.D p. 4: "The paired difference was robust (M_diff = 0.88, 95% CI [0.69, 1.08], t(152) = 8.88, p < .001, Cohen's d = 0.72)." Means: satisfaction M = 4.22 (composite), perceived control M = 3.33 (§IV.D p. 4). Screened: "M_diff = 0.91, t(147) = 8.96, p < .001, d = 0.74" (§III.C p. 3). Contribution (3), §I p. 1: "a satisfaction–control gap (d = 0.72) showing that effective task outcomes do not entail felt agency".
- Continuum, §I p. 1: "The dominant logic, inherited from work on trust in automation, treats trust and verification as endpoints of a single continuum: greater trust implies less verification, and design that builds appropriate trust should, in turn, reduce the need for users to check outputs [4], [5], [8]."
- Implicit assumption, §II.A p. 2: "The implicit assumption, carried into subsequent literature on user oversight, is that verification (checking that output before acting on it) will track this same inverse pattern, since both reflect underlying uncertainty about reliability." Preceding sentence, §II.A p. 2: "The framework treats reliance — the decision to use system output — as inversely proportional to trust." (Gemini flags this as a slip; Lee & See describe trust guiding reliance, not an inverse relation. My reading.)
- What Pyae cites for the continuum (reference list p. 6): [4] "J. D. Lee and K. A. See, “Trust in automation: Designing for appropriate reliance,” Hum. Factors, vol. 46, no. 1, pp. 50–80, 2004." [5] "G. Bansal et al., “Does the whole exceed its parts? The effect of AI explanations on complementary team performance,” ... (CHI '21) ... doi: 10.1145/3411764.3445717." [8] "K. A. Hoff and M. Bashir, “Trust in automation: Integrating empirical evidence on factors that influence trust,” Hum. Factors, vol. 57, no. 3, pp. 407–434, 2015."

### Item 2. Zhu et al. (2026), arXiv:2604.04418

**Record** (arXiv API and abs page): "Justified or Just Convincing? Error Verifiability as a Dimension of LLM Quality". Authors: Xiaoyuan Zhu, Kimberly Le Truong, Riccardo Fogliato, Gokul Swamy, Weijian Zhang, Minglai Yang, Longtian Ye, Bangya Liu, Minghao Liu, Andrew Ilyas, Steven Wu (PDF p. 1 prints "Zhiwei Steven Wu"). v1 6 Apr 2026 04:53:59 UTC; v2 9 Apr 2026 03:14:22 UTC. cs.HC (primary), cs.AI. No journal_ref, comments or DOI. PDF read: v2, 20 pages.

**v_bal definition**, §4 "Measuring Verifiability with vbal", p. 4: "We define vbal (Balanced Verifiability) as the average correctness of the rater under AJ across the four scenarios:"

  v_FP = E[c_j | G = 0, c_0 = 0],  v_TN = E[c_j | G = 0, c_0 = 1],
  v_FN = E[c_j | G = 1, c_0 = 0],  v_TP = E[c_j | G = 1, c_0 = 1],
  v_bal = ¼ (v_FP + v_TN + v_FN + v_TP).

(Transcribed from the PDF text layer, which garbles bracket glyphs; hand-check against the typeset PDF p. 4.) G = ground-truth correctness of the answer; c_0 = rater correctness with answer only (AO); c_j = rater correctness with answer plus justification (AJ). p. 4: "A vbal of 0.5 corresponds to random-level verification; a value of 1.0 indicates that justifications are always associated with correct verification regardless of the baseline AO outcome."

**§1 sentence**, p. 2 (first key finding): "Verifiability does not follow accuracy. Post-training and model scaling greatly improve accuracy but do not change or worsen verifiability. This degradation is concentrated on wrong answers, exactly where verifiability matters most."

**§7.1 0.717 → 0.602**, p. 6: "On GSM8K, for example, the FP score of Tulu3.1-8B drops from 0.717 at SFT to 0.602 after DPO. This suggests that by improving the surface fluency of all responses, preference optimization makes the justifications accompanying incorrect answers look more convincing, thereby removing cues that a rater could otherwise use to flag errors." Table 3, p. 14 (Appendix A) gives the same cell values (SFT FP 0.717; DPO FP 0.602). This is a per-cell (FP) score, not v_bal.

**Raters**, §5 p. 5: "Since collecting human judgments at scale is infeasible, we use LLM-as-a-judge as a surrogate for the rater R." Human validation, §6 p. 5: 19 undergraduates, 40 MATH500 items; LLM–human κ = 0.501 for direct AJ (Table 1).

**Rephrasing and confidence**: §1 p. 2: "Surface-level modifications are insufficient. Neither stylistic rephrasing nor calibrated linguistic confidence improves verifiability; changing how a justification is presented, without changing what information it contains, does not help raters catch errors." §8.1 p. 8: "Stylistic rephrasing methods, which aim to reduce cognitive effort without altering content, yield inconsistent vbal changes (Table 2). All baselines decrease vbal for every model on GSM8k (up to −0.080), with small, mixed effects on MATH500." §8.3 p. 9: "the absolute vbal improvement over the baseline is small (typically below 0.02)." The paper's own methods (RR, OR) do improve v_bal (§8.1–8.2, pp. 7–8).

**Persuasion**, §9 Conclusion p. 9: "These results suggest that current training paradigms produce models that grow more persuasive as they become more capable, without a corresponding increase in error detectability."

**Against Paper 1 l.194:**
- Supported: v_bal is the metric; post-training and scaling leave verifiability "flat or worse, particularly on incorrect answers" (§9 p. 9; §1 p. 2); stylistic rephrasing and calibrated linguistic confidence do not help raters catch errors (§1 p. 2; §8.1, §8.3).
- Not supported as worded:
  - "reinforcement learning from human feedback (RLHF)": the post-training stages tested are Base, SFT, DPO, Instruct (§7.1 p. 6). DPO is preference optimization, not RLHF as such. "RLHF" appears only in related work (p. 2: "Ibrahim et al. (2025) argue that RLHF amplifies overconfidence").
  - "far more persuasive": persuasiveness is not measured. The word appears only in the §9 conclusion ("grow more persuasive"); "far" has no source.
  - "help human raters": the main results use LLM raters (§5 p. 5). In the human study, justifications slightly lowered participant accuracy, 0.836 → 0.809 (§6.1 p. 5).
  - The paper also reports two methods that do improve verifiability (RR, OR). Paper 1 omits this.

### Item 3. "~90% of generated output retained" (Paper 1 l.196)

**(a) doi:10.1287/orsc.2025.20702**, record via doi.org (CSL-JSON content negotiation): "The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork". Authors: Fabrizio Dell’Acqua, Charles Ayoubi, Hila Lifshitz, Raffaella Sadun, Ethan Mollick, Lilach Mollick, Yi Han, Jeff Goldman, Hari Nair, Stew Taub, Karim R. Lakhani. Organization Science 37(4):1217–1242; issued 2026-07 (OpenAlex gives publication date 2026-06-12). The INFORMS PDF returned HTTP 403, so the published version was not read (UNVERIFIED, blocked).

Open working paper read: NBER Working Paper 33641 (April 2025), "The Cybernetic Teammate: A Field Experiment on Generative AI Reshaping Teamwork and Expertise", doi:10.3386/w33641 (Crossref: type report, NBER, issued 2025-04). PDF from nber.org, 54 pages. Sample: "776 professionals at Procter & Gamble" (abstract, PDF p. 2). AI: "built on GPT-4 and accessed through Microsoft Azure" (fn. 10 adds GPT-4o for the July workshop). This is not a BCG study.
- §6.4 "Patterns of AI Use", p. 18: "Our retention measure quantifies the percentage of sentences in the submitted solutions that were originally produced by AI, with a threshold of at least 90% similarity."
- p. 19: "For both individuals and groups using AI, we observe a significant skew towards high retention rates, with a substantial proportion of participants retaining more than 75% of AI-generated content in their final solutions."
- Figure 12 notes, p. 39: "This figure shows the distribution of AI-generated content retained in final solutions for AI-treated participants (individuals and teams). Retainment rate represents the proportion of sentences in submitted solutions that were originally produced by AI (with at least 90% similarity), excluding content from initial human prompts."
- Result: the only "90%" is the sentence-similarity threshold. No retention rate of ~90% is printed. Searched: retain, retention, retained, 9x%, copied, verbatim, "AI-generated content".

**(b) Dell'Acqua et al. (2023), "Navigating the Jagged Technological Frontier", HBS Working Paper 24-013** (cover p. 1: "Working Paper 24-013"; copyright 2023; "Electronic copy available at: https://ssrn.com/abstract=4573321"). Copy read: the SSRN PDF as hosted by MIT Sloan, `https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf` (58 pages). SSRN itself returned 403, and the HBS 24-013 PDF URL I tried returned nothing. Secondary host of the authors' own PDF: hand-check against SSRN or HBS.
- p. 10: "we should note that the overview increased “retainment” (i.e., copying and pasting the GPT-4 output), and retainment itself was associated with better performance."
- Appendix C "Retainment", PDF p. 49: retainment(a) = 1 − RDL(a, r*) / max{length(a), length(r*)}, where RDL is "Restricted Damerau-Levenshtein distance", computed on "the creative problem-solving experiment".
- PDF p. 50: "From the distribution, we can see that a majority of subjects with access to ChatGPT retain a very high amount of its response in their submitted answers. The mode of average retainment is approximately 0.87, for context such a retainment value for a singular answer is quite high and can be obtained by changing a few words. Therefore, this result seems to clearly indicate that subjects are essentially “copying and pasting” ChatGPT responses as their submitted answers."
- PDF p. 51: "increased retainment of the response from ChatGPT is related to increased performance (the coefficient is approximately 1.21 and highly significant)."
- Inconsistency in the WP: p. 17 says "Appendix B presents a "retainment" score", but the appendix is labelled C.
- Homogenization, p. 12: "there is a marked reduction in the variability of these ideas compared to those not using AI. This suggests that while GPT-4 aids in generating superior content, it might lead to more homogenized outputs."
- 43%, p. 11: "the bottom-half-skill performers exhibited the most substantial surge in performance, 43%, compared to the top-half-skill subjects, 17%."

**(c) Published version** (Organization Science 37(2):403–423, doi:10.1287/orsc.2025.21838, CC BY 4.0, downloaded from the HBS faculty page; "Published online in Articles in Advance 11 Mar 2026"): the full text contains no retention or retainment analysis. The only "retained" is fn. 23, PDF p. 20: "All ideas were retained for participants who submitted more than 10." Other 9x% figures, all unrelated: completion "about 93%" and "about 91%" (PDF p. 9); "Almost every participant (97.6%) assigned to treatment used AI" (fn. 17); GPT-4 grades consistent with humans "in more than 97% of cases" (fn. 20).

**Verdict:** "roughly 90%" is NOT FOUND as a retention percentage in any source read. The nearest figure is the WP 24-013 Appendix C mode of ≈0.87, a similarity index from the same BCG study. Paper 1's wording "participants in related ChatGPT evaluations" does not fit either source. Lead-author decision: cite WP 24-013 App. C with the exact figure and what it measures, or cut the clause.

### Item 4. Lee & See (2004)

**Record:** Crossref 10.1518/hfes.46.1.50_30392: "Trust in Automation: Designing for Appropriate Reliance", Lee, See, Human Factors 46(1):50–80, 2004 (Crossref publisher field reads "Oxford University Press (OUP)"). OpenAlex: oa_status "closed".

**Copy read:** author pre-print "Human Factors (In press)", John D. Lee and Katrina A. See, University of Iowa; 38 manuscript pages; PDF metadata CreationDate 17 Oct 2003. Host: `csel.eng.ohio-state.edu/productions/intel/research/trust/Lee%20%26%20See%20Trust%20Review.pdf`. The host's TLS certificate did not match its name, so it was fetched with certificate checking off. Page numbers below are **manuscript** pages, not journal pages 50–80 (journal pagination UNVERIFIED). The Aalto course copy needed a login.

**Term search** (whole text): "continuum" 0 hits; "verif" 1 hit (cultural findings "may need to be verified", ms p. 10); "monitor" 21; "distrust" 11; "opposite" 2 (neither about trust vs verification).
- ms p. 21: "Also, highly trusted automation may be monitored less frequently (Muir & Moray, 1996), and so trust may continue to grow even if occasional faults occur."
- ms p. 24: "Excessive trust and a cycle of greater trust leading to less vigilant monitoring and greater trust may explain why monitoring of automation in a multitask environment is imperfect."
- ms p. 7 (calibration): "Overtrust is poor calibration in which trust exceeds system capabilities; with distrust, trust falls short of automation capabilities."
- ms p. 5 (quoting Mayer et al. 1995, p. 712): "irrespective of the ability to monitor or control that party".

**Verdict:** Lee & See link high trust to less monitoring (ms pp. 21, 24, citing Muir & Moray 1996) but never state that trust and verification are "opposite ends of a single continuum". The phrase comes from Pyae (2026). Re-check against the journal version before citing page numbers.

### Item 5. Jian, Bisantz & Drury (2000)

**Record** (Crossref): doi:10.1207/s15327566ijce0401_04, "Foundations for an Empirically Determined Scale of Trust in Automated Systems", Jiun-Yin Jian, Ann M. Bisantz, Colin G. Drury, International Journal of Cognitive Ergonomics 4(1):53–71, issued 2000-03, Informa UK. Related Crossref records: DTIC technical report doi:10.21236/ada388787 (1998, four authors incl. James Llinas); HFES 1998 proceedings 42(5):501–505, doi:10.1177/154193129804200512. OpenAlex: closed. DTIC PDFs (ADA388787, ADA395339) returned HTTP 403 to curl and to WebFetch.

**Continuum claim:** UNVERIFIED (no open text; DTIC blocked). A web-search summary attributed "trust and distrust can be considered opposites" to the DTIC report abstract. Secondary only; not read.

### Item 6. Frontiers in Psychology, doi:10.3389/fpsyg.2026.1954618

**Record** (Crossref): "To cheat or not to cheat? Examining undergraduate students’ use of generative AI and academic dishonesty", Xueli Dai, Aihua Nie, Pingping Du, Yujun Liu, Zhuo Wang; Frontiers in Psychology 17, article 1954618; published 6 Nov 2026 (PDF p. 1: "PUBLISHED 06 November 2026"). PDF from frontiersin.org.

**Continuum sentences.** These concern **felt agency vs AI dependence**, not trust vs verification or trust vs distrust:
- §2.4, PDF p. 4: "A student can rely heavily on GenAI while feeling fully in command of that reliance, in which case felt agency and dependence are largely independent and not opposite ends of one continuum. On that account, a subjective sense of mastery need not restrain delegation and could license it, echoing the automation literature’s finding that the most confident operators monitor least and over-rely most (Bahner et al., 2008; Lee and See, 2004)."
- H4, PDF p. 4: "H4: A sense of human–AI agency and AI dependence are distinct constructs rather than opposite poles of one continuum."
- §1, PDF p. 2: "then agency and dependence may not be opposite ends of a single dial".
- Cites: Bahner et al. (2008) and Lee and See (2004) for "most confident operators monitor least". It does not cite Jian et al.
- Gemini's Q6 item 5 cites "MDPI Systems 16(11):557, 2026" for the Jian continuum, not this Frontiers DOI. The MDPI item was not checked here.

---

## 3. Legal texts (Q7)

EUR-Lex (eur-lex.europa.eu) answered every request with HTTP 202 and an empty body (bot challenge): the ELI page, the OJ PDF and the HTML. The texts below come from the **Publications Office Cellar**, the official repository behind EUR-Lex, fetched by CELEX content negotiation (`http://publications.europa.eu/resource/celex/<CELEX>`, Accept: application/xhtml+xml). This is the official OJ or consolidated manifestation, not a secondary site. The EUR-Lex PDF page layout was not seen, so OJ page numbers are not given.

| Instrument | Official identifiers | Copy read (URL) | Dates (from text) | Verbatim clauses + locator |
|---|---|---|---|---|
| **Digital Omnibus on AI**, Regulation (EU) 2026/1744 | CELEX 32026R1744; OJ L series 2026/1744, 24.7.2026; ELI http://data.europa.eu/eli/reg/2026/1744/oj (ELI as given by Gemini; not resolved, EUR-Lex blocked) | Cellar `http://publications.europa.eu/resource/cellar/b459c07f-86fb-11f1-bf5e-01aa75ed71a1.0006.03/DOC_1` (XHTML; file header "L_202601744EN.000101.fmx.xml") | Title: "REGULATION (EU) 2026/1744 OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the implementation of harmonised rules on artificial intelligence (Digital Omnibus on AI)". Signed "Done at Strasbourg, 8 July 2026." OJ date 24.7.2026. Art. 4: "This Regulation shall enter into force on the third day following that of its publication in the Official Journal of the European Union." Computed: 24.7.2026 + 3 days = **27 July 2026**. Consistent with new Art. 113(3)(d) "Articles 102 to 110 shall apply from 27 July 2026" and with the consolidated version date 27.07.2026. | Art. 1, point (40)(b), replacing Art. 113, third paragraph, point (c): "Chapter III, Sections 1, 2, and 3, with the exception of Article 6(5), shall apply from: (i) 2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III; and (ii) 2 August 2028 as regards AI systems classified as high-risk pursuant to Article 6(1) and Annex I;". Recital (40) gives the reason and the superseded date ("namely 2 August 2026"). **Article 14:** no amending point of Art. 1 touches Art. 14 of Reg. 2024/1689. Every "Article 14" string in the act refers to "Article 14(4)" of Regulation (EU) 2019/1020 (AI Office powers, in the amendments to Art. 75). |
| **EU AI Act, consolidated**, Regulation (EU) 2024/1689 | CELEX 02024R1689-20260727 (header "02024R1689 — EN — 27.07.2026 — 001.001"; amended by "►M1 REGULATION (EU) 2026/1744 ... L 1744 ... 24.7.2026") | Cellar `http://publications.europa.eu/resource/cellar/b1730fb2-8f1c-11f1-9262-01aa75ed71a1.0001.03/DOC_1`. Compared with the original OJ text, CELEX 32024R1689, Cellar `.../dc8116a1-3fe6-11ef-865a-01aa75ed71a1.0006.03/DOC_1` | Reg. of 13 June 2024; OJ L 1689, 12.7.2024. Consolidation note: "This text is meant purely as a documentation tool and has no legal effect." | Art. 14 in the consolidated text is word-for-word identical to the 2024 OJ text (whitespace-normalized comparison), with no ►M markers. Art. 14(4)(a)–(e), quoted below. |
| **GDPR**, Regulation (EU) 2016/679 | CELEX 32016R0679; OJ L 119, 4.5.2016, p. 1 (header "L 119/1") | Cellar `.../3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1` (original OJ text) | Reg. of 27 April 2016. Later consolidations or corrigenda not checked (SPARQL query timed out). | Art. 22(1)–(3), quoted below. |
| **WP29 Guidelines WP251rev.01** | "17/EN WP251rev.01" (PDF p. 1) | `https://ec.europa.eu/newsroom/article29/redirection/document/49826` (PDF, 37 pp., metadata title "wp251rev_en") | PDF p. 1: "Adopted on 3 October 2017" / "As last Revised and Adopted on 6 February 2018". EDPB endorsement date not checked here (the EDPB page was not fetched). | Ch. IV.A "‘Decision based solely on automated processing’", p. 21: "To qualify as human involvement, the controller must ensure that any oversight of the decision is meaningful, rather than just a token gesture. It should be carried out by someone who has the authority and competence to change the decision. As part of the analysis, they should consider all the relevant data." Preceding sentences, p. 21: "The controller cannot avoid the Article 22 provisions by fabricating human involvement. For example, if someone routinely applies automatically generated profiles to individuals without any actual influence on the result, this would still be a decision based solely on automated processing." |
| **Canada, Directive on Automated Decision-Making** (Treasury Board) | TBS policy instrument id=32592 | `https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=32592` (fetched 4 Dec 2026) | Page body: "Date modified: 2025-06-24". The page template also carries `<time property="dateModified">2017-08-24</time>` in the static footer; the rendered footer script sets "dateModified":"2025-06-24". §1.1: "This directive takes effect on April 1, 2019, with compliance required by no later than April 1, 2020." §1.2.1: "Existing automated decision systems developed or procured prior to June 24, 2025, will have until June 24, 2026 to comply with the new or updated requirements." Replaces versions dated [2021-03-24] and [2023-04-24]. | For @misc: `title = {Directive on Automated Decision-Making}`, `author = {{Treasury Board of Canada Secretariat}}`, `howpublished = {\url{https://www.tbs-sct.canada.ca/pol/doc-eng.aspx?id=32592}}`, `note = {Date modified 2025-06-24; accessed 2026-12-04}` |

**AI Act Art. 14(4)(a)–(e)** (consolidated 02024R1689-20260727; identical in 32024R1689):
> 4. For the purpose of implementing paragraphs 1, 2 and 3, the high-risk AI system shall be provided to the deployer in such a way that natural persons to whom human oversight is assigned are enabled, as appropriate and proportionate:
> (a) to properly understand the relevant capacities and limitations of the high-risk AI system and be able to duly monitor its operation, including in view of detecting and addressing anomalies, dysfunctions and unexpected performance;
> (b) to remain aware of the possible tendency of automatically relying or over-relying on the output produced by a high-risk AI system (automation bias), in particular for high-risk AI systems used to provide information or recommendations for decisions to be taken by natural persons;
> (c) to correctly interpret the high-risk AI system’s output, taking into account, for example, the interpretation tools and methods available;
> (d) to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system;
> (e) to intervene in the operation of the high-risk AI system or interrupt the system through a ‘stop’ button or a similar procedure that allows the system to come to a halt in a safe state.

Art. 14(5), first subparagraph, final clause (clipped in Gemini's excerpt): "unless that identification has been separately verified and confirmed by at least two natural persons with the necessary competence, training and authority."

**GDPR Art. 22(1)–(3)** (32016R0679, OJ L 119, 4.5.2016):
> 1. The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her.
> 2. Paragraph 1 shall not apply if the decision: (a) is necessary for entering into, or performance of, a contract between the data subject and a data controller; (b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or (c) is based on the data subject's explicit consent.
> 3. In the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision.

**Gemini Q7 claims checked:** signed 8 July 2026 ✔; OJ 24.7.2026 ✔; in force 27 July 2026 ✔ (computed from Art. 4); 2 Dec 2027 (Art. 6(2)/Annex III) ✔; 2 Aug 2028 (Art. 6(1)/Annex I) ✔; Art. 14 not amended ✔; new Art. 113(3)(d) ✔; WP251 "token gesture" on p. 21 ✔ (now read in the primary PDF, not via the EDPB citation). Not checked: procedure 2025/0359/COD and proposal 52025PC0836; EDPB endorsement 25 May 2018; EDPB Guidelines 202503 v2.

---

## 4. UNVERIFIED

1. Pyae arXiv:2607.24761: why a July-series id carries a 31 May 2026 submission date (the arXiv record shows both). DOI 10.48550/arXiv.2607.24761 not resolved.
2. Organization Science version of "The Cybernetic Teammate" (doi:10.1287/orsc.2025.20702): full text not read (INFORMS 403). Whether the published version reports a retention percentage is unknown. Only NBER w33641 was read.
3. HBS WP 24-013: read from the MIT Sloan-hosted copy of the SSRN PDF. SSRN (403) and HBS not reached for this version. Appendix pages are unnumbered (PDF pp. 49–51).
4. Lee & See (2004): journal page numbers. Only the in-press manuscript was read (ms pp. given), fetched with TLS certificate checking off (hostname mismatch).
5. Jian, Bisantz & Drury (2000): trust/distrust "opposite" claim. No open text; DTIC blocked (403). Secondary search summary only.
6. MDPI Systems 16(11):557 (Gemini's source for the Jian continuum): not checked.
7. EUR-Lex pages blocked (HTTP 202 challenge). Texts read from the Publications Office Cellar instead. ELI http://data.europa.eu/eli/reg/2026/1744/oj not resolved. OJ PDF page numbers not seen.
8. GDPR: consolidated or corrected versions after 2016 not checked; Art. 22 taken from the original OJ text.
9. WP251rev.01: EDPB endorsement date (25 May 2018) not checked on the EDPB site.
10. Zhu et al. v_bal formula: transcribed from a text layer with broken bracket glyphs; check against the typeset PDF p. 4.
