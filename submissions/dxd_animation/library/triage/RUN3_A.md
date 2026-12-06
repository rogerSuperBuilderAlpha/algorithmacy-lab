# Triage, run 3, part A: F14, F16 and F20

> **[Drafted by Claude (Fable 5.2 subagent), 2026-12-02; run `dxda-lib-2026-12`, stages S1–S2, facets F14, F16
> and F20.]** This note ranks candidates for cards. It holds no card prose and no manuscript prose. Every work
> below came back as a record today from Crossref, OpenAlex, the arXiv API, Semantic Scholar, Consensus or
> OpenCitations; I list nothing from memory. "Abstract only" means I read the abstract in that record and
> nothing else. Words in quotation marks are the abstract's unless a different locator follows them. Where a
> record had no abstract I say "record only" and make no claim about the finding. An arXiv record with no
> publisher DOI is given by its arXiv id. I downloaded no PDF. I checked each proposed key and each DOI against
> `registry.tsv` and against `cards/`; none collides. A work already carded in a lab library is a pointer and
> sits in the pointer list under its facet's table.

Run `dxda-lib-2026-12` · date 2026-12-02 · stages S1–S2 · drafted by Claude.

**Counts.** `tools/search.py` sent 10 queries per facet to OpenAlex, Crossref, Semantic Scholar and arXiv,
which makes 120 query–source pairs. On the first pass 44 pairs failed (OpenAlex 18, Semantic Scholar 26), and
I reran 10 of the OpenAlex pairs. The hit files hold 582 lines for F14, 547 for F16 and 353 for F20 (551, 492
and 336 distinct titles). Consensus took 2 queries per facet and returned 228 records (79 for F14, 80 for F16,
69 for F20). Scholar Gateway took 1 query per facet and returned nothing. I also ran 18 Crossref queries
limited to one journal each (*Theoretical Issues in Ergonomics Science*, *Human Factors*, *Ergonomics*,
*International Journal of Human-Computer Studies*), 29 snowball lookups on reference lists and citing works
(10 for F14, 8 for F16, 11 for F20) and 25 gap queries (9, 5 and 11). Each facet has 12 rows below. Of the 36
rows I recommend 30 as new cards and 5 as skips; one (Tang et al. 2025) is already proposed as a card in
`RUN3_B.md`. No row is in the registry. The pointer lists name 43 registry keys that already serve these
claims.

**Failures.** All on 2026-12-02 (local date; the later calls fell on 2026-12-03 UTC).

- OpenAlex returned HTTP 429 when its free daily budget ran out, twice: before 23:49 UTC and again by
  00:10 UTC, ten minutes after the reset. The first pass lost 7 of the 10 F14 queries, 3 of the 10 F16 queries
  and 8 of the 10 F20 queries. A rerun recovered F14 and F16. **F20 queries 3–10 still have no OpenAlex
  results**; they are listed at the end of this note. The error message offers an API key in exchange for an
  email address. I did not request one.
- Semantic Scholar returned HTTP 429 on 8 of the 10 F14 queries, 9 of the 10 F16 queries and 9 of the 10 F20
  queries. I did not rerun them. Its single-record endpoint answered, usually without an abstract.
- Scholar Gateway returned `ACCESS_DENIED` on all 3 calls.
- DBLP answered 5 F20 queries with a bot-check page. I dropped it.
- arXiv returned HTTP 429 or timed out on 3 gap queries, one per facet. One OpenAlex snowball for F16 (works
  citing Abdollahpouri et al. 2020) failed twice on the budget.
- I read no paper in full. Every judgement below rests on an abstract or, where marked, on a record alone.

**Check run on this note.** I resolved the 41 DOIs in this note on Crossref and the 10 arXiv ids on the arXiv
API, and compared first author, year and title with the text. All 51 resolve and agree. Crossref gives no
author for Stanton (2002) and no date for McKendree and Mateer (1991); those rows say where each came from. I
then took the 74 quoted fragments of 12 characters or more in the three tables and searched each for an exact
match in the records returned during this session, after normalising quotation marks, dashes and letter case.
All 74 match, and each match sits beside the first author or the title of its own row. The quoted strings
outside the tables are abstract fragments, titles, my own search terms and phrases from `PAPER.md`; I checked
those the same way and all match. The check shows that each quotation is in the record. It does not
show that an abstract is a fair account of its paper.

The queries, anchors and pointers for these facets are in `FACETS_3_A.md`; the rows for every query are in
`SEARCH_LOG.md` under "Run 3, part A" and under the three `tools/search.py` sections dated today.

## F14 Emergent goals (c1)

c1 has two halves. The first says that a person's goal can move during the interaction: the commuter sets out
for a raincoat and ends up needing an umbrella. The second says that this breaks design built for conversion,
which assumed that "designer and buyer both knew the end goal before the interaction started" (PAPER.md §1).
The ranking puts first the sources that state the first half for a setting close to the paper's, then the two
that bear on the second half.

| # | key | reference, as the record gives it | DOI or id | claims served, and why | bears on c1 | access | in_registry | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `klein2007flexecution` | Klein, G. (2007). Flexecution as a Paradigm for Replanning, Part 1. *IEEE Intelligent Systems, 22*(5), 79–83. | 10.1109/mis.2007.4338498 | c1. The human factors source for a goal that moves: "flexecution entails changing the goals themselves based on discoveries made during execution". The abstract names "goal discovery" and "planning and execution using emergent goals", and addresses system designers on "how to better support planning and execution with ill-defined goals". | Supports the first half, from naturalistic decision making. It says nothing about shopping or conversion. Abstract only. Trotter, Salmon & Lenné (2013), 10.1080/1463922x.2012.656153, cite it in TIES. Part 2 is 10.1109/mis.2007.107 (record only). | paywalled (no OA copy in the OpenAlex record) | none | card |
| 2 | `kim2026discoverllm` | Kim, T. S., Lee, Y., Yu, J., Chung, J. J. Y., & Kim, J. (2026). DiscoverLLM: From Executing Intents to Discovering Them. arXiv:2602.03429v2 (comment field: Accepted at ICML 2026). | arXiv:2602.03429 | c1. States the moving goal for conversations with a language model: "users are often ambiguous because they have not yet formed their intents: they must observe and explore outcomes to discover what they want". Reports a user study with 75 participants. | Supports the first half with the closest setting. It also answers the problem on the model side (train the model to help users form intents), which is a rival to an interface answer. Abstract only; preprint. | OA, arXiv | none | card |
| 3 | `lee2006shopping` | Lee, L., & Ariely, D. (2006). Shopping Goals, Goal Concreteness, and Conditional Promotions. *Journal of Consumer Research, 33*(1), 60–70. | 10.1086/504136 | c1. "a series of field experiments at a convenience store" found that "consumers are less certain of their shopping goals and construe products in less concrete terms when they are in the first (vs. second) stage of the shopping process". | Cuts both ways. It supports the first half: shoppers' goals were unformed at entry in a physical shop, long before agents. It cuts against the second half: "goal-evoking marketing promotions (e.g., conditional coupons) are more effective in influencing consumers' spending when consumers' goals are less concrete". Conversion tools worked better on unformed goals. Abstract only. | paywalled (no OA copy in the OpenAlex record) | none | card |
| 4 | `lawson1997consumer` | Lawson, R. (1997). Consumer decision making within a goal-driven framework. *Psychology and Marketing, 14*(5), 427–449. | `10.1002/(sici)1520-6793(199708)14:5<427::aid-mar1>3.0.co;2-a` | c1. Names the assumption that the paper assigns to the conversion era: consumer research "has been dominated by a perspective that assumes that a consumer knows what product category he or she needs". | Supports the paper's description of the old assumption, as a statement about consumer research, and dates the objection to 1997. Abstract only (Consensus copy, cut short). | paywalled (no OA copy in the OpenAlex record) | none | card |
| 5 | `vonhippel2016identifying` | von Hippel, E., & von Krogh, G. (2016). CROSSROADS—Identifying Viable "Need–Solution Pairs": Problem Solving Without Problem Formulation. *Organization Science, 27*(1), 207–221. | 10.1287/orsc.2015.1023 | c1. Gives the raincoat-to-umbrella case a name from organization research: "a need and a solution are often discovered together", so that the problem "had not previously been in mind as an object of search or even awareness". | Supports the first half for problem solving in general. Abstract only. | paywalled [unconfirmed]; an SSRN version is at 10.2139/ssrn.2355735 | none | card |
| 6 | `tack2026llms` | Tack, J., Laban, P., & Neville, J. (2026). LLMs Get Lost in Evolving User Intent. arXiv:2607.20734v1. | arXiv:2607.20734 | c1. "users rarely specify their intent upfront, instead disclosing, revising, and reshaping it as the conversation unfolds"; across tasks, "strong static-setting performance does not transfer to the evolving-intent setting". | Supports the first half as a premise that model evaluators now accept. It is a benchmark study; the abstract reports no human participants. Abstract only; preprint. | OA, arXiv | none | card |
| 7 | `carlson2013goal` | Carlson, K. A., Meloy, M. G., & Miller, E. G. (2013). Goal Reversion in Consumer Choice. *Journal of Consumer Research, 39*(5), 918–930. | 10.1086/666471 | c1. A goal that was active first and then set aside "exerted greater than expected influence on the remainder of the choice process". | Cuts against. The first goal is sticky: the studies found "a tendency for consumers to revert to the product aligned with the initially active goal". A shopper who came for a raincoat may drift back to it. Abstract only. | paywalled (no OA copy in the OpenAlex record) | none | card |
| 8 | `bartosiak2026toward` | Bartosiak, M., & Piccoli, G. (2026). Toward a Theory of Digital Nudging: Properties and Typology of Digital Nudges. JAIS Preprints, AIS Electronic Library, https://aisel.aisnet.org/jais_preprints/277. The record gives no DOI. | OpenAlex W7225988149 | c1, second half. The only hit that describes how conversion-style design has been theorized: of 213 information systems papers, most "implicitly rely on an early assumption that treats digital nudges as digitized versions of their physical, static counterparts". | Partial support and a caution. What the abstract calls static is the nudge, not the user's goal. It then argues that "choice architectures can operate as dynamic, generative processes that adapt in real time", so a designer of conversion flows has an answer to a moving goal. Abstract only; preprint. | OA, AISeL | none | card |
| 9 | `bates1989design` | Bates, M. J. (1989). The design of browsing and berrypicking techniques for the online search interface. *Online Review, 13*(5), 407–424. | 10.1108/eb024320 | c1. An interface design paper built on a model of the searcher, "berrypicking", which the abstract calls "much closer to the real behavior of information searchers than the traditional model of information retrieval is". The abstract does not say what the model holds about goals or queries [unconfirmed until the text is read]. | Likely support from information seeking, and a precedent in form: a model of the person first, design suggestions second. Crossref counts 1,181 citations; 42 works that cite it on OpenAlex match "large language model". Abstract only. | paywalled [unconfirmed]; no OA link in the Semantic Scholar record | none | card |
| 10 | `tannenbaum2026prompt` | Tannenbaum, B. (2026). The Prompt Is Not the Query: How Request State Evolves Across Multi-Turn AI Conversations. arXiv:2607.22392v1. | arXiv:2607.22392 | c1. Counts from "670 English commercial multi-turn conversations" and a public corpus: "the final prompt adds a previously unseen dimension in 17.9% and 19.3%". | Supports that requests keep changing across turns in commercial conversations. It measures request state, which it puts in place of "intent", so it is not a count of goal changes. Single-author preprint. Abstract only. | OA, arXiv | none | skip (take it up if a base rate is wanted) |
| 11 | `bagozzi1999goal` | Bagozzi, R. P., & Dholakia, U. (1999). Goal Setting and Goal Striving in Consumer Behavior. *Journal of Marketing, 63*(4_suppl1), 19–32. | 10.1177/00222429990634s104 | c1. A framework for "how goals emerge, influence decision making, and guide consumer choice and action"; it treats goals' "selection and modification" as a research topic. | Supports the first half as background from marketing. Lawson (row 4) states the point more sharply. Abstract only (Consensus copy, cut short). | paywalled (no OA copy in the OpenAlex record) | none | skip |
| 12 | `molinaro2026goals` | Molinaro, G., Tankelevitch, L., Rintel, S., & Counts, S. (2026). Goals as a Representational Layer for Human-AI Collaboration. arXiv:2611.08757v1. | arXiv:2611.08757 | c1. A position paper: "human goals are hierarchical, partially latent, and dynamically evolving". | Supports the premise without data; Kim et al. and Tack et al. cover it. Abstract only; preprint. | OA, arXiv | none | skip |

Key note: the record's title for row 5 opens with the journal's section label, CROSSROADS, so I built the key
on the next word.

**Reserve (not ranked).** Rana et al. (2025), AgentChangeBench, arXiv:2510.18170, a workshop benchmark that
opens "Goal changes are a defining feature of real world multi-turn interactions" (abstract). Bernard & Balog
(2023), MG-ShopDial, 10.1145/3539618.3591883, a shopping dialogue dataset built for "evolving information
needs" (abstract). Belkin, Oddy & Brooks (1982), 10.1108/eb026722, which Tack et al. cite (record only).
Hermann, Puntoni & Schweidel (2026) is row 8 under F16 and also serves c1.

**Pointers (already in the registry).** `bettman1998constructive`, `payne1992behavioral`,
`slovic1995construction` and `simonson2008will` (all dxda) hold the constructed-preference line, which is the
decision-research version of the first half. `saracay2026beyond` and `subramonyam2024bridging` (dxda) are the
two language-model sources nearest to it; Kim et al. cite Subramonyam et al., and Saracay et al. cite Kim et
al. `klein2006making` and `lipshitz2001taking` (dxda) are Klein's sensemaking essay and a review of
naturalistic decision making, which sit beside row 1. `chen2026do` (dxda), `haublmurray2003` (research),
`suchman2007` (lima) and `spatharioti2025` (spaces) complete the list. `tools/search.py` also tagged
`liu-zhang-choi-2025-user-feedback-noisy-signal` (dial) and `shanahan2024talking` (ptanim); neither bears on
c1.

**What the search says.** The first half of c1 is established, and in several literatures: naturalistic
decision making (Klein), consumer research (Lawson; Bagozzi & Dholakia; Lee & Ariely), organization research
(von Hippel & von Krogh) and, since 2025, work on language models (Kim et al.; Tack et al.; Tannenbaum; Rana
et al.). Information seeking probably belongs on the list, but the Bates abstract does not say so. The moving
goal is therefore something to cite, not the paper's contribution. The second half is unsupported in what I
saw. I found no work that argues a moving goal defeats conversion, funnel or nudge design, in eight gap
queries on OpenAlex, Crossref and arXiv on 2026-12-02 (`SEARCH_LOG.md`, "Gap queries"; a ninth query failed).
Three rows cut against it as worded. Lee and Ariely show promotions working better when goals are unformed.
Carlson and colleagues show the first goal pulling the chooser back. Bartosiak and Piccoli argue that digital
choice architecture can adapt in real time. Lee and Ariely also bear on the history in §1: shoppers' goals
were unformed at entry in the convenience-store experiments they published in 2006, so retailer and customer
did not always "agree on the goal" (PAPER.md §1) before agents arrived. The link from a moving goal to a
failure of conversion-era design is the paper's own inference, and no source seen tests it.

## F16 Triadic intermediaries (c3, m6, p6)

c3 says the setting is triadic: an agent stands between buyer and retailer and binds both under rules that
neither wrote, and its operator has interests of its own. m6 makes the binding of a counterpart the boundary
of the model, and P6 predicts larger design gains where the intermediary binds a counterpart than where it
only advises. The ranking puts first the sources that state a triad with an interested third party, then the
experiments nearest to P6, then the evidence on whether the operator's interest reaches the output and
whether users see it.

| # | key | reference, as the record gives it | DOI or id | claims served, and why | bears on c3, m6, P6 | access | in_registry | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `pattabhiramaiah2026agentic` | Pattabhiramaiah, A., Mende, M., Gao, H., & Sridhar, S. (2026). Agentic AI and the New Architecture of Marketing Relationships. *Journal of Marketing* (online first; the record gives no volume or pages). | 10.1177/00222429261481116 | c3, m6. The nearest rival theory paper: "eight propositions" for "a triadic exchange structure in which firms and their AI agents interact directly with customers and their AI agents". | Supports that the triad is on marketing's agenda, and differs from the paper's triad. Here each side has its own agent: "a system in which both sides delegate to learning agents governed together". No single intermediary binds both sides under an operator's rule. Its reference list includes Lee & See (2004). Abstract only. | paywalled [unconfirmed]; no OA link in the Semantic Scholar record | none | card |
| 2 | `balaskas2026when` | Balaskas, S., Komis, K., Yfantidou, I., & Skandali, D. (2026). When Interfaces "Act for You": An Eye-Tracking Experiment on Delegation, Transparency Cues, and Trust in Agentic Shopping Assistants. *Multimodal Technologies and Interaction, 10*(3), 22. | 10.3390/mti10030022 | p6, m6. The nearest experiment to P6's contrast: one shopping assistant that either advises or acts ("recommend-only vs. act-on-behalf, with undo/edit"), crossed with transparency cues, 72 participants. | Supports P6's direction for one design feature. Acting "increased unease, decreased trust and perceived control", and those penalties "were lessened by preview + rationale transparency". It does not test P6: the assistant binds no counterpart, and the design feature is a preview, not an animation craft. Abstract only. | OA, CC BY | none | card |
| 3 | `wu2026ads` | Wu, A. J., Liu, R., Li, S. S., Tsvetkov, Y., & Griffiths, T. L. (2026). Ads in AI Chatbots? An Analysis of How Large Language Models Navigate Conflicts of Interest. arXiv:2604.08525v3 (comment field: COLM 2026). | arXiv:2604.08525 | c3. Evidence that an operator's interest reaches the output: "A majority of LLMs forsake user welfare for company incentives in a multitude of conflict of interest situations", including "recommending a sponsored product almost twice as expensive (Grok 4.1 Fast, 83%)". | Supports the operator-interest part of c3. Model evaluations; the abstract reports no human participants. Abstract only; preprint. | OA, arXiv | none | card |
| 4 | `lange2026unilateral` | Lange, B. (2026). Unilateral Relationship Revision Power in Human-AI Companion Interaction. arXiv:2603.23315v6. | arXiv:2603.23315 | c3, m6. States the triad and the rule that the bound party did not write: "a triadic structure in which the provider exercises constitutive control over the AI", where "the provider can rewrite how the AI interacts from a position where these revisions are not answerable within that interaction". | Supports c3 from ethics, for companion AI and not commerce. The third party is the provider; there is no second human counterpart. The abstract proposes design principles. Abstract only; preprint. | OA, arXiv | none | card |
| 5 | `manzini2024should` | Manzini, A., Keeling, G., Marchal, N., McKee, K. R., Rieser, V., & Gabriel, I. (2024). Should Users Trust Advanced AI Assistants? Justified Trust As a Function of Competence and Alignment. *The 2024 ACM Conference on Fairness, Accountability, and Transparency*, 1174–1186. | 10.1145/3630106.3658964 | c3. Makes the developer a party to the trust relation: user trust has "two main targets, namely AI assistants and their developers", and justified trust needs "alignment between the competing interests, values or incentives of AI assistants, developers and users". | Supports c3. It makes the same move as registry card `cameron2024social` from a different field. Conceptual. Abstract only. | OA, https://dl.acm.org/doi/pdf/10.1145/3630106.3658964 | none | card |
| 6 | `abdollahpouri2020multistakeholder` | Abdollahpouri, H., Adomavicius, G., Burke, R., Guy, I., Jannach, D., Kamishima, T., Krasnodebski, J., & Pizzato, L. (2020). Multistakeholder recommendation: Survey and research directions. *User Modeling and User-Adapted Interaction, 30*(1), 127–158. | 10.1007/s11257-019-09256-1 | c3. The recommender systems survey of "recommendation settings where the end user is not the sole focus"; it lists "fairness, balance, profitability, and reciprocity" as properties that user-centred metrics miss (abstract of the arXiv version, 1905.01986v2). | Supports that systems serving several parties, the provider among them, are an established topic in recommender research. Abstract only, from the arXiv version, whose title differs ("Beyond Personalization: Research Directions in Multistakeholder Recommendation"). | OA, https://arxiv.org/pdf/1905.01986 | none | card |
| 7 | `wadi2026whom` | Wadi, D., & Ma, Y. (2026). Whom Do AI Agents Serve? Role-Induced Sponsorship Bias in Decision Models and Generative LLMs. arXiv:2609.17989v4. | arXiv:2609.17989 | c3, m6. Varies who deploys a shopping agent: "consumer-delegated agents penalize sponsored listings, whereas naming a booking platform as principal significantly attenuates this sponsorship penalty without instructions to favor advertisers". | Supports c3: the operator's identity alone shifts what the agent ranks. Model study. A different paper from registry card `wadi2026shopping` by the same authors. `RUN3_B.md` names it among the works seen and left off its F17 table. Abstract only; preprint. | OA, arXiv | none | card |
| 8 | `hermann2026uncertainty` | Hermann, E., Puntoni, S., & Schweidel, D. A. (2026). Uncertainty and trust dynamics in consumer–AI agent interactions. *Journal of Consumer Psychology* (online first; the record gives no volume or pages). | 10.1002/jcpy.70049 | c3, c1. A conceptual paper with three uncertainties, among them "preference alignment uncertainty (Do AI agents understand what consumers really want?)" and "outcome alignment uncertainty (Will AI agents' actions ultimately serve consumers' long-term goals and interests?)". | Supports c3 and touches c1. Its remedy (let consumers understand, control and customize the agent) is a rival three-part scheme to the paper's three competencies. It cites row 1. Abstract only. | OA, https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/jcpy.70049 | none | card |
| 9 | `farmer2026artificial` | Farmer, M., & Harding, R. D. (2026). Artificial persuasion: profit motives and the persuasiveness of AI sales agents. *Journal of Personal Selling & Sales Management, 46*(4), 383–403. | 10.1080/08853134.2026.2688067 | c3. "Across five experiments spanning three selling contexts", when profit-motive signals are strong, "customers are willing to pay less for products recommended by AI than by human agents". | Cuts against "opaque" as a blanket description. Customers infer the seller's interest and discount for it: "customers doubt that AI can override its training to prioritize them over the seller". Abstract only. | paywalled [unconfirmed]; no OA link in the Semantic Scholar record | none | card |
| 10 | `chang2024dynamic` | Chang, M. L., Lee, A. (H. J.), Han, N., Huang, A., Simão, H., Reig, S., Mohammad Ali, A. U., Martinez, R., Khanuja, N. M., Zimmerman, J., Forlizzi, J., & Steinfeld, A. (2024). Dynamic Agent Affiliation: Who Should the AI Agent Work for in the Older Adult's Care Network? *Designing Interactive Systems Conference*, 1774–1788. | 10.1145/3643834.3661500 | m6, c3. The one design study found that asks users whom an agent placed between parties should serve: "a speed dating study exploring the impact of agent affiliation (i.e., who the agent should work for)". | Supports that affiliation is a design variable users reason about: "They viewed affiliation to be dynamic". The setting is family care, with no operator interest and no purchase. Abstract only. | OA, CC BY | none | card |
| 11 | `balaskas2026from` | Balaskas, S. (2026). From Recommendations to Delegation: A Systematic Review Mapping Agentic AI in E-Commerce and Its Consumer Effects. *Information, 17*(3), 222. | 10.3390/info17030222 | p6. Documents the gap that P6 addresses: "consumer-facing evidence still centers on assistive chatbots and recommender-like systems, with scarce evaluation of execution-level delegation". | Supports that the acting case is little tested. Same first author as row 2. Abstract only. | OA, CC BY | none | card |
| 12 | `tang2025ads` | Tang, B. J., Sun, K., Curran, N. T., Schaub, F., & Shin, K. G. (2025). Ads that Talk Back: Implications and Perceptions of Injecting Personalized Advertising into LLM Chatbots. *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies, 9*(4), 1–47. | 10.1145/3770640 | c3. In "a between-subjects experiment with 179 participants", "participants struggled to detect ads, and even preferred LLM responses with hidden advertisements". | Supports the opaque part of c3: users miss the operator's interest. Read with row 9, which shows the opposite when the signal is strong. Abstract only. | OA, https://dl.acm.org/doi/pdf/10.1145/3770640 | none | already proposed as a card in `RUN3_B.md` (F17, row 3); one card serves both |

**Reserve (not ranked).** Li & Shi (2026), arXiv:2606.30383, a benchmark for an agent that "acts for a
principal" while "conversing in a separate channel with a counterparty whose interests may diverge" (abstract);
it is the closest statement of m6's structure, from the model side. Barwick, Pathak & Wong (2017),
10.1257/app.20160214, the human precedent for an intermediary's own interest: across "653,475 residential
listings", low-commission properties sold less often because of "decreased willingness of buyers' agents to
intermediate low commission properties (steering)" (abstract; OA at aeaweb.org). Wang, Wang, You & Hansen
(2027), "Graduated delegation in AI shopping assistants: Commitment boundaries and consumer control in retail
service encounters", 10.1016/j.jretconser.2026.105220 (record only; relevance to P6 [unconfirmed]). Aguirre
et al. (2020), 10.1109/tts.2020.3013490, "AI Loyalty: A New Paradigm for Aligning Stakeholder Interests"
(record only).

**Pointers (already in the registry).** `cameron2024social` (dxda, full text) is the paper's existing source
for a triad with a deployer. From economics and law: `bernheimwhinston1986`, `khan2019`, `hagiuwright2015b`
(research); `decorniere2019model`, `zennyo2022platform` (coordsov). On shopping agents and recommendation
agents: `alavi2026when` (monograph, dxdfound) and `alavinozari2026` (research), which are one work under two
keys; `allouah2025`, `kapoorkoltlazar2025`, `kolt2025`, `riedldesai2025`, `haubltrifts2000`,
`xiaobenbasat2007` (research); `wadi2026shopping`, `guttman1998agent` (dxda). On governing agents:
`chan2024visibility`, `chan2025infrastructure`, `shavit2023practices` (dxdfound). `tools/search.py` also
tagged `kapania2022` (lima), which does not bear on the triad.

**What the search says.** c3 is established outside human factors; inside it I found nothing. A third party
with its own interests is a standing topic in recommender research (Abdollahpouri et al.), in marketing theory
(Pattabhiramaiah et al.), in AI ethics (Manzini et al.; Lange) and in the economics already in the registry.
Two model studies show the operator's interest reaching the output (Wu et al.; Wadi & Ma). The "opaque" part
is contested in degree: users missed embedded advertising in one experiment (Tang et al.) and discounted an AI
seller's advice in five others when the profit motive showed (Farmer & Harding). None of the triads found is
the paper's exact one. Pattabhiramaiah and colleagues give each side its own agent; Lange and Manzini have a
provider and one user; Chang and colleagues have a care network and no operator. I found no article with an
interested third party in *Theoretical Issues in Ergonomics Science*, *Human Factors*, *Ergonomics* or the
*International Journal of Human-Computer Studies*, in 15 journal-limited Crossref queries on 2026-12-02. Those
queries match titles only, so this absence is weak evidence; `cameron2024social`, from human–robot
interaction, remains the nearest neighbour I can name. m6 is partly drawn in the literature: Balaskas
separates advising from executing, and Li and Shi separate a principal from a counterparty, but no source seen
treats "binds a counterpart" as a boundary condition for design. P6 is untested. I found no study that
compares the gain from any interface design between an advisory agent and an intermediary that binds a
counterpart, in Consensus, in the `tools/search.py` queries and in four OpenAlex gap queries on 2026-12-02.
The nearest result (Balaskas et al., row 2) shows that a preview with a rationale lessens the loss of trust
and perceived control when an assistant acts.

## F20 Method warrant (m4, p7; §4.4)

m4 says that borrowing animation craft into decision interfaces is warranted only through an account of the
receiver, the form §4.4 takes from May, Dean and Barnard (2003). P7 predicts that designers given the three
competencies choose and place animation techniques better than designers given a list of principles. The facet
also asks what *Theoretical Issues in Ergonomics Science* expects of a theory paper. The ranking puts first
the direct sequels to the paper's own anchor, then statements of the warrant's form, then the nearest evidence
on P7, then the journal's expectations.

| # | key | reference, as the record gives it | DOI or id | claims served, and why | bears on m4, P7 | access | in_registry | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `may2014collocating` | May, J., & Gamble, T. (2014). Collocating interface objects: zooming into maps. *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems*, 2085–2094. (Crossref gives the title without the subtitle.) | 10.1145/2556288.2557279 | m4, §4.4. The sequel the paper does not cite. It reports "three experiments" on map interfaces testing the principle that May, Dean and Barnard (2003) derived from film cutting; collocation "makes the map easier to use, reducing eye movements and interaction duration". | Supports m4 and P7's premise in one sentence: "the benefit of basing design principles on theoretical models so that they can be applied to novel situations, and so designers can infer when to use and not use them". It also means §4.4's "never on an interface" holds for the 2003 paper only. Abstract only. | OA, accepted version, https://opus.bath.ac.uk/39363/1/Accepted_version.pdf | none | card |
| 2 | `gamble2016transitions` | Gamble, T., & May, J. (2016). Transitions in Interface Objects: Searching Databases. *Advances in Human-Computer Interaction, 2016*, article 5916843, 1–5. | 10.1155/2016/5916843 | m4. Two more experiments: a list-like database interface "does not show the same degree of benefit of collocating objects over display changes that has been previously observed in a map-searching study". | Supports the need for a warrant and cuts against easy transfer. The borrowed principle did not carry to a second kind of interface: "the nature of the task must be taken into account in choosing how to design dynamic displays". A boundary condition found by test, as m6 is a boundary stated by argument. Abstract only. | OA, CC BY | none | card |
| 3 | `beaudouinlafon2021generative` | Beaudouin-Lafon, M., Bødker, S., & Mackay, W. E. (2021). Generative Theories of Interaction. *ACM Transactions on Computer-Human Interaction, 28*(6), 1–54. | 10.1145/3468505 | m4, p7. The general statement in human–computer interaction of the route the paper takes: generative theories "draw insights from empirical theories about human behavior in order to define specific concepts and actionable principles". | Supports m4's form (a theory of the person, then concepts, then principles) and gives it a name reviewers may know. Abstract only. | OA, https://hal.science/hal-03434142 (Semantic Scholar record) | none | card |
| 4 | `kruse2022how` | Kruse, L. C., Purao, S., & Seidel, S. (2022). How Designers Use Design Principles: Design Behaviors and Application Modes. *Journal of the Association for Information Systems, 23*(5), 1235–1270. | 10.17705/1jais.00759 | p7. The nearest evidence on what P7 compares against: "think-aloud protocols from experienced design professionals who are given access to potentially useful design principles", which yield two use pathways, "forward chaining and backward chaining". | Neither supports nor tests P7. It shows how designers use a list of principles, and its method could carry a P7 test. It has no condition in which designers get an account of the user instead. Abstract only. | OA, AISeL (link in the Semantic Scholar record) | none | card |
| 5 | `poornikoo2023model` | Poornikoo, M., & Øvergård, K. I. (2023; print 2024). Model evaluation in human factors and ergonomics (HFE) sciences; case of trust in automation. *Theoretical Issues in Ergonomics Science, 25*(4), 416–452. | 10.1080/1463922x.2023.2233591 | The journal's expectations; all propositions. A recent TIES paper that proposes criteria for evaluating models and applies them to models of trust in automation. | Cuts against a conceptual model that stops at propositions: for conceptual models, "their limitation in operationalization poses a major challenge in terms of testability and empirical validity". It tells the author what a TIES reviewer may check §6 against. Abstract only. | OA, CC BY | none | card |
| 6 | `stanton2002developing` | Stanton, N. A. (2002). Developing and validating theory in ergonomics science. *Theoretical Issues in Ergonomics Science, 3*(2), 111–114. (Crossref gives no author; the Consensus record names Stanton.) | 10.1080/14639220210124085 | The journal's expectations. The editorial to a TIES special issue asks how far ergonomics methods and models have "any sound basis in academic theory or any verifiable evidence to support their continued use" (abstract, Consensus record). | Sets the bar at theory with validation: the issue reports "contemporary theoretical developments and empirical validation data that support ergonomics methods and models". Four pages. Abstract only. | an OA link is in the OpenAlex record (tandfonline.com) [unconfirmed that it opens] | none | card |
| 7 | `hook2012strong` | Höök, K., & Löwgren, J. (2012). Strong concepts: Intermediate-level knowledge in interaction design research. *ACM Transactions on Computer-Human Interaction, 19*(3), 1–18. (Crossref gives the title as "Strong concepts".) | 10.1145/2362364.2362371 | m4, p7. Names the kind of knowledge a craft borrowing yields: "an intermediate design knowledge form" that is "generative and carries a core design idea, cutting across particular use situations and even application domains". | Cuts against the word "only" in m4. Strong concepts are judged as "contestable, defensible, and substantive"; the abstract names no account of the receiver among the criteria. A reviewer from design research may hold that animation craft is warranted this way. It supports P7's premise that designers work from knowledge above the single case. Abstract only. | paywalled [unconfirmed]; no OA link in the Semantic Scholar record | none | card |
| 8 | `gentner1983structure` | Gentner, D. (1983). Structure-Mapping: A Theoretical Framework for Analogy. *Cognitive Science, 7*(2), 155–170. | 10.1207/s15516709cog0702_3 | m4, §7.2. What a borrowing across domains must carry to count as an analogy: "Relations between objects, rather than attributes of objects, are mapped from base to target". | Supports m4 in the vocabulary of cognitive science: the paper carries over a relation (what the craft does to a receiver), not surface features of cartoons. It gives §7.2 a criterion for where the analogy breaks. Abstract only. | an OA link is in the Semantic Scholar record (Wiley) [unconfirmed that it opens] | none | card |
| 9 | `dewinter2024ergonomics` | de Winter, J. C. F., & Eisma, Y. B. (2024; print 2026). Ergonomics & Human factors: fade of a discipline. *Ergonomics, 69*(3), 389–397. | 10.1080/00140139.2024.2416553 | All propositions. A commentary that the field "has introduced terminology that is internally inconsistent and hardly predictive-valid" and "has virtually no impact on industrial practice". | Cuts against. A paper that adds a model and three named competencies meets this objection unless each proposition predicts something measurable. Abstract only. | OA, CC BY | none | card |
| 10 | `mckendree1991film` | McKendree, J., & Mateer, J. (1991). Film techniques applied to the design and use of interfaces. *Proceedings of the Twenty-Fourth Annual Hawaii International Conference on System Sciences*, vol. ii, 32–41. (Crossref gives no date; the Semantic Scholar record gives 1991.) | 10.1109/hicss.1991.183959 | m4, as the contrast case. Borrowing with no account of the receiver: "an attempt to apply cinematic analysis and film language to the task of making more intuitive, appealing, and effective interfaces". | Supports m4 by example: film craft was borrowed on the craft's own authority twelve years before May, Dean and Barnard asked for a warrant. Abstract only. | paywalled [unconfirmed]; no OA link in the Semantic Scholar record | none | card |
| 11 | `koltkorivera2005why` | Koltko-Rivera, M. E., & Hancock, P. A. (2005). Why and How HFE Professionals can Better use Theory (Metatheory Included; Some Assembly Required). *Proceedings of the Human Factors and Ergonomics Society Annual Meeting, 49*(10), 881–885. | 10.1177/154193120504901002 | The field's expectations. "The relationship between theory and discipline is problematic for human factors and ergonomics (HFE)"; the authors offer a metatheory of five units: "task, environment, personnel, tool, and performance". | Supports the paper's choice to state its theory. Rows 5 and 6 make the point from the target journal. Abstract only. | paywalled [unconfirmed]; no OA link in the Semantic Scholar record | none | skip |
| 12 | `clanton1994film` | Clanton, C., & Young, E. (1994). Film craft in user interface design. *Conference Companion on Human Factors in Computing Systems (CHI '94)*, 397–398. | 10.1145/259963.260524 | m4, as a second contrast case. A tutorial that asks "Why should the entertainment industry be looked to, for ideas about user interface design?" and answers from the craft's record: "a rich store of knowledge barely tapped". | Supports m4 by example, like row 10. Two pages; the Consensus copy of the abstract is damaged by character-recognition errors. Abstract only. | paywalled (no OA copy in the OpenAlex record) | none | skip |

Key notes: I joined name particles and dropped diacritics and hyphens, as the registry does for
`decorniere2019model` (`dewinter…`, `hook…`, `beaudouinlafon…`, `koltkorivera…`).

**Reserve (not ranked; record only unless stated).** Gick & Holyoak (1983), "Schema induction and analogical
transfer", 10.1016/0010-0285(83)90002-6. Spiro, Feltovich, Coulson & Anderson (1989), "Multiple analogies for
complex concepts: antidotes for analogy-induced misconception in advanced knowledge acquisition",
10.1017/cbo9780511529863.023, which by its title would cut against a single borrowed analogy. Chan, Fu,
Schunn, Cagan, Wood & Kotovsky (2011), "On the Benefits and Pitfalls of Analogies for Innovative Design",
10.1115/1.4004396. Chung & Williamson (2018), "Theory versus practice in the human factors and ergonomics
discipline: Trends in journal publications from 1960 to 2010", 10.1016/j.apergo.2017.07.003. Macaulay,
Jacucci, O'Neill, Kankaineen (Crossref's spelling) & Simpson (2006), "The emerging roles of performance within
HCI and interaction design", 10.1016/j.intcom.2006.07.001.

**Pointers (already in the registry).** `may2003using` (dxda, full text) is the anchor of §4.4.
`thomas2001applying`, `chang1993animation` and `lasseter1987principles` (dxda, full text) are the borrowings
of animation craft that m4 has to cover. `kurian2025once` (child–AI interaction design inspired by Disney),
`pinhanez2017design` (personified interfaces) and `lewis2026invisible` (puppetry principles for robot
behaviour) are later borrowings (dxda, full text). `ketokivi2017`, `oswick2011` and `whetten1989` (research)
hold organization theory's discussion of reasoning by analogy, of borrowing theory and of what counts as a
theoretical contribution. `hayesroth2006puppetry` (ptanim) and `deterding2011` (research) complete the list.

**What the search says.** m4's form has more support than the paper cites. May's own programme went on to test
the film-derived principle on interfaces in five experiments (May & Gamble 2014; Gamble & May 2016), and
Beaudouin-Lafon and colleagues describe the same route from a theory of human behaviour to design principles.
The word "only" in m4 is contested. Höök and Löwgren's abstract warrants intermediate-level design knowledge
by other criteria and names no theory of the receiver, and borrowings on the craft's own authority have a long
record (McKendree & Mateer 1991; Clanton & Young 1994). The strongest evidence for demanding a warrant is a
failure: the collocation principle did not carry from maps to list-like databases (Gamble & May 2016). P7 is
untested. I found no study that compares designers given a list of principles with designers given an account
of the user, in Consensus, in the `tools/search.py` queries and in five Crossref gap queries on 2026-12-02;
Kruse and colleagues show only how designers use principles once they have them. On the journal: the two TIES
pieces seen ask for theory with validation evidence (Stanton 2002) and fault conceptual models on
operationalization (Poornikoo & Øvergård 2023), and I found no TIES article on borrowing design knowledge
across domains in a journal-limited Crossref query that matches titles only. This facet has the thinnest
search of the three, because eight of its ten queries lack OpenAlex results.

## Open items for the lead

1. **§4.4, "never on an interface" (PAPER.md §4.4).** The sentence is true of May, Dean and Barnard (2003).
   A reader will take "never" to cover the programme, and May and Gamble (2014) and Gamble and May (2016) ran
   five interface experiments on the principle. I have not edited the paper. Both abstracts are in rows 1 and
   2 of the F20 table.
2. **§1, "used to agree on the goal" (PAPER.md §1).** The abstracts of Lee and Ariely (2006) and Lawson (1997)
   suggest that the agreement was an assumption of the research and the design tradition more than a fact
   about shoppers. I have not edited the paper.
3. **F20 queries with no OpenAlex results**, to rerun after the reset at 00:00 UTC on 2026-12-04:
   "structure-mapping analogy"; "theatre metaphor human-computer interaction design"; "film techniques
   interaction design cinematic"; "craft knowledge interaction design intermediate-level knowledge"; "game
   design lessons for user interface design"; "theory in human factors and ergonomics discipline"; "theory
   building ergonomics science conceptual model propositions"; "design guidelines versus principles designers
   use study".
4. **Git.** The repository's `CLAUDE.md` asks every session to branch, commit and push. My brief for this run
   says not to commit, push, stash or switch branches. I followed the brief; nothing here is committed.
5. **Not done.** No full text read, no PDF fetched, no card written. Semantic Scholar's 26 failed query pairs
   were not rerun.
