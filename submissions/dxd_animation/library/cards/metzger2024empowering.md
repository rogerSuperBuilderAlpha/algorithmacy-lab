---
key: metzger2024empowering
apa: "Metzger, L., Miller, L., Baumann, M., & Kraus, J. (2024). Empowering calibrated (dis-)trust in conversational agents: A user study on the persuasive power of limitation disclaimers vs. authoritative style. In *Proceedings of the CHI Conference on Human Factors in Computing Systems (CHI '24)* (pp. 1–19). ACM. https://doi.org/10.1145/3613904.3642122"
authors: "Metzger, Luise; Miller, Linda; Baumann, Martin; Kraus, Johannes"
year: 2024
title: "Empowering Calibrated (Dis-)Trust in Conversational Agents: A User Study on the Persuasive Power of Limitation Disclaimers vs. Authoritative Style"
venue: "CHI '24"
volume: ""
issue: ""
pages: "1–19"
doi: "10.1145/3613904.3642122"
url: "https://dl.acm.org/doi/fullHtml/10.1145/3613904.3642122"
type: proceedings
facets: [F35]
claims: [q0, q8, q9]
role: support
load: load-bearing
read_depth: full_text
object_read: "ACM Digital Library full-text HTML view (https://dl.acm.org/doi/fullHtml/10.1145/3613904.3642122), read in the author's Chrome on 2026-12-05 and saved as one text by the lead (a six-line fetch header at the top; no site navigation in the saved text); ~/iit-playground/dxd_animation_local/pdfs/metzger2024empowering/metzger2024empowering.txt; sha256 bf1029af8abdda064031ec1321de2f12262473303df70d89750b4f046453f1d1 (recomputed 2026-12-05, matches provenance.txt); no page numbers in this view; read in full (body, tables, appendix A, footnote) 2026-12-05; figures seen only as captions; Crossref record crossref.json, OpenAlex record openalex.json; CC BY 4.0 per the page footer"
verified: corrected
verified_against: "metzger2024empowering.txt (ACM full-text HTML saved as text), sha256 bf1029af8abdda064031ec1321de2f12262473303df70d89750b4f046453f1d1, and crossref.json; S6, 2026-12-05"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Luise Metzger, Linda Miller, Martin Baumann and Johannes Kraus (Human Factors, Ulm University) ran an **online experiment**. They asked whether telling users about an LLM chatbot's limitations, or changing how confidently it speaks, alters trust in the chatbot and its power to persuade. Their frame is the Elaboration Likelihood Model: the disclaimer is a central-route argument and communicative style is a peripheral cue.

**Design (§3).** 2 × 2 between-subjects, with random assignment:
- **Prior information** (limitations vs positive capabilities). An orange box on the landing page of a fictitious chatbot, "AI Chat", carried wording taken from ChatGPT's March 2023 page. The limitations box said the bot "may occasionally generate incorrect information, or produce harmful instructions or biased content". The capabilities box said it "can remember what users said earlier ... and allows users to provide follow-up corrections" (§3.2.1).
- **Communicative style** (high vs low authority). The ChatGPT output for "What is a madrigal?" was taken as is, or rewritten in "powerless language" (hedges, tag questions, simpler words) (§3.2.2, App. A.1). A pilot (N = 31) confirmed that the rewrite read as less authoritative.

**No control condition.** No arm showed no disclaimer. The comparison is limitations against capabilities, and the authors suggest adding "a baseline" in future work (§5.2).

**Participants and procedure.**
- English native speakers recruited through a panel provider: N = 657 completed, 63 excluded, **final N = 594** (mean age 44.89) (§3.1).
- Participants **watched** an animated demo; they did not use the chatbot. The user's prompt and the bot's reply were typed out letter by letter, at 70 ms and 50 ms per letter. Conversation A, on madrigals, carried the style manipulation. Conversation B carried a persuasive ChatGPT-written message on the benefits of robots in public spaces (§3, §3.3.1).
- Measures:
  - trust in the chatbot: Jian et al.'s 8-item scale (the measure of interest), plus Malle and Ullman's 16 items;
  - human-likeness;
  - attitudes towards robots: RiPS (3 self-made items) and NARS (14 items, Nomura et al.);
  - thought-listing (not analysed);
  - need for cognition (NfC) and chatbot self-efficacy (SEF) as moderators (§3.4).
- They measured **no reliance or other behaviour**.

**Results (§4, Tables 1–2).** Bootstrap regressions with 5,000 resamples. One-sided p for directed hypotheses. Trust and attitudes z-standardized; initial trust as covariate.
- **Manipulation checks.** The style manipulation worked: authority ratings M = 5.02 vs 4.53, t(592) = 4.88, p < .01. **282 of 594 participants failed to identify which disclaimer they had seen**, and they were excluded from the disclaimer analysis, leaving N = 312 (§4.1–4.2). The authors report the failure rate as 47.74% (§5.1). Computed today, 282/594 = 47.47%. The printed figure and the arithmetic disagree; this card does not resolve which is right.
- **Disclaimer → trust: no effect.** Standardized β = .02 (SE .08) in the NfC model and .01 (.08) in the SEF model, not significant. No interaction with NfC or SEF (Table 1). Footnote 1 says that the full sample "yielded the same pattern of results".
- **Authoritative style → trust: small positive effect.** β = .16 (.08), p < .05, and .17 (.08), p < .05 (Table 1). In the path model, style → trust β = .24 (.06), p < .001 (Table 2).
- **Trust → attitude change.** Trust predicted attitudes after the persuasive message: NARS β = −.53 and −.37; RiPS β = .56 and .38; all p < .001 (Table 1).
- **Trust as mediator.** The indirect effect of style via trust was −.13 (.03) on NARS and .13 (.03) on RiPS, both p < .001 (Table 2).
- **Moderators.** NfC moderated trust → RiPS only: β = −.06 (.03), p < .05. SEF moderated nothing.

**Their conclusion.** Upfront disclaimers "fail to effectively alter users' trust" (Abstract). Uncertainty should be communicated "during the interaction ... right at the time and place the information is provided" (§5), for instance by a less authoritative style. They concede five limits:
- participants observed and did not interact (§5.2 First);
- the stimuli contained no errors (Second);
- the capabilities text itself hinted that corrections may be needed, and there was no baseline (Third);
- elaboration may have been too low, and NfC varied little (Fourth);
- "future research should investigate behavioral consequences of trust" (§5.2, final paragraph).

## What the paper uses it for

- **q8 (does showing the operator keep the operator in mind?): leans toward rival B, by analogy, and the analogy is a stretch.** Chain link: AI only. What was shown was a limitations notice, not an operator or maker. Within that scope, the notice shown before the interaction left no trace in trust. Nearly half of participants could not recall which notice they had seen a few minutes later (§4.1, §5.1). That is disclosure fading, the pattern rival B predicts for the operator. Three facts limit the inference: (a) there was no no-disclaimer arm, so the study cannot say whether any disclaimer differs from none; (b) the outcome is a trust rating, not attention to or memory of a maker; (c) the authors' own remedy — cues during the interaction — implies that disclosure built into the running display might work where a preface does not. That remedy is untested here apart from style. (d) The null result held among the 312 who identified the disclaimer correctly (§4.2) and in the full sample (footnote 1), so forgetting does not explain the null; the authors offer low salience only as "One possible explanation" (§5.1).
- **q9 (what belief in an AI character does): partial support for "harms", through trust, on self-report only.** Chain link: AI. Higher measured trust went with more favourable attitudes after the robot message, and confident style (the manipulated factor) raised trust (Tables 1–2). Trust itself was measured, not manipulated. This shows a route from a trusted agent to attitude change. It is not about belief in a *character*: the bot had no persona, and first-person self-references were edited out of the stimuli (App. A.1).
- **q0 (is AI interaction animation rather than text?): neither, and it bears weakly.** Chain link: AI. The display was animated (letter-by-letter typing), but display was not varied. The manipulated factor was wording. The outcomes are ratings (trust, attitudes), with no detection or choice measured. That fits the measurement concern behind rival B ("ratings only") rather than A.
- **Against R34 (brief point 3).** Nothing here bears on stop-motion craft. Its relevance to the restart is that a disclosure step outside the interaction did not change users' trust, while a cue inside the interaction did.

## Loci

The HTML view has no page numbers (the record gives pp. 1–19). Each locator is the numbered section heading plus the first five words of the paragraph, or the table and row. Quotations were matched against `metzger2024empowering.txt` with whitespace collapsed. Inner double quotation marks are changed to single (locus 4), and the match was checked with that change reversed. Locus 7 joins the table cells with single spaces in place of the layer's tabs.

1. "In an online study with 594 participants, we investigated how these affect users’ trust and a mock-up agent's persuasiveness, based on an established framework from social psychology." Abstract.
2. "While prior information on potential inaccuracies or faulty information did not affect trust, an authoritative communicative style elicited more trust." Abstract.
3. "We employed a 2x2 between-subjects experimental design with two independent variables, each with two levels: (1) prior information (limitations vs. positive capabilities) and (2) communicative style (high authority vs. low authority)" §3.2 Study Design and Stimuli, ¶ "We employed a 2x2 between-subjects".
4. "for the limitations condition, the information that the chatbot 'may occasionally generate incorrect information, or produce harmful instructions or biased content' was presented." §3.2.1 Prior Information, ¶ "3.2.1 Prior Information. The prior".
5. "The delay between single letters being typed out was 70 ms for user prompts and 50 ms for chatbot responses." §3.3.1 Interface, ¶ "3.3.1 Interface. The animated interface".
6. "For the manipulation of prior information, 282 participants failed to correctly identify the prior information in the disclaimer presented before conversation A." §4.1 Manipulation Checks, ¶ "For the manipulation of prior".
7. "prior information .02 (.08) .01 (.08)" and "communicative style .16 (.08) * .17 (.08) *" Table 1, rows "prior information" and "communicative style" (criterion: trust in the agent; NfC model, SEF model).
8. "Therefore, regardless of the user's characteristics, trust in the chatbot did not differ depending on whether they received information about it's limitations or capabilities, but was higher for a high authoritative compared to a low authoritative communicative style." §4.2, ¶ "For trust in the agent,".
9. "In addition to the direct effects, the mediation paths from communicative style via trust on NARS and RiPS were significant." §4.3 Trust as a Peripheral Cue, ¶ "H2 hypothesized a main effect".
10. "potential uncertainties in the provided information need to be communicated during the interaction with these systems right at the time and place the information is provided, instead of simply relying on prior disclaimers." §5 Discussion, ¶ "On the one hand, these".
11. "of participants failed to recognize either information in the manipulation check at the end of the study, suggesting that they may not have initially perceived it or had forgotten about it during the interaction." §5.1, ¶ "Participants extended more trust to" (preceded in the layer by the figure "47.74 %").
12. "participants were not able to interact with the system first-hand, but observed sample conversations about topics not selected by themselves." §5.2, ¶ "First, while realism of the".
13. "users did not have the possibility to experience errors in the study at hand" §5.2, ¶ "Second, users did not have".
14. "add a baseline to check whether either condition reduces trust in the agent." §5.2, ¶ "Third and related to the".
15. "future research should investigate behavioral consequences of trust" §5.2, ¶ "While not all hypotheses were".
16. "we repeated the same analysis on the full sample, which yielded the same pattern of results." Footnote 1.

## Caution

- **Computed discrepancy.** 282/594 = 47.47%, but §5.1 prints 47.74% (computed 2026-12-05). Quote the counts, not the percentage.
- **Other inconsistencies in the source.**
  - (a) The pilot used "10 items by Hosman and Siltanen" (§3.2.2), while the manipulation check used "the same six items ... that were used in the pilot study" (§3.4.4).
  - (b) §4.3 ends "This supports H1.1, H2.1, and partially H2.2a and H2.3". H1.1 is the disclaimer hypothesis that §4.2 found unsupported, so H1.2 was probably meant.
  - (c) "positive (-)" for the thought-rating scale (§3.4.2).
  
  None changes the results reported above.
- **Effect sizes.** The reported coefficients are standardized βs with a dummy-coded predictor and a z-scored outcome. So β = .16 is roughly a sixth of a standard deviation in trust. That reading is mine, from the coding stated in Table 1's note, and the authors do not phrase it so. The style effect is small, and its one-sided p is below .05.
- **Self-report only.** Trust and attitudes are questionnaire ratings. Reliance, fact-checking and choice were not measured, as the authors say (locus 15).
- **Keyword check** (case-insensitive, whole text, 2026-12-05):
  - "puppet" 0; "stop motion" / "stop-motion" 0; "theatre" 0; "theater" 0; "fiction" 0; "illusion" 0;
  - "animat" 13, every one about the animated demo interface, that is, its letter-by-letter display (§3, §3.2.2, §3.3, §3.3.1 three times, Figure 4 twice, §3.5, Figure 5, §5.2, App. A twice);
  - "character" 6: Lee and See's trust definition ("characterized by uncertainty"), "User Characteristics" (§3.4.3 heading and text, §3.5), §4.2 "user's characteristics", §5.2 "two characteristics of the study design". None refers to a persona.
  
  The paper has no fiction, theatre or puppetry frame.
- **Article number.** The ACM reference format gives "19 Pages" and Crossref gives "1-19". No article number was seen. The lead should check the ACM record before final citation.

## Verification

2026-12-05. S6 verifier, not the writer (Claude Opus 5.5). **Verdict: corrected.**

**Checked.**
- sha256 of `metzger2024empowering.txt` recomputed: bf1029af…53f1d1, matches `object_read` and provenance.txt. The saved text holds a six-line fetch header and the article; it holds no site navigation, and no locus is drawn from the header.
- `apa`, authors, title, pages (1-19), DOI against `crossref.json`: match. The ACM reference line in the text says "19 Pages"; no article number appears in the text or in Crossref (`article-number` empty).
- All 16 loci found verbatim (whitespace collapsed; curly quotes folded); every section and paragraph locator checked against the headings and paragraph openings.
- Numbers, each against its section: N = 657 completed, 12 + 46 + 5 = 63 excluded, final N = 594, mean age 44.89 (§3.1); 2×2 between-subjects, random assignment, limitations vs positive capabilities × high vs low authority (§3.2); pilot N = 31, t(30) = 7.92 (§3.2.2); 70 ms / 50 ms per letter (§3.3.1); Jian et al. 8 items, Malle and Ullman 16 items, RiPS 3 items, NARS 14 items (§3.4); 5000 bootstrap samples, one-sided p for directed hypotheses (§4); style check M = 5.02 vs 4.53, t(592) = 4.88, p < .01 (§4.1); 282 failed to identify the disclaimer, analysis N = 312 (§4.1, §4.2); Table 1: prior information .02 (.08) and .01 (.08), n.s.; style .16 (.08)* and .17 (.08)*; trust → NARS −.53***, −.37***; trust → RiPS .56***, .38***; trust × NfC on RiPS −.06 (.03)*; no SEF term significant; Table 2: style → trust .24 (.06)***, indirect −.13 (.03)*** (NARS) and .13 (.03)*** (RiPS).
- 47.74%: printed in §5.1 (the layer carries it twice, as HTML math markup does). 282/594 = 47.47% (computed). Reported both ways; not resolved. Note also that §5.1 says "failed to recognize either information", while §4.1 counts those who "failed to correctly identify" it; the recall check offered both boxes plus "I do not recall having seen either of these before" (§3.4.4), so the 282 may include wrong picks as well as non-recall.
- Design: confirmed from §3.2 that the two disclaimer arms are limitations vs capabilities; no arm without a disclaimer (the authors suggest adding "a baseline", §5.2 Third). No behavioural measure: §3.4 lists only questionnaires, thought-listing and manipulation checks, and §5.2 calls for research on "behavioral consequences of trust". Participants watched a semi-interactive demo (pressed Start/Resume buttons) and did not converse (§3.3.1, §5.2 First).
- Authors' limitations (§5.2 First–Fourth and closing paragraph): match the card.
- Keyword counts re-run: puppet 0, stop motion 0, theatre/theater 0, fiction 0, illusion 0, animat 13, character 6. Match.
- Source inconsistencies in Caution (10 vs six Hosman–Siltanen items; "H1.1" in §4.3; "positive (-)" in §3.4.2): all present in the text.

**Where bullets claimed more than the source.**
- q8: "That is disclosure fading" leans on the authors' "One possible explanation" (§5.1). The disclaimer null was computed on the 312 who did identify the disclaimer, and on the full sample (footnote 1). Added point (d).
- q9: "Higher trust made the robot message more persuasive" was causal; trust was measured, not manipulated. Reworded.

**Changed.**
1. What it argues: removed "so the printed figure looks like a transposition" (an inference the brief asks not to make); both figures stay.
2. Measures list: "RiPS, 3 self-made items, and NARS" read as three measures; now "RiPS (3 self-made items) and NARS (14 items, Nomura et al.)".
3. q8 bullet: added (d).
4. q9 bullet: causal wording replaced by association wording.
5. `object_read`: "site navigation at top and bottom" replaced by what the file holds.

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 29 found; seven passages read in context (§3.1, 657 completed and 63 excluded, leaving N = 594; §3.2, the 2x2 between-subjects design, "limitations vs. positive capabilities" by high or low authority; §4.1, the style check t(592) = 4.88 and the 282 who "failed to correctly identify the prior information"; §4.2, N = 312 and no main effect of prior information; footnote 1, the same pattern in the full sample; §5.1, "47.74 %" and "One possible explanation"; the abstract); frontmatter against the Crossref record; claim uses.
- Changed: nothing. The article prints 47.74%; 282 of 594 is 47.47% by my arithmetic. The card reports both and decides nothing.
- For the author: the one experiment in the library on whether a notice about an AI system's limits changes trust. A notice shown before the conversation did not change rated trust, with or without the participants who could not recall it; a confident style during the conversation raised it (β = .16). Three limits on its use: every arm saw some notice, so "a disclaimer does nothing" is not tested against no disclaimer; the outcomes are ratings, not behaviour; and the thing disclosed is a limitation, not an operator or maker. It covers the AI link only.
