> [Written by an Opus 5.5 subagent, 2026-12-03, from OpenAlex records and abstracts only (no full text read). The lead checked four abstract quotations (Pak 2024, Zhang & Abdullah 2026, Krämer 2025 IVA, Knor 2026); all held. Shortlist only: nothing here is carded or citable.]

# Screen of the 2026-12-03 OpenAlex hits: F15, F17, F19, F20, F21, G3

Screener: subagent, 2026-12-03. Input: records in `search/{F15,F17,F19,F20,F21,G3}.jsonl` with
`date == "2026-12-03"` and `source == "openalex"`. Abstracts were fetched read-only from
`https://api.openalex.org/works/<id>`, one call a second, with no contact address, and rebuilt from
`abstract_inverted_index`. Every statement about a paper below comes from its OpenAlex record (title,
venue, year, DOI, OA URL) or from that abstract. "Abstract" in a cell means I read the abstract in this
task. "Title only" means I did not. Relevance judgements, rankings and "why it might matter" are **my
readings**, not findings of the papers. None of the full texts was read. Every finding reported here is
**unverified against the full text**.

## Counts

| | n |
|---|---|
| Records in scope (date 2026-12-03, source openalex) | **568** (F15 1, F17 50, F19 150, F20 198, F21 97, G3 72) |
| Already held (`in_registry` non-null, or a DOI or close-title match to `cards/*.md` or `TRACKER.tsv`) | **20** (F19 12, F20 5, G3 2, F21 1) |
| Same OpenAlex work hit by two facets (counted once from here on) | 2 (Chen 2025 "Rethinking Subjective Trust", W4416890217, F17+F19; Gokcek 2020, F21+G3) |
| Unique records left to screen | **546** |
| Screened out on title, venue and year | **420** |
| OpenAlex work records fetched for an abstract | **126** |
| — abstract text present and read | 116 |
| — no abstract in OpenAlex, or only a thesis or proceedings note (judged on title only) | 10 (Łajewska 2026; Yu 2023; van der Linden 2026; Sauka 2026; Reeves 2011; Hayes 2017; Chung & Williamson 2017; Bertelsen 2004; Lachman 1997; Koda 1996) |
| Shortlisted | **25** |
| Near misses listed | 20 |

The 20 held records: kim2024not, Buçinca 2020 (DOI match), lai2023towards, fok2024search, fogliato2022,
bucinca2021, senoner2024explainable, zhang2020effect, vasconcelos2023explanations, hase2020evaluating,
schoeffer2024explanations, chen2023understanding, Gentner 1983 (×2: DOI match and gentner1983structure),
"Film techniques applied to the design and use of interfaces" (DOI match), "Model evaluation in HFE
sciences" (DOI match), stanton2006distributed, lasseter1987principles, stark2024animation,
schulz2019animation.

F15 contributed one new record in this window (Lu et al. 2024, "Responsible AI Pattern Catalogue"). I read
its abstract: it is a catalogue of governance and engineering practices with no test of a cue or of
timing. I screened it out. **None of this window's hits gives P4 a test of a cued, between-decision change.**

## Flagged first: hits that cut against a claim as drafted

All five come from abstracts only, and every one is unverified against the full text.

1. **P5, "It fails if character craft raises decision quality."** Pak, Rovira & McLaughlin 2024,
   *Ergonomics*. The abstract reports that participants with a polite-toned chatbot "showed modestly higher
   sensitivity in detecting hallucinations and a more conservative response bias" (abstract) than those with
   a neutral-toned one. My reading: tone is a character cue, and detecting hallucinations is a decision-quality
   outcome. If the full text bears this out, it is a direct counter-instance, and it sits in an ergonomics
   journal. The abstract calls the effects "modest" (abstract).
2. **P5, same clause.** Zhang & Abdullah 2026, *Behavioral Sciences*. The abstract reports that
   "Anthropomorphism exhibited an inverted U-shaped relationship with decision outcomes" (abstract), with
   metacognitive calibration moderating the reliance–decision-quality link. My reading: an inverted U implies
   that some anthropomorphism raises decision outcomes relative to none. Unverified: the abstract does not say
   how "decision outcomes" was measured, or whether it is accuracy.
3. **P5, first clause (character craft raises liking and confidence).** Krämer, Kühn, Horstmann et al. 2025,
   IVA. The abstract reports that manipulated anthropomorphic cues "neither influenced the intention to use the
   chatbot nor the trust in it" (abstract), although *perceived* anthropomorphism predicted trust. My reading:
   the manipulation did not move the subjective outcome that P5 assumes it moves. The library already holds a
   different Krämer et al. 2025 paper ("Tricking into Trusting?", TiiS), so the two should be read together.
4. **P2 and P4 (a cue or label changes scrutiny).** Knor, Reiss, Möller et al. 2026, *Computers in Human
   Behavior Reports*. In a preregistered conjoint with N = 1,417, the abstract reports that "verifiability
   attributes did not significantly increase the probability of verification choice compared to their
   absence" (abstract), and that high-credibility sources reduced verification. My reading: a displayed
   source label did not make people check. That is the failure mode P2 and P4 must rule out.
5. **P5, second clause (decision craft raises quality "without that rise in confidence").** Dzvapatsva,
   Ncube, Chinhamo et al. 2026, EDUCON. The abstract reports that exemplar and text explanations gave higher
   debugging accuracy *and* greater confidence (abstract). My reading: decision-side craft moved accuracy and
   confidence together. The evidence is weak (one cohort, education conference), so it is listed as a near
   miss, not on the shortlist.

A related warning, not a contradiction: Bo et al. 2025 (rank 3) report that people "became more confident
after making wrong reliance decisions in certain contexts" (abstract). That is the confidence-without-accuracy
pattern that P4's "fails if" clause names.

## Shortlist (ranked)

Claim codes follow `tools/build_index.py` CLAIMS. "OA" means the OpenAlex record carries an `oa_url`, which
I did not open.

| # | facet | first author, year, title | venue | DOI | claim(s) | what the abstract says (paraphrase; source: abstract) | why it might matter / what it cannot show (my reading) | full text? |
|---|---|---|---|---|---|---|---|---|
| 1 | F19 | Pak 2024, "Polite AI mitigates user susceptibility to AI hallucinations" | Ergonomics | 10.1080/00140139.2024.2434604 | p5, m5 | Between-subjects quiz with a polite vs neutral-toned chatbot that sometimes hallucinated. Signal detection showed modestly higher sensitivity and a more conservative bias with the polite AI. | The strongest counter-instance to P5 in this set, and in an HF/E journal. Cannot show whether confidence or liking also rose, or whether tone acts as a character cue or as a hedging cue. Read the full text before anything is drafted. | OA (OSF) |
| 2 | F19 | Zindulka 2026, "The AI Memory Gap: Users Misremember What They Created With AI or Without" | CHI 2026 | 10.1145/3772318.3791494 | p2, m1 | Preregistered study, N = 184. A week later, the odds of correctly attributing the source (with or without AI) dropped after AI use, most steeply in mixed workflows. A computational source-memory model was fitted. | Measures attribution accuracy, P2's outcome, with source monitoring as the frame. Cannot show the effect of a label: it measures the gap, not a fix. Its source is self vs AI, not the paper's seats. | OA |
| 3 | F19 | Bo 2025, "To Rely or Not to Rely? Evaluating Interventions for Appropriate Reliance on Large Language Models" | CHI 2025 | 10.1145/3706598.3714097 | p5, p4, m5 | Randomised, N = 400, LSAT and estimation tasks, three reliance interventions. Interventions reduced over-reliance but generally did not improve appropriate reliance. Confidence rose after wrong reliance in some contexts. | Measures confidence and accuracy in one sample, which is what F19 asked for. Gives a calibration failure that P4 and P5 must beat. Cannot show a character manipulation. | OA (arXiv) |
| 4 | F17 | Knor 2026, "Determinants of verification behavior in generative search: Evidence from a conjoint experiment" | Computers in Human Behavior Reports | 10.1016/j.chbr.2026.101056 | p2, m1, p4 | Preregistered conjoint, N = 1,417. Verification disclaimers and cited sources did not raise the choice to verify. High-credibility sources lowered it. Prior doubt drove verification. | Cuts against a label or cue working by itself (see flag 4). The outcome is verification intention, not attribution accuracy. | OA |
| 5 | F19 | Zhang 2026, "AI Chatbot Anthropomorphism and Consumer Decision-Making: A Dual-Pathway Calibration Model" | Behavioral Sciences | 10.3390/bs16081269 | p5, m5 | Three experiments, N = 832. Anthropomorphism works through an affective-trust pathway and an uncertainty pathway. Inverted-U relation with decision outcomes. Calibration moderates the link from reliance to decision quality. | Bears on P5 both ways (see flag 2). Cannot show what "decision outcomes" means until read. MDPI venue. | OA |
| 6 | F19 | Krämer 2025, "My AI is not My (Virtual) Friend: When Anthropomorphic Design Cues in Human-Chatbot Interactions do not Foster Trust" | IVA 2025 | 10.1145/3717511.3747077 | p5, m5 | Between-subjects, N = 323, Snapchat My AI with vs without humanlike cues. Cues did not change trust or use intention. Perceived anthropomorphism predicted trust through "friend" perception. | Null on P5's subjective clause (see flag 3). No decision-accuracy outcome. | OA |
| 7 | F19 | Konopka 2026, "Explainability in AI: Comparing Human-Like and System-Like Trust Repair Strategies" | Information Systems Frontiers | 10.1007/s10796-026-10751-1 | p5, m5 | N = 261, after a chatbot error. Human-like repair (apologies, questions) and XAI repair restored subjective trust to similar levels, but XAI repair gave significantly more actual continuance decisions. | A dissociation between subjective trust and behaviour across character-side and decision-side repairs, close to P5's form. Continuance is not decision quality. | OA |
| 8 | F19 | Delaunay 2025, "Impact of Explanation Techniques and Representations on Users' Comprehension and Confidence in Explainable AI" | PACM HCI | 10.1145/3711011 | p2, p5 | User study in two domains. The explanation technique mainly affected comprehension. The graphical representation affected confidence. | A presentation-level manipulation moved confidence while a content-level one moved comprehension, which is P5's split in XAI form. Not LLMs; no character cue. | OA |
| 9 | F19 | Gómez 2024, "How large language model-powered conversational agents influence decision making in domestic medical triage contexts" | Frontiers in Computer Science | 10.3389/fcomp.2024.1427463 | p5 | N = 49 laypeople, rational vs empathic LLM persona. Personas were distinguishable but did not change weight of advice. AI advice improved triage accuracy and raised confidence. | An LLM persona manipulation with an accuracy outcome, which F19 wanted. The null on persona fits P5. Small sample. | OA |
| 10 | F20 | Kruse 2022, "How Designers Use Design Principles: Design Behaviors and Application Modes" | JAIS | 10.17705/1jais.00759 | p7 | Think-aloud protocols with experienced IS designers given design principles. Finds design behaviours and application modes, and forward- and backward-chaining pathways. | The nearest empirical account of what designers do with a principles list, the comparison condition of P7. No comparison with a competency or user-side account. | OA |
| 11 | F20 | Pauletto 2013, "Film and theatre-based approaches for sonic interaction design" | Digital Creativity | 10.1080/14626268.2012.752754 | m4 | Borrows techniques from film sound and theatre for sonic interaction design. States that knowing "how humans listen and interpret sound is the first step" (abstract). | An HCI borrowing from a craft whose stated warrant is an account of the receiver, the form §4.4 takes from May et al. Cannot show whether that form is usual. | closed |
| 12 | G3 / F21 | Barker 2019, "Intersubjective Traps over Tricks on the Kazakhstani Puppet Stage: Animation as Dicentization" | Journal of Linguistic Anthropology | 10.1111/jola.12227 | c7, c4, c6 | Treats puppet animation as dicentization, achieved through "a complex participant framework" (abstract). A director's change of technique transformed social relations, and coordinating animation assigns values to participants. | Same journal as Silvio 2010. Gives a participant-framework (triadic) account of animation that c7 could cite beside Silvio. Not about interfaces. | OA (UCL preprint) |
| 13 | G3 | Lachman 1997, "Animist interface: experiments in mapping character animation to computer interface" | MIT MS thesis (DSpace) | none | m7, c9 | **Title only**: the OpenAlex abstract is the thesis note. | The title names mapping character animation onto the interface. It needs checking against m7 and c9 before the gap claim stands. From the title it seems to map *character* animation, which the model holds back, not decision competencies (my reading, unverified). | OA (MIT handle) |
| 14 | F17 | Wallat 2025, "Correctness is not Faithfulness in Retrieval Augmented Generation Attributions" | ICTIR 2025 | 10.1145/3731120.3744592 | m1, p2 | Separates citation correctness from citation faithfulness (whether the model actually relied on the cited document). Up to 57% of citations lack faithfulness (post-rationalised). | Supports §5.2's warning that a label must name the seat that actually produced the result: a correct-looking label can be post hoc. A system measure, not a user study. | OA (arXiv) |
| 15 | F17 | Laban 2026, "LLMs Get Lost In Multi-Turn Conversation" | ICLR 2026 | 10.48550/arxiv.2505.06120 | c1, p2 | Simulations over 200,000+ conversations. Performance falls by an average of 39% from single-turn to multi-turn, mostly through higher unreliability. Models make early assumptions and do not recover. | Evidence for c1 (underspecified, moving goals) and for variability across turns and regenerations, which P2 tests. Simulated users, not people. | OA |
| 16 | F20 | Yildirim 2023, "Investigating How Practitioners Use Human-AI Guidelines: A Case Study on the People + AI Guidebook" | CHI 2023 | 10.1145/3544548.3580900 | p7 | Interviews with 31 practitioners. The guidebook is used for education, cross-functional communication and internal resources, and practitioners want support for early ideation and problem formulation. | Describes designers' use of a guideline list, P7's comparison condition. No outcome comparison. | OA |
| 17 | F20 | Mateer 2017, "Directing for Cinematic Virtual Reality: how the traditional film director's craft applies to immersive environments and notions of presence" | Journal of Media Practice | 10.1080/14682753.2017.1305838 | m4 | Carries film-directing craft to cinematic VR, linking "suspension of disbelief" and "presence" through "transportation theory" (abstract). | A second craft borrowing warranted through a psychological account of the receiver (my reading). VR, not decisions. | OA |
| 18 | F21 | Choo 2014, "Hyperbolic Nationalism: South Korea's Shadow Animation Industry" | Mechademia: Second Arc | 10.5749/mech.9.2014.0144 | m2, c6 | Abstract (first page of text): the Japanese animation industry is built on vast subcontracting networks, with about 700 studios, and relies heavily on subcontractors in China, the Philippines, Thailand and Taiwan. | A production study of work done by other hands. The abstract does not say which stage (in-betweens vs keys) is subcontracted; read before any claim about in-betweening is made. | closed |
| 19 | F21 | Tomoya 2021, "Business and production" | Routledge chapter | 10.4324/9781315123707-3 | m2 | Japanese studios rely on subcontracted production and freelance labour, outsourced to East Asia, and Japan was itself a subcontractor for US animation from the 1960s. | Same use as rank 18. Again, the abstract does not name keys or in-betweens. | closed |
| 20 | F21 | Redrobe (Beckman, ed.) 2014, *Animating Film Theory* | Duke UP (De Gruyter record) | 10.1515/9781478091950 | c4, c5 | Edited collection on animation and film theory. The abstract lists contributors including Bukatman, Cholodenko, Gunning and LaMarre. | An open-access route to chapters by authors the library holds only as metadata (Bukatman, Cholodenko, Lamarre). Which chapters bear on c4 and c5 is unverified. | OA (De Gruyter PDF) |
| 21 | F21 | Watzky 2023, "The Dynamism of Anime Images: The Case of the 'Kanada-style' Movement" | Journal of Anime and Manga Studies | 10.21900/j.jams.v4.1195 | c5, m3 | Kanada turned the constraints of limited animation around through drawing and timing. Uses Gunning's "potential movement", "rhythm" and "tension" (abstract). | A peer-reviewed statement of limited-animation timing craft, which F21 asked for. Aesthetic, not functional. | OA |
| 22 | F20 | Lupetti 2021, "Designerly Ways of Knowing in HRI: Broadening the Scope of Design-oriented HRI Through the Concept of Intermediate-level Knowledge" | HRI 2021 | 10.1145/3434073.3444668 | m4 | Argues that designerly HRI work is under-credited when judged only by user studies, and uses intermediate-level knowledge to legitimise it. | Supports naming the model's knowledge form (strong concepts, intermediate-level knowledge) in the robot literature the paper already uses. No transfer warrant. | OA |
| 23 | F19 (P2 comparator) | Wang 2022, "Effects of Explanations in AI-Assisted Decision Making: Principles and Comparisons" | ACM TiiS | 10.1145/3519266 | p2 | Three randomised experiments with four XAI methods. Many explanations met none of the three desired properties (understanding, recognising uncertainty, calibrated trust) when people had little domain expertise. | Supports P2's bet that explaining the model is a weak comparator. No source label tested. | OA |
| 24 | F19 | Crolic 2021, "Blame the Bot: Anthropomorphism and Anger in Customer–Chatbot Interactions" | Journal of Marketing | 10.1177/00222429211045687 | p5, m5 | Five studies (field data and four experiments). For angry customers, chatbot anthropomorphism lowered satisfaction, firm evaluation and purchase intention, through inflated expectations of the chatbot's efficacy. | Character cues inflate attributed competence, which is P5's first clause, with a cost. No accuracy outcome. | OA |
| 25 | F19 | Pizzi 2023, "I, chatbot! the impact of anthropomorphism and gaze direction on willingness to disclose personal information and behavioral intentions" | Psychology & Marketing | 10.1002/mar.21813 | c6, p5 | Two experiments with a real chatbot in simulated shopping. Anthropomorphism affected competence perceptions, and the chain ran through skepticism and trust to more willingness to disclose personal information. | Character craft raising disclosure to the operator is co-optive in the paper's sense (c6). Not a decision-quality outcome. | OA |

### Facet anchors present in this set but not carded

These were named as anchors in FACETS_3_*. The dedupe found no card, tracker or registry match for them,
so they are listed apart and not ranked.

- Zhou, Hwang, Ren & Sap 2024, ACL, 10.18653/v1/2024.acl-long.198 (F19). Abstract read: users "rely heavily
  on LM generations, whether or not they are marked by certainty" (abstract). OA.
- Malone 1982, CHI, 10.1145/800049.801756 (F20). Abstract read: lessons from games for enjoyable
  interfaces. Closed.
- Dul et al. 2012, *Ergonomics*, 10.1080/00140139.2012.661087 (F20). Abstract read: HFE is a systems
  approach, design driven, with performance and well-being as outcomes. OA.
- Narayanan Venkit et al. 2024, arXiv 2410.22349 (F17). This is the preprint of the FAccT 2025 anchor.
  Abstract read: user study, N = 21, 16 answer-engine limitations and design recommendations. Card the FAccT
  version.
- Gentner & Markman 1997, *American Psychologist*, 10.1037/0003-066x.52.1.45 (F20). Abstract read:
  structural alignment extended from analogy to similarity. Closed.

## Near misses (one line each)

1. Dzvapatsva 2026, EDUCON, 10.1109/educon67543.2026.11574352: explanation style moved debugging accuracy and confidence together (abstract). See flag 5. Weak venue, one cohort.
2. Chung & Williamson 2017, *Applied Ergonomics*, 10.1016/j.apergo.2017.07.003: theory vs practice in HFE journals from 1960 to 2010. Title only (no abstract); fits F20's "what HF/E theory is" kind.
3. Glover 2020, RCA PhD thesis: "Animatory thinking", tacit knowledge in animation practice treated as a design discipline (abstract). Could bear on c8 and m4. OA.
4. Hapsari & Pieschl 2026, IJHCI, 10.1080/10447318.2026.2690098: no consistent evidence that agent anthropomorphism buffers trust decline. Measures compliance and performance (abstract).
5. Cuber et al. 2026, NordiCHI, 10.1145/3829807.3829910: more humanlike VR assistants were paid more, although interviewees said they preferred non-humanlike ones (abstract). Behaviour, not decision quality.
6. Heßler et al. 2026, KIT/AISeL, 10.5445/ir/1000199060: anthropomorphic cues raised perceived warmth and competence, and competence was associated with donations (abstract). The outcome is prosocial, not accuracy.
7. Tal et al. 2024, IJHCI, 10.1080/10447318.2024.2348843: manipulates the decision-maker (AI vs human), and explanations narrowed the perception gap (abstract). Perceptions only, so a weak tie to P2's seat label.
8. Bauer et al. 2023, ISR, 10.1287/isre.2023.1199: explanations drive mental-model adjustments subject to confirmation bias, with spillovers (abstract). A risk of P2's explanation comparator.
9. Bansal et al. 2019, HCOMP, 10.1609/hcomp.v7i1.5285: the parsimony and stochasticity of an AI's error boundary shape mental models and team performance (abstract). Bears on m3; not the held bansal2019updates.
10. Do, Ostrand & Weisz 2024, arXiv 2405.20434: source highlights and reference numbers raised trust ratings, N = 104 (abstract). Trust only. The spaces library's `do2025factuality` may be the later version: check.
11. Seo et al. 2026, arXiv 2605.28565: provider-level differences explain 88–96% of citation-quality variance (abstract). Operator-side evidence for c3.
12. Clark, Shen & Howe 2025, arXiv 2504.01205: users "cannot effectively specify how they want information presented" (abstract). Bears on m2 and P3 intent specification.
13. Hobert et al. 2023, IJHCS, 10.1016/j.ijhcs.2023.103108: higher-engagement chatbot modes raised subjective learning but not objective learning (abstract). A subjective/objective split, but not from a character cue.
14. Rebholz et al. 2024, *Technology, Mind, and Behavior*, 10.1037/tmb0000136: explanations and interactivity raised advice taking from ChatGPT, N = 472 (abstract). Weight of advice, not accuracy.
15. Lekaviciute et al. 2023, OMEE, 10.15388/omee.2023.14.89: a humorous chatbot greeting raised conversion-to-lead (giving contact details) (abstract). Character craft serving the operator (c6).
16. Liu & Xie 2025, Proc. IMechE B, 10.1177/09544054251383969: a structure-mapping function model gave higher design quality on meta-function problems (abstract). F20 design-by-analogy, engineering.
17. Keane 1997, JEP:LMC, 10.1037/0278-7393.23.4.946: causal structure and order affect analogical mapping difficulty (abstract). Supports the "relational structure" warrant.
18. Gould & Lewis 1983, CHI, 10.1145/800045.801579: usability principles are not intuitive to designers, set against reliance on guidelines (abstract). Old P7 background.
19. Bourgault, Wei & Jacobs 2025, DIS, 10.1145/3715336.3735766: AniMate combines direct manipulation and natural-language prompts on timeline "narrative motion blocks" (abstract). Generative AI used for animation, not animation used as a lens on AI. Not a G3 close hit (my reading).
20. Łajewska & Balog 2026, LNCS, 10.1007/978-3-032-21300-6_44, "Trust Me on This: A User Study of Trustworthiness for RAG Responses". Title only (no abstract in OpenAlex; OA arXiv 2601.14460).

## Notes for the lead

- G3: no hit in this window reads an LLM or agent interface as animation and draws a decision-design method
  from it, judged on the abstracts read. The one title to check by hand is Lachman 1997 (rank 13), which has
  no abstract in OpenAlex.
- F21: no hit dates McLaren's "movements that are drawn". None states key/in-between division of labour in
  its abstract. Choo 2014 and Tomoya 2021 describe subcontracting only in general terms.
- One F19 hit is dubious: Li 2024, "Anthropomorphic AI Language and Its Psychological Influence on Consumer
  Trust and Decision Intention", in *Journal of Carcinogenesis* (10.64149/j.carcinog.23.1.633-637). The venue
  does not fit the topic. I screened it out.
- Scratch files (not part of the library): `sets.json` holds the held/rest split, and `dl/abstracts.json`
  the fetched OpenAlex fields, both in this folder.
