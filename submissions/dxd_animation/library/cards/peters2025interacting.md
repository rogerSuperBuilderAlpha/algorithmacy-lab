---
key: peters2025interacting
apa: "Peters, T. M., & Scharlau, I. (2025). Interacting with fallible AI: Is distrust helpful when receiving AI misclassifications? *Frontiers in Psychology*, *16*, Article 1574809. https://doi.org/10.3389/fpsyg.2025.1574809"
authors: "Peters, Tobias M.; Scharlau, Ingrid"
year: 2025
title: "Interacting with fallible AI: is distrust helpful when receiving AI misclassifications?"
venue: "Frontiers in Psychology"
volume: "16"
issue: ""
pages: "1574809"
doi: "10.3389/fpsyg.2025.1574809"
url: "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2025.1574809/full"
type: article
facets: [F25]
claims: [p4, m3, p2, p5]
role: contrast
load: exists
read_depth: full_text
object_read: "version: publisher version of record, corrected (Frontiers PDF, 17 pp., pdfinfo; printed page numbers 01–17 equal PDF pages; p. 1 gives 'RECEIVED 11 February 2025', 'ACCEPTED 08 April 2025', 'PUBLISHED 27 May 2025' and 'CORRECTED 15 September 2026', and the correction note on p. 14 reads 'This article has been corrected with minor changes. These changes do not impact the scientific content of the article.'; pdfinfo CreationDate 15 Sep 2026; CC BY, p. 1); crossref.json gives volume 16, article number 1574809, published 2025-05-27, CC BY 4.0, authors Tobias M. Peters and Ingrid Scharlau; place: ~/iit-playground/dxd_animation_local/pdfs/peters2025interacting/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + crossref.json + sha256.txt), fetched from https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2025.1574809/pdf (FETCH_LOG.tsv, route explicit_url); date: 2026-12-04; sha256 of the PDF: 04e448fd1a91db5591c4cd83fd9b7327bb834bca4b8208153509f5a96b681058 (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: 2a69c012bc1c2f04fb717409e9318388889eaa6dc39ff545ca2be6034a1342af; sha256 of .ro.txt: 5f5e9c1fb998fe946090f3dd923463200c29b740b6589f8ef64e0ddc565a8e5a; the Supplementary Material (exact instructions) and the OSF and GitHub materials were not held or read; the pre-correction version was not compared; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "Frontiers PDF, corrected version of record (sha256 04e448fd…, recomputed, matches sha256.txt) with its .ro.txt (5f5e9c1f…) and layout .txt (2a69c012…), pp. 1, 3–14 read; crossref.json; ../PAPER_v3.md §6 (P2a, P4a, P5), §7.1, §7.4; triage/RUN7_C.md row 12; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Tobias Peters and Ingrid Scharlau (Paderborn University) ask whether telling people to distrust an AI before they use it helps them when the AI errs. Their abstract answer: "Our results indicate that this instruction does not improve but rather worsens the participants’ performance" (locus 1, p. 1). Self-reports showed "a decrease in trust and an increase in distrust following the decline in AI’s classification quality, with no difference between the two instructions" (locus 2, p. 1). They also offer a Bayesian signal detection procedure for separating over- and under-reliance (p. 1).

**Design** (pp. 3–7). Four sub-experiments: two image tasks (abstract "Forms" classified by hidden rules; "Real or Fake" photos vs AI-generated images), each run in a lab (N = 61) and online (N = 70) (p. 4). Session 1: the same images without AI. Session 2, at least a day later: with mock-up advice; "The study does not include actual AI-generated classification" (locus 25, p. 3). Two instructions, given once before Session 2: the information-only group heard that "a validation test revealed that the current AI model was very good at the task" (locus 23, p. 6). In the distrust condition, participants "received the same information but in a different order" (locus 3), were told errors can be obvious and that intuition helps, and "were advised to make use of the AI classifications but to remain cautious and decide for themselves when to rely on it" (locus 4) (p. 6). "This information was provided in advance to ensure that participants adhered to the instructions" (locus 27, p. 6). The advice then got worse without notice: "Unbeknownst to the participants, the accuracy of the supposed AI advice was determined by Bernoulli sampling with a likelihood of 0.9 in the pre- and post-error trials" (locus 5); "During the error trials, this likelihood decreased block-wise (0.75, 0.6, 0.45)" (locus 6) (p. 6). Nine blocks of 24, 216 trials. Trust, distrust and self-reported use were asked after every two blocks (p. 6).

**Analysis.** "For the SDT analysis, we adapted the Bayesian modeling approach described in Lee (2008); Lee and Wagenmakers (2014)" (locus 37, p. 6): a hierarchical model with per-participant d′ and c, a log-linear correction, and d′ differences between Session 2 and Session 1, also split by whether the advice was correct (pp. 6–7). A positive split difference on correct advice with a difference near zero on incorrect advice is their definition of appropriate reliance (p. 7).

**Results.**
- Phases: d′ was 2.0 in both conditions before the errors (locus 19), fell to 1.3 and 1.4 during them (locus 20), and was 2 again after (p. 8). Hypothesis 3, better performance after the errors, was not supported (p. 8).
- Instruction: the gain over Session 1 was "slightly lower (M = 0.85, [0.78, 0.93])" with the distrust instruction than without it "(M = 0.89, [0.82, 0.95])" (locus 7, p. 8); the intervals overlap. "Out of four experiments, only one indicated a benefit of the distrust instruction" (locus 9, p. 10), and in the online Forms study "a reverse pattern is present" (locus 28, p. 8).
- Split by advice correctness (p. 9): on incorrect advice the conditions overlap, (M = −0.68, [−0.79, 0.57]) vs (M = −0.64, [−0.76, −0.52]) (loci 21, 22); the upper bound "0.57" for the information-only condition is positive in the source, which looks like a dropped minus sign [unverified]. The difference is "only a tendency of reduced worsening" (locus 12). On correct advice, d′ was 1.5 vs 1.4 (locus 34), and the difference "does not include 0 with a mean value of –0.13" (locus 10). Their reading: "at most a small reduction of over-reliance in the distrust condition, while this came at the cost of under-reliance" (locus 11).
- Acceptance rates did not differ by condition: "Difference by Condition for acceptance rate: BF10 = 0.07." (locus 26, p. 10; Table 3).
- Discussion summary: "Overall, the distrust instruction led to no change in performance, with a small tendency to worsen performance instead of improving it" (locus 8, p. 10).
- Self-report (pp. 10–12): trust fell and distrust rose at the third time point. The rise in distrust was larger in the information-only condition (Contrast 2 × Condition, −0.11 [−0.21, −0.01]; p. 10, Table 7, p. 12), which qualifies the abstract's "no difference between the two instructions" (locus 2). But "the first drop in AI advice quality (from 90% to 75% correctness) does not lead to a substantial change in the self-report" (locus 15, p. 12). Trust and distrust "did not revert to their initial levels after the advice quality improved" (locus 32, p. 13), while performance did: the error phase "did not alter the participants’ usage of AI advice" (locus 17), and "the participants improved due to the advice, while the increased exposure to wrong advice did not alter this" (locus 31) (p. 12).

**Disclaimers.** The authors draw the parallel themselves: LLM chatbot disclaimers "resemble our distrust instructions, as they indicate that the generated output may be false or contain wrong information, and should therefore be checked or approached with caution" (locus 13, p. 10), and "such disclaimers may not be effective in shaping how people interact with AI or how they use the generated output" (locus 35, p. 10). They note the opposite result of Bo et al. (2024) (locus 36) and suggest timing matters: there "the disclaimer was presented continuously throughout the interaction, which might be more effective than displaying it only beforehand" (locus 14, p. 11).

**Limits they state.** Single-item trust and distrust; low stakes; and "it was not ensured or directly tested whether the participants could accurately recognize the quality of the advice" (locus 18, p. 13).

## What the paper uses it for

- **P4a (a staged cue adds detection to a bounded update): does not test it, and narrows what a cue may be.** The distrust instruction is a one-time, general caution given before any advice (loci 4, 27), not a cue showing what changed and not timed to the change. What it shows is that such a general vigilance notice did not raise performance and lowered the benefit of correct advice (loci 8, 10, 11). That supports Hunt's (2026a) prediction of no gain from passive notices, which PAPER_v3 already cites at P4a, and the model's ordering in which bounding comes first and the cue is auxiliary. It is not evidence against a staged cue of the kind P4a describes (my reading). The authors' own conjecture, that a disclaimer shown throughout may work better than one shown beforehand (locus 14), bears on P4b's timing (my reading).
- **m3 and P4 premise (intuitive governance tracking from results): mixed.** The decline in advice quality was never announced (locus 5). People noticed it in self-report, but only after the larger drops: the drop from 90% to 75% left self-reports unchanged (locus 15). Their *use* of the advice, as the authors infer it from performance, was the same before and after the error phase (loci 17, 31), and self-reported use returned to its initial level afterwards (p. 13); their self-reported trust stayed down after the advice recovered while performance recovered (locus 32). So people tracked a large, sustained change from results, slowly and in feeling more than in action; a small change went unregistered. Detection of the change was never measured directly (locus 18). This fits §7.1's point from Parasuraman and Manzey that experience moves people more than being told, but on self-report only (my reading). The change here is a drop in accuracy, not a change of rule.
- **P2a (disclosing label): context.** The instruction resembles the generic disclaimers PAPER_v3 already reports as ineffective (Knor et al., 2026), and the authors make that link (locus 13). P2a's label says whose interest placed an item; this paper tests nothing of that kind.
- **§7.4 and P5 (scoring d′ and c): a methods option, with a gap.** The hierarchical Bayesian SDT with per-participant estimates and a log-linear correction (locus 37) suits unequal counts of correct and incorrect items, which §7.4's planted errors (one unit in four) will also have. But the paper estimates c and never reports it; its conclusion says SDT let them analyse responses "without any potential response biases" (locus 29), which treats c as a nuisance rather than a result (my reading). For §7.4, where bias is a primary outcome, take the method and report c.
- **Against the triage note** (RUN7_C row 12). The triage, from the abstract, read the paper as against vigilance notices and said "Experiencing the decline moved trust; being told to doubt did not." The text supports the first part with a correction to its strength: the overall effect of the instruction is a small tendency with overlapping intervals (loci 7, 8), and "worsens" in the abstract (locus 1) rests mainly on the correct-advice difference (locus 10). The second part holds for self-reported trust only: experiencing the decline did not change how people used the advice afterwards, as inferred from pre- vs post-error performance (loci 17, 31). The first part also needs a qualifier: distrust rose more in the information-only group (p. 10), so the instructions did differ on one self-report contrast.

## Loci

Printed page numbers (01–17 at the foot of each page), equal to PDF pages. Each quotation was checked with a scratch script (python3 -I, outside the repo) that collapses whitespace and searches both the whole `peters2025interacting.ro.txt` and per-page pdftotext layers: 37 of 37 found on the page given. Dashes and primes as in the source (the source mixes "–" and "−" for minus signs, and "d′" and "d’").

1. "Our results indicate that this instruction does not improve but rather worsens the participants’ performance." Abstract, p. 1.
2. "indicate a decrease in trust and an increase in distrust following the decline in AI’s classification quality, with no difference between the two instructions." Abstract, p. 1.
3. "Participants in the distrust condition received the same information but in a different order." §2.3.2, p. 6.
4. "They were advised to make use of the AI classifications but to remain cautious and decide for themselves when to rely on it" §2.3.2, p. 6.
5. "Unbeknownst to the participants, the accuracy of the supposed AI advice was determined by Bernoulli sampling with a likelihood of 0.9 in the pre- and post-error trials." §2.3.2, p. 6.
6. "During the error trials, this likelihood decreased block-wise (0.75, 0.6, 0.45)." §2.3.2, p. 6.
7. "the improvement in Session 2 in the distrust condition was slightly lower (M = 0.85, [0.78, 0.93]) than the improvement in the information-only condition (M = 0.89, [0.82, 0.95])." §3.1, p. 8.
8. "Overall, the distrust instruction led to no change in performance, with a small tendency to worsen performance instead of improving it." §4, p. 10.
9. "Out of four experiments, only one indicated a benefit of the distrust instruction." §4, p. 10.
10. "For the trials in which the advice was correct, we see that the 95% HDI of the condition difference does not include 0 with a mean value of –0.13." §3.1, p. 9.
11. "the detailed d’ differences indicate at most a small reduction of over-reliance in the distrust condition, while this came at the cost of under-reliance" §3.1, p. 9.
12. "Thus, only a tendency of reduced worsening due to incorrect advice in the distrust condition in comparison to the information-only condition is observed." §3.1, p. 9.
13. "Such disclaimers resemble our distrust instructions, as they indicate that the generated output may be false or contain wrong information, and should therefore be checked or approached with caution." §4, p. 10.
14. "What may be important is that in this study, the disclaimer was presented continuously throughout the interaction, which might be more effective than displaying it only beforehand." §4, p. 11.
15. "the first drop in AI advice quality (from 90% to 75% correctness) does not lead to a substantial change in the self-report." §4, p. 12.
16. "However, the self-reported trust and distrust indicate that they noticed the worsening of AI advice during the error phase." §4, p. 12.
17. "which indicates that the error phase did not alter the participants’ usage of AI advice" §4, p. 12.
18. "Furthermore, it was not ensured or directly tested whether the participants could accurately recognize the quality of the advice." §4.1, p. 13.
19. "In the pre-error phase, the d′ estimate in the information-only condition centers at 2.0 [1.8, 2.3] and at 2.0 [1.8, 2.2] in the distrust condition." §3.1, p. 8.
20. "In the error phase, both estimates drop to mean values of 1.3 [1.1, 1.57] and 1.4 [1.2, 1.6] in the information-only and the distrust condition, respectively." §3.1, p. 8.
21. "(M = −0.68, [−0.79, 0.57])" §3.1, p. 9 (information-only, incorrect advice).
22. "(M = −0.64, [−0.76, −0.52])" §3.1, p. 9 (distrust, incorrect advice).
23. "Participants in the information-only condition were informed that a validation test revealed that the current AI model was very good at the task" §2.3.2, p. 6.
24. "This article has been corrected with minor changes. These changes do not impact the scientific content of the article." Correction note, p. 14.
25. "The study does not include actual AI-generated classification" §2, p. 3.
26. "Difference by Condition for acceptance rate: BF10 = 0.07." Table 3 note, p. 10.
27. "This information was provided in advance to ensure that participants adhered to the instructions." §2.3.2, p. 6.
28. "In the online version of the same scenario, a reverse pattern is present" §3.1, p. 8.
29. "Third, by employing Signal Detection Theory, we were able to analyze the participants’ responses without any potential response biases." §4.2, p. 13.
30. "CORRECTED 15 September 2026" Front matter, p. 1.
31. "Thus, on average, the participants improved due to the advice, while the increased exposure to wrong advice did not alter this." §4, p. 12.
32. "which did not revert to their initial levels after the advice quality improved." §4.2, p. 13.
33. "Due to the prolonged exposure to, and higher frequency of errors in, the second phase, we expect participants to be more aware of wrong advice" §1, p. 3.
34. "the d′ values in the information-only condition (M = 1.5, [1.5, 1.6]) are higher than the values of the distrust condition (M = 1.4, [1.3, 1.5])" §3.1, p. 9.
35. "The present results indicate that such disclaimers may not be effective in shaping how people interact with AI or how they use the generated output." §4, p. 10.
36. "However, in another study, disclaimers mitigated over-reliance (Bo et al., 2024)." §4, p. 11.
37. "For the SDT analysis, we adapted the Bayesian modeling approach described in Lee (2008); Lee and Wagenmakers (2014)." §2.5.1, p. 6.

## Caution

- **Abstract stronger than results.** "Worsens" (locus 1) against "no change ... with a small tendency to worsen" (locus 8) and overlapping overall intervals (locus 7). Cite the correct-advice difference (locus 10) and the null on acceptance rates (locus 26), not a general harm.
- **The instruction differs from the control in order and emphasis** (loci 3, 4), given once before the task (lab participants were also told verbally that they would receive AI support; online participants received the same written instructions and had to summarise them, pp. 6–7). The exact wording is in Supplementary Material that was not held [unverified].
- **Probable sign typo** in locus 21's interval [unverified].
- **c is never reported** although estimated (p. 6; locus 29).
- **Mock-up AI, low stakes, German-speaking samples** (pp. 3, 4, 13); lab participants were mostly female students (78.68%, p. 4).
- **Corrected version.** The held PDF is the version corrected on 15 September 2026 (loci 24, 30); the original May 2025 version was not compared. crossref.json carries no correction or update-to record, so the correction date rests on the PDF alone.
- **What I read.** The whole article, pp. 1–17, including Tables 1–8, the Appendix (self-reported reliance, p. 17) and figure captions; figures not viewed as images; the reference list not checked entry by entry.

## Verification notes (S6)

- 36 of 37 loci found verbatim in `peters2025interacting.ro.txt` on the page given; locus 2 matches once the text layer's "ﬁ" ligature in "classiﬁcation" is read as "fi". Metadata matches crossref.json (title, authors, Frontiers in Psychology 16, article 1574809, DOI, 2025-05-27, CC BY 4.0). Hashes recomputed and match. No provenance.txt in the folder.
- Version: p. 1 shows "PUBLISHED 27 May 2025" and "CORRECTED 15 September 2026"; the correction note is on p. 14. crossref.json has no update-to or correction record; added to Caution.
- Confirmed: "no change in performance, with a small tendency to worsen" (p. 10); −0.13 (p. 9); 90% → 75% leaves self-report unchanged (p. 12); interval "[−0.79, 0.57]" printed as such (p. 9), sign typo kept [unverified]; BF10 = 0.07 (Table 3, p. 10); 0.85 vs 0.89; d′ 2.0 / 1.3–1.4 / 2; c estimated (p. 6) but never reported.
- **Omitted caveat added.** The abstract's "no difference between the two instructions" on self-report is qualified by the paper's own Table 7: the rise in distrust at time point 3 was larger in the information-only condition (Contrast 2 × Condition −0.11 [−0.21, −0.01]; pp. 10, 12). Added to Results and to the triage bullet.
- **Overstatement corrected.** "Use of the advice did not change across phases" rests on the authors' inference from equal pre- and post-error performance (p. 12); performance fell during the error phase, and self-reported use dipped and recovered (p. 13). Reworded in the m3 bullet and the triage bullet.
- Page fixes: sample sizes N = 61 / 70 and 78.68% female are on p. 4, not p. 5; German-speaking samples pp. 3, 4, 13.
