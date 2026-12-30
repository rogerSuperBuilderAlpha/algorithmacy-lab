# Stage 1 Deconstruction: Phaedrus Chariot and AI Agents

Project: phaedrus-chariot-ai-agents. Mode: essay. Effort: full. Stage: 1 (Deep Reader). Written Sunday, December 27, 2026, evening ET.

Method note. This file follows analytical reading: structural reading, then interpretive reading, and it stops before criticism. Evaluation belongs to Stage 2 (Research) and Stage 3 (Algorithmacy Theorist). Labels used: QUOTE (verbatim, with locus), SOURCE (paraphrase, with locus), LAB (repository path and commit), INFERENCE, PROPOSAL. Connections to the lab are leads, not verdicts. Roger's December 19, 2026 definitions are used as given: oracy is navigating an ostensive, parochial, directly dyadic environment; literacy is navigating a symbolic, representational, moderated dyadic environment; algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Algorithmacy is not legibility.

## 1. Bibliographic record

1. Primary reading text. Plato, Phaedrus, translated by Harold North Fowler. Reading file: /workspace/phaedrus-chariot-ai-agents/source/phaedrus_fowler_stephanus.txt, SHA-256 e8852a724e8757daf9aee6ca0593276f2a817cb1a51dec1b8f2a28bb6b5aa056, 1,651 lines, 261 Stephanus markers from [227a] to [279c]. SOURCE: SOURCE_NOTE.md.
2. Source XML. /workspace/phaedrus-chariot-ai-agents/source/perseus_fowler_phaedrus.xml, SHA-256 4302140589a5f7aa71a0d71c27cde7de6df53b82af5c904f695fab98ca066f02. Perseus Digital Library, PerseusDL/canonical-greekLit, data/tlg0059/tlg012/tlg0059.tlg012.perseus-eng2.xml. The TEI header states a Creative Commons Attribution-ShareAlike licence. SOURCE: SOURCE_NOTE.md and the XML header, checked directly.
3. Unresolved edition discrepancy. The TEI sourceDesc reads: Plato in Twelve Volumes, Vol. 1, translated by Harold North Fowler, edited by Walter Rangeley Maitland Lamb, Harvard University Press and William Heinemann, 1914, with the note "volumes renumbered in various printings". SOURCE: perseus_fowler_phaedrus.xml, sourceDesc, read directly. The Perseus Hopper page is reported by SOURCE_NOTE.md to say "Plato. Plato in Twelve Volumes, Vol. 9 translated by Harold N. Fowler. Cambridge, MA, Harvard University Press; London, William Heinemann Ltd. 1925." SOURCE: SOURCE_NOTE.md. The Hopper page itself was not opened in this stage, so that wording is recorded as reported. This deconstruction does not reconcile the two statements. Citations below name the translator (Fowler) and the Stephanus locus, and give no volume or year.
4. Comparison copy. Plato, Phaedrus, translated by Benjamin Jowett, Project Gutenberg eBook 1636. File: /workspace/phaedrus-chariot-ai-agents/source/gutenberg_1636_jowett.txt, SHA-256 ce41cbe9eb5750163ef9084d253d7786d13c24968ae7f5079be3abda53114734. It has no Stephanus numbers, so Jowett passages below are located by file line only, and no Stephanus pin is given for them. SOURCE: SOURCE_NOTE.md.
5. Prior essay. "Cooptation Under Algorithmacy", /workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md, SHA-256 907975d6c05327db3a3bca8e013100e3a189287542747ada75e661b91b8a4dfd, which matches the value recorded in 00_BRIEF.md. It is open pull request 1899 into contrib on rogerSuperBuilderAlpha/algorithmacy-lab and is unmerged. It is not a published source and is used here only for consistency.
6. Brief. /workspace/phaedrus-chariot-ai-agents/pipeline/00_BRIEF.md, read in full. Contract: /workspace/academia-research-pipeline/ARCHITECTURE.md, section 4.2 and section 5.2, read in full.

## 2. Coverage log

### 2.1 Primary text

| Range | Stephanus sections | How read | Purpose |
|---|---|---|---|
| 227a to 242d | 78 | Read through, skimmed for argument | Frame: Lysias' speech, Socrates' first speech, the sign that stops Socrates |
| 242e to 243e | 6 | Closely | Opening of the recantation, Stesichorus |
| 244a to 245e | 10 | Closely | Four kinds of madness, proof of the soul's immortality |
| 246a to 254e | 45 | Closely, every section | The chariot allegory and the struggle at the beloved |
| 255a to 257b | 12 | Closely | The beloved's return of love, the two outcomes, the close of the palinode |
| 257c to 279c | 110 | Read through, skimmed for argument | Rhetoric as an art, dialectic, the soul's forms, writing, the closing prayer |

Counts. The allegory span 246a to 254e is 45 of 45 sections read closely. The surrounding context read closely is 242e to 245e (16 sections) and 255a to 257b (12 sections), 28 sections. The skimmed ranges are 188 sections. Total 261 of 261 sections of the dialogue seen, of which 73 were read closely. Section counts were checked by script against the markers in the reading file.

### 2.2 Other local inputs

SOURCE_NOTE.md read in full. The XML was consulted for the edition statement, the licence, and editorial notes; it holds 14 notes, of which those at 251c, 252c, and 257d fall in or near the context range, and none bears on a quotation used here. The Jowett copy was read at file lines 176 to 292, covering the chariot passage and the struggle, and searched for "wing" and "chariot". The prior essay 06_FINAL.md was read at its headings, lines 52, 136 to 175, 181 to 276, and 278 to 288.

### 2.3 Lab corpus

Repository rogerSuperBuilderAlpha/algorithmacy-lab, read through the GitHub connector at contrib. Live contrib head checked on December 27, 2026: f3dc35a06f63029079c8ac039744085c022397e7 (merge of pull request 1897, committed December 26, 2026, 9:20 AM ET). The live head matches the intake head. No clone was made. dissertation/ was not touched.

Lab files read, all at f3dc35a06f63029079c8ac039744085c022397e7:

1. MAP.md
2. llms.txt
3. OVERVIEW.md
4. CLAUDE.md
5. org_frontier/essays/literacy_or_algorithmacy.md
6. org_frontier/essays/studying_algorithmacy.md
7. org_frontier/essays/committed_determination_synthesis.md
8. org_frontier/STRUCTURAL_FINDINGS.md
9. foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/README.md
10. foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/FINDINGS.md
11. foundations/ces_anatomy_triadic_forms/README.md
12. foundations/ces_anatomy_triadic_forms/FINDINGS.md
13. submissions/triadic_reduction/README.md
14. submissions/triadic_reduction/ARGUMENT.md (opening sections, terms D1 to D4)
15. submissions/orgsci_agency_triad/README.md
16. submissions/orgsci_agency_triad/ARGUMENT.md
17. submissions/orgsci_agency_triad/FLAGS.md
18. foundations/algorithmic_opacity_and_human_observability_in_triads/README.md
19. foundations/algorithmic_opacity_and_human_observability_in_triads/FINDINGS.md
20. foundations/heterogeneous_channel_opacity/README.md
21. foundations/heterogeneous_channel_opacity/FINDINGS.md
22. foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md
23. foundations/explainability_disclosures_and_legibility_illusion_in_triads/FINDINGS.md
24. foundations/asymmetric_cooption_phase_diagram/README.md
25. foundations/asymmetric_cooption_phase_diagram/FINDINGS.md
26. foundations/asymmetric_cooption_phase_diagram/results/summary.json (all 50 rows checked by script)
27. submissions/ilpc2027_cooptation_control/README.md
28. submissions/ilpc2027_cooptation_control/ARGUMENT.md
29. submissions/ilpc2027_cooptation_control/FLAGS.md
30. submissions/sase2027_platform_cooptation/README.md
31. submissions/sase2027_platform_cooptation/ARGUMENT.md
32. submissions/sase2027_platform_cooptation/FLAGS.md
33. foundations/delegation_vs_automation_boundary_in_triads/README.md
34. foundations/delegation_vs_automation_boundary_in_triads/FINDINGS.md
35. foundations/delegation_chains_and_multi_hop_ai_agent_cascades/README.md
36. foundations/delegation_chains_and_multi_hop_ai_agent_cascades/FINDINGS.md
37. foundations/delegated_autonomy_and_human_override_budget/README.md
38. foundations/delegated_autonomy_and_human_override_budget/FINDINGS.md
39. submissions/misqe_delegation_triads/README.md
40. submissions/misqe_delegation_triads/ARGUMENT.md
41. submissions/misqe_delegation_triads/FLAGS.md
42. submissions/cmr_algorithmacy/SOURCE.md (opening)
43. submissions/cmr_algorithmacy/manuscript/INTRODUCTION_5C_v2.md (opening)
44. submissions/dxd_foundation/literature/library/plato1925phaedrus.md
45. submissions/berthon_ethics_course/literature/cards/plato1914phaedrus.md
46. submissions/berthon_ethics_paper/literature/cards/berthon_ethics_course/plato1914phaedrus.md (listed only; the brief's two cards are items 44 and 45)
47. submissions/berthon_ethics_paper/literature/cards/dxd_foundation/plato1925phaedrus.md (listed only)

Count: 45 lab files opened and read, plus 2 duplicate card copies located in the tree and not separately read. Every path in 00_BRIEF.md lines 31 to 36 was covered. Code search on the repository (GitHub indexes the default branch): "chariot" returned 0 hits; "Phaedrus" returned 53 hits, led by the Phaedrus cards. No Phaedrus hit beyond the cards was followed, because the cards themselves concern the writing passage at 274c to 276e and do not mention the chariot or the soul.

## 3. Structural reading

### 3.1 Classification

SOURCE. The Phaedrus is a dialogue between Socrates and Phaedrus. The chariot passage is part of Socrates' second speech, the palinode or recantation, which he delivers with his head bare after covering it for his first speech (243b). Within that speech the chariot is introduced as a figure: "it is within human power to describe it briefly in a figure" (246a). Socrates later calls the speech "a sportive and mythic hymn" (265c) and says "the discourse was, as a whole, really sportive jest" (265c to 265d), while adding that it may express "some truth, perhaps, and perhaps being led away in another direction" (265b). INFERENCE. The allegory is therefore a mythic image inside a speech of praise, and Plato marks its status as figurative and playful without withdrawing it.

### 3.2 What the allegory is about as a whole

SOURCE. The allegory describes the form of the soul as "the composite nature of a pair of winged horses and a charioteer" (246a). It uses that figure to explain why souls lose their wings and fall into bodies (246d), how souls travel with the gods toward the vision of true being (246e to 248c), how the vision is recollected through beauty seen on earth (249b to 250e), and how a lover's soul responds to a beautiful beloved (251a to 256e). INFERENCE. As a whole it is an account of the soul's divided constitution, its ascent and fall, and the discipline of love that can restore its wings.

### 3.3 Parts in order

1. Frame before the palinode, 227a to 242d (skimmed). Phaedrus reads Lysias' speech arguing that the non-lover should be favoured over the lover (230e to 234c). Socrates gives a speech to the same effect, defining love as a desire that overcomes rational opinion (237b to 241d). His sign stops him from leaving, and he judges both speeches impious toward Love (242b to 242d).
2. The recantation begins, 242e to 243e. Socrates must purify himself, as Stesichorus did with his recantation (243a to 243b).
3. Madness as a divine gift, 244a to 245c. Prophetic, telestic, and poetic madness are praised, and the proof is promised that love's madness "is given by the gods for our greatest happiness" (245c).
4. The soul's immortality, 245c to 246a. The soul is self-moving, the beginning of motion, ungenerated and immortal (245c to 246a).
5. The figure of the soul, 246a to 246b. The soul is likened to a charioteer and winged horses; the gods' teams are good, human teams mixed, so "in our case the driving is necessarily difficult and troublesome" (246b).
6. Wings, mortality, and the divine, 246b to 246e. The winged soul governs the world; the soul that loses its wings takes an earthly body (246c). The wing lifts what is heavy toward the gods and is nourished by beauty, wisdom, and goodness (246d to 246e).
7. The procession of the gods, 246e to 247e. Zeus leads, the gods' chariots ascend easily, the others with difficulty, and "There the utmost toil and struggle await the soul" (247b). The gods behold true being outside the heaven (247c to 247e).
8. Human souls in the procession, 248a to 248e. The best human souls are "troubled by the horses" (248a); others collide and lose wings "through the incompetence of the drivers" (248b). Souls that fall enter nine ranks of life (248d to 248e).
9. Cycles, recollection, and the fourth madness, 249a to 249e. The philosopher's mind has wings through memory (249c). The fourth madness is love, when seeing earthly beauty the soul remembers true beauty (249d to 249e).
10. Beauty and recollection, 249e to 250e. Beauty alone is clearly seen on earth (250d).
11. The growth of the wings in the lover, 250e to 252c. The newly initiated lover shudders and reveres the beloved (251a), and the soul suffers the pain and joy of growing feathers (251b to 252a).
12. Following one's god, 252c to 253c. Lovers imitate the god they followed and shape the beloved toward that god (252d to 253b). The capture of the beloved is announced (253c).
13. The two horses defined, 253c to 253e. The right-hand horse is obedient to word and reason; the other is deaf and hardly obedient to whip and spurs (253d to 253e).
14. The struggle at the beloved, 253e to 254e. The bad horse forces approach, the charioteer pulls back at the sight of the beloved's face, and after many rounds the bad horse is humbled (254a to 254e).
15. The beloved's return of love, 255a to 255e. The stream of beauty flows back into the beloved, who "sees himself in his lover as in a mirror" (255d).
16. Two outcomes, 255e to 257a. If the better elements prevail, the pair live in harmony and become winged (256b). A less noble life yields wings that have begun to grow (256c to 256d). The non-lover's affection brings wandering (256e to 257a).
17. Close of the palinode, 257a to 257b. Socrates prays to Love and asks that Phaedrus turn toward philosophy.
18. Rhetoric, dialectic, and writing, 257c to 279c (skimmed). Writing is not disgraceful in itself; disgrace lies in speaking or writing badly (258d). Rhetoric as an art must know truth (259e to 262c), define and divide (265d to 266b), and know the forms of soul and match speeches to them (270b to 272b). Theuth and Thamus on letters (274c to 275b); the living word written in the soul (276a). Closing prayer to Pan (279b to 279c).

### 3.4 Problems the allegory addresses in the dialogue

SOURCE. The palinode answers the claim that "when a lover is at hand the non-lover should be more favored, because the lover is insane" (244a). It must show that love's madness is a divine gift for the happiness of both lover and beloved (245b). SOURCE. The second half asks what makes speech good, and answers that the speaker must know the truth (259e) and the nature of the soul (270c to 271b). INFERENCE. The allegory serves both problems. It gives love a divine origin and a philosophical end, and it supplies the picture of a composite soul that the later account of rhetoric presupposes when it asks whether the soul "is one and all alike, or, like the body, of multiform aspect" (271a). The first speech had already divided the soul into "two ruling and leading principles" that "sometimes agree within us and are sometimes in strife" (237d to 237e). INFERENCE. The chariot recasts that division as three parts.

## 4. Interpretive reading

### 4.1 Key terms in the text's own formulations

| Term | Formulation in Fowler | Locus |
|---|---|---|
| Soul, its form | "We will liken the soul to the composite nature of a pair of winged horses and a charioteer." | 246a |
| Soul, its essence | "one who says that this self-motion is the essence and the very idea of the soul, will not be disgraced." | 245e |
| Wing | "The natural function of the wing is to soar upwards and carry that which is heavy up to the place where dwells the race of the gods." | 246d |
| The divine | "But the divine is beauty, wisdom, goodness, and all such qualities; by these then the wings of the soul are nourished and grow" | 246e |
| True being | "For the colorless, formless, and intangible truly existing essence, with which all true knowledge is concerned, holds this region" | 247c |
| Mind | "and is visible only to the mind, the pilot of the soul." | 247d |
| Love, as men call it | "Now this condition, fair boy, about which I am speaking, is called Love by men" | 252b |
| The three parts | "In the beginning of this tale I divided each soul into three parts, two of which had the form of horses, the third that of a charioteer." | 253c to 253d |
| Good horse | "he is a friend of honor joined with temperance and modesty, and a follower of true glory; he needs no whip, but is guided only by the word of command and by reason." | 253d |
| Bad horse | "he is the friend of insolence and pride, is shaggy-eared and deaf, hardly obedient to whip and spurs." | 253e |
| Madness of love | "and that he who loves the beautiful, partaking in this madness, is called a lover." | 249e |
| Recollection | "and this is a recollection of those things which our soul once beheld, when it journeyed with God" | 249c |

Note. Fowler does not use the words "reason" for the charioteer in the allegory itself, except that the good horse is guided "by the word of command and by reason" (253d). The identification of the charioteer with reason is a traditional reading, not a sentence of this passage. INFERENCE.

### 4.2 The charioteer

SOURCE. The charioteer drives the pair (246b). In the procession, the human soul that best follows God "raises the head of the charioteer up into the outer region" (248a). Many wings are broken "through the incompetence of the drivers" (248b). At the manger the charioteer feeds the horses (247e). In the struggle, the charioteer sees the beloved's face, his memory returns to true beauty, and he falls backward in reverence and pulls the reins (254b). He pulls harder the second time and causes the bad horse pain (254e). Afterward the bad horse "follows henceforth the wisdom of the charioteer" (254e). INFERENCE. The charioteer is the part that remembers, reveres, and steers, and the text also holds drivers responsible when wings are broken (248b).

### 4.3 The good horse

SOURCE. The right-hand horse is "upright and has clean limbs", white, "a friend of honor joined with temperance and modesty" (253d). At the sight of the beloved it "constrained then as always by modesty, controls himself and does not leap upon the beloved" (254a). When pulled back it yields willingly (254c) and in shame and wonder sweats (254c). With the charioteer it resists the bad horse "with modesty and reason" (256a). INFERENCE. The good horse is aligned with the charioteer by its own character, and it is moved by shame and honour rather than by force.

### 4.4 The bad horse

SOURCE. The other horse is "crooked, heavy, ill put together", "shaggy-eared and deaf, hardly obedient to whip and spurs" (253e). In the procession "the horse of evil nature weighs the chariot down, making it heavy and pulling toward the earth the charioteer whose horse is not well trained" (247b). At the beloved it "springs wildly forward, causing all possible trouble to his mate and to the charioteer, and forcing them to approach the beloved" (254a). After being pulled back it reviles its mate and the charioteer "for their cowardice and lack of manhood" (254c to 254d), and it "takes the bit in his teeth, and pulls shamelessly" (254d to 254e). Later it "demands a little enjoyment in return for his many troubles" (255e). INFERENCE. The bad horse pulls toward bodily pleasure and the earth, and it uses reproach and force against the other two.

### 4.5 The gods' chariots and mortal chariots

SOURCE. "Now the horses and charioteers of the gods are all good and of good descent, but those of other races are mixed" (246a to 246b). The gods' chariots, "whose well matched horses obey the rein, advance easily, but the others with difficulty" (247b). The gods behold true being and feed their horses with ambrosia and nectar (247d to 247e). Human souls follow, troubled by their horses (248a). INFERENCE. The difference between divine and human souls in the figure lies in the match of the team. The human soul has one horse of opposite breed, and that is why its driving is troublesome (246b).

### 4.6 The wings

SOURCE. The wing lifts the heavy toward the gods (246d) and is nourished by the divine qualities and wasted by their opposites (246e). The soul that loses its wings falls and takes a body (246c, 248c). Seeing beauty makes the wings grow again, with pain like teething (249d, 251b to 251c). The beloved's soul also begins to grow feathers (255c to 255d). The philosophical lovers regain wings in three thousand years (249a). INFERENCE. Wings are the figure's measure of the soul's capacity to rise, and love is the occasion on which they regrow.

### 4.7 How the three act on one another

SOURCE. The bad horse forces both the charioteer and its mate to approach (254a). At first "they at first pull back indignantly" and then, "as the trouble has no end, they go forward with him, yielding and agreeing to do his bidding" (254a to 254b). The charioteer's backward fall pulls both horses onto their haunches, "the one quite willing, since he does not oppose him, but the unruly beast very unwilling" (254c). The bad horse then reproaches both and urges them forward again, and "hardly yields to their prayer that he postpone the matter to another time" (254d). The charioteer and the good horse pretend to forget the agreed time, and the bad horse reminds them (254d). The charioteer pulls the bit from the bad horse's teeth and forces it to the ground (254e). After many rounds the bad horse is humbled and follows the charioteer's wisdom (254e). INFERENCE. Each of the three responds to the others. The bad horse compels and bargains, the good horse sides with the charioteer, and the charioteer yields for a time, then resists by force and by memory. The outcome is a change in the bad horse, from unruliness to fear and obedience (254e).

### 4.8 The beloved's role

SOURCE. The beloved is the occasion of the struggle: the bad horse forces approach to "propose the joys of love" (254a). The sight of his face recalls the charioteer to true beauty (254b). After the struggle, the lover serves the beloved "as if he were a god" (255a). The beloved admits the lover, and the stream of beauty returns into him, so that "he is in love, but he knows not with whom" (255b to 255d). He calls his feeling friendship (255e). The beloved also has an unruly horse, which "says nothing" but embraces the lover (256a). INFERENCE. The beloved is not a passive object. He is affected by the lover, comes to love in return, and has his own divided soul. The allegory's later outcome depends on both souls (256a to 256d).

### 4.9 What the allegory is for in Plato's dialogue

SOURCE. The palinode praises the lover over the non-lover and ends by contrasting the lover's friendship with "the affection of the non-lover, which is alloyed with mortal prudence" (256e). It closes with a prayer that Phaedrus "may direct his life with all singleness of purpose toward love and philosophical discourses" (257b). SOURCE. Later Socrates treats the speech as an example of passing "from blame to praise" (265c) and of division by kinds (265e to 266b). SOURCE. The account of rhetoric requires knowledge of the soul's forms (271a to 271d). INFERENCE. In the dialogue as a whole the allegory rehabilitates love as a path to philosophy, gives a picture of the soul as composite and divided, and prepares the claim that good speech depends on knowing the soul. It also sits beside the later critique of writing, where the written word "always needs its father to help it" (275e). That passage is the one the lab's Phaedrus cards treat.

### 4.10 Reconstruction of the argument

1. Love is a god, and the earlier speeches sinned against him (242e). SOURCE.
2. Madness is not simply an evil; the greatest blessings come through madness sent by the gods (244a). SOURCE.
3. To show that love's madness is such a blessing, the truth about the soul must be learned (245c). SOURCE.
4. The soul is immortal because it is self-moving (245c to 246a). SOURCE.
5. The soul's form can be described only in a figure, as a charioteer with two winged horses, mixed in human souls (246a to 246b). SOURCE.
6. Wings are nourished by the divine and lost through forgetfulness and evil (246e, 248c). SOURCE.
7. Human souls saw true being before birth, imperfectly, because of their horses (248a). SOURCE.
8. Beauty on earth recalls that vision and makes the wings grow (249d, 251a to 251b). SOURCE.
9. In the lover, the bad horse pulls toward bodily pleasure and the charioteer, remembering true beauty, resists (254a to 254e). SOURCE.
10. When the bad horse is humbled, the lover follows the beloved in reverence, the beloved comes to love in return, and if the better elements prevail both become winged (254e to 256b). SOURCE.
11. Therefore the madness of love, rightly lived, brings the greatest blessings, and the non-lover's prudence brings a lesser fate (256b, 256e to 257a). SOURCE.

## 5. Where Plato's allegory is a struggle

Purpose. Roger's instruction says of the triad of driver, agent, and other person: "It’s not a tension because everyone generally wants the same thing." The brief adds: "Plato's own allegory turns on the struggle between the two horses. State plainly where this application departs from Plato. Do not attribute the cooperative reading to him." This section records the struggle in Plato's text so that later stages can state the departure. It does not attribute any cooperative reading of the triad to Plato.

### 5.1 Struggle built into the figure

1. QUOTE, 246b: "Therefore in our case the driving is necessarily difficult and troublesome." The cause given just before is that one horse is noble and the other "quite the opposite in breed and character" (246b).
2. QUOTE, 247b: "for the horse of evil nature weighs the chariot down, making it heavy and pulling toward the earth the charioteer whose horse is not well trained."
3. QUOTE, 247b: "There the utmost toil and struggle await the soul."
4. QUOTE, 248a: "troubled by the horses and hardly beholding the realities".
5. QUOTE, 248a: "and, because its horses are unruly, it sees some things and fails to see others."
6. QUOTE, 248b: "trampling upon and colliding with one another, each striving to pass its neighbor." This is strife among souls, not within one soul.
7. QUOTE, 248b: "So there is the greatest confusion and sweat of rivalry, wherein many are lamed, and many wings are broken through the incompetence of the drivers".

### 5.2 The two horses set against each other

8. QUOTE, 253d: "Now of the horses we say one is good and the other bad".
9. QUOTE, 253e: "he is the friend of insolence and pride, is shaggy-eared and deaf, hardly obedient to whip and spurs."
10. QUOTE, 253d: "he needs no whip, but is guided only by the word of command and by reason." The contrast in how each horse is governed is explicit.

### 5.3 The struggle at the beloved

11. QUOTE, 254a: "but the other no longer heeds the pricks or the whip of the charioteer, but springs wildly forward, causing all possible trouble to his mate and to the charioteer, and forcing them to approach the beloved and propose the joys of love."
12. QUOTE, 254a to 254b: "And they at first pull back indignantly and will not be forced to do terrible and unlawful deeds".
13. QUOTE, 254b: "but finally, as the trouble has no end, they go forward with him, yielding and agreeing to do his bidding."
14. QUOTE, 254b to 254c: "and when he sees this he is afraid and falls backward in reverence, and in falling he is forced to pull the reins so violently backward as to bring both horses upon their haunches".
15. QUOTE, 254c: "the one quite willing, since he does not oppose him, but the unruly beast very unwilling."
16. QUOTE, 254c to 254d: "breaks forth into angry reproaches, bitterly reviling his mate and the charioteer for their cowardice and lack of manhood in deserting their post and breaking their agreement".
17. QUOTE, 254d: "and again, in spite of their unwillingness, he urges them forward and hardly yields to their prayer that he postpone the matter to another time."
18. QUOTE, 254d: "they pretend that they have forgotten it, but he reminds them; struggling, and neighing, and pulling he forces them again with the same purpose to approach the beloved one".
19. QUOTE, 254d to 254e: "he lowers his head, raises his tail, takes the bit in his teeth, and pulls shamelessly."
20. QUOTE, 254e: "pulls the bit backward even more violently than before from the teeth of the unruly horse, covers his scurrilous tongue and jaws with blood, and forces his legs and haunches to the ground, causing him much pain."

### 5.4 Resolution by humbling, and later recurrence

21. QUOTE, 254e: "Now when the bad horse has gone through the same experience many times and has ceased from his unruliness, he is humbled and follows henceforth the wisdom of the charioteer, and when he sees the beautiful one, he is overwhelmed with fear".
22. QUOTE, 255e: "the unruly horse of the lover has something to say to the charioteer, and demands a little enjoyment in return for his many troubles".
23. QUOTE, 256a: "but the other horse and the charioteer oppose all this with modesty and reason."
24. QUOTE, 256b: "holding in subjection that which causes evil in the soul and giving freedom to that which makes for virtue".
25. QUOTE, 256c: "the two unruly horses, taking the souls off their guard, will bring them together and seize upon and accomplish that which is by the many accounted blissful".

### 5.5 Earlier division in the first speech

26. QUOTE, 237d to 237e: "These two sometimes agree within us and are sometimes in strife; and sometimes one, and sometimes the other has the greater power." The two principles are "the innate desire for pleasures" and "an acquired opinion which strives for the best" (237d to 237e).

### 5.6 Record of the departure, stated neutrally

INFERENCE. In Plato's text the three parts of one soul do not generally want the same thing. The bad horse wants bodily pleasure with the beloved (254a), and the charioteer and good horse resist it as "terrible and unlawful deeds" (254b). The resolution is reached through repeated painful force (254e) and ends with the bad horse humbled and afraid (254e). The text does contain moments of agreement: the charioteer and good horse yield and agree for a time (254b), the bad horse yields to a postponement (254d), and the good horse willingly obeys (254c). INFERENCE. Those moments are concessions inside a contest, and the contest is the organizing movement of 253e to 254e. Roger's cooperative reading of a triad of driver, agent, and other person is therefore a departure from Plato's allegory, and later stages should present it as Roger's application. This file does not judge whether the departure is warranted.

Text note. At 254c the reading file has "the pain of the bit and the fail". The same wording is in the XML, so it is the source text as held, probably a misprint for "fall". No quotation above uses that phrase.

## 6. Claim table

Columns: id; claim; verbatim quotation; locus; evidence; warrant; qualifier; solved or unsolved in the text; Stage 2 verification flag.

| id | Claim | Verbatim quotation | Locus | Evidence | Warrant | Qualifier | Solved or unsolved | Stage 2 flag |
|---|---|---|---|---|---|---|---|---|
| C01 | The earlier speeches sinned against Love | "So then they sinned against Love" | 242e | Socrates' judgment after his sign | Love is a god or divine | none | Sets up the recantation | No |
| C02 | Madness sent by the gods brings the greatest blessings | "the greatest of blessings come to us through madness, when it is sent as a gift of the gods." | 244a | Delphi, Dodona, the Sibyl | Inspired prophecy surpasses sane augury | When sent by the gods | Asserted | No |
| C03 | Love's madness is given for our greatest happiness | "such madness is given by the gods for our greatest happiness" | 245b to 245c | The palinode as a whole | Proof from the soul's nature | Believed by the truly wise, not the merely clever (245c) | Argued through the myth | No |
| C04 | Every soul is immortal | "Every soul is immortal." | 245c | Self-motion as the beginning of motion | The beginning is ungenerated and indestructible | none | Treated as shown: "Concerning the immortality of the soul this is enough" (246a) | Optional: compare other Platonic proofs |
| C05 | The soul's form can be told only in a figure | "it is within human power to describe it briefly in a figure" | 246a | The chariot image | Telling what it really is would be superhuman | Figurative | Figure offered | Yes: status of the figure, 265b to 265d |
| C06 | The soul is like a charioteer and two winged horses | "We will liken the soul to the composite nature of a pair of winged horses and a charioteer." | 246a | Image | none stated | Likeness | Figure offered | No |
| C07 | Human souls are mixed, so driving is hard | "Therefore in our case the driving is necessarily difficult and troublesome." | 246b | One noble horse, one opposite | Mixed breed | Human souls | Asserted | No |
| C08 | Loss of wings brings embodiment | "but the soul which has lost its wings is borne along until it gets hold of something solid" | 246c | Myth | none stated | none | Asserted | No |
| C09 | The wing lifts the soul toward the gods | "The natural function of the wing is to soar upwards and carry that which is heavy up to the place where dwells the race of the gods." | 246d | Myth | The wing partakes of the divine (246e) | none | Asserted | Yes: compare Jowett wording used by the prior essay |
| C10 | Wings are nourished by beauty, wisdom, and goodness | "by these then the wings of the soul are nourished and grow" | 246e | Myth | The divine is beauty, wisdom, goodness | none | Asserted | No |
| C11 | The bad horse drags the untrained charioteer down | "pulling toward the earth the charioteer whose horse is not well trained." | 247b | Procession | Evil nature of the horse | When not well trained | Asserted | No |
| C12 | True being is seen only by the mind | "and is visible only to the mind, the pilot of the soul." | 247d | Myth | none stated | none | Asserted | No |
| C13 | Human souls see reality with difficulty because of the horses | "troubled by the horses and hardly beholding the realities" | 248a | Procession | Unruly horses | Best human souls | Asserted | No |
| C14 | Wings are broken through drivers' incompetence | "many wings are broken through the incompetence of the drivers" | 248b | Strife of souls | none stated | Many, not all | Asserted | No |
| C15 | Recollection is of what the soul saw with God | "and this is a recollection of those things which our soul once beheld, when it journeyed with God" | 249c | Human understanding of universals | Every human soul has seen the realities (249e) | none | Asserted | No |
| C16 | Love is the fourth and best madness | "this is, of all inspirations, the best and of the highest origin" | 249e | Recollection through beauty | none stated | none | Asserted | No |
| C17 | Beauty alone is clearly seen on earth | "but beauty alone has this privilege, and therefore it is most clearly seen and loveliest." | 250d to 250e | Sight is the sharpest sense | Wisdom would arouse terrible love if seen | none | Asserted | No |
| C18 | The newly initiated lover reveres the beloved | "he reveres the beautiful one as a god" | 251a | Shudder and awe | Memory of true beauty | Newly initiated | Asserted | No |
| C19 | The soul suffers pain and joy as feathers grow | "it is feverish and is uncomfortable and itches when they begin to grow." | 251c | Comparison with teething | Effluence of beauty | none | Asserted | No |
| C20 | Lovers imitate their god and shape the beloved toward him | "they lead the beloved to the conduct and nature of the god, so far as each of them can do so" | 253b | Followers of Zeus, Hera, Apollo | Memory of the god | So far as possible | Asserted | No |
| C21 | The good horse obeys word and reason | "he needs no whip, but is guided only by the word of command and by reason." | 253d | Description | Honour, temperance, modesty | none | Asserted | No |
| C22 | The bad horse hardly obeys whip and spurs | "hardly obedient to whip and spurs." | 253e | Description | Insolence and pride, deafness | none | Asserted | No |
| C23 | The bad horse forces the other two toward the beloved | "forcing them to approach the beloved and propose the joys of love." | 254a | Scene at the beloved | It no longer heeds whip or pricks | none | Scene | No |
| C24 | The charioteer and good horse yield for a time | "they go forward with him, yielding and agreeing to do his bidding." | 254b | Scene | The trouble has no end | For a time | Scene | No |
| C25 | Memory of true beauty makes the charioteer pull back | "his memory is borne back to the true nature of beauty" | 254b | Sight of the beloved's face | Recollection | none | Scene | No |
| C26 | The bad horse reproaches the other two | "bitterly reviling his mate and the charioteer for their cowardice and lack of manhood" | 254c to 254d | Scene | Pain of the bit | none | Scene | No |
| C27 | The charioteer uses painful force on the bad horse | "causing him much pain." | 254e | Scene | Repeated resistance | More pronounced the second time | Scene | No |
| C28 | The bad horse is humbled and follows the charioteer | "he is humbled and follows henceforth the wisdom of the charioteer" | 254e | Repeated experience | Fear | After many times | Scene resolved | No |
| C29 | The beloved comes to love in return without knowing it | "So he is in love, but he knows not with whom" | 255d | Stream of beauty returning | Reflection as in a mirror | none | Asserted | No |
| C30 | The beloved calls his feeling friendship | "he calls it, and believes it to be, not love, but friendship." | 255e | Beloved's self-understanding | none stated | none | Asserted | No |
| C31 | If the better elements prevail, the pair become winged | "they live a life of happiness and harmony here on earth" | 256b | Outcome | Philosophy and order | If the better elements prevail | Asserted | No |
| C32 | A less noble life still brings reward | "so that the madness of love brings them no small reward" | 256d | Outcome | Wings begun | Love of honour, without philosophy | Asserted | No |
| C33 | The non-lover's affection brings a lesser fate | "will beget in the beloved soul the narrowness which the common folk praise as virtue" | 256e | Contrast | Mortal prudence | none | Asserted | No |
| C34 | Socrates calls the speech sportive and mythic | "we chanted a sportive and mythic hymn in meet and pious strain" | 265c | Later discussion | none stated | Perhaps truth, perhaps led away (265b) | Retrospective | Yes: how far the myth is endorsed |
| C35 | Rhetoric as art must know the soul | "he who is to be a rhetorician must know the various forms of soul." | 271d | Second half | Speech leads souls | none | Asserted | No |
| C36 | The two principles of the first speech are sometimes in strife | "These two sometimes agree within us and are sometimes in strife" | 237d to 237e | First speech | Desire and opinion | none | Asserted | No |

Count: 36 claims.

## 7. Essay-mode dossier: claims and sources

The dossier for this essay consists of Roger's instruction, the brief, the primary text, the lab corpus, and the prior essay. There is no separate source dossier file in the project folder.

| Dossier item | Claim it carries | Source quality | Flag |
|---|---|---|---|
| Roger's instruction, quoted in 00_BRIEF.md | The essay should apply algorithmacy to the chariot analogy, moving away from coworker and tool pictures, with a triad of driver, agent, and other person who play off each other and generally want the same thing, while navigating opacity, cooptation, and the triad | Primary instruction from Roger | "the other person" is unspecified; keep the phrase |
| 00_BRIEF.md framing rules | State plainly where the application departs from Plato | Coordinator framing | none |
| Fowler Phaedrus, Perseus | Primary text | Primary ancient text in translation | Edition discrepancy unresolved |
| Jowett Phaedrus, Gutenberg 1636 | Comparison translation used by the prior essay | Primary ancient text in translation | No Stephanus numbers; differs from Fowler on the horses (see 8.6) |
| Prior essay 06_FINAL.md | Cooptation definition, three diagnoses, algorithmacy is not legibility, Phaedrus 246d use | Unmerged PR 1899 | Not a published source |
| Lab corpus | Triadic structure, opacity, cooptation, delegation | In silico studies and AI-drafted memos | Scope limits; flags recorded in section 8 |
| Lab Phaedrus cards | Phaedrus 274c to 276e on writing | Primary text in translation, read by the card author | Cards do not treat the chariot |

Weak secondary sources. No secondary scholarship on the Phaedrus is held in the project folder. Any later claim about scholarly readings of the charioteer as reason, or about the reception of the allegory, would need a source that is not yet in the dossier. Flag for Stage 2.

## 8. Lab context inventory

All LAB items are at contrib f3dc35a06f63029079c8ac039744085c022397e7. All computational results are in silico, exact IIT 4.0 quantities on small Boolean models, and carry no claim about consciousness. OVERVIEW.md states: "Everything is in-silico: evidence about Boolean models of coordination, not measurements of organizations." LAB.

### 8.1 Definitions and core essays

1. LAB, org_frontier/essays/literacy_or_algorithmacy.md, lines 162 to 164: "Algorithmacy is the integrated competence through which a worker coordinates with another human through an algorithmic third party that interprets both sides and commits determinations neither side controls." The same essay names three parts, inferential, translational, and temporal (lines 166 to 177). It also says the vocabulary of algorithmic literacy "puts a person on one side and a system on the other" (lines 140 to 142). Lead: this bears on moving readers away from the tool picture.
2. LAB, org_frontier/essays/literacy_or_algorithmacy.md, lines 182 to 193: "You cannot tell whether a situation is dyadic or triadic by looking at it. The surface lies." Lead: a user alone with an agent may still be in a triad with another person.
3. LAB, org_frontier/essays/studying_algorithmacy.md, lines 133 to 135: "A coordination form demands algorithmacy if and only if every party is bound into a single irreducible joint determination." Lines 139 to 144 state the validation gap.
4. LAB, org_frontier/STRUCTURAL_FINDINGS.md, lines 14 to 15: "The surface does not decide the verdict." Lines 65 to 70 restate the law. Note: submissions/triadic_reduction/ARGUMENT.md, line 51, says that of STRUCTURAL_FINDINGS.md lines 65 to 68, that only the clause 'The number of parties is not the variable' may be quoted, because the rest was written under a superseded rule that treated positive integrated information alone as the test. LAB.
5. LAB, org_frontier/essays/committed_determination_synthesis.md, lines 15 to 18: a determination is committed when the mediator reads more than one party jointly and each party acts on what it commits. Line 23: committed construction does not always produce irreducibility.
6. LAB, foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/FINDINGS.md, lines 16 to 24. Oracy at the start of the direct path is "a pure human dyad" (line 16). On the direct path mean integrated information of the system rises, peaks at the parameter 0.8, then falls (line 18). At the full endpoint, for AND and OR, 83.6 percent of states have no complex, while for XOR and XNOR the full triad is the complex in 90.5 percent of states (line 24). In silico, 90 systems.
7. LAB, foundations/ces_anatomy_triadic_forms/FINDINGS.md, Part A takeaways: oracy is purely first order; literacy is the most mediator anchored structure, with 69.0 percent of distinction mass from mechanisms containing the mediator.

### 8.2 Triadic structure

1. LAB, submissions/triadic_reduction/README.md, lines 7 to 9: "If every triad reduces to dyads, algorithmacy is literacy applied twice and names nothing new." Lines 15 to 17: an irreducible triad is "a party jointly determined by two others inside a system that does not factor", and positive integrated information alone is not the test. The README lists CLAIM.md as "draft, awaiting the author".
2. LAB, submissions/triadic_reduction/ARGUMENT.md, lines 58 to 60: literacy is coordinating through one-input mediation; algorithmacy is coordinating "through joint determination in a whole: a third that both parties determine and that acts back on both."
3. LAB, submissions/orgsci_agency_triad/ARGUMENT.md. Marked "DRAFTED by Claude, 26 Oct 2026". It argues that a coopted person's agency has two parts, competence and standing, and that "Competence without standing turns the competent person into the moral crumple zone". FLAGS.md item 5: Pettit has no read card. Lead: standing to contest may bear on the driver's position toward an agent.

### 8.3 Opacity

1. LAB, foundations/algorithmic_opacity_and_human_observability_in_triads/FINDINGS.md, lines 8 to 11. All three kinds of opacity move the main complex from the full triad toward the human dyad and lower the mediator's causal share. In asymmetric transparency, the human who still reads the mediator clearly gains share while the one whose view is blurred loses share (line 10). In silico, 90 systems.
2. LAB, foundations/heterogeneous_channel_opacity/FINDINGS.md, lines 7 and 37 to 39. The sign of the opacity asymmetry flips by coordination logic. In the XOR triad, macro emergence is invariant to algorithmic opacity while the micro structure decays, which the file calls "a formal IIT 4.0 signature of *opaque algorithmic co-option*" (line 39). In silico, 66 cells.
3. LAB, foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md, line 5: "Roger's thesis that algorithmacy is not legibility." FINDINGS.md, line 18: "legibility alone does not preserve or raise human agency". Performative legibility lowers the human causal share from 65.4 percent to 53.1 percent (line 12). In silico. Lead: keep algorithmacy distinct from legibility in the essay.

### 8.4 Cooptation

1. LAB, foundations/asymmetric_cooption_phase_diagram/results/summary.json, preferred over FINDINGS.md. Checked by script. In all 18 rows where either party's weight is zero, the macro triad mass is 0 and the micro system integrated information is 0. Of 32 bilateral rows, 11 have zero macro triad mass. AND at weights 0.75 and 1.00 has macro triad mass 0.852918 and true macro mass 0.984266; AND at 1.00 and 1.00 has 0.16375. XOR at 0.50 and 1.00 has 1.0; XOR at 1.00 and 1.00 has 0.905. In this model cooption means capture of the mediator's feedback by one party.
2. Mismatch. FINDINGS.md takeaway 3 says XOR pulls the weaker party into a full triadic macro complex at (0.50, 0.75), giving 75.6 percent. In summary.json, XOR at 0.50 and 0.75 has macro triad mass 0.708878 and true macro mass 0.756378, so 75.6 percent is the true macro mass, not the macro triad mass. The FINDINGS.md table lists XOR at 0.75 and 1.00 with macro triad mass 30.8 percent, while summary.json gives 0.358628. Takeaway 3 says AND allows capture into a dyad, with a mass given as 81 to 97 percent; in summary.json the captured dyad masses in the named AND cells range from about 0.516 to 0.554, while true macro mass there is about 0.81 to 0.97. The prior essay says four figures in the findings note do not match the results file (06_FINAL.md, line 256). Use summary.json for figures.
3. LAB, submissions/ilpc2027_cooptation_control/README.md and ARGUMENT.md. Marked "DRAFTED by Claude, 26 Oct 2026" and "For the author's ruling." P2: "Selznick's co-optation absorbed outsiders into leadership; platform co-optation projects evaluative authority over outsiders." FLAGS.md item 3: Fuller and Smith (1991) has no card.
4. LAB, submissions/sase2027_platform_cooptation/README.md and ARGUMENT.md. Marked "DRAFTED by Claude, 26 Oct 2026" and proposals for the author's ruling. C: platform cooptation is "not a fourth logic of coordination" but a governance problem with "an interested, opaque mediator". FLAGS.md item 4 records the lab ruling H5 REFRAME.

### 8.5 AI agents and delegation

1. LAB, foundations/delegation_vs_automation_boundary_in_triads/FINDINGS.md, lines 20 to 24. Under full delegation the three node complex survives only for XOR and XNOR (84.0 percent), and is empty 72.3 percent of the time for AND and OR. Supervision ends at the baseline majority system. Full automation ends with the mediator alone as main complex in 100 percent of states. In silico, 90 systems. Lead: delegation, supervision, and automation produce different structures in the model.
2. LAB, foundations/delegation_chains_and_multi_hop_ai_agent_cascades/FINDINGS.md, lines 5, 29 to 33, 48 to 50. Architecture rules "are modelling choices". In the serial chain the human pair complex goes from present mass 1.0 to 0 as delegation goes from 0 to 1. Verification limits the AI share but the human pair still disappears at full delegation. In silico, 60 systems of four nodes.
3. LAB, foundations/delegated_autonomy_and_human_override_budget/FINDINGS.md, lines 14 to 18. Partial override, the file says, strengthens macro cooption rather than weakening it, and only a full override budget removes it (line 14). A single approver does not produce a human only complex (line 16). In silico, 90 systems.
4. LAB, submissions/misqe_delegation_triads/ARGUMENT.md. Marked "DRAFTED by Claude, 26 Oct 2026." P2: when the agent's output reaches a second person, the agent "becomes a third party whose rules both people face, and the vendor sets and changes those rules." FLAGS.md item 2 notes a conflict of interest because the evidence is Claude Code documentation and Claude drafted the analysis. Lead: this is the closest lab statement to Roger's triad of driver, agent, and other person.
5. LAB, submissions/cmr_algorithmacy/manuscript/INTRODUCTION_5C_v2.md, lines 15 to 16: every sentence is Claude's, marked for rewrite. Line 89 names "the triad of the person who prompts, the AI, and the person who checks or" (sentence continues). SOURCE.md, Part A: algorithmacy is "the competency required when two or more parties coordinate through an active, goal-pursuing algorithmic third party." Lead: a triad of prompter, AI, and checker resembles Roger's triad, with the other person left unspecified.

### 8.6 Phaedrus cards and the prior essay

1. LAB, submissions/dxd_foundation/literature/library/plato1925phaedrus.md and submissions/berthon_ethics_course/literature/cards/plato1914phaedrus.md. Both treat 274c to 276e, the Theuth and Thamus passage on writing. Neither mentions the chariot or the soul's horses. Both record the edition discrepancy: the XML header gives 1914 and volume 1, and the card title gives 1925 and volume 9.
2. Prior essay, 06_FINAL.md, line 52: "Plato describes a lover climbing from beautiful bodies to beauty itself, and a soul whose wing lifts it toward the gods (Plato, ca. 360 B.C.E./1999b, 246d; Plato, ca. 360 B.C.E./1999c, 211c)." The citation is to Jowett. Jowett, file line 185: "Now the use of the wing is to rise and carry the downward element into the upper world". Fowler, 246d: "The natural function of the wing is to soar upwards and carry that which is heavy up to the place where dwells the race of the gods." The prior essay's paraphrase fits both. Consistency note: this essay should quote Fowler with Stephanus loci, and if it refers to the prior essay's sentence it should say that sentence rests on Jowett.
3. Jowett difference. Jowett, file line 181: "The steeds of the gods are immortal, but ours are one mortal and the other immortal." Fowler, 246b: "one of the horses is noble and of noble breed, but the other quite the opposite in breed and character." The two translations differ on how the human horses are contrasted. Stage 2 may check the Greek if the difference matters.
4. Prior essay definition, line 136: "Cooptation is an arrangement that turns a person's own agency into a resource for coordination whose terms she does not set alone, and it does so by joining reasons, aspirations, rewards, and penalties so that refusing one of them costs her the others." Line 221: "Legibility concerns how a thing can be read. Algorithmacy concerns how a person acts within a relation that somebody else mediates". Lines 213 to 219 give three diagnoses: which mode is at work, whose leverage is in use, and governance tracking. Line 256 reports the model result and says the model "contains no reasons, threats, bribes, or consent." Consistency note: the prior essay treats cooptation as a compound of modes that can hold people even when benefits are real (line 173 to 175: "Mutual benefit does not make an arrangement cooptive, and it does not clear one either.").

## 9. Tensions and gaps

This section lays out tensions without deciding them and stops before criticism.

### 9.1 Candidate mappings of driver, agent, and other person

Roger's triad: "you the driver, the agent, and the other person". Plato's figure: one soul with a charioteer and two horses. The beloved is outside the soul and is the occasion of the struggle. The phrase "the other person" is kept unspecified, as the brief requires.

1. PROPOSAL, mapping A. Driver as charioteer, agent as one horse, other person as the other horse. This keeps three figures inside the chariot, but in Plato both horses belong to one soul, and the other person is not part of the lover's soul.
2. PROPOSAL, mapping B. Driver as charioteer, agent as the team or one horse, other person as the beloved toward whom the chariot moves. This places the other person outside the chariot, as the beloved stands outside the lover's soul, and it gives the other person a role as the one whose presence prompts the dynamic (254b).
3. PROPOSAL, mapping C. The agent as a horse that must be guided by word rather than whip, drawing on the good horse "guided only by the word of command and by reason" (253d). This is a loose analogy to instructing an agent, and it is not a claim about Plato.
4. PROPOSAL, mapping D. No fixed assignment: the essay uses the chariot as a picture of three parties who respond to one another, and says openly that Plato's three are parts of one soul. This avoids forcing Plato's figure onto three persons.
5. INFERENCE. A difficulty for every mapping: Plato's chariot is one soul, while Roger's triad has three parties, one of whom is an AI agent. The lab's misqe argument treats the agent as a third party whose rules both people face (submissions/misqe_delegation_triads/ARGUMENT.md, P2). That is a different grouping from a soul with three parts.

### 9.2 A shared aim beside struggle

1. INFERENCE. Roger says the dynamic is not a tension because everyone generally wants the same thing. Plato's struggle is between parts with opposed aims (254a to 254b). The departure should be stated plainly.
2. INFERENCE. Plato's text also has shared direction in places: the gods' teams are well matched (247b), the good horse willingly obeys (254c), and the philosophical pair live "a life of happiness and harmony here on earth" (256b). These are outcomes of discipline or divine nature, not a starting condition of shared aim among the horses.
3. INFERENCE. The beloved comes to love in return (255d), which is a mutual relation between two souls. Whether that mutuality can serve as a Platonic precedent for a shared aim is a question for Stage 3, and it should not be stated as Plato's view of the horses.

### 9.3 Shared aim beside opacity and cooptation

1. INFERENCE. Roger asks how the triad navigates opacity, cooptation, and the triad while generally wanting the same thing. The prior essay holds that mutual benefit does not clear an arrangement of cooptation (06_FINAL.md, lines 173 to 175). Lead: a shared aim among driver, agent, and other person would not by itself settle whether cooptation is present.
2. LAB lead. The lab models treat opacity as changing which complex is dominant (opacity FINDINGS.md, line 8), and the legibility study concludes that legibility alone does not preserve human agency (FINDINGS.md, line 18). These are in silico results about Boolean models.
3. INFERENCE. The vendor that sets and changes an agent's rules (misqe ARGUMENT.md, P2) is a party outside Roger's three. Whether it belongs in the account of cooptation is open.

### 9.4 Other gaps

1. The edition discrepancy between 1914 volume 1 and 1925 volume 9 is unresolved.
2. Translation choice: Fowler with Stephanus loci is the default; the prior essay used Jowett.
3. No secondary scholarship on the chariot is in the dossier.
4. The lab has no file on the chariot; code search for "chariot" returned 0.
5. Several lab memos are AI drafted and await Roger's ruling.

### 9.5 Stage 2 verification targets

1. Check the Fowler edition statement against a printed Loeb volume, without assuming either the TEI header or the Hopper page.
2. Confirm that the 45 sections 246a to 254e and the context ranges are cited with correct loci, and check the 254c "fail" wording against a printed edition if quoted.
3. Compare Fowler and Jowett on 246a to 246b, where Jowett says one mortal and one immortal horse.
4. Confirm the prior essay's 246d citation and its Jowett basis.
5. Recheck the asymmetric cooption figures against results/summary.json, including the mismatches listed in 8.4.
6. Check whether any secondary source on the charioteer as reason is needed, and flag it if it is weak.
7. Check the status of pull request 1899 before any reference to the prior essay.
8. Confirm AI drafted flags on the submission memos.

## 10. Essay-mode source-quality list

| Source | Access | Quality note |
|---|---|---|
| Fowler Phaedrus reading text | Full text, Stephanus marked | Primary; edition year and volume unresolved |
| Perseus XML | Full text | Source of record for notes and edition header |
| Jowett Phaedrus | Full text, no Stephanus numbers | Comparison only |
| Prior essay 06_FINAL.md | Full text | Unmerged PR 1899 |
| Lab studies | Full text at pinned commit | In silico; scope limits |
| Lab submission memos | Full text | AI drafted; awaiting Roger's ruling where marked |
| Lab Phaedrus cards | Full text | Writing passage only |
| Secondary scholarship on the Phaedrus | Not held | Gap |
