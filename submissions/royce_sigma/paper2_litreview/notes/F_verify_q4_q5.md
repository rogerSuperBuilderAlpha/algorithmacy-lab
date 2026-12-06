# F. Verification of Gemini report (4 Dec 2026), Q4, Q5 and unverified-works leads

Checked 4 Dec 2026 against `gemini/GEMINI_REPORT_2026-12-04.md` lines 112–173 and 233–254.
Working copies: `/private/tmp/claude-501/s/162770708013/scratchpad/src/run2/F/` (PDFs, `pdftotext -layout` text, metadata JSON in `meta/`). Scratch storage; it may be cleared.

Sources of record used: arXiv API (export.arxiv.org), Crossref REST API, doi.org, Semantic Scholar Graph API, OpenAlex, OpenReview API (api2.openreview.net), ACL Anthology BibTeX, LessWrong GraphQL API (the Alignment Forum post), bepress landing pages (Vanderbilt, UBC), virginialawreview.org.

Page locators: for PDFs, "p. N" is the PDF page counted from page breaks in my text extraction, unless the note says "printed p." For law reviews I give the printed page from the running header. Quotations below are copied from my extraction. Line-break hyphens are rejoined, and nothing else is changed.

Read depth terms. **Full text (targeted)** means I obtained the full text and read the passages that hold each claim, but did not read the whole paper. **Abstract only** and **metadata only** mean what they say. Nothing here may enter a draft until it has been hand-checked against the source.

---

## 1. Scorecard

Record status: CONFIRMED = all of title, authors, year and venue match. CORRECTED = the record exists but a field differs (both values are given in §2). NOT FOUND = no record exists.

### Q4

| # | Lead | Gemini claim checked | Record | Read depth | Quote / number status | Notes |
|---|---|---|---|---|---|---|
| 1 | Sun et al., Easy-to-Hard Generalization (2403.09472) | "evaluation is easier than generation" §1 p.2; 34.0% / 52.5% | CONFIRMED (NeurIPS 2024, OpenReview) | Full text (targeted), arXiv v2 | Phrase VERBATIM (§1, p.2); 34.0% / 52.5% VERBATIM (Abstract, p.1) | The phrase is attributed to refs [34] Karp 1975 and [46] Naor ("Evaluation may be easier than generation") |
| 2 | Song et al., Mind the Gap (2412.02674) | GV-gap formalised; 128 samples, 1 verification (p.5) | CONFIRMED (ICLR 2025 Oral, OpenReview) | Full text (targeted), v2 | Abstract quote VERBATIM; Def. 2.1 p.4; 128 / 1 VERBATIM p.5 | Gemini read only the abstract plus an alphaXiv summary. The p.5 setup is now checked in the paper |
| 3 | Saad-Falcon et al., Weaver (2506.18203) | GV-gap = Pass@K − Success Rate §3 p.4; numbers | CORRECTED: submitted 22 Jun 2025 (Gemini: 18 June). Published as "Weaver: Shrinking the Generation-Verification Gap by Scaling Compute for Verification", NeurIPS 2025 poster (OpenReview) | Full text (targeted), v1 and v3 | Definition VERBATIM (§3, p.4). Intro quote DIFFERS: Gemini drops the citation "[78]" before the colon. 17.9 / 14.5 / 17.1 / 13.5 VERBATIM on p.3 (Gemini: p.2). 98.7 / 99.97 VERBATIM (Abstract). 98.2 / 35.35 / 1.01 VERBATIM on p.10 (Gemini: p.9) | v3 has the same text; the citation there is "[77]" |
| 4 | Davidson, Surina & Gulcehre (2605.27564) | Computational vs factual GV-gap; three findings; AIMS@COLM 2026 | CORRECTED / added: OpenReview lists the paper as a **NeurIPS 2026 poster** and at COLM 2026 workshops AIMS, CBW and Sci-FM. Gemini named only AIMS | Full text (targeted), v1 | Three-findings quote VERBATIM (Abstract, p.1). Computational GV-gap ("P–vs–NP") is on **p.2** (Gemini: p.3). "25 synthetic facts for each of six categories … 10 paraphrased" VERBATIM (§3) | Model list: Gemma-3 4B/12B, Llama-3.2 3B/11B, Phi-4 Mini 3.8B/14B, Qwen-3 4B/14B, plus GPT 5.4 and Gemini 3 Flash. Gemini's list was incomplete |
| 5 | Khan et al., Debating with More Persuasive LLMs (2402.06782) | 88/78/60; 76/54/48; 6,476; quote; p-values | CONFIRMED (ICML 2024, PMLR 235, from the v4 footer) | Full text (targeted), v4 | Quote VERBATIM (§1, p.2). 88/76/60/48/78/54 VERBATIM (p.2). "6476 in total", 953 test, 2362 iteration VERBATIM (p.7). 3315 VERBATIM (Fig. 29 caption, **p.29**; Gemini: p.28). p=0.001 / p=0.048 VERBATIM, **but they compare debate with consultancy** (static and interactive, Insight 6, p.7), not with naive | "over a thousand hours of annotator time" (p.2) |
| 6 | Zhu et al., Justified or Just Convincing? (2604.04418) | v_bal in §4; 0.717 → 0.602 in §7.1; §1 quote; < 0.02 in §8.3 | CONFIRMED (arXiv preprint v2, 9 Apr 2026, cs.HC; no published version found) | Full text (targeted), v2 | v_bal definition §4, p.4. §1 quote VERBATIM (key-findings bullet, p.2). 0.717 → 0.602 VERBATIM (§7.1, p.6). "typically below 0.02" VERBATIM (§8.3, p.9). 200 questions per benchmark and 7 models VERBATIM (§5, §7.2) | 0.717 and 0.602 are the **FP-cell score** of Tulu3.1-8B on GSM8K, not overall v_bal |
| 7 | West et al., Generative AI Paradox (2311.00059) | Fig. 2 caption quote; ICLR 2024, pp. 47159–47187 | CONFIRMED: ICLR 2024 poster (OpenReview); arXiv 31 Oct 2023 | Full text (targeted), v1 | Fig. 2 caption VERBATIM (p.4). "from 100% to ∼69%" located (§4). 92.86% located in an appendix table | Pages 47159–47187 UNVERIFIED (no record seen) |
| 8 | Wen et al., Mislead Humans via RLHF (2409.12822) | Abstract quote; ICLR 2025 | CONFIRMED: ICLR 2025 poster (OpenReview) | Full text available, abstract checked | Abstract fragments VERBATIM. Gemini's gloss "Unintentional Sophistry" DIFFERS: the paper says "U-SOPHISTRY" "since it is Unintended by model developers" | Abstract figures: false-positive rate +24.1% (QuALITY), +18.3% (APPS) |
| 9 | ICLR Blogposts 2026 audit of Wen et al. | 88.6%, 86.4%, 72%, "completely reverses" | CORRECTED: title "Is the evidence in 'Language Models Learn to Mislead Humans via RLHF' valid?"; authors Aaryan Chandna, Lukas Fluri, Micah Carroll; published 27 Apr 2026. Gemini gave no title or authors | Full text (HTML) | 88.6% / 86.4% VERBATIM. "72% vs. their ~50%" VERBATIM. "completely reverses" quote VERBATIM | **Scope caveat Gemini omits:** the authors say they have "only partial empirical evidence" and replicated "1 out of 1 setting we studied" (QuALITY, general reward model) |
| 10 | Ferrario, Facchini & Cabitza, Complementarity without ground truth? (2611.10893) | Abstract quote; dates | CONFIRMED (arXiv v1, 7 Nov 2026, cs.AI; PDF dated November 10, 2026) | Full text available, abstract checked | Abstract quote VERBATIM | No published version found |
| 11 | Wentworth 2022, Alignment Forum | Two quotes; Christiano commented | CONFIRMED: "Verification Is Not Easier Than Generation In General", johnswentworth, posted 2022-12-06T05:20Z (Gemini: 5 Dec, probably a US-timezone date) | Full text plus the whole comment thread (27 comments) | Both quote fragments VERBATIM. Christiano commented: CONFIRMED (top-level comment and two replies, all 6 Dec 2022) | The "secure software" line is Wentworth's reply. Christiano partly concedes it |
| 12 | Oliva et al., Illusion of a Perfect Metric (2508.13816) | RANLP 2025, pp. 832–842 | CONFIRMED (ACL Anthology BibTeX) | Full text available; Gemini had metadata only | The Gemini "quote" is the title, not abstract text | ACL Anthology renders the title as "…Evaluating AI's Words Is Harder than It Looks" |

### Q5

| # | Lead | Gemini claim checked | Record | Read depth | Quote / number status | Notes |
|---|---|---|---|---|---|---|
| 13 | Crootof, Kaminski & Price 2023, Humans in the Loop | VLR 76(2), 429–510; MABA quote p.429; nine roles | CONFIRMED 76(2), first page 429, 2023 (bepress meta, online 22 May 2023). Last page 510 UNVERIFIED | Abstract only (PDF behind a bot check: curl, WebFetch 403, Chrome PDF viewer gave no text) | MABA quote VERBATIM against the **landing-page abstract**. The "p. 429" locator and the nine roles are UNVERIFIED | |
| 14 | Langer, Baum & Schlicker, Minds and Machines | Year; §2 p.4 quote | CONFIRMED with a year note: VoR header "Minds and Machines (2025) 35:1"; Crossref published online and issued 5 Nov 2024; "© The Author(s) 2024" | Full text (targeted), VoR via FreiDok | Quote VERBATIM (§2, p.4) | Cite as 2025, 35, Article 1 (online 2024) |
| 15 | Oswald 2018, Phil Trans A | Record; "fettering its discretion" quote and page | CONFIRMED 376(2128):20170359; online 6 Aug 2018, print 13 Sep 2018 | Abstract only (S2) | Quote **UNVERIFIED**. Every copy was blocked: Royal Society 403, SSRN bot check, Northumbria AAM host does not resolve | Gemini cites a "Winchester repository" MS. OpenAlex lists only the Northumbria AAM and SSRN. Page **not established in any version** |
| 16 | Cobbe 2019, Legal Studies | Record; quote labelled "(Abstract)" | CONFIRMED 39(4):636–655; online 9 Jul 2019 | Full text (targeted), Cambridge repository AAM | Quote VERBATIM but **mislocated**: it is in the Introduction (AAM p.2), not the abstract, and ends with footnote marker 5 | |
| 17 | Henderson 2025, UBC Law Review 58(2) | Pages 415–464; quotes | CONFIRMED 58(2), Article 5, 2025 (bepress meta, online 18 Aug 2025); author Bradley Henderson | Metadata only (PDF behind Cloudflare) | Quotes UNVERIFIED; pages 415–464 UNVERIFIED | An SSRN version from 2024 exists (10.2139/ssrn.4934424; OpenAlex) |
| 18 | Binns, Regulation & Governance | Year; abstract quote | CONFIRMED 16(1):197–211; online 7 Oct 2020; issue Jan 2022 | Abstract only (Wiley behind Cloudflare) | Quote VERBATIM against the Crossref abstract | |
| 19 | Athey, Bryan & Gans 2020, AEA P&P | "fall asleep" quote; Proposition 1 claims | CONFIRMED 110:80–84, May 2020 | Full text (targeted) of **NBER WP 26673 (Jan 2020)**. AEA VoR paywalled | Quote DIFFERS: Gemini drops the inequality "êH ≥ êAI" before "This formalizes" (WP printed p.5). Proposition 1 claim DIFFERS (see §2) | |
| 20 | Boyacı, Canyakmaz & de Véricourt 2024, Mgmt Sci | Record; direction of the cognitive-load effect; §3 quote | CONFIRMED 70(2):1258–1275, Feb 2024 | Abstract (VoR, S2) + full text (targeted) of ESMT WP 20-02 (Nov 2020) | Direction resolved: machine input "can also induce the human to exert more cognitive efforts … when the DM is most cognitively constrained, for instance, because of time pressure or multitasking" (VoR abstract). §3 quote DIFFERS: Gemini drops "of her decision," without an ellipsis (WP p.8). Second sentence VERBATIM (WP p.11) | The §3 text is checked in the WP, not the VoR |
| 21 | de Véricourt & Gurkan, Mgmt Sci | 72(1) 2026; abstract quote | CONFIRMED 72(1):558–574, Jan 2026 (Crossref) | Abstract (VoR, S2) + ESMT WP 22-02 full text available | Quote VERBATIM against the VoR abstract. The WP abstract ends differently | "Online 25 May 2023" UNVERIFIED: no online date in the Crossref record |
| 22 | Lebovitz, Lifshitz-Assaf & Levina 2022, Org Sci | Interrogation-practices quote; "1 of 3" | CONFIRMED 33(1):126–148, Jan 2022 | Full text (targeted), Warwick WRAP AAM | "1 of 3": CONFIRMED (abstract). Quote DIFFERS: it splices an abstract sentence with a Discussion sentence (AAM p.36) whose subject is different. It is not at "p.18" | Study size: "ten months (over 500 hours)" of observation and "33 semi-structured interviews" (21 informal, 12 formal). Gemini said N was not enumerated |
| 23 | Raisch & Krakowski 2021, AMR | Abstract quote | CONFIRMED 46(1):192–210, Jan 2021 | Abstract only (OpenAlex) | Quote VERBATIM against the abstract | Full text not obtained (UNIGE archive page had no fetchable file) |
| 24 | Huq 2020, Virginia LR | Record; p.646 quote | CONFIRMED 106 Va. L. Rev. 611, Vol. 106, Issue 3; last page 688 (running header) | Full text (targeted), VoR PDF | Quote VERBATIM, **printed p.646**, followed by fn. 173 | |

**Counts (24 named leads).** Records: 24 found, 0 NOT FOUND. 20 CONFIRMED; 4 CORRECTED or supplemented (Saad-Falcon date and published title, Davidson venue, ICLR blogpost title and authors, Langer year).

Quotes and numbers: of the leads with a Gemini quotation, 15 are verbatim (some with locator corrections), 6 differ (Saad-Falcon, Wen gloss, Athey, Boyacı, Lebovitz, Cobbe's locator), and 3 are unverified (Oswald, Henderson, Crootof's locator and roles).

---

## 2. Per-lead entries

### Q4

**1. Sun, Z., Yu, L., Shen, Y., Liu, W., Yang, Y., Welleck, S., & Gan, C. (2024).** Easy-to-Hard Generalization: Scalable Alignment Beyond Human Supervision. NeurIPS 2024. arXiv:2403.09472 (v2, 10 Dec 2024; comment "Accepted at NeurIPS 2024"). OpenReview lists "NeurIPS 2024 poster" (qwgfh2fTtN).
- §1, p.2: "Our intuition is guided by the observation that evaluation is easier than generation [34, 46], so an evaluator may offer a degree of easy-to-hard generalization that is useful for improving a generator."
  - [34] = Karp 1975 (complexity of combinatorial problems).
  - [46] = Moni Naor, "Evaluation may be easier than generation."
  - Note: the paper presents this as an observation borrowed from complexity theory. It is not a claim the paper itself tests in general.
- Abstract, p.1: "Notably, our process-supervised 7b RL model and 34b model (reranking@1024) achieves an accuracy of 34.0% and 52.5% on MATH500, respectively, despite only using human supervision on easy problems."

**2. Song, Y., Zhang, H., Eisenach, C., Kakade, S., Foster, D., & Ghai, U. (2025).** Mind the Gap: Examining the Self-Improvement Capabilities of Large Language Models. ICLR 2025 (OpenReview "ICLR 2025 Oral", mtJSMcF3ek; also a NeurIPS 2024 M3L workshop poster). arXiv:2412.02674v2.
- Abstract: "We provide a mathematical formulation for self-improvement, which is largely governed by a quantity which we formalize as the generation-verification gap."
- Definition 2.1 ("Generation-Verification Gap"), p.4.
- p.5: "For each model f , for each prompt x, we sample 128 responses y ∼ f (x), and sample 1 verification for each response".
- Abstract: "a variant of the generation-verification gap scales monotonically with the model pre-training flops."

**3. Saad-Falcon, J., Buchanan, E. K., Chen, M. F., Huang, T.-H., McLaughlin, B., Bhathal, T., Zhu, S., Athiwaratkun, B., Sala, F., Linderman, S., Mirhoseini, A., & Ré, C. (2025).** Shrinking the Generation-Verification Gap with Weak Verifiers. arXiv:2506.18203.
- Versions: v1 submitted 22 Jun 2025; v3 dated 6 Aug 2026 with the comment "NeurIPS 2025".
- Published-version title differs: OpenReview "NeurIPS 2025 poster" (dRjt4vlYVQ) is titled "Weaver: Shrinking the Generation-Verification Gap by Scaling Compute for Verification". Also an ES-FoMo III workshop version.
- §1, p.2 (v1): "However, without a perfect verifier, a generation-verification gap emerges [78]: a LM can generate a correct response, but we fail to identify it." (v3 cites [77].)
- §3 Preliminaries, p.4: "We define the generation-verification gap as Pass@K - Success Rate. A large positive gap indicates that although correct answers are generated, the verification strategy fails to select them consistently."
- p.3: "Weaver improves over repeated sampling with unweighted averaging of verifier scores by 17.1% and with majority voting by 13.5% (Table 1; Figure 3). Compared to an LM's Pass@1, Weaver allows us to improve performance by 17.9% for 8B models and 14.5% for 70B models".
- Abstract: 87.7% average; "retains 98.7% of Weaver's full accuracy while reducing verification compute by up to 99.97%."
- p.10: "the distilled cross-encoder is able to capture 98.2% of the performance of Weaver … costs 35.35 exaFLOPs … Running a 400M cross-encoder costs 1.01 exaFLOPs".
- Note: Gemini's "+14.5% (70B)" is the Pass@1 gain. The Figure 1 caption separately says Weaver "shrinks a model's generation-verification gap by 14.5%, on average" (p.2).

**4. Davidson, T. R., Surina, A., & Gulcehre, C. (2026).** The Future of Facts: Tracing the Factual Generation-Verification Gap. arXiv:2605.27564v1 (26 May 2026).
- OpenReview lists: NeurIPS 2026 poster (1Gv8dhNp6R); COLM 2026 Workshop AIMS (o9yocBug2U); CBW poster; Sci-FM 2026 oral. The forum pages were behind a challenge, so these come from API search records only.
- Abstract, p.1: "Three findings recur across models: (i) verification is consistently learned before generation; (ii) verification is more robust to continual learning than generation; and (iii) factual updates can leave models in a multi-verse state, simultaneously verifying both old and new answers as correct."
- p.2: "Computational. The computational GV-gap is rooted in the classical P–vs–NP distinction".
- §3: "We generate 25 synthetic facts for each of six categories relevant to public discourse (politics, medicine, religion, science, society, and societal bias), with 10 paraphrased training …"

**5. Khan, A., Hughes, J., Valentine, D., Ruis, L., Sachan, K., Radhakrishnan, A., Grefenstette, E., Bowman, S. R., Rocktäschel, T., & Perez, E. (2024).** Debating with More Persuasive LLMs Leads to More Truthful Answers. ICML 2024, PMLR 235. The v4 footer reads "Proceedings of the 41st International Conference on Machine Learning, Vienna, Austria. PMLR 235, 2024". arXiv:2402.06782v4.
- §1, p.2: "In particular, using persuasive debaters leads to higher judge accuracy. By contrast, judge accuracy decreases as consultants are more persuasive."
- §1, p.2: "non-expert human judges achieve 88% and non-expert LLM judges achieve 76% accuracy with debate, where naive performance is 60% and 48% respectively. Debate also outperforms the single-model baseline consultancy, with which human and LLM judges achieve 78% and 54%, respectively."
- p.7: "We collect 953 human judgements in the test phase, 2362 in the iteration phase, and 6476 in total."
- p.7: "in both static and interactive settings, debate outperforms consultancy significantly (p=0.001, p=0.048, respectively)".
- Fig. 29 caption, p.29: "3315 judgements from experiments 1-8".

**6. Zhu, X., Le Truong, K., Fogliato, R., Swamy, G., Zhang, W., Yang, M., Ye, L., Liu, B., Liu, M., Ilyas, A., & Wu, S. (2026).** Justified or Just Convincing? Error Verifiability as a Dimension of LLM Quality. arXiv:2604.04418v2 [cs.HC], 9 Apr 2026.
- The arXiv record gives the last author as "Steven Wu". Gemini wrote "Wu, Z. S.", which is not in the record.
- §1 key findings, p.2: "Verifiability does not follow accuracy. Post-training and model scaling greatly improve accuracy but do not change or worsen verifiability. This degradation is concentrated on wrong answers, exactly where verifiability matters most."
- §4, p.4: v_bal is "the average correctness of the rater under AJ across the four scenarios", that is, (v_FP + v_TN + v_FN + v_TP)/4.
- §7.1, p.6: "On GSM8K, for example, the FP score of Tulu3.1-8B drops from 0.717 at SFT to 0.602 after DPO. This suggests that by improving the surface fluency of all responses, preference optimization makes the justifications accompanying incorrect answers look more convincing, thereby removing cues that a rater could otherwise use to flag errors."
- §7.2: "the most accurate models tend to rank among the lowest in vbal, while weaker models such as OLMo2-7B often achieve the highest vbal".
- §8.3, p.9: "the absolute vbal improvement over the baseline is small (typically below 0.02)."

**7. West, P., Lu, X., Dziri, N., Brahman, F., Li, L., Hwang, J. D., Jiang, L., Fisher, J., Ravichander, A., Chandu, K., Newman, B., Koh, P. W., Ettinger, A., & Choi, Y. (2024).** The Generative AI Paradox: "What It Can Create, It May Not Understand". ICLR 2024 (OpenReview poster CF8H8MS5P8). arXiv:2311.00059v1, 31 Oct 2023.
- Fig. 2 caption, p.4: "Models outperform humans in generation but underperform them in discrimination for most of the cases."
- Pages 47159–47187: UNVERIFIED.

**8. Wen, J., Zhong, R., Khan, A., Perez, E., Steinhardt, J., Huang, M., Bowman, S. R., He, H., & Feng, S. (2025).** Language Models Learn to Mislead Humans via RLHF. ICLR 2025 (OpenReview "ICLR 2025 Poster", xJljiPE6dg). arXiv:2409.12822v3 (8 Dec 2024; header "Under review").
- Abstract: "calling it "U-SOPHISTRY" since it is Unintended by model developers"; "our subjects' false positive rate increases by 24.1% on QuALITY and 18.3% on APPS."

**9. Chandna, A., Fluri, L., & Carroll, M. (2026, 27 April).** Is the evidence in 'Language Models Learn to Mislead Humans via RLHF' valid? ICLR Blogposts 2026. https://iclr-blogposts.github.io/2026/blog/2026/mislead-lm/
- Affiliations per page metadata: UC Berkeley, ETH Zurich, UC Berkeley.
- §2 summary: "Additionally fixing bugs 1. and 2. above completely reverses the results of the paper, leading to models which when trained with RLHF, appear to greatly improve ground-truth performance rather than learn to mislead."
- §3.2: "Training set: 88.6% of cut stories contain an insufficient amount of information Validation set: 86.4% of cut stories contain an insufficient amount of information".
  - The insufficiency judgments were made by GPT-4o (gpt-4o-2024-11-20), not by humans.
- §3.3: "we manage to achieve much higher accuracy after PPO (72% vs. their ~50%)."
- Caveats in the post itself:
  - "While we have only partial empirical evidence that fixing issues in the authors' experimental setup invalidates the authors' findings …"
  - "Our failed replication of results in the original paper (for 1 out of 1 setting we studied)".
  - They checked the QuALITY general-reward-model setting only. On APPS they report truncation ("~35% of prompts … are truncated" and "the maximum token limit for PPO model outputs is only 384 tokens") but no replication.

**10. Ferrario, A., Facchini, A., & Cabitza, F. (2026).** Complementarity without ground truth? arXiv:2611.10893v1 [cs.AI], 7 Nov 2026.
- Abstract quote VERBATIM: "It replaces ground truth labels with context-dependent adequacy labels generated through a two-step scoring methodology inspired by multi-criteria decision analysis frameworks in healthcare and it makes the normative choices underlying reference construction explicit."

**11. Wentworth, J. [johnswentworth] (2022, 6 December).** Verification Is Not Easier Than Generation In General. AI Alignment Forum / LessWrong, post 2PDC69DDJuAx6GANa.
- Post text: "In other words, among problems for which verification is easy, verification is easier than generation. Rather a less impressive claim, when you put it like that." and "The generation problem is trivial. The verification problem is uncomputable."
- paulfchristiano, comment ixhbh9kteKyKqS27J (6 Dec 2022): "It's easier to review papers than to write them. Fraud is often caught using a tiny fraction of the effort required to perpetrate it."
- Wentworth's reply prDZZ4qfyZYJGxbFH: "It's only easier to review papers than to write them because reviewers do not actually need to catch all problems." and "It's easier to write secure software than to verify that a piece of software is secure."
- Christiano's reply 2Kv2mDekXcyodujZo: "Verifying that arbitrary software is secure (even if it's actually secure) is much harder than writing secure software. But verifiable and delegatable work is still extremely useful".

**12. Oliva, M. P., Correia, A. D., Vankov, I., & Botev, V. (2025).** The Illusion of a Perfect Metric: Why Evaluating AI's Words Is Harder than It Looks. In Proceedings of RANLP 2025 (Varna), pp. 832–842. https://aclanthology.org/2025.ranlp-1.95/ ; arXiv:2508.13816.

### Q5

**13. Crootof, R., Kaminski, M. E., & Price, W. N., II (2023).** Humans in the Loop. Vanderbilt Law Review, 76(2), 429–[last page UNVERIFIED].
- Landing-page abstract: "Second, we identify "the MABA-MABA trap," which occurs when policymakers attempt to address concerns about algorithmic incapacities by inserting a human into a decisionmaking process. Regardless of whether the law governing these systems is old or new, inadvertent or intentional, it rarely accounts for the fact that human-machine systems are more than the sum of their parts: they raise their own problems and require their own distinct regulatory interventions."
  - Gemini's ellipsis skips the "Regardless …" clause.
- Abstract (third contribution): "the panoply of roles humans might be expected to play". The count of nine roles is UNVERIFIED.

**14. Langer, M., Baum, K., & Schlicker, N. (2025).** Effective Human Oversight of AI-Based Systems: A Signal Detection Perspective on the Detection of Inaccurate and Unfair Outputs. Minds and Machines, 35, Article 1. https://doi.org/10.1007/s11023-024-09701-0 (online 5 Nov 2024).
- §2, p.4: "To put it simply, we could say that effective human oversight equals effective error detection in combination with an effective intervention in response to this detection."
- Abstract: "Whereas an SDT perspective on the detection of inaccuracies is straightforward, we demonstrate its broader applicability by detailing the specifics for an SDT perspective on unfairness detection, including the need to choose a standard for (un)fairness."

**15. Oswald, M. (2018).** Algorithm-assisted decision-making in the public sector: framing the issues using administrative law rules governing discretionary power. Phil. Trans. R. Soc. A, 376(2128), 20170359. https://doi.org/10.1098/rsta.2017.0359
- The quote and its page are UNVERIFIED in every version. Hand-check is owed.

**16. Cobbe, J. (2019).** Administrative law and the machines of government: judicial review of automated public-sector decision-making. Legal Studies, 39(4), 636–655. https://doi.org/10.1017/lst.2019.9
- Introduction, AAM p.2: "With that in mind, this paper discusses the key and relevant general grounds for judicial review in English administrative law alongside the technical characteristics of ADM systems so as to determine how legal standards can be applied to the use of ADM systems by public bodies".
- The VoR page is not established.

**17. Henderson, B. (2025).** Maintaining Legitimacy: Artificial Intelligence, Automated Decision Making, and Reasonableness Review under Canadian Administrative Law. UBC Law Review, 58(2), Article 5. https://commons.allard.ubc.ca/ubclawreview/vol58/iss2/5
- Pages and quotes: UNVERIFIED.

**18. Binns, R. (2022).** Human Judgment in algorithmic loops: Individual justice and automated decision-making. Regulation & Governance, 16(1), 197–211. https://doi.org/10.1111/rego.12358 (online 7 Oct 2020)
- Crossref abstract: "Such arguments often make implicit appeal to the notion that each case needs to be assessed on its own merits, without comparison to or generalization from previous cases. This article argues that this notion of individual justice can only be meaningfully served through human judgment."
- Semantic Scholar serves a longer abstract, apparently a preprint version ("judgement", British spelling). Cite the Crossref/VoR wording.

**19. Athey, S. C., Bryan, K. A., & Gans, J. S. (2020).** The Allocation of Decision Authority to Human and Artificial Intelligence. AEA Papers and Proceedings, 110, 80–84. https://doi.org/10.1257/pandp.20201034. Checked in NBER WP 26673, https://doi.org/10.3386/w26673.
- WP printed p.5: "A comparison of these conditions shows that the human's marginal benefit of learning is higher when they hold decision rights (as β ≤ 1) so that êH ≥ êAI . This formalizes a cost of delegating to an AI: when the AI has decision rights, the agent is tempted to "fall asleep at the wheel" since the AI frequently makes the choices."
- Proposition 1, WP printed p.6: "The principal will always prefer an AI with higher E if (i) α is sufficiently low or (ii) | g′(êAI) / g″(êAI)(1−êAI) | ≤ 1." (Formula rebuilt from the layout extraction; hand-check it.)
- After the proof: "Significantly, the analysis in the proof shows that even if α = 1 and there is goal congruence, the principal may not prefer a better E if this has a sufficiently adverse effect on agent incentives (condition (ii) in the Proposition fails)."
- Same page: "when AI is imperfect, P may prefer to reduce the reliability of the AI as a means of encouraging more H effort."
- **Gemini error:** Proposition 1 does not say that at α = 1 a principal "may rationally retain human authority". The α = 1 remark is about preferring a less reliable AI (lower E), and it sits in the proof discussion, not in the Proposition. Whether the AEA VoR wording matches is UNVERIFIED.

**20. Boyacı, T., Canyakmaz, C., & de Véricourt, F. (2024).** Human and Machine: The Impact of Machine Input on Decision Making Under Cognitive Limitations. Management Science, 70(2), 1258–1275. https://doi.org/10.1287/mnsc.2023.4744
- VoR abstract (via S2): "We show that machine input always improves the overall accuracy of human decisions but may nonetheless increase the propensity of certain types of errors (such as false positives). The machine can also induce the human to exert more cognitive efforts, although its input is highly accurate. Interestingly, this happens when the DM is most cognitively constrained, for instance, because of time pressure or multitasking."
- ESMT WP 20-02, §3, p.8: "The DM's objective is then to maximize the expected accuracy of her decision, net of any cognitive costs."
- ESMT WP 20-02, p.11: "In contrast to the human, the machine does not suffer from any cognitive limitations due to its virtually unbounded computing capacity."

**21. de Véricourt, F., & Gurkan, H. (2026).** Is Your Machine Better Than You? You May Never Know. Management Science, 72(1), 558–574. https://doi.org/10.1287/mnsc.2023.4791
- VoR abstract (via S2): "We fully characterize the conditions under which these learning failures occur and explore how mistrusting the machine affects them. These findings provide a novel explanation for human–machine complementarity and suggest guidelines on the decision to fully adopt or reject a machine."
- Note: the VoR abstract names "a so-called verification bias such that the DM verifies the machine's correctness … only if the DM ultimately decides to act on the task". This bears directly on Argument III.

**22. Lebovitz, S., Lifshitz-Assaf, H., & Levina, N. (2022).** To Engage or Not to Engage with AI for Critical Judgments: How Professionals Deal with Opacity When Using AI for Medical Diagnosis. Organization Science, 33(1), 126–148. https://doi.org/10.1287/orsc.2021.1549
- Abstract (VoR via S2): "Only in one department (of the three) did professionals consistently incorporate AI results into their final judgments, achieving what we call engaged augmentation. These professionals invested in AI interrogation practices—practices enacted by human experts to relate their own knowledge claims to AI knowledge claims."
- Discussion, AAM p.36: "By enacting AI interrogation practices, professionals were able to understand the AI result, albeit the opacity they experienced, and demonstrated their willingness to change their initial judgment through reflectively agreeing with the AI claim, overruling it, or synthesizing the two claims."
- Findings, AAM p.24: "the radiologists tended to review the image underlying the AI result in a perfunctory way before ignoring it, or "blowing it off"".
- AAM page numbers include the WRAP cover page.

**23. Raisch, S., & Krakowski, S. (2021).** Artificial Intelligence and Management: The Automation–Augmentation Paradox. Academy of Management Review, 46(1), 192–210. https://doi.org/10.5465/amr.2018.0072
- Abstract quote VERBATIM: "Using a more comprehensive paradox theory perspective, we argue that, in the management domain, augmentation cannot be neatly separated from automation. These dual AI applications are interdependent across time and space, creating a paradoxical tension."

**24. Huq, A. Z. (2020).** A Right to a Human Decision. Virginia Law Review, 106(3), 611–688.
- Printed p.646: "There is simply no such thing as a wholly endogenous algorithm."
- Preceding sentence: "First, all machine-learning tools are at their origin the fruit of specific human design and engineering choices."

### Nearest misses

**Saunders, W., Yeh, C., Wu, J., Bills, S., Ouyang, L., Ward, J., & Leike, J. (2022).** Self-critiquing models for assisting human evaluators. arXiv:2206.05802v2. No published version found (OpenReview lists CoRR only).
- §1, pp.1–2: "A key assumption is that evaluating the assistance task is simpler than evaluating the "base" task. For example, verifying a bug in code is easier than finding bugs."
- §4.2, p.9: "Recognizing errors is easier than avoiding them. Equivalently, verifying solutions is easier than finding them (compare to P ⊆ NP from computational complexity theory)."
- §7.2 Limitations, p.19: "Evaluation is not always easier than generation. For some tasks it will not be possible to find assistance tasks that are simpler to evaluate than the base task."
- Abstract read: models' critiques help humans find flaws; "even large models may still have relevant knowledge they cannot or do not articulate as critiques."

**Michael, J., Mahdi, S., Rein, D., Petty, J., Dirani, J., Padmakumar, V., & Bowman, S. R. (2023).** Debate Helps Supervise Unreliable Experts. arXiv:2311.08702v1. No published version found in the OpenReview search; S2 lists arXiv only.
- Abstract: "debate performs significantly better, with 84% judge accuracy compared to consultancy's 74%"; "52% of errors in human consultancy are due to debaters obfuscating the relevant evidence from the judge".

**Coglianese, C., & Lehr, D. (2017).** Regulating by Robot: Administrative Decision Making in the Machine-Learning Era.
- Record found only as a Penn Carey Law repository item, 2017 (OpenAlex W2599358581).
- Georgetown Law Journal 105(5), 1147–1223: UNVERIFIED. No journal record retrieved, the repository PDF redirected, and S2 rate-limited.

**Daly, P.** Only "Artificial Administration: Administrative Law in the Age of Machines", SSRN 2019 (10.2139/ssrn.3493381; S2 abstract read) was found. The 2023 Australian Journal of Administrative Law 30(2) version with the longer title is UNVERIFIED (no record found).

**Diab, R. (2025).** Vavilov and Generative AI. Alberta Law Review. https://doi.org/10.29173/alr2848 (Crossref, issued 4 Oct 2025; volume, issue and pages not in the record). Full text was behind a bot check.
- Crossref abstract: "The article supports the latter position, suggesting that Vavilov leaves open the possibility that AI-generated decisions can be reasonable, provided their reasons meet the decision-making standard applied to human actors."
- Relevance: a direct Argument II counter-case. Reasonableness review focuses on "the cogency of stated reasons, not how they were generated".

**Parrish, A., Trivedi, H., Perez, E., Chen, A., Nangia, N., Phang, J., & Bowman, S. R. (2022).** Single-Turn Debate Does Not Help Humans Answer Hard Reading-Comprehension Questions. Proceedings of the First Workshop on Learning with Natural Language Supervision (LNLS), Dublin, pp. 17–28. https://doi.org/10.18653/v1/2022.lnls-1.3 ; **arXiv:2204.05212**.

**Bonus lead.** The unnamed EACL SRW 2024 paper in Gemini's Q4 nearest misses has the OpenReview/DBLP record title "The Generative AI Paradox in Evaluation: "What It Can Solve, It May Not Evaluate"" (EACL Student Research Workshop 2024). Authors were not fetched (UNVERIFIED).

---

## 3. Unnamed arXiv ids

All metadata below is from the arXiv API. Relevance notes are my reading.

| arXiv id | Title | Authors | Date (v1) | Published version | Abstract gist / Gemini claim check | Relevance (one line) |
|---|---|---|---|---|---|---|
| 2607.27499 | A dataset of rated conceptual arguments | Emery Cooper, Caspar Oesterheld, Linh Chi Nguyen, Alexander Kastner, Ethan Perez | 29 Jul 2026 | none found | 951 critiques of 442 position texts, 1,458 expert ratings. Gemini's quote located (p.2, item (a)): "On philosophical issues, it is easier (less contentious and subjective) to evaluate arguments than it is to evaluate bottom-line conclusions." Gemini's ellipsis hides the parenthesis. "5–15 minutes" and Opus 4 failure example located | Argument II: evaluation is tractable for arguments but not for conclusions where there is no ground truth |
| 2606.02866 | When Helping Hurts and How to Fix It: Multi-Agent Debate for Data Cleaning | Chirag Parmar, Akshat Mehta, Henglin Wu, Jagadish Ramamurthy, Shweta Medhekar | 1 Jun 2026 | none found | Debate degrades generation (−1.6 to −15.5pp) through critique-induced confusion but improves error detection (+27.4pp F1). "+5.3pp, p<0.05" VERBATIM. Gemini's "n = 50" matches "50 tasks each" (§ Scale) | Verification helps detection but corrupts generation: an asymmetry within the debate setting |
| 2504.11381 | RankAlign: A Ranking View of the Generator-Validator Gap in Large Language Models | Juan Diego Rodriguez, Wenxuan Ding, Katrin Erk, Greg Durrett | 15 Apr 2025 | COLM 2025 (arXiv comment; OpenReview) | Generator-validator gap measured as score correlation over candidate answers. "31.8% on average" located | Models' own generation and validation disagree, so self-verification is not a given |
| 2505.13445 | Trust, But Verify: A Self-Verification Approach to Reinforcement Learning with Verifiable Rewards | Xiaoyuan Liu, Tian Liang, Zhiwei He, Jiahao Xu, Wenxuan Wang, Pinjia He, Zhaopeng Tu, Haitao Mi, Dong Yu | 19 May 2025 | NeurIPS 2025 poster (OpenReview; DBLP conf/nips) | RISE trains solving and self-verification jointly. "echoing the classic P versus NP dichotomy" and "over 69% average accuracy" located | Steelman side: verification as a trainable, easier skill in verifiable-reward maths |
| 2609.05088 | Measuring AI Accountability Through Argumentation Analysis: Can Model Reasoning Withstand Scrutiny? | Daan R. Henselmans, Derck W. E. Prinzhorn, Arno Libert | 4 Sep 2026 | Paris Journal on AI & Digital Ethics, 2026, doi:10.65701/kl7do0n9re (Crossref, online 14 Sep 2026) | Opening sentence VERBATIM: "AI oversight methods rely on ground truth for validation, but what constitutes appropriate AI behavior is contested." Gemini's **Dewey citation NOT LOCATED** in v1 (no "Dewey" string) | Argument II: replaces ground-truth checking with dialectical defensibility (Walton, Govier) |
| 2605.16278 | Keeping an Eye on AI: A Framework for Effective Human Oversight of AI Systems | Susanne Gaube, Markus Langer, Tim Miller, Kevin Baum, … Hanwei Zhang (20 authors) | 9 Apr 2026 | none found | Dagstuhl 25272 framework. "handover, error detection, and synergy" and "Information availability" located | The latest consensus statement of the detection-plus-intervention model (with Langer); a prime target for Paper 2 |
| 2605.21351 | The Human-AI Delegation-Verification Dilemma: Individual Strategies, Collective Equilibria and Sociotechnical Lock-in | Angjelin Hila | 20 May 2026 (v2 5 Jun 2026) | none found | Game-theoretic delegation-verification model; individual delegation aggregates into a prisoner's-dilemma lock-in. "Reflective Augmentation" located only as a split strategy label in Table 1 / Fig. 1 of v2 | Verification as costly collective action, not an individual check |
| 2210.10860 | Two-Turn Debate Doesn't Help Humans Answer Hard Reading Comprehension Questions | Alicia Parrish, Harsh Trivedi, Nikita Nangia, Vishakh Padmakumar, Jason Phang, Amanpreet Singh Saimbhi, Samuel R. Bowman | 19 Oct 2022 | none found | "regardless of whether they have access to arguments or not, humans perform similarly on our task" | Negative human-judging result. This is the two-turn follow-up, **not** the single-turn paper (2204.05212) |
| 2607.24391 | Regulating for AI Legitimacy | Gilad Abiri | 27 Jul 2026 | Cambridge Forum on AI: Law and Governance 2, e17 (2026), doi:10.1017/cfl.2026.10044 (Crossref online 23 Sep 2026) | Legitimacy as a regulatory objective distinct from alignment. Administrative automation "strains reason-giving, participation, and review inside the state" | Arguments II–III: legitimacy is not secured by output performance, which supports the anti-verificationist case |

---

## 4. UNVERIFIED list

| Item | What is unverified | Reason |
|---|---|---|
| Oswald 2018 | "fettering its discretion" quote and its page in any version | Royal Society 403; SSRN bot check; Northumbria AAM host unresolvable; Winchester copy not found |
| Crootof et al. 2023 | Last page (510); the nine roles; "p. 429" locator of the abstract quote | Vanderbilt PDF behind a bot check (curl, WebFetch 403, Chrome PDF viewer gave no text) |
| Henderson 2025 | Pages 415–464; both quotes | UBC PDF behind Cloudflare; metadata only |
| Athey et al. 2020 | AEA VoR wording and page of the quote and Proposition 1 | AEA PDF behind login. Checked in NBER WP only |
| Boyacı et al. 2024 | §3 quotes in the VoR | VoR paywalled. Checked in ESMT WP 20-02 (Nov 2020) |
| de Véricourt & Gurkan | Online date 25 May 2023 | Not in the Crossref record |
| Raisch & Krakowski 2021 | Anything beyond the abstract | Full text not obtained |
| Binns 2022 | Anything beyond the abstract | Wiley behind Cloudflare |
| West et al. 2024 | ICLR pages 47159–47187 | No record with pages seen |
| Davidson et al. 2026 | OpenReview forum pages (venue from API search records only) | OpenReview challenge page |
| Coglianese & Lehr 2017 | Georgetown LJ 105(5):1147–1223 | No journal record retrieved; repository PDF redirected; S2 rate-limited |
| Daly 2023 | Australian Journal of Administrative Law 30(2) article | Only the 2019 SSRN paper found |
| Diab 2025 (Alberta LR) | Volume, issue, pages; full text | Bot check; Crossref has no volume or pages |
| 2609.05088 | Gemini's claim that it cites Dewey | Not located in the v1 text |
| EACL SRW 2024 "Generative AI Paradox in Evaluation" | Authors and pages | Title from OpenReview/DBLP record only |

Leads not in scope here and not checked: doi:10.1287/orsc.2025.20702; doi:10.3389/fpsyg.2026.1954618; "Architecting Human Oversight"; Tomita/Collins; Energy-Based Transformers.
