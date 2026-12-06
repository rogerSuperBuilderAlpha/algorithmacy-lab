---
key: nasir2022questioning
apa: "Nasir, J., Oppliger, P., Bruno, B., & Dillenbourg, P. (2022). Questioning Wizard of Oz: Effects of revealing the wizard behind the robot. In *2022 31st IEEE International Conference on Robot and Human Interactive Communication (RO-MAN)* (pp. 1385–1392). IEEE. https://doi.org/10.1109/ro-man53752.2022.9900718"
authors: "Nasir, Jauwairia; Oppliger, Pierre; Bruno, Barbara; Dillenbourg, Pierre"
year: 2022
title: "Questioning Wizard of Oz: Effects of Revealing the Wizard behind the Robot"
venue: "RO-MAN 2022"
volume: ""
issue: ""
pages: "1385–1392"
doi: "10.1109/ro-man53752.2022.9900718"
url: "https://infoscience.epfl.ch/handle/20.500.14299/188786"
type: proceedings
facets: [F35, F36]
claims: [q8]
role: support
load: load-bearing
read_depth: full_text
object_read: "Author's manuscript PDF from EPFL Infoscience (repository file name 'Wizard_of_Oz_Paper___Roman_2022.pdf' per FETCH_LOG.tsv), fetched 2026-12-05 by tools/fetch.py; ~/iit-playground/dxd_animation_local/pdfs/nasir2022questioning/nasir2022questioning.pdf; 8 pages, LaTeX/pdfTeX, created 15 Jun 2022; no printed page numbers, no IEEE header or copyright line (page 1 seen as an image); sha256 688509b3939ca29d3305508919e78a124403383dcc5c8ccda4d6bd8429fd8eec (recomputed 2026-12-05, matches sha256.txt); read in full from the reading-order layer nasir2022questioning.ro.txt made today with pdftotext -raw in the same local folder; figures 6–10 seen only as captions (plots not read); Crossref record crossref.json, OpenAlex record openalex.json"
verified: corrected
verified_against: "nasir2022questioning.pdf (author's manuscript, EPFL Infoscience), sha256 688509b3939ca29d3305508919e78a124403383dcc5c8ccda4d6bd8429fd8eec, via reading-order layer nasir2022questioning.ro.txt; crossref.json, openalex.json; S6, 2026-12-05"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Jauwairia Nasir, Pierre Oppliger, Barbara Bruno and Pierre Dillenbourg (CHILI Lab, EPFL) question the deception built into Wizard of Oz (WoZ) studies, in which a hidden human controls a robot and participants learn this "only at the end of their interaction", if at all (abstract). Their question: what if the robot reveals its operator **at the start** (§I)? They note that the assumption behind the deception, that participants would otherwise behave differently, "has not yet been investigated explicitly" (§I).

**Task and setup (§III).**
- The participant and a QTrobot form a team that plays three rounds of Connect 4 against a computer AI.
- A hidden human wizard controls the robot. The wizard is fed best moves and win probabilities by two Connect 4 solvers, a chain of AI → operator → robot → participant that the authors call "deep Wizard of Oz" (§III-B).
- The robot suggests moves. In round 1 its suggestions are optimal and the team wins; in round 2 they are sub-optimal and the team must lose; in round 3 the opponent weakens after turn 5, so following the robot wins (§III-C, Table I).
- After the game, the robot runs a "simplified reverse Turing test": the participant has to prove to the robot that they are human (§III-A.2).

**What "revealing the wizard" consisted of.** A spoken sentence, nothing more. In condition RC the robot says "I am being controlled by a human". In RA it says, untruthfully, "I am a fully autonomous machine". Both are said "at the beginning of the interaction, right before the game starts". In NR the robot says nothing (§III-C). The operator was never shown. The wizard sat in a booth behind the participant's chair, "so that while the participant was in the wizard's field of view, the opposite was not true" (§IV-A).

**Participants (§IV-A).** N = 29 EPFL students and staff, between subjects: RA 9, RC 11, NR 9. 62% men and 38% women; most were aged 20–40; 35% engineering, 35% social sciences, 30% other. Sessions took about 30 minutes.

**Measures (§IV-B).**
1. **Following index** f_i: the share of turns on which the participant followed the robot, banded as low, medium or high, per round and overall.
2. **Reverse-Turing effort**, coded 0 (no answer), 1 (an answer without explanation) or 2 (an answer with an explanation).
3. A **questionnaire** with items from the Godspeed scale, one trust item (1–5), and a manipulation check rating the robot from "entirely controlled by humans" to "entirely autonomous" (1–5).

**Results (§V, Kruskal–Wallis tests), with statistics as printed.**
- Following index, all rounds pooled: no significant difference across conditions or across rounds (§V-A.1).
- **Round 2** (the robot's suggestions were sub-optimal): RA vs NR, "H = 3.756, p-value = 0.05". Participants told the robot was autonomous were **less** willing to follow its bad suggestions than those told nothing (§V-A.1).
- **Round 3**: RC vs NR, "H = 3.691, p-value = 0.05". Participants told nothing followed **more** than those told a human controlled the robot. In round 3, following rose in RA and fell in RC (§V-A.1).
- **Reverse-Turing effort**: RA > RC, "H = 4.265, p-value = 0.039". Participants put more effort into proving their humanness to a robot that claimed autonomy; NR looked closer to RA (§V-A.2).
- **Robot perception** (likeability, intelligence, trust): no significant difference; no statistic printed (§V-A.3, §V-C).
- **Perceived-status split (H2, §V-B).** The manipulation-check rating gave Perceived Autonomous 12, Perceived Controlled 9, Perceived Unsure 8. Table II shows these spread across the told conditions:

  | Told | Rated autonomous | Rated controlled | Rated unsure |
  |---|---|---|---|
  | RA (told "autonomous"), n = 9 | 4 | 4 | 1 |
  | RC (told "human"), n = 11 | 3 | 3 | 5 |
  | NR (told nothing), n = 9 | 5 | 2 | 2 |

  Perceived Unsure participants followed the robot significantly more than Perceived Controlled ones; no statistic is printed. The other perceived-condition analyses were not significant and are "not report[ed] here due to lack of space".

**Their reading.**
- H1 and H2 are "only partially supported" (§V-C).
- Trust in robots "may be dynamic and possibly dependent on the attribution of responsibility" (§VI).
- People "hold on to their pre-conceived notions" about a robot's autonomy (§VI).
- The wizard "may not need to be hidden in certain HRI contexts" (§VI).
- They call the work an "exploratory user study" (abstract) and "This exploratory study" (§VI). Two limits are stated: f_i was measured per round, not over time within a round; and the sample was small and drawn from EPFL (§VI).

## What the paper uses it for

- **q8 (does showing the operator keep the operator in mind?): is compatible with rival B on the one belief measure but does not favour it over "never took it in", and the study did not show the operator, so it supports neither answer cleanly.** Chain link: robots (a teleoperated social robot, with AI behind the operator); of the defined links, nearest to AI. It is not puppet theatre or stop motion.
  - The operator was **announced**, not shown. One sentence at the start, while the wizard stayed hidden behind the participant (loci 4, 5).
  - At the end of a 30-minute session, **3 of the 11** participants who had been told "I am being controlled by a human" rated the robot as controlled. 3 rated it autonomous and 5 were unsure (Table II, locus 12).
  - The authors read this as participants sticking to "pre-conceived notion[s]" (locus 12). They also raise the option that perceived autonomy "may not be static but rather change throughout ... the interaction" (§V-B, §VI). That second reading is the fading that rival B predicts, but the study measured belief only once, at the end, so it cannot tell **never believed** from **believed, then faded**.
  - Behaviour did differ by what participants were told (loci 8–10), so the disclosure was not without trace. It did not move the perception ratings (loci 2, 11, 14).
  - The authors draw the opposite design lesson from the puppeteer's: revealing the wizard costs little, so the wizard "may not need to be hidden" (locus 15).
- **q10 (what has been carried to agents and robots, and was it tested?): supports A for the Wizard-of-Oz line, which is hidden-operator puppetry by method, not by name, with one small user test.** Chain link: robots. The paper never uses the words "puppet" or "puppetry". The hidden human operator is the WoZ method itself (§I), and this study is a measured test of revealing that operator. The test is small (N = 29, cells of 9–11) and exploratory (locus 1). It counts as "tested on users", but only weakly. The paper traces WoZ to Kelley [2] (a design method for natural-language office information applications, §I and reference list, PDF p. 1 and p. 8), not to puppetry; counting WoZ as a transfer from puppetry is this card's framing, and the lead decides whether it holds.
  - **Against R34 (brief point 3).** The study found that disclosing the operator changed little in how participants saw the robot, and the authors conclude that hiding the operator may be unnecessary (loci 3, 15). That cuts against any step in the argument that rests on hiding the making being needed for belief. The setup also fits R34's triad: a hidden operator who sees the participant but is not seen (locus 5), with an AI behind the operator (§III-B). The match is between structures; the paper makes no comparison to animation.
  - **Counterweight.** The same paper finds that the false claim of autonomy changed behaviour: RA participants followed bad advice less (locus 8) and put more effort into the reverse Turing test (locus 10), and the authors say this "suggests when deception can be useful" (§V-A.2, PDF p. 6). Locus 15 rests on a "general lack of significance" in 29 participants, although §V-B reports one significant perceived-condition difference (PC vs PU). Absence of a detected effect in so small a sample is weak evidence that concealment is unneeded.

## Loci

Matched against the reading-order layer `nasir2022questioning.ro.txt`. The copy prints no page numbers, and the printed proceedings pages (1385–1392 per Crossref) were not mapped to it. Each locator gives the PDF page and section. Line-end hyphens were rejoined (for example "condi-tion" → "condition"). Inner double quotation marks are changed to single in locus 4. The layer prints a curly apostrophe in "wizard's" and "participant's" (locus 5), and the quotations keep it.

1. "We conducted an exploratory user study with 29 adults with three conditions where the robot reveals the wizard, lies about the wizard, and does not say anything, respectively." Abstract, PDF p. 1.
2. "We find that while there is indeed a significant difference in the participants willingness to follow robots suggestions between the experimental conditions as well as in the effort they put to prove themselves as humans (reverse Turing test), there isn’t any significant difference in their robot perception." Abstract, PDF p. 1.
3. "how humans perceive whether the robot is tele-operated or autonomous seems to be indifferent to the robot revealing its identity, i.e., the pre-conceived notions may be uninfluenced even if the robot explicitly states otherwise." Abstract, PDF p. 1.
4. "In conditions RA and RC, the robot discloses its status at the beginning of the interaction, right before the game starts, in the form of a conversation where it explicitly says either 'I am being controlled by a human' or 'I am a fully autonomous machine'." §III-C User Study Design, PDF p. 3.
5. "The wizard tele-operated the robot from a booth located close to the setup, behind the participant’s chair (so that while the participant was in the wizard’s field of view, the opposite was not true) and could hear the participant through an audio zoom session." §IV-A Setup and Participants, PDF p. 4.
6. "we ended up with 9, 11, and 9 participants, respectively, in condition RA, condition RC, and condition NR." §IV-A, PDF p. 4.
7. "Then for manipulation check, we asked the question The robot QT Robot was (most probably) entirely controlled by humans or entirely autonomous with the scale ranging from 1 to 5." §IV-B.3 Questionnaire, PDF p. 5.
8. "Interestingly, the participants collaborating with a robot that claims to be autonomous (condition RA), are less willing to accept the sub-optimal suggestions of the robot than those collaborating with a robot who didn’t say anything (condition NR)." §V-A.1 Willingness to follow robots suggestions, round 2, PDF p. 5 (preceded by "(H = 3.756, p-value = 0.05)").
9. "A statistically significant difference (H = 3.691, p-value = 0.05) is observed between condition RC and condition NR, with participants in the condition of no revelation exhibiting a higher acceptance of the robot’s suggestions." §V-A.1, round 3, PDF p. 5.
10. "this difference is statistically significant (H = 4.265, p-value = 0.039)." §V-A.2 Reverse Turing test, PDF p. 6.
11. "participants were more varied in their ratings for conditions in which the robot revealed truthfully or when pretending. However, this difference is not statistically significant." §V-A.3 Robot perception, PDF p. 6.
12. "Interestingly, there seems to be little relation with what the actual condition was and what the participants perceived the robot to be, thus suggesting that the participants stuck to their pre-conceived notion on the robot’s autonomy, without being influenced too much by what the robot said explicitly." §V-B On the effects of participants' perceived robot status, PDF p. 6.
13. "since we did not find any statistical significance, we do not report here due to lack of space." §V-B, PDF p. 6.
14. "However, contrary to H1(a), there is no statistically significant difference in the way people trust or perceive the robot." §V-C Discussion, PDF p. 6.
15. "the general lack of significance between perceived conditions could suggest that the wizard behind the robot may not need to be hidden in certain HRI contexts" §VI Conclusion, PDF p. 7.
16. "Another limitation comes from the relatively smaller pool of participants as well as the fact that the participants belong to EPFL." §VI Conclusion, PDF p. 8.

## Caution

- **Version.** The file is an author's manuscript, not the publisher's PDF. It was built in LaTeX on 15 June 2022, before the conference opened (29 Aug 2022 per Crossref), and it has no IEEE header, copyright line or page numbers. Page 1 was checked as an image. The file itself does not say whether it was submitted or accepted. OpenAlex labels the Infoscience copy `submittedVersion` (openalex.json). Wording, numbers and tables may differ from the published version (pp. 1385–1392), which was not seen. The local folder has no `provenance.txt`; the route is in `FETCH_LOG.tsv` (dspace_rest).
- **Two "significant" results at p = 0.05.** The round-2 and round-3 differences are printed as "p-value = 0.05" and called significant (loci 8, 9). I computed today, as an assumption check, the chi-square approximation with 1 df, which is what a two-group Kruskal–Wallis test uses. It gives p ≈ 0.053 for H = 3.756 and p ≈ 0.055 for H = 3.691, both just above 0.05. The same method gives p ≈ 0.039 for H = 4.265, which matches the printed reverse-Turing value, so the 1-df reading looks right. The paper does not state df, exact p, effect sizes, or any correction for multiple comparisons. **Treat the two following-index results as borderline at best**; only the reverse-Turing difference clears .05 as printed.
- **Unprinted statistics.** No test statistic is printed for the perception nulls, the PC-vs-PU difference, or the other perceived-condition analyses (loci 11, 13).
- **Small cells.** The cells hold 9, 11 and 9 participants, recruited at one university. The percentages for discipline (35/35/30) cannot be shares of 29 rounded to the nearest whole per cent: the nearest achievable shares are 10/29 = 34.5% (which rounds to 34%) and 9/29 = 31.0% (which rounds to 31%). A 10/10/9 split is the likely one, but the printed figures are not its rounding; the text does not say how they were derived. The gender split (62/38) does fit 18/29 = 62.1% and 11/29 = 37.9%.
- **Manipulation check.** Table II shows that what participants were told barely predicted what they believed: 3 of 11 RC participants rated the robot as controlled, and 4 of 9 RA participants did so despite being told it was autonomous. The H1 contrasts therefore compare instructions, not beliefs.
- **For q8, telling is not showing.** The operator stayed out of sight throughout (locus 5). This study cannot speak to what a visible operator, such as a bunraku puppeteer, does to attention.
- **Against R34 (repeated).** The authors' conclusion is that the wizard may not need hiding (locus 15), and disclosure did not change perception ratings (locus 14). That is evidence, from robots only, against treating concealment of the operator as necessary for the interaction to work.
- **Outside the tags.** The "deep Wizard of Oz" chain, AI → human operator → robot → participant (§III-B, Fig. 3), is a four-party structure. It may interest q6 (triad), which this card is not tagged for.

## Verification

2026-12-05. S6 verifier, not the writer (Claude Opus 5.5). **Verdict: corrected.**

**Checked.**
- sha256 of `nasir2022questioning.pdf` recomputed: 688509b3…bd8429fd8eec, matches `object_read` and sha256.txt. The reading-order layer `nasir2022questioning.ro.txt` was already in the local folder; I matched against it and, for page locators, against per-page `pdftotext -raw` output written to my scratch folder (nothing written under the repository).
- Version: `pdfinfo` gives 8 pages, "LaTeX with hyperref", pdfTeX, created 15 Jun 2022; page-1 text has no IEEE header or copyright line; OpenAlex lists the Infoscience copy as `submittedVersion` and the IEEE DOI as `publishedVersion`. The card's "author's manuscript" with the submitted/accepted question left open is accurate. `read_depth: full_text` is honest: I read the whole layer (abstract to reference list); figures 6-10 are plots the layer cannot carry, as the card says.
- `apa` against `crossref.json`: four authors in order (Jauwairia Nasir, Pierre Oppliger, Barbara Bruno, Pierre Dillenbourg), 2022, title, *2022 31st IEEE International Conference on Robot and Human Interactive Communication (RO-MAN)*, pp. 1385-1392, DOI 10.1109/ro-man53752.2022.9900718: match. `type: proceedings` fits the README list; Crossref `proceedings-article`.
- All 16 loci found verbatim (line-end hyphens rejoined, whitespace collapsed). Locus 4's inner double quotation marks are the only ones changed to single. Every PDF page (1, 1, 1, 3, 4, 4, 5, 5, 5, 6, 6, 6, 6, 6, 7, 8) and every section heading checked; all correct. No speaker other than the authors.
- Numbers: N = 29; 9/11/9 (§IV-A); 62% / 38% (fits 18/29, 11/29); 35/35/30 (does not fit 29; change 4); about 30 minutes; PA/PC/PU = 12/9/8 and every cell of Table II (row and column sums 9, 11, 9 and 12, 9, 8); H = 3.756, 3.691, 4.265 with p = 0.05, 0.05, 0.039. All as the card prints them.
- p-values recomputed (scipy 1.13.1, chi-square tail): df 1 gives p = 0.0526 for H = 3.756, 0.0547 for H = 3.691, 0.0389 for H = 4.265; df 2 would give 0.153, 0.158, 0.119. The card's figures (0.053, 0.055, 0.039) and its df-1 reading are right. The two following-index results are printed as significant at "p-value = 0.05" but compute to just above .05.
- Keyword counts (reading-order layer, case-insensitive, references included): "stop motion" 0, "stop-motion" 0, "animator" 0, "puppet" 0, "chatbot" 0, "conversational" 0, "language model" 0, "Wizard" 37 (16 with capital W), "reveal" 27. Also "animat" 0, "decept" 4. The plain layer gives the same counts. The card's statement that the paper never uses "puppet" or "puppetry" holds.

**Where bullets claimed more or less than the source.**
- q8: "leans to rival B" claimed more than the data allow. Table II shows told condition barely predicting belief in every arm (4 of 9 told "autonomous" rated it controlled), and the authors' first reading is "pre-conceived notion[s]" (locus 12), with change over time only a possibility. Softened to "compatible with B, does not favour it". The card's own sub-bullet already said the study cannot separate the two. Left out but relevant: §VI ("Thirdly", PDF p. 7) states the fading possibility more plainly than §V-B ("one may begin with believing what the robot reveals but then change their mind") and calls for "more explicit assessment of the user's perception of the robot's autonomy". This supports the card's reading; it does not change the bullet.
- q10: calling WoZ "hidden-operator puppetry by method" is the card's framing; the paper derives WoZ from Kelley [2], an office-software design method. Added so the lead can rule.
- Against R34: the card left out the paper's own counter-finding that the false claim of autonomy changed behaviour and that "deception can be useful" (§V-A.2), and that locus 15 rests on nulls in N = 29 beside one significant PC-vs-PU difference. Added as a counterweight.

**Changed.**
1. Frontmatter: `verified`, `verified_against`.
2. q8 heading: "leans to rival B" → "is compatible with rival B ... does not favour it over 'never took it in'"; chain link given as nearest to AI.
3. q10 bullet: added the Kelley origin of WoZ and that the puppetry framing is the card's.
4. Caution, small cells: "Rounding is the likely reason" was wrong arithmetic. 35% and 30% are not shares of 29 rounded to whole per cent (10/29 = 34.5% rounds to 34%; 9/29 = 31.0% rounds to 31%). Replaced, and the gender split confirmed.
5. Against R34: added the counterweight sub-bullet.

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index after fix**.
- Checked: I read the whole paper in the reading-order layer (abstract to the limitations paragraph). All 16 quotations located; each PDF page number confirmed against a page-by-page text layer. Table II re-read from the layer: the rows sum to 12, 9 and 8 and the columns to 9, 11 and 9, which fixes the reading of the cells. p-values recomputed from the printed H with one degree of freedom: .0526, .0547 and .0389. Frontmatter against the Crossref record (four authors, 2022, pp. 1385–1392, conference start 29 Aug 2022).
- Changed: dropped the q10 tag from `claims`. The paper takes nothing from animation or puppetry by its own account; it traces Wizard of Oz to Kelley's design method. The q10 bullet stays as a note and is not used in the review.
- Decided: the review reports the two following-index results as printed, with the recomputed values beside them, and labels the chain link "robots".
- For the author: the one study read in the run that tests telling people about a hidden operator. A robot said "I am being controlled by a human" to 11 of 29 participants; at the end 3 of those 11 rated it as controlled. Ratings of the robot did not differ by condition; two behaviours did. Three limits: the operator was announced and never shown; belief was asked once, at the end; the cells hold 9 to 11 people from one university. The copy is the authors' manuscript, not the IEEE version.

