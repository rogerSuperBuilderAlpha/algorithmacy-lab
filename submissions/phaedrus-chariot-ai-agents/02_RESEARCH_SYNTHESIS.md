# Stage 2 Research Synthesis: Phaedrus Chariot and AI Agents

Project slug: phaedrus-chariot-ai-agents
Mode: essay (Substack essay for readers who use AI agents)
Effort: full
Stage: 2 (Research), revised December 27, 2026
Lab commit verified: rogerSuperBuilderAlpha/algorithmacy-lab, branch contrib, commit f3dc35a06f63029079c8ac039744085c022397e7 (read through the GitHub connector; no clone; dissertation/ untouched)
Consistency anchor: /workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md (open, unmerged PR #1899; not a published source) and /workspace/cooptation-and-algorithmacy/pipeline/02R_RESEARCH_VERIFICATION.md
Working files for this revision (scans, PDFs, extracted text) are in /workspace/phaedrus-chariot-ai-agents/stage2-checks/.

---

## 1. Resolution of Stage 1 Section 9.5 Verification Targets

1. Fowler edition statement (TEI Vol. 1, 1914 vs. Perseus Hopper Vol. 9, 1925). Resolved from a printed volume. The Perseus XML sourceDesc links the Internet Archive scan in.ernet.dli.2015.102296 (https://archive.org/details/in.ernet.dli.2015.102296). The title page of that scan (PDF page 5) reads "PLATO WITH AN ENGLISH TRANSLATION BY H. N. FOWLER AND AN INTRODUCTION BY W. R. M. LAMB", with the volume numeral "I", "EUTHYPHRO APOLOGY CRITO PHAEDO PHAEDRUS", and "LONDON : WILLIAM HEINEMANN NEW YORK : G. P. PUTNAM'S SONS MCMXVII". The verso (PDF page 6) reads "First Printed, 1914 Reprinted, 1917". The footer of printed p. 497 (PDF page 515) reads "VOL. I." The TEI header (Vol. 1, 1914) matches the printed volume. The Hopper "Vol. 9, 1925" does not. Cite Fowler as 1914, Vol. 1. The scan is a 1917 reprint, so page numbers quoted from it are those of that printing.

2. Stephanus loci for 246a-254e and the 254c "fail" wording. Resolved from the printed page. All 45 sections from 246a through 254e are present in phaedrus_fowler_stephanus.txt, and the quoted span of each of the 36 Stage 1 claims sits inside its stated locus. The printed page at 254c (printed p. 497, PDF page 515 of the scan above) reads "from the pain of the bit and the fall". The Perseus reading "fail" is therefore an error in the digital text. The Greek at 254c (tou ptomatos) and Jowett ("the bridle and the fall", line 2509) agree with the printed "fall". If the essay quotes the phrase, quote "fall" and cite printed p. 497.

3. Fowler vs. Jowett at 246a-246b ("one mortal and the other immortal"). Resolved, with a Stage 1 error corrected. Stage 1 quoted line 181 of gutenberg_1636_jowett.txt ("The steeds of the gods are immortal, but ours are one mortal and the other immortal") as Jowett's translation. Line 181 is in Jowett's Introduction. Jowett's translation of 246b (lines 2205-2209) reads "one of them is noble and of noble breed, and the other is ignoble and of ignoble breed". The printed Fowler (printed p. 473, PDF page 491) reads "one of the horses is noble and of noble breed, but the other quite the opposite in breed and character". The Greek at 246b contrasts the horses' breed and character, with no mortal and immortal contrast between them. There is no translation discrepancy at 246b.

4. The prior essay's 246d citation and its Jowett basis. Resolved. Line 52 of /workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md cites "(Plato, ca. 360 B.C.E./1999b, 246d)" for "a soul whose wing lifts it toward the gods", and line 358 lists Jowett's Project Gutenberg eBook #1636, which has no Stephanus numbers. The paraphrase fits Jowett's translation of 246d-e (lines 2225-2228) and the printed Fowler at 246d (printed p. 473: "The natural function of the wing is to soar upwards and carry that which is heavy up to the place where dwells the race of the gods."). Stage 1 quoted line 185 of the Gutenberg file, which is also in Jowett's Introduction. Quote Fowler with Stephanus loci in this essay and name the translation whenever Jowett is quoted.

5. Asymmetric cooption figures against results/summary.json. Resolved. All 50 rows of foundations/asymmetric_cooption_phase_diagram/results/summary.json were read at commit f3dc35a0. All 18 unilateral rows have macro_triad_WSC_mass = 0 and E_pi_phi_s_micro = 0, and 11 of 32 bilateral rows have macro_triad_WSC_mass = 0. The four mismatches recorded in cooptation-and-algorithmacy Stage 2R are confirmed: XOR (0.5, 0.75) has macro triad mass 0.708878 and true macro mass 0.756378, so FINDINGS.md's 75.6 percent is true macro mass; XOR (0.75, 1.0) has macro triad mass 0.358628, where FINDINGS.md prints 30.8 percent; XOR (0.75, 0.75) has 0.2003; and the captured dyad masses in the named AND cells are 0.51572 to 0.55375, while true macro mass there is 0.812222 to 0.97199, which matches FINDINGS.md's "81 to 97 percent". Use summary.json for all figures.

6. Secondary scholarship on the charioteer as reason. Resolved. Scholarship is needed if the essay describes how the charioteer is usually read. Zaborowski (2018, FULL TEXT READ) states that the three figures are "almost unanimously and too often" read as reason, spirit, and appetite, one function per element (p. 167), and argues that this reading is fragmentary (p. 189). Belfiore (2006, ABSTRACT ONLY) reads the myth through dance imagery and through the unruly horse's resemblance to a satyr and to Socrates. Hoinski and Polansky (2014, ABSTRACT ONLY, partial abstract) argue that the gods' souls are made to appear complex so they can serve as paradigms for humans. Section 4.1 gives details.

7. Status of PR #1899. Resolved. Checked live on December 27, 2026: PR #1899 is open, not merged, not draft, last updated December 26, 2026 at 9:19 PM ET. Do not cite the prior essay as published.

8. AI-drafted flags on lab submission memos. Resolved. At commit f3dc35a0 the flags are present on submissions/orgsci_agency_triad/ARGUMENT.md, submissions/ilpc2027_cooptation_control/ARGUMENT.md, submissions/sase2027_platform_cooptation/ARGUMENT.md, submissions/misqe_delegation_triads/ARGUMENT.md (each marked drafted by Claude on 26 Oct 2026), and submissions/cmr_algorithmacy/manuscript/INTRODUCTION_5C_v2.md ("Every sentence in this version is Claude's"). Treat any lead from them as an internal AI-drafted memo awaiting Roger's ruling.

---

## 2. Stage 1 Claim Checks (C01-C36)

For each claim, the quoted span in the Stage 1 claim table was checked against phaedrus_fowler_stephanus.txt for wording and locus. The check confirms that the quoted span is verbatim and correctly located. It does not test Stage 1's paraphrase of each claim beyond that span.

| ID | Stage 1 claim | Verdict | Source read and note |
|---|---|---|---|
| C01 | The earlier speeches sinned against Love | supported | Quoted span is verbatim in Fowler (1914), 242e. |
| C02 | Madness sent by the gods brings the greatest blessings | supported | Quoted span is verbatim, 244a. |
| C03 | Love's madness is given for our greatest happiness | supported | Quoted span is verbatim, 245b-245c. |
| C04 | Every soul is immortal | supported | Quoted span is verbatim, 245c. |
| C05 | The soul's form can be told only in a figure | supported | Quoted span is verbatim, 246a. |
| C06 | The soul is like a charioteer and two winged horses | supported | Quoted span is verbatim, 246a. |
| C07 | Human souls are mixed, so driving is hard | supported | Quoted span is verbatim, 246b; matches printed p. 473 and the Greek. |
| C08 | Loss of wings brings embodiment | supported | Quoted span is verbatim, 246c. |
| C09 | The wing lifts the soul toward the gods | supported | Quoted span is verbatim, 246d; matches printed p. 473. |
| C10 | Wings are nourished by beauty, wisdom, and goodness | supported | Quoted span is verbatim, 246e. |
| C11 | The bad horse drags the untrained charioteer down | supported | Quoted span is verbatim, 247b. |
| C12 | True being is seen only by the mind | supported | Quoted span is verbatim, 247d. |
| C13 | Human souls see reality with difficulty because of the horses | supported | Quoted span is verbatim, 248a. |
| C14 | Wings are broken through drivers' incompetence | supported | Quoted span is verbatim, 248b. |
| C15 | Recollection is of what the soul saw with God | supported | Quoted span is verbatim, 249c. |
| C16 | Love is the fourth and best madness | supported | Quoted span is verbatim, 249e. |
| C17 | Beauty alone is clearly seen on earth | supported | Quoted span is verbatim, 250d-250e. |
| C18 | The newly initiated lover reveres the beloved | supported | Quoted span is verbatim, 251a. |
| C19 | The soul suffers pain and joy as feathers grow | supported | Quoted span is verbatim, 251c. |
| C20 | Lovers imitate their god and shape the beloved toward him | supported | Quoted span is verbatim, 253b. |
| C21 | The good horse obeys word and reason | supported | Quoted span is verbatim, 253d. |
| C22 | The bad horse hardly obeys whip and spurs | supported | Quoted span is verbatim, 253e. |
| C23 | The bad horse forces the other two toward the beloved | supported | Quoted span is verbatim, 254a. |
| C24 | The charioteer and good horse yield for a time | supported | Quoted span is verbatim, 254b. |
| C25 | Memory of true beauty makes the charioteer pull back | supported | Quoted span is verbatim, 254b. |
| C26 | The bad horse reproaches the other two | supported | Quoted span is verbatim, 254c-254d. The nearby Perseus wording "fail" is "fall" on printed p. 497. |
| C27 | The charioteer uses painful force on the bad horse | supported | Quoted span is verbatim, 254e. |
| C28 | The bad horse is humbled and follows the charioteer | supported | Quoted span is verbatim, 254e. |
| C29 | The beloved comes to love in return without knowing it | supported | Quoted span is verbatim, 255d. |
| C30 | The beloved calls his feeling friendship | supported | Quoted span is verbatim, 255e. |
| C31 | If the better elements prevail, the pair become winged | supported | Quoted span is verbatim, 256b. |
| C32 | A less noble life still brings reward | supported | Quoted span is verbatim, 256d. |
| C33 | The non-lover's affection brings a lesser fate | supported | Quoted span is verbatim, 256e. |
| C34 | Socrates calls the speech sportive and mythic | supported | Quoted span is verbatim, 265c. |
| C35 | Rhetoric as art must know the soul | supported | Quoted span is verbatim, 271d. |
| C36 | The two principles of the first speech are sometimes in strife | supported | Quoted span is verbatim, 237d-237e. |

Counts: 36 supported, 0 partly supported, 0 contested, 0 not checked.

---

## 3. Essay-Mode Dossier Claims Corrected or Dropped

1. Corrected: the Fowler edition. Drop "Vol. 9, 1925". Use Plato (1914), Vol. 1, trans. H. N. Fowler, confirmed on the printed title page and verso.
2. Corrected: Perseus Fowler 254c "fail". The printed p. 497 reads "fall".
3. Dropped: the Stage 1 claim that Jowett's translation of 246b contrasts a mortal horse with an immortal one. The line is from Jowett's Introduction.
4. Corrected: Stage 1's Jowett line 185 for 246d is also from the Introduction; the translation is at lines 2225-2228.
5. Corrected: four figures in the asymmetric cooption FINDINGS.md differ from results/summary.json. Use summary.json.
6. Carried over from cooptation-and-algorithmacy Stage 2R: the first author of Curchod et al. (2020) is Corentin Curchod. Do not attribute eBay's 98 percent PowerSeller rule to Curchod et al. The verified items are 77 eBay business sellers in France and Belgium, and the sellers' fear of downgrade as quoted by Stark and Pais (2020, p. 56, note 22). Leese and Matzner (2016) used "algorithmacy" earlier, in a conference abstract, for a security truth regime.
7. Not citable as published: the prior essay (open PR #1899) and the five AI-drafted lab memos.
8. Corrected in this revision: the earlier Stage 2 draft said Belfiore (2006) reads the myth through "yoked teams". The abstract names dance imagery and the unruly horse's resemblance to a satyr and to Socrates. The earlier draft also called the 254c correction an inference; it is now confirmed on the printed page.

---

## 4. Extensions and Neighboring Literatures

### 4.1 Scholarship on the chariot allegory and the divided soul

- The common reading and its critics. The three figures are "almost unanimously and too often" read as reason, spirit, and appetite, one function per element (Zaborowski, 2018, p. 167, FULL TEXT READ). That reading is judged fragmentary, and the proposed alternative is that each element combines thinking, feeling, and desiring at a different level, so the charioteer, the good horse, and the bad horse are read as the highest, middle, and basic levels (pp. 189-190). The argument is limited to the Phaedrus, and the Republic and Timaeus are set aside (p. 166).
- Dance and satyr imagery. Clues to the myth's psychology come from dance imagery and from the unruly horse, which resembles a satyr and Socrates himself; satyrs, as daimonic beings, mediate between mortals and gods (Belfiore, 2006, ABSTRACT ONLY).
- The gods' teams. Interpreters tend to see the gods as complex, like human souls with better horses; the gods are made to appear complex so they can serve as paradigms for humans (Hoinski & Polansky, 2014, ABSTRACT ONLY; only the opening sentences of the abstract were visible).
- Myth and doctrine. In Werner's (2012) account, as reported by Bryan (2013, FULL TEXT READ), Plato's philosophical myths are distinct from traditional myths, and the palinode together with the cicada myth gives guidance on how to take myth. This supports saying plainly where the essay's application departs from Plato.
- Background monographs held at METADATA ONLY: Ferrari (1987), Griswold (1986), Nussbaum (1986/2001), Yunis (2011), and Bett (1986). No claim is drawn from them.

### 4.2 Prior uses of Plato's chariot allegory for AI

The question is whether anyone has already used Plato's chariot allegory for AI, in scholarship, blogs, essays, or talks. Searches run across both Stage 2 passes:

1. "Phaedrus" "chariot" "AI agents" OR "artificial intelligence" analogy
2. "Plato's chariot" OR "chariot allegory" "artificial intelligence" OR "AI" OR "LLM"
3. "charioteer" "white horse" "black horse" "AI" OR "artificial intelligence"
4. "Plato" "chariot" "AI" "charioteer" site:substack.com OR site:medium.com OR site:arxiv.org
5. "Plato's Phaedrus" "chariot" "AI" OR "artificial intelligence" OR "large language model"
6. "Phaedrus" charioteer AI
7. "Plato's chariot" ChatGPT
8. "Plato's chariot" machine learning
9. "charioteer" "AI alignment"
10. "tripartite soul" artificial intelligence
11. Plato chariot allegory AI agents charioteer two horses LLM
12. "chariot allegory" ChatGPT OR "generative AI"
13. Plato Phaedrus charioteer "artificial intelligence" blog
14. "Plato's chariot allegory" AI
15. "charioteer" Plato AI chatbot "horses" essay
16. Plato "charioteer" "generative AI" humans steering
17. "Phaedrus" "chariot" "ChatGPT"
18. Plato chariot "artificial intelligence" "black horse" "white horse" AI

Findings:

- No result in these 18 searches used Plato's Phaedrus chariot allegory to describe AI, AI agents, or human-AI work. This is a search result, not proof that no such use exists.
- Chariot images that did appear with AI come from other traditions. Rupani (n.d., ABSTRACT ONLY) uses the chariot of the Katha Upanishad. A LinkedIn article by Shankar V. (2026, FULL TEXT READ) uses Surya's chariot as an image of scheduled automation. A New Indian Express column (2026) invokes Krishna as charioteer. A LinkedIn post by Zachary Bushnell uses the Chariot tarot card for "AI-driven" organizations.
- Phaedrus-and-AI writing found here concerns the critique of writing at 274c-276e. The full text of Kitzinger (2024, FULL TEXT READ, hcommons PDF) never mentions the chariot, the charioteer, or the horses (zero matches). The article argues that "in the context of LLMs (large language models), the Phaedrus analogy is substantially misplaced", because LLMs produce texts "not only without writers, but also without writing (in Jacques Derrida's sense)", and that the analogy "risks justifying the swift adoption of a commercial tool that is poorly understood, demonstrably flawed, and reliant on laborious human interventions." The analogy judged misplaced there is the writing analogy. The essay can cite this as a caution against loose Phaedrus analogies, and should not describe it as a comment on the chariot.
- Other Phaedrus-and-AI items checked (Templeton Foundation essay by Elay Shech, 2026; "A Platonic Interlude" in Humanities in the Time of AI; Journal of Classics Teaching article on Plato, AI, and persuasion) discuss writing or rhetoric, with no chariot passage found.
- Substack posts that discuss Plato's charioteer (Spencer Milton, 2026; a note by Guy R. Williams) compare it with Haidt or with models of the self, with no AI application found.

### 4.3 AI as tool, teammate, or coworker; human-AI interaction; delegation

- Tool and medium lenses. Interactions between users and AI can be read through lenses that cast technology as a tool and as a medium; because AI diverges from earlier technologies, a perspective that treats technology as a counterpart in a system of work is proposed (Anthony et al., 2023, ABSTRACT ONLY, publisher abstract). A university summary of the paper adds that AI's "constant change, invisibility, and inscrutability" challenge older approaches (NYU Stern, 2023, https://www.stern.nyu.edu/experience-stern/faculty-research/collaborating-ai-taking-system-view-explore-future-work). Use that wording only with the Stern URL.
- Tool versus teammate framing, experimental. In an online experiment (N = 778), presenting an LLM as a teammate rather than a tool significantly increased trust and made participants' sentiment toward the AI more positive (Flathmann et al., 2025, ABSTRACT ONLY).
- Role labels. Across three studies, "teammate" was associated with higher AI mind perception than less collaborative roles; perceiving AI as a teammate related positively to acceptance, while presenting AI as a teammate related negatively to some acceptance outcomes after controlling for mind perception; intermediate labels such as "support" may suit today's systems better (Harris-Watson et al., 2026, ABSTRACT ONLY).
- Metaphors. In a study (N = 260) that changed the metaphor but not the behavior of a conversational agent, metaphors signaling low competence led to better evaluations after use, while a third study found users drawn to systems projecting higher competence and warmth (Khadpe et al., 2020, ABSTRACT ONLY). In over 12,000 open-ended metaphor responses from a U.S. sample, attributions of human-likeness and warmth rose in the year after ChatGPT was introduced (Cheng et al., 2026, ABSTRACT ONLY).
- Human-like presentation. In a hiring task, subjects were less likely to agree with AI recommendations when the AI had human-like characteristics (Sánchez Olszewski, 2024, ABSTRACT ONLY).
- Human control and automation. The Human-Centered AI framework aims at high levels of human control together with high levels of computer automation (Shneiderman, 2020, ABSTRACT ONLY).
- Conjoined agency. Autonomous technologies can exercise intentionality over protocol development or action selection in routines, giving four forms of conjoined agency (Murray et al., 2021, ABSTRACT ONLY).
- Delegation as the unit of analysis. Agentic IS artifacts "are no longer passive tools waiting to be used, are no longer always subordinate to the human agent"; delegation is proposed as the lens, and the framework "focuses on the human-agentic IS artifact dyad as the elemental unit of analysis" (Baird & Maruping, 2021, ABSTRACT ONLY).
- Delegation preferences. Across 100 tasks, survey respondents showed little preference for full AI control and a strong preference for machine-in-the-loop designs in which humans lead; trust was the factor most correlated with preferred delegation (Lubars & Tan, 2019, ABSTRACT ONLY).
- Contextual information in delegation. Access to contextual information about the AI and the task domain significantly improved human-AI team performance when humans delegated individual decision instances (Spitzer et al., 2025, ABSTRACT ONLY).
- Automation use, misuse, disuse, and abuse. Misuse is overreliance on automation; disuse is neglect or underuse, often caused by false alarms; abuse is automating functions without due regard for human performance (Parasuraman & Riley, 1997, ABSTRACT ONLY).
- Responsibility. Responsibility for an action may be misattributed to a human actor who had limited control over an automated system (Elish, 2019, FULL TEXT READ).
- Algorithmic control. Algorithmic control at work operates through six mechanisms: restricting, recommending, recording, rating, replacing, and rewarding (Kellogg et al., 2020, ABSTRACT ONLY, abstract read on the first page of the author PDF).

### 4.4 Three-party arrangements where an agent's output reaches another person

Documented findings:

- AI-mediated communication is defined as interpersonal communication in which an intelligent agent operates on behalf of a communicator by modifying, augmenting, or generating messages (Hancock et al., 2020, ABSTRACT ONLY).
- In two randomized experiments (n = 1,036, as stated in the arXiv 2102.05756 abstract), smart replies increased communication efficiency, positive emotional language, and positive evaluations by partners, yet people were evaluated more negatively when suspected of using algorithmic responses (Hohenstein et al., 2023, ABSTRACT ONLY).
- Sellers on eBay feared that one evaluation too many might trigger a status downgrade, as quoted in Stark and Pais (2020, p. 56, note 22), citing Curchod et al. (2020).
- Cooptation is defined as absorbing new elements into the leadership or policy-determining structure of an organization to avert threats to its stability or existence (Selznick, 1949, p. 13; local scan checked in this run). In the Möbius form, firms co-opt external assets unsecured by alliances (Watkins & Stark, 2018, abstract; local copy checked in this run).
- LAB, submissions/misqe_delegation_triads/ARGUMENT.md (AI-drafted): when an agent's output reaches a second person, the agent "becomes a third party whose rules both people face".

INFERENCE: Hancock et al. (2020) and Hohenstein et al. (2023) study a sender, an AI that shapes the message, and a recipient. That structure matches Roger's triad of driver, agent, and other person more closely than a user-tool pair does. Neither source uses the terms triad or algorithmacy.

INFERENCE: Baird and Maruping (2021) make the human-agentic artifact dyad their elemental unit. A setting where the agent's output reaches and binds a second person adds a party that this unit does not contain. This is a reason to look past the dyad, and it is not a claim made by Baird and Maruping.

### 4.5 Lab findings and in-silico scope limits

All lab results are in silico: exact IIT 4.0 quantities on small Boolean models of coordination, with no measurement of organizations and no claim about consciousness. Each figure below was recomputed in this revision from the study's own results/summary.json at commit f3dc35a0, except where noted.

1. Phase transition (Wave 191, 90 systems). Oracy at tau = 0 is a pure human dyad: {W, C} in 100 percent of states, alpha_H = 100 percent. On the direct path mean E_pi_phi_s peaks at tau = 0.8 (0.1560) and falls to 0.0974 at tau = 1, while mean alpha_H falls from 100.0 to 52.3 percent. At tau = 1, AND and OR have empty-complex mass 0.83625, and XOR and XNOR have {W, S, C} at 0.905. Matches results/summary.json.
2. Opacity (Wave 195, 90 systems). All three opacity regimes lower the mediator's causal share. Under asymmetric transparency, the human who still reads the mediator clearly rises from 0.3239 to 0.3575, and the human whose view is blurred falls from 0.3239 to 0.3063. Matches results/summary.json.
3. Legibility (Wave 183, 90 systems). Performative legibility lowers mean alpha_H from 0.6543 to 0.5306. Mechanism simplification moves it from 0.6543 to 0.6666. Legibility plus direct coupling raises it to 0.852 while whole-triad phi_s falls to 0. Matches results/summary.json.
4. Asymmetric cooption (50 systems). See target 5.
5. Delegation versus automation (90 systems). At a = 1, supervision leaves {W, C} at 0.2598 and {W, S, C} at 0.7402 for every gate. Full delegation leaves EMPTY at 0.72345 for AND and OR and 0.744893 for MAJORITY, with {W, S, C} at 0.8398 for XOR and XNOR. Full automation leaves {S} at 1.0 for every gate, alpha_S 0.6549, P(W = C) 0.905. Matches results/summary.json.
6. Override budget (Wave 154, 90 systems). Under symmetric override, mean strict true-macro mass runs 0.2845, 0.7828, 0.9483, 0.214, 0.75, 0 across u = 0 to 1. Under a single approver, {W, C} stays at 0 for every u; at u = 1 mean alpha_W is 0.4113 and mean alpha_C is 0.2666. Matches results/summary.json.
7. Delegation chains (foundations/delegation_chains_and_multi_hop_ai_agent_cascades/FINDINGS.md). Figures for this study were taken from FINDINGS.md as recorded in Stage 1 and were not checked against its results file.

---

## 5. New Connections (INFERENCE)

1. INFERENCE: Shared aims do not remove the effects of an opaque intermediary. Roger's instruction says the three parties generally want the same thing. In Hohenstein et al. (2023), smart replies improved speed and tone, and suspicion of AI use still lowered partners' evaluations. The study does not address shared aims directly; the link is interpretive.
2. INFERENCE: The tool and teammate literature measures how framing changes trust and acceptance (Flathmann et al., 2025; Harris-Watson et al., 2026; Khadpe et al., 2020). Algorithmacy asks a different question: whether the arrangement is an irreducible triad once a second person is involved.
3. INFERENCE: "Keep the human in the driver's seat" can be read as single-approver control. In Wave 154 (in silico), a single approver never produced a human-only complex. Humans near automated systems can absorb blame for failures they did not control (Elish, 2019). Together they suggest that the driver's position carries responsibility without full control.
4. INFERENCE: The beloved at 255c-255e, who receives and reflects the lover's feeling, is a candidate for the other person in the essay's mapping, since Plato's charioteer and horses belong to one soul.
5. INFERENCE: Moving from the writing passage to the chariot allegory shifts the Phaedrus-and-AI discussion from a reader and a text to parties coordinating through an intermediary.

---

## 6. Synthesis Notes in Roger's Research Terms

- Roger's December 19, 2026 definitions: oracy is navigating an ostensive, parochial, directly dyadic environment; literacy is navigating a symbolic, representational, moderated dyadic environment; algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment.
- INFERENCE: The tool picture and the coworker picture each place the user opposite one counterpart. Roger's triad adds the other person who receives the agent's output. This is a framing proposal for Stage 3, and no cited source states it.
- SOURCE: Studies of framing show that calling AI a teammate changes trust and acceptance (Flathmann et al., 2025; Harris-Watson et al., 2026). SOURCE: Delegation research treats the human-agentic artifact dyad as its unit (Baird & Maruping, 2021).
- INFERENCE: Keeping algorithmacy distinct from legibility matters for agent users, because explanations alone may not change who controls the outcome (LAB, Wave 183, in silico).

---

## 7. New Questions and Avenues

1. Which mapping of driver, agent, and other person onto the allegory should the essay use, and how plainly should it state the departure from Plato's single soul?
2. When all three parties want the same outcome, which practices separate specifying intent and checking outputs from accepting the agent's output as given?
3. Does the suspicion effect in Hohenstein et al. (2023) extend from smart replies to multi-step agents acting between two people?
4. Does the prior-use search miss uses in talks, podcasts, or non-English sources? A wider search would be needed before the essay calls its application new.

---

## 8. Reference Candidates in APA 7 with Verification Status

Status key:
- FULL TEXT READ: the full text was read or checked in this project. Where the reading happened in the earlier cooptation-and-algorithmacy stage, the entry says so.
- ABSTRACT ONLY: the published abstract, or a publisher or institutional summary, was read. Attribute nothing beyond it.
- METADATA ONLY: a bibliographic record was seen; no abstract or text was read. Attribute no findings.
- UNVERIFIED: not verified.

### 8.1 Primary texts

1. Plato. (1914). Phaedrus (H. N. Fowler, Trans.). In Plato: Vol. 1. Euthyphro, Apology, Crito, Phaedo, Phaedrus (H. N. Fowler, Trans.). William Heinemann; G. P. Putnam's Sons. https://archive.org/details/in.ernet.dli.2015.102296 (1917 reprint scanned; Perseus digital text tlg0059.tlg012.perseus-eng2.xml; Greek tlg0059.tlg012.perseus-grc2.xml). [FULL TEXT READ; printed title page, verso, p. 473, and p. 497 viewed]
2. Plato. (1999). Phaedrus (B. Jowett, Trans.). Project Gutenberg. https://www.gutenberg.org/ebooks/1636 (Original work published ca. 360 B.C.E.) [FULL TEXT READ; comparison only]

### 8.2 Phaedrus scholarship

3. Zaborowski, R. (2018). Plato's Phaedrus 253e5-255a1 revisited: A reappraisal of Plato's view on the soul. Organon, 50, 165-207. https://doi.org/10.4467/00786500.org.18.008.9502 [FULL TEXT READ; publisher PDF]
4. Belfiore, E. S. (2006). Dancing with the gods: The myth of the chariot in Plato's Phaedrus. American Journal of Philology, 127(2), 185-217. https://doi.org/10.1353/ajp.2006.0023 [ABSTRACT ONLY]
5. Hoinski, D., & Polansky, R. (2014). The gods' horses and tripartite souls in Plato's Phaedrus. Rhizomata, 2(2), 139-160. https://doi.org/10.1515/rhiz-2014-0006 [ABSTRACT ONLY; opening sentences of abstract only]
6. Bryan, J. (2013). Review of Myth and philosophy in Plato's Phaedrus, by D. S. Werner. Bryn Mawr Classical Review, 2013.06.22. https://bmcr.brynmawr.edu/2013/2013.06.22/ [FULL TEXT READ]
7. Werner, D. S. (2012). Myth and philosophy in Plato's Phaedrus. Cambridge University Press. https://www.cambridge.org/core/books/myth-and-philosophy-in-platos-phaedrus/EFADA5C4AADE53A5BA4CC631FC29655E [METADATA ONLY; discussed only through Bryan, 2013]
8. Yunis, H. (Ed.). (2011). Plato: Phaedrus. Cambridge University Press. https://doi.org/10.1017/CBO9780511977237 [METADATA ONLY]
9. Ferrari, G. R. F. (1987). Listening to the cicadas: A study of Plato's Phaedrus. Cambridge University Press. https://www.cambridge.org/universitypress/subjects/classical-studies/ancient-philosophy/listening-cicadas-study-platos-phaedrus [METADATA ONLY]
10. Nussbaum, M. C. (2001). "This story isn't true": Madness, reason, and recantation in the Phaedrus. In The fragility of goodness: Luck and ethics in Greek tragedy and philosophy (Rev. ed., Chapter 7). Cambridge University Press. https://www.cambridge.org/core/books/fragility-of-goodness/this-story-isnt-true-madness-reason-and-recantation-in-the-phaedrus/D47C35666CF230327CCF1591A4E3DE64 (Original work published 1986) [METADATA ONLY]
11. Griswold, C. L., Jr. (1986). Self-knowledge in Plato's Phaedrus. Yale University Press. https://archive.org/details/selfknowledgeinp0000gris [METADATA ONLY]
12. Bett, R. (1986). Immortality and the nature of the soul in the Phaedrus. Phronesis, 31(1), 1-26. https://scholar.archive.org/fatcat/release/75ddb35a-b44a-456a-9d10-8f00e1c59c1c/metadata [METADATA ONLY]

### 8.3 Phaedrus and chariot comparisons with AI

13. Kitzinger, C. (2024). OpenAI's pharmacy? On the Phaedrus analogy for large language models. Critical AI, 2(1). https://doi.org/10.1215/2834703X-11205203 (Full text: https://hcommons.org/?get_group_doc=1004981/1735612828-Kitzinger_OpenAIsPharmacyOnthePhaedrusAnalogyforLargeLanguageModelsCriticalAIDukeUniversity.pdf) [FULL TEXT READ]
14. Rupani, A. (n.d.). The inverted chariot: AI, the fourfold mind, and the algorithmic leash. PhilArchive. https://philarchive.org/rec/RUPTIC [ABSTRACT ONLY; Katha Upanishad chariot]
15. Widener, M. (2024, December 14). Clever Hans, Plato, and large language models. Substack. https://aalokbhattacharya.substack.com/p/men-machines-and-horses [FULL TEXT READ; Plato's Meno, no chariot]

### 8.4 Tool, teammate, interaction, and delegation

16. Anthony, C., Bechky, B. A., & Fayard, A.-L. (2023). "Collaborating" with AI: Taking a system view to explore the future of work. Organization Science, 34(5), 1672-1694. https://doi.org/10.1287/orsc.2022.1651 [ABSTRACT ONLY]
17. Flathmann, C., McNeese, N. J., Sengupta, S., & Johnson, E. (2025). Exploring trust, acceptance, and behavioral differences when humans collaborate with large language models as tools and teammates. ACM Transactions on Interactive Intelligent Systems, 15(4), 1-33. https://doi.org/10.1145/3764591 [ABSTRACT ONLY]
18. Harris-Watson, A. M., Byun, C., & Larson, L. E. (2026). What's in a name? Implications of AI roles and mind perception for human-AI teams. Human Factors, 68(11), 1523-1553. https://doi.org/10.1177/00187208261457702 [ABSTRACT ONLY]
19. Khadpe, P., Krishna, R., Fei-Fei, L., Hancock, J. T., & Bernstein, M. S. (2020). Conceptual metaphors impact perceptions of human-AI collaboration. Proceedings of the ACM on Human-Computer Interaction, 4(CSCW2), Article 163. https://doi.org/10.1145/3415234 [ABSTRACT ONLY]
20. Cheng, M., Lee, A. Y., Rapuano, K., Niederhoffer, K., Liebscher, A., & Hancock, J. (2026). Metaphors of AI indicate that people increasingly perceive AI as warm and human-like. Communications Psychology, 4(1), Article 8. https://doi.org/10.1038/s44271-025-00376-6 [ABSTRACT ONLY]
21. Sánchez Olszewski, S. A. (2024). Designing human-AI systems: Anthropomorphism and framing bias on human-AI collaboration. arXiv. https://arxiv.org/abs/2404.00634 [ABSTRACT ONLY; preprint, publication venue not checked]
22. Shneiderman, B. (2020). Human-centered artificial intelligence: Reliable, safe & trustworthy. International Journal of Human-Computer Interaction, 36(6), 495-504. https://doi.org/10.1080/10447318.2020.1741118 [ABSTRACT ONLY]
23. Murray, A., Rhymer, J., & Sirmon, D. G. (2021). Humans and technology: Forms of conjoined agency in organizations. Academy of Management Review, 46(3), 552-571. https://doi.org/10.5465/amr.2019.0186 [ABSTRACT ONLY]
24. Baird, A., & Maruping, L. M. (2021). The next generation of research on IS use: A theoretical framework of delegation to and from agentic IS artifacts. MIS Quarterly, 45(1), 315-341. https://doi.org/10.25300/MISQ/2021/15882 [ABSTRACT ONLY]
25. Lubars, B., & Tan, C. (2019). Ask not what AI can do, but what AI should do: Towards a framework of task delegability. Advances in Neural Information Processing Systems, 32. https://arxiv.org/abs/1902.03245 [ABSTRACT ONLY]
26. Spitzer, P., Holstein, J., Hemmer, P., Vössing, M., Kühl, N., Martin, D., & Satzger, G. (2025). Human delegation behavior in human-AI collaboration: The effect of contextual information. Proceedings of the ACM on Human-Computer Interaction, 9(2), 1-28. https://doi.org/10.1145/3710999 [ABSTRACT ONLY]
27. Parasuraman, R., & Riley, V. (1997). Humans and automation: Use, misuse, disuse, abuse. Human Factors, 39(2), 230-253. https://doi.org/10.1518/001872097778543886 [ABSTRACT ONLY]
28. Elish, M. C. (2019). Moral crumple zones: Cautionary tales in human-robot interaction. Engaging Science, Technology, and Society, 5, 40-60. https://doi.org/10.17351/ests2019.260 [FULL TEXT READ]
29. Kellogg, K. C., Valentine, M. A., & Christin, A. (2020). Algorithms at work: The new contested terrain of control. Academy of Management Annals, 14(1), 366-410. https://doi.org/10.5465/annals.2018.0174 [ABSTRACT ONLY]

### 8.5 Three-party arrangements, cooptation, and algorithmacy background

30. Hancock, J. T., Naaman, M., & Levy, K. (2020). AI-mediated communication: Definition, research agenda, and ethical considerations. Journal of Computer-Mediated Communication, 25(1), 89-100. https://doi.org/10.1093/jcmc/zmz022 [ABSTRACT ONLY]
31. Hohenstein, J., Kizilcec, R. F., DiFranzo, D., Aghajari, Z., Mieczkowski, H., Levy, K., Naaman, M., Hancock, J., & Jung, M. F. (2023). Artificial intelligence in communication impacts language and social relationships. Scientific Reports, 13, Article 5487. https://doi.org/10.1038/s41598-023-30938-9 [ABSTRACT ONLY]
32. Curchod, C., Patriotta, G., Cohen, L., & Neysen, N. (2020). Working for an algorithm: Power asymmetries and agency in online work settings. Administrative Science Quarterly, 65(3), 644-676. https://doi.org/10.1177/0001839219867024 [ABSTRACT ONLY; checked in cooptation-and-algorithmacy Stage 2R]
33. Stark, D., & Pais, I. (2020). Algorithmic management in the platform economy. Sociologica, 14(3), 47-72. https://doi.org/10.6092/issn.1971-8853/12221 [FULL TEXT READ; read in cooptation-and-algorithmacy Stage 2R, note 22 checked in the local copy in this run]
34. Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. Organization Theory, 5(2), 1-24. https://doi.org/10.1177/26317877241257213 [FULL TEXT READ; read in cooptation-and-algorithmacy Stage 2R, not re-read in this run]
35. Watkins, E. A., & Stark, D. (2018). The Möbius organizational form: Make, buy, cooperate, or co-opt? Sociologica, 12(1), 65-80. https://doi.org/10.6092/issn.1971-8853/8364 [FULL TEXT READ; read in cooptation-and-algorithmacy Stage 2R, abstract checked in the local copy in this run]
36. Selznick, P. (1949). TVA and the grass roots: A study in the sociology of formal organization. University of California Press. https://archive.org/details/tvandgrassrootss00selzrich [FULL TEXT READ; read in cooptation-and-algorithmacy Stage 2R, p. 13 definition checked in the local scan in this run]
37. Leese, M., & Matzner, T. (2016, July 26). New knowledges, new problems: Algorithmacy as threat reasoning [Conference presentation abstract]. IAMCR Pre-Conference, Leicester, United Kingdom. https://iamcr.org/sites/default/files/AlgoSurveillancePreconferenceProgramme.pdf [ABSTRACT ONLY; checked in cooptation-and-algorithmacy Stage 2R]

Dropped: Peters et al. (2006) and Reyna and Brainerd (2023), the numeracy items. They bear on the brief's rule for the literacy-to-algorithmacy transition, and this essay does not need them.

### 8.6 Unverified and restricted items

- UNVERIFIED: none in the list above.
- METADATA ONLY: items 7-12. No findings are attributed to them.
- Prior-use search limits: 18 web searches; talks, podcasts, and non-English sources were not searched systematically.
- Internal drafts: the prior essay (open PR #1899) and five AI-drafted lab memos.

---

## 9. Recommended Sources for the Essay

1. Plato (1914), Phaedrus, Fowler translation, Vol. 1 [FULL TEXT READ]
2. Zaborowski (2018), Plato's Phaedrus 253e5-255a1 revisited [FULL TEXT READ]
3. Belfiore (2006), Dancing with the gods [ABSTRACT ONLY]
4. Bryan (2013), review of Werner [FULL TEXT READ]
5. Kitzinger (2024), OpenAI's pharmacy? [FULL TEXT READ]
6. Anthony, Bechky, and Fayard (2023), "Collaborating" with AI [ABSTRACT ONLY]
7. Flathmann, McNeese, Sengupta, and Johnson (2025), LLMs as tools and teammates [ABSTRACT ONLY]
8. Harris-Watson, Byun, and Larson (2026), AI roles and mind perception [ABSTRACT ONLY]
9. Khadpe, Krishna, Fei-Fei, Hancock, and Bernstein (2020), conceptual metaphors [ABSTRACT ONLY]
10. Baird and Maruping (2021), delegation to and from agentic IS artifacts [ABSTRACT ONLY]
11. Lubars and Tan (2019), task delegability [ABSTRACT ONLY]
12. Spitzer et al. (2025), human delegation behavior [ABSTRACT ONLY]
13. Elish (2019), moral crumple zones [FULL TEXT READ]
14. Hancock, Naaman, and Levy (2020), AI-mediated communication [ABSTRACT ONLY]
15. Hohenstein et al. (2023), AI in communication and social relationships [ABSTRACT ONLY]
16. Stark and Vanden Broeck (2024), principles of algorithmic management [FULL TEXT READ, earlier stage]
17. Selznick (1949), TVA and the grass roots [FULL TEXT READ, earlier stage]
