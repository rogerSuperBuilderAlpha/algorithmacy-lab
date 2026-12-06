# Lead verification of reviewer claims (Claude, Opus 5.5, main session)

Each factual or citation claim a reviewer makes is checked here against the card or text layer before it enters
SYNTHESIS.md. "Holds" = found as stated; "corrected" = found but stated wrongly; "fails" = not found.

## R9 (practitioner reader)

| Claim | Check | Result |
|---|---|---|
| Amershi G14 "Update and adapt cautiously…", G18 "Notify users about changes…" | `amershi2019guidelines` loci 23a, 23b (Table 1, p. 3) | holds; card's p4 note names G14 (R9's "G17" worry: line 48 says G14, so no conflict found in the hand-check line I read) |
| Mumaw: 30–60% fail to verify; "1 of the 32"; fixate but miss implications | `mumaw2001analysis` loci 25, 30, 31 (p. 6); card notes 30–60% is narrower than the data (29–62%) | holds, with the card's caveat |
| Wadi: 50.2 vs 29.2 pt penalty; Gemini Flash β 0.975, 1.124, 5.243 | `wadi2026whom` loci 6, 8 | holds |
| Riggs: 66% → 81% hit rate with attention guidance | `riggs2016development` locus 8 | holds |
| Eisend: r = .255 (k 50), .257 (k 63), −.132 | `eisend2020meta` Table rows | holds (k is the effect-size count; corrected r) |
| Wheeler: 8.8% keep-approval code | `wheeler2026what` locus 9 | holds |
| Kim: 4/75 (5.3%) genuine reversals | `kim2026discoverllm` locus 12 | holds |
| COURSE says Lasseter's animator "left the in-betweens to others (p. 40)"; Lasseter says he "then draws the inbetweens", or an assistant does | COURSE_v2 l. 88; lasseter readorder l. 597, 603 | holds: COURSE error in drafted text |
| Lasseter "also be staged to be obvious, though secondary" | lasseter readorder l. 758 | holds |
| COURSE "behaviour" (British) | COURSE_v2 l. 80 | holds |
| COURSE Table 1 lacks the travelling note but Table 2 keeps P3b | COURSE_v2 l. 98, 133 | holds |

## R4 (HCI/LLM, novelty)

Card-based claims checked; outside works (Consensus/Crossref records, abstract only) are carried into the synthesis
labelled as R4 labelled them, not as read.

| Claim | Check | Result |
|---|---|---|
| He et al. 2025: user-involved planning lowered plan quality on four of six tasks | `he2025plan` (H2 not supported; lower on tasks 3–6) | holds |
| Wadi & Ma: agent "between two different principals whose interests diverge" (citing Hagiu & Jullien 2011) | `wadi2026whom` locus 2 | holds; undercuts "the triad here is this paper's construction" |
| Pattabhiramaiah et al.: triadic B2A2C (firm, customer, agent) | `pattabhiramaiah2026agentic` loci 1, 5 | holds; card says contrast on whether the third party has interests |
| Jiang et al. 2026 select animation techniques by viewer task | `jiang2026design` (task taxonomy with capacity limits) | holds |
| Wang & Yin 2023: an announced update is often missed | `wang2023watch` loci 2, 5, 9, 11 | narrowed: participants were told the model was updated; about 7 in 10 had not learned the old patterns and reported no reliably different change. Supports "show what changed", not "announcement missed" |
| `dissanayake2026looks`, `bjorklund2006mode`, `mumaw2001analysis` carded and uncited | ls cards; grep drafts | holds (cards exist; not cited) |

## R8 (course grader)

| Claim | Check | Result |
|---|---|---|
| COURSE overstates P&M: "both arise … under multiple-task load" | `parasuraman2010complacency` loci 1 (complacency only, load), 2 (bias, no load), 35 ("some but not all forms") | holds: drafted sentence overstates |
| P&M: bias "cannot be prevented by training or explicit instructions to verify" | locus 24, p. 397; card notes the review itself reports training with failure experience helps | holds, with the card's caveat (cite hedged) |
| P&M call for a normative model of "optimal attention allocation" | locus 33, p. 405 | holds |
| Pak: A′ 0.79 vs 0.80; trust 6.03 vs 5.69 n.s.; false alarms 0.25 → 0.20; B″ more conservative | `pak2024polite` | holds; so Pak cuts against P5a's ratings/reliance half too |
| Mumaw: unfixated in first 10 s M 53%, AE 45%, AU 62% | loci 19, 20 | holds |
| Klein 2007: "revise and even replace the goals"; "assumes well-defined search spaces and goals"; "only realized after solutions were presented" | `klein2007flexecution` loci 2, 6, 12 (pp. 79–81) | holds; essay, no data |
| Endsley 2017 "automation conundrum" | `endsley2017from` | holds |
| COURSE l. 86 "not on the character's manner" vs l. 105 "stated over manner, not over character" | COURSE_v2 | holds: internal contradiction in drafted text |
| COURSE l. 46 "the eye-tracking study proposed for this course"; `../phd1750_ericson/proposal.md` is "Algorithmacy as a Human Factors Problem: Re-coding Digitally Induced Altered States"; README: "the final paper is the IJHCS article" | files read | holds: submission-level risk (was Note 13) |
| Proposal quotation "something rather than segmentation" | COURSE_v2 l. 150 | holds: needs [sic] or [other] |

## R7 (copyedit and citations)

| Claim | Check | Result |
|---|---|---|
| The "intermediate psychological account" argument is May & Barnard (1995), reported by May, Dean & Barnard (2003, p. 332) | `may2003using` locus 7 | holds: cite as May & Barnard (1995), as cited in May et al. (2003), or say "May et al. (2003) restate" |
| "persona, apology and anthropomorphic cues raised ratings but not reliance" over-generalises | `gomez2024how` (no persona effect on confidence, WoA, accuracy, quality, trust, satisfaction); `kramer2025my` (negative effect on use intention, no trust gain); `konopka2026explainability` (apology trust 4.75 vs 3.62 no repair; continuance 62.8% vs 57.1%) | holds: only Konopka's apology raised ratings |
| Hunt (2026b) lists "issuing change alerts" among moves DXD must abandon | `decision_experience_design/published/2026-09-30_decision-experience-design.md` l. 142 | holds, verbatim: "Disclosing model weights, visualizing post-hoc feature saliency, drafting explanatory text, and issuing change alerts address legibility without shifting structural dynamics." PAPER's "each move passes the test" is false for the cognition move and doubtful for the perception move |
| Lasseter p. 40 | see R9 | holds |

## R5 (org theory, algorithmacy)

| Claim | Check | Result |
|---|---|---|
| Hunt (2026b): costless exit collapses the triad into a dyad | same file l. 146 | holds, verbatim |
| Paper 2 defines algorithmacy as coordinating "with a human counterpart through an opaque, adaptive intermediary…"; facets admitted only as responses to withheld conditions | `pyphi-experiments/dissertation/current/paper2/PAPER.md` ll. 418, 422, 455 | holds (names and derivation differ from DXD v2) |
| Wadi & Ma "two different principals" | see R4 | holds |

## R1 (human factors)

| Claim | Check | Result |
|---|---|---|
| COURSE credits "grow confident without growing accurate" to P&M, who report no confidence measure | COURSE l. 46; `parasuraman2010complacency` has no confidence result in its findings | holds: misattribution in drafted text |
| P&M: variable reliability "largely eliminated" complacency; "learned carelessness"; failure experience lowers it | loci 4, 16, 26–27, 34 | holds |
| Poornikoo & Øvergård rank direction-only predictions level 2 of 4; "Following" misreads | `poornikoo2023model` (C2 four levels, p. 422) and COURSE l. 117 | holds: say "At level 2 of Poornikoo and Øvergård's (2024) four levels" |
| Bo et al.: only the static verify disclaimer raised appropriate reliance, on one task | `bo2025to` hand-check | holds: cuts against P4a's "prompts did not help" framing and is cited selectively |

## R2 (perception and cognition)

| Claim | Check | Result |
|---|---|---|
| "breaks imposed elsewhere can hurt" is Boltz (1992), not Zacks & Tversky (2003); Z&T marked boundaries that "may have conflicted" | `zacks2007event.ro.txt` ll. 620–624, 684 (p. 279) | holds: COURSE misattributes |
| "as texts and as films" (p. 282) reports schema effects from Brewer & Dupree / Lichtenstein & Brewer, not segmentation | ro.txt l. 953 | holds: describe the effects correctly |
| EST predicts an orienting response testable "with measures of eye behaviors (eye movements, blinks, and pupil diameter)" (p. 289) | ro.txt l. 1779 | holds: unused warrant for H1 |
| Schotter et al. answer the 2014 speed-reading apps (a commercial pacer) | `schotter2014dont` ¶1 | holds: undercuts "reading research has no seat for the party who sets the timing". (Hand-check bars citing Schotter *for* RSVP effects; R2 uses it only for the framing, which the card supports) |
| Park & Lee: top-descending Type 1 not reported to differ from Type 4 | `park2024effect` post-hoc bullets (only a2/a3, b3 differ from c4) | holds |
| Outside works (Kang & Muter 1989; Harvey & Walker 2018; Zhu et al. 2026; Spanjers et al. 2012; Huff et al. 2012; Tsoukala 2025; Zacks, Speer & Reynolds 2009) | R2's Consensus/Crossref/abstract reads | carried as R2 labelled them; not carded; none may enter a draft until carded |

## R6 (hostile Reviewer 2)

| Claim | Check | Result |
|---|---|---|
| Schotter et al. call reader "control over the sequence and duration of word processing" "the most important variable" (p. 1218) | `schotter2014dont.ro.txt` (1 hit); card ¶1 | holds: refutes "reading research has no seat for the party who sets the timing" |
| "The change must come before, or after, the move" is Lasseter §2.10 secondary action, not anticipation | `lasseter1987principles` locus 17 (§2.10, p. 42) | holds: Table 1's cognition "craft at home" joins two principles |
| Tan et al. held the stream at 25 tokens/s in all conditions; latency = time to first token | `tan2026impact` §3.1.2, p. 4 | holds: Tan is about a wait, not the reply's pace/order/staging |
| Bhat measured ratings only | `bhat2025dynamic` (no behavioural measure in card) | holds: "move ratings without moving behavior (Bhat…)" claims a behavioural null Bhat did not test |
| Kazemitabaar et al. 2024: no outcome difference, higher felt control | `kazemitabaar2024improving` p3 bullet (against P3) | holds: P3a is not "untested" |
| Hunt (2026b) third proposition: "bounding beats explaining … than … dispatching passive change notifications" | published file l. 164 | holds |
| Amershi: "Limit disruptive changes" is G14 | locus 23a | holds (so cite G14, G18) |
| Chevalier: frame sequence "determined either by the designer or the user" | card exists; locus not re-read | not re-checked; carried as R6's |

## Panel convergence (for SYNTHESIS)

Raised by 3+ reviewers independently: "no seat for the pacer" fails (R1, R2, R4, R5, R6); study cannot test thesis/triad (R1, R2, R4, R5, R6, R8, R9); H4–P4c mismatch (R1, R2, R5, R8); cognition move vs Hunt 2026b change alerts (R5, R6, R7); cognition move vs its own competency (R1, R5, R6); support column omits library evidence (R2, R4, R6, R8, R9); Amershi G14/G18 uncited (R4, R6, R9); mode awareness missing (R1, R4, R8, R9); P3b/travelling note mismatch in COURSE (R1, R4, R9); key's note leaks intent (R5, R9); "idempotent" misnames stability, P2b rewards stable wrong reading (R4, R5, R6, R9); triad "this paper's construction" dies (R4, R5); persona/apology over-generalised (R6, R7); May & Barnard 1995 misattribution (R6, R7); manner arm confound (R1, R2, R6, R8, R9).

## R3 (animation studies)

| Claim | Check | Result |
|---|---|---|
| Frank p. 3: in-betweens drawn by "in-betweeners"; "assistant animators" aided the head animator with extremes | `frank2019frame` locus 4 | holds: PAPER §4 "drawn by assistants" is wrong |
| Frank documents conflicting interests among the hands (1937 Fleischer doubled quota, slowdown; strikes) | card ll. 34, 40 | holds: PAPER §7.3 "not a third party with interests" overstates Frank; the defensible break is binding |
| Lasseter defines squash and stretch as "Defining the rigidity and mass of an object…" | readorder l. 123 | holds: the exclusion in PAPER §5.1 needs another ground |
| Silvio attribution conflict (Stark 2024: 2019 p. 52; Maeda & Stark 2025: 2010) | `maeda2025anthropomorphism` l. 93, Caution l. 116 | holds: affects Roger's intro sentence (flag only) |
| Tschang & Goldstein: key-setter is the client with "almost complete authority" | `tschang2010outsourcing` l. 42 | holds: action row inverts the craft's power relation |
| Hoerl card: "the sequence does" half is not Hoerl's | `hoerl2015seeing` Caution l. 161–163 | holds: mark PAPER §7.3 sentence as the paper's analogy |
| "Change before or after the move" is §2.10 secondary action | see R6 | holds |
