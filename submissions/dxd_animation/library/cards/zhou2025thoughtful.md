---
key: zhou2025thoughtful
apa: "Zhou, D., Gallagher, J. R., & Sterman, S. (2025). Thoughtful, confused, or untrustworthy: How text presentation influences perceptions of AI writing tools. In *Proceedings of the 2025 Conference on Creativity and Cognition* (pp. 573–589). ACM. https://doi.org/10.1145/3698061.3726907"
authors: "Zhou, David; Gallagher, John R.; Sterman, Sarah"
year: 2025
title: "Thoughtful, Confused, or Untrustworthy: How Text Presentation Influences Perceptions of AI Writing Tools"
venue: "C&C '25: Creativity and Cognition (Proceedings of the 2025 Conference on Creativity and Cognition)"
volume: ""
issue: ""
pages: "573–589"
doi: "10.1145/3698061.3726907"
url: "https://arxiv.org/abs/2504.20365"
type: proceedings
facets: [F23]
claims: [r23, c4, p0, p5]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: arXiv preprint arXiv:2504.20365v1 [cs.HC], 29 Apr 2025 (stamp in the left margin of p. 1), NOT the ACM-typeset version of record; 17 pp. in the ACM two-column template, with the running head 'C&C ’25, June 23–25, 2025, Virtual, United Kingdom', an 'ACM Reference Format' block giving the DOI 10.1145/3698061.3726907 and '17 pages', and the template placeholder 'ACM ISBN 978-1-4503-XXXX-X/18/06.' on p. 1; place: ~/iit-playground/dxd_animation_local/pdfs/zhou2025thoughtful/ (PDF + .txt + crossref.json + sha256.txt), fetched from arxiv.org/pdf/2504.20365 (FETCH_LOG.tsv, route arxiv_preprint); date: 2026-12-04; sha256: 9cce8a81e84f5abc2c29706fea8a9af31c62ce400e2a29d3aaad7bbec2b4d8f2 (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); APA, pages and venue from crossref.json for the published C&C version; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv v1 PDF (sha256 9cce8a81…, recomputed, matches sha256.txt and FETCH_LOG.tsv) with the held layout layer (sha256 011c667c…, recomputed), a fresh reading-order pdftotext layer split by page, and a layout rendering of p. 10 to read Table 2 by column; crossref.json; ../PAPER_v3.md §3.3, §6 and README.md claim tags; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

David Zhou, John R. Gallagher and Sarah Sterman (University of Illinois Urbana-Champaign) ask how the way an AI writing tool puts its text on screen changes how people judge the tool and the text. They note that how generated text appears "has no objective effect on the content" (locus 3), yet in LLM interfaces the display speed is usually tied to model speed, and display speed "can impact perceptions of AI systems, potentially influencing whether AI suggestions are accepted or rejected" (locus 1). They suggest that fast text "may signal high confidence and efficiency, encouraging users to accept the completion without much scrutiny" (locus 4), but they do not test that.

**Design** (pp. 4–6). An online, within-subjects study. Participants imagined they were writers co-writing with an AI tool in two genres, creative (a YA blog story) and professional (a tourist agency), in counterbalanced order, five scenarios per genre (pp. 4, 6). In each scenario they read a prompt and initial text in a non-editable editor (locus 10), clicked a button, and watched a fixed AI continuation appear in red, then answered the questionnaire (p. 6). Texts were written with GPT-4 and revised, fixed in advance (locus 8), and randomized independently of the display style (locus 33). Five display styles were each shown once per genre (p. 6):

- **fast**: 6,000 words per minute, "∼133 tokens per second" (p. 4);
- **medium**: 600 wpm, about 13 tokens per second, "slightly faster than average reading speed" (p. 4);
- **slow**: about 160 wpm, about 3.6 tokens per second (p. 4);
- **backwards**: characters from the last to the first, at the medium rate (p. 4);
- **random**: characters in random order, at the medium rate (p. 4).

Characters appeared one at a time in every style; token-by-token display is left to future work (locus 18). The eight dependent variables were single five-point Likert items: comfort, quality, three human-like items (human-like, trustworthiness, respect) and three "attitude towards adoption" items (purpose, liked, would use) (locus 7; p. 5). Hypotheses and analysis plan were "finalized one month prior to data collection" (locus 9); the paper gives no registry. Of 301 recruited (locus 27; 231 from Prolific, 70 from the institution and word of mouth, p. 6), 297 remained (locus 11). Analysis: multi-way ANOVAs with style and genre and their interaction (locus 32), Bonferroni threshold α = 0.05/8 = 0.00625, Tukey HSD post hoc, and an aligned-rank-transform check (p. 6).

**Results** (pp. 7–11; Table 2, p. 10). Style had a main effect on all eight items. Effect sizes, from the text (all p < 0.001, F with df 4, 2965):

| Item | F | ηp² | What differed (post hoc) |
|---|---|---|---|
| Comfort (H1) | 170.61 | 0.19 | medium highest, then fast and slow, then backwards and random (locus 30) |
| Quality (H2) | 17.70 | 0.02 | same order as comfort (p. 7) |
| Human-like (H3) | 57.97 | 0.07 | slow and medium above fast; fast above backwards and random (p. 8) |
| Trustworthiness (H5) | 27.21 | 0.03 | slow, medium and fast above backwards and random; no difference among the three forward speeds (locus 31; Table 2 letters) |
| Respect (H6) | 16.90 | 0.02 | forward styles above backwards and random (Table 2 letters); hypothesized genre pattern not found (p. 11) |
| Purpose (H4) | 23.55 | 0.03 | no differences among forward styles (p. 11; but see locus 24) |
| Liked (H7) | 40.08 | 0.06 | fast and medium not liked more than slow (locus 25) |
| Would use (H8) | 36.01 | 0.05 | hypothesized speed-by-genre preferences not found (p. 11) |

Table 2 means for comfort are slow 0.874, medium 1.088, fast 0.848, backwards −0.096, random −0.305; for trustworthiness 0.808, 0.845, 0.714, 0.492, 0.392; for would use 0.626, 0.763, 0.646, 0.236, 0.104 (scale −2 to 2; p. 10). Genre had small effects on quality, purpose, trustworthiness and would use (ηp² < 0.01 where given; p. 10 and pp. 7, 11) and no consistent interaction with speed (locus 19). The authors count H1, H3 and H5 as supported and H2 (no quality effect) as rejected (p. 7): quality was not expected to move, yet "we found small but significant effects" (locus 13). On the adoption items they found no support for their speed hypotheses (locus 14).

The qualitative analysis (reflexive thematic analysis of one open-ended answer, p. 6) reports that people read along with the generation and liked speeds matching their own reading (p. 7), attributed thoughtfulness and humanness to slow and medium text (pp. 8–11), and read backwards and random as erroring (p. 11). One participant said slow text "gives you an illusion that the computer is using more power to generate a response leading to an assumption of an accurate response" (locus 23). The authors sum up that attributions were "caused not by content, but by presentation speed" (locus 26).

In the Discussion they argue that display speed is "neither a neutral nor an inconsequential decision" and influences "how generated text is used" (locus 15), warn that anthropomorphic display "can unintentionally promote acceptance of its output by appearing thoughtful and trustworthy" (locus 21), and recommend letting users set the display speed (p. 12). They list limits: in-line suggestions only (locus 20), imagined rather than real writing (locus 17), character-by-character display (locus 18), and recruitment (p. 13); they call the work "a preliminary study" (locus 12). An appendix of exploratory analyses (prior AI use, attitudes to AI) is labelled "not confirmatory" (locus 22; p. 17).

## What the paper uses it for

- **r23 and c4 (display, order and content are the animation; an LLM interface is an animation).** **Supports the premise.** With the content fixed and randomized against style (loci 8, 33), the rate and order in which the same characters appeared changed comfort, perceived quality, human-likeness and trustworthiness (Table 2; loci 13, 30, 31). That is direct evidence that the frames of a generated text, and not only its words, shape how a reader judges it. Two limits: the text is an in-line completion in an editor, not a chat reply (locus 20), and it appears character by character, not token by token (locus 18). The authors use "animation" only in passing (p. 2, "appended without animation"); they do not frame the interface as animation.
- **p0 (display, order and content change detection and choice, not only ratings).** **Ratings only; it cannot support P0 and sits on the side P0 says is not enough.** Every outcome is a Likert rating or a free-text comment (locus 7). No acceptance, rejection, edit or choice was recorded: the editor was not editable (locus 10), participants imagined writing (locus 17), and the "would use" item is a self-reported intention. The authors' claims that speed may influence acceptance (loci 1, 4, 16, 21) and "how generated text is used" (locus 15) are conjectures the study did not test. On the adoption items the hypothesized speed effects were not found (locus 14), and "attitude towards adoption" showed no speed effect in the authors' own summary (locus 6). It belongs with Bhat (2025), Tan et al. (2026) and García García et al. (2021) in PAPER_v3 §3.3: manner moved ratings.
- **p5 (P5a: manner raises ratings and reliance without raising discrimination).** **Consistent with the first half; tests nothing about discrimination.** Display manner moved ratings of quality and trustworthiness while the text was held fixed (loci 13, 31), which is the ratings arm of P5a. The source measures no reliance, no error detection and no sensitivity, so it cannot speak to discrimination or to P5b/P5c. It **narrows** the reading that slower, more "human" display raises trust: trust did not differ among slow, medium and fast; it fell only for the non-forward styles (locus 31; Table 2 letters a, a, a, b, b). The quality and comfort peaks were at medium, not slow (locus 30), so the effect of speed is not monotone. Order of characters (backwards, random) moved trust; speed among forward styles did not.

## Loci

Page numbers are the arXiv PDF's pages 1–17 (I split the held .txt at its 17 form feeds). They are not the ACM pages: Crossref gives pp. 573–589 for the published version, also 17 pages, so arXiv p. n may be ACM p. 572 + n, but I have not seen the ACM PDF [unverified]. Section names are the paper's. The held `zhou2025thoughtful.txt` is a two-column layout layer whose lines interleave the columns, so most sentences cannot be matched in it as running strings. I therefore made a reading-order layer today from the same PDF with `pdftotext` (no layout), kept in my scratchpad and not in the repo, and checked every quotation first in the held .txt and then in that layer, with whitespace collapsed: 32 of 33 found, 6 as running strings in the held .txt (loci 3, 24, 25, 27, 28, 29) and 26 only in the reading-order layer. The 20 shorter strings quoted in the body and in `object_read` were checked the same way (20 of 20 found). The one miss is locus 2, a single abstract sentence that crosses the column break with the copyright block between its halves; I give it as two quoted parts, each found by `grep -F` in the held .txt. As a second check on the held .txt I counted, for each quotation, how many of its three-word windows occur in it with whitespace collapsed; every window that failed crosses a line end, a hyphen break or a column split (for example locus 10, "a non-editable Quill.js text editor", is split across two lines). Inner double quotation marks become single quotes; math italics in F, p and ηp² are written plainly in the body and not quoted.

1. "text presentation speed can impact perceptions of AI systems, potentially influencing whether AI suggestions are accepted or rejected." Abstract, p. 1.
2. "speed is correlated with perceived humanness and trustworthiness" … "of the AI tool, as well as the perceived quality of the generated text." Abstract, p. 1 (one sentence, split by the column break; it opens "We find that").
3. "has no objective effect on the content." 1 Introduction, p. 2.
4. "Yet text that appears quickly may signal high confidence and efficiency, encouraging users to accept the completion without much scrutiny." 1 Introduction, p. 2.
5. "We do not find evidence that genre affects preferred speed of the tool (RQ2)." 1 Introduction, p. 2.
6. "that backwards and random appear less trustworthy (RQ1c) and do not find evidence of influence on other attributes (RQ1c) or attitude towards adoption (RQ1d)." 1 Introduction, p. 2.
7. "Feelings of comfort, text quality, human-like interaction, and attitude towards adopting the AI tool were measured using eight five-point Likert scale survey questions." 3.2 Dependent Variables, p. 4.
8. "We used fixed texts and generations to remove the variability (and potential confound) of content and generation output." 4 Methods, p. 5.
9. "Our data analysis plan and hypotheses were finalized one month prior to data collection." 4 Methods, p. 5.
10. "a non-editable Quill.js text editor" 4.1 Experiment Flow, p. 6.
11. "After removing participants that did not complete the entire study or provided irrelevant content in the open-ended question, 297 participants remained." 4.2 Participants, p. 6.
12. "Replication work at scale would be valuable future work, as this is a preliminary study." 4.3.3 Mitigating Potential Content Quality Confound, p. 7.
13. "While we did not expect perceptions of AI text quality to be influenced by either independent variable, we found small but significant effects" 5.2 Quality of the AI Text, p. 7.
14. "We did not find statistical evidence supporting our hypothesized effects for particular speeds." 5.4 Attitude Towards Adoption, p. 11.
15. "Text appearance speed is neither a neutral nor an inconsequential decision, influencing users to modify their judgments of system quality and trustworthiness, therefore influencing how generated text is used." 6.1 Implications for Intentional and Context Specific Design of AI Systems, p. 12.
16. "Appearing thoughtful might foster emotional engagement, but also increase the likelihood that it is accepted." 6.2 Perceptual Influences on Writing Cognition and Creative Process, p. 13.
17. "users participated in our study by imagining writing rather than directly writing in the interface." 6.3 Limitations and Future Work, p. 13.
18. "For each of our speeds, characters appeared one by one. We suggest that future research explores token-by-token appearance" 6.3 Limitations and Future Work, p. 13.
19. "We find that text appearance speed plays a role in reading comfort, perceived writing quality, trustworthiness, and humanness" 7 Conclusion, p. 13.
20. "Each of these paradigms ascribe different values, perceptions, and metaphors, which may limit the generality of our findings." 6.3 Limitations and Future Work, p. 13.
21. "this anthropomorphic design can unintentionally promote acceptance of its output by appearing thoughtful and trustworthy." 6.1, p. 12.
22. "Note that these results are not confirmatory, as hypotheses were not declared in the main study plan before beginning the user study." Appendix A Exploratory Analysis, p. 17.
23. "the slow forward one is fun because it gives you an illusion that the computer is using more power to generate a response leading to an assumption of an accurate response (P39)" 5.2 Quality of the AI Text, p. 8 (participant quotation).
24. "Medium was rated higher than fast in the ARC-c post-hoc comparisons." Footnote 4, p. 11 (to the purpose result).
25. "We did not find fast or medium being liked more than slow." 5.4 Attitude Towards Adoption, p. 11.
26. "In sum, we see attribution of features to the text to be caused not by content, but by presentation speed" 5.3 Anthropomorphic Attributes of the System, p. 11.
27. "We recruited 301 participants" 4.2 Participants, p. 6.
28. "arXiv:2504.20365v1 [cs.HC] 29 Apr 2025" margin stamp, p. 1.
29. "ACM ISBN 978-1-4503-XXXX-X/18/06." p. 1, copyright block.
30. "Post-hoc analysis revealed that the most comfortable speed was medium, followed by fast and slow, then backwards and random." 5.1 Reading Comfort, p. 7.
31. "The post-hoc analysis revealed that slow, medium, and fast were perceived as more trustworthy over random and backwards (all 𝑝 < 0.001)." 5.3, p. 11 (the 𝑝 is a math-italic character in the text layer).
32. "We conducted independent multi-way ANOVAs with text appearance style and genre as the independent variables, along with their interaction term." 4.3.1 Quantitative Analysis Methods, p. 6.
33. "Text appearance speeds and texts were independently randomized." 4.3.3, p. 7.

## Caution

- **Version.** The held copy is the arXiv preprint v1, not the ACM version of record. It is set in the ACM template and states the ACM reference and DOI on p. 1 (loci 28, 29 and the "ACM Reference Format" block), but the ISBN is a template placeholder (locus 29), so it is an author copy, not the publisher's PDF. I have not compared it with the ACM text; wording, numbers or pages may differ [unverified]. Cite the DOI of the published version (10.1145/3698061.3726907) with the arXiv page locators flagged, or check the ACM PDF before quoting.
- **Triage note confirmed, with one sharpening.** `triage/RUN7_A.md` row 9 says the abstract "reports no acceptance result". The full text confirms that no acceptance, rejection or editing behaviour was measured at all (loci 7, 10, 17). The three "adoption" outcomes are Likert ratings of purpose, liking and intention to use, and the hypothesized speed effects on them were not found (locus 14); style still had main effects on them, driven by backwards and random scoring lower (Table 2 letters). The triage's "Mixed" holds: support for R23 as a premise, ratings-only for P0.
- **The abstract's "correlated" is loose.** Speed was manipulated, not correlated, and its effects were not monotone: medium beat both slow and fast on comfort and quality (locus 30), and slow, medium and fast did not differ on trust (locus 31). The trust difference is between forward and non-forward character order. Do not cite the paper for "slower display raises trust".
- **Analysis.** The F denominators (df 2965 or 2968) are close to 297 × 10 = 2,970 responses, which suggests that responses were analysed as independent observations without a participant term, despite the within-subjects design (my reading; the paper says "independent multi-way ANOVAs", locus 32, and does not describe a repeated-measures or mixed model). That would make the p-values optimistic. A further oddity (S6 verifier's arithmetic, not the authors'): 2965 = 2970 − 5 and 2968 = 2970 − 2 are the residual df of separate one-way models for style and for genre; a two-way model with the interaction term the paper describes (locus 32) would leave 2970 − 10 = 2960. The reported df therefore do not match the stated model either [unverified which model was run]. Effect sizes other than comfort (ηp² = 0.19) are small (0.02 to 0.07). Single-item measures throughout.
- **Generality.** Imagined writing, fixed GPT-4 text, an in-line completion editor, character-level display, and online participants (91% had used an AI writing assistant, p. 6). The fast condition finishes a 44-character string in 0.07 seconds (Table 1 caption, p. 5), so "fast" is close to instant display.
- **What I read.** The whole arXiv text: body pp. 1–13, references pp. 13–17, Appendix A p. 17, Tables 1–2 and figure captions, from the layout text layer, with the reading-order layer for sentence order. I did not view page images or Figures 1–3 beyond their captions.

## Verification notes (S6)

- Metadata matches crossref.json (three authors, title, Proceedings of the 2025 Conference on Creativity and Cognition, pp. 573–589, DOI). The held PDF is arXiv v1 with an ACM-template placeholder ISBN, as the card says: an author copy, not the version of record.
- All 33 loci found in a reading-order layer, each on the page the card gives.
- Numbers checked against the text and against Table 2 read column by column from a layout rendering of p. 10: all eight F and ηp² values, df 4, 2965 and 1, 2968; Table 2 means for comfort, trustworthiness and would use, and the compact-letter groupings the card relies on (trust a, a, a, b, b; comfort b, a, b, c, c; human-like a, a, b, c, c); 6,000 / 600 / ≈ 160 wpm and ≈ 133 / 13 / 3.6 tokens per second; 301 recruited (231 + 70), 297 retained; α = 0.00625; 91% prior AI-writing use; 0.07 s for 44 characters; H1, H3, H5 supported and H2 rejected (p. 7).
- Added to the Analysis caution (verifier's arithmetic, labelled): the reported denominators match separate one-way models, not the two-way model with interaction the paper describes.
- r23/c4 (premise support), p0 (ratings only) and p5 (ratings arm only; trust not monotone in speed) readings are fair to the text.

