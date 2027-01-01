# Stage 3 Algorithmacy Analysis: Phaedrus Chariot and AI Agents

Project: phaedrus-chariot-ai-agents
Mode: essay (Substack essay for readers who use AI agents)
Effort: full
Stage: 3 (Algorithmacy Theorist), December 27, 2026 (America/New_York)
Lab commit verified: rogerSuperBuilderAlpha/algorithmacy-lab, branch contrib, commit f3dc35a06f63029079c8ac039744085c022397e7

## 1. Definitions Used

QUOTE. Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory. (Roger Hunt, December 19, 2026 formulation.)

QUOTE. Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text. (Roger Hunt, December 19, 2026 formulation.)

QUOTE. Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform. (Roger Hunt, December 19, 2026 formulation.)

QUOTE. The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative. (Roger Hunt, December 19, 2026 formulation.)

QUOTE. Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory. (Roger Hunt, December 19, 2026 formulation.)

QUOTE. Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation. (Roger Hunt, December 19, 2026 formulation.)

QUOTE. Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem. (Roger Hunt, December 19, 2026 formulation.)

INFERENCE. The seven definitions name the three conditions but do not say which adjective belongs to which condition. Reading the adjectives in the order given, I take the first adjective of each definition as phenomenological (ostensive, symbolic, opaque), the second as cognitive (parochial, representational, cooptive), and the third as coordinative (directly dyadic, moderated dyadic, irreducible triadic). The cooptation essay, which is an unmerged draft used here only for consistency, says the three words describe how an environment appears to people, how they think within it, and how they act together there (local file /workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md, line 191). That sentence fits this reading and does not state it. The alignment is therefore my reading, and Roger should confirm it.

INFERENCE. The numeracy definition means that users of AI agents do not lose literacy and do not stack a new skill on top of it. Their literate habits refactor inside a new coordinative structure. Stage 2 dropped Peters et al. (2006) and Reyna and Brainerd (2023) from its source list, so the essay should cite them only as part of Roger's formulation unless a later stage verifies them.

## 2. Lab Grounding, Verified Paths, and Scope Limits

LAB. All repository checks used the GitHub connector on rogerSuperBuilderAlpha/algorithmacy-lab, branch contrib, commit f3dc35a06f63029079c8ac039744085c022397e7. Nothing was cloned, and dissertation/ was not touched. CLAUDE.md states the dissertation spine: algorithmacy fills a real gap, integrated information (Φ, borrowed from IIT 4.0) is a principled tool for exploring whether a coordination form is irreducible, and the argument should stay modest about what is proven.

LAB. OVERVIEW.md states: "Everything is in-silico: evidence about Boolean models of coordination, not measurements of organizations." org_frontier/essays/studying_algorithmacy.md (lines 139 to 141) adds: "The verdicts are in-silico. They are exact Φ on small Boolean models of coordination, so they are evidence about the models. A validation gap separates them from claims about real organizations, and computing harder never closes it."

LAB. Among the lab files read for this stage, org_frontier/essays/literacy_or_algorithmacy.md (lines 238 to 243) says the claim is not that a delivery platform is "literally conscious, or that organizations have minds," and org_frontier/essays/committed_determination_synthesis.md (lines 80 to 81) says Φ is used "strictly as a structural-irreducibility statistic, with no consciousness claim." This analysis follows that limit. It makes no claim about consciousness.

LAB. org_frontier/essays/literacy_or_algorithmacy.md (lines 140 to 142) says the vocabulary of algorithmic literacy "treats the algorithm as a medium to be read. It puts a person on one side and a system on the other, and asks whether the person understands what the system is doing to them." Lines 162 to 164 define algorithmacy as "the integrated competence through which a worker coordinates with another human through an algorithmic third party that interprets both sides and commits determinations neither side controls." Line 182 says: "You cannot tell whether a situation is dyadic or triadic by looking at it. The surface lies."

LAB. org_frontier/essays/studying_algorithmacy.md (lines 133 to 135) states: "A coordination form demands algorithmacy if and only if every party is bound into a single irreducible joint determination. The number of parties is not the variable. The irreducibility of the joint determination is." submissions/triadic_reduction/ARGUMENT.md (line 51) says that of org_frontier/STRUCTURAL_FINDINGS.md lines 65 to 68, only "The number of parties is not the variable" may be quoted, because the rest was written under a superseded rule. submissions/triadic_reduction/ARGUMENT.md carries no AI drafted marker; its header describes it as synthesized on 2026-09-24 from three reconstructions.

LAB. org_frontier/essays/committed_determination_synthesis.md (lines 15 to 24) defines a committed determination by construction: the mediator reads more than one party jointly, and each party acts on what it commits. It then asks when committed construction produces an irreducible structure and answers "not always, and not obviously" (line 21). The same file records that "a documented 40% of the mock arrangements flip verdict under a defensible re-encoding" (lines 79 to 80, repeated at line 170). That rate concerns the field protocol's mock cases, not the studies below.

INFERENCE. These passages set the rule for this essay. An agent whose output reaches another person creates an occasion for a triad. Whether the three parties form one irreducible joint determination is a further condition, and it may or may not hold.

LAB. Seven computational studies were checked against their primary results/summary.json files at commit f3dc35a06f63029079c8ac039744085c022397e7. Each models three Boolean nodes: a worker W, a mediator S, and a counterpart C.

LAB. foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/results/summary.json (Wave 191, 90 rows). On the direct path, at tau = 0 the complex is {W, C} in every gate, with mean E_pi_phi_s = 0.0000 and mean actual_share_H = 1.0000. Mean E_pi_phi_s peaks at tau = 0.8 (0.1560) and falls to 0.0974 at tau = 1. At tau = 1 the result depends on the mediator's rule: AND and OR leave empty complex mass 0.83625, MAJORITY leaves 0.655, and XOR and XNOR hold {W, S, C} at 0.905. Full mediation therefore does not always produce a triadic complex.

LAB. foundations/algorithmic_opacity_and_human_observability_in_triads/results/summary.json (Wave 195, 90 systems). All three opacity regimes lower the mediator's mean causal share alpha_S from 0.352134 at level 0, to 0.277849 (output noise), 0.336245 (asymmetric transparency), and 0.217112 (mutual black box) at level 1. Under asymmetric transparency, the clearer human's mean share rises from 0.323933 to 0.357502, and the blurred human's mean share falls from 0.323933 to 0.306254. In this model opacity lowers the mediator's share and shifts share between the two humans.

LAB. foundations/explainability_disclosures_and_legibility_illusion_in_triads/results/summary.json (Wave 183, 90 rows). Under performative legibility, mean actual_share_H falls from 0.6543 at x = 0 to 0.5306 at x = 1, and mean E_pi_phi_s at x = 1 is 0.0906. Under mechanism simplification, mean actual_share_H moves from 0.6543 to 0.6666, and mean E_pi_phi_s at x = 1 is 0.1414. Under legibility plus direct coupling, mean actual_share_H rises to 0.8520 and mean E_pi_phi_s falls to 0.0000.

LAB. foundations/asymmetric_cooption_phase_diagram/results/summary.json (50 rows). All 18 unilateral rows have macro_triad_WSC_mass = 0 and E_pi_phi_s_micro = 0, and 11 of 32 bilateral rows have macro_triad_WSC_mass = 0. Those 11 rows are AND at (0.25, 0.25), (0.25, 0.5), (0.5, 0.25), (0.5, 0.5), and (0.75, 0.75), and XOR at (0.25, 0.25), (0.25, 0.5), (0.25, 0.75), (0.5, 0.25), (0.5, 0.5), and (0.75, 0.25). AND at (0.75, 1.0) has macro_triad_WSC_mass = 0.852918, and AND at (1.0, 1.0) has 0.16375. XOR at (1.0, 1.0) has 0.905, XOR at (0.5, 0.75) has 0.708878, XOR at (0.75, 1.0) has 0.358628, and XOR at (0.75, 0.75) has 0.2003. These values come from results/summary.json, not from the four diverging lines in the study's FINDINGS.md. Two humans can both feed the mediator and still fall outside a triadic complex.

LAB. foundations/delegation_vs_automation_boundary_in_triads/results/summary.json (90 systems), at a = 1. Under supervision, {W, C} is 0.259767 and {W, S, C} is 0.740233 for every gate, with alpha_S = 0.39123. Under full delegation, EMPTY is 0.72345 for AND and OR and 0.744893 for MAJORITY, while {W, S, C} is 0.839849 for XOR and XNOR; alpha_S is 0.42267 for AND and OR. Under full automation, the complex is {S} at 1.0 for every gate, alpha_S is 0.65492, and P(W = C) is 0.905. The agreement figure was rechecked: in that regime both humans follow the mediator, so they agree often while neither belongs to the complex. Agreement between the humans is therefore not evidence of a triad.

LAB. foundations/delegated_autonomy_and_human_override_budget/results/summary.json (Wave 154, 90 rows). Under asymmetric single approver, {W, C} is 0 at every override level u, and at u = 1 mean actual_share_W is 0.4113 and mean actual_share_C is 0.2666. Under symmetric human on the loop override, {W, C} reaches 1.0000 at u = 1. Under veto only override, {W, C} stays 0, and at u = 1 both mean shares are 0.2847.

LAB. foundations/intent_specification_and_idempotent_integration_in_triads/results/summary.json (Wave 190, 90 systems) models the two competencies. The study calls the second competency "idempotent integration." In the intent specification regime, mean E_pi_phi_s rises from 0.07681 at c = 0 to 0.10717 at c = 1, mean {W, S, C} rises from 0.1476 to 0.6595, mean {W, C} falls from 0.7808 to 0.2828, and mean actual_share_H falls slightly from 0.6654 to 0.6459. For XOR and XNOR in that regime, mean E_pi_phi_s peaks at c = 0.4 (0.1150) and ends at 0.0730. In the idempotent integration regime, mean actual_share_H rises from 0.6654 to 0.7854, {W, C} reaches 1.0000 from c = 0.6, and mean E_pi_phi_s falls to 0.0000 at c = 1. In the joint regime, mean actual_share_H rises to 0.7340 and mean E_pi_phi_s also ends at 0.0000.

INFERENCE. Wave 190 gives a result that cuts against a simple reading of the competencies. In the model, intent specification strengthens the mediated triad, and idempotent integration moves causal share to the humans and returns the complex to the human pair. The study does not model what a person writes in a prompt or how a person reads an output. Its competency parameter is a change in noise or in how much the humans rely on their own state.

LAB. foundations/delegation_chains_and_multi_hop_ai_agent_cascades/FINDINGS.md was not checked against its results file in Stage 2, so this analysis uses none of its figures.

LAB. Five submission memos at this commit carry AI drafted markers and await Roger's ruling: submissions/misqe_delegation_triads/ARGUMENT.md, submissions/orgsci_agency_triad/ARGUMENT.md, submissions/ilpc2027_cooptation_control/ARGUMENT.md, submissions/sase2027_platform_cooptation/ARGUMENT.md, and submissions/cmr_algorithmacy/manuscript/INTRODUCTION_5C_v2.md. submissions/misqe_delegation_triads/ARGUMENT.md (P2) says an agent whose output reaches a second person "becomes a third party whose rules both people face, and the vendor sets and changes those rules." That memo is an internal lead, not a published source. submissions/dxd_animation/MODEL.md marks its definitions of idempotent interpretation and governance tracking as drafted.

INFERENCE. The lab results contain tensions. In the asymmetric cooption study, cooption means that the mediator's feedback is captured for one party while the other is excluded from the complex. In Roger's account, cooptation runs on the agency of the person it holds. In the opacity study, opacity lowers the mediator's causal share. These models sharpen questions about rules and asymmetry. They do not show how real AI agents behave.

## 3. Essay Mode Analysis: The Phaedrus Chariot Under Algorithmacy

### 3.1 Chosen Mapping and Justification

PROPOSAL. The essay should use Mapping D as Stage 1 section 9.1 defines it: no fixed assignment. The essay uses the chariot as a picture of parties whose movements are coupled, and it says openly that Plato's charioteer and two horses are parts of one soul. Roger's three parties keep Roger's own names: the user, whom he calls the driver, the AI agent, and the other person. The word driver is Roger's name for the user. It does not identify the user with Plato's charioteer.

PROPOSAL. Mapped: the relation of coupled movement. In the allegory, a pull on one part moves the others (254a, 254c). In the essay, what the user asks, what the agent produces, and how the other person responds each change the others' next move. Unmapped: the charioteer, the good horse, the bad horse, the beloved, the wings, and the ascent. None of these is assigned to the user, the agent, or the other person.

INFERENCE. Mapping A puts the other person inside the user's soul and invites a reading in which one party is the bad horse (253e). That conflicts with Roger's statement that the parties generally want the same thing. Mapping B puts the other person in the beloved's place. The beloved is the object of the lover's desire (254a to 254b), so that assignment suggests a romantic counterpart and narrows the other person, whom Roger left general. Mapping B also makes the agent one of the horses, which are parts of the driver's soul and pull the chariot. Mapping C treats the agent as the obedient horse guided "only by the word of command and by reason" (253d), which returns to a dyad of user and agent and leaves out the other person.

INFERENCE. Mapping D, kept as no fixed assignment, avoids these problems. Its cost is that the essay cannot lean on the details of the horses or the beloved, and it should say so.

PROPOSAL. The other person stays general: a colleague, client, editor, student, reviewer, or anyone else who receives or acts on the agent's output. The essay should not describe the other person through the beloved.

### 3.2 The Departure from Plato

SOURCE. Socrates introduces the chariot as a figure for one soul: "We will liken the soul to the composite nature of a pair of winged horses and a charioteer" (Plato, 1914, 246a). Human souls are mixed: "one of the horses is noble and of noble breed, but the other quite the opposite in breed and character. Therefore in our case the driving is necessarily difficult and troublesome" (246b). The good horse "needs no whip, but is guided only by the word of command and by reason" (253d), and the bad horse is "hardly obedient to whip and spurs" (253e).

SOURCE. At the sight of the beloved, the bad horse "springs wildly forward," forcing the other two toward the beloved (254a). The charioteer and the good horse resist "terrible and unlawful deeds" (254b). After the pull back, the bad horse recovers "from the pain of the bit and the fall" (254c; the printed page 497 reads "fall," while the digital text reads "fail"). After repeated painful force, the bad horse is "humbled" and "overwhelmed with fear" (254e).

SOURCE. Later in the dialogue, Socrates says that he and Phaedrus "chanted a sportive and mythic hymn" to Love (265c). The phrase describes the palinode as a whole, and the chariot belongs to that speech. It is not a remark about the chariot figure alone.

SOURCE. Zaborowski (2018, pp. 167, 189 to 190, FULL TEXT READ) says the three figures are "almost unanimously and too often" read as reason, spirit, and appetite, and argues that this reading is fragmentary. Belfiore (2006, ABSTRACT ONLY) reads the myth through dance imagery and the unruly horse's resemblance to a satyr and to Socrates. Bryan (2013, FULL TEXT READ) reports Werner's (2012) view that Plato's philosophical myths guide how they are to be read.

INFERENCE. Plato's allegory is a struggle inside one soul between parts with opposed aims, and it ends when force humbles the bad horse. Roger's application is a dynamic among three parties who generally want the same thing. The essay should state this departure plainly and should not attribute the cooperative reading, AI agents, or platforms to Plato.

SOURCE. At 255d the beloved is "in love, but he knows not with whom" and "he sees himself in his lover as in a mirror, but is not conscious of the fact." At 255e he calls his feeling friendship. The gods' chariots have "well matched horses" that "obey the rein" (247b), and the disciplined pair live "a life of happiness and harmony here on earth" (256b).

INFERENCE. The beloved's returned love is a mutual relation between two souls, and it comes with the beloved's uncertainty about its source. It is not a precedent for a shared aim among the parts of the chariot, and it should not be used to place the other person in the beloved's role. The aligned moments at 247b and 256b belong to divine nature or to discipline, not to a starting condition of shared aim.

SOURCE. Stage 2 ran 18 searches and found no use of the Phaedrus chariot allegory for AI. Talks, podcasts, and non English sources were not searched systematically, so the essay should not call the application new without that caveat. Kitzinger (2024, FULL TEXT READ) argues that the Phaedrus analogy for LLMs, meaning the writing analogy, is "substantially misplaced." The article does not discuss the chariot.

### 3.3 The Tool and Coworker Pictures

SOURCE. Anthony, Bechky, and Fayard (2023, ABSTRACT ONLY) note that AI can be read as a tool or as a medium, and they propose treating it as a counterpart in a system of work. In an experiment with N = 778, presenting an LLM as a teammate rather than a tool increased trust and positive sentiment (Flathmann et al., 2025, ABSTRACT ONLY). Across three studies, the teammate label was associated with higher AI mind perception (Harris-Watson et al., 2026, ABSTRACT ONLY). Changing a conversational agent's metaphor without changing its behavior changed user evaluations (Khadpe et al., 2020, ABSTRACT ONLY). Baird and Maruping (2021, ABSTRACT ONLY) focus on "the human-agentic IS artifact dyad as the elemental unit of analysis."

INFERENCE. The tool picture and the coworker picture each place the user opposite one counterpart. I read both as dyadic framings that fit the coordinative condition of literacy, a moderated dyad. This is an inference. Neither picture is literacy itself, and literacy also covers reading and writing that have nothing to do with AI.

INFERENCE. When an agent's output reaches another person, a third party enters the arrangement. That is the occasion for asking whether the arrangement is triadic. It does not settle the question, because the number of parties is not the variable (org_frontier/essays/studying_algorithmacy.md, lines 133 to 135).

SOURCE. Hancock, Naaman, and Levy (2020, ABSTRACT ONLY) define AI mediated communication as interpersonal communication in which an intelligent agent modifies, augments, or generates messages on behalf of a communicator. In two randomized experiments (n = 1,036), smart replies improved efficiency and positive evaluations by partners, yet people were evaluated more negatively when suspected of using algorithmic responses (Hohenstein et al., 2023, ABSTRACT ONLY). Elish (2019, FULL TEXT READ) shows that responsibility can be misattributed to a human who had limited control over an automated system.

INFERENCE. The Hohenstein et al. (2023) result concerns smart replies, not multi step agents. It shows that a recipient's suspicion of algorithmic help can change how the recipient judges the sender. Whether the same effect holds for agents that act between two people is an open question. The finding does not show that the arrangement is an irreducible triad.

### 3.4 Opacity, Cooptation, and Irreducibility Under a Shared Aim

INFERENCE. Roger asks how the three parties reckon with opacity, cooptation, and the triad when they generally want the same thing. Conflict is not required for any of the three. Each can be present in a cooperative arrangement, and none follows automatically from the presence of an agent.

INFERENCE. Opacity. Neither human sees the model's internals or the vendor's changes to the agent. The two humans also see different things: the user sees the prompt and the rejected drafts, and the other person sees the output that arrives.

LAB. In foundations/algorithmic_opacity_and_human_observability_in_triads/results/summary.json, asymmetric transparency raises the clearer human's mean causal share from 0.323933 to 0.357502 and lowers the blurred human's from 0.323933 to 0.306254.

INFERENCE. The model suggests that unequal visibility can shift causal share between two humans. It does not measure visibility between a user and another person, so the link to the essay's case is an analogy.

SOURCE. Cooptation in the sources. Selznick (1949, p. 13, FULL TEXT READ) defines cooptation as "the process of absorbing new elements into the leadership or policy-determining structure of an organization as a means of averting threats to its stability or existence." Stage 2 records from the abstract of Watkins and Stark (2018, FULL TEXT READ) that in the Möbius form firms co opt external assets unsecured by alliances. Stage 2 records that Stark and Pais (2020, p. 56, note 22, FULL TEXT READ) quote eBay sellers' fear that one evaluation too many might trigger a status downgrade. Stark and Vanden Broeck (2024, FULL TEXT READ, read in the earlier cooptation stage) is the source Roger names for the Möbius form.

SOURCE. Cooptation in Roger's essay. The cooptation essay, an unmerged draft used here only for consistency, proposes that cooptation is "an arrangement that turns a person's own agency into a resource for coordination whose terms she does not set alone," by joining reasons, aspirations, rewards, and penalties so that refusing one costs the others (local file /workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md, line 136). It names three conditions: conversion, joinder, and retained terms (line 138). It also says: "Mutual benefit does not make an arrangement cooptive, and it does not clear one either" (line 175).

PROPOSAL. In this essay, cooptation means the sense in Roger's cooptation essay. An AI agent arrangement is cooptive when it runs on what the user and the other person do for their own reasons, joins benefits and costs so that refusing one part costs the others, and leaves the terms with someone who is not the two humans. Shared benefit does not decide the question either way.

INFERENCE. The vendor and the three parties. Stage 1 section 9.3 asked whether the vendor that sets and changes an agent's rules belongs in the account. I propose that the vendor is not one of Roger's three parties. It matters as the party that may hold the retained terms, because it sets defaults, autonomy modes, and the rules for when the agent asks or proceeds. The three parties can share an aim while the terms of their coordination are set outside them. Whether a vendor of an AI agent holds terms in the way a platform operator does is not shown by any source in this dossier, so the essay should present it as a question.

INFERENCE. A shared aim does not remove cooptation, because cooptation in this sense runs on what people do for their own reasons. It also does not establish cooptation. The essay should describe cooptation as possible in a cooperative agent arrangement and should name the conditions that would have to be checked.

INFERENCE. Irreducibility. Mediation by an agent is the occasion for a triad. The triad is irreducible only if the three parties are bound into one joint determination that cannot be split without loss.

LAB. The nulls show that this condition can fail. In foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/results/summary.json, AND and OR leave empty complex mass 0.83625 at tau = 1. In foundations/asymmetric_cooption_phase_diagram/results/summary.json, 11 of 32 bilateral rows have macro_triad_WSC_mass = 0. In foundations/delegation_vs_automation_boundary_in_triads/results/summary.json, full delegation leaves EMPTY at 0.72345 for AND and OR.

INFERENCE. The essay should therefore say that an agent between two people may form an irreducible triad, and that whether it does depends on how the agent combines what the two humans do and on whether the humans can reach each other directly. It should not say that every output reaching a second person makes an irreducible triad.

LAB. In foundations/explainability_disclosures_and_legibility_illusion_in_triads/results/summary.json, performative legibility lowers mean actual_share_H from 0.6543 to 0.5306, while legibility plus direct coupling raises it to 0.8520 and brings mean E_pi_phi_s to 0.0000.

INFERENCE. In that model, an explanation alone does not restore the humans' share, and a direct link between the humans does. This fits Roger's statement that algorithmacy is not legibility. It is a result about Boolean models.

INFERENCE. The numeracy model applies here. A user who reads an agent's fluent output as a text to check for accuracy uses a literate competency. Algorithmacy asks the user to specify intent for a mediator and to read outputs whose source may be the user, the other person, or the agent's rules.

### 3.5 Concrete Cases: Literacy Framing Beside Algorithmacy Framing

PROPOSAL. Stage 4 should present three everyday cases that keep the other person general and set a literacy framing beside an algorithmacy framing.

PROPOSAL. Case 1: a proposal or email drafted with an agent and sent to another person. Under a literacy framing, the user checks the draft for accuracy and tone and sends it. Under an algorithmacy framing, the user asks what the draft commits the user to, how the other person may read it if the other person suspects agent help, and whether the draft's framing came from the user's intent or from the agent's defaults. The suspicion point is a question raised by Hohenstein et al. (2023), not an established effect for agents.

PROPOSAL. Case 2: work produced by an agent and handed to a colleague for review. Under a literacy framing, the user checks the output and passes it on. Under an algorithmacy framing, the user asks whose standards the output follows, what the colleague must now check, and who answers if the output fails. Elish (2019) describes responsibility falling on a human with limited control.

LAB. In foundations/delegated_autonomy_and_human_override_budget/results/summary.json, asymmetric single approver control leaves {W, C} at 0 at every u, with mean actual_share_W 0.4113 and mean actual_share_C 0.2666 at u = 1.

INFERENCE. Case 3: a meeting summary or triaged inbox produced by an agent from another person's words. Under a literacy framing, a summary is shorter text. Under an algorithmacy framing, the user asks what the summary left out or added, and whether the other person would recognize the commitments it lists. If the other person also uses an agent, each side may be reading the other's agent. Whether any of these cases is irreducible is a question for each case.

### 3.6 Practical Application: What an AI Agent User Can Notice and Do

SOURCE. The cooptation essay defines the competencies: "Intent specification means stating a purpose so that it survives a system that accepts only certain signals. Idempotent interpretation means reading scores and outcomes steadily across repeated encounters, so that a shift in the rule can be told apart from noise" (local file /workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md, line 191).

LAB. submissions/dxd_animation/MODEL.md (lines 115 to 116) records Roger's 10 October wording: idempotent interpretation is to "interpret idempotent outputs to determine the variable inputs," and intent specification is to "specify intent so that those one is coordinated with have an easier time tracing back, which is distinct from prompting." Lines 132 to 135 gloss intent specification as fixing what one means so that the intermediary and the counterpart can trace a result back to it. The gloss of idempotent interpretation at lines 119 to 121 is marked drafted.

PROPOSAL. This essay uses the cooptation essay's definitions, because that essay is Roger's latest treatment. It adds the lab's point that intent specification is distinct from prompting because the specification is read by the agent and by the other person. The two sources put idempotent interpretation differently. The October wording reads steady outputs to find the inputs that vary. The cooptation essay reads outcomes steadily across encounters to tell a shift in the rule from noise. Both ask the reader to separate what holds steady from what changes.

PROPOSAL. Practice 1 (intent specification). State limits as well as goals. Say what the agent must not decide, what the other person should decide, and where the agent should stop and ask. This follows the definition of stating a purpose that survives the system, and it is distinct from prompting because the other person will read the result.

LAB. Practice 1 has no direct support from lab results. In foundations/intent_specification_and_idempotent_integration_in_triads/results/summary.json, the intent specification regime raises mean {W, S, C} from 0.1476 to 0.6595 and slightly lowers mean actual_share_H from 0.6654 to 0.6459. The parameter there is mediator noise, not the content of a specification, so the result neither supports nor refutes this practice.

PROPOSAL. Practice 2 (intent specification). Include the other person in the specification. Before sending an output, consider how it will read to someone who did not see the prompt or the drafts, and say in the specification what the other person needs in order to trace the result back to the user's intent.

INFERENCE. Practice 2 has no direct lab support. It rests on the lab's gloss that a specification is read by two audiences (submissions/dxd_animation/MODEL.md, lines 132 to 135).

PROPOSAL. Practice 3 (idempotent interpretation). Read the output across repeated encounters. Ask the agent again, vary the wording, or compare later outputs, and see whether the commitment stays the same. Use those comparisons to tell a shift in the agent's rules apart from ordinary variation. Treat a fluent explanation as one more output to read, not as verification.

LAB. Practice 3 has indirect support from foundations/explainability_disclosures_and_legibility_illusion_in_triads/results/summary.json, where performative legibility lowers mean actual_share_H from 0.6543 to 0.5306. No lab study tests repeated reading of agent outputs.

PROPOSAL. Practice 4 (a structural move, not a competency). At a decision that commits money, trust, or scope, check the main terms directly with the other person, outside the agent. This is not idempotent interpretation. It changes the coordination by adding a channel that does not pass through the agent.

LAB. Practice 4 draws on foundations/explainability_disclosures_and_legibility_illusion_in_triads/results/summary.json, where legibility plus direct coupling raises mean actual_share_H to 0.8520 and brings mean E_pi_phi_s to 0.0000.

INFERENCE. In this model, direct coupling between the humans dissolves the triad. Practice 4 is therefore a way to step out of a mediated triad when the stakes justify it, not a way to practice algorithmacy inside one. The essay should say this.

PROPOSAL. Practice 5 (governance tracking, the analytic stance). Notice changes in the agent's behavior over time, such as fewer clarifying questions, larger unprompted steps, or a changed tone, and ask whether a vendor changed the rules that both humans face.

INFERENCE. Practice 5 has no support from the lab results checked here. Its basis is the definition of governance tracking as the analytic stance, and the AI drafted memo submissions/misqe_delegation_triads/ARGUMENT.md (P2), which says the vendor changes the agent's rules.

PROPOSAL. Practice 6 (governance tracking, cooptation check). Ask what refusing the agent's format, recommendation, or workflow would cost the user or the other person, and who sets those terms. A costly refusal is a sign to investigate joinder and retained terms. It is not proof that the arrangement is cooptive, and an easy refusal is not proof that it is not.

INFERENCE. Practice 6 has no support from the lab results. It follows the cooptation essay's test, which asks what refusing one part would cost and whether the person keeps a standing that the other side does not price (local file /workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md, line 175).

## 4. What Algorithmacy Should Integrate, Revise, or Reject

PROPOSAL. Integrate from the Phaedrus the picture of coupled movement, in which a pull on one part moves the others (254a, 254c), without assigning Plato's figures to the three parties. Integrate the findings that framing changes trust and evaluation (Flathmann et al., 2025; Harris-Watson et al., 2026; Khadpe et al., 2020), the suspicion result for smart replies (Hohenstein et al., 2023), and the moral crumple zone (Elish, 2019).

PROPOSAL. Revise Plato's struggle inside one soul into a dynamic among three parties who generally want the same thing, and state the revision as Roger's application. Revise the dyadic unit of Baird and Maruping (2021) by asking, when an output reaches a second person, whether the arrangement is an irreducible triad.

PROPOSAL. Reject the claim that an agent between two people is always an irreducible triad. Reject the tool and coworker pictures as sufficient accounts of agent use that reaches another person, while allowing that they may fit solitary use. Reject the view that explanations alone settle a triadic problem. Reject any use of the bad horse as a picture of the agent or the other person.

## 5. Comparative Table Draft

PROPOSAL. The table sets a literacy framing of agent use beside an algorithmacy framing. Calling the tool and coworker pictures literacy framings is an inference (Section 3.3). The condition rows follow my reading of the alignment in Section 1. The table describes framings, not findings.

| Dimension | Literacy framing of agent use | Algorithmacy framing |
|---|---|---|
| Unit attended to | The user and the agent, often pictured as a tool or a coworker | The user, the agent, and the other person, checked for whether they form one joint determination |
| Phenomenological condition | Symbolic: the output is read as text | Opaque: the source of an output and the agent's rules are hidden, and the two humans see different things |
| Cognitive condition | Representational: the output is taken to represent the user's intent | Cooptive: the arrangement may run on both humans' own effort on terms set elsewhere |
| Coordinative condition | Moderated dyadic: the user works with the agent | Triadic: mediation is the occasion, and irreducibility may or may not hold |
| The other person | A recipient of the finished text | A party whose response feeds back into the next move |
| What can go wrong | Inaccurate or poorly worded text | Misread commitments, suspicion of agent help, responsibility placed on a human with limited control, possible cooptation |
| What fixes problems in this framing | Checking and editing the text; explanations of the agent's reasoning | No single fix; specify intent for both audiences, read outputs steadily, track who sets the terms, and check directly with the other person when stakes are high |
| Competencies | Reading and writing | Intent specification and idempotent interpretation |
| Analytic stance | Deconstruction | Governance tracking |
| Record of thought | Text | The platform |

## 6. Propositions and Open Formal and Empirical Questions

PROPOSAL. Proposition 1. When an AI agent's output reaches another person, mediation is an occasion for a triad. Whether the arrangement is irreducible depends on how the agent combines what the humans do and on whether the humans can reach each other directly.

PROPOSAL. Proposition 2. In an agent arrangement between two humans, unequal visibility into prompts, drafts, and defaults may shift effective influence toward the human who sees more.

PROPOSAL. Proposition 3. Shared benefit neither shows nor rules out cooptation in an agent arrangement. The check is whether the arrangement runs on the humans' own agency, joins benefits and costs, and leaves the terms with a party such as the vendor.

PROPOSAL. Proposition 4. Explanations of an agent's reasoning do not by themselves change who steers. A direct check between the two humans can change the structure, and in the models it dissolves the triad.

INFERENCE. Open questions. Does the suspicion result for smart replies extend to multi step agents acting between two people? How often do users notice that a vendor changed an agent's behavior? Can a four node Boolean model add a vendor rule node to the three node model? Can the 40 percent encoding sensitivity recorded in org_frontier/essays/committed_determination_synthesis.md (lines 79 to 80) be reduced for agent workflows? Does Roger confirm the alignment of adjectives to conditions in Section 1?

## 7. Theoretical Risks and Steelmanned Objections

PROPOSAL. Objection 1, from a classical philologist. The chariot is a figure for one soul in conflict, and using it for three cooperating parties repeats the loose use of the Phaedrus that Kitzinger (2024) criticizes. Answer: concede the point about Plato. State that the allegory is a struggle inside one soul, and that 265c calls the palinode a sportive and mythic hymn. Use Mapping D, which assigns none of Plato's figures to the three parties, and present the chariot as a picture of coupled movement.

PROPOSAL. Objection 2, from a human and computer interaction researcher. Tool and teammate framings work for many tasks, and Shneiderman (2020, ABSTRACT ONLY) aims at high human control with high automation. Answer: agree that these framings may fit solitary use. When an output reaches another person, they leave out that person, and the question of a triad arises. The essay should not claim that the triad is always irreducible.

PROPOSAL. Objection 3, from an organization theorist. Calling convenient agent use cooptation stretches Selznick (1949) and the platform accounts. Answer: the essay does not claim that every agent arrangement is cooptive or wrong. It uses Roger's three conditions, conversion, joinder, and retained terms, and treats a costly refusal as a reason to investigate.

PROPOSAL. Objection 4, from a formal methods reader. The Boolean models are small, the encoding of mock cases flips 40 percent of verdicts, and Φ comes from a theory of consciousness. Answer: state that the results are in silico, that Φ measures causal irreducibility, and that no claim about consciousness is made. Use the models to frame questions, including their nulls.

INFERENCE. Two risks remain. The essay could collapse algorithmacy into legibility by advising readers to understand the agent better. It could also slip into media determinism by suggesting that agents replace writing. The numeracy model rules out the second.

## 8. Section by Section Blueprint for Stage 4 (Research Writer)

PROPOSAL. Title: a plain title without a subtitle, in Roger's authorial "I."

PROPOSAL. Section 1. Open with a scene in which an agent's output reaches another person. Present the tool and coworker pictures with the verified HCI findings, and introduce Roger's triad.

PROPOSAL. Section 2. Present the chariot (246a to 254e, Fowler 1914, with "fall" at 254c). Use Mapping D as no fixed assignment. State the departure from Plato, note that 265c refers to the palinode, and include the prior use caveat and Kitzinger's (2024) caution.

PROPOSAL. Section 3. Introduce the three modes and the numeracy model. Explain opacity, cooptation in Roger's sense, the vendor as a possible holder of retained terms, and irreducibility as a condition that may fail.

PROPOSAL. Section 4. Explain that algorithmacy is not legibility, using the in silico results with full paths, scope limits, and nulls.

PROPOSAL. Section 5. Give the three cases and the comparative table.

PROPOSAL. Section 6. Give the six practices, with Practice 4 described as a structural move and Practice 6 as a prompt to investigate.

PROPOSAL. Section 7. Address the objections briefly and close on the third party and the conditions that decide whether a triad is irreducible.
