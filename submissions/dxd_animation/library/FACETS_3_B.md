# dxd_animation facets, run 3, part B (F15, F17, F18)

> **[Drafted by Claude (Fable 5.2 subagent), 2026-12-02, run `dxda-lib-2026-12`, stages S1–S2.]** Three
> facets for the propositions P4, P2 and P3 of `../PAPER.md` §6. The format follows `FACETS.md`:
> `tools/search.py Fn --from FACETS_3_B.md` reads the `**Queries:**` bullets. Marks: **[R: id]** a Crossref
> or OpenAlex record matched author, title and year today (2026-12-02); `pointer: key` an existing card in a
> lab library (`registry.tsv`, 4,695 rows, checked today). Nothing below comes from memory: I looked up each
> anchor today and list only those for which a record came back. Works I searched for and did not find are
> named at the end of each facet, not listed as anchors. No card prose here.

## Where the claims sit

| Facet | Claims | Paper sections | Target (new) |
|---|---|---|---|
| F15 Anticipated change | m3, p4 | §5.4, §6 (P4) | 6–9 |
| F17 Attribution and provenance | m1, p2 | §5.2, §6 (P2) | 6–9 |
| F18 Commitments and provisional output | m2, p3 | §5.3, §6 (P3) | 6–9 |

## F15 Anticipated change: change blindness, rule-change notification, warning cues, calibration (m3, p4)

**Establish.** P4 has no support in the library. The two read tests of an anticipatory cue (Szafir et al.,
2014; Takayama et al., 2011) raised confidence or appeal and left accuracy flat. P4 makes two claims that can
be tested apart. The first is about the cue: a rule change announced beforehand is detected more often than a
silent one, and confidence follows detection. The second is about placement: a change landed between
decisions is detected more often than one landed inside a decision. Four literatures bear on these claims.
Change blindness shows which unannounced changes people miss, and whether a cue repairs the miss.
Interruption research tests the placement claim directly: it compares a notice delivered at a task boundary
with one delivered mid-task. Human-factors work on mode awareness and warnings shows what an announced
change of automation behaviour does to detection. The fourth literature is nearest the paper's case: studies
of AI model updates, platform algorithm changes and policy-change notices, where the rule that changes is
the operator's. The facet needs studies that measure detection or accuracy, and it needs results against P4
as much as results for it.

**Queries:**
- `change blindness interface design monitoring displays`
- `change detection event boundaries task switching`
- `interruption timing task boundaries notification performance`
- `mode awareness automation surprises mode transition annunciation`
- `software update changes user mental model notification`
- `AI model update human-AI team backward compatibility user study`
- `privacy policy change notification timing users notice`
- `algorithm change announcement platform users awareness adaptation`
- `warning cue forewarning detection accuracy confidence calibration`
- `advance notice automation reliability change trust calibration`

**Anchors.**
- Rensink, O'Regan & Clark 1997, "To see or not to see: The need for attention to perceive changes in scenes", *Psychological Science* [R: 10.1111/j.1467-9280.1997.tb00427.x]. The base finding for unannounced change.
- Simons & Rensink 2005, "Change blindness: Past, present, and future", *Trends in Cognitive Sciences* [R: 10.1016/j.tics.2004.11.006]. The review.
- Varakin, Levin & Fidler 2004, "Unseen and unaware: Implications of recent research on failures of visual awareness for human-computer interface design", *Human-Computer Interaction* [R: 10.1207/s15327051hci1904_9]. Change blindness carried to interfaces.
- Durlach 2004, "Change blindness and its implications for complex monitoring and control systems design and operator training", *Human-Computer Interaction* [R: 10.1207/s15327051hci1904_10].
- DiVita, Obermayer, Nugent & Linville 2004, "Verification of the change blindness phenomenon while managing critical events on a combat information display", *Human Factors* [R: 10.1518/hfes.46.2.205.37340]. An HF test in an operational display.
- Adamczyk & Bailey 2004, "If not now, when? The effects of interruption at different moments within task execution", CHI [R: 10.1145/985692.985727]. The placement claim, tested for interruptions.
- Bailey & Konstan 2006, "On the need for attention-aware systems", *Computers in Human Behavior* [R: 10.1016/j.chb.2005.12.009].
- Iqbal & Bailey 2008, "Effects of intelligent notification management on users and their tasks", CHI [R: 10.1145/1357054.1357070]. Notices deferred to breakpoints.
- Hirsch, Moretti, Leichtmann, Koch & Nitsch 2025, "Opportune moments for task interruptions", *Frontiers in Psychology* [R: 10.3389/fpsyg.2024.1465323], added S1 from the lookup. Open access.
- Swallow, Zacks & Abrams 2009, "Event boundaries in perception affect memory encoding and updating", *JEP: General* [R: 10.1037/a0015631]. Why a boundary is the place to update.
- Sarter & Woods 1997, "Team play with a powerful and independent agent: Operational experiences and automation surprises on the Airbus A-320", *Human Factors* [R: 10.1518/001872097778667997].
- Nikolic & Sarter 2001, "Peripheral visual feedback", *Human Factors* [R: 10.1518/001872001775992525]. A cue for uncommanded mode transitions, with detection measured.
- Wogalter, Conzola & Smith-Jackson 2002, "Research-based guidelines for warning design and evaluation", *Applied Ergonomics* [R: 10.1016/s0003-6870(02)00009-1].
- Egelman, Tsai, Cranor & Acquisti 2009, "Timing is everything? The effects of timing and placement of online privacy indicators", CHI [R: 10.1145/1518701.1518752]. Timing of a notice against a purchase decision.
- Balebako, Schaub, Adjerid, Acquisti & Cranor 2015, "The impact of timing on the salience of smartphone app privacy notices", ACM CCS workshop SPSM [R: 10.1145/2808117.2808119], added S1 from the lookup.
- Srivastava, Nushi, Kamar, Shah & Horvitz 2020, "An empirical analysis of backward compatibility in machine learning systems", KDD [R: 10.1145/3394486.3403379]. The engineering side of Bansal et al. 2019.

**Target.** 6 new. Stretch: 9. At least two must be tests of timing (boundary against mid-task) and at
least two must concern a change made by a system's operator (model update, algorithm change, policy change).

**Pointers.** designeth: `sarterwoods1995` (mode error and awareness). dxdfound: `bansal2019updates` (also
monograph), `lee2023learning` (learning traps and change blindness), `kahneman2009conditions`,
`zhang2020effect`, `wischnewski2023measuring`, `ancker2017effects` (alert fatigue; also monograph).
monograph: `mohanty2025what` (model updates in AI-infused systems), `devito2021adaptive` (also coordsov;
lima and research `devito2021`; dial `devito-2021-adaptive-folk-theorization`), `devito2017algorithms`.
hospitality: `hatherley2025moving` (update opacity). spaces: `ongchoco2023` (event boundaries and
anchoring), `bernhard2025`, `pitts2023`, `alakmeh2026` (micro-interruptions). research:
`obaroeldorfhirsch2020` (ignored policies). This library: `szafir2014communication`,
`takayama2011expressing`, `smith2008edit`, `magliano2011impact`, `pinhanez2017design`, `chang1993animation`.

**Searched, no record matched.** Sarter, Woods & Billings, "Automation surprises" (handbook chapter):
Crossref and OpenAlex returned the 1997 A-320 paper instead. Altmann & Trafton, "Task interruption:
Resumption lag and the role of cues": OpenAlex holds it as a 2004 Cognitive Science Society proceedings
paper (W82234358) with no DOI; listed here as a lead, not an anchor.

## F17 Attribution and provenance in LLM output; stability across regenerations (m1, p2)

**Establish.** P2 compares three aids: a label that names the seat which produced a result, an explanation of
the model, and nothing. Its outcomes are the accuracy of a person's attribution and its stability when the
reply is regenerated. The library holds the craft side (staging; Gonzalez 1996) and a warning (Lewis et al.,
2026). It holds no study of a source label in LLM output and none of regenerated replies. Five literatures
bear on P2. Work on citations in generative search measures whether a displayed source changes trust or
verification. Sponsorship disclosure in advertising is the closest existing test of a seat label: it measures
whether a reader recognises that the retailer paid. Studies of advertising inside chatbot replies carry that
test to LLMs. Studies of inconsistent LLM generations measure what regeneration does to a reader. The fifth
literature, on explanation, sets the comparison condition: XAI studies report when an explanation changes
understanding and when it only changes confidence. A sixth, smaller literature measures how people divide
responsibility among developer, operator, model and user. The facet needs studies whose outcome is
attribution accuracy or recognition, and not trust alone.

**Queries:**
- `source attribution citations LLM responses user trust verification`
- `generative search engine citation accuracy user perception`
- `sponsored content disclosure label recognition native advertising`
- `advertising in LLM chatbot responses disclosure user detection`
- `responsibility attribution AI agent developer user blame experiment`
- `inconsistency across multiple LLM responses user perception reliance`
- `provenance label AI-generated content user understanding`
- `why am I seeing this explanation recommender ad transparency user understanding`
- `process transparency versus outcome explanation algorithmic decision user comprehension`
- `AI assistant conflict of interest disclosure on whose behalf users`

**Anchors.**
- Liu, Zhang & Liang 2023, "Evaluating verifiability in generative search engines", Findings of EMNLP [R: 10.18653/v1/2023.findings-emnlp.467]. How often displayed citations support the sentence.
- Narayanan Venkit, Laban, Zhou, Mao & Wu 2025, "Search engines in the AI era: A qualitative understanding to the false promise of factual and verifiable source-cited responses", FAccT [R: 10.1145/3715275.3732089].
- Ding, Facciani, Joyce, Poudel et al. 2025, "Citations and trust in LLM generated responses", AAAI [R: 10.1609/aaai.v39i22.34550].
- Lee, Son, Kim, Kim et al. 2024, "One vs. many: Comprehending accurate information from multiple erroneous and inconsistent AI generations", FAccT [R: 10.1145/3630106.3662681]. Regeneration as the manipulated variable.
- Wojdynski & Evans 2016, "Going native: Effects of disclosure position and language on the recognition and evaluation of online native advertising", *Journal of Advertising* 45(2) [R: 10.1080/00913367.2015.1115380; online 2015, print 2016]. Label position and wording against recognition.
- Amazeen & Wojdynski 2018, "The effects of disclosure format on native advertising recognition", *Journalism* [R: 10.1177/1464884918754829], added S1 from the lookup.
- Zelch, Hagen & Potthast 2024, "A user study on the acceptance of native advertising in generative IR", CHIIR [R: 10.1145/3627508.3638316]. Paid placement inside generated replies.
- Rader, Cotter & Cho 2018, "Explanations as mechanisms for supporting algorithmic transparency", CHI [R: 10.1145/3173574.3173677]. Kinds of explanation compared.
- Ostinelli, Bonezzi & Lisjak 2024, "Unintended effects of algorithmic transparency: The mere prospect of an explanation can foster the illusion of understanding", *Journal of Consumer Psychology* 35(2) [R: 10.1002/jcpy.1416; online 2024, print 2025], added S1 from the lookup.
- Johnson, Hashtroudi & Lindsay 1993, "Source monitoring", *Psychological Bulletin* [R: 10.1037/0033-2909.114.1.3]. The cognitive account of attributing a content to its source.
- Awad, Levine, Kleiman-Weiner, Dsouza et al. 2020, "Drivers are blamed more than their automated cars when both make mistakes", *Nature Human Behaviour* 4(2) [R: 10.1038/s41562-019-0762-8; online 2019].
- Lima, Grgić-Hlača & Cha 2021, "Human perceptions on moral responsibility of AI: A case study in AI-assisted bail decision-making", CHI [R: 10.1145/3411764.3445260].

**Target.** 6 new. Stretch: 9. At least two must manipulate a label or disclosure and measure recognition
of the source; at least one must manipulate regeneration.

**Pointers.** spaces: `kim2025` (explanations, sources and inconsistencies in LLM reliance), `cholim2026`
(source-attribution display, eye tracking), `do2025factuality`. dxdfound: `gero2024supporting`,
`kim2024not`, `fok2024search`, `bansal2021whole` (also designeth `bansal2021`), `hase2020evaluating`,
`alufaisan2021explainable`, `schemmer2023appropriate`, `vasconcelos2023explanations`, `kroll2021outlining`,
`chan2024visibility`, `ehsan2021expanding`. hospitality: `buellnorton2011labor` (operational transparency),
`belanche2020` (responsibility after service failure). designeth: `c2pa_content_provenance_standard`,
`floridi2016`. research: `cobbe2023` (accountability in algorithmic supply chains). This library:
`gonzalez1996does`, `lewis2026invisible`, `ananny2018seeing`, `chang1993animation`, `thomas2001applying`.

**Searched, no record matched.** None; every work I looked up for this facet returned a record.

## F18 Commitments and provisional output: mixed initiative, editable plans, keyframed LLM work (m2, p3)

**Establish.** P3 compares an interface in which a person fixes a few binding commitments, with the output
between them marked provisional, against free prompting. Its outcomes are decision quality and whether the
counterpart can trace a result back to the person's intent. The library already holds the nearest builds
(`zhang2026narrative`, `pinhanez2017design`) and the two owners of "intent specification"
(`leveson2000intent`, `vaithilingam2025semantic`); none of them is to be carded again. What the library
lacks is measured comparison. Five literatures supply it. Mixed-initiative interaction states who holds the
initiative and when. Plan-then-execute and co-planning interfaces for LLM agents let a user edit a plan
before the agent acts, and several report task performance against a chat baseline. Studies of structured
against free-form prompting test the comparison condition of P3 directly. Work on uncertainty highlighting
and previews tests what marking output as provisional does to reliance. Commitment devices, from behavioural
economics, test whether binding oneself in advance improves a later decision. No hit is expected on the
second outcome of P3, the counterpart's tracing of intent; the facet should say so if the search confirms it.

**Queries:**
- `mixed-initiative interaction user control commitment agent`
- `editable plan LLM agent user study plan-then-execute`
- `co-planning human-AI agents steering verification`
- `structured prompting versus free-form prompting outcome quality user study`
- `intent elicitation clarifying questions LLM agent task specification`
- `user constraints preserved across LLM generation pinned requirements interface`
- `commitment device precommitment decision support system`
- `uncertainty highlighting provisional AI output overreliance`
- `preview before commit undo agent actions irreversible confirmation`
- `underspecified prompts LLM user intent requirements specification`

**Anchors.**
- Allen, Guinn & Horvitz 1999, "Mixed-initiative interaction", *IEEE Intelligent Systems* [R: 10.1109/5254.796083; Crossref spells the third author "Horvtz"].
- Wu, Terry & Cai 2022, "AI Chains: Transparent and controllable human-AI interaction by chaining large language model prompts", CHI [R: 10.1145/3491102.3517582]. Fixed steps with generated content between them.
- Kazemitabaar, Williams, Drosos, Grossman et al. 2024, "Improving steering and verification in AI-assisted data analysis with interactive task decomposition", UIST [R: 10.1145/3654777.3676345].
- Feng, Pu, Latzke, August et al. 2026, "Cocoa: Co-planning and co-execution with AI agents", CHI [R: 10.1145/3772318.3791673].
- Masson, Malacria, Casiez & Vogel 2024, "DirectGPT: A direct manipulation interface to interact with large language models", CHI [R: 10.1145/3613904.3642462]. Direct manipulation against a chat baseline.
- Liu, Sarkar, Negreanu, Zorn et al. 2023, "'What it wants me to say': Bridging the abstraction gap between end-user programmers and code-generating large language models", CHI [R: 10.1145/3544548.3580817].
- Dang, Goller, Lehmann & Buschek 2023, "Choice over control: How users write with large language models using diegetic and non-diegetic prompting", CHI [R: 10.1145/3544548.3580969].
- Tankelevitch, Kewenig, Simkute, Scott et al. 2024, "The metacognitive demands and opportunities of generative AI", CHI [R: 10.1145/3613904.3642902].
- Yang, Shi, Ma, Liu et al. 2026, "What prompts don't say: Understanding and managing underspecification in LLM prompts", Findings of ACL [R: 10.18653/v1/2026.findings-acl.441], added S1 from the lookup.
- Vermeulen, Luyten, van den Hoven & Coninx 2013, "Crossing the bridge over Norman's gulf of execution: Revealing feedforward's true identity", CHI [R: 10.1145/2470654.2466255]. The preview before the act.
- Terry & Mynatt 2002, "Side views: Persistent, on-demand previews for open-ended tasks", UIST [R: 10.1145/571985.571996].
- Min & Xia 2025, "Feedforward in generative AI: Opportunities for a design space", arXiv [R: 10.48550/arxiv.2502.14229], added S1 from the lookup.
- Bryan, Karlan & Nelson 2010, "Commitment devices", *Annual Review of Economics* [R: 10.1146/annurev.economics.102308.124324].

**Target.** 6 new. Stretch: 9. At least three must report a measured comparison with a chat or free-prompt
baseline. Do not card: Zhang & Davis 2026, Pinhanez 2017, Vaithilingam et al. 2025, Leveson 2000 (held).

**Pointers.** This library: `horvitz1999principles`, `subramonyam2024bridging`, `zhang2026narrative`,
`pinhanez2017design`, `vaithilingam2025semantic`, `leveson2000intent`, `thomas2001applying`,
`luger2016like`. spaces: `he2025plan` (plan-then-execute, trust and team performance), `kumar2026plan`
(plan mode for spreadsheet agents), `ghosh2026` (forcing functions for execution plans), `liu2026adalens`,
`park2026` (supervising coding agents), `vasconcelos2024` (uncertainty highlighting), `spatharioti2025`
(LLM search and consumer choice). dxdfound: `dietvorst2018overcoming` (a narrow channel of control; also
monograph, designeth, research), `shneiderman1997maes`, `shneiderman1997direct`, `hutchins1985direct`,
`kim2024not`, `bucinca2021trust`, `gilbert2015strategic`. designeth: `zamfirescupereira2023` (why
non-experts fail at prompts). monograph: `amershi2019guidelines`.

**Searched, record found later.** "Magentic-UI" (a human-in-the-loop agent interface with co-planning and
action approval): Crossref and OpenAlex first returned Magentic-One (arXiv 2411.04468) and unrelated works.
A later lookup returned it and the arXiv API confirmed the record: Mozannar, H., Bansal, G., et al. (2025).
Magentic-UI: Towards Human-in-the-loop Agentic Systems. arXiv:2507.22358v1. [R: arXiv:2507.22358] It is on
the "seen" list in `triage/RUN3_B.md`, not on the shortlist.

**Pointers added after the search.** dxdfound `chen2026comparing` and spaces `chen2026cua` (the same preprint,
arXiv:2604.04918, oversight strategies for computer-use agents); spaces `kasibatla2026` (arXiv:2604.05203,
matched by title; the registry row has no DOI). For F17: research `salvi2026`
(arXiv:2604.04263), spaces `martinboyle2026`, and the tool's registry tags `sun2026reason` and `shi2026siren`.
For F15 the tool also tagged `koskinen-etal-2026-dynamic-trust-formation`.

## Totals

Target 18 new across the three facets; stretch 27. Every pointer key above was checked against
`registry.tsv` on 2026-12-02.
