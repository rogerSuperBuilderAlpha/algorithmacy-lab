---
key: sun2026when
apa: "Sun, X., Pan, T., Wang, Y., Wei, S., Bosch, J. A., Echizen, I., El Ali, A., & Sugawara, S. (2026). *When LLM rationales become user-facing: Effects on trust perception, decision-making, and gaze behaviors* (arXiv:2606.25489v1). arXiv. https://arxiv.org/abs/2606.25489"
authors: "Sun, Xin; Pan, Ting; Wang, Yajing; Wei, Shu; Bosch, Jos A.; Echizen, Isao; El Ali, Abdallah; Sugawara, Saku"
year: 2026
title: "When LLM Rationales Become User-Facing: Effects on Trust Perception, Decision-Making, and Gaze Behaviors"
venue: "arXiv (cs.HC), v1, 24 Jun 2026; a related CHI EA '26 record, 10.1145/3772363.3798613, is named under Caution"
volume: ""
issue: ""
pages: ""
doi: ""
url: "https://arxiv.org/abs/2606.25489"
type: preprint
facets: [F23]
claims: [p0, r23, c4, p5]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "version: arXiv preprint v1 (page 1 margin stamp 'arXiv:2606.25489v1 [cs.HC] 24 Jun 2026'; 58 PDF pages by form-feed count in the text layer: body pp. 1–45, references pp. 45–58; printed page numbers at the foot of each page equal the PDF page numbers); not the CHI EA '26 paper whose Crossref record sits in the same folder; place: ~/iit-playground/dxd_animation_local/pdfs/sun2026when/ (sun2026when.pdf + sun2026when.txt + crossref.json + sha256.txt); date: 2026-12-04; sha256: e7808137703b999342b8390dfea8eb1488ae7b0c7b5021fc46372abcb9d51487 (recomputed with shasum -a 256; matches sha256.txt); card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv v1 PDF (sha256 e7808137…, recomputed, matches sha256.txt; pdfinfo 58 pp.) and its text layer sun2026when.txt (sha256 11c92e58…, recomputed), split by form feed to confirm pages and section headings; crossref.json (the CHI EA record 10.1145/3772363.3798613); ../PAPER_v3.md §3, §6, §7 and README.md claim tags; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: [sun2026reason (spaces)]
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Xin Sun, Ting Pan, Yajing Wang, Shu Wei, Jos Bosch, Isao Echizen, Abdallah El Ali and Saku Sugawara (National Institute of Informatics, University of Amsterdam, Yale, University of Tokyo, CWI, Utrecht; p. 1) ask what happens when an LLM's step-by-step reasoning is shown to the user. Their frame is "auditable trust calibration": a rationale should help a person judge whether an answer is warranted, not persuade by fluency (pp. 1, 3–4). They treat the term as "a design goal, not as a directly measured outcome" (p. 4). Every locus on this card comes from the arXiv v1 text; none comes from the CHI EA paper (see Caution).

1. **Study 1, online (pp. 10–21).** A mixed design: rationale correctness (correct, incorrect) and certainty cue (none, certain, uncertain) within subjects, and rationale presentation (instant, delayed, on demand) between subjects (p. 11). The delayed rationale appeared after "a brief, length-proportional delay" simulating generation (locus 2), and only "the timing or user control of rationale visibility varied" across formats (locus 3). Each participant did six trials (locus 31); 68 Prolific participants were recruited against a G*Power target of 48 (loci 6, 7). The LLM's answer was always correct; only the rationale was flawed in incorrect trials (locus 4), so adoption measures agreement with a correct answer, not discrimination (locus 5).
   - **Presentation format: no reliable effect.** Means across formats were "closely clustered" (locus 8); delayed presentation was "only descriptively higher" for adoption, .95 against .89 instant and .88 on demand (loci 9, 12; p. 18). The text gives no F or p for the format tests; Table 3 (p. 17) gives only means and SDs.
   - **Certainty cue and correctness: reliable effects** on trust in information (F = 5.04, p = .007; F = 7.51, p = .006; loci 10, 11), trust in the LLM system (F = 4.82, p = .009; F = 4.73, p = .030; p. 17), decision confidence (F = 7.42, p < .001; F = 4.51, p = .034; pp. 17–18) and advice adoption (F = 5.54, p = .004; F = 7.19, p = .008, dz = .34; loci 13, 14). Adoption was .96 with certain cues, .91 with none and .84 with uncertain cues (p. 18), and .94 after correct against .86 after incorrect rationales (locus 14).
   - **Qualitative** (pp. 19–21): participants described using rationales to audit the logic, distrusting inconsistent ones, and wanting stepwise, checkable reasoning. The authors treat these themes as context, not as independent evidence (p. 16).
2. **Study 2, lab eye tracking (pp. 21–31).** 54 participants, 12 trials, three within-subject conditions: no rationale, correct rationale, incorrect rationale, with format and certainty held constant (pp. 21–22, 24); one participant was dropped from gaze analyses (locus 16). The authors say Study 1 "narrows the problem from how to reveal rationales" to how users inspect reasoning (locus 15).
   - Rationale condition changed cognitive load (F = 4.15, p = .018), trust in information (F = 9.08, p < .001) and trust in the system (F = 9.37, p < .001) (pp. 27–28), but not decision accuracy (F = 1.40, p = .250; locus 17) or decision confidence (F = 1.44, p = .242; p. 29). They conclude that Study 2 gave no evidence that rationales improved accuracy or confidence (locus 18).
   - Gaze: incorrect rationales drew more scanning of the claim-and-evidence area than correct ones (locus 19), and larger pupil diameter on the rationale, but not more or earlier fixations on it (locus 20). Gaze contrasts with the no-rationale condition are confounded with layout, as the authors say (p. 26).
3. **Exploratory prediction (pp. 32–38).** Classifiers on gaze features retrospectively classified median-split self-reports at accuracies of about .67–.72 for trust, load and confidence and up to .84 for decision accuracy (p. 35); the authors flag label-definition leakage from full-sample median splits (p. 33) and a high base rate for accuracy (p. 35).

Their discussion: "the strongest effects came less from how rationales were disclosed than from their epistemic quality" (locus 22); rationales can change trust or following "but these changes do not necessarily translate into better objective performance" (locus 23); and the first of their design considerations is "Prioritize rationale quality over presentation format." (p. 41), while presentation format is not "irrelevant in all settings" (locus 24).

## What the paper uses it for

- **p0 (display, order and content selection change detection and choice, not only ratings).** The text splits P0.
  - *Display timing: cuts against, weakly.* Holding content constant and varying only when or whether the rationale was visible (locus 3) produced no reliable effect on trust, confidence or adoption (loci 1, 8, 12). This is the closest test in the library so far of P0's display arm on generated text, and it came out null. It is weak evidence: the format factor was between subjects with about 22–23 per group (Figure 1 text layer; not checked on the page image), the text reports no test statistic for it, on-demand viewing was not logged, and the authors say the null "should not be over-interpreted" (loci 30, 33). It is also not a stream: "delayed" shows the whole rationale after a pause (locus 2). Cite it as one null on reveal timing, not as evidence that display does not matter.
  - *Content selection: supports, with a limit.* With display fixed, what the rationale said (correct or flawed) and how certain it sounded moved a choice, advice adoption, as well as ratings (loci 13, 14). This is the shape P0 predicts for content. The limit: the answer was always correct, so "adoption" is agreement with a correct answer, and a drop in adoption after a flawed rationale is unwarranted doubt as much as detection (loci 5, 28; the authors say so on p. 43). In Study 2, rationale presence and correctness did not change decision accuracy (locus 17). So content changed whether people followed advice, but not whether they got the claim right.
  - Triage (`triage/RUN7_A.md`, row U3) read this as "Against P0 for timing ... Content selection survives". The full text agrees on direction and adds the two limits above: the timing null is underpowered and partly confounded by the authors' own account, and the content effect is on adoption, not on accuracy.
- **r23 (on-screen text is an image; display, order and content are the animation).** Narrows it. The authors call rationales "interface cues" (locus 21) and "a consequential interface cue" for certainty wording (locus 25), which fits R23's claim that the text on screen is a designed display. But their result says that of the three things R23 names, content mattered and display timing did not, in this task. R23 can be cited with this source only for the content element.
- **c4 (an LLM interface is an animation).** Narrows. The study is about the reasoning text an LLM shows, and the delayed condition simulates a generation interval (locus 2). Its finding that reveal timing did not matter while wording did cuts against reading the interface's value as lying in its timing; it says nothing about animation as such (my reading).
- **p5 (character craft raises liking and confidence; decision craft raises quality).** Bears on P5a, partly. A one-sentence certainty cue in the first person ("I feel very certain about how I think about this question", p. 11) is closer to manner than to decision content (my classification). It raised trust, confidence and adoption (loci 10, 13; p. 17). P5a's other half, that manner does not raise discrimination, cannot be tested here: the answer was always correct, so discrimination between right and wrong output was not measured (loci 5, 28). Study 2's null on accuracy (locus 17) concerns rationale presence and correctness, not manner. Cite for "a certainty phrase moved ratings and adoption"; not for P5a's discrimination claim and not for P5b.

## Loci

All loci are from the arXiv v1 text layer (`sun2026when.txt`). Page numbers are PDF pages counted by form feeds in the text layer; they equal the printed page numbers at the foot of each page. The layer is single-column. I matched each quotation by a script that collapses whitespace and rejoins words broken at line-end hyphens (scratchpad helper, run 2026-12-04): all 33 loci found (34 strings; locus 26 is two fragments), 4 of them also by a plain `grep -F` on one line (loci 9, 32, 33 and one fragment of 26); the others span line breaks. The short phrases and test statistics quoted in the sections above were checked the same way (15 of 15 found). Loci 29–33 are listed out of page order. Locus 26 crosses a page break with a page number between its halves and is quoted as two fragments, each found. Curly apostrophes are as in the text layer.

1. "Study 1 showed no reliable presentation-format effects; instead, rationale correctness and certainty framing influenced the trust in the information, trust in the LLM system, and decision confidence." Abstract, p. 1.
2. "In the delayed condition, the answer appeared first and the same rationale appeared after a brief, length-proportional delay, simulating a short generation interval while keeping the content unchanged" §3.1.1, p. 11.
3. "Across the three presentation conditions, the factual query, LLM answer, rationale text, certainty cue, response options, and questionnaire items were kept constant; only the timing or user control of rationale visibility varied." §3.1.1, p. 11.
4. "Across all conditions, the LLM’s binary answer was always factually correct; only the reasoning trace varied." §3.1.1, p. 13.
5. "This means that advice adoption in this study reflects whether participants agreed with a correct answer, not whether they discriminated between correct and incorrect AI advice." §3.1.1, p. 13.
6. "A priori G*Power [71] analysis suggested 48 participants to detect a medium effect (f = 0.25) with 90% power." §3.1.3, p. 15.
7. "We recruited 68 English-speaking participants via the crowd-sourcing platform Prolific [72]." §3.1.3, p. 15.
8. "Across presentation formats, descriptive means were closely clustered for trust in information (M = 3.91–4.03), trust in LLM system (M = 3.70–3.83), and decision confidence (M = 5.59–5.66)." §3.2, p. 16.
9. "Delayed presentation was only descriptively higher for advice adoption" §3.2, p. 16.
10. "Certainty cue had a significant effect (F = 5.04, p = .007)." §3.2, Trust in information, p. 17.
11. "Rationale correctness also had a significant effect (F = 7.51, p = .006)" §3.2, Trust in information, p. 17.
12. "Presentation format showed no reliable effect, although adoption was descriptively highest in the delayed condition" §3.2, Advice adoption, p. 18.
13. "Certainty cue had a reliable effect (F = 5.54, p = .004)" §3.2, Advice adoption, p. 18.
14. "reliable effect (F = 7.19, p = .008, dz = .34), with higher adoption after correct (M = .94, SD = .24) than incorrect rationales (M = .86, SD = .35)." §3.2, Advice adoption, p. 19 (the sentence begins on p. 18).
15. "This narrows the problem from how to reveal rationales to how users inspect and respond to reasoning that appears reliable, uncertain, or flawed." §4, p. 21.
16. "One participant was excluded from gaze analyses owing to insufficient gaze data quality, yielding 53 participants for gaze-based analyses." §4.1.4, p. 26 (the section begins on p. 25).
17. "Rationale condition did not significantly affect participants’ decision accuracy (F = 1.40, p = .250)." §4.2, p. 28.
18. "Study 2 did not provide evidence that showing rationales improved objective decision accuracy or decision confidence in this task." §4.2, p. 29.
19. "incorrect rationales produced more context-oriented scanning than correct rationales, with higher fixation counts, saccade counts, and saccade lengths" §4.3, Context/evidence AOI, p. 29.
20. "Thus, participants did not fixate incorrect rationales more often or earlier, but viewing them was associated with larger pupil responses" §4.3, Rationale AOI, p. 31.
21. "Once shown to users, rationales become interface cues that influence trust perception and decision-making behaviors." §6, p. 38.
22. "the strongest effects came less from how rationales were disclosed than from their epistemic quality" §6, p. 38.
23. "Rationales can change how much users trust or follow AI advice, but these changes do not necessarily translate into better objective performance." §6.1, p. 38.
24. "This does not mean that presentation format is irrelevant in all settings. Rather, it suggests that reveal mechanics alone cannot solve the core trust problem." §6.3, p. 41.
25. "Certainty framing was a consequential interface cue in Study 1, affecting trust- and decision-related judgments." §6.3, p. 42.
26. "Study 1 also used a small item pool of six counterbalanced items, one per condition, so its condition effects are partly confounded with" (p. 42) … "item difficulty and should not be interpreted as item-generalized estimates" (p. 43). §6.4.
27. "Because Study 1 used a gender-balanced online sample, whereas Study 2 used a younger, predominantly female laboratory sample" §6.4, p. 43.
28. "Because the LLM’s answer was always correct, the studies cannot test whether users appropriately reject incorrect AI advice." §6.4, p. 43.
29. "Each participant completed six trials, one for each combination of Rationale Correctness and Certainty Cue." §3.1.1, p. 13.
30. "In the on-demand condition, we did not log whether participants revealed the rationale or how long they viewed it." §6.4, p. 43.
31. "Rationale Presentation Format, a between-subjects factor, was tested with one-way between-subjects ANOVAs on participant-level means." §3.1.3, p. 16.
32. "arXiv:2606.25489v1 [cs.HC] 24 Jun 2026" Margin stamp, p. 1.
33. "the absence of presentation-format effects should not be over-interpreted" §6.4, p. 43.

## Caution

- **Two versions, one card.** The folder's `crossref.json` is the record for a different object: Sun, X., Wei, S., Bosch, J. A., Echizen, I., Sugawara, S., & El Ali, A. (2026). Seeing the reasoning: How LLM rationales influence user trust and decision-making in factual verification tasks. In *Proceedings of the Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–7). ACM. https://doi.org/10.1145/3772363.3798613 (Crossref: CHI EA '26, Barcelona; published 13 Apr 2026; six authors; no abstract in the record). The text held and read is the arXiv v1 preprint, with eight authors (Pan and Wang are not on the Crossref record). I searched the arXiv text for "CHI", "extended abstract", "3798613" and "Seeing the Reasoning": no hit refers to the CHI EA paper ("CHI" occurs 20 times in the text, all in reference-list entries for other CHI and CHI EA papers, e.g., refs. [70] and [91]; "extended abstract" occurs only in those entries; "3798613" does not occur; the one "seeing the reasoning" hit is the ordinary phrase on p. 8; reference [47] is a different Sun et al. paper). The arXiv text therefore does not say whether CHI EA's study is the same as arXiv Study 1. **That they report the same Study 1 is [unverified]**; the shared title words, authors and task make it plausible, nothing more. Do not cite numbers from this card as the CHI EA paper's. If the paper cites the CHI EA DOI, the CHI EA text must be read first.
- **The format null is weak by the authors' own account.** No F, p or effect size is given in the text for presentation format, only means (Table 3, p. 17) and the words "no reliable effect" (locus 12). The design gave about 22–23 participants per format (Figure 1 text layer, p. 6; the layer is garbled and I did not check the image), each doing six trials on six items with condition partly confounded with item (locus 26). On-demand viewing was not logged (locus 30). The G*Power target of 48 was for "a medium effect (f = 0.25)" (locus 6), and the text does not say which factor it was computed for. A small format effect is not ruled out.
- **"Delayed" is not streaming.** The rationale appears whole after a length-proportional delay (locus 2). No condition revealed text token by token. Do not cite this as a streaming study.
- **Adoption is not accuracy.** Because the answer was always correct (locus 4), Study 1's adoption effects of correctness and certainty measure agreement with a correct answer, and the authors say a drop after a flawed rationale may be "unwarranted doubt toward a correct answer" (p. 43). Study 2 measured decision accuracy and found no effect (locus 17). Cite adoption as a choice that moved, not as a better choice.
- **Samples differ.** Study 2 was 88.9% female and 96.3% aged 18–34 (Table 4, p. 22; p. 22 text); Study 1 was gender-balanced (locus 27). The authors read the two studies as "conceptual replication under different populations" (p. 43).
- **Gaze prediction.** The predictive results are retrospective (the response/rating AOI was included; p. 33) and the median-split labels leak across folds (p. 33). The Spaces note's line "Gaze features predicted trust and decision states post hoc" should carry that caveat.
- **AI disclosure.** The authors used "OpenAI GPT-based tools (i.e., GPT-5.4) for language editing" (p. 45). Not a concern for the findings; noted for completeness.
- **Spaces note `sun2026reason`.** It was read partial (abstract, §1 opening, Study 2 summary). Its statements agree with the full text. Its claim that "Presentation timing had no reliable effect on trust" is right but understates the limits above.
- **What I read.** The whole arXiv text, pp. 1–45, and the reference entries cited on this card ([44]–[47], [65]). Figures 1–8 only through the text layer, which renders them as scattered labels; I did not view page images. Table values were read from the text layer.

## Verification notes (S6)

- Metadata: the APA line, authors, title, arXiv ID and v1 date match p. 1 of the PDF (margin stamp and author block). crossref.json is the CHI EA '26 record "Seeing the Reasoning …" (six authors, pp. 1–7, 13 Apr 2026, no abstract), as the card says. The CHI EA ↔ arXiv relation stays **[unverified]**: the arXiv text does not mention the CHI EA paper, its title or its DOI.
- Corrected the card's account of its own search: "CHI" is not found only inside "Machine"; it occurs 20 times, all in reference entries for other CHI / CHI EA papers. The conclusion (no reference to the CHI EA paper) is unchanged.
- All 34 quotation strings found; each sits on the page given. Locus 16's parenthesis clarified: the quoted sentence is wholly on p. 26; it is §4.1.4 that begins on p. 25.
- Numbers checked: N = 68 (23/22/23 by format, Figure 1 text), G*Power 48; all Study 1 F, p, dz and means (trust, system trust, confidence, adoption .96/.91/.84, .94/.86, .95/.89/.88); Study 2 N = 54/53, 12 trials (p. 24), F = 4.15, 9.08, 9.37, 1.40, 1.44; 88.9% female, 96.3% aged 18–34; classifier accuracies .67–.72 and leakage/base-rate caveats (pp. 33, 35, 44). No F or p for presentation format appears in the text (p. 16 says the factor was tested by one-way ANOVA; only means are reported).
- P0 split (display null weak; content supports with the adoption-not-accuracy limit), r23, c4 and p5 readings are fair to the text.

