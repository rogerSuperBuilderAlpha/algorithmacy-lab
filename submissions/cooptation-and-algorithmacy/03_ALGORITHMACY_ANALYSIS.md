# Stage 3 Algorithmacy Analysis: cooptation and algorithmacy

INFERENCE: This is Stage 3, Algorithmacy Theorist, for the project cooptation and algorithmacy. The mode is essay, a flagship full Substack paper, and the effort is full. It was written on Saturday, December 26, 2026 (ET).

SOURCE: The inputs are `00_BRIEF.md`, `01_DECONSTRUCTION.md`, `HANDOFF_01.md`, `02_RESEARCH_SYNTHESIS.md`, `HANDOFF_02.md`, `/workspace/pca-four-modes-talk/PCA_Four_Modes_Talk.md`, and section 4.4 of `/workspace/academia-research-pipeline/ARCHITECTURE.md`.

LAB: Lab files were read through the GitHub connector, without cloning, at commit `cca0dd17c0af2223d82441377d66121b31845113`. No file under `dissertation/` was listed, opened, or read.

INFERENCE: Label key. QUOTE is verbatim text with a pin. SOURCE is a paraphrase of a local input or of an external source as Stage 2 recorded it. LAB is a repository path with a line pin. INFERENCE is this stage's reading. PROPOSAL is a suggestion for Roger or for Stage 4. UNVERIFIED marks what was not confirmed.

INFERENCE: Pin key. L numbers are lines in the PCA talk. B numbers are lines in `00_BRIEF.md`. Lab pins give the repo path and the line at the commit above. S numbers are Stage 2 external sources. Stage 2 checked film dialogue against the screenplay and an unofficial transcript, and it did not view the film.

## 1. Definitions used

SOURCE: These are Roger's December 19, 2026 formulations, quoted from the standing rules of this stage.

1. QUOTE: "Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory."
2. QUOTE: "Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text."
3. QUOTE: "Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform."
4. QUOTE: "The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative."
5. QUOTE: "Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory."
6. QUOTE: "Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation."
7. QUOTE: "Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem."

QUOTE, Roger's instruction in `00_BRIEF.md`: "Cooptation is a very interesting type since it’s a combination of threat, blackmail inspiration and reason."

QUOTE, the same instruction: "Algorithmacy is navaigating cooptive, opaque, triadic environments".

INFERENCE: Roger's list names threat, blackmail, inspiration, and reason. It leaves bribery implicit. Blackmail sits where bribery would sit, so Part II treats blackmail as the join of a threat and a sale, and it names bribery as the sale's upside.

INFERENCE: The December 19 definition makes cooptive one of three legs of algorithmacy, beside opaque and irreducible. The essay develops the cooptive leg. It does not reduce algorithmacy to cooptation.

## 2. Lab grounding

### 2.1 Commit and scope

LAB: The brief pins `contrib` at `cca0dd17c0af2223d82441377d66121b31845113`. The live `contrib` head at this reading is still `f3dc35a06f63029079c8ac039744085c022397e7`, the merge of PR #1897, committed December 26, 2026, 14:20:59 UTC, which is 9:20 AM ET. A compare shows 26 commits and 66 changed files ahead of the pin. None of the cooptation holdings cited below is among those files.

LAB: `llms.txt` L51 to L53 at the pin: QUOTE "results are in-silico" and QUOTE "a validation gap separates the two". L54 to L55: QUOTE "Φ measures causal irreducibility" and QUOTE "No claim that platforms are conscious."

LAB: `CLAUDE.md` L53 to L73 states the dissertation spine. It asks for an affirmative case for algorithmacy and for Φ as a tool, and for modesty about what is proven. L70: QUOTE "no worker is measured".

INFERENCE: Every computational result below is evidence about small Boolean models. It illustrates a structural point. It does not measure a platform, a worker, or a moral wrong. Φ is used only for causal irreducibility.

### 2.2 Phase diagram, exact values

LAB: `foundations/asymmetric_cooption_phase_diagram/results/summary.json` records study `wave92_asymmetric_cooption_phase_diagram` (L2), pyphi_sha `929093f0d152741ae2c10ad6af809eaf34753a51` (L3), formalism `IIT_4_0_2026` (L4), eps 0.05 (L5), and 50 rows. `max_mirror_symmetry_error` is 0.0.

LAB: `foundations/asymmetric_cooption_phase_diagram/FINDINGS.md` L11 to L13 names the corners. (1, 0) is a QUOTE "Worker-captured algorithm". (0, 1) is an QUOTE "Employer-captured algorithm". L13 calls (1, 1) the QUOTE "Canonical reciprocal algorithmacy mediator".

INFERENCE: In this study, cooption means that one party's feedback captures the mediator. That is a structural sense. It is not Selznick's absorption, not Stark's enrollment, and not a moral sense. The essay may use the study as an illustration of asymmetry. It may not treat the study as evidence that platforms coopt in Selznick's or Stark's sense.

LAB: Unilateral feedback. All 16 rows in which exactly one of alpha_W and alpha_C is zero have macro_triad_WSC_mass 0 and E_pi_phi_s_micro 0. Both (0, 0) rows also have triad mass 0 (AND L38, XOR L806). This confirms Stage 2's check of L19.

LAB: Bilateral feedback is necessary and not sufficient. Of the 32 rows with both weights above zero, 11 still have macro_triad_WSC_mass 0. They are AND (0.25, 0.25), AND (0.25, 0.5), AND (0.5, 0.25), AND (0.5, 0.5), AND (0.75, 0.75), XOR (0.25, 0.25), XOR (0.25, 0.5), XOR (0.25, 0.75), XOR (0.5, 0.25), XOR (0.5, 0.5), and XOR (0.75, 0.25).

| Cell | Quantity | summary.json value | Line | FINDINGS.md says |
|---|---|---|---|---|
| XOR (0.50, 0.75) | macro_triad_WSC_mass | 0.708878 | L1200 | L41 gives 75.6 percent as M(WSC) |
| XOR (0.50, 0.75) | pi_TM | 0.756378 | L1190 | 75.6 percent matches this, all macro mass |
| XOR (0.75, 0.75) | macro_triad_WSC_mass | 0.2003 | L1354 | L32 table gives 0.0 percent |
| XOR (0.75, 1.00) | macro_triad_WSC_mass | 0.358628 | L1384 | L34 table gives 30.8 percent |
| AND (0.75, 1.00) | macro_triad_WSC_mass | 0.852918 | L624 | L28 gives 85.3 percent, a match |
| AND (1, 1) | macro_triad_WSC_mass | 0.16375 | L777 | L29 gives 16.4 percent, a match |
| XOR (0.50, 1.00) | macro_triad_WSC_mass | 1.0 | L1229 | L33 gives 100.0 percent, a match |
| XOR (1, 1) | macro_triad_WSC_mass | 0.905 | L1532 | L35 gives 90.5 percent, a match |
| AND (0.25, 0.50) | macro_dyad_SC_mass | 0.854921 | L249 | inside the L41 range |
| AND (0.25, 0.75) | macro_dyad_SC_mass | 0.51572 | L280 | L41 gives captured dyad mass of 81 to 97 percent |
| AND (0.25, 1.00) | macro_dyad_SC_mass | 0.524203 | L311 | same L41 range |
| AND (0.50, 0.75) | macro_dyad_SC_mass | 0.553155 | L437 | same L41 range |
| AND (0.50, 1.00) | macro_dyad_SC_mass | 0.55375 | L468 | same L41 range |

LAB: The AND captured dyad mass across those five cells runs from 0.51572 to 0.854921. Their pi_TM values run from 0.812222 to 0.97199. FINDINGS.md L41's range of 81 to 97 percent matches the all macro mass, not the captured dyad mass. Triad mass in those cells reaches 0.401875 at AND (0.25, 1.00), L309.

LAB: FINDINGS.md L42 reports that the actual causation share shifts smoothly by up to plus or minus 16.5 percentage points, while complex topology changes sharply. This stage did not recompute that gradient. The corner shares it cites, 33.5 percent and 17.1 percent, match the rounded actual_C_pct and actual_W_pct values in the unilateral rows.

INFERENCE: Four FINDINGS.md figures disagree with summary.json: the XOR (0.50, 0.75) M(WSC) figure, the AND captured dyad range, the XOR (0.75, 0.75) table cell, and the XOR (0.75, 1.00) table cell. The essay should quote summary.json. No repository change was made.

INFERENCE: A null for the moral argument. The phase diagram contains no threat, bribe, reason, aspiration, consent, or baseline. It cannot show that cooptation is a compound of the four modes, and it cannot show that cooptation is wrong. Its use is limited to one structural observation: when the mediator takes feedback from only one party, the model forms a dyad that excludes the other party, and a triadic complex appears only in some cells where both parties feed back.

### 2.3 Cooptation holdings

LAB: `submissions/lima_pdw/literature/cards/selznick1949.md` L10 records Selznick's definition at p. 13. L18 notes that the informal variant confers no seat, and that a contrast built only on the formal branch simplifies a distinction Selznick treats as load bearing.

LAB: `submissions/algorithmacy_scaffolding/literature/library/selznick1949.md` L11 ties the formally coopted party to participation while the locus of significant decision stays with the initiator. L13 speaks of a migration from Selznick to Stark. L17 says the term migrated and asks the lineage claim to mark the shift.

SOURCE, Stage 2 section 7.1, from the book: formal cooptation, pp. 13 to 14, is public and orderly and keeps significant decision with the initiating group. It shares QUOTE "the responsibility for power rather than power itself" (p. 14). Informal cooptation, pp. 14 to 15, answers QUOTE "specific centers of power" that receive QUOTE "a share in the determination of policy". On p. 13 Selznick adds that coercion QUOTE "is not effective as an enduring instrument."

INFERENCE: Stage 2's correction stands. Platforms resemble the informal type mainly in being unavowed. They resemble the formal type in sharing responsibility without sharing power. The platform case should be built on the formal type, with the unavowed quality noted as the one feature it shares with the informal type. The scaffolding card's migration language should be softened, because none of the three Stark papers cites Selznick (Stage 2, L09).

LAB: `submissions/algorithmacy_ot/open_questions/records/stark2024.md` L38 records QUOTE "on platforms they are coopted (Stark & Pais, 2020)" at p. 5, marked as borrowed from Stark and Pais. L39 records the Möbius topology, QUOTE "topologically without inside or outside (Watkins & Stark, 2018)", at p. 5. L122 records QUOTE "The platform operator leverages rather than delegates." at p. 14. L159 offers a reader's note: QUOTE "algorithmacy takes the co-opted person's side." The file names reader_model claude at L15.

LAB: `submissions/algorithmacy_ot/manuscript/process/2026-10-07_stark_reread.md` L97 to L102 records that QUOTE "coordinative co-optation" is not in Stark and Vanden Broeck (2024), and L102 proposes that Roger introduce the phrase as his own. L110 records that ride hail is not an example in that article. L3 marks the reread as Claude's agent read.

SOURCE, Stage 2 section 7.2: Note 7 is on p. 17. Stark and Pais (2020) is the year to use. Watkins and Stark (2018) named the Möbius form. Stark and Pais say the Möbius form QUOTE "adds a fourth" beside make, buy, and cooperate (p. 51). They write QUOTE "Accountings are plentiful, but no one is accountable." (p. 61). Watkins and Stark record resistance by coopted users (pp. 75 to 76).

LAB: `submissions/coordinative_sovereignty/research/research_database.md` L23 marks H5 contested, with the ruling REFRAME: QUOTE "not a new *logic*". The hypothesis itself says platform cooptation is a distinct fourth coordination mechanism.

LAB: `submissions/phd1750_spaces_in_stream/algorithmacy/algorithmacy-and-the-co-optation-a81.html`, tag stripped text. Text line 19: QUOTE "Constitutive: The mechanism of this new competency is Co-optation." Text line 29: QUOTE "Algorithmacy is the competency of navigating triadic coordination." Text line 95: QUOTE "Co-optation produces capacity and capture simultaneously." Text line 28 uses Ong (1982).

INFERENCE: The February 2026 talk predates the December 19 definitions. Those definitions make cooptive one leg of three, and they set Ong aside for the numeracy model. The essay may keep the talk's claim that cooptation produces capacity and capture together, as Roger's earlier thesis. It should not adopt the talk's constitutive wording or its Ong framing without Roger's decision.

LAB: `org_frontier/essays/literacy_or_algorithmacy.md` L162 to L164 defines algorithmacy as QUOTE "the integrated competence" through which a worker coordinates with another human through an algorithmic third party that interprets both sides and commits determinations neither side controls. L166 to L176 name three parts: inferential, translational, and temporal.

LAB: `org_frontier/essays/studying_algorithmacy.md` L4 to L6 contrasts literacy, as reading an interface, a contract, a ranking, or a feed, with algorithmacy, as coordinating through a system that interprets both sides.

LAB: `org_frontier/essays/committed_determination_synthesis.md` L150 to L158 says algorithmacy is verdict identical to directive algorithmic management, and that no case has been found that is algorithmacy and not directive algorithmic management. L156 to L157 name that missing case as the work that would defend the construct's marginal value.

### 2.4 AI drafted conference memos

LAB: The ILPC files are marked as drafted by Claude on October 26, 2026. `submissions/ilpc2027_cooptation_control/README.md` L3: QUOTE "The angle is a proposal for the author to rule on." L5 records the abstract as submitted on October 26, 2026. `ARGUMENT.md` L3: QUOTE "For the author's ruling."

LAB: `submissions/ilpc2027_cooptation_control/ABSTRACT.md` L8 says platform cooptation QUOTE "projects evaluative authority over people who never chose the platform and have no seat in it." `FLAGS.md` L10 says QUOTE "never chose the platform" is the author's claim, and that Stark and Vanden Broeck's word is "folded into". ABSTRACT L12 says a worker's standing depends on QUOTE "making intent legible through it".

LAB: The SASE files are marked as drafted by Claude on October 26, 2026, with a revision on October 27. `submissions/sase2027_platform_cooptation/README.md` L3: QUOTE "The angle and route are proposals for the author to rule on." L5: QUOTE "Nothing has been submitted." `ABSTRACT.md` L10: QUOTE "Platform co-optation is not a new logic of coordination." L16 says skilled adaptation can make the mediator's authority less visible. L20 says regulation aimed at transparency alone will miss the problem, because a published rule does not give a seat, a shared forum, or a portable record.

INFERENCE: Both conference arms are AI drafted and await Roger's ruling. Their later status is UNVERIFIED. Their claims are proposals, not Roger's settled positions. The essay may use them as candidate formulations and must say so.

INFERENCE: The ILPC phrase about making intent legible is a proposal about autonomy. It is not a definition of algorithmacy. Algorithmacy is not legibility. The December 19 competencies are intent specification and idempotent interpretation, and the analytic stance is governance tracking.

### 2.5 Tensions and nulls

1. LAB: H5 REFRAME, `research_database.md` L23, says cooptation is not a new logic. SOURCE: Stark and Pais (2020, p. 51) say the Möbius form adds a fourth. SOURCE: Roger's instruction treats cooptation as the coordination structure of platforms, which the brief's typo renders as "coronation structure". INFERENCE: This is an open author sign off point. Section 4.3 offers a reconciliation and does not decide it.
2. LAB: The phase diagram's cooption is mediator capture. INFERENCE: Merging it with moral or organizational cooptation would overclaim.
3. LAB: FINDINGS.md mislabels four figures, listed in section 2.2.
4. LAB: `committed_determination_synthesis.md` L150 to L158 leaves L25 open. INFERENCE: The cooptive leg is the candidate place where algorithmacy could differ from directive algorithmic management, and no case yet shows that difference.
5. LAB: The February 2026 talk calls cooptation constitutive and uses Ong. INFERENCE: The December 19 definitions are the governing ones.
6. LAB: ILPC and SASE memos are AI drafted proposals awaiting Roger's ruling.

## 3. Essay mode analysis

INFERENCE: The essay mode asks for the algorithmacy framing of the topic, set beside the literacy framing, with concrete cases. The architecture below has three parts. Part I adapts the PCA talk. Part II refines cooptation. Part III develops the moral dimension of the cooptive leg.

### 3.1 Part I, the four atomic modes

SOURCE, talk L29 to L35: the talk argues that there are four ways to convince another person without physical force: Reason, Inspiration, Bribery, and Threats. It derives them from two binary choices. The lever lives inside the target's standards of judgment or outside them. It constrains by closing an option or expands by adding a gain. Internal and constraining is Reason. Internal and expansive is Inspiration. External and expansive is Bribery. External and constraining is Threats.

QUOTE, talk L33: convincing is moving "someone's will without physically dragging their body across the floor".

PROPOSAL: Keep the 2x2 and present the count of four as an argument, not as a settled result. Stage 2 marks the count DISPUTED (C01), because Grant names three forms of power and Aristotle names three modes of persuasion by speech. The essay should state the axes, state that the second axis sorts parts of a proposal, and answer the rivals in the objections.

PROPOSAL: Drop the stage cues and write the scene as prose. Correct the film as Stage 2 requires.

1. SOURCE, Stage 2 F04: Dean says "Miss Grayson". The talk prints "Ms."
2. SOURCE, Stage 2 C07: Dean has already lied by claiming that Jennifer called him. He opens with a false reason and moves to a true one.
3. SOURCE, Stage 2 F10: Marla interrupts with "Well, that's very pretty." The talk splices the inspiration speech. Mark the cut or paraphrase.
4. SOURCE, Stage 2 F14: the final offer is a composite. Dean says "Three hundred." Marla says "Million?" Dean says "Thousand. Final offer."
5. SOURCE, Stage 2 section 5: the veiled threat falls at about 00:39:56 to 00:40:55, before the cash. Marla asks, "Is that a threat?" Dean answers that it is "just data for you to... collate." The order is Reason, Inspiration, veiled threat, bribe, open threat. The talk places the threat last.
6. SOURCE, Stage 2 F13: Marla floats five million, and Dean laughs. Do not write that Marla jokes.
7. SOURCE, Stage 2 timing: the office talk runs about six and a half minutes. Clip 1 misses the doctor's note line, which falls at 00:38:26 to 00:38:35. The essay has no clips, so this matters only if a caption is kept.

INFERENCE: The veiled threat is the best single piece of evidence in the scene that the modes combine. Dean presents a threat in the form of information. Sequence is one mode after another. The veiled threat is already a small composition, because one utterance carries a threat and wears the dress of a reason.

PROPOSAL: Philosophical narrowing, following Stage 2 section 6.1 and section 11.

1. SOURCE, P01: In the Gorgias, flattery "aims at pleasure without any thought of the best". Write art and flattery. Do not say that the passages set dialectic against flattery by name.
2. SOURCE, P02: Aristotle's proof through argument is one of three modes in Rhetoric I.2. Character and audience feeling are the other two. Name the rival.
3. SOURCE, P03: Scanlon's phrase is "a consideration that counts in favor of" something. "From inside your own judgment" is the talk's addition. Quote only the verified phrase.
4. SOURCE, P05: Boethius has "milder methods", and Philosophy first sends the poetic Muses away. Do not say that she begins with song in the talk's sense.
5. SOURCE, P07: The Ring of Gyges removes detection. Nobody offers the owner a payoff. Use it for impunity, not for bribery.
6. SOURCE, P11: Aristotle says mixed acts "are mixed, but are more like voluntary actions". Keep the second half. Only the tyrant case involves another agent who crushes the options.
7. SOURCE, P12: The baseline account of offers and threats is supported through the Stanford entry, which quotes Nozick's baseline as the "normal or natural or expected course of events" (1969, p. 447). UNVERIFIED: Nozick (1969) was not read in full. Do not quote Nozick beyond what Stage 2 verified through that secondary source.
8. SOURCE, C20: Boethius links hope and fear to losing one's shield. Pairing hope with bribery and fear with threats is the talk's own step.
9. SOURCE, C09: The claim that reason respects autonomy as self binding is UNVERIFIED.
10. SOURCE, C26: The self refutation argument catches the cynic who denies that reasons have force. It does not catch Grant, who says persuasion is a means of exerting power and still ranks forms of power.
11. SOURCE, C24: Rely on Nozick and Steiner for the split between bribery and threat. Grant's bargaining covers gains or losses and includes blackmail, so she does not support the split cleanly.
12. UNVERIFIED: Lindgren (1984) was not read in full. Stage 2 reports Lindgren's view that the blackmailer uses leverage belonging more to someone else, from the source it did read, and it marks the full text and the phrase "triangular structure" as unverified. Do not quote Lindgren as though the essay had read the article in full.

PROPOSAL: Keep the two objections, with the corrections above. Brute force stays outside convincing, and the essay should note that several philosophers count direct force as coercion (Stage 2, C21). Deception as parasitic needs an argument about hidden influence, because Susser and colleagues separate hidden influence from persuasion and coercion (Stage 2, C22). That argument matters later, because an opaque score can hide which mode is firing.

### 3.2 The bridge, Roman's partnership

SOURCE, Stage 2 C27 and section 5: after the office scene the fight goes to court. Force comes later and fails. Roman then proposes a partnership. The offer, screenplay p. 88, about 01:45:49 to 01:47:04, reads: "Instead of me giving you ten million, we become partners." The transcript adds "That way, you win. But I win too." Marla asks whether he might still kill her, so the offer comes with force in the background. She accepts, and she becomes CEO and co owner.

SOURCE, talk L103: QUOTE "After that, talking stops, and force begins."

INFERENCE: The closing line is false to the film. Talk resumes after force, and what succeeds is cooptation. The talk's claim that Marla's myth has room for only one lioness is also undercut, because she accepts a partner on these terms (Stage 2, C13).

INFERENCE: Roman's offer is the bridge from Part I to Part II. Dean runs the four modes one after another, and each fails. Roman puts them into one arrangement. The partnership gives a reason, mutual gain. It gives an aspiration, a larger company and a seat at the top. It gives a reward, co ownership. It keeps a standing danger in the background. It also gives Marla a seat. That is Selznick's definition in one scene, and it is composition rather than sequence.

PROPOSAL: End Part I by correcting the talk's last sentence, then open Part II with Roman's offer. Say that the four modes were not exhausted. They were rearranged.

### 3.3 Part II, refining cooptation

SOURCE, Selznick (1949, p. 13), as Stage 2 quotes it: "cooptation is the process of absorbing new elements into the leadership or policy-determining structure of an organization as a means of averting threats to its stability or existence."

INFERENCE: The brief calls this the crude organizational theory baseline. Crude here means narrow, not false. Selznick defines a process of absorption into leadership. He distinguishes formal cooptation, which shares responsibility without power, from informal cooptation, which shares real power. He does not ask which modes of convincing the absorbed party meets, whose leverage is used, or whether the boundary between inside and outside holds.

SOURCE, Stage 2: Selznick's formal type is the cleaner match for platforms, because it shares responsibility for power rather than power itself (p. 14). His informal type hands over real power. Platforms resemble the informal type mainly in being unavowed.

PROPOSAL: Build the platform case on the formal type. Say that a platform participant can be given standing, ratings, badges, a dashboard, or a voice in a forum, while significant decision stays with the operator. Say that the arrangement is often unavowed, which is the informal feature, without saying that platforms hand over real power.

SOURCE, Stage 2 L05 and p. 14 of Stark and Vanden Broeck (2024): the operator "leverages rather than delegates". SOURCE, p. 5: the Möbius topology is without inside or outside, credited to Watkins and Stark (2018). SOURCE: "coordinative co-optation" does not occur in that article.

PROPOSAL: Introduce "coordinative cooptation" as Roger's phrase. Do not attribute it to Stark and Vanden Broeck. Credit the coopted formula to Stark and Pais (2020), as the 2024 article does at p. 5.

PROPOSAL, working definition, adapted from Stage 2 section 9.1: Cooptation is an arrangement that turns a person's own agency into a resource for someone else's coordination. It joins reasons, aspiration, reward, and penalty, including the join that blackmail names, so that refusing one part means losing the others. On a platform the join is braided across a Möbius boundary, where the participant is neither simply inside the organization nor simply outside it.

INFERENCE: This definition keeps cooptation inside the four modes. Cooptation is not a fifth atomic mode. It is a structural composition of the four, held together by an architecture. The 2x2 stays exhaustive for atomic modes. A compound is not a new cell.

INFERENCE: Blackmail is the clean intermediate model. It has the content of a threat and the form of a sale. It needs no fifth cell. It shows how two cells can be joined in one act. Roger lists blackmail among the components of cooptation, and the talk never names it. Part II should name it and place it.

INFERENCE: The parallel with platform leverage is partial. Lindgren's reported view is that the blackmailer uses leverage that belongs more to someone else. Stark and Vanden Broeck say the operator leverages rather than delegates. Both describe leverage that is not simply the leverager's own. The parallel is INFERENCE, and Stage 2 calls it new to this project. It should be offered as a comparison, not as a finding.

INFERENCE: The cases part at the counterfactual. Stage 2 reports Nozick (1974, pp. 84 to 86): the victims "would be as well off if the blackmailer did not exist at all". Many platform users would not be as well off without the platform, because it also brings work, buyers, or income. That is why cooptation is harder to condemn than blackmail, and easier to mistake for a plain benefit. UNVERIFIED: Lindgren's full text. The counterfactual is Nozick's 1974 book, which Stage 2 read at those pages, and it is not the unread 1969 essay.

SOURCE, Stage 2 section 7.3: Holdo (2019) defines cooptation as absorbing people who seek change without giving them new advantages. His contrast case is mutually assured autonomy, in which people work together and can still see each other as independent. The full text status is abstract and metadata, so the essay should not lean on details beyond that.

INFERENCE: Holdo's case tests the working definition. If two parties cooperate, each keeps an independent standing, and neither turns the other's agency into a resource for control, the arrangement is not cooptation, even if both gain. Mutual benefit is not enough to make cooptation, and mutual benefit is not enough to clear it. The test is whether refusal of one joined part costs the others, and whether the boundary leaves the participant a standing that is not the operator's to price.

INFERENCE: Benign cases matter morally. Watkins and Stark record coopted users who brought a firm's activities to a halt and used collective power (pp. 75 to 76). Cameron (2024) reports that choice within algorithmic management produces consent. The coopted are not powerless, and the benefits can be real. The essay should judge arrangements by degree and by terms.

PROPOSAL: Distinguish sequence from composition. Dean's ladder is sequence. Roman's partnership is composition. A platform score can be composition without a speech: the same rating can inform, reward, and warn, and the participant may not be able to tell which.

### 3.4 The H5 tension and a reconciliation

LAB: `research_database.md` L23, H5 REFRAME: cooptation is not a new logic. The novelty named there is the governance challenge of opaque interested mediation.

SOURCE: Stark and Pais (2020, p. 51) say the Möbius form adds a fourth. The SASE draft, AI drafted and awaiting Roger's ruling, follows the REFRAME and says platform cooptation is not a new logic of coordination.

QUOTE, Roger's December 19 formulation: "Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation."

INFERENCE: These can be held together if two questions are kept apart. One question is whether cooptation is a fourth logic beside hierarchy, market, and network. The other is whether cooptation is the basic operation by which a Möbius platform coordinates. The December 19 sentence answers the second. It does not have to answer the first. H5's REFRAME answers the first by denying a new logic and locating the novelty in governance.

PROPOSAL: Offer this reconciliation for Roger's sign off, and do not present it as decided. The essay can say that cooptation is the basic coordinative operation of platform coordination, in Roger's December 19 words, and can leave open whether that operation is a fourth logic. It should report that the lab register reframes H5, that Stark and Pais speak of a fourth, and that the AI drafted SASE memo follows the reframe. Roger chooses the wording.

### 3.5 Part III, the moral dimension of the cooptive leg

INFERENCE: The moral question is not whether a platform sometimes threatens, bribes, reasons, or inspires. Each of those can be judged on its own. The question is what changes when the four are joined inside an opaque, fully mediated triad, and the person's own participation feeds the arrangement.

PROPOSAL: State the cooptive leg as a practical competency with three diagnoses.

1. INFERENCE: Which mode is firing. A score, a prompt, or a partnership can carry a reason, an aspiration, a reward, a threat, or a join of these. The person needs to tell them apart.
2. INFERENCE: Whose leverage is in play. The leverage may be the counterpart's judgment, the operator's rule, a record the person built inside the platform, or a threat held in the background. Blackmail is the model of borrowed leverage.
3. INFERENCE: Where the Möbius boundary hides governance. If there is no stable inside and outside, responsibility can be spread until, in Stark and Pais's words, accountings are plentiful and no one is accountable (p. 61). Governance tracking is the analytic stance that asks who sets the terms and who can change them.

INFERENCE: These diagnoses use the December 19 competencies. Intent specification is the work of stating what one is trying to do when the system accepts only a few signals. Idempotent interpretation is the work of reading the same outcome the same way when the rule may have changed. Neither competency is the same as reading a text more carefully.

INFERENCE: The cooptive leg is morally distinct from overt coercion, pure bribery, and plain persuasion for four reasons.

1. INFERENCE: The modes are joined. Refusing the threat can cost the reward, the reason, and the standing built inside the arrangement. A single mode can be refused without that joint cost.
2. INFERENCE: The baseline can move. Offers and threats are told apart by the normal course of events. An operator who changes the rule without notice can turn yesterday's bonus into today's condition. The person then faces a threat that arrived as an offer. This is Stage 2's inference, and it is a proposal about platforms, not a finding about every platform.
3. INFERENCE: The wrong can be hidden. Susser and colleagues treat hidden influence as a wrong of its own. Opacity can keep the person from telling whether she is being informed, rewarded, or warned.
4. INFERENCE: Benefits are real. Because the platform can also bring income or buyers, the arrangement does not meet the blackmail counterfactual cleanly. Moral judgment has to weigh the gain and the terms together.

INFERENCE: Literacy framing, set beside this. A literate response treats the platform as a text. It reads the terms, the rating, and the notice. It deconstructs the representation. Its record of thought is text. Its remedy is a clearer document, a published rule, or a better explanation. That response is not useless. A clearer rule can expose a contradiction. It does not, by itself, unjoin the modes, restore a baseline the operator can move, give a seat, or split a fused score.

QUOTE: "Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem."

LAB: The SASE draft, AI drafted and awaiting Roger's ruling, says at ABSTRACT L20 that regulation aimed at transparency alone will miss the problem. INFERENCE: That sentence fits the December 19 distinction, and it remains a proposal until Roger rules.

INFERENCE: Numeracy, not Ong. A numerate person grasps what a number means for a choice, beyond reading the digits. An algorithmate person grasps what a score is doing to a relationship, beyond reading the score correctly. Reading the score correctly is the rote part, and it belongs to literacy. The February 2026 talk's Ong framing should not govern this step.

INFERENCE: Earlier modes are not lost. A platform participant still speaks, hears, reads, and writes. Those competencies refactor inside a triadic setting. The essay should not say that literacy fails in general. It should say that literate deconstruction answers a moderated dyad, and that the cooptive triad asks for governance tracking.

PROPOSAL: Concrete cases for Part III.

1. SOURCE: Roman's partnership. Marla gains a seat and co ownership, and she asks whether he might still kill her. The benefit is real, and the danger stays in the background. This is cooptation after the four modes and force have failed.
2. SOURCE: Dean's veiled threat, offered as data to collate. One utterance hides a threat inside the form of a reason. It is a small case of a mode that cannot be diagnosed from its dress.
3. LAB: The ILPC draft, AI drafted, describes a fused score in which a worker cannot tell the counterpart's judgment from the platform's rule (ABSTRACT L12). The narrower page claim about Rahman (2021, p. 976) was not rechecked by Stage 2. Use the fused score as a proposed case, and do not pin the page unless it is rechecked.
4. SOURCE: Holdo's mutually assured autonomy, as the contrast. Cooperation without absorption, and without a priced exit from joined terms, is not the cooptive case.
5. LAB: The phase diagram, only as illustration. Unilateral feedback yields no triadic complex. That shows a structural exclusion in a Boolean model. It does not show a moral wrong.

INFERENCE: L25 remains open. If algorithmacy gives the same verdicts as directive algorithmic management, the cooptive leg has to supply a case where the two differ. PROPOSAL: The candidate difference is diagnostic. Directive management can be described as command through a system. The cooptive leg asks whether the person's own agency is being joined to reasons, rewards, and penalties across a boundary she does not govern. No empirical case yet shows algorithmacy present and directive algorithmic management absent. Say so.

### 3.6 Literacy framing beside algorithmacy framing

| Dimension | Literacy framing | Algorithmacy framing |
|---|---|---|
| Environment | SOURCE: symbolic, representational, moderated dyadic | SOURCE: opaque, cooptive, irreducible, fully mediated triadic |
| What the person meets | INFERENCE: a text, a notice, a published rule | INFERENCE: a mediator that interprets both sides and can change the terms |
| Interpretive move | SOURCE: deconstruction | SOURCE: governance tracking |
| Competencies | SOURCE: reading and writing | SOURCE: intent specification and idempotent interpretation |
| Record of thought | SOURCE: text | SOURCE: the platform |
| The four modes | INFERENCE: each mode can be read off a stated offer or threat | INFERENCE: the modes can be joined, and the dress of one can hide another |
| Cooptation | INFERENCE: absorption described in an organization's documents, as in Selznick's formal seat | INFERENCE: a compound of the four modes braided across a Möbius boundary |
| Blackmail | INFERENCE: a threat in the form of a sale, judged as one transaction | INFERENCE: a model of borrowed leverage, compared with platform leverage, and limited by the benefit the platform also brings |
| Remedy | INFERENCE: more clarity, a published rule, a better explanation | SOURCE: more transparency does not solve an opaque, cooptive, triadic problem |
| Step from literacy | INFERENCE: Ong's media history, which the February 2026 talk uses | SOURCE: the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023) |
| Moral question | INFERENCE: was the person told the truth, and could she read it | INFERENCE: which mode is firing, whose leverage is in play, and where governance hides |

INFERENCE: The table is a draft for Stage 4. It compares framings. It does not claim that literate readers cannot notice cooptation.

## 4. What algorithmacy should integrate, revise, or reject

### 4.1 Integrate

1. PROPOSAL: Integrate the corrected film order and Roman's partnership as the bridge.
2. PROPOSAL: Integrate Selznick's formal type as the organizational baseline for platforms, and keep the informal type as the contrast that shares real power.
3. PROPOSAL: Integrate blackmail as the intermediate compound, with the borrowed leverage parallel marked as inference.
4. PROPOSAL: Integrate the three diagnoses of the cooptive leg: which mode, whose leverage, where governance hides.
5. PROPOSAL: Integrate Holdo's mutually assured autonomy as the benign boundary case.
6. PROPOSAL: Integrate the February 2026 claim that cooptation produces capacity and capture together, as an earlier thesis that fits the moral account, without its Ong framing.

### 4.2 Revise

1. PROPOSAL: Revise the talk's closing line. Force does not begin when the four modes fail. In the film, cooptation follows.
2. PROPOSAL: Revise "Ms. Grayson" to "Miss Grayson", and unsplice the two quotations.
3. PROPOSAL: Revise the lab card that ties platforms to informal cooptation.
4. PROPOSAL: Revise "coordinative co-optation" so that it is Roger's phrase.
5. PROPOSAL: Revise the ILPC phrase "making intent legible" if it is used, so that it is not read as a definition of algorithmacy.
6. PROPOSAL: Revise FINDINGS.md figures before any essay quotes them. Quote summary.json instead.

### 4.3 Reject

1. PROPOSAL: Reject the claim that cooptation is a fifth atomic mode.
2. PROPOSAL: Reject the claim that sequence in Dean's scene is the same as composition in Roman's offer.
3. PROPOSAL: Reject any reading of the phase diagram as evidence about real organizations or as a moral finding.
4. PROPOSAL: Reject the attribution of platform or moral claims to Selznick or to Stark beyond what those texts say. The three Stark papers do not discuss consent, coercion, bribery, or blackmail (Stage 2, finding 4).
5. PROPOSAL: Reject a novelty claim that philosophers have never defined cooptation as a moral concept. Stage 2 found no direct definition in a brief search, and that is not enough for a novelty claim.
6. PROPOSAL: Reject any claim that a platform or organization is conscious.

## 5. Comparative table draft

INFERENCE: Section 3.6 is the comparative table draft. Stage 4 can adapt it. A second table, below, compares the senses of cooptation so that the essay does not merge them.

| Sense | What it names | Seat or power | Use in the essay |
|---|---|---|---|
| Selznick, formal, 1949, pp. 13 to 14 | SOURCE: public absorption that keeps significant decision with the initiator | SOURCE: responsibility for power, not power itself | PROPOSAL: the organizational baseline for platforms |
| Selznick, informal, 1949, pp. 14 to 15 | SOURCE: an answer to specific centers of power | SOURCE: a share in the determination of policy | PROPOSAL: the contrast, not the platform match |
| Stark and Pais, 2020, and Stark and Vanden Broeck, 2024 | SOURCE: platforms coopt, and the operator leverages rather than delegates | SOURCE: enrollment without delegation | PROPOSAL: the Möbius account of platform coordination |
| Roger, December 19, 2026 | SOURCE: cooptation is the basic coordinative operation of platform coordination | INFERENCE: not specified as a seat | PROPOSAL: the governing formulation |
| Phase diagram | LAB: one party captures the mediator's feedback | LAB: a structural exclusion in a Boolean model | PROPOSAL: illustration only |
| Proposed compound | PROPOSAL: the four modes joined across a Möbius boundary | INFERENCE: standing without control, in the formal pattern | PROPOSAL: the refined concept, for Roger to accept or revise |

## 6. Propositions and open questions

PROPOSAL: These are propositions for the essay, not established results.

1. PROPOSAL: There are four atomic modes of convincing without force, sorted by two axes, and the count is an argument against Grant's three and Aristotle's three.
2. PROPOSAL: Cooptation is a compound of those modes, not a fifth atomic mode.
3. PROPOSAL: Blackmail is a compound of threat and sale, and it models borrowed leverage without being identical to platform leverage.
4. PROPOSAL: Sequence and composition are different. Dean shows sequence. Roman shows composition.
5. PROPOSAL: Platform cooptation matches Selznick's formal type more closely than his informal type.
6. PROPOSAL: The cooptive leg of algorithmacy is the competency of diagnosing which mode is firing, whose leverage is in play, and where the Möbius boundary hides governance.
7. PROPOSAL: Legibility does not dissolve cooptation, because a published rule does not unjoin the modes or give a seat.
8. PROPOSAL: The step from literacy to algorithmacy follows the numeracy model, not Ong.

INFERENCE: Open questions, carried from Stage 2 and sharpened here.

1. INFERENCE: Can a person consent to an arrangement whose terms the other side may change without notice?
2. INFERENCE: Is cooptation wrong when the coopted gain and know the terms?
3. INFERENCE: Which baseline should apply to platform offers: the usual one, or the one a person is owed?
4. INFERENCE: What does a platform give up when it coopts? Selznick says cooptation constricts the organization's field of choice (p. 16).
5. INFERENCE: Does the third party in blackmail correspond to the counterpart, the operator, or the public?
6. INFERENCE: What observation would show algorithmacy present and directive algorithmic management absent?
7. INFERENCE: When coopted users act together, are they using algorithmacy or leaving the need for it behind?
8. INFERENCE: Does Roger want the essay to say that cooptation is a fourth logic, or only that it is the basic coordinative operation of platforms?
9. INFERENCE: Does the compound require all four modes, or can a stable join of two, as in blackmail, already be cooptive? INFERENCE: Blackmail is the intermediate model, not yet cooptation. Cooptation, on the proposal above, braids the modes across a boundary and turns agency into a coordinative resource. A two mode join is necessary to show composition. It is not sufficient for the platform case.

## 7. Steelman objections and theoretical risks

### 7.1 Moral philosopher, on the 2x2 and blackmail

INFERENCE: Steelman. The two axes are not exhaustive. Grant's three forms cut the field differently, and her bargaining includes blackmail. Hidden influence may be a fifth kind, because a person can be moved without being addressed by a reason, a vision, a reward, or a threat she can recognize. A throffer joins an offer and a threat, and some analyses count it as a threat, so hybrids do not prove that the cells stay distinct. If blackmail is a compound, the essay must say what makes a compound cooptation rather than blackmail. Otherwise cooptation becomes a name for any mixture.

INFERENCE: Reply. The essay should concede that the axes are idealizations, and that money can change how someone sees an act. It should defend the count as a sorting of levers, not as a census of every influence. It should treat hidden influence as a way a mode is delivered, which matters for opacity, rather than as a fifth lever, and it should mark that reply as an argument. It should keep blackmail as the intermediate compound and reserve cooptation for the architectural join across a boundary, where the person's agency becomes a resource for coordination. If Roger prefers a weaker claim, the essay can say that cooptation uses the four modes without claiming that every cooptive case uses all four at once.

### 7.2 Organization theorist, on Selznick, Stark, and H5

INFERENCE: Steelman. Selznick's concept is about absorbing opposition into leadership. Platform users are not absorbed into leadership, and calling their enrollment cooptation borrows a word. The three Stark papers do not cite Selznick, so a line of descent is unwarranted. Stark and Pais say the Möbius form adds a fourth. The lab's H5 REFRAME says cooptation is not a new logic. An essay that says cooptation is the coordination structure of platforms may be choosing the published papers against the lab ruling, or the reverse, without saying so. Informal cooptation confers no seat, so the seat contrast is not unique to the formal type.

INFERENCE: Reply. Compare the uses. Do not claim descent. Build the platform case on the formal type's sharing of responsibility without power, and note the unavowed feature without calling platforms informal in Selznick's sense of real power sharing. Put the H5 choice to Roger, and use the reconciliation in section 3.4 only as a proposal. Keep "coordinative cooptation" as Roger's phrase.

### 7.3 Formal methods, on the phase diagram

INFERENCE: Steelman. The model has three Boolean nodes, noise of 0.05, and a feedback weight for each party. Its cooption is capture of the mediator. It has no representation of reasons, threats, bribes, consent, or moral baselines. Four figures in FINDINGS.md disagree with summary.json. A result that unilateral feedback excludes a party cannot support a claim about moral cooptation, and it cannot support a claim that a platform is irreducible in the sense of a real organization. Using Φ invites a consciousness reading even when the text denies it.

INFERENCE: Reply. Report the study as in silico evidence about these models, with the validation gap. Quote summary.json, and list the four mismatches. Use the unilateral null only as an illustration of structural exclusion. Keep Φ as a measure of causal irreducibility. Make no consciousness claim. Do not let the phase diagram carry Part II or Part III.

### 7.4 Other risks

1. INFERENCE: Collapsing algorithmacy into legibility, especially through the ILPC phrase about making intent legible.
2. INFERENCE: Media determinism, if the essay follows the February 2026 talk's Ong framing.
3. INFERENCE: Treating AI drafted ILPC and SASE claims as Roger's positions.
4. INFERENCE: Quoting Nozick (1969) or Lindgren (1984) beyond what Stage 2 verified.
5. INFERENCE: Describing the coopted as powerless, against Watkins and Stark's record of resistance.
6. INFERENCE: Claiming that the moral account of cooptation is new.
7. INFERENCE: Letting the cooptive leg swallow the opaque and irreducible legs.

## 8. Stage 4 blueprint

PROPOSAL: Stage 4 writes a full Substack essay in Roger's authorial voice, with one crisp title and no colon subtitle, end of sentence APA citations, and the prose rules in the brief. Include the AI drafting disclosure with the placeholder for Roger's own review and changes.

1. PROPOSAL: Opening. State the question of how many ways there are to convince, and say that the essay will follow the four modes into cooptation and then into the moral demand of algorithmacy.
2. PROPOSAL: Part I. Adapt the talk into essay prose. Keep the 2x2, the four modes, the scene, the philosophy, and the two objections. Apply every film and philosophy correction in section 3.1. Do not quote unread Nozick (1969) or Lindgren (1984) as though read in full.
3. PROPOSAL: Bridge. Correct the talk's ending. Force fails, and Roman offers a partnership. Quote the partnership lines Stage 2 verified, and note that force remains in the background.
4. PROPOSAL: Part II. State Selznick's p. 13 definition and the formal and informal branches. Build the platform case on the formal type. Introduce the Möbius form through Watkins and Stark (2018), Stark and Pais (2020), and Stark and Vanden Broeck (2024), with the credit and page corrections in section 2.3. Define cooptation as a compound. Use blackmail as the intermediate model. Test Holdo. Flag H5 for Roger, and offer the reconciliation without deciding it.
5. PROPOSAL: Part III. Define the three modes with the December 19 sentences. Set the literacy framing beside the algorithmacy framing, using the table. State the three diagnoses. Explain why the cooptive leg is morally distinct. Explain why legibility does not dissolve it. Use the numeracy model. Mention the phase diagram only with its scope limits and corrected values, if it is mentioned at all. Say that L25 is open.
6. PROPOSAL: Close. Return to Marla's acceptance. The four modes did not end in force. They were joined, and the join is what algorithmacy has to diagnose.
7. PROPOSAL: Do not post, submit, or push. Those steps belong to later stages and need Roger's authorization.

## 9. Stage 2 leads

1. INFERENCE: Roman's partnership offer is used as the bridge, in section 3.2.
2. INFERENCE: Blackmail is used as the model of a compound mode, and the borrowed leverage parallel is tested and limited, in section 3.3.
3. INFERENCE: The platform case is built on Selznick's formal type, in section 3.3.
4. INFERENCE: The working definition is tested against Holdo's mutually assured autonomy, in section 3.3.
5. INFERENCE: The cooptive leg is stated as a skill of telling which mode is at work and whose leverage is in use, and of locating hidden governance, in section 3.5.
6. INFERENCE: The step from literacy follows numeracy, and algorithmacy is kept apart from legibility, in section 3.5.
7. INFERENCE: The phase diagram is treated as in silico illustration only, in sections 2.2 and 7.3.

## 10. Paths consulted

LAB: All at commit `cca0dd17c0af2223d82441377d66121b31845113`, through the GitHub connector, without cloning.

1. LAB: `CLAUDE.md`
2. LAB: `llms.txt`
3. LAB: `foundations/asymmetric_cooption_phase_diagram/FINDINGS.md`
4. LAB: `foundations/asymmetric_cooption_phase_diagram/README.md`
5. LAB: `foundations/asymmetric_cooption_phase_diagram/results/summary.json`
6. LAB: `submissions/coordinative_sovereignty/research/research_database.md`
7. LAB: `submissions/ilpc2027_cooptation_control/README.md`
8. LAB: `submissions/ilpc2027_cooptation_control/ABSTRACT.md`
9. LAB: `submissions/ilpc2027_cooptation_control/ARGUMENT.md`
10. LAB: `submissions/ilpc2027_cooptation_control/FLAGS.md`
11. LAB: `submissions/ilpc2027_cooptation_control/OUTLINE.md`
12. LAB: `submissions/sase2027_platform_cooptation/README.md`
13. LAB: `submissions/sase2027_platform_cooptation/ABSTRACT.md`
14. LAB: `submissions/sase2027_platform_cooptation/ARGUMENT.md`
15. LAB: `submissions/sase2027_platform_cooptation/FLAGS.md`
16. LAB: `submissions/sase2027_platform_cooptation/OUTLINE.md`
17. LAB: `submissions/lima_pdw/literature/cards/selznick1949.md`
18. LAB: `submissions/algorithmacy_scaffolding/literature/library/selznick1949.md`
19. LAB: `submissions/algorithmacy_ot/open_questions/records/stark2024.md`
20. LAB: `submissions/algorithmacy_ot/manuscript/process/2026-10-07_stark_reread.md`
21. LAB: `submissions/phd1750_spaces_in_stream/algorithmacy/algorithmacy-and-the-co-optation-a81.html`
22. LAB: `org_frontier/essays/literacy_or_algorithmacy.md`
23. LAB: `org_frontier/essays/studying_algorithmacy.md`
24. LAB: `org_frontier/essays/committed_determination_synthesis.md`

INFERENCE: `dissertation/` was not touched.
