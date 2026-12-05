---
key: madill2025playing
apa: "Madill, P., Newton, M., Zhao, H., Lian, Y., McKendrick, Z., Finn, P., Nittala, A. S., & Sharlin, E. (2025). Playing with robots: Performing arts techniques for designing and understanding robot group movement. In *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (CHI '25)* (pp. 1–20). ACM. https://doi.org/10.1145/3706598.3713996"
authors: "Madill, Philippa; Newton, Matthew; Zhao, Huanjun; Lian, Yichen; McKendrick, Zachary; Finn, Patrick; Nittala, Aditya Shekhar; Sharlin, Ehud"
year: 2025
title: "Playing with Robots: Performing Arts Techniques for Designing and Understanding Robot Group Movement"
venue: "CHI '25"
volume: ""
issue: ""
pages: "1–20"
doi: "10.1145/3706598.3713996"
url: "https://dl.acm.org/doi/full/10.1145/3706598.3713996"
type: proceedings
facets: [F36]
claims: [q10, q11]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "ACM Digital Library full-text page (https://dl.acm.org/doi/full/10.1145/3706598.3713996, marked FREE ACCESS; page shows Article No. 600, pp. 1–20, published 25 April 2025), read in the author's Chrome and saved as text by the lead on 2026-12-05; ~/iit-playground/dxd_animation_local/pdfs/madill2025playing/madill2025playing.txt; sha256 5ef697d94e0349e09bdabaa370f12fcb2c759e6af211209973e14ae7a7f457be (recomputed 2026-12-05, matches provenance.txt); no page numbers in this view; article read in full (abstract to conclusion, acknowledgments, footnotes, figure captions; reference entries [52], [61], [82] read; the rest of the reference list scanned); figures seen only as captions and alt text; supplementary material not held; Crossref record crossref.json"
verified: corrected
verified_against: "madill2025playing.txt (ACM full-text page saved as text), sha256 5ef697d94e0349e09bdabaa370f12fcb2c759e6af211209973e14ae7a7f457be, and crossref.json; S6, 2026-12-05"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Philippa Madill, Ehud Sharlin and six co-authors (the acknowledgments thank "the Faculty of Arts"; the funders are Canadian) take techniques from drama and the performing arts and use them to design **movement patterns for a group of three quadruped robots** (Unitree Go2 "robot dogs"). They ask how performing-arts theory can inform robot movement (RQ1), how human group movement can be adapted to three robots (RQ2), and how the patterns affect bystanders' emotions (RQ3) (§1). They run three studies.

**Experiment 1 (§4): human movement on a stage grid.** Two three-hour participatory co-design sessions in a university theatre, 18 participants each (n = 36, aged 18–37), led by a professionally trained director. They used Bogart and Landau's Viewpoints exercises ("soft focus", group prompts) on a nine-square stage grid. No robots were present. The team coded the video and audio by thematic and interaction analysis. Findings: triangular shapes with one leader and two followers emerge "regardless of prompt" (§4.2.1), and gaze divides into "focus-looking" and "soft-looking" (§4.2.2).

**Experiment 2 (§5): from human patterns to robots, by way of stop motion.**
- The team named twelve patterns with two theatre specialists and ordered them as a story after the Hero's Journey, in three acts: Meeting (Gather, Scatter, Follow, Lead), Testing Boundaries (Trap, Merge, Retreat, Mirror), Trust (Support, Protect, Weave, Play) (§5.1.1, §5.4).
- **Stop motion was a small-scale prototyping step.** The team shot stop-motion animations of 3D-printed robot figurines and a wooden human mannequin on a taped 3 × 3 grid. The animations let them test and revise the patterns "without programming robots", and they iterated them "with the performing arts specialists to match the story and the scenes" (§5.1.2; Figure 6). The finished patterns were then coded into the robots with Unitree's block-coding app (§5.2).
- One professional actor and one director then ran the twelve scenarios with the real robots for two hours in a rehearsal room. The robots "were programmed independently and controlled off-camera", and an unstructured interview followed (§5.3). The actor began "tentative and cautious" and ended playing with the robots (§5.4).

**Experiment 3 (§6): user study.**
- Participants: N = 20 volunteers (mean age 25.5, SD 3.96; 14 male, 6 female), paid $20. 13 of the 20 had a technical degree, and mean self-rated technical ability was 4.5/5 (§6.1, §8.1.6).
- Procedure: each participant stood on the grid while the three robots ran the twelve fixed patterns. After each one they chose the pattern name and category from a list and marked their feeling on a circumplex model of affect (valence × arousal). They thought aloud, filled in pre- and post-questionnaires (5-point Likert items), and finally wrote a narrative connecting the twelve movements (§6.1). Sessions took 45–60 minutes.
- Results, with numbers as printed:
  - "95% of movements had an average placement within the two high valence quadrants" (§6.2.1).
  - The Spearman correlations printed in the text run from −0.45 (Retreat–Support valence, p < 0.05) to 0.91 (Follow–Support arousal, p < 0.00001) (§6.2.1). The full matrices are in Figure 10, seen only as a caption.
  - "9 of the 12 movement patterns had overall accuracy exceeding 0.2". The authors call this better than chance and cite a 16% significance threshold from prior work [90] (§6.2.2).
  - Play was identified by all participants; Gather and Mirror by 80%. Merge was read as Trap 40% of the time, and Trap as Lead 40% (§6.2.2).
  - Weave and Merge were selected 4.2% and 2.9% of the time, with 0% accuracy (§7.1.1).
  - Sentiment analysis of the narratives with NLTK: "85% of narratives were neutral-positive" (§6.2.3).
  - The self-reported measures showed no significant differences, including comfort as owner or bystander before and after the study (§6.2.5, §7.1).
  - Thematic analysis found five themes: Trust, Zoomorphism, Social, Sensory, Movement. Synchronized movement read as "militaristic". Several participants stood apart as observers, which the authors liken to the theatrical "Alienation Effect" (§6.2.4).
- The authors offer five design guidelines (§7.2), and in §7.1.2 they recommend stop motion as an HCI/HRI prototyping tool.

**Limits they state (§8.1):**
- the robots were controlled independently, not by a central server;
- battery life was about 2 hours;
- the three robots differed slightly in their locomotion;
- the movement names, coined by performing artists, confused lay users;
- participants positioned themselves as observers and tended to "dominate the robots";
- the participants were young and technical;
- the setting was an ideal 3 × 3 grid with one participant.

## What the paper uses it for

- **q10 (what has been carried from animation and puppetry to agents and robots, and was it tested?): supports answer A for robots, with a tested user study, but what was carried is mostly theatre, not animation.** Chain link: robots, by way of theatre and one stop-motion step; not AI. The transfer runs from **drama and performing arts** (Viewpoints, blocking, status, the Hero's Journey) into the **movement design of a zoomorphic quadruped robot group**. Stop motion enters only as the designers' medium for prototyping (loci 3–9). The tested outcome is the user study's N = 20: emotional placement on a circumplex, recognition of pattern names, and narrative sentiment (loci 11–14). No condition compared stop-motion-prototyped movement with movement designed another way, so the study tests the patterns, not the contribution of stop motion. Puppetry appears only as one cited strand of prior HRI work ("puppetry [52]", §2.1). The reference list also holds Hoffman, Kubat and Breazeal 2008, "A hybrid control system for puppeteering a live robotic stage actor" (ref. [46]), which §2.1 cites only for actors' sense of a robot as a "real actor".
- **q11 (has anyone applied stop-motion craft to human–AI interaction?): rival answer B (prior work exists) for robots, in a narrow sense; answer A (no work found) for conversational AI, in this source only.** Chain link: SM, carried to robots; not AI. Whether a robot study counts as human–AI interaction for q11 is the lead's ruling.
  - *Robots:* yes, and the card must name it. Stop motion was used to design robot movement for human–robot interaction (§5.1.2, §7.1.2). The use goes only as far as **frame-by-frame figurines photographed to preview and revise paths and positions on a grid before programming**. It is a scale-model previsualisation for the designers.
  - What the paper does **not** carry: nothing about the stop-motion animator's craft of making an audience believe, timing a performance for a viewer, or hiding or showing the making. The only point of contact with story is that the animations were "iterated with the performing arts specialists to match the story and the scenes" (locus 5), and the story came from the Hero's Journey framework, not from animation. The single source cited for stop motion, Purves 2014 (ref. [82], *Stop-motion Animation: Frame by Frame Film-making with Puppets and Models*), is cited once, for the definition of stop motion (locus 4).
  - The text does not say that Experiment 3's participants ever saw the animations; §6.1 describes only the robots on the grid.
  - *Conversational AI:* none. Searching the whole saved text (article, references, page chrome) gave these counts: "conversational" 0, "chatbot" 0, "language model" 0, "large language" 0, "Wizard" 0. "LLM" has 0 whole-word hits; the 2 case-insensitive hits are inside the surname "Follmer" in two reference entries. "AI" as a whole word appears once, in the title of a 2026 citing work in the page's "Cited By" list ("AI-Driven Interactive Art Installations"); the page-chrome tab "AbstractAI Summary" also contains it. Neither is the article's text. "artificial intelligence" appears 3 times, all in venue names of references. "agent" or "agents" appear only for robots, the human actor, or the title of a reference (Bruce et al. 2000, "believable agents").
  - The gap sentence can therefore say that no conversational-agent work was found *here*. It cannot say that stop motion has never been used in HRI, because the authors present it as a prototyping tool for robots and call it "underutilized in HCI and HRI research" (locus 10).
- **Against R34 (brief point 3), under q11.** The paper treats stop motion as **ordinary design prototyping**: "Similar to traditional HCI prototyping methods, stop motion allows for efficient testing and iteration before full-scale implementation" (locus 10). The makers see and revise each pass, iterating with specialists (locus 5). There is no audience, and no opacity or one-way work is described. This is the "craft is ordinary production" reading the brief asks the card to record. It concerns how this team used stop motion, not what stop-motion animators report.

## Loci

The ACM full-text view has no page numbers (the page gives Article No. 600, pp. 1–20). Each locator is the section number and heading, or the figure caption, plus the paragraph's first five words where the section is long. Quotations were matched against `madill2025playing.txt`. The figure captions appear twice in the layer, once in the body and again in a figure list after the references; locus 6 is matched at the first. A citation number in square brackets is kept as printed, and where the layer has two spaces before the bracket, one is given. No locus contains inner double quotation marks, so none were changed.

1. "In a follow-up studio work, we identified twelve common group movement patterns, transposed them into a performance script, built a scale model to support the performance process, and evaluated the patterns with a senior actor under studio conditions." Abstract.
2. "We used insights from Experiment 1 to prototype movement patterns through stop-motion techniques, adapting the findings to a narrative-driven design." §1 Introduction, ¶ "To answer our research questions".
3. "Before scaling up the movements to studio level, stop motion was employed for prototyping the movements at a smaller scale." §5.1.2 Prototyping Movement Patterns, ¶ "The terminology for the movement".
4. "Stop motion is an animated filmmaking technique in which objects are physically manipulated in small increments between individually photographed frames to appear to move independently or change when the series of frames is played back [82]." §5.1.2, ¶ "Stop Motion. Stop motion is" (the sub-head "Stop Motion." precedes it; [82] is Purves 2014).
5. "This enabled testing and iteration of our movement patterns without programming robots. We used 3D-printed models of the robots and a wooden human figure to create stop-motion animations (Figure 6). These were iterated with the performing arts specialists to match the story and the scenes." §5.1.2, ¶ "Stop Motion. Stop motion is".
6. "Frame taken from our stop-motion animation. Stop-motion animations were created on a smaller scale to accommodate iterations in the movement design." Figure 6 caption.
7. "After finalizing movement patterns through stop-motion, robots were programmed to execute those movement patterns." §5.2 Implementation, ¶ "After finalizing movement patterns through".
8. "Our second study utilized the narrative framework from our stop-motion storyboards and was designed to test our movement patterns in controlled human-robot social interactions." §5.3 Study: Performance Workshop as an Embodied Research Methodology, ¶ "Our second study utilized the".
9. "We again utilized a nine-square grid (from the prior experiment and our stop motion scenarios) for topographical reference for both the participant and the robots." §5.3, ¶ "We held our workshop in".
10. "Stop motion, a well-established technique in filmmaking and performing arts is underutilized in HCI and HRI research. Our design process for group robot movements demonstrated its value as a prototyping tool, offering scalability and spatial awareness. By scaling down physical space, stop motion simplifies complex interactions, enabling the rapid creation of animations for iterative feedback. Additionally, it aids in visualizing spatial relationships and refining group dynamics, facilitating the design of movement patterns and situational awareness exercises. Similar to traditional HCI prototyping methods, stop motion allows for efficient testing and iteration before full-scale implementation. Its potential to enhance the design of coordinated robot behaviours makes it a valuable yet under explored tool in HCI and HRI, particularly for group interaction scenarios where precision and coordination are essential. This technique deserves further attention as a practical and cost-effective addition to the HCI/HRI design toolkit." §7.1.2 Stop Motion as an Efficient Technique for Prototyping Group Movement (the whole section, one paragraph).
11. "We recruited 20 voluntary participants (mean age: 25.5, sd: 3.96, 14 male, 6 female) for the user study." §6.1 Procedure, ¶ "We recruited 20 voluntary participants".
12. "95% of movements had an average placement within the two high valence quadrants (HVLA and HVHA)." §6.2.1 Circumplex Model of Affect.
13. "Notably, 9 of the 12 movement patterns had overall accuracy exceeding 0.2, indicating participants could identify these at rates better than chance." §6.2.2 Intended vs Perceived Movement, ¶ "In follow-up analysis, we compared".
14. "85% of narratives were neutral-positive, with the average positivity score being 3.92 times greater than the average negativity score." §6.2.3 Narratives from Participants.
15. "Many of our participants were young people (mean age 25.5) with high self-rated technical ability (13/20 participants had a technical degree related to computers or programming and the average rating was 4.5/5)." §8.1.6 Participant Demographics.

## Caution

- **Version read.** This is the ACM full-text HTML, copied in the browser by the lead; it is not the PDF. It is the publisher's version (ACM's own page for the version of record), not an author's manuscript. It has no page numbers, so cite by section. The supplementary ZIP (the analysis notebook and study data) was not held, and the paper sends readers to it for the full Experiment 2 script and for the pet-familiarity analysis (§5.1, §7.1).
- **Type field.** The lead's message asked for `type: article` and also said to follow the README's type list. That list has `proceedings`, Crossref's record says `proceedings-article`, and the run-8 card `metzger2024empowering` (also a CHI paper) uses `proceedings`. I set `proceedings`; **the lead decides**.
- **A printed figure that cannot be a share of twelve.** "95% of movements had an average placement" in the high-valence quadrants (locus 12). With twelve movements, a share of movement averages can only be a multiple of 1/12: 11/12 = 91.7% and 12/12 = 100%, computed today. The 95% may be a share of the 240 individual placements (20 × 12), but the text does not say so. Do not cite it as printed without that caveat.
- **Two counts for term confusion.** §6.2.2 says 30% of participants asked about "merge" and/or "weave" (6 of 20); §7.1.1 says 8 participants asked about the movement terms (8/20 = 40%, computed; the paper prints the count only). These may count different things (two terms vs all terms); the text does not reconcile them.
- **Correlations: n and one p-value.** The paper does not say how many ratings each Spearman correlation rests on. Assuming n = 20 (one rating per participant per pattern), I recomputed the two-sided p from the t approximation (scipy 1.13.1, 2026-12-05): −0.45 gives p = 0.047 (printed < 0.05); −0.44 (Support–Scatter valence) gives p = 0.052 (printed < 0.05; the critical |r| at .05 for n = 20 is 0.444, so the printed value is borderline and depends on rounding); 0.77 gives p = 7.2 × 10⁻⁵ (printed < 0.0001); 0.71 gives p = 0.00045 (printed < 0.01); 0.91 gives p = 2.6 × 10⁻⁸ (printed < 0.00001); 0.83 gives p = 6.0 × 10⁻⁶ (printed < 0.00001). The Figure 10a caption gives the valence colour scale as "-0.4 (dark blue) to 0.3(red)", which does not cover the printed valence values −0.45, 0.77 and 0.71. §6.2.1 also prints a positive arousal correlation for Retreat–Support (0.83) and then says Retreat "had a negative correlation" with Support, which holds only for valence.
- **"Better than chance".** The accuracy threshold of 0.2 is taken from prior work on a different set of patterns ([90]: "above 16% are statistically significant"). No test on these data is reported. With 12 options, simple guessing would give 1/12 ≈ 8.3% (computed today, assuming uniform guessing; the paper does not state a chance level).
- **"A large study".** §7 calls Experiment 3 "a large study"; it had N = 20, mostly young and technical (locus 15). There was no control or comparison condition.
- **Purves at second hand.** The definition in locus 4 is the authors' sentence citing Purves 2014; it was not checked against Purves. The reference entry reads "Barry JC Purves. 2014. Stop-motion Animation: Frame by Frame Film-making with Puppets and Models. A&C Black, London, UK." (ref. [82]). The library holds `purves2014stopmotion` (ptanim, abstract) and RUN8_S0 plans an upgrade.
- **"Filmmaking and performing arts".** §7.1.2 calls stop motion a technique "in filmmaking and performing arts" (locus 10) and cites no source for the performing-arts part.
- **Against R34 (repeated from q11).** Stop motion appears here as cheap, visible, revisable previsualisation, "similar to traditional HCI prototyping methods" (locus 10), worked in a loop with specialists (locus 5). The animation had no audience. This cuts against reading stop motion as opaque, one-way work, but only for this team's use. It is not evidence about professional stop-motion animators.
- **Hidden operators, outside the tags.** In Experiment 2 the robots were "controlled off-camera" (§5.3), and the actor reported the reset moment as "questioning the autonomy of the robots" (§5.4). In Experiment 3, "participants knew they were interacting with robots" (§8.1.5); nothing says whether they were told the patterns were pre-scripted. §6.2.4 links participants' observer stance to the theatrical "Alienation Effect", which "aims to heighten awareness of the artificiality of a performance". That bears on q2 and q7, which this card is not tagged for; the lead may want to look at it.
- **Novelty claim in the paper.** The authors say no foundational work has systematically applied performing-arts theory to group movement for quadruped robots (§1). This card does not check that claim.

## Verification

2026-12-05. S6 verifier, not the writer (Claude Opus 5.5). **Verdict: corrected.**

**Checked.**
- sha256 of `madill2025playing.txt` recomputed: 5ef697d9…a7f457be, matches `object_read` and provenance.txt.
- Version: ACM's own full-text page (Article No. 600, "FREE ACCESS"), so the publisher's version. `read_depth: full_text` is honest: I read §1 to §9, acknowledgments, footnotes and the supplementary-material note in the same file; the body is all there. Figures exist only as captions and alt text, as the card says.
- `apa` against `crossref.json`: eight authors in the same order, 2025, title, *Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems*, pp. 1-20, DOI 10.1145/3706598.3713996: match. `type: proceedings` fits the README list; Crossref `proceedings-article`. provenance.txt says "type: article"; the card's Caution already leaves this to the lead.
- All 15 loci found verbatim in the layer (whitespace collapsed). Locus 6 occurs twice (body and figure list), as the card says. Every section heading and paragraph opener given as a locator checked against the layer; all correct. No locus names a speaker other than the authors.
- Numbers, each against its section: n = 36 (2 × 18), ages 18-37 (§4.1); N = 20, mean age 25.5, sd 3.96, 14 male / 6 female, $20, 45-60 minutes (§6.1); 95% (§6.2.1); 9 of 12 > 0.2, 16% threshold from [90], Play all, Gather and Mirror 80%, Merge as Trap 40%, Trap as Lead 40%, 30% asked about merge/weave (§6.2.2); 85% neutral-positive, 3.92 (§6.2.3); 8 participants, 4.2% and 2.9%, 0% (§7.1.1); 13/20, 4.5/5 (§8.1.6); battery about 2 hours (§8.1.2). All as printed. Arithmetic: 95% of 12 movements is impossible (11/12 = 91.7%, 12/12 = 100%), card already says so; 4.2% and 2.9% fit 10/240 = 4.17% and 7/240 = 2.92%; 85% = 17/20; 30% = 6/20; 40% = 8/20. Chance at 1/12 = 8.3% (card's computation) confirmed.
- p-values: the source prints Spearman r with p but no n or test statistic. Recomputed under n = 20 (assumption labelled in Caution). Five of six printed bounds hold; Support–Scatter r = −0.44 gives p = 0.052 against a printed p < 0.05 (borderline; added to Caution). The card itself cites only −0.45 and 0.91, both of which hold.
- Keyword counts (case-insensitive, whole saved text, including references and page chrome): "stop motion" 8, "stop-motion" 9 (of these, 2 in the duplicated Figure 6 caption and 1 in the Purves reference title), "animator" 0, "puppet" 3 ("puppetry [52]" §2.1; "puppeteering" in ref. [46]; "Puppets" in ref. [82]), "chatbot" 0, "conversational" 0, "language model" 0, "Wizard" 0, "reveal" 4 (all ordinary verbs: §4.2, §4.2.1, §6.2.2, §8.2.3). The card's counts for "conversational", "chatbot", "language model", "Wizard", "LLM" and "artificial intelligence" match; its claim about "AI" did not (change 3).
- Claim bullets against loci: q10 bullet matches loci 1-15 and the absence of any comparison condition (§6.1, §7). The q11 bullet is right that participants are never said to see the animations (§6.1, §9).

**Where bullets claimed more or less than the source.**
- q11: the bullet did not name answer A or B or the chain link as RUN8_S0 §2 requires. It is B for robots (stop motion used in HRI design) and A only for conversational AI, and only for this source. Whether robots count as "human-AI interaction" is left to the lead.
- q10: "puppetry appears only as one cited strand" understated slightly: ref. [46] is a puppeteering system, cited twice in §2.1 but never for puppetry. Added.
- Passages bearing on the tags that the card left out, none of which changes a bullet: §5.3 says the workshop ran "without the pressure of performing for an audience" (supports the card's "no audience" point); §7 calls the work "a previously unexplored area".

**Changed.**
1. Frontmatter: `verified`, `verified_against`.
2. Experiment 3 results: "Spearman correlations ... run from" now says "printed in the text", with Figure 10 seen only as a caption.
3. q11 sub-bullet on "AI": the whole word appears once, in a 2026 citing work's title in the "Cited By" list (page chrome), not only in "AbstractAI Summary".
4. q11 bullet heading: names rival B (robots) and answer A (conversational AI, this source only) and the chain link (SM to robots; not AI).
5. q10 bullet: added ref. [46] (puppeteering system).
6. Caution, term confusion: 40% marked as computed (8/20); the paper prints the count only.
7. Caution, version: states it is the publisher's version.
8. Caution: new bullet on correlation n, recomputed p-values, the Figure 10a colour scale, and the Retreat–Support sign.

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: all 15 quotations located in the saved page text. I read every line of the article that mentions stop motion (§1, §5.1.2 and its Figure 6 caption, §5.2, §5.3, §7.1.2, reference [82]) and §6 whole (procedure and results of the user study). Frontmatter against the Crossref record (eight authors, 2025, pp. 1–20). The verifier's eight changes read against the source.
- Changed: nothing. `type: proceedings` stays; it matches the README list and Crossref.
- Decided: for q11 the review scopes the gap sentence to conversational AI and names this paper as stop motion used to prototype robot movement. Whether work on robots counts as human–AI interaction in R34's sense is Roger's to rule. The printed "95% of movements" is not used: twelve movements cannot give 95%.
- For the author: the nearest prior work to the paper's idea, and it does something narrower. A team photographed 3D-printed robot figurines frame by frame to try out twelve group-movement patterns before programming three quadruped robots, then tested the patterns with 20 volunteers. The article says nothing about story, the audience's belief or what is shown of the making, and it cites Purves (2014) once, for a definition. It argues that stop motion is underused in HCI and HRI as a prototyping tool (§7.1.2).

