# Stage 3 Algorithmacy Analysis: Algorithmacy in Corporate Transactions (Top-to-Bottom Redo)

- Project: jms-corporate-transactions-redo
- Mode: paper (top-to-bottom redo for Journal of Management Studies Special Issue "Corporate Transactions in the Age of AI", deadline June 1, 2027)
- Effort: full
- Stage: 3 (Algorithmacy Theorist)
- Date: December 31, 2026 (America/New_York)
- Content baseline: source/roger_rewrite.txt (SHA-256 108b58029163c958f008bde53640009b098c39628f7ffa92e68e434455c361ed)
- Contracts: JMS_STYLE_GUIDE.md (96eefaa5), DIAGNOSIS.md (e775df50), ARCHITECTURE.md (Section 3.3 paper column, Section 4.4, lines 423 to 429)
- Prior Stage 3 consulted for cut audit only (never cited): /workspace/jms-ai-corporate-transactions-paper/pipeline/03_ALGORITHMACY_ANALYSIS.md (2abad661)
- Lab audit reference: rogerSuperBuilderAlpha/algorithmacy-lab commit 1e41b0c3669844f88dad537db72a54a21f74d71d (branch contrib; zero clone, zero dissertation/ access, zero reuse from "Who Guards the Border?")

## 1. Definitions Fidelity Check

SOURCE. Roger Hunt's December 19, 2026 definitions from ARCHITECTURE.md lines 423 to 429 appear verbatim below, one line per paragraph, as the binding theoretical baseline for this redo.

QUOTE. "Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory." (ARCHITECTURE.md, line 423)

QUOTE. "Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text." (ARCHITECTURE.md, line 424)

QUOTE. "Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform." (ARCHITECTURE.md, line 425)

QUOTE. "The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative." (ARCHITECTURE.md, line 426)

QUOTE. "Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory." (ARCHITECTURE.md, line 427)

QUOTE. "Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation." (ARCHITECTURE.md, line 428)

QUOTE. "Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem." (ARCHITECTURE.md, line 429)

INFERENCE. Pairing the descriptive adjectives in lines 423 to 425 with the three parallel conditions in line 426 remains an interpretive reading rather than a confirmed one-to-one mapping, consistent with Note 1 in source/roger_rewrite.txt.

## 2. Plain-Language Theory Spine

PROPOSAL. Every core concept in the redo must enter the Journal of Management Studies manuscript in plain management language before the theoretical label carries any analytical weight. The table below translates all eight required concepts, ties each to verified Stage 2 management-literature anchors, and records a fidelity check against the December 19 definitions.

| Label | Concept | Plain Management Definition | Stage 2 Management Anchor | Fidelity Check |
|---|---|---|---|---|
| PROPOSAL. | 1. Algorithmacy | Algorithmacy is the practical capability to specify deal priorities, test whether AI outputs hold steady, and audit platform rules when an opaque third-party AI system mediates a corporate transaction. | Reyna and Brainerd (2023, FULL TEXT READ); Stark and Vanden Broeck (2024, FULL TEXT READ); Ocasio (1997, ABSTRACT ONLY); Bauer and Friesl (2024, ABSTRACT ONLY). | Faithful to line 425; translates opaque, cooptive, irreducible triadic navigation into deal-governance competencies without invoking consciousness or minds. |
| PROPOSAL. | 2. Dyad versus triad | A dyad is a two-party buyer-seller bargain where counterparties exchange talk or fixed contracts directly. A triad adds an active third party, such as an AI data room vendor, whose sorting, ranking, and logging rules shape what both sides see and agree to. | Akerlof (1970, ABSTRACT ONLY); Coff (1999, ABSTRACT ONLY); Burt (2004, ABSTRACT ONLY); Obstfeld (2005, ABSTRACT ONLY); Stark and Pais (2020, ABSTRACT ONLY). | Faithful to lines 423 to 425; preserves direct dyad (oracy), moderated dyad (literacy), and fully mediated triad (algorithmacy) without abstract topology jargon. |
| PROPOSAL. | 3. The Möbius form | The Möbius form describes a shared platform boundary where the clean line between a buyer's internal analysis and a seller's external files disappears because both sides work on one vendor-controlled surface. | Stark and Vanden Broeck (2024, p. 16, FULL TEXT READ), crediting "Möbius-like topology" to Stark and Pais (2020, Sociologica 14(3), 47-72, ABSTRACT ONLY) and Watkins and Stark (2018, Sociologica 12(1), 65-80, ABSTRACT ONLY); Gawer (2021, ABSTRACT ONLY); Langley et al. (2019, ABSTRACT ONLY). | Faithful to line 428 and exact p. 16 attribution; avoids attributing the phrase "coordinative co-optation" to Stark and Vanden Broeck (2024). |
| PROPOSAL. | 4. Cooptation | Cooptation is pulling outside firms, advisors, and deal records into a shared platform's operating rules so both sides coordinate through the software without merging ownership or sharing control over the rules. | Selznick (1948, S37, ABSTRACT ONLY); Stark and Vanden Broeck (2024, FULL TEXT READ); Kellogg et al. (2020, ABSTRACT ONLY); Rahman (2021, ABSTRACT ONLY). | Faithful to line 428; keeps cooptation anchored in conversion, joinder, and retained terms so it stays distinct from ordinary bilateral negotiation. |
| PROPOSAL. | 5. The numeracy and gist model | The numeracy and gist model explains that skilled judgment under quantitative uncertainty relies on grasping qualitative bottom-line meaning rather than mechanically checking isolated numbers or literal words. Earlier speaking and reading habits stay active and reorganize inside AI workflows instead of disappearing. | Reyna and Brainerd (2023, FULL TEXT READ); Peters et al. (2006, S03, ABSTRACT ONLY); Vuori et al. (2023, ABSTRACT ONLY); Heimeriks et al. (2012, ABSTRACT ONLY); Omidvar et al. (2023, ABSTRACT ONLY). | Faithful to line 427; follows numeracy refactoring (verbatim versus gist) rather than Ong's media theory. Simplification risk: Stage 4 must keep Peters et al. (2006) strictly within its verified abstract. |
| PROPOSAL. | 6. Legibility | Legibility is surface visibility into an AI workflow, such as page citations, confidence scores, or click logs, showing what the software flagged. Algorithmacy is distinct from legibility because adding more transparency, explanation, or disclosure leaves unilateral control over platform defaults, ranking, and logging intact. | Ananny and Crawford (2018, ABSTRACT ONLY); Burrell (2016, ABSTRACT ONLY); Meyer and Rowan (1977, ABSTRACT ONLY); Ocasio (1997, ABSTRACT ONLY). | Faithful to line 429; states plainly that extra transparency or disclosure does not solve an opaque, cooptive, three-party governance problem. |
| PROPOSAL. | 7. Intent specification | Intent specification is translating deal-breaking risk tolerances, valuation assumptions, and cross-document checks into explicit instructions that tell an AI tool what to look for and what counts as material. | Bauer and Friesl (2024, ABSTRACT ONLY); Ocasio (1997, ABSTRACT ONLY); Vuori et al. (2023, ABSTRACT ONLY). | Faithful to line 425; grounds the first algorithmacy competency in M&A attention allocation and synergy evaluation. Simplification risk: avoid reducing intent specification to generic prompt engineering. |
| PROPOSAL. | 8. Idempotent interpretation | Idempotent interpretation is testing whether a material deal conclusion holds steady when analysts reword queries, rerun extractions, and cross-check raw schedules rather than trusting a single AI summary. | March et al. (1991, ABSTRACT ONLY); Scarbrough et al. (2025, ABSTRACT ONLY); Weick et al. (2005, ABSTRACT ONLY); Reyna and Brainerd (2023, FULL TEXT READ). | Faithful to line 425; translates idempotence into plain deal verification. Simplification risk: Stage 4 must note that stability across reruns checks robustness of meaning rather than mathematical identity of wording. |

INFERENCE. Each of the eight definitions above omits formal simulation terms while preserving every structural commitment in lines 423 to 429. Stage 4 should introduce algorithmacy, the Möbius form, cooptation, and the numeracy model in the opening theory sections with concrete virtual data room (VDR) examples before introducing conversion, joinder, retained terms, intent specification, idempotent interpretation, and governance tracking.

## 3. Rewritten Propositions (Single Relational Sentences, 40 Words or Fewer)

INFERENCE. Roger's rewrite contains seven propositions (P1 to P7) ranging from 46 to 57 words, with Proposition 6 combining two distinct boundary mechanisms around a semicolon. Splitting Proposition 6 into Proposition 6a and Proposition 6b produces eight single-sentence propositions, each strictly 40 words or fewer, while preserving the fixed labels "(P6)" on Panels B and C and "(P7)" on Panel D of Figure 3.

PROPOSAL. Figure 3 placement remains immediately after Proposition 7 (the final boundary proposition, following its boundary condition and falsifying observation at the end of Section 7.2) with the JMS marker INSERT FIGURE 3 ABOUT HERE. Placing Figure 3 after Proposition 7 lets its four panels cover both Section 7.1 (Panel A for P1, Panel B for P6a, Panel C for P6b) and Section 7.2 (Panel D for P7), matching line 1 of source/roger_rewrite.txt.

PROPOSAL. Proposition 1: When buyer and seller conduct due diligence through a shared AI data room whose taxonomy, ranking, and logging rules favor one host, bilateral information asymmetry turns into three-party cooptation across a blurred firm boundary. (34 words; 36 words with label.)

INFERENCE. P1 lead-in idea: Once a single vendor platform structures files, search salience, and bidder logs for both counterparties, classic two-party information asymmetry reorganizes into a three-party arrangement controlled by the host's rules. Management anchor: information asymmetry (Akerlof, 1970; Coff, 1999; Jansen, 2020) and brokerage (Burt, 2004; Obstfeld, 2005; Stark and Vanden Broeck, 2024; Gawer, 2021). Fidelity note: moving the names "conversion, joinder, and retained terms" into the lead-in paragraph keeps P1 under 40 words without altering the claim.

PROPOSAL. Proposition 2: Adding citations, confidence scores, and audit logs to an AI data room without sharing control over defaults, ranking, and telemetry increases human deference to platform framing rather than restoring counterparty control. (31 words; 33 words with label.)

INFERENCE. P2 lead-in idea: Surface transparency tools reassure advisors and satisfy compliance checklists while leaving the host's sorting and logging authority untouched. Management anchor: institutional theory (Meyer and Rowan, 1977) and attention-based view (Ocasio, 1997; Bauer and Friesl, 2024), paired with transparency limits (Ananny and Crawford, 2018; Burrell, 2016). Fidelity note: no change in meaning; replaces "surface legibility features" with concrete deal artifacts.

PROPOSAL. Proposition 3: When principals and advisors govern a deal platform mainly through coercive cooptation blending auction lockouts with asymmetric telemetry pressure, short-term bidding concessions rise while counterparty trust gaps and post-merger integration resistance deepen. (32 words; 34 words with label.)

INFERENCE. P3 lead-in idea: Aggressive auction clocks and covert tracking of bidder activity can speed up price concessions before signing while poisoning cooperation after closing. Management anchor: information asymmetry and trust (Graebner, 2009; Lumineau et al., 2023) and brokerage control (Kellogg et al., 2020; Rahman, 2021). Fidelity note: preserves human agency explicitly ("principals and advisors") and aligns directly with Figure 2's left column.

PROPOSAL. Proposition 4: When principals and advisors govern a deal platform mainly through deliberative cooptation blending jointly auditable materiality rules with testable synergy hypotheses, cross-boundary coordination holds from diligence through post-merger integration without eroding counterparty agency. (33 words; 35 words with label.)

INFERENCE. P4 lead-in idea: Sharing audit standards and grounding synergy stories in verifiable deal milestones keeps both sides aligned across closing without dismantling the shared data room. Management anchor: sensemaking (Vaara, 2003; Vuori et al., 2018; Graebner et al., 2017) and information asymmetry contracting (Jansen, 2020; Lumineau et al., 2023). Fidelity note: preserves human agency and aligns directly with Figure 2's right column.

PROPOSAL. Proposition 5: In AI-mediated deals, acquirers relying solely on static checklists suffer weaker valuation accuracy, whereas acquirers pairing managerial heuristics with gist-based intent specification, repeated stability checks, and platform audits transfer judgment better across varied transactions. (34 words; 36 words with label.)

INFERENCE. P5 lead-in idea: Fixed written playbooks break when vendor models update silently, so serial acquirers need judgment routines built around qualitative business meaning and active platform checks. Management anchor: sensemaking and organizational learning (Zollo and Singh, 2004; Heimeriks et al., 2012; March et al., 1991; Vuori et al., 2023; Scarbrough et al., 2025) plus the numeracy model (Reyna and Brainerd, 2023; Peters et al., 2006). Fidelity note: translates "idempotent interpretation" as "repeated stability checks" and "governance tracking" as "platform audits" inside the proposition sentence; Stage 4 should pair the formal labels with these plain phrases in the lead-in paragraph.

PROPOSAL. Proposition 6a: Deploying private buyer and seller AI copilots alongside a shared data room creates a four-party arrangement where private customization preserves each principal's focus while direct copilot-to-copilot synchronization reduces human authority over deal terms. (33 words; 35 words with label.)

INFERENCE. P6a lead-in idea: Adding private AI assistants on both sides of a transaction splits the shared triad into a four-party system whose outcome depends on whether humans stay between the two tools. Management anchor: brokerage (Burt, 2004; Obstfeld, 2005; Boone and Mulherin, 2007; Welch et al., 2020). Fidelity note: replaces the lab phrase "erodes human causal share" with "reduces human authority over deal terms"; Stage 4 must gloss the fixed Figure 3 Panel B label ("eroded human causal share") in prose right before Figure 3.

PROPOSAL. Proposition 6b: Moving core deal terms into off-platform executive conversations breaks shared platform closure while reintroducing unrecorded bilateral trust and verification risks. (20 words; 22 words with label.)

INFERENCE. P6b lead-in idea: Principals can escape a platform's tracking rules through private executive backchannels, yet doing so revives the unrecorded handshakes and trust vulnerabilities of face-to-face dealmaking. Management anchor: information asymmetry and trust (Graebner, 2009; Lumineau et al., 2023; Welch et al., 2020). Fidelity note: isolates the second clause of Roger's original P6 into a clean standalone boundary proposition while keeping the "(P6)" link to Figure 3 Panel C intact.

PROPOSAL. Proposition 7: When acquirers tailor deal disclosures for automated readers while using predictive AI to anticipate investor reactions, deal communication and market pricing form a feedback loop that amplifies narrative herding and post-announcement risk-taking. (32 words; 34 words with label.)

INFERENCE. P7 lead-in idea: Once acquirers write announcements for trading algorithms and calibrate strategy to AI market forecasts, deal signaling and market valuation feed back into each other across a blurred boundary. Management anchor: institutional theory (DiMaggio and Powell, 1983; Haunschild, 1993) and impression management under information asymmetry (Cao et al., 2023; Graffin et al., 2016; Campbell et al., 2016; Schijven and Hitt, 2012). Fidelity note: no change in meaning; tightens wording from 46 to 33 words and keeps Figure 3 Panel D ("P7") aligned.

## 4. The Four Cooptation Modalities

PROPOSAL. The four cooptation modalities (threat, blackmail, inspiration, and reason) are Roger Hunt's conceptual proposal for refining platform cooptation into distinct moral and behavioral registers. Stage 4 must present this four-part typology explicitly as the author's conceptual proposal building on Selznick (1948) and Stark and Vanden Broeck (2024), never as established literature.

SOURCE. Selznick (1948) is verified in the Stage 2 registry as entry S37: Selznick, P. (1948), "Foundations of the theory of organization", American Sociological Review, 13(1), 25-35, DOI https://doi.org/10.2307/2086752, reading depth ABSTRACT ONLY. Within that abstract-level record, Selznick defines cooptation as absorbing external elements into an organization's leadership or policy-determining structure to avert threats to institutional stability. Stark and Vanden Broeck (2024, FULL TEXT READ) extend cooptation to algorithmic platforms that draw in outside actors without formal employment or shared ownership.

PROPOSAL. Intentionality belongs strictly to human principals, corporate development officers, investment bankers, legal counsel, and data-room vendor staff. AI tools execute code and rank files; human actors choose which modality to deploy. All four modalities remain anchored in the shared triadic conditions shown on the footer bar of Figure 2 (conversion, joinder, and retained terms). Anchoring reason inside those three conditions prevents concept stretching: ordinary bilateral debate outside a mediating platform stays regular negotiation, whereas reason becomes a cooptation modality only when counterparties coordinate through shared, auditable rules inside a platform where activity still converts into signals, access stays bundled, and operators retain protocol terms.

| Label | Modality | Figure 2 Blend and Label | Plain Deal-Lifecycle Example | Primary Human Actor and Anchor |
|---|---|---|---|---|
| PROPOSAL. | 1. Threat | Coercive Blends (Proposition 3): "Explicit rule penalties: hard VDR shutoffs and bid lockouts" | During a multi-bidder auction round, sell-side bankers set automatic VDR shutoff clocks and revoke folder access for bidders who miss a submission cutoff or raise inconvenient compliance requests, forcing rapid price concessions or exit. | Sell-side sponsors and investment bankers; Boone and Mulherin (2007, ABSTRACT ONLY). |
| PROPOSAL. | 2. Blackmail | Coercive Blends (Proposition 3): "Covert leverage: asymmetric dwell-time telemetry and Q&A throttling" | During deep diligence, sell-side advisors monitor hidden VDR dwell-time logs showing which environmental liability or customer-concentration folder worried a buyer overnight, then slow-walk flagged Q&A tickets to pressure the buyer into waiving an indemnity cap or dropping a price adjustment. | Sell-side advisors and VDR administrators; Kellogg et al. (2020, ABSTRACT ONLY); Rahman (2021, ABSTRACT ONLY). |
| PROPOSAL. | 3. Inspiration | Deliberative Blends (Proposition 4): "Curated synergy narratives, dashboards, and status framing" | During management presentations and valuation modeling, sponsors and buyers circulate AI-drafted synergy dashboards and preferred-bidder access tiers that highlight growth upside while pushing integration snags down the folder queue; under Proposition 4, deliberative blends keep inspiration bounded around testable synergy hypotheses. | Sponsors, deal leads, and target executives; Vuori et al. (2018, ABSTRACT ONLY); Bauer and Friesl (2024, ABSTRACT ONLY). |
| PROPOSAL. | 4. Reason | Deliberative Blends (Proposition 4): "Jointly auditable materiality thresholds and verifiable triggers" | Across diligence, signing, and post-merger integration, buyer and seller counsel agree on materiality cutoffs before AI ingestion, jointly test extraction recall on a blind sample of contracts, share symmetric Q&A logs, and tie earnouts to auditable accounting triggers. | Buyer and seller principals and legal counsel; Jansen (2020, ABSTRACT ONLY); Lumineau et al. (2023, ABSTRACT ONLY). |

## 5. Lab Cuts and Author (2026) Decision

PROPOSAL. Decision on Author (2026): DROP Author (2026) completely from the bibliography and cut all 15 in-text citations from source/roger_rewrite.txt. Citing an uninspectable anonymized computational snapshot 15 times draws double-blind reviewer skepticism in a management journal and obscures the fact that all eight propositions stand independently on verified management, sociology, cognitive psychology, and legal-AI research. No computational lab claim is retained in the JMS manuscript. Five conceptual distinctions that previously leaned on lab vocabulary are rewritten in plain management sentences below, with zero simulation jargon and zero Author (2026) citations.

LAB. Every lab item from the prior Stage 3 (/workspace/jms-ai-corporate-transactions-paper/pipeline/03_ALGORITHMACY_ANALYSIS.md, audited at rogerSuperBuilderAlpha/algorithmacy-lab commit 1e41b0c3669844f88dad537db72a54a21f74d71d on branch contrib) and from source/roger_rewrite.txt is catalogued below with a cut-or-keep verdict. Tally: 23 items total; 18 CUT, 5 KEEP-IN-PLAIN-WORDS (0 computational numbers or study names kept).

| Label | Lab Item and Source | Verdict | Plain Sentence to Use (When Kept) or Reason for Cut |
|---|---|---|---|
| LAB. | 1. Wave 92: asymmetric_cooption_phase_diagram (summary.json 35.9 percent, alpha_W/alpha_C, XOR/AND gates, 18 zero-Phi rows) [old 03 L42] | CUT | Cut completely; M&A readers do not need Boolean gate parameters to understand asymmetric VDR control. |
| LAB. | 2. Wave 183: explainability_disclosures_and_legibility_illusion_in_triads (l sweep, actual_share_H 0.6543 to 0.5306, E_pi_phi_WC to 0.0000) [old 03 L44; rewrite L45] | CUT | Cut completely; Proposition 2 stands on Meyer and Rowan (1977), Ananny and Crawford (2018), Burrell (2016), and Hübers et al. (2026). |
| LAB. | 3. Wave 195: algorithmic_opacity_and_human_observability_in_triads (o sweep, eps_S noise, 90 systems, 10 zero-Phi rows) [old 03 L46] | CUT | Cut simulation parameters and numbers; the conceptual distinction between a garbled tool and structural opacity is retained in plain words in item 20 below. |
| LAB. | 4. Wave 190: intent_specification_and_idempotent_integration_in_triads (c sweep, eps_S(c) = 0.25-0.24c, E_pi_phi_WC 0.1807 to 0.0682) [old 03 L48; rewrite L117] | CUT | Cut completely; Wave 190 only reduces mediator noise rather than testing semantic intent, so citing it invites avoidable reviewer pushback. |
| LAB. | 5. Wave 124: counterfactual_accountability (24 systems, Spearman -0.3841, 0.1562, -0.1321, RGI, TRUE_MACRO) [old 03 L50] | CUT | Cut all correlation values and RGI/TRUE_MACRO labels; the conceptual warning that entanglement does not settle legal fault is retained in plain words in item 21 below. |
| LAB. | 6. Wave 107: do_intervention_override_power (Method A/B hard pins, 36 of 36 zero-Phi rows) [old 03 L52; rewrite L121] | CUT | Cut completely; hard-pin zero integration is near-definitional and irrelevant to M&A deal governance. |
| LAB. | 7. Wave 191: oracy_literacy_algorithmacy_phase_transition_in_triads (tau sweep, 90 systems) [old 03 L54] | CUT | Cut completely; continuous phase-transition interpolation creates tension with numeracy refactoring (Reyna and Brainerd, 2023). |
| LAB. | 8. Wave 150: human_ai_incentive_misalignment_and_gaming (g sweep, 22 zero-Phi rows) [old 03 L56] | CUT | Cut completely; pure gaming triad-exit math adds jargon without strengthening the M&A argument. |
| LAB. | 9. ai_reward_hacking_and_goodhart_proxy_drift_in_triads (P(W=C)=0.905, phi_s=0.0555, alpha_S=0.492) [old 03 L56] | CUT | Cut completely; proxy drift is already covered in plain management terms under ceremonial compliance and verbatim checklists. |
| LAB. | 10. Wave 188: private_ai_copilots_vs_shared_mediation_in_quads (60 4-node quads, k sweep, human share 0.3799 / 0.6871) [old 03 L58; rewrite L84] | CUT | Cut simulation numbers; Proposition 6a stands on brokerage and deal-architecture reasoning, with the Figure 3 Panel B phrase glossed in item 22 below. |
| LAB. | 11. off_platform_deals (whole Phi = 0.830075, top unit {P, B1, S1}) [old 03 L58; rewrite L85] | CUT | Cut completely; Proposition 6b stands on Graebner (2009), Lumineau et al. (2023), and Welch et al. (2020). |
| LAB. | 12. pyphi2_cooptation_four_modes_mobius (6-unit controller-intermediary-worker network, micro phi_s 0.0000 / 0.7750, macro 0.1489) [old 03 L58; rewrite L58] | CUT | Cut completely; the PE versus strategic-buyer blend split is motivated directly by Nary and Kaul (2023), Boone and Mulherin (2007), and Graebner (2009). |
| LAB. | 13. q115_market_value (Phi 4.0 to 8.0, Shapley 1.000 to 2.067 vs 0.967) [old 03 L58; rewrite L100] | CUT | Cut simulation numbers; the two-ended advisory split is retained in plain words in item 23 below. |
| LAB. | 14. "small-N computational / formal models" [rewrite L13, L24, L33, L45, L58, L84, L100, L116, L121] | CUT | Cut all 9 occurrences from body and notes; conceptual JMS papers derive propositions directly from management and social-science theory. |
| LAB. | 15. "Boolean network models" (n = 3 to n = 6) [rewrite L58, L116, L121; old 03 L40] | CUT | Cut completely; Boolean network machinery alienates management reviewers and is unnecessary for any proposition. |
| LAB. | 16. "in-silico analogies" [rewrite L116; old 03 L40] | CUT | Cut completely; remove simulation-lab phrasing from the management manuscript. |
| LAB. | 17. Author (2026) anonymized lab citation (15 in-text mentions + bibliography entry) [rewrite L13-L126] | CUT | Drop completely from text and references to protect double-blind credibility and remove uninspectable self-citations. |
| LAB. | 18. Walter Ong media-evolution contrast [rewrite L21, L71] | CUT | Cut Ong's name and media-history detour; anchor capability refactoring directly in Reyna and Brainerd (2023) and Peters et al. (2006). |
| PROPOSAL. | 19. Integrated information / Phi scope disclaimer [rewrite L24, L121; old 03 L40] | KEEP-IN-PLAIN-WORDS | Drop "integrated information" and "Phi" entirely, keeping only the plain scope limit: "This theory makes no claim that AI tools, algorithms, platforms, or firms possess consciousness, sentience, or minds; intent belongs strictly to human principals, advisors, and vendor staff." |
| PROPOSAL. | 20. Channel-noise opacity versus structural causal irreducibility [rewrite L23, L121; Wave 195] | KEEP-IN-PLAIN-WORDS | Replace lab labels with plain deal prose: "A garbled or inaccurate search tool simply fails to coordinate counterparties, whereas a reliable AI platform creates structural opacity when neither buyer nor seller can inspect or reset the rules governing how files are ranked and logged." |
| PROPOSAL. | 21. Shapley or Pearl blame attribution versus causal entanglement [rewrite L116, L121; Wave 124] | KEEP-IN-PLAIN-WORDS | Drop "Shapley" and "Pearl" and keep the governance caution in plain words: "Showing that buyer, seller, and platform vendor are causally entangled inside a shared data room does not by itself settle legal liability or fiduciary fault, which remains a separate governance and empirical question." |
| PROPOSAL. | 22. Human causal share / actual-causation share [rewrite L45, L84, L86; Figure 3 Panel B] | KEEP-IN-PLAIN-WORDS | Replace in body prose and P6a with "human authority over deal terms", and add one inline gloss before Figure 3 for its fixed label: "Direct copilot-to-copilot synchronization reduces human decision authority over final contract terms, a shift labeled 'eroded human causal share' in Figure 3 Panel B." |
| PROPOSAL. | 23. Barbell value distribution [rewrite L81, L100, L112; q115] | KEEP-IN-PLAIN-WORDS | Explain the metaphor inline without lab citations: "AI deal platforms create a two-ended split in advisory value, concentrating bargaining surplus at the two scarce ends, deal principals and indispensable platform operators, while squeezing interchangeable mid-tier advisory work." |

## 6. Figure and Table I Label Check

SOURCE. All four images in source/ are fixed and cannot be altered. Stage 4 must gloss every printed label in plain deal language in the surrounding prose right before each figure or table marker. Total labels checked and glossed: 36 (11 in Figure 1, 9 in Figure 2, 7 in Figure 3, 9 in Table I).

### 6.1 Figure 1 Labels (11 labels; source/fig1_dyadic_literacy_to_triadic_algorithmacy.jpg)

| Label | Printed Label in Figure 1 | Plain One-Line Gloss for Stage 4 Prose |
|---|---|---|
| PROPOSAL. | 1. 1. Oracy (Direct Dyad) | Direct face-to-face dealmaking where buyer and seller speak and adjust in real time without written contracts or software between them. |
| PROPOSAL. | 2. Ostensive, parochial | A local, point-and-show setting where participants rely on immediate shared context, tone, and physical presence. |
| PROPOSAL. | 3. Speaking and hearing / Sensemaking / Memory | Counterparties coordinate through live talk, interpret intent on the spot, and store commitments in personal recollection. |
| PROPOSAL. | 4. 2. Literacy (Moderated Dyad) and Static Text & Contracts | Document-based dealmaking where buyer and seller coordinate across fixed written records such as contracts, schedules, and audited statements. |
| PROPOSAL. | 5. Symbolic, representational | A setting mediated by written symbols and formal documents that stand in for assets, liabilities, and legal promises. |
| PROPOSAL. | 6. Reading and writing / Deconstruction / Text | Counterparties draft and review clauses, test wording for ambiguities or hidden risks, and preserve binding terms in written files. |
| PROPOSAL. | 7. 3. Algorithmacy (Möbius Triad) and Mediator S (AI VDR & Vendor) | Three-party dealmaking where an AI data room and its vendor sit actively between buyer and seller as a third governing node. |
| PROPOSAL. | 8. No Clear Inside/Outside | The shared platform blurs the organizational boundary between the buyer's internal valuation work and the seller's external target records. |
| PROPOSAL. | 9. Conversion, Joinder, Retained Terms | Routine clicks turn into behavioral signals (conversion), file access bundles mandatory AI workflows (joinder), and the host keeps unilateral power to change rules (retained terms). |
| PROPOSAL. | 10. Intent specification, idempotent interpretation | Deal teams state material risk priorities clearly for AI tools and test whether risk findings stay stable across reworded queries and reruns. |
| PROPOSAL. | 11. Governance tracking / Platform | Teams audit who owns logs, ranking rules, and permissions on the live software platform that now serves as the active record of the deal. |

### 6.2 Figure 2 Labels (9 labels; source/fig2_four_cooptation_modalities.jpg)

| Label | Printed Label in Figure 2 | Plain One-Line Gloss for Stage 4 Prose |
|---|---|---|
| PROPOSAL. | 12. Coercive Blends (Proposition 3) | Platform governance mixes led by human principals and bankers that rely on open penalties and covert tracking pressure to force rapid bids. |
| PROPOSAL. | 13. Threat ("Explicit rule penalties: hard VDR shutoffs and bid lockouts") | Public, rule-bound sanctions built into auction software that cut off data-room access or lock out bids when deadlines expire. |
| PROPOSAL. | 14. Blackmail ("Covert leverage: asymmetric dwell-time telemetry and Q&A throttling") | Quiet bargaining pressure using hidden bidder viewing logs and delayed Q&A responses to extract indemnity or price concessions. |
| PROPOSAL. | 15. Short-Term Bidding Concessions -> Deeper Trust Asymmetry & Integration Resistance | Coercive pressure speeds up pre-signing concessions while leaving counterparties suspicious and uncooperative during post-merger integration. |
| PROPOSAL. | 16. Deliberative Blends (Proposition 4) | Platform governance mixes led by human principals and counsel that pair shared audit rules with bounded, testable synergy narratives. |
| PROPOSAL. | 17. Inspiration ("Curated synergy narratives, dashboards, and status framing") | Persuasive AI-drafted summaries, valuation dashboards, and preferred-bidder tiers used to rally effort and optimism around deal upside. |
| PROPOSAL. | 18. Reason ("Jointly auditable materiality thresholds and verifiable triggers") | Shared, contestable diligence cutoffs, blind accuracy checks, and auditable earnout milestones agreed by both sides before review starts. |
| PROPOSAL. | 19. Shared Verification Norms -> Sustained Cross-Boundary Coordination & Agency | Deliberative mixes establish common proof standards early, supporting smooth post-closing integration without shrinking either side's agency. |
| PROPOSAL. | 20. Shared Triadic Anchor: Conversion / Joinder / Retained Terms (All Agency Remains Human) | Both blends operate inside the same three-party platform conditions, and human principals and advisors hold all intent and responsibility. |

### 6.3 Figure 3 Labels (7 labels; source/fig3_boundary_topologies.jpg)

| Label | Printed Label in Figure 3 | Plain One-Line Gloss for Stage 4 Prose |
|---|---|---|
| PROPOSAL. | 21. A. Flagship Shared Triad (P1) / Shared AI VDR / Asymmetric taxonomy and telemetry rules | The baseline three-party deal setup where buyer and seller meet inside one host-controlled AI data room governed by one-sided sorting and logging rules. |
| PROPOSAL. | 22. B. Dual-Copilot Quad (P6) / Buyer Copilot / Seller Copilot / VDR / Agent-to-Agent Sync | The four-party setup (Proposition 6a) where buyer and seller each deploy a private AI assistant alongside a shared data room, sometimes letting the two tools exchange summaries directly. |
| PROPOSAL. | 23. Private focus vs. eroded human causal share | Keeping each assistant private preserves its owner's valuation focus, whereas direct copilot-to-copilot synchronization reduces human decision authority over final deal terms (labeled "eroded human causal share" in Panel B). |
| PROPOSAL. | 24. C. Off-Platform Oracy Bypass (P6) / Executive Backchannel / VDR Platform | The bypass setup (Proposition 6b) where buyer and seller executives step outside the data room to negotiate core terms directly by phone or in person. |
| PROPOSAL. | 25. Breaks Möbius closure; reintroduces trust risk | Stepping off the platform escapes shared vendor tracking and rule lock-in while bringing back unrecorded verbal promises and bilateral trust risks. |
| PROPOSAL. | 26. D. Recursive Market Loop (P7) / Acquirer AI Foresight & Machine-Readable Disclosures / Automated Market Readers & Algorithmic Pricing | The market-level setup (Proposition 7) where acquirers write deal filings for trading algorithms and use predictive AI to forecast how automated investors will price the announcement. |
| PROPOSAL. | 27. Amplifies narrative herding and risk-taking | Feedback between machine-tailored disclosures and automated market pricing pushes acquirers toward crowded deal narratives and heightened post-announcement risk-taking. |

### 6.4 Table I Labels (9 labels; source/tableI_rivals_and_neighbors.jpg)

| Label | Printed Row in Table I | Plain One-Line Gloss for Stage 4 Prose |
|---|---|---|
| PROPOSAL. | 28. Rival 1: Information economics & TCE (Coff, 1999; Jansen, 2020) | Classic deal economics predicts AI simply lowers search and contracting costs, whereas algorithmacy predicts bargaining power shifts toward whoever sets data-room rules while earnouts still persist. |
| PROPOSAL. | 29. Rival 2: Human-in-the-loop augmentation (Hübers et al., 2026) | Augmentation views expect source citations to keep senior lawyers in full control, whereas algorithmacy predicts heavier anchoring and fewer human overrides under tight auction deadlines. |
| PROPOSAL. | 30. Rival 3: Transparency & XAI remediation (Ananny & Crawford, 2018) | Explainability views expect audit logs to restore balance between counterparties, whereas algorithmacy predicts surface compliance rituals deepen reliance on the platform without sharing rule control. |
| PROPOSAL. | 31. Rival 4: Routine intermediary substitution (Nary & Kaul, 2023) | Substitution views expect AI to replace routine advisory work while leaving two-party bargaining intact, whereas algorithmacy predicts mid-tier tasks commoditize while surplus concentrates with principals and platform operators. |
| PROPOSAL. | 32. Neighbor 1: Algorithmic management (Stark & Vanden Broeck, 2024) | Algorithmic management studies platforms coopting gig workers through control rules, whereas this paper extends triadic cooptation to strategic corporate principals negotiating firm boundaries. |
| PROPOSAL. | 33. Neighbor 2: Algorithmic & AI literacy (Long & Magerko, 2020) | AI literacy treats technical rule knowledge as sufficient to empower users, whereas algorithmacy argues technical knowledge fails without qualitative business gist and active platform governance audits. |
| PROPOSAL. | 34. Neighbor 3: Legibility & explainability (Burrell, 2016) | Legibility treats opacity as a curable disclosure gap, whereas algorithmacy treats platform opacity as structural and warns that surface transparency can shrink human agency. |
| PROPOSAL. | 35. Neighbor 4: Automation-augmentation paradox (Raisch & Krakowski, 2021) | The automation-augmentation paradox examines a single manager balancing AI takeover, whereas algorithmacy widens the unit of analysis to a three-party deal where shared tools coopt both counterparties. |
| PROPOSAL. | 36. Neighbor 5: Blockchain governance (Lumineau et al., 2021) | Blockchain governance analyzes deterministic smart-contract code that enforces fixed terms, whereas algorithmacy addresses probabilistic AI platforms governed through human-enacted cooptation modalities. |

## 7. Theoretical Risks, Reviewer Objections, and Open Problems

INFERENCE. Risk 1 (Concept stretching on reason as cooptation): Reviewers will ask why mutually auditable diligence standards belong under cooptation rather than ordinary contracting. Response for Stage 4: keep Section 4's explicit boundary that reason counts as a cooptation modality only while conversion, joinder, and retained terms remain active inside the mediating platform.

INFERENCE. Risk 2 (Fixed-figure label friction): Because Figures 1 to 3 and Table I are fixed, readers will encounter printed labels such as "Ostensive, parochial" (Figure 1), "eroded human causal share" (Figure 3 Panel B), and "(P6)" on two panels of Figure 3. Response for Stage 4: keep P6a and P6b numbering so "(P6)" matches both Panels B and C, and place each plain gloss from Section 6 directly before its figure marker.

INFERENCE. Risk 3 (First-person voice conflict): JMS_STYLE_GUIDE.md recommends "we" based on 17 open-access JMS articles, whereas HANDOFF_02.md records a coordinator override for single-authored voice (sparing "I", never editorial "we"). Stage 4 must follow the coordinator's standing override unless the coordinator explicitly changes it before drafting.

INFERENCE. Risk 4 (Reading-depth discipline): In the Stage 2 verified registry, 62 of 67 external sources are ABSTRACT ONLY and 1 source (S06, Yang et al., 2024) is METADATA ONLY. Stage 4 must keep every claim strictly inside verified abstract bounds, attribute zero findings to S06, and use the corrected Stark and Pais (2020) page range (Sociologica 14(3), 47-72).

INFERENCE. Risk 5 (Word-count expansion without jargon drift): Expanding Roger's 9,638-word rewrite to the JMS target of 11,000 to 12,000 words creates temptation to reintroduce cut lab prose. Stage 4 should add depth exclusively through the newly verified Stage 2 management anchors (attention-based view, sensemaking, institutional theory, brokerage) and concrete M&A deal examples.

INFERENCE. Risk 6 (Mind-claim and prior-manuscript boundaries): Stage 4 must keep zero consciousness, sentience, or mind claims about AI, algorithms, platforms, or organizations, assign intent strictly to humans and firms, and maintain zero reuse from any "Who Guards the Border?" manuscript.
