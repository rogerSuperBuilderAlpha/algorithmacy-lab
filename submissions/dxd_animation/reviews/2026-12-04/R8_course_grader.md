# R8: Course grader, PHD1750-3 / HF700-1 Foundations in Human Factors

Reviewer lens: the course instructor grading `COURSE_v2.md` against the course requirements and weights in
`BRIEF.md`. `PAPER_v2.md` is read only where it holds something the course version lacks that would raise
the grade. Written 2026-12-04 by Claude (Opus 5.5) as one panel reviewer. I read COURSE_v2, PAPER_v2,
SKELETON_v2, CHANGES_v2 and the brief in full, and checked the cards named below in `library/cards/`.
Bibliographic records marked *verified* were found on Crossref in this task; I did not read those works
themselves, so none of them may enter a draft until it has been read and checked by hand.

---

## 1. Verdict

**Major revisions** (as a course grade: a provisional **B+**, about 86–87 on the weighted rubric, if the
`[NEEDS]` items are filled and the author notes stripped; lower if submitted with the thesis sentence
still missing).

**The single most important fix:** make the course's human factors theory do generative work in the
Analysis and Synthesis section. At present the perception, cognition and human factors theories appear in
Foundations and then return in the Analysis mainly as caveats; the model's three moves are derived from
Lasseter, not from human factors theory, and "action" has no theory at all. An HF instructor will see
Table 1's columns "Perception | Action | Cognition" mapped onto "opaque | co-optive | triadic" by assertion
and ask why. The library already holds hand-checked cards (mode awareness, situation awareness, change
detection, model updates) that would let each row rest on an HF construct.

**A gate before any of this:** confirm which paper Professor Ericson approved (COURSE_v2 Note 13). The
proposal of record in `../phd1750_ericson/proposal.md` (dated 6 Oct 2026) is "Algorithmacy as a Human
Factors Problem: Re-coding Digitally Induced Altered States", and that folder's README says the final paper
is the DIAL/IJHCS article. COURSE_v2 builds on a different document, the Spaces proposal (Hunt, 2026d), and
says it proposes "the eye-tracking study proposed for this course" (Introduction ¶8). If the instructor
approved the DIAL paper, this sentence is false and the Connection to Research Agenda section revises a
proposal the instructor never saw. This is worse than Note 13 suggests: it is a submission risk, not a
reference-list detail.

---

## 2. Step 0: register and bar

**Register.** COURSE_v2 is an APA 7 student paper in the course's six required sections, written as a
dissertation framework paper with a proposed study; first person for the author's acts, American spelling.
Most of the body is `[DRAFTED]` (Claude's), so most of it is open to criticism; Roger's unmarked
introduction, the "three baseline conditions", the DXD definition and the quotations from his proposal are
off-limits for prose.

**The bar.** The course rubric: integration and synthesis 30%; analysis and critical thinking 25%;
literature 20%; relevance and contribution 15%; organization, writing and APA 10%. I grade content against
what a Foundations in Human Factors instructor expects from a doctoral student: course theories explained
and used, not only named; a line of reasoning that the theories carry; visible critical judgment about the
sources. Prose is judged only where it hides a reasoning problem, and any rewrite I propose must be plainer
than the text it replaces.

---

## 3. Grades by criterion

| Criterion (weight) | Provisional band | What holds it back |
|---|---|---|
| Integration and synthesis (30%) | **B** | Foundations are organized by literature (algorithmacy, text, animation, perception/cognition, HF) and the Analysis integrates the animation and AI-interaction evidence, but not the course theories; "action" is never treated as theory; Table 1's mapping of course topics onto setting conditions is asserted |
| Analysis and critical thinking (25%) | **A−/B+** | Strong self-correction ("What Cuts Against the Model"; "Two further arguments do less work than I first expected"), but the thesis argument is drafted and flagged `[NEEDS]`; the nearest rival (choice architecture, which the introduction itself cites) is never answered; the source critiques that show doctoral judgment sit in the author notes, not the text |
| Literature (20%) | **B+** | Good recent empirical base and several core journals, but the canonical HF theories an instructor expects are absent (Section 5 below); three arXiv preprints and a Substack post carry claims; five introduction sources are uncarded, unread or abstract-only |
| Relevance and contribution (15%) | **B+** | Timely problem and a testable model, but Implications is thin (194 words), the contribution to HF theory is never stated in the course version, and the agenda's dissertation link is a `[NEEDS]` |
| Organization, writing, APA (10%) | **B+/A−** | Six sections in order and in range for length; APA errors in author-list citations, reference suffixes, table format and a few British spellings; author notes and markers must be stripped |

Weighted, with the bands at their midpoints (B = 83, B+ = 87, A− = 90): 0.30 × 83 + 0.25 × 89 + 0.20 × 87 +
0.15 × 87 + 0.10 × 88 = 24.9 + 22.25 + 17.4 + 13.05 + 8.8 = **86.4** (my computation). The changes in
Section 7 are aimed at the two heaviest criteria; done together they would put the paper in the A range.

---

## 4. Part 1: theoretical rigor and argument structure, section by section

### 4.1 Introduction

**What works.** The raincoat-to-umbrella case is a good anchor, and the drafted paragraph after it fixes
the case's main weakness: the goal did not reverse, it formed (Lee & Ariely, 2006). The DXD definition is
clear. The drafted paragraph tying the argument to automation use (Parasuraman & Manzey, 2010) is the
right move for this course.

**What a grader marks.**

1. *The thesis is missing.* Introduction ¶7 holds a drafted thesis and a `[NEEDS]`. This is load-bearing
   for every criterion: the rubric's "coherent line of reasoning" begins here. If the submitted paper still
   carries Claude's sentence, the grader is grading Claude's thesis.
2. *"Predominantly" is never cashed out.* "Deciding through such an intermediary is predominantly an
   animation problem rather than a text problem." The Analysis shows that the two readings agree on
   perception and differ on who sets the display. That supports "also an animation problem" or "an
   animation problem in the respect that matters", not "predominantly". Either the author states what
   predominance means (which failures the animation reading predicts that the text reading cannot), or the
   word goes. This is part of the `[NEEDS]`, so I do not supply the sentence.
3. *Goal formation has an HF source the paper does not use.* Klein (2007), carded and hand-checked
   (`klein2007flexecution`), argues that planners "must expect to revise and even replace the goals we
   initially stated" and that tools built on plan-then-execute "impose on human activity a planning
   description that assumes well-defined search spaces and goals". For an HF instructor that is a closer
   anchor for DXD's "finish line still being worked out" than a consumer-research study, and its
   release-planning case ("some criteria were only realized after solutions were presented") supports the
   Table 1 rule that "commitments may follow a first provisional output". The hand-check says: cite as
   argument, not finding.
4. *The triad is introduced without evidence that people notice the third party.* PAPER_v2 §1 adds one
   sentence the course lacks: in Farmer and Harding's (2026) studies, a visible profit motive lowered what
   customers would pay on an AI sales agent's advice. One sentence of that kind makes the triad an
   observed phenomenon rather than a stipulation; it belongs in the course version.
5. *Roger's introduction sentences.* The flags in Notes 2–5 (goal "both knew", Weinmann for conversion
   design, Burrell's "technical illiteracy", initials for the two Starks, Ananny & Crawford read in
   abstract only, Silvio unread) are known. From a grader's chair the worst of them is that four of the
   five sources in the "three baseline conditions" paragraph are uncarded, unread or abstract-only, and
   these are the paragraph that defines the setting. A grader who knows Burrell will see "technical
   specialization" for Burrell's "technical illiteracy" (Note 4).

### 4.2 Relevant Theoretical Foundations

This section is where the integration grade is won or lost. I check each course topic against the question
the brief sets: is it treated as theory, or only named?

**Algorithmacy.** Treated as theory: the oracy–literacy–algorithmacy sequence, the three setting conditions
and three competencies, each glossed. Two weaknesses. (a) It rests on a manuscript in preparation and a
Substack post (Hunt, 2026b, c), with no page or section numbers (Note 6); "doctoral-level scholarly
sources" is a stated requirement, and a blog post carrying the design consequence ("structural
interventions that reshape the coordination environment") will be marked. (b) The in-principle claim ("I can
tell you everything about the algorithm and you would not be any better off") is quoted, not argued. An HF
reader knows a literature that says much the same about displays: ecological interface design holds that a
display should show the constraints of the work domain, not the internals of the controller (Vicente &
Rasmussen, 1992; *verified* record, unread). Citing it would turn a self-citation into a claim with an HF
pedigree; arguing against it (if EID would make the operator's rule visible as a constraint, is that not
explanation?) would show critical engagement.

**The stream as text.** Treated as theory through Schotter et al. (2014) on regressions; Park and Lee
(2024) and Cho and Lim (2026) are findings, not theory. Rayner et al. (1998) is owed; Saenger is not held.
This subsection is fair to the rival frame, which is good for the analysis grade.

**The stream as animation; the craft.** Lasseter, McLaren via Joubert-Laurencin, Chang and Ungar, and
Gonzalez are presented only in their favour. PAPER_v2 §4 holds the counter-evidence the course omits:
Thomas and Calder found "no significant difference in execution time between the four feedback
conditions" (p. 215); Dragicevic et al. warned that animation principles "may not necessarily transfer to
interaction design" (p. 2017); Schulz et al. note that the principles "were not verified scientifically"
(p. 12:2); and Gonzalez's tasks "had one correct answer and one user". An instructor grading critical
thinking will notice that the course version presents the craft as validated when the paper's own fuller
version says it is not. The best-known HF/HCI critique of animation, Tversky, Morrison and Bétrancourt
(2002; *verified* record, unread), is absent from both versions; a grader in this field may expect it.

**Perception, attention and cognition.** *Perception is treated as theory*, and well: event segmentation
theory (prediction error marks boundaries; boundaries regulate attention and memory) and Guided Search 6.0
(a priority map with five sources) are explained, not named. The problem is downstream: neither theory is
used to build a move. Zacks reappears only to discount an argument (Analysis ¶2) and as a pre-test in the
study; Wolfe reappears nowhere after Foundations. *Cognition is half theory*: Kahneman and Klein (2009) is a
theory of when intuition can be trusted and is used as one; Zindulka et al. (2026) is a finding. The theory
behind Zindulka's finding is source monitoring (Johnson, Hashtroudi & Lindsay, 1993; *verified* record;
the `zindulka2026ai` card records that the authors build on the Source Monitoring Framework). Idempotent
interpretation, "a reading of which party produced an output", is a source-monitoring judgment; naming the
theory would give the perception row a cognitive mechanism. The card also warns that part of the 37.7%
figure "can be bias rather than lost memory" (my reading follows the card's): one sentence saying so would
be visible critical engagement.

**Action is never treated as theory.** The word appears in Table 1's column heading and in the agenda's
last sentence ("action in when the supervisor intervenes"). No theory of action, intention or execution is
cited anywhere in the paper. For a course whose title topics are perception, action and cognition, this is
the largest single integration gap. The obvious candidate is Norman's account of the gulfs of execution and
evaluation. The library holds `norman1986cognitive` (Norman, 1986, "Cognitive Engineering", pp. 31–62),
but only as a metadata card: nothing in it says what the chapter argues, so the chapter must be read (it is
BROWSER_LIST row 12) before it is cited. Hutchins, Hollan and Norman (1985; *verified* record, unread) is
the companion source. On my reading, which must be checked against the chapter, intent specification is a
competency for crossing the gulf of execution when a second party reads the result, and idempotent
interpretation is a competency for crossing the gulf of evaluation when the output's author is hidden. If
the chapter supports that, the Action row has its theory and the triad has a precise statement: a third
party sits on both gulfs.

**Human factors: attention, reliance and calibration.** Treated as theory through Parasuraman and Manzey's
attentional integration. Two problems.

- *An overstatement.* "Parasuraman and Manzey (2010) integrate the research on automation complacency and
  automation bias and argue that both arise when attention shifts away from what an aid handles, under
  multiple-task load (p. 381)." The card's locus 1 ties multiple-task load to complacency only; locus 2
  says automation bias "occurs in both naive and expert participants" with no load condition; and the
  authors hedge that "attentional factors contribute to some but not all forms of automation bias"
  (locus 35, p. 405). The hand-check says to cite the account "hedged: 'some' forms". As written the
  sentence attributes to them a stronger claim than they make.
- *"Calibration" means three things.* The heading says calibration; Bo et al.'s "calibration" is a change
  in a 1–5 confidence rating (Note 9); Parasuraman and Manzey use calibration "to the true reliability"
  (locus 9); and in HF the standard sense is trust calibration, trust matched to automation capability
  (Lee & See, 2004; *verified* record, unread). The paper uses calibration for confidence matched to
  accuracy, a metacognitive sense. An HF instructor will expect Lee and See to be cited and the two senses
  kept apart. P4c and H4 both turn on this word.

### 4.3 Analysis and Synthesis

The brief asks whether this section integrates the literatures or lists them. My answer: **it integrates
the animation and AI-interaction literatures well and the course's HF theory poorly.**

**"Why Animation Rather Than Text."** ¶1 is genuine synthesis: it sets two readings side by side, finds
where they agree (perception) and where they differ (who sets the display). That is the best paragraph in
the paper for the 30% criterion. It is also drafted and flagged `[NEEDS]`, so the grader may be grading
Claude's argument. Its weak point, which the author must answer in his own sentence: "Reading research has
no seat for the party who sets the timing; animation is defined by it." Choice architecture, which
Introduction ¶4 cites (Johnson et al., 2012), and digital nudging (Weinmann et al., 2016, Introduction ¶2)
are accounts in which an interested party sets the presentation. A grader will ask why the interested
presenter makes this an animation problem rather than a choice-architecture or dark-pattern problem. The
answer the paper seems to need is that only animation is about the *timing of a sequence* (my reading),
but the text does not say so, and without it the "no seat" sentence is contradicted by the paper's own
introduction. The same paragraph's text reading is a straw figure: "the remedy belongs to the reader or to
a neutral typographer". Typographers and layout designers work for publishers and advertisers; a text
reading can seat an interested party too.

¶2 ("Two further arguments do less work than I first expected") is the clearest evidence of doctoral-level
critical engagement in the paper: Zacks et al. apply one account to film and text, so the event argument
supports both readings; Schotter's mask was eye-contingent, so the regression argument is an analogy. Keep
it. But it ends: "The claim that streaming constrains regressions is an analogy, and the proposed study is
built to test it." The proposed study cannot test it. Every arm streams, and "earlier content kept on screen
in every arm" (Agenda ¶3) removes the one thing that would constrain regressions. There is no
whole-reply-at-once arm (Park & Lee's comparison) and no auto-scroll arm. Either add one or change the
sentence.

**"The Model: Two Rules and Three Moves."** The selection rule is well formed and the Cavez et al.
legibility check is a smart addition. Three problems:

1. *The moves come from the craft, not from HF theory.* Each move is justified by Lasseter (and Schotter
   for keeping earlier content). Event segmentation, Guided Search, Kahneman and Klein, and Parasuraman
   and Manzey contribute nothing to which move is chosen or where it goes. This is the integration gap in
   its sharpest form. The library already holds what is needed:
   - *Cognition row (governance tracking) and mode awareness.* Mumaw, Sarter and Wickens (2001;
     `mumaw2001analysis`, hand-checked) study the loss of mode awareness, "the current and future state
     and behavior of the automation", and recommend raising "the salience of changes that can occur
     without explicit pilot commands". Björklund et al. (2006; `bjorklund2006mode`) quote Sarter and Woods
     (1995) defining mode awareness as the ability "to track and to anticipate the behaviour of automated
     systems". Intuitive governance tracking is, on my reading, mode awareness of a rule an interested
     operator changes. Saying so gives the row a 30-year HF lineage, narrows the novelty claim honestly,
     and lets the paper say what is new: the mode changes for the operator's reasons, and a counterpart
     is bound by it.
   - *The craft rule and change blindness.* Lasseter's "The change must come before, or after, the move"
     (p. 42) is the craft's version of a perceptual finding: changes that coincide with a transient are
     missed (Simons & Rensink, 2005; *verified* record, unread). Riggs and Sarter (2016;
     `riggs2016development`) define change blindness as missing "a signal when it coincides with another
     event or disruption (i.e., a transient)" and test an attention-guidance cue before a potential change.
     That is a perception theory underneath a craft rule: exactly the integration the 30% criterion
     rewards.
   - *Situation awareness as the frame for all three rows.* Endsley's levels (perception, comprehension,
     projection; Endsley, 1995, *verified* record, unread) line up with the moves: staging and labelling
     serve perception and comprehension of a determination; anticipation of a rule change serves
     projection. Endsley (2017; `endsley2017from`, hand-checked) adds the "automation conundrum" and finds
     that automating decisions hurts operator SA more than automation that supports SA. The commuter's
     agent automates decision and action (it "places the order"); Endsley's finding is HF support for the
     action move's provisional in-betweens, which at present rests on Lasseter alone. Her card also says
     the HASO model's designers appear as people who "give scant attention" to paradigms, "not as a party
     with interests of their own", which supports the paper's claim that HF lacks the third seat.
2. *Table 1's course mapping is asserted.* "The animator's model of DXD, by course heading" puts
   perception under opaque, action under co-optive and cognition under triadic. Governance tracking,
   "sensing that the rules are changing … from the feel of results", is at least as much perception (change
   detection) as cognition; intent specification is as much communication as action. A grader will read
   the column headings as fitted to the syllabus. Either argue the mapping in a paragraph (with the
   theories above) or drop "by course heading" and show the topic coverage another way.
3. *Manner versus character.* The model paragraph says the placement rule puts the technique "not on the
   character's manner". "What Cuts Against" ¶1 then says "The placement rule therefore has to be stated over
   manner, not over character." PAPER_v2 §5.1 states it correctly: "not on the system's manner: its pace,
   warmth or apparent thought". The course version contradicts itself, and the title ("Not the Character")
   states the rule the paper revises. The title is Roger's; I flag it, not reword it.

**"What Cuts Against the Model."** This is the analysis grade's strongest asset. Four contrasts, each tied
to a claim it narrows, ending "The dissociation is a bet, not a finding." Three things would lift it:

- *Signal detection theory is used but not explained.* Pak et al.'s sensitivity and bias are quoted but
  the theory that separates them is never stated. P5a's real claim is a signal-detection claim: manner
  shifts the criterion (more reliance), decision craft raises sensitivity. Pak et al. found the polite arm
  both more sensitive and more conservative (card: A′ 0.79 vs 0.80; B″ 0.10 vs 0.20), and trust ratings did
  not rise (6.03 vs 5.69, not significant). So Pak et al. cut against *both* halves of P5a, ratings and
  reliance, not only against "without raising discrimination". The paper should state which way manner is
  predicted to move the criterion; at present a conservative shift and a liberal shift would both be read
  as support.
- *The strongest HF contrast for P4a is missing.* Table 2 cites Parasuraman and Manzey as the contrast for
  P4a ("prompts to verify failed"). Mumaw et al. (2001) is closer: the green box that highlights every mode
  change for 10 s went unfixated within those 10 s in 53%, 45% and 62% of manual, expected and unexpected
  changes, and "only 1 of the 32 total cases" of a false mode was noticed although pilots fixated it
  (card loci 19–20, 25; the hand-check says cite the totals and loci 19–20, not the Discussion's 30–60%).
  That is direct evidence that an explicit cue of a mode change is often not looked at and, when looked at,
  not understood. Riggs and Sarter (2016) cut the other way for the detection half (hand-check: "one
  tactile study supports the detection half"). Wang and Yin (2023; `wang2023watch`) told every participant
  that the model was being updated and landed every update between blocks, P4's favourable arm, and found
  that reported change tracked real change only among people who had learned the old model, while reliance
  did not move. That last result is the empirical face of Kahneman and Klein's practice condition. All
  three cards are hand-checked and none is used.
- *The analogy paragraph is too brief.* PAPER_v2 §7.3 adds Hoerl (2015) and the point that "who moved, and
  whether the rule moved, are properties of the sequence", which is the paper's best one-line argument for
  why animation, not single-frame inspection, is the right frame. The course version cut it.

### 4.4 Implications

**Thin.** 194 words in four short paragraphs plus Table 2. Each paragraph restates something said
elsewhere: research points to Table 2; design restates Table 1's bottom two rows; HF practice is one
sentence about measures; organizations is one finding (Schilke & Reimann, 2025). Missing:

- *Implications for HF theory.* PAPER_v2's "Relevance to Human Factors/Ergonomics Theory" statement says
  the paper "extends theory on automation complacency and bias (Parasuraman & Manzey, 2010) to
  intermediaries that serve a third party" and brings craft knowledge into HF "through an account of the
  receiver, as May, Dean and Barnard (2003) argued such transfer requires". That is the course version's
  missing contribution statement, and it serves the 15% criterion directly. May, Dean and Barnard's
  "intermediate psychological account" (PAPER §5.1, p. 332) is also the cleanest justification for why the
  course theories are needed at all: the craft reaches interface design only through a theory of the
  receiver.
- *Training versus design.* Parasuraman and Manzey report that automation bias "cannot be prevented by
  training or explicit instructions to verify" (locus 24). That is HF evidence for Hunt's (2026b) claim
  that DXD works through structural interventions rather than teaching; it belongs here.
- *Tradeoffs.* Staging one determination at a time slows the decision; a cued rule change adds an
  interruption; provisional in-betweens add a commit step. An HF instructor expects workload and cost to
  appear in design implications. Multiple resource theory (Wickens, 2002; *verified* record in *TIES*,
  unread) is the standard frame.
- *Table 2's P7 (designers) is not motivated anywhere in the text.* One sentence in Implications should say
  why a design-practice proposition belongs in the set; de Winter and Eisma (2026; `dewinter2024ergonomics`)
  on a research–practice gap is in the library for this.

Target 400–450 words. Length cost is discussed in 4.7.

### 4.5 Connection to Research Agenda

**Specific about the study, not about the agenda.** The four arms, four hypotheses, three checks and the
proposal's own fail condition are concrete; that is better than most course papers. But:

1. *Dissertation position.* "This paper is the design arm of my dissertation on algorithmacy" plus a
   `[NEEDS]`. The repo's dissertation spine is three papers: a literature review finding space for
   algorithmacy, IIT as a tool, and experiments with that tool. A "design arm" is not one of them. The
   project memory also lists a separate Spaces dissertation plan (HF review, HCI theory, eye-tracking
   experiment), which is where the proposed study comes from (my reading). The paper currently merges two
   plans. This `[NEEDS]` is load-bearing for the 15% criterion and only Roger can resolve it.
2. *The study does not test the paper's central construct.* The study is dyadic: one person supervises a
   streamed reply. No interested party, no label, no rule change, no counterpart. It tests staging (H1,
   H2) and manner (H3). The triad that motivates the paper, and P2–P4 and P6, are untouched.
3. *H4 is mislabelled.* "Calibration is best in the decision-unit arm (H4, P4c)." P4c is "Cued changes give
   better-calibrated confidence", about rule changes. The study has no rule change, so H4 cannot test P4c.
4. *Complacency needs load.* Parasuraman and Manzey place complacency "under conditions of multiple-task
   load" (locus 1). A single supervision task without a concurrent task is the condition under which
   their account predicts little complacency. Either add a concurrent task (multiple resource theory says
   which kind competes with reading a stream) or say the study targets automation bias, not complacency.
5. *The manner arm confounds pace with exposure time.* A slower stream gives more time on the reply. If
   the manner arm raises detection, the paper would read it as P5a failing when it may be time on task.
   Equate total exposure or model it.
6. *Measures are undefined.* "Decision unit" needs an operational definition before the segmentation
   pre-test can check it; "error detection" needs hits and false alarms (SDT); "calibration" needs a metric
   (for example confidence–accuracy correlation or a calibration curve); "a calibrated standard" (Table 2,
   P4a) needs a model. SEEV (Wickens et al., 2003; *verified* record, unread) is the HF model of where a
   supervisor's eyes should go, by salience, effort, expectancy and value. Parasuraman and Manzey call for
   exactly such a normative model of "optimal attention allocation" (locus 33). SEEV would also let H1
   separate salience (any break) from value (a break at a decision), which is what the arbitrary-break arm
   is for.
7. *Action is not measured.* The section's last sentence assigns action to "when the supervisor
   intervenes", but no intervention measure is defined.
8. *The proposal quotation.* "the benefit may be attributed to something rather than segmentation" reads as
   a slip for "something other than"; Roger's own outline (`~/phd1750-litreview/paper/outline.md`) already
   marks it "probably 'other t[han]'". Quoting it unmarked will read as the paper's error. Add [sic] or
   "something [other] than".

### 4.6 Conclusion

Short and fair: it narrows the claim ("The model offers no proof that these moves help"). The novelty
sentence waits on Lachman (1997), as known. Two additions would help the novelty sentence survive a grader:
name the nearest predecessors, as PAPER_v2 §8 does (Cavez et al., 2026; Pinhanez, 2017), and, after the
mode-awareness material is added, say that governance tracking extends mode awareness rather than
appearing from nowhere. A grader who knows Sarter and Woods will otherwise discount the novelty claim.

### 4.7 Organization, length and APA

- **Length.** Body text is 3,820 words (CHANGES_v2 §F). At 250–275 words per double-spaced page that is
  about 14–15 pages (my computation: 3,820 / 275 = 13.9; 3,820 / 250 = 15.3), so the paper is near the
  15-page ceiling already. The additions recommended here (about 450–600 words) need matching cuts.
  Candidates: the roadmap in Introduction ¶8 (about 90 words could go to 40); the detail in "What Cuts
  Against" ¶3 (Knor's N and six points; Cho & Lim repeated from Foundations); the Statement on Generative
  AI Use does not count as body text if placed after the references (confirm with the instructor).
- **Missing section a grader expects.** No limitations paragraph. PAPER_v2 §7.5 has one ("No study has
  tested the model, no instrument yet measures algorithmacy … The paper brackets agent experience and works
  one case"). Three sentences of it in the Conclusion or Implications would cost little.
- **APA 7 errors** (fact, not style):
  - Three or more authors take "et al." from the first citation: "Schotter, Tran and Rayner (2014)" →
    "Schotter et al. (2014)"; likewise "Bo, Wan and Anderson (2025)", "Pak, Rovira and McLaughlin (2025)",
    and, in Roger's sentence, "(Weinmann, Schneider, & vom Brocke, 2016)" → "(Weinmann et al., 2016)".
  - Same-author, same-year suffixes start at "a": the list has Hunt 2026b, 2026c, 2026d and no 2026a.
    Re-letter to a, b, c in APA's order (alphabetical by title) or restore 2026a if it is cited.
  - "(McLaren, 1957, as transcribed in Joubert-Laurencin, 2014)" → APA's form is "as cited in".
  - Table labels: APA 7 puts **Table 1** in bold on its own line and the title in italic title case on
    the next line; "**Table 1.** The animator's model…" is not APA form.
  - The Joubert-Laurencin chapter is in an edited book but the reference names no editor; Crossref's record
    (DOI 10.1515/9781478091950-007) gives none, so check the book.
  - Three arXiv preprints (Cavez et al.; Rauchfleisch & Jungherr; Wu & Masson) and a Substack post are
    acceptable in APA but weigh on "doctoral-level scholarly sources"; label preprints as not peer reviewed
    in the text where they carry a claim (Rauchfleisch & Jungherr carry P2a's only support).
- **Spelling.** American spelling is required; the drafted text has "behaviour" (Analysis ¶1), "labeller"
  ("What Cuts Against" ¶3) and "labelled" (Table 2, P2b).
- **Strip before submission:** the HTML comment block, all `[DRAFTED]` markers, `[Note n]` call-outs, and
  the "Notes for the Author" section.

---

## 5. Part 2: research gaps, the HF theories an instructor expects

For each: status of the record, where it would go, and what it would change. "Library" means a
hand-checked card exists in `library/cards/`; "*verified*" means a Crossref record found in this task, work
not read; nothing here may enter the paper until read and checked by hand.

| Theory | Source and status | Where | What it changes |
|---|---|---|---|
| Situation awareness (levels; out-of-the-loop) | Endsley 1995, *Human Factors* 37(1), 32–64, *verified*; Endsley 2017, **library** | Foundations (HF); Table 1 as the frame for the three rows | Gives the three moves an HF backbone (perception, comprehension, projection); supports provisional in-betweens with evidence that automating decisions costs SA; supports "HF has no interested third seat" from the HASO card |
| Mode awareness, automation surprises | Sarter & Woods 1995, *Human Factors* 37(1), 5–19, *verified*; Mumaw, Sarter & Wickens 2001, **library**; Björklund et al. 2006, **library** | Cognition row; "What Cuts Against"; P4a support column | Intuitive governance tracking becomes mode awareness of an operator-changed rule; novelty narrows but survives; P4a gets its strongest contrast (unfixated and misread mode cues) |
| Norman's gulfs of execution and evaluation | Norman 1986 chapter, **library metadata card only, unread**; Hutchins, Hollan & Norman 1985, *HCI* 1(4), 311–338, *verified* | Action row; Foundations | Gives "action" a theory; states the triad precisely (a third party on both gulfs) — if the chapter supports this reading |
| Signal detection theory | Green & Swets 1966 (Crossref holds review records of the book, not the book); Stanislaw & Todorov 1999, *BRMIC* 31(1), 137–149, *verified*; Bartlett & McCarley 2019, **library** | HF Foundations; P5a/P5b; H2/H3 | P5a stated as a criterion shift vs a sensitivity gain; Pak et al. read correctly as cutting against both halves; Bartlett & McCarley: a clearer cue format is not thereby used |
| Multiple resource theory | Wickens 2002, *TIES* 3(2), 159–177, *verified* | Implications (costs); study design | Justifies a concurrent task so complacency can arise; predicts which secondary task competes with reading a stream |
| SEEV | Wickens, Goh, Helleberg, Horrey & Talleur 2003, *Human Factors* 45(3), 360–380, *verified* | Study design; H1 | Supplies the normative attention model Parasuraman and Manzey call for; separates salience from value in the break arms |
| Ecological interface design | Vicente & Rasmussen 1992, *IEEE SMC* 22(4), 589–606, *verified* | Algorithmacy subsection | An HF ally for "explaining the algorithm is not the design move" (show constraints, not internals), and a rival to test the seat label against |
| Trust calibration | Lee & See 2004, *Human Factors* 46(1), 50–80, *verified*; Chiou & Lee 2023, **library (abstract only)** | HF Foundations; terminology | Separates trust calibration from confidence–accuracy calibration; Chiou & Lee's relational "trusting" is a rival framing of the triad |
| Stages and levels of automation | Parasuraman, Sheridan & Wickens 2000, *IEEE SMC-A* 30(3), 286–297, *verified* | Analysis (the agent automates decision and action) | Locates the commuter's agent at decision and action stages; Parasuraman and Manzey's note that aiding information analysis rather than decisions may mitigate bias (locus 36) supports placing craft on the decision's information |
| Change blindness | Simons & Rensink 2005, *TICS* 9(1), 16–20, *verified*; Riggs & Sarter 2016, **library** | Cognition row; P4b | Grounds Lasseter's "before, or after, the move" in perception theory; P4b gets a mechanism |
| Source monitoring | Johnson, Hashtroudi & Lindsay 1993, *Psych Bull* 114(1), 3–28, *verified*; used inside Zindulka et al. (library) | Perception row; cognition Foundations | Idempotent interpretation becomes a source-monitoring judgment with a known theory of error |
| Animation effectiveness critique | Tversky, Morrison & Bétrancourt 2002, *IJHCS* 57(4), 247–262, *verified* | The craft subsection | The standard rival to "animation aids understanding"; shows the author knows the case against |
| Naturalistic decision making, goal emergence | Klein 2007, **library** | Introduction; action row | HF anchor for unformed goals and for commitments after a first provisional output |
| Distributed situation awareness | Stanton et al. 2006, **library** | Analysis, triad claim | Nearest HF account of several agents with "different, but potentially compatible" purposes; the card says it narrows "HF is dyadic" but not "HF has no interested third party" |
| Model updates | Wang & Yin 2023, **library** | P4a/P4c support column | Told-of-update, between-block updates: reported change tracked real change only for people who had learned the old model |

All six theories in the brief's example list (Wickens' multiple resources, SEEV, situation awareness,
Norman's gulfs, EID, SDT) are absent from both COURSE_v2 and PAPER_v2; SDT appears only as Pak et al.'s
measures, never as theory. Rasmussen's skills–rules–knowledge
framework would bear on "intuitive" (skill-based) tracking; Crossref did not answer my query, so it is
*unverified — check*.

---

## 6. Part 3: prose, only where it hides a reasoning problem

All passages below are `[DRAFTED]`. Replacements are suggestions in the paper's own plain register, and
like all Claude sentences they should be cut or rewritten by Roger where they carry the argument.

1. **Human Factors ¶1** (overstates the source).
   - Original: "argue that both arise when attention shifts away from what an aid handles, under
     multiple-task load (p. 381)."
   - Replacement: "argue that attention plays a central role in both, and that complacency in particular
     arises under multiple-task load (p. 381); they add that attention explains some but not all forms of
     automation bias (p. 405)."
2. **The Model ¶1** (contradicts "What Cuts Against" ¶1).
   - Original: "and not on the character's manner: its pace, warmth or apparent thought."
   - Replacement (PAPER_v2 §5.1's wording): "and not on the system's manner: its pace, warmth or apparent
     thought."
3. **Analysis ¶2, last sentence** (promises a test the design cannot run).
   - Original: "The claim that streaming constrains regressions is an analogy, and the proposed study is
     built to test it."
   - Replacement if no arm is added: "The claim that streaming constrains regressions is an analogy; the
     proposed study keeps earlier content on screen in every arm and so does not test it." If a
     whole-reply arm is added, keep the original.
4. **Agenda ¶3** (mislabels a hypothesis).
   - Original: "Calibration is best in the decision-unit arm (H4, P4c)."
   - Replacement: "Calibration is best in the decision-unit arm (H4)." Then either drop P4c from this study
     or add a rule-change event.
5. **Agenda ¶4** (asserts integration the design does not show).
   - Original: "The study carries the course's four topics in one design: perception in where boundaries
     fall and what draws the eye, action in when the supervisor intervenes, cognition in attribution and
     confidence, and human factors in detection and calibration under automation."
   - Replacement: "Each hypothesis tests one course topic: H1 perception (where the eye goes at a
     boundary), H2 human factors (error detection under automation), and H3 and H4 cognition (confidence
     and its match to accuracy). Action is measured as [intervention measure]."
6. **Analysis ¶1, "Reading research has no seat for the party who sets the timing"** sits inside the
   `[NEEDS]`. I do not supply the sentence. Roger's sentence has to say why an interested presenter makes
   this an animation problem and not a choice-architecture problem, since the introduction cites choice
   architecture.

---

## 7. Findings and changes, ranked by how much they would raise the grade

Each is tied to a criterion. File is `COURSE_v2.md` unless stated.

1. **Confirm the approved paper (all criteria; Relevance 15% first).** Note 13; `../phd1750_ericson/
   proposal.md` and its README name a different final paper. Introduction ¶8: "including the eye-tracking
   study proposed for this course". If the DIAL paper was approved, ask the instructor before submitting
   this one.
2. **Make HF theory build the model (Integration 30%).** Analysis, "The Model", and Table 1 ("by course
   heading"). Rest the cognition row on mode awareness (Mumaw et al., 2001; Sarter & Woods, 1995), the
   craft's "before, or after, the move" on change blindness (Riggs & Sarter, 2016), the action row on
   Norman's gulfs (after reading the chapter), and frame the three rows with Endsley's SA levels; argue the
   column mapping in one paragraph.
3. **Give "action" a theory (Integration 30%).** No action theory is cited anywhere; Table 1's "Action"
   column and the agenda's "action in when the supervisor intervenes" are the only appearances.
4. **Write the thesis and the animation argument in Roger's words, and answer the choice-architecture
   rival (Analysis 25%).** Introduction ¶7 `[NEEDS]`; Analysis ¶1 `[NEEDS]`; "Reading research has no
   seat for the party who sets the timing" against Introduction ¶4's "Choice architecture shows that how
   options are presented systematically shapes what people decide".
5. **Repair the study so it tests the paper's claims (Relevance 15%, Analysis 25%).** Agenda ¶3. Add an
   interested-party manipulation (a sponsored item or a labelled source) or a rule-change event; add a
   whole-reply or auto-scroll arm, or drop the regression claim; add a concurrent task or retarget from
   complacency to bias; equate exposure in the manner arm; define decision unit, hits and false alarms,
   and the calibration metric; fix H4's link to P4c.
6. **Expand Implications from 194 to about 400–450 words (Relevance 15%).** Add implications for HF theory
   (adapt PAPER_v2's relevance statement and May, Dean & Barnard's "intermediate psychological account"),
   training versus design (Parasuraman & Manzey locus 24), costs and workload, and a reason for P7.
7. **Import the counter-evidence on the craft (Analysis 25%, Literature 20%).** From PAPER_v2 §4: Thomas &
   Calder's null, Dragicevic et al.'s "may not necessarily transfer", Schulz et al.'s "not verified
   scientifically", Gonzalez's one-answer, one-user limit. Add Tversky et al. (2002) once read.
8. **Move the source critiques from the author notes into the text (Analysis 25%).** Notes 8 and 9 (Park &
   Lee's statistical errors and topic confound; Bo et al.'s "calibration" as a rating change) and the
   Zindulka response-bias caveat are doctoral-level judgment; in the notes they will be deleted unseen.
9. **State SDT and use it on P5 (Analysis 25%, Integration 30%).** "What Cuts Against" ¶2; Table 2 P5a.
   Predict the direction of the criterion shift; note that Pak et al. cut against ratings and reliance as
   well as discrimination.
10. **Add the missing HF citations (Literature 20%).** Section 5's table; at minimum Endsley, Sarter & Woods
    or Mumaw et al., Lee & See, Wickens (MRT or SEEV), Norman, and an SDT source.
11. **Fix the Parasuraman & Manzey overstatement and the "calibration" terminology (Analysis 25%).** Human
    Factors ¶1; the heading "Attention, Reliance and Calibration"; P4c; H4.
12. **Resolve manner versus character (Analysis 25%).** The Model ¶1 "not on the character's manner"
    against "What Cuts Against" ¶1 "stated over manner, not over character"; the title is Roger's and is
    flagged only.
13. **Fill the P4 support column from the library (Literature 20%).** Table 2 P4a "contrast: prompts to
    verify failed"; add Mumaw et al. (contrast), Riggs & Sarter (detection half), Wang & Yin (favourable
    arm, conditional on learning).
14. **Specify the dissertation link (Relevance 15%).** Agenda ¶1 `[NEEDS]`; reconcile "design arm" with
    the three-paper spine and with the Spaces plan.
15. **Add a limitations paragraph (Analysis 25%).** Adapt PAPER_v2 §7.5.
16. **APA and spelling (Organization 10%).** "et al." forms; Hunt 2026b–d re-lettered; "as cited in"; table
    labels; Joubert-Laurencin editor; "behaviour", "labeller", "labelled"; [sic] in the proposal quotation;
    strip markers and notes.
17. **Card or read the introduction's sources (Literature 20%).** Burrell, Stark & Vanden Broeck, Ananny &
    Crawford (abstract only), Silvio (unread). Known, but the paragraph they carry defines the setting.

---

## 8. Closing

**The biggest genuine strength.** The paper argues against itself in public. "Two further arguments do
less work than I first expected", the four contrasts in "What Cuts Against the Model", "The dissociation is
a bet, not a finding", and a proposition table with fail conditions are what a doctoral grader looks for
under critical thinking and rarely finds in a course paper. The selection-and-placement idea is a real
contribution: it says which parts of a craft to borrow and where to put them, and it can fail.

**The one thing only the author can supply.** The thesis in his own words, and with it the answer to the
question this review keeps returning to: what does the animation reading explain about a decider's
failures that choice architecture and the text reading cannot? Second only to that, he alone can confirm
with Professor Ericson which paper this course is grading.
