# dxd_animation facets, run 3, part A (F14, F16, F20)

> **[Drafted by Claude (Fable 5.2, research subagent), 2026-12-02, run `dxda-lib-2026-12`, stage S1.]**
> Same format and marks as `FACETS.md`. S2 searches from this file
> (`python3 -I tools/search.py F14 --from FACETS_3_A.md`). **[R: id]** means a Crossref, OpenAlex or
> Open Library record matched author, title and year today (2026-12-02); **[unconfirmed]** means no
> record matched. Every pointer key was checked against `registry.tsv` today. Nothing below comes from
> memory: where I remembered a work, I searched for it and listed it only when a record came back.
> Claims are those of `tools/build_index.py` (c1, c3, m4, m6, p6, p7).

## Where the claims sit

| Facet | Claims | Paper sections | New (target) |
|---|---|---|---|
| F14 Emergent goals | c1 | §1, §2, §5.3 (last paragraph) | 6–9 |
| F16 Triadic intermediaries | c3, m6, p6 | §1 (third paragraph), §2.2, §4.3 (last paragraph), §6 P6 | 6–9 |
| F20 Method warrant | m4, p7 | §4.4, §6 P7, relevance statement | 6–9 |

## F14 Emergent goals: goal discovery in conversational search and agent-assisted choice (c1)

**Establish.** The paper opens on a commuter who starts out shopping for a raincoat and finds, while
talking to an agent, that an umbrella is what they need. Runs 1 and 2 found no source for a goal that
moves during the interaction: every c1 card keeps the goal fixed (`RUN_REPORT.md`, "For Roger", item 1;
`CRITIC.md`, §1). This facet asks one question: is the moving goal established somewhere, or is it the
author's contribution? Four literatures could hold it. Information science has treated the
information need as unformed or changing since the 1960s. Conversational search and conversational
recommenders may model a need that changes within a session, or may assume a latent target, as Saracay
et al. do. Behavioural decision research holds that preferences are built during choice; the facet
needs to know whether that covers a change of *goal* (raincoat to umbrella) or only a change of
weights within a fixed goal. Naturalistic decision making and design studies describe goals that are
discovered while acting. The facet must also find any study of LLM chats or agent-assisted shopping
that measures a goal or intent changing mid-session, because that would be the direct evidence.

**Queries:**
- `goal change during conversational search`
- `evolving information need exploratory search`
- `anomalous state of knowledge information need`
- `intent shift multi-turn conversation large language model`
- `preference discovery during choice consumer`
- `conversational recommender system evolving user preferences critiquing`
- `goal discovery replanning naturalistic decision making`
- `problem reformulation dialogue AI assistant user study`
- `conversational shopping assistant LLM consumer needs elicitation`
- `ill-defined goals problem solution co-evolution`

**Anchors.**
- Taylor 1968, "Question-negotiation and information seeking in libraries", *College & Research Libraries* [R: 10.5860/crl_29_03_178]. The need as something negotiated in dialogue with an intermediary.
- Belkin, Oddy & Brooks 1982, "ASK for information retrieval: Part I. Background and theory", *Journal of Documentation* [R: 10.1108/eb026722]. The anomalous state of knowledge. Belkin's 1980 article of the same idea is [unconfirmed: no Crossref or OpenAlex record matched].
- Bates 1989, "The design of browsing and berrypicking techniques for the online search interface", *Online Review* [R: 10.1108/eb024320]. The candidate source for a query that changes as the search goes on.
- Kuhlthau 1991, "Inside the search process", *JASIS* [R: 10.1002/(sici)1097-4571(199106)42:5<361::aid-asi6>3.0.co;2-#].
- Marchionini 2006, "Exploratory search: From finding to understanding", *CACM* [R: 10.1145/1121949.1121979]. White & Roth 2009, *Exploratory Search* [R: 10.1007/978-3-031-02260-9], the book-length treatment.
- Vakkari 2001, "A theory of the task-based information retrieval process", *Journal of Documentation* [R: 10.1108/eum0000000007075].
- Radlinski & Craswell 2017, "A theoretical framework for conversational search", CHIIR [R: 10.1145/3020165.3020183]. Zamani, Trippas, Dalton & Radlinski 2023, "Conversational information seeking", *FnTIR* [R: 10.1561/1500000081]. Shah & Bender 2022, "Situating search", CHIIR [R: 10.1145/3498366.3505816].
- Jannach, Manzoor, Cai & Chen 2021, "A survey on conversational recommender systems", *ACM Computing Surveys* [R: 10.1145/3453154]. Chen & Pu 2011, "Critiquing-based recommenders: Survey and emerging trends", *UMUAI* [R: 10.1007/s11257-011-9108-6].
- Ariely, Loewenstein & Prelec 2003, "'Coherent arbitrariness': Stable demand curves without stable preferences", *QJE* [R: 10.1162/00335530360535153]. Simonson 2005, "Determinants of customers' responses to customized offers", *Journal of Marketing* [R: 10.1509/jmkg.69.1.32.55512].
- Klein 2007, "Flexecution as a paradigm for replanning, Part 1", *IEEE Intelligent Systems* [R: 10.1109/mis.2007.4338498]; Part 2 [R: 10.1109/mis.2007.107]. NDM on goals revised during execution.
- Dorst & Cross 2001, "Creativity in the design process: Co-evolution of problem–solution", *Design Studies* [R: 10.1016/s0142-694x(01)00009-6]. Schön 1983, *The Reflective Practitioner* [R: OL3466056W]. Suchman 1987, *Plans and Situated Actions* [R: OL4962782W].

**Target.** 6–9 new. The priority order is: (1) any empirical study of goal or intent change inside an
LLM or agent conversation; (2) the information-science sources that state the changing need (Bates,
Belkin et al., Taylor); (3) one conversational-search framework and one conversational-recommender
survey, read for whether the need is latent-and-fixed or moving; (4) one NDM source (Klein 2007) and
one design-studies source (Dorst & Cross 2001).

**Pointers.** dxda: `bettman1998constructive`, `payne1992behavioral`, `slovic1995construction`,
`simonson2008will`, `chen2026do`, `saracay2026beyond`, `subramonyam2024bridging`, `lipshitz2001taking`,
`klein2006making`, `norman1986cognitive`, `wadi2026shopping`. dxdfound: `kahneman2009conditions`,
`hogarth2015two`, `suh2023sensecape`. research: `haublmurray2003`. lima: `suchman2007` (the 2007
edition of Suchman). spaces: `spatharioti2025`.

## F16 Triadic intermediaries: agentic commerce, multi-stakeholder recommenders, AI principal–agent (c3, m6, p6)

**Establish.** The paper's setting is an agent that sits between a buyer and a retailer, "evaluates and
binds both parties … under a rule that neither of them wrote" (PAPER §1), and answers to an operator
with interests of its own. Prior support is indirect: Stanton 2006 has no interested third party, and
Cameron 2024's Deployer is proposed and untested (`RUN_REPORT.md`, item 3; `CRITIC.md`, §3.2). The
facet needs four things. First, the recommender-systems literature that already names the triad
(consumer, provider, platform) and treats the system's own objective as a stakeholder. Second, the
economics and law of an intermediary whose interest diverges from both sides: biased intermediation,
steering, principal–agent problems with AI agents, loyalty and fiduciary duty. Third, the 2024–2026
record on agentic commerce and any experiment in which people delegate a purchase to an agent. Fourth,
human-factors or HCI work with two human parties and an automated intermediary, which is what P6
(gains are larger when the intermediary binds a counterpart) would be tested against. A study that
compares a dyadic advisor with a binding intermediary would bear on P6 directly.

**Queries:**
- `multistakeholder recommender systems`
- `AI shopping agent delegation consumer experiment`
- `principal-agent problem AI agents`
- `agentic commerce platform intermediary`
- `AI agent loyalty conflict of interest user deployer`
- `sponsored recommendations conversational assistant advertising trust`
- `biased intermediary steering consumers platform`
- `algorithmic consumers delegated purchase decisions`
- `human factors multiple stakeholders automation third party`
- `multi-principal AI assistant conflicting interests`

**Anchors.**
- Abdollahpouri, Adomavicius, Burke, Guy et al. 2020, "Multistakeholder recommendation: Survey and research directions", *UMUAI* [R: 10.1007/s11257-019-09256-1]. Burke 2017, "Multisided fairness for recommendation", arXiv [R: 10.48550/arxiv.1707.00093].
- Jannach & Adomavicius 2016, "Recommendations with a purpose", RecSys [R: 10.1145/2959100.2959186]. The provider's purpose beside the consumer's.
- Aguirre, Dempsey, Surden & Reiner 2020, "AI loyalty: A new paradigm for aligning stakeholder interests", *IEEE Transactions on Technology and Society* [R: 10.1109/tts.2020.3013490].
- Benthall & Shekman 2023, "Designing fiduciary artificial intelligence", EAAMO [R: 10.1145/3617694.3623230].
- Hadfield & Koh 2025, "An economy of AI agents", arXiv [R: 10.48550/arxiv.2509.01063]. Shahidi, Rusak, Manning, Fradkin et al. 2025, "The Coasean singularity? Demand, supply, and market design with AI agents", NBER working paper [R: 10.3386/w34468].
- Gorwa 2019, "What is platform governance?", *Information, Communication & Society* [R: 10.1080/1369118x.2019.1573914].
- Erickson 2026, "Who does your AI work for? Designing conversational agents as digital fiduciaries", CUI [R: 10.1145/3816046.3816299] — `pointer: erickson2026` (research, abstract only; the registry row has no DOI, so `search.py` may not tag it).
- Yang, Zhu, Zhu, Enríquez et al. 2026, "Multi-user large language model agents", arXiv [R: 10.48550/arxiv.2604.08567], found today while looking for another title; unread.
- Not confirmed today, so not anchors: a Microsoft "Magentic Marketplace" paper and a "multi-principal assistance games" paper [unconfirmed: no Crossref or OpenAlex record matched my query]. S2 lists them only if a record turns up.

**Target.** 6–9 new. The priority order is: (1) an experiment on delegating purchases to an AI agent,
or on advertising and sponsored placement inside an assistant's answers; (2) the multistakeholder
recommender survey; (3) one loyalty or fiduciary paper; (4) one economics paper on agent-mediated
markets not already carded; (5) one HF or HCI paper with two human parties and an automated
intermediary. The `research` and `coordsov` libraries already hold the platform-economics core in full
text, so those stay pointers.

**Pointers.** research: `allouah2025`, `bichler2026`, `lucier2026`, `rothschild2025`,
`stockerlehr2025`, `busch2025`, `kolt2025`, `galelkinkoren2017`, `erickson2026`,
`chauhanjayswal2026`, `bilgihan2026`, `hasan2025`, `xuyang2026`, `riedldesai2025`,
`kasirzadehgabriel2025`, `hagiuwright2015b`, `haubltrifts2000`, `xiaobenbasat2007`. coordsov:
`hagiu2011intermediaries`, `decorniere2019model`, `teh2022intermediation`, `khurana2002market`.
dxdfound: `zhu2026choose`, `liu2026sovereignnegotiation`, `shavit2023practices`, `hancock2020ai`.
monograph: `cui2025end`. dxda: `cameron2024social`, `stanton2006distributed`, `chiou2023trusting`,
`endsley2017from`, `wadi2026shopping`, `guttman1998agent`.

## F20 Method warrant: cross-domain design transfer and theory-building in HF/E (m4, p7)

**Establish.** §4.4 says borrowing a craft needs a warrant and takes its form from May, Dean and
Barnard (2003): craft reaches interface design only through "an intermediate psychological account"
(p. 332) of what the craft does to its receiver. One source carries that claim. The facet needs three
kinds of support. First, the cognitive and design-research account of analogical transfer: what makes
a far analogy carry (shared relational structure, not surface features) and when design-by-analogy
helps or misleads. Second, HCI's own record of borrowing from an art or craft (theatre, film, games,
performance) and what each borrower offered as warrant, so that §4.4 can say whether "through an
account of the receiver" is the usual form or a stricter one. HCI also has a vocabulary for the kind of
knowledge the model is (intermediate-level knowledge, strong concepts), and a critique of metaphor as a
design tool. Third, what a theory paper in ergonomics is expected to do: statements in TIES and
*Ergonomics* on theory in HF/E, against which the relevance statement and P7 (competencies beat a
principles list for designers) are written. A study that compares designers given principles with
designers given a user-side account would bear on P7 directly.

**Queries:**
- `analogical reasoning in design cross-domain transfer`
- `design by analogy far analogies`
- `structure-mapping analogy`
- `theatre metaphor human-computer interaction design`
- `film techniques interaction design cinematic`
- `craft knowledge interaction design intermediate-level knowledge`
- `game design lessons for user interface design`
- `theory in human factors and ergonomics discipline`
- `theory building ergonomics science conceptual model propositions`
- `design guidelines versus principles designers use study`

**Anchors.**
- Gentner 1983, "Structure-mapping: A theoretical framework for analogy", *Cognitive Science* [R: 10.1207/s15516709cog0702_3]. Gick & Holyoak 1980, "Analogical problem solving", *Cognitive Psychology* [R: 10.1016/0010-0285(80)90013-4].
- Christensen & Schunn 2007, "The relationship of analogical distance to analogical function and preinventive structure: The case of engineering design", *Memory & Cognition* [R: 10.3758/bf03195939]. Moreno, Hernández, Yang, Otto et al. 2014, "Fundamental studies in design-by-analogy", *Design Studies* [R: 10.1016/j.destud.2013.11.002].
- Laurel 1991, *Computers as Theatre* [R: OL3922230W; no Crossref record for the book]. Theatre carried into interface design.
- Benford, Giannachi, Koleva & Rodden 2009, "From interaction to trajectories", CHI [R: 10.1145/1518701.1518812]. Performance practice carried into HCI as a framework.
- Malone 1982, "Heuristics for designing enjoyable user interfaces", CHI [R: 10.1145/800049.801756]. Games carried into interface design.
- Hoffman & Ju 2014, "Designing robots with movement in mind", *Journal of Human-Robot Interaction* [R: 10.5898/jhri.3.1.hoffman].
- Höök & Löwgren 2012, "Strong concepts: Intermediate-level knowledge in interaction design research", *TOCHI* [R: 10.1145/2362364.2362371]. Blackwell 2006, "The reification of metaphor as a design tool", *TOCHI* [R: 10.1145/1188816.1188820]. Dourish 2006, "Implications for design", CHI [R: 10.1145/1124772.1124855].
- Karwowski 2005, "Ergonomics and human factors: The paradigms for science, engineering, design, technology and management of human-compatible systems", *Ergonomics* [R: 10.1080/00140130400029167]. Dul, Bruder, Buckle, Carayon et al. 2012, "A strategy for human factors/ergonomics: Developing the discipline and profession", *Ergonomics* [R: 10.1080/00140139.2012.661087]. Wilson 2000, "Fundamentals of ergonomics in theory and practice", *Applied Ergonomics* [R: 10.1016/s0003-6870(00)00034-x].
- In TIES itself: Karwowski 2000, "A commentary from the Editor-in-Chief" [R: 10.1080/146392200308435]; Karwowski 2003, "Purely editorial: A theory, design and practice of ergonomics" [R: 10.1080/1463922031000150472]; Dempsey, Wogalter & Hancock 2000, "What's in a name?" [R: 10.1080/146392200308426]; Hancock & Diaz 2002, "Ergonomics as a foundation for a science of purpose" [R: 10.1080/14639220210123798]; Hollnagel & Dekker 2024, "The ironies of 'human factors'" [R: 10.1080/1463922x.2024.2443976].
- Dekker & Hollnagel 2004, "Human factors and folk models", *Cognition, Technology & Work* [R: 10.1007/s10111-003-0136-9]. A standard for what counts as a construct in HF, which the unvalidated competencies must meet.

**Target.** 6–9 new. The priority order is: (1) two TIES statements on theory (an editorial and one
article on what HF/E theory is); (2) Gentner 1983 and one design-by-analogy study with a finding on far
analogies; (3) two HCI borrowings from an art or craft, read for their warrant (Laurel; Benford et
al.); (4) Höök & Löwgren 2012 for the knowledge form; (5) Blackwell 2006 as the critique.

**Pointers.** dxda: `may2003using`, `kurian2025once`, `pinhanez2017design`, `lewis2026invisible`,
`dragicevic2011temporal`, `gonzalez1996does`. research: `ketokivi2017` (reasoning by analogy in
theory), `oswick2011`, `whettenfelinking2009`, `accard2020` (theory borrowing), `whetten1989`,
`deterding2011`. ptanim: `hayesroth2006puppetry`.

## Totals

Targets: 6–9 new per facet, 18–27 across the three. Anchors marked [unconfirmed] today: Belkin 1980
(the article); the "Magentic Marketplace" paper; the "multi-principal assistance games" paper.
