# Review package: synthesis of nine reviews of COURSE_v2 and PAPER_v2

Claude (Opus 5.5), main session, 4 December 2026. This file is a synthesis written by hand. It adds to the nine
reviews and does not replace them. Each review is in this folder and should be read in full. Every factual or
citation claim adopted below was checked against a card, a source text layer or Roger's own files before it was
adopted. The checks and their results are in `VERIFICATION.md`. Works a reviewer found only in a database
record are listed as leads, not as evidence. None of them may enter a draft until it has been carded and checked
by hand.

## The panel and its verdicts

| Reviewer | Lens | Verdict | File |
|---|---|---|---|
| R1 | Human factors / TIES theorist | Major (both) | `R1_human_factors.md` |
| R2 | Perception and cognition (reading, segmentation, attention) | Major | `R2_perception_cognition.md` |
| R3 | Animation studies, puppetry, film theory | Major | `R3_animation_studies.md` |
| R4 | HCI, LLM interfaces, novelty search | Major (both) | `R4_hci_llm_novelty.md` |
| R5 | Organization theory, algorithmacy, dissertation fit | Major | `R5_org_theory_algorithmacy.md` |
| R6 | Hostile "Reviewer 2" | PAPER reject and resubmit; COURSE major | `R6_hostile_reviewer2.md` |
| R7 | Copyedit and citation audit | Minor on mechanics, four citation errors first | `R7_copyedit_citations.md` |
| R8 | Course grader (PHD1750-3 / HF700-1) | Major; provisional B+ (about 86) | `R8_course_grader.md` |
| R9 | Practitioner (designer of agent interfaces) | Major (both) | `R9_practitioner_reader.md` |

**Overall: major revision for both papers.** Two things stand out:

- **The papers are strong on honesty and testability.** Every reviewer who named a strength named one of two
  things: the papers report the evidence against them, and the placement rule (craft on the decision, not on
  manner) is new and can fail.
- **The papers are weak where the thesis meets its warrant.** Five reviewers found independently that the
  argument deciding "animation rather than text" does not hold as written.

**The single most important fix.** The thesis sentence has to be rewritten around the property that actually
separates the two readings. On the evidence the panel checked, that property is not that someone sets the
timing. It is that a party whose interests diverge from the person's sets it, and that party binds the person.
That property comes from algorithmacy, not from animation. Only Roger can write the sentence (decision D2
below).

## Part A. Decisions only Roger can make

These come first because the other fixes depend on them. Each is stated with the evidence behind it and the
options the panel offered. Where the panel agrees, I give a recommendation. The choice stays Roger's.

**D1. Which paper does the course grade?** (R8, R7; earlier COURSE Note 13)

- Evidence: `../phd1750_ericson/proposal.md` is "Algorithmacy as a Human Factors Problem: Re-coding Digitally
  Induced Altered States" (6 Oct), and its README says "the final paper is the IJHCS article".
- Conflict: COURSE_v2 says it proposes "the eye-tracking study proposed for this course", which is the Spaces
  proposal.
- Consequence: if Professor Ericson approved the DIAL paper, that sentence is false. The Research Agenda section
  would then revise a proposal she never saw.
- Action: ask her before 15 Dec. This gates submission, not just the reference list.

**D2. What does "animation" mean in the thesis?** (R1, R2, R3, R5, R6, R9)

The drafts use three senses:
1. Silvio and L. Stark's projection of personhood, the sense in Roger's third baseline condition.
2. McLaren and Lasseter's craft of timing between frames.
3. "Frames set by a party with interests".

The model holds back sense 1 (persona) and the centre of sense 2 (pace). Its three moves are a label, a commit
step and a notice, and none of them needs motion (R3 finding 1; R9 finding 2). The panel offered four ways out,
and they fit together:

- **Problem and toolkit** (R6 option 3; R2; R5). Make the interested, binding party the problem, which
  algorithmacy supplies. Make animation the toolkit: a craft for placing change in time. Drop "predominantly".
- **Timing for readability against timing for character** (R3). Keep timing in the model, and restate the
  placement rule so it holds back timing that builds character and selects timing that serves readability (the
  hold, the staged state).
- **A claim the text reading does not make** (R1, R6 option 1, R3's proposed P0). Example: the same display
  timing, attributed to an operator with a stake, changes reliance and checking more than when it is attributed
  to the reader's own pacing.
- **Display-paced dynamic text** (R2). The perceptual claim becomes "the reply is display-paced dynamic text
  whose pace, breaks and order are set by an interested party". That claim is testable, and the reading
  literature already studies it.

*My recommendation (adjudication).* These four do not compete. Together they give one thesis:

- the problem is algorithmacy's interested, binding intermediary;
- the stream is where that party's control shows, in time;
- animation is the craft for working in time;
- one proposition tests whether attributing the timing to the interested party matters.

That keeps the title ("Animate the Decision, Not the Character") true and makes the thesis falsifiable. The
words are Roger's to write.

**D3. Is the cognition move a change alert, and does DXD relieve or exercise the competency?** (R5, R6, R7, R1)

- *Your own post rules the move out.* Hunt (2026b), published file line 142, lists "issuing change alerts" with
  "drafting explanatory text" as moves that "address legibility without shifting structural dynamics". Its third
  proposition (line 164) predicts that "bounding beats explaining … dispatching passive change notifications".
  PAPER §5.2's "Each move passes the test Hunt (2026b) set" is therefore false for the cognition move. It is
  doubtful for the perception move.
- *The move replaces its own competency.* Intuitive governance tracking is defined as sensing change "from the
  feel of results rather than from announcements", and the move supplies an announcement (R1, R5, R6).
- *By Paper 2's rule, the moves design the competencies away.* Paper 2 admits a facet only where a condition is
  withheld (Paper 2, ll. 422, 455). The label and the cue restore those conditions, so they remove what the
  competency exists to cope with (R5).
- *Options:*
  - **(a) Substitute.** DXD relieves people of algorithmacy by restoring withheld conditions. Keep the label and
    the cue, drop the claim that they pass the Hunt (2026b) test, and argue for them against the post.
  - **(b) Scaffold.** DXD exercises the competency: show what a change did to results rather than announcing it
    (DeVito's visual change signals), and take the structural move from Hunt (2026b), the backward-compatible
    update (Bansal et al., 2019, carded and uncited).
  - **(c) Both.** Keep the cue as an auxiliary to a bounded, compatible update.
- *Recommendation:* (c). It is the only option consistent with the September post, the library evidence (mode
  annunciations are often not looked at, and when seen not understood; Mumaw et al. loci 19–20, 25, 30–31) and
  the action move, which every reviewer who discussed it said passes the structural test (R5, R9).

**D4. Which algorithmacy does this paper use?** (R5)

- The drafts' competency names, their derivation and the sense of "co-optive" differ from Roger's Paper 2 draft
  (asymmetric interpretation, intent specification and temporal tracking, derived from withheld conditions),
  from Paper 1 v38 and from Hunt (2026c).
- The Conclusion's "opaque, binding, adaptive" is the Lima triple, not the triple in the body.
- Choose one wording and its derivation, and use it in both papers.

**D5. Where does DXD sit in the dissertation?** (R5, R8, R2)

- The [NEEDS] item is load-bearing.
- The dissertation repo's NOW.md lists four live structures (A–D). R5 proposes a placement that gives Φ real
  work, consistent with the repo's spine that Φ is a tool for exploring the mediated triad:
  - Paper 2's irreducibility criterion becomes the triad test that P6 needs;
  - the DXD moves become design operations that Paper 3 classifies;
  - Hunt (2026b) already predicts that costless exit collapses the triad and that "a transparent triad remains a
    triad". Those are two predictions Φ can explore directly.
- Separately: the eye-tracking study tests staging and manner. It does not test the triad. Both papers should
  stop calling it "the model's first test" (R1, R2, R5, R6).

## Part B. Gaps in reasoning, ranked by how many reviewers raised them

Each item says what is wrong, where, and the fix the panel converged on. The number is the count of reviewers
who raised it independently.

**B1. The deciding sentence fails (5: R1, R2, R3, R5, R6).**

The sentence is "Reading research has no seat for the party who sets the timing; animation is defined by it"
(COURSE "Why Animation" ¶1; PAPER §3.3 ¶1). It fails on three counts:

- *The first half is false on the papers' own source.* Schotter et al. (2014) answer the 2014 speed-reading apps
  and call the reader's "control over the sequence and duration of word processing … the most important
  variable" (p. 1218). RSVP and scrolling-text research is a standing literature (Masson 1983; Kang & Muter
  1989; Rayner et al. 2016: leads, not carded).
- *The second half contradicts PAPER §7.3.* That section says the film's animator is "not a third party with
  interests".
- *The "neutral typographer" is a straw figure.* Choice architecture and nudging, which Roger's own introduction
  cites, are accounts of interested presentation in text and layout (R6, R8).

Fix: see D2. The [NEEDS] for the thesis is a decision, not a wording task.

**B2. The proposed study cannot test the thesis or the triad (7: R1, R2, R4, R5, R6, R8, R9).**

What is missing:
- No arm varies who controls the timing.
- No arm has an interested party, a label or a rule change.
- The study as designed does not let the earlier text leave the screen. So it cannot test the regression
  analogy, although PAPER §3.3 says the study "is built to test it".

The hypotheses fit rival accounts as well as this one:
- H1 and H2 also follow from clause wrap-up, from line-break segmentation, and from pause time (Spanjers et al.,
  lead).
- Schwan et al. (2000), carded and uncited, already compared cuts at breakpoints with cuts between them. It is
  the sharper rival for H2.

The manner arm has two problems:
- It confounds pace with exposure time.
- It bundles the typing indicator with the slower pace.

What the design has not yet specified:
- a defined "break" or "decision unit";
- a stream rate;
- an error prevalence;
- false alarms (needed for sensitivity);
- a calibration metric;
- an intervention measure for "action";
- a sample size (R2's computation: 63–393 per arm between subjects for d = 0.5–0.2).

The panel's combined fix:
- add a reader-paced arm at matched timing (R2, R3, R6);
- match the arbitrary arm on clause boundaries (R2);
- equate total exposure and split the manner arm (R1, R2, R6, R8, R9);
- counterbalance error position against break position (R2);
- add false alarms, set the prevalence, run within subjects with item counterbalancing, and fix two primary
  contrasts in advance (R2);
- give the study the triad later, or say it is a course-scale test of P5 only (R5).

**B3. H4 is tagged to P4c, but the study changes no rule (4: R1, R2, R5, R8).**

Relabel H4 as a staging-improves-calibration claim and add that proposition, or drop the tag.

**B4. The Table 2 / §6 support column leaves out evidence the library holds (5: R2, R4, R6, R8, R9).**

| Proposition | Drafts say | Library holds | Adopted rewrite |
|---|---|---|---|
| P3a | "untested" | Kazemitabaar et al. 2024: no outcome difference, higher felt control. He et al. 2025: user-involved planning lowered plan quality on tasks 3–6 | "Against, on quality; for, on felt control" |
| P4a | "contrast" | Riggs & Sarter 2016: hit rate 66% → 81% with attention guidance. Mumaw et al. 2001: mode cues unfixated in the first 10 s in 45–62% of cases, and "1 of the 32" false modes noticed. Perry 2022: null. Vallières 2016: a change log did not help. Wang & Yin 2023: told of the update, most did not register what changed | "Mixed" |
| P4b | "untested" | Riggs & Sarter: changes that coincide with a transient are missed more (for). Smith & Henderson 2008: edit blindness at cuts (against, for uncued changes at boundaries) | "Mixed", with the prediction stated for cued and uncued changes separately |
| P6 | "untested" | Wadi & Ma 2026 and Farmer & Harding 2026: evidence on the triad from the machine's side and in dyadic settings | Wadi & Ma as a premise; P6 still untested in people |

All rewrites keep each card's hand-check limits (for example, Mumaw: cite loci 19–20, not the Discussion's
30–60%).

**B5. The selection rule does not select (4: R3, R4, R5, R6).**

- It is applied to six of Lasseter's eleven principles.
- Pose-to-pose is a production method that does no work the viewer would otherwise do, so it fails the rule that
  selects it.
- Squash and stretch passes the rule that excludes it: Lasseter defines it as "defining the rigidity and mass of
  an object", which is perceptual work for the viewer.
- The line between manner and decision is drawn after the outcome is known (García García could be filed under
  row 1).
- The rule says nothing about *who holds* the technique, and at home staging is "integral to directing the eye"
  (Lasseter p. 38).

Fixes:
- put all eleven principles through both clauses of the rule, in a table written before consulting evidence;
- have outcome-blind coders classify each technique as decision or manner, before P5 is tested;
- add a clause on control (R3).

**B6. The three moves restate existing guidance without citing it (4: R4, R6, R8, R9).**

- *Perception:* source and "Sponsored" labels. Amershi G11 is carded; the ad-disclosure literature (Eisend et al.
  2020 meta-analysis) is carded.
- *Action:* plan preview and commit. Horvitz 1999 is carded at metadata depth; Buçinca et al. is a lead.
- *Cognition:* Amershi G14 and G18 are carded (G14, not G17: locus 23a). Mode annunciation: Björklund 2006 and
  Mumaw 2001 are carded; Sarter & Woods 1995 is a lead.

Fix: cite these, and state in one sentence per move what the model adds. The panel's answer: the timing of
change relative to decision boundaries, the placement rule over manner, and the triad.

**B7. The triad claims overreach (3: R4, R5, R6).**

- *"The triad here is this paper's construction" is falsified.* Wadi & Ma, locus 2, place the agent "between two
  different principals whose interests diverge". Pattabhiramaiah et al. call B2A2C "a triadic exchange
  structure". Paper 1 v38 reports Stark & Pais's owner, provider and user. All three are carded or Roger's own.
- *In the commuter case, the triad is asserted rather than shown:*
  - the retailer pays for placement, so it co-writes the rule;
  - the binding is ordinary agency;
  - by Hunt (2026b)'s exit criterion, a shopper with costless exit may be in a dyad.
- *Seats are counted three different ways.*

Fixes:
- claim recognition of the *competency* the structure demands, not the structure;
- add a low-exit case, such as a gig worker or a listed seller (R5, R6);
- add a four-party figure (R9).

**B8. The commuter case has three seams (3: R5, R6, R9).**

1. The scenario switches from "the agent advises and a website sells" to "the agent buys" in one "Suppose"
   sentence. That is drafted text; mark the switch.
2. The key's note "travels to the retailer", so "under thirty dollars, before nine" tells the seller the
   commuter's reservation price and urgency. Split private keys from shared notes, and make P3b say what the
   counterpart does with the intent it traces. In COURSE, Table 1 drops the note but Table 2 keeps P3b, so P3b
   has no move behind it (R1, R4, R9).
3. The case motivates goal formation, but no move addresses it. The Kim and Lee–Ariely cards make "formed, not
   reversed" a contestable reading (R6).

**B9. "Idempotent" names stability, and P2b rewards a stable wrong reading (4: R4, R5, R6, R9).**

- A regenerated reply is a new input, so the property is invariance, not idempotence.
- The move's own gloss misses a third case: a different offer with the same mark, which is sampling variability
  that no seat caused.
- Fix: define the competency over accuracy and stability, and pair P2b's agreement with P2a's accuracy. Whether
  to keep the coined name is Roger's call (R17 named the third competency; the first is his too).

**B10. The cue may cause the complacency it targets (2: R1, R2).**

- Parasuraman & Manzey: variable reliability "largely eliminated" complacency; uneventful use breeds "learned
  carelessness"; experience of failures beats being told (loci 4, 16, 26–27, 34).
- Kahneman & Klein make a moving rule a limit on skilled intuition, and a cue does not restore that.
- Fix: state this as a cost of the move, and add an arm that experiences the change against one that is told of
  it.

**B11. The rows are mapped onto course headings by assertion (2: R8, R6).**

- Table 1's "Perception | Action | Cognition" over "opaque | co-optive | triadic" is fitted to the syllabus.
- "Action" has no theory anywhere in COURSE.
- Fix (R8): rest each row on an HF construct the library already holds:
  - perception: change blindness (Riggs & Sarter) and source monitoring (Zindulka's own frame);
  - action: Norman's gulfs (`norman1986cognitive`, read first);
  - cognition: mode awareness (Mumaw, Björklund);
  - all three rows framed by Endsley's levels of situation awareness (`endsley2017from`).

## Part C. Gaps in research

The first group is already in the library: carded, hand-checked and cited in neither paper. Adding these costs no
new reading. Each line says what the source would change.

| Card | What it changes |
|---|---|
| `amershi2019guidelines` | G11/G14/G18; narrows the perception and cognition moves; a fair "principles" arm for P7 |
| `mumaw2001analysis`, `bjorklund2006mode` | Mode awareness: the cognition row's human factors lineage; contrast for P4a |
| `riggs2016development`, `perry2020investigating`, `perry2022impact`, `vallieres2016supporting`, `bowden2021detecting` | P4a/P4b support, mixed |
| `smith2008edit`, `schwan2000do` | Edit blindness (P4b; concealment reading of the cognition move); rival for H2 |
| `wang2023watch` | Told-of-update result; supports "show what changed" |
| `wadi2026whom` | The commuter's exact setting; rule drift across releases (β 0.975 → 5.243); the label reaches the agent |
| `eisend2020meta`, `wu2026ads`, `tang2025ads` | Sponsored-content disclosure evidence for P2a |
| `kazemitabaar2024improving`, `he2025plan`, `dissanayake2026looks` | P3a against; the closest analogue for the study (H3, H4) |
| `endsley2017from`, `klein2007flexecution`, `stanton2006distributed` | Situation awareness; goal emergence (DXD's "finish line"); distributed SA (triad) |
| `dogruel2021development`, `zarouali2021recommended`, `cotter2022practical` | Rival constructs: algorithmic literacy and awareness; evidence that cuts against "no better off" |
| `abdollahpouri2020multistakeholder`, `pattabhiramaiah2026agentic`, `lange2026unilateral`, `cameron2024social`, `hancock2020ai` | Triad prior art; per-item labels infeasible under global optimization |
| `bansal2019updates`, `solomon2025assessing` | A compatible update as the structural cognition move; the contrast-case cue |
| `jiang2026design`, `chevalier2016animations`, `harrison2011kineticons`, `ruddell2008from`, `century2022norman`, `tschang2010outsourcing` | Animation selected by task (nearest neighbour); the HCI definition of animation; squash and stretch in GUIs; limited animation; McLaren against the studio; the inverted power relation |
| `kim2026discoverllm`, `wheeler2026what` | Goal discovery (4/75 reversals); users ask for approval checkpoints (8.8%) |

The second group comes from outside the library. Reviewers found database records for these works, but none has
been read here, so each must be carded first. Grouped by the gap each would fill:

- *Display-paced and dynamic text:* RSVP (Masson 1983; Rayner et al. 2016); scrolling (Kang & Muter 1989;
  Harvey & Walker 2018); LLM token pacing (Zhu et al. 2026).
- *Kinetic typography:* Ford, Forlizzi & Ishizaki 1997; Lee et al. 2006; Lee & Park 2023.
- *Animation against static displays:* Tversky, Morrison & Bétrancourt 2002; Berney & Bétrancourt 2016.
- *Segmenting principle:* Spanjers et al. 2012.
- *Event segmentation in reading:* Zacks, Speer & Reynolds 2009. Roger already holds a copy in
  `~/phd1750-litreview/texts/`.
- *Change blindness:* Simons & Rensink 2005; Huff et al. 2012.
- *Human factors canon:* Sarter & Woods 1995; Lee & See 2004; Endsley 1995; Wickens 2002 (MRT, in TIES); SEEV;
  Vicente & Rasmussen 1992; Parasuraman, Sheridan & Wickens 2000.
- *Puppetry theory:* Kaplin 1999 (distance and ratio).
- *Economics of agency:* common agency (Bernheim & Whinston 1986); Inderst & Ottaviani 2012.
- *Algorithmic management:* Kellogg et al. 2020; Rahman 2021; Jarrahi & Sutherland's "algorithmic competencies",
  a name clash.
- *Dark patterns:* Mathur et al. 2019.
- *Mandated disclosure:* Ben-Shahar & Schneider 2014.
- *Robot anticipation:* Gielniak & Thomaz 2011, which may cut against the Takayama reading.

**Length check.** COURSE is near its 15-page ceiling: 3,737–3,820 body words, by R7's count and by CHANGES_v2
respectively. Every addition needs a matching cut (R8 §4.7 lists candidates). PAPER has about 2,100 words of
room under the 10,000-word cap.

## Part D. Errors in the drafted text, all checked

All of these are in Claude's `[DRAFTED]` text, so they can be fixed without touching Roger's sentences. Each was
checked against a source (`VERIFICATION.md`).

1. **May et al. (2003) and the "intermediate psychological account".** The argument is May & Barnard (1995), as
   reported by May et al. (2003, p. 332, locus 7). The drafts also drop the clause the paper fails: "in terms of
   their consequences for the viewers' mental processing". This affects the TIES relevance statement and §5.1
   (R6, R7). Whether algorithmacy is such an account is a [NEEDS] item.
2. **"persona, apology and anthropomorphic cues raised ratings".** Only Konopka & Wiesche's apology raised a
   rating. Gomez found no persona effect on any measure. Krämer found trust unchanged and intention to use lower
   (R6, R7).
3. **Lasseter's animator "left the in-betweens to others (p. 40)"** (COURSE). He "then draws the inbetweens", or
   leaves a timing chart for an assistant (R7, R9).
4. **"in-betweens drawn by assistants (Frank, 2019, p. 3)"** (PAPER §4). Frank says "in-betweeners" (R3).
5. **"breaks imposed elsewhere can hurt (Zacks & Tversky, 2003…)"** (COURSE). That result is Boltz (1992). Zacks
   & Tversky marked boundaries that "may have conflicted" (p. 279) (R2).
6. **"as texts and as films (p. 282)"** reports schema effects from Brewer & Dupree and from Lichtenstein &
   Brewer, not segmentation results (R2).
7. **"grow confident without growing accurate (Parasuraman & Manzey, 2010)"** (COURSE). They report no measure
   of confidence (R1).
8. **"both arise … under multiple-task load"** (COURSE). In Parasuraman & Manzey, load conditions complacency
   only. Bias is "some but not all forms" (loci 1, 2, 35) (R1, R8).
9. **"Following Poornikoo and Øvergård"** (COURSE). They rank direction-only prediction as level 2 of 4; they do
   not recommend it (R1, R6).
10. **"move ratings without moving behavior (Bhat, 2025; Tan et al., 2026)"**. Bhat measured ratings only (R6).
    Tan held the stream at 25 tokens per second, so its effect is about a wait (R6).
11. **"not on the character's manner"** (COURSE Model ¶1) contradicts "stated over manner, not over character"
    (R8). Use PAPER's "the system's manner".
12. **"The change must come before, or after, the move" filed under anticipation** (Table 1). It is §2.10,
    secondary action (R3, R6). The same passage's "staged to be obvious, though secondary" supports the cue.
13. **"Many hands … not a third party with interests"** (PAPER §7.3; COURSE). Frank documents conflicting
    interests among the hands (the 1937 doubled quota and slowdown; strikes). Keep the break on *binding* (R3).
14. **Hoerl's "properties of the sequence"**. The card says the second half is not his; mark it as the paper's
    analogy (R3).
15. **"Squash and stretch … fail the rule"** (PAPER §5.1). On Lasseter's own definition it passes (R3).
16. **"I found no study of a display that scrolls or reveals on its own clock"**. Falsified by RSVP and scrolling
    research. Narrow it to accumulating text with earlier text kept on screen, after a search (R2, R3, R4).
17. **Hunt (2026b) quoted selectively, and "each move passes the test" asserted.** See D3 (R5, R6, R7).
18. **PAPER §1.1 says quotations were checked "by me"**. Roger has not yet checked them (R7). Also, "read in full
    where a copy could be obtained" overstates the depth of the animation-theory core, which is held at metadata
    depth (R3).
19. **Park & Lee.** The hand-check's topic caveat appears only in the Notes, not in the text. "Streamed chatbot
    text changes how people look at it" over-generalizes: the top-descending type was not reported to differ
    from static text (R2).
20. **Cho & Lim's stimuli were static screens**, and the trust null is not equivalence (R2).
21. **PAPER's abstract calls algorithmacy "a competency"**. Elsewhere, and in the source, it is a sensibility
    made up of three competencies (R7).
22. **Farmer & Harding is cited without its Study 3 exception** (R6).

## Part E. Mechanics (R7, R8)

- *APA:*
  - three-author works take "et al." from the first citation;
  - use initials for the two first-author Starks;
  - Hunt 2026b–d should be re-lettered a–c;
  - "as cited in", not "as transcribed in";
  - APA 7 table labels;
  - Joubert-Laurencin's book editor;
  - italic statistics;
  - the serial comma in COURSE.
- *Spelling in COURSE:* "behaviour", "labeller" and "labelled" → American.
- *Proposal quotation:* "something rather than segmentation" needs [sic] or "[other]". Roger's own outline already
  marks it "probably 'other than'".
- *TIES anonymity:* "my course proposal" and "an earlier proposal of mine" de-anonymize the author. The AI
  statement lacks the reason for use that Taylor & Francis require.
- *Consistency between the two papers:*
  - Table 1 row 2 differs between COURSE and PAPER;
  - P6's fail condition differs;
  - P2a's wording differs;
  - the Cho & Lim trust strength differs.

  One model should have one table.
- *Counts:* COURSE body is 3,737 words (R7), 3,795 (R6) or 3,820 (CHANGES_v2); the difference is the markers.
  PAPER totals 7,864 (R7) or 7,898 (CHANGES_v2) including references.
- *Before submission, strip:* the HTML comment, the `[DRAFTED]` markers, the `[Note n]` call-outs and the Notes
  for the Author.

## Part F. Adjudications

These are the points where reviewers disagreed or went beyond the evidence, and how I settled each.

- **R4 on Wang & Yin.** R4 says the study shows "an announced change is often missed". The card shows something
  narrower: participants were told the model was updated, and about 7 in 10 had not learned the old patterns and
  reported no reliably different amount of change. Adopted as support for "show what changed", not for "the
  announcement is missed".
- **How much human factors theory to add to COURSE.** R8 lists twelve theories, but COURSE is near its page
  ceiling. Adopt the three already carded, which need no new reading and carry a row each: mode awareness,
  situation awareness and change detection. Add Norman's gulfs only after the chapter is read. Name signal
  detection theory in one sentence (Pak's A′ and B″ are already in the card). The rest goes to PAPER, which has
  room, or to future work.
- **R2 (display-paced text) against R3 (choose an animation sense, use limited animation).** Not in conflict. R2
  supplies the perceptual claim and R3 the craft vocabulary for it. See D2.
- **R5 on Φ.** R5 proposes using Paper 2's irreducibility criterion as the triad test. That is consistent with the
  repo spine (Φ as a tool for exploring the mediated triad) and does not demote it. Adopted as an option under
  D5.
- **R9's proposed screen values** ("Umbrella, $24…") are R9's illustration, not data. Not adopted. The storyboard
  is Roger's to draw.
- **Prose rewrites.** Every reviewer offered replacement sentences. Under Roger's rules they are suggestions for
  [DRAFTED] text only. Claude-written sentences score as machine-made even after editing (Pangram, 29 Sep), so
  the sentences that carry the argument (thesis, §3.3, D3) should be Roger's own. The reviewers' factual
  corrections in Part D can be applied as targeted, marked edits.

## Part G. Order of work before 15 December

1. Roger: **D1** (ask Professor Ericson) and **D2** (the thesis sentence). Everything else depends on them.
2. Claude, on Roger's go-ahead: apply Part D's factual corrections to the drafted text as marked edits in both
   files. No change to Roger's sentences.
3. Roger: **D3** and **D4**. Then Claude revises the cognition row, Table 1 (one version in both papers), and the
   Table 2 support column from Part B4.
4. Claude: card the outside leads that the chosen thesis needs. Probably RSVP and dynamic text (Rayner et al.
   2016; Kang & Muter 1989), Tversky et al. 2002, Zacks et al. 2009, Sarter & Woods 1995 and Lee & See 2004. Same
   pipeline: S5 writer, S6 verifier, S7 hand-check.
5. Redesign the study (B2) in COURSE's Research Agenda section, within the page budget.
6. Run `auditing-citations` on both drafts; then Roger's read-aloud.

## Closing

**The biggest genuine strength,** in the panel's words: the placement rule, put the craft on the decision, not on
the character. No reviewer found it in the precedents (Pinhanez, Wu & Masson, Kurian, Cavez et al., Chang &
Ungar), and it answers the strongest critics in the anchor literature (L. Stark; Maeda & L. Stark). Second, the
papers argue against themselves in public: "What cuts against the model", fail conditions on every proposition,
and Pak et al. reported against P5a.

**What only Roger can supply:**
- which sense of "animation" the thesis asserts, in his own sentence (D2);
- whether a change cue is one of the "change alerts" his September post ruled out (D3);
- which paper Professor Ericson is grading (D1);
- a case he has seen himself, of a platform's rule changing before anyone announced it, and of a deployed
  stream timed for impression rather than by latency (R1, R3);
- the commuter's screen, drawn (R9).
