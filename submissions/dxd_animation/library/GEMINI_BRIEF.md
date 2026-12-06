# Brief for a Gemini Deep Research run — DXD animation model paper

Written 2026-12-03 by Claude (Opus 5.5, lead) from `CRITIC_3.md` §5, `GAP_CHECK_3.md` and the S10 thesis brief
in `RUN_REPORT.md`. Paste everything below the line into Gemini. Gemini's report comes back as **leads only**.
A lead enters the library only after it is fetched, carded, verified and hand-checked, the same as in run 3.

---

## Who this is for, and what I need

I am writing a theory paper for *Theoretical Issues in Ergonomics Science*. The paper's title is "Animate the
Decision, Not the Character: An Animator's Model of Decision Experience Design". It proposes a model for
interfaces in which an AI agent stands between a person and a counterpart. Examples are an agent that ranks
sellers and places an order, or one that negotiates or books on the person's behalf. The setting has three
features:

- **Opaque.** The person cannot see the rules the agent applies.
- **Co-optive.** Everything the person types is read by more than one party.
- **Triadic.** The agent's action binds both the person and a counterpart.

The model names three competencies the person needs in this setting:

- idempotent interpretation (knowing which party produced which part of a result);
- intent specification (fixing what the agent must honour);
- intuitive governance tracking (noticing when the rules change).

It then selects techniques from professional animation craft to support those competencies: staging,
key poses with in-betweens, anticipation, and placing a change between moves. It puts those techniques
on the decision rather than on the agent's persona. The paper states seven testable propositions.

I already hold 156 sources, read in full (listed in the appendix; do not return them). A critic's review of
that library found the gaps below. **I need empirical studies, and strong conceptual work, that fill or
contradict them.** Evidence against the model is as valuable to me as evidence for it.

## Rules for this run (please follow all of them)

1. **No reference without a record.** Give a DOI, arXiv id, ISBN or stable URL for every work. If you cannot
   find one, say "no record found" and do not list the work as a source.
2. **Say what you read.** Mark each work *full text read*, *abstract only*, or *metadata only*. Do not
   describe the findings of a work you did not open as if you had read it.
3. **Quote exactly, with a locator.** Every quotation is verbatim and carries a page number, or a section
   number where the source has no pages. Report each number (N, means, test statistics, p, effect size)
   exactly as printed, with its table or page.
4. **Label your inferences.** Where you judge how a study bears on my model, mark it "my reading".
5. **Report nulls and contrary results.** Give a null, a reversal or a failed replication the same space as a
   positive result.
6. **Prefer primary studies to reviews.** Where a review is the only route to a claim, name the primary
   studies it rests on.
7. **Give the version.** Say whether you read the version of record, an author manuscript or a preprint, and
   name the venue if a preprint has since been published.
8. **Novelty statements** take the form "I found no work that … in [databases, date]". Never write "no one has".

## The questions

Each question names the claim it serves, what I already hold (do not return these), what would count, and
what would count against.

### Q1. An AI intermediary whose action binds a counterpart (propositions P6 and P3; the triad)

No source I hold has a counterpart who is bound together with the person. Find empirical studies in which an
AI or automated agent acts for one person and its action commits another party. Cases include:

- automated or LLM negotiation agents facing a human or another agent;
- delegated purchasing and agent-to-agent commerce;
- AI scheduling or booking on someone's behalf;
- algorithmic matching markets;
- human factors settings where automation mediates between two operators (for example, pilot and controller
  through data link).

Report any measures of the person's understanding, oversight, error detection, trust or decision quality, and
any comparison of an agent that binds with one that only advises.
- *Held:* Pattabhiramaiah 2026, Farmer 2026, Wadi 2026, Lange 2026, Balaskas 2026, Manzini 2024.
- *Against:* results where outcomes do not differ between an advising and a binding agent, or where
  people read the agent's interest without help.

### Q2. Persona craft against decision craft within one study (P5)

I hold many studies in which warmth, persona, embodiment or a visible reasoning trace raised ratings of an AI
and reliance on it, right or wrong, without raising accuracy. No source manipulates **both** cues of manner
(persona, anthropomorphism, motion, voice) **and** cues on the decision (uncertainty display, provenance,
structure of the options) in one design. Find factorial or multi-arm studies of this kind.

Outcomes of interest:
- discrimination between right and wrong advice;
- calibration of confidence;
- accuracy against a criterion.

Also find studies in which motion or animation changes the perceived performance of an automated system;
García García et al. (2018, *Human–Computer Interaction*) is the known example, and I want its neighbours and
replications.
- *Held:* Fernandes 2026, Mizrak 2026, Yazan 2026, Kulms 2019, Parmar 2022, Kramer 2025, Takayama 2011,
  Cheng (arXiv 2510.01395).
- *Against:* any result in which character cues improved decision accuracy or discrimination.

### Q3. Advance notice of a rule or mode change (P4; row 3)

Find studies comparing a cued change in an automated system's rules or mode with a silent one. Topics include:

- mode awareness and "automation surprises";
- notification of algorithm or policy updates;
- change blindness in displays;
- updates to an AI model's behaviour.

I especially want:
- studies that vary **when** the change lands (between tasks or decisions, against inside one);
- any study that measures confidence in detection alongside detection itself.

Also locate Gielniak and Thomaz on generated anticipation in robot motion and observers' accuracy in reading
intent (cited by Szafir et al., 2014, p. 359).
- *Held:* Bowden 2021, Riggs 2016, Perry 2020 and 2022, Solomon 2025, Wang 2023, Powers 2021, Vallières 2016,
  Endsley 2017.
- *Against:* results where advance cues raised confidence but not detection, or had no effect.

### Q4. Disclosure, labels and attribution in LLM output (P2; row 1)

Find studies of:

- disclosing an operator's instructions (system prompts), sponsorship or commercial intent in chatbot or
  LLM-search output;
- the effect of source labels on how people attribute parts of a result to the model, the operator or a
  third party;
- any measure of whether people's attributions stay **stable across regenerated replies** to the same prompt;
- source labelling or staging compared with an explanation of the model.

Also find an open copy, or the version of record, of Ostinelli (2024) on unintended effects of explanation.
- *Held:* Rauchfleisch 2026, Gallegos 2026, Eisend 2020, Tang 2025, Wu 2026 (ads), Lee 2024, Carro 2026.
- *Against:* studies where disclosure of intent had no effect or backfired.

### Q5. Commitments the person sets, and whether a recipient can recover the intent (P3; row 2)

Find studies of:

- users setting constraints, plans or "must-haves" that an LLM agent must honour;
- editing an agent's plan before it acts, including He et al. (2025) on user involvement in agent plans, which
  reportedly raised trust in plausible but incorrect plans;
- **the recipient's side**: whether the person who receives an AI-mediated message, order or request can tell
  what the sender intended. The AI-mediated communication literature (Hancock, Naaman and Levy, 2020, and the
  studies after it) is the obvious place to start.
- *Held:* Wu 2022 (AI Chains), Kazemitabaar 2024, Feng 2026, Ma 2026, Yang 2026, Klein 2007.
- *Against:* results where fixing commitments early hurt outcomes or reduced scrutiny.

### Q6. Designers as participants (P7)

Find studies in which designers or design students were given a theory-grounded framework, a set of
guidelines or a list of principles, and the resulting designs or decisions were evaluated. Animation or motion
guidelines for UI are most useful, but any domain counts. Also find studies of whether published HCI or
human factors design guidance is taken up in practice.
- *Held:* May et al. 2014, Gamble 2016, Beaudouin-Lafon 2021, Höök & Löwgren 2012.
- *Against:* results where principles or theory did not change what designers produced.

### Q7. Choosing animation techniques by what the viewer or user must do (gap check for the model's novelty)

I need the closest prior work. Look for:

- frameworks that select animation or motion techniques for interfaces by user task, function or need;
- any work that treats an LLM, chatbot or agent interface as animation or puppetry and derives design methods
  from that reading;
- any work that applies the animator's principles (Thomas and Johnston's list, Lasseter 1987) to AI agent
  interfaces or to decision support.

- *Held:* Cavez 2026, Chevalier 2016, Gonzalez 1996, McKendree 1991, Stark 2024, Maeda & Stark 2025, Jones 2026,
  Wu 2026 (AInimation), Zhang 2026, Pinhanez 2017, Kurian 2025.
- *Known, not yet read* (confirm the record and summarise): Jiang et al. 2026 (doi:10.1186/s41235-026-00724-y),
  Novick et al. 2011 (doi:10.1145/2038476.2038478), Zachary 1986 (doi:10.1207/s15327051hci0201_2), Grella 2026
  (arXiv 2608.10689).
- Finish with a novelty statement in the form under rule 8, for both: (a) selecting **professional animation
  techniques** through **competencies a person needs to decide through an opaque, binding, adaptive AI
  intermediary**; (b) framing an LLM or agent interface as animation **for the user's decisions**.

### Q8. Intuitive judgment when rules are hidden and change (the word "intuitive" in row 3)

I hold no source for when intuition can be trusted under opaque, changing rules. Find:

- Kahneman and Klein (2009) and the work that tests its conditions;
- Hogarth on kind and wicked learning environments;
- folk theories of algorithms, including DeVito (2021);
- studies of how people track changes in a platform's or recommender's rules over time;
- any validated scale of algorithm awareness or algorithmic literacy that could measure the three
  competencies.

- *Against:* evidence that people cannot form accurate intuitions about rules that change.

### Q9. Goals that form during a choice (claim c1)

I hold between-person evidence that shoppers' goals are unformed at the start and firm up during a visit. Find
**within-person** measures of how a person's goal or preference forms or shifts during conversational search,
LLM-assisted shopping or agent-assisted planning, preferably tracked turn by turn.
- *Held:* Lee & Ariely 2006, Kim 2026 (DiscoverLLM), Bates 1989, Klein 2007, Bartosiak 2026, Tack 2026.
- *Against:* studies finding that goals are mostly fixed before the interaction starts.

### Q10. Primary animation sources (claims about the craft)

For each work below, find the bibliographic record of each edition, whether a legal open or library copy
exists, and the pages on timing, anticipation, staging, key poses with in-betweens, and the division of
labour between key animators and in-betweeners:

- Thomas and Johnston, *The Illusion of Life* (I need the first edition's year, publisher and subtitle from a
  record);
- Silvio, "Animation: The New Performance?" (2010, *Journal of Linguistic Anthropology* 20(2)) and *Puppets,
  Gods, and Brands* (2019), p. 52;
- Williams, *The Animator's Survival Kit*;
- Norman McLaren's statement on "movements that are drawn", as printed in *Cinéma 57*, no. 14 (1957), and in
  Sifianos (1995).

Do not reproduce long passages. I need records and locators so I can read the sources myself.

## What to return

1. **One table per question**, with these columns:
   - full citation;
   - DOI or id;
   - version read;
   - read depth;
   - design and N;
   - key result, with numbers and a page or table locator;
   - one verbatim quotation with its page;
   - bearing on my claim (supports, narrows, against; "my reading");
   - access (open, paywalled, not found).
2. **Nearest misses** for each question: works that look relevant but do not test the claim, with one line on
   why.
3. **The novelty statements** for Q7.
4. **A search log**: databases and engines searched, the query strings, the date, and roughly how many results
   you screened per query.
5. **A list of works you could not verify** (no record, or a citation you could not trace to a source), kept
   apart from everything else.

Aim for depth over count: 8–15 well-read works per question is better than 40 abstracts.

## Appendix — works already held (do not return these)

The list is first author, year, title, DOI where one exists. 156 works.

- Abdollahpouri (2020). Multistakeholder recommendation: Survey and research directions — doi:10.1007/s11257-019-09256-1
- Abercrombie (2023). Mirages. On Anthropomorphism in Dialogue Systems — doi:10.18653/v1/2023.emnlp-main.290
- Ai (2026). LLMAdBench: A Human Preference Benchmark for Advertising in LLM Responses — doi:10.48550/arXiv.2609.32533
- Ananny (2018). Seeing without knowing: Limitations of the transparency ideal and its appli — doi:10.1177/1461444816676645
- Anderl (2024). Conversational presentation mode increases credibility judgements during in — doi:10.1038/s41598-024-67829-6
- Anderson (1993). The myth of persistence of vision revisited
- Appel (2012). Does Humanity Matter? Analyzing the Importance of Social Cues and Perceived — doi:10.1155/2012/324694
- Ash (2018). Digital interface design and power: Friction, threshold, transition — doi:10.1177/0263775818767426
- Balaskas (2026). When Interfaces “Act for You”: An Eye-Tracking Experiment on Delegation, Tr — doi:10.3390/mti10030022
- Balebako (2015). The Impact of Timing on the Salience of Smartphone App Privacy Notices — doi:10.1145/2808117.2808119
- Bartosiak (2026). Toward a Theory of Digital Nudging: Properties and Typology of Digital Nudg
- Bates (1989). The Design of Browsing and Berrypicking Techniques for the Online Search In — doi:10.1108/eb024320
- Batista (2026). A Rational Analysis of the Effects of Sycophantic AI — doi:10.48550/arXiv.2602.14270
- Beaudouin-Lafon (2021). Generative Theories of Interaction — doi:10.1145/3468505
- Bettman (1998). Constructive Consumer Choice Processes — doi:10.1086/209535
- Bhat (2025). How Dynamic vs. Static Presentation Shapes User Perception and Emotional Co — doi:10.1145/3708359.3712131
- Bowden (2023). Detecting a Single Automation Failure: The Impact of Expected (But Not Expe — doi:10.1177/00187208211037188
- Buçinca (2020). Proxy Tasks and Subjective Measures Can Be Misleading in Evaluating Explain — doi:10.1145/3377325.3377498
- Bukatman (2012). The Poetics of Slumberland: Animated Spirits and the Animating Spirit — doi:10.1525/9780520951501
- Cameron (2024). The Social Triad Model: Considering the Deployer in a Novel Approach to Tru — doi:10.1007/s12369-023-01048-3
- Carro (2026). Human Attribution of Causality to AI Across Agency, Misuse, and Misalignmen — doi:10.48550/arxiv.2603.13236
- Cavez (2026). Tellimation: Making Narrative Gaps Visible in Children's Storytelling with  — doi:10.48550/arxiv.2610.07039
- Century (2022). Norman McLaren and Proto-Computationality — doi:10.7551/mitpress/10818.003.0005
- Chang (1993). Animation: From Cartoons to the User Interface — doi:10.1145/168642.168647
- Chen (2026). Do Not Think Ahead of Me: High-Personalization Chatbots Can Backfire During — doi:10.1002/mar.70189
- Cheng (2025). Sycophantic AI decreases prosocial intentions and promotes dependence — doi:10.48550/arxiv.2510.01395
- Chevalier (2016). Animations 25 Years Later: New Roles and Opportunities — doi:10.1145/2909132.2909255
- Chiou (2023). Trusting Automation: Designing for Responsivity and Resilience — doi:10.1177/00187208211009995
- Cholodenko (2014). “First Principles” of Animation — doi:10.1215/9780822376811-007
- Cohn (2024). Believing Anthropomorphism: Examining the Role of Anthropomorphic Cues on T — doi:10.1145/3613905.3650818
- Colombatto (2025). The influence of mental state attributions on trust in large language model — doi:10.1038/s44271-025-00262-1
- de Winter (2026). Ergonomics & Human factors: fade of a discipline — doi:10.1080/00140139.2024.2416553
- Dragan (2013). Legibility and predictability of robot motion — doi:10.1109/hri.2013.6483603
- Dragan (2014). An Analysis of Deceptive Robot Motion — doi:10.15607/rss.2014.x.010
- Dragicevic (2011). Temporal Distortion for Animated Transitions — doi:10.1145/1978942.1979233
- Eisend (2020). A Meta-Analysis of the Effects of Disclosing Sponsored Content — doi:10.1080/00913367.2020.1765909
- Endsley (2017). From Here to Autonomy: Lessons Learned From Human–Automation Research — doi:10.1177/0018720816681350
- Epley (2007). On seeing human: A three-factor theory of anthropomorphism — doi:10.1037/0033-295x.114.4.864
- Farmer (2026). Artificial persuasion: profit motives and the persuasiveness of AI sales ag — doi:10.1080/08853134.2026.2688067
- Feng (2026). Cocoa: Co-Planning and Co-Execution with AI Agents — doi:10.1145/3772318.3791673
- Fernandes (2026). Explaining Too Much? Understanding How Large Language Model Reasoning Trace — doi:10.48550/arXiv.2605.25856
- Flyverbom (2016). Transparency: Mediation and the Management of Visibilities
- Frank (2019). Frame by Frame: A Materialist Aesthetics of Animated Cartoons — doi:10.1525/luminos.65
- Furniss (2008). Art in Motion, Revised Edition
- Gallegos (2026). Labeling messages as AI-generated does not reduce their persuasive effects — doi:10.1093/pnasnexus/pgag008
- Gambino (2020). Building a Stronger CASA: Extending the Computers Are Social Actors Paradig — doi:10.30658/hmc.1.5
- Gamble (2016). Transitions in Interface Objects: Searching Databases — doi:10.1155/2016/5916843
- Gentner (1983). Structure-Mapping: A Theoretical Framework for Analogy — doi:10.1207/s15516709cog0702_3
- Gnewuch (2018). Faster is Not Always Better: Understanding the Effect of Dynamic Response D
- Gnewuch (2022). Opposing Effects of Response Time in Human–Chatbot Interaction — doi:10.1007/s12599-022-00755-x
- Gonzalez (1996). Does animation in user interfaces improve decision making? — doi:10.1145/238386.238396
- Guttman (1998). Agent-mediated electronic commerce: a survey — doi:10.1017/s0269888998002082
- Heer (2007). Animated Transitions in Statistical Data Graphics — doi:10.1109/tvcg.2007.70539
- Heider (1944). An Experimental Study of Apparent Behavior — doi:10.2307/1416950
- Hermann (2026). Uncertainty and trust dynamics in consumer–AI agent interactions — doi:10.1002/jcpy.70049
- Hoerl (2015). Seeing Motion and Apparent Motion — doi:10.1111/j.1468-0378.2012.00565.x
- Hollanek (2023). AI transparency: a matter of reconciling design with critique — doi:10.1007/s00146-020-01110-y
- Höök (2012). Strong Concepts: Intermediate-Level Knowledge in Interaction Design Researc — doi:10.1145/2362364.2362371
- Horvitz (1999). Principles of Mixed-Initiative User Interfaces — doi:10.1145/302979.303030
- Jachimowicz (2019). When and why defaults influence decisions: a meta-analysis of default effec — doi:10.1017/bpp.2018.43
- Johnson (2012). Beyond nudges: Tools of a choice architecture — doi:10.1007/s11002-012-9186-1
- Jones (2026). Animating AI: Language Variation and “Enoughness” in Voice User Interfaces — doi:10.1017/s0267190526100312
- Joubert-Laurencin (2014). André Martin, Inventor of Animation Cinema: Prolegomena for a History of Te — doi:10.1515/9781478091950-007
- Kazemitabaar (2024). Improving Steering and Verification in AI-Assisted Data Analysis with Inter — doi:10.1145/3654777.3676345
- Kim (2026). DiscoverLLM: From Executing Intents to Discovering Them — doi:10.48550/arXiv.2602.03429
- Klein (2006). Making Sense of Sensemaking 1: Alternative Perspectives — doi:10.1109/mis.2006.75
- Klein (2007). Flexecution as a Paradigm for Replanning, Part 1 — doi:10.1109/mis.2007.4338498
- Krämer (2025). Tricking into Trusting? The Influence of Social Cues of a Generative AI on  — doi:10.1145/3771844
- Kulms (2019). More Human-Likeness, More Trust? The Effect of Anthropomorphism on Self-Rep — doi:10.1145/3340764.3340793
- Kurian (2025). Once upon an AI: Six scaffolds for child-AI interaction design, inspired by — doi:10.1016/j.ijcci.2025.100788
- LaMarre (2009). The Anime Machine
- Lange (2026). Unilateral Relationship Revision Power in Human-AI Companion Interaction — doi:10.48550/arXiv.2603.23315
- Lasseter (1987). Principles of traditional animation applied to 3D computer animation — doi:10.1145/37401.37407
- Lee (2006). Shopping Goals, Goal Concreteness, and Conditional Promotions — doi:10.1086/504136
- Lee (2024). One vs. Many: Comprehending Accurate Information from Multiple Erroneous an — doi:10.1145/3630106.3662681
- Leveson (2000). Intent specifications: an approach to building human-centered specification — doi:10.1109/32.825764
- Lewis (2026). Invisible Strings: Deriving Puppetry Principles and their Hidden Connection — doi:10.48550/arxiv.2607.03289
- Lima (2023). Blaming Humans and Machines: What Shapes People's Reactions to Algorithmic  — doi:10.1145/3544548.3580953
- Lipshitz (2001). Taking stock of naturalistic decision making — doi:10.1002/bdm.381
- Luger (2016). \"Like Having a Really Bad PA\": The Gulf between User Expectation and Expe — doi:10.1145/2858036.2858288
- Ma (2021). Take over Gradually in Conditional Automated Driving: The Effect of Two-sta — doi:10.1080/10447318.2020.1860514
- Ma (2026). Zoro: Active Controls to Support Rule Following in Vibe Coding — doi:10.1145/3830398.3830629
- Maeda (2025). Anthropomorphism as Social Affordance: Charting the Co-Animation of Chatbot — doi:10.1609/aies.v8i2.36664
- Magliano (2011). The Impact of Continuity Editing in Narrative Film on Event Segmentation — doi:10.1111/j.1551-6709.2011.01202.x
- Maier (2022). No evidence for nudging after adjusting for publication bias — doi:10.1073/pnas.2200300119
- Manzini (2024). Should Users Trust Advanced AI Assistants? Justified Trust As a Function of — doi:10.1145/3630106.3658964
- May (2003). Using Film Cutting Techniques in Interface Design — doi:10.1207/s15327051hci1804_1
- May (2014). Collocating Interface Objects: Zooming into Maps — doi:10.1145/2556288.2557279
- McCloud (1993). Understanding Comics
- McKendree (1991). Film Techniques Applied to the Design and Use of Interfaces — doi:10.1109/hicss.1991.183959
- Mizrak (2026). The Social Intelligence Reliance Halo: Perceived Social Understanding, Epis — doi:10.3390/jintelligence14100248
- Mori (2012). The Uncanny Valley [From the Field] — doi:10.1109/mra.2012.2192811
- Natale (2019). If software is narrative: Joseph Weizenbaum, artificial intelligence and th — doi:10.1177/1461444818804980
- Ngai (2004). Animatedness — doi:10.4159/9780674041523-003
- Norman (1986). Cognitive Engineering — doi:10.1201/9780367807320-3
- Parmar (2022). Designing empathic virtual agents: manipulating animation, voice, rendering — doi:10.1007/s10458-021-09539-1
- Pattabhiramaiah (2026). Agentic AI and the New Architecture of Marketing Relationships — doi:10.1177/00222429261481116
- Payne (1992). Behavioral Decision Research: A Constructive Processing Perspective — doi:10.1146/annurev.ps.43.020192.000511
- Perry (2020). Investigating the Effects of Interruptions and Reliable Cueing on Change De — doi:10.1177/1071181320641307
- Perry (2022). The Impact of Natural Visual Interruptions and Cueing on Detecting Changes  — doi:10.1177/1071181322661398
- Pinhanez (2017). Design Methods for Personified Interfaces — doi:10.5220/0006487500270038
- Poornikoo (2024). Model evaluation in human factors and ergonomics (HFE) sciences; case of tr — doi:10.1080/1463922x.2023.2233591
- Powers (2023). Examining the Effect of Interruptions at Different Breakpoints and Frequenc — doi:10.1177/00187208211009010
- Rauchfleisch (2026). Toward Meaningful Transparency for AI Chatbots: Disclosing Persuasive Inten — doi:10.48550/arxiv.2608.11794
- Ribeiro (2012). The Illusion of Robotic Life: Principles and Practices of Animation for Rob — doi:10.1145/2157689.2157814
- Riggs (2016). The Development and Evaluation of Countermeasures to Tactile Change Blindne — doi:10.1177/0018720815625739
- Ruddell (2008). From the 'Cinematic' to the 'Anime-ic': Issues of Movement in Anime — doi:10.1177/1746847708091890
- Saracay (2026). Beyond expert users: agents should help users construct preferences, not ju — doi:10.48550/arxiv.2606.30863
- Schimmelpfennig (2025). Humanlike AI Design Increases Anthropomorphism but Yields Divergent Outcome — doi:10.48550/arXiv.2512.17898
- Schneider (2018). Digital nudging — doi:10.1145/3213765
- Schulz (2019). Animation Techniques in Human-Robot Interaction User Studies: A Systematic  — doi:10.1145/3317325
- Schwan (2000). Do film cuts facilitate the perceptual and cognitive organization of activi — doi:10.3758/bf03213801
- Shanahan (2023). Role play with large language models — doi:10.1038/s41586-023-06647-8
- Sheridan (2002). Humans and Automation: System Design and Research Issues
- Shi (2026). The Siren Song of LLMs: How Users Perceive and Respond to Dark Patterns in  — doi:10.1145/3772318.3791149
- Shneiderman (1984). Response time and display rate in human performance with computers — doi:10.1145/2514.2517
- Siles (2019). The Mutual Domestication of Users and Algorithmic Recommendations on Netfli — doi:10.1093/ccc/tcz025
- Silvio (2010). Animation: The New Performance? — doi:10.1111/j.1548-1395.2010.01078.x
- Silvio (2019). Puppets, Gods, and Brands: Theorizing the Age of Animation from Taiwan — doi:10.1515/9780824880989
- Simon (1955). A Behavioral Model of Rational Choice — doi:10.2307/1884852
- Simonson (2008). Will I like a \"medium\" pillow? Another look at constructed and inherent p — doi:10.1016/j.jcps.2008.04.002
- Siskind (2024). Would you be impressed: applying principles of magic to chatbot conversatio — doi:10.3389/frobt.2024.1256937
- Slovic (1995). The Construction of Preference — doi:10.1037/0003-066x.50.5.364
- Smith (2008). Edit Blindness: The relationship between attention and global change blindn — doi:10.16910/jemr.2.2.6
- Smith (2012). The Attentional Theory of Cinematic Continuity — doi:10.3167/proj.2012.060102
- Solomon (2025). Assessing Policy Updates: Toward Trust-Preserving Intelligent User Interfac — doi:10.48550/arxiv.2510.10616
- Stanton (2002). Developing and validating theory in ergonomics science — doi:10.1080/14639220210124085
- Stanton (2006). Distributed situation awareness in dynamic systems: theoretical development — doi:10.1080/00140130600612762
- Stark (2024). Animation and Artificial Intelligence — doi:10.1145/3630106.3658995
- Steinman (2000). Phi is not beta, and why Wertheimer's discovery launched the Gestalt revolu — doi:10.1016/s0042-6989(00)00086-9
- Subramonyam (2024). Bridging the Gulf of Envisioning: Cognitive Challenges in Prompt Based Inte — doi:10.1145/3613904.3642754
- Szafir (2014). Communication of Intent in Assistive Free Flyers — doi:10.1145/2559636.2559672
- Tack (2026). LLMs Get Lost in Evolving User Intent — doi:10.48550/arXiv.2607.20734
- Takayama (2011). Expressing Thought: Improving Robot Readability with Animation Principles — doi:10.1145/1957656.1957674
- Tan (2026). The Impact of Response Latency and Task Type on Human-LLM Interaction and P — doi:10.1145/3772318.3790716
- Tang (2025). Ads that Talk Back: Implications and Perceptions of Injecting Personalized  — doi:10.1145/3770640
- Thomas (1981). Disney Animation [subtitle 'The Illusion of Life' unchecked]
- Thomas (2001). Applying cartoon animation techniques to graphical user interfaces — doi:10.1145/502907.502909
- Tschang (2010). The Outsourcing of “Creative” Work and the Limits of Capability: The Case o — doi:10.1109/tem.2009.2028325
- Vaithilingam (2025). Semantic Commit: Helping Users Update Intent Specifications for AI Memory a
- Vallières (2016). Supporting dynamic change detection: using the right tool for the task — doi:10.1186/s41235-016-0033-4
- von Hippel (2016). CROSSROADS—Identifying Viable “Need–Solution Pairs”: Problem Solving Withou — doi:10.1287/orsc.2015.1023
- Wadi (2026). Shopping by algorithm: How agentic AI deploys human heuristics as a surroga — doi:10.48550/arxiv.2609.28372
- Wadi (2026). Whom Do AI Agents Serve? Role-Induced Sponsorship Bias in Decision Models a — doi:10.48550/arXiv.2609.17989
- Wang (2023). Watch Out for Updates: Understanding the Effects of Model Explanation Updat — doi:10.1145/3544548.3581366
- Weinmann (2016). Digital Nudging — doi:10.1007/s12599-016-0453-1
- Weizenbaum (1966). ELIZA—A Computer Program For the Study of Natural Language Communication Be — doi:10.1145/365153.365168
- Wells (1998). Understanding Animation
- Wertheimer (1912). Experimentelle Studien über das Sehen von Bewegung
- Wertheimer (2012). Experimental Studies on Seeing Motion — doi:10.7551/mitpress/9222.003.0003
- Wu (2022). AI Chains: Transparent and Controllable Human-AI Interaction by Chaining La — doi:10.1145/3491102.3517582
- Wu (2026). Ads in AI Chatbots? An Analysis of How Large Language Models Navigate Confl — doi:10.48550/arXiv.2604.08525
- Wu (2026). AInimation: Animating from Prompt to AI-Generated Responses — doi:10.48550/arxiv.2607.18507
- Yang (2026). What Prompts Don't Say: Understanding and Managing Underspecification in LL — doi:10.18653/v1/2026.findings-acl.441
- Yazan (2026). The Decision to Verify: How Warmth and User Characteristics Shape Reliance  — doi:10.48550/arXiv.2605.28498
- Zhang (2026). Narrative Keyframing for Generative Creative Writing — doi:10.1145/3830398.3830586
