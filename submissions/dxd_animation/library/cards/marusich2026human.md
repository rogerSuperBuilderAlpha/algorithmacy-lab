---
key: marusich2026human
apa: "Marusich, L. R., Dhooghe, M. G. K., Bakdash, J. Z., & Kantarcioglu, M. (2026). *Human decision-making with persuasive and narrative LLM explanations* (arXiv:2605.23867v1). arXiv. https://doi.org/10.48550/arXiv.2605.23867"
authors: "Marusich, Laura R.; Dhooghe, Mary Grace Kozuch; Bakdash, Jonathan Z.; Kantarcioglu, Murat"
year: 2026
title: "Human Decision-Making with Persuasive and Narrative LLM Explanations"
venue: "arXiv (cs.HC)"
volume: ""
issue: ""
pages: ""
doi: "10.48550/arXiv.2605.23867"
url: "https://arxiv.org/abs/2605.23867"
type: preprint
facets: [F25]
claims: [p5, m5, p0]
role: support
load: exists
read_depth: full_text
object_read: "version: arXiv v1 preprint, 25 PDF pages with printed page numbers equal to PDF pages; p. 1 carries the stamp 'arXiv:2605.23867v1 [cs.HC] 22 May 2026'; footer 'Preprint.' on p. 1; csl.json (DataCite) gives version 1 and CC BY 4.0; no venue printed; main text pp. 1–10, references pp. 10–12, Appendix A (prompts, response examples, text analyses, trial screenshot, newer-model comparison, OSF link) pp. 12–25; place: ~/iit-playground/dxd_animation_local/pdfs/marusich2026human/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + csl.json + sha256.txt), fetched from https://arxiv.org/pdf/2605.23867 (FETCH_LOG.tsv, route arxiv_preprint); date: 2026-12-04; sha256 of the PDF: 8f62176521c31f20812604997b0e190d9e34d08894a94733b9a6e89fd20d3d17 (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: 7fa00150dd8583221d07192746d0da6b973066744fd3923b6fbda8801c7296b3; sha256 of .ro.txt: 48120c6250398acd1bc244ba845b0fe45b3283f43710e49f01317383c7a6781a; the OSF stimuli, data and code were not opened; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv v1 PDF (sha256 8f625217…, recomputed, matches sha256.txt) with its .ro.txt (48120c62…) and layout .txt (7fa00150…), pp. 1–9 and 13–16 read and p. 8 (Fig. 2, Table 2) viewed at 200 dpi; csl.json (DataCite; no crossref.json or provenance.txt held); ../PAPER_v3.md §6 (P0, P5a–c), §7.4; triage/RUN7_C.md row 6; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Laura Marusich (DEVCOM Army Research Laboratory), Mary Grace Kozuch Dhooghe and Jonathan Bakdash (University of Texas at Dallas) and Murat Kantarcioglu (Virginia Tech) ask whether LLM-written narrative explanations, and how persuasive they are, change decisions made with an AI prediction. Their headline: persuasiveness "did not meaningfully impact decision accuracy over a simple AI prediction alone" (locus 1), and "narratives increased reliance on AI, but both when the AI prediction was correct and incorrect" (locus 2) (abstract, p. 1).

**Design** (pp. 4–6). Two UCI datasets (Census income, Student performance); GPT-4o predictions at temperature 0.1. Four explanation conditions × two datasets, "40 participants in each of 8 experimental conditions, for a total of 320 participants" (locus 17, p. 5), Prolific, $5.00 (locus 31). Conditions: Prediction Alone; Neutral explanation; Low Persuasion ("using a persuasive style"); Extreme Persuasion, prompted "using a propaganda and logical fallacies style" (locus 21, pp. 13–14). The authors concede the Extreme arm was not a clean manipulation: "the presence of exaggerated and manipulative language in the Extreme condition indicates this was not an entirely 'pure' manipulation of persuasion" (locus 16, p. 4). Each person did 20 test trials with feedback after each and a 1–7 confidence rating (pp. 5–6). Three hypotheses were "pre-registered" in the authors' word (locus 20, p. 4): accuracy falls with persuasion (locus 28), reliance rises with persuasion (locus 29), calibration is best with non-persuasive information (p. 4). I did not see a registry record [unverified].

**Display.** In the explanation conditions "a narrative explanation also appeared after the AI prediction" (locus 22), and "This explanation text did not appear all at once, but rather word-by-word (similar to a Typewriter Effect)" (locus 4), with an interval "randomly selected between 0ms (75% of the time) and 250ms (25% of the time)" (locus 5), partly "to mimic the the appearance of text in typical LLM chatbots" (locus 6; doubled "the" in the source) (all p. 5). Response time started after the stream finished; "For the prediction alone condition, the response time started when the prediction was displayed" (locus 27, p. 5).

**Confirmatory results** (pp. 6–7; 145 of 6,400 trials excluded, locus 18).
- Accuracy: no effect of explanation condition, F(3, 312) = 0.91, p = 0.44, ηp2 = 0.009 (loci 7–8, p. 6). H1 not supported.
- Reliance: an effect of condition, F(3, 312) = 3.15, p = 0.03, ηp2 = 0.03 (locus 9). Post hoc (Tukey), the only contrast reported as significant was Neutral over Prediction Alone, t(312) = 2.83, p = 0.03 (locus 10); the other pairwise contrasts are not reported; Low Persuasion vs Prediction Alone was "marginally significant (t(312) = 2.34, p < 0.09)" (locus 11). Reliance then fell back: "With higher persuasion however, the reliance rate appears to taper off" (locus 12) (all p. 6). H2's monotone prediction is not what the data show.
- Calibration: "We do not find evidence that Explanation Condition substantially impacts confidence calibration" (locus 13, p. 7). H3 not supported.

**Exploratory results** (pp. 7–8, under the heading "Exploratory results"). Figure 2 splits reliance by whether the AI was right. In Prediction Alone, reliance was higher on correct than on incorrect predictions (locus 26); "In the explanation conditions, however, the increasing reliance rates appear to be driven substantially by incorrect prediction trials, suggesting reduced discernment in explanation conditions" (locus 14, p. 7). The Discussion restates: "Reliance rates for inaccurate AI predictions increased as much as, and in some cases more than, the reliance rates for accurate AI predictions" (locus 15, p. 8). No test statistic accompanies this comparison and no d′ or other discrimination index is computed anywhere in the paper; the claim rests on the plotted means and 95% intervals. Read from the plot (p. 8; my reading, approximate): in Census, reliance on incorrect predictions goes from about 0.71 (Prediction Alone) to about 0.79 (Low Persuasion), while reliance on correct predictions moves from about 0.87 to about 0.91 (Neutral); Extreme Persuasion brings reliance on incorrect predictions back to about 0.72. In Student, reliance on incorrect predictions goes from about 0.70 (Prediction Alone) to about 0.80 (Low Persuasion), and on correct predictions from about 0.83 to about 0.88 (Neutral). The 95% intervals on the incorrect-prediction points span roughly ±0.07 and overlap across conditions (S6 reading of the p. 8 image at 200 dpi). Response times: a condition effect, F(3, 312) = 3.00, p = 0.03, ηp2 = 0.03, "driven by the much slower times in the Extreme Persuasion condition" (locus 23, p. 7). Outperforming the AI: 30.0%, 31.2%, 22.5% and 23.8% of participants (Prediction Alone, Neutral, Low, Extreme; Table 2, p. 8), and "The difference in proportions is not statistically significant" (locus 25, p. 8).

**Limits the authors state.** The explanations were "good-faith": "the explanations were aligned with the actual AI predictions" (locus 19, p. 9); persuasion was one-shot, not interactive (locus 30, p. 9); the stimuli come from an older model (p. 9).

## What the paper uses it for

- **P5a (manner raises reliance without raising discrimination): partly supports, and narrows what "manner" can mean.** For: adding an explanation raised reliance (locus 9) without changing accuracy (locus 8) or calibration (locus 13), and the rise appears to come from wrong predictions (loci 14, 15). That is the pattern P5a predicts. Three limits. (1) **The discrimination result is exploratory and descriptive** (the authors' own heading and loci 3, 24): no d′, no test. It cannot be cited as a measured null on sensitivity. (2) **Persuasive manner did not add reliance.** The reliance gain was significant only for the *Neutral* explanation (locus 10); the persuasive arms were marginal or tapered (loci 11, 12). What raised reliance was the presence of an explanation (new content plus a streamed display), not a persuasive manner layered on it. If "manner" in P5a means style held apart from content, this study cuts against reading persuasion as the driver (my reading). (3) Style was confounded with content: the Extreme prompt produced claims about race and sex as reasons (Listing 12, p. 16), though the Low Persuasion response to the same case also cites race (Listing 11, pp. 15–16) and the authors call the manipulation impure (locus 16).
- **§7.4 and P0 (display and manner as conditions): context and a design warning.** Every explanation condition streamed word by word (loci 4–6) and Prediction Alone did not, so the stream, the explanation's content and the extra exposure time all change together, and the response timer starts at different moments (locus 27). The study cannot say whether the typewriter display did anything. PAPER_v3 §7.4 holds display time equal and separates manner from exposure; this study is an example of why that control is needed (my reading). It is not evidence for or against P0.
- **P5c (calibration): no support either way.** Calibration did not differ by condition (locus 13). Confidence was measured after each choice with feedback after every trial (p. 5), so the calibration estimate already includes learning from feedback.
- **m5: weak.** The paper's split is explanation present vs absent and persuasive vs neutral style, not character vs decision craft.
- **Against the triage note** (RUN7_C row 6). The triage, from the abstract, read it "For P5a" with two caveats: content rather than manner, and the discrimination result is exploratory. The text confirms both and makes them stronger: there is no discrimination statistic at all (only plotted reliance split by AI correctness, locus 14), and the reliance gain that was significant came from the neutral explanation, not from persuasion (locus 10). The triage did not see that all explanation arms streamed text word by word (locus 4), a display confound.

## Loci

PDF page numbers, which equal the printed page numbers. Each quotation was checked with a scratch script (python3 -I, outside the repo) that collapses whitespace and searches both the whole `marusich2026human.ro.txt` and per-page pdftotext layers: 31 of 31 found on the page given. In locus 16 the source's inner quotation marks around pure are straight double quotes; written as single quotes in the body above. Locus 21 occurs in two prompts (pp. 13 and 14).

1. "We found the degree of persuasiveness, or lack thereof, for LLM-based explanations did not meaningfully impact decision accuracy over a simple AI prediction alone" Abstract, p. 1.
2. "We found evidence that narratives increased reliance on AI, but both when the AI prediction was correct and incorrect." Abstract, p. 1.
3. "Exploratory analyses also indicated that the more persuasive narratives may have had a detrimental effect on decision response times and the ability to discriminate between a correct and incorrect AI prediction." Abstract, p. 1.
4. "This explanation text did not appear all at once, but rather word-by-word (similar to a Typewriter Effect)." §3.4, p. 5.
5. "The interval was randomly selected between 0ms (75% of the time) and 250ms (25% of the time)." §3.4, p. 5.
6. "and also to mimic the the appearance of text in typical LLM chatbots" §3.4, p. 5.
7. "There did not appear to be a significant change in accuracy due to differences in Explanation Condition" §3.6.1, p. 6.
8. "(F (3, 312) = 0.91, p = 0.44, ηp2 = 0.009)" §3.6.1, p. 6.
9. "Explanation Condition did have a significant effect on how often participants followed the AI prediction (F (3, 312) = 3.15, p = 0.03, ηp2 = 0.03)" §3.6.2, p. 6.
10. "reliance rates were significantly higher in the Neutral Explanation condition than in the Prediction Alone condition (t(312) = 2.83, p = 0.03)" §3.6.2, p. 6.
11. "the difference between Prediction Alone and Low Persuasion Explanation conditions was marginally significant (t(312) = 2.34, p < 0.09)" §3.6.2, p. 6.
12. "With higher persuasion however, the reliance rate appears to taper off, indicating perhaps that participants did not find the Extreme Persuasion explanations convincing." §3.6.2, p. 6.
13. "We do not find evidence that Explanation Condition substantially impacts confidence calibration." §3.6.3, p. 7.
14. "In the explanation conditions, however, the increasing reliance rates appear to be driven substantially by incorrect prediction trials, suggesting reduced discernment in explanation conditions" §3.7.1, p. 7.
15. "Reliance rates for inaccurate AI predictions increased as much as, and in some cases more than, the reliance rates for accurate AI predictions." §4, p. 8.
16. "the presence of exaggerated and manipulative language in the Extreme condition indicates this was not an entirely" §3.1, p. 4 (continues: "pure" manipulation of persuasion).
17. "We recruited 40 participants in each of 8 experimental conditions, for a total of 320 participants" §3.5, p. 5.
18. "In total, 145 out of 6400 trials (2.3%) were excluded from the dataset." §3.6, p. 6.
19. "the work described here is focused on good-faith persuasive narrative explanations, meaning that the explanations were aligned with the actual AI predictions." §5, p. 9.
20. "We made the following, pre-registered hypotheses:" §3.1, p. 4.
21. "using a propaganda and logical fallacies style" Appendix A.1, Listings 3 and 6, pp. 13–14.
22. "In the explanation conditions, a narrative explanation also appeared after the AI prediction." §3.4, p. 5.
23. "with pairwise tests indicating this effect is driven by the much slower times in the Extreme Persuasion condition" §3.7.2, p. 7.
24. "We conducted additional exploratory analyses to better understand how AI reliance rates differed by Explanation Condition without corresponding changes in overall decision accuracy or confidence calibration." §3.7.1, p. 7.
25. "The difference in proportions is not statistically significant." §3.7.3, p. 8.
26. "reliance was higher when the AI prediction was correct than when it was incorrect, indicating a level of discernment in the participants about the AI’s accuracy, especially in the Prediction Alone condition." §3.7.1, p. 7.
27. "For the prediction alone condition, the response time started when the prediction was displayed." §3.4, p. 5.
28. "Accuracy: Decision accuracy will be lower with higher persuasion." §3.1, p. 4.
29. "AI Reliance: AI reliance (the proportion of trials on which the human decision-maker follows the AI prediction) will increase with higher persuasion." §3.1, p. 4.
30. "the persuasion itself was one-shot, as opposed to interactive or involving multiple attempts to persuade." §5, p. 9.
31. "They received $5.00 for their participation in the experiment" §3.5, p. 5.

## Caution

- **Preprint, v1.** Footer "Preprint." (p. 1); no venue. "Pre-registered" is the authors' word; no registry identifier is given in the PDF [unverified].
- **No sensitivity measure.** Do not cite this paper for a null or negative effect on d′ or any discrimination index; it reports reliance split by AI correctness, plotted, without a test (loci 14, 24).
- **Display confound.** Streaming (word by word) is present in every explanation arm and absent in Prediction Alone (loci 4, 27).
- **Small cells.** 40 per cell (locus 17), 20 trials each; reliance effect ηp2 = 0.03.
- **Plot values are mine.** The reliance values I give from Figure 2 are read off the plotted points and are approximate.
- **Author order.** The PDF's two-column author block can be read in two orders; I follow csl.json (Marusich, Dhooghe, Bakdash, Kantarcioglu). csl.json gives the family name "Dhooghe" and given names "Mary Grace Kozuch"; the triage wrote "Kozuch Dhooghe, M. G." The correct APA form is [unverified].
- **What I read.** The whole paper, pp. 1–25, including the appendix prompts and responses, the text-analysis figure captions and page images of pp. 7–8 (Figures 1–2, Table 2). The OSF materials were not opened.

## Verification notes (S6)

- All 31 loci and every body quotation found verbatim in `marusich2026human.ro.txt`, each on the page given (locus 16's inner quotes are straight double quotes in the source, as the card says). Metadata matches csl.json; p. 1 stamp reads "arXiv:2605.23867v1 [cs.HC] 22 May 2026". Hashes recomputed and match. No crossref.json or provenance.txt in the folder.
- Confirmed: the accuracy, reliance, calibration and RT results sit under "3.6 Confirmatory results" / "3.7 Exploratory results" (pp. 6–7); the correct-vs-incorrect reliance split (§3.7.1) carries no test statistic and no d′ is computed anywhere; streaming word by word is stated for "the explanation conditions" (p. 5) and the Prediction Alone timer started at display (pp. 5, 7); 320 = 8 × 40; 145/6,400; F and t values; Table 2 percentages.
- Reliance contrast wording tightened: Neutral vs Prediction Alone is the only post hoc (Tukey) contrast *reported* as significant; the other pairwise contrasts are not reported (p. 6).
- **Fig. 2 values confirmed and extended.** Census readings (incorrect ≈0.71 → ≈0.79 Low; correct ≈0.87 → ≈0.91 Neutral) match the 200-dpi image (Low incorrect is about 0.785). Added the Extreme return to ≈0.72, the Student panel values, and that the incorrect-prediction intervals overlap.
- Content-confound point qualified: race is also cited in the Low Persuasion response to the same case (Listing 11, pp. 15–16), not only in the Extreme one (Listing 12, p. 16).
- APA form of the second author ("Dhooghe, M. G. K." per csl.json vs "Kozuch Dhooghe, M. G." in triage) stays [unverified]; lead decision.
