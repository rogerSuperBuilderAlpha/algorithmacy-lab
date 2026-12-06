[Built by Claude (Fable 5.2 subagent), 2026-12-03, run dxda-lib-2026-12, stage S9 gap check G3.]

# GAP_CHECK_3 — claims c9 and m7 (run 3)

## Claims tested

**c9** says no prior work frames LLM interfaces as animation for decision design. `GAP_CHECK.md` splits it
in two: (A) a work reads an LLM or agent interface as animation, and (B) it draws from that reading a design
method for the user's decisions. (A) is taken (L. Stark, 2024; Maeda & L. Stark, 2025; Jones, 2026), so a
work pre-empts c9 only if it reaches (B) from (A).

**m7** says no prior model selects animation craft through decision competencies: it chooses which of the
animator's techniques to use according to what the person must be able to do to decide well.
`GAP_CHECK_2.md` splits it in three: (a) the animation reading, (b) the competencies a person needs to
decide through an opaque, binding, adaptive intermediary, and (c) the use of those competencies to select
professional animation techniques. A work pre-empts m7 only if it does (c) through something like (b).

I applied the close-hit rule of `FACETS_3_C.md` (G3, lines 93–96): "A hit is close if it selects animation
techniques for a decision interface by an account of what the person must do, or if it reads an LLM or agent
interface as animation and draws a design method for decisions from that reading." A hit that takes part of
either claim without meeting the rule is a neighbour.

## Result

I found no close hit. Both gap sentences stand as `GAP_CHECK.md` and `GAP_CHECK_2.md` word them; the
verdicts are below. The check adds three earlier owners of the selection move, in which what the person
must do selects the technique. All three sit outside AI interfaces: two select animation (Jiang et al.,
2026; Novick et al., 2011) and one selects decision support (Zachary, 1986). It also adds one
agent-interface paper that designs motion against the character reading (Grella, 2026). Jiang et al. (2026)
is one term short of a close hit: it selects animation techniques by an account of what the viewer must do,
but for data visualizations and perceptual tasks, with no decision in it.

Before searching I read `GAP_CHECK.md`, `GAP_CHECK_2.md`, `FACETS_3_C.md`, the G3 sections of
`SEARCH_LOG.md` and `triage/RUN3_C.md`, the card `cavez2026tellimation`, and the opening sections of the
cards `wu2026ainimation` and `stark2024animation`. Every other work named below comes from a result or
record I retrieved on 2026-12-03. Read depth is marked per work: *abstract* means the abstract or a
Consensus excerpt only; *full text, in part* means I opened the full text and read the pages cited; *card*
means I relied on this library's card.

## Legs

All legs ran on 2026-12-03. Requests carried no API key and no contact address. The per-query rows, with
top ids, are in `SEARCH_LOG.md` under "G3 — gap check 3 (S9), 2026-12-03".

### Legs that failed or were not run

| source | what I sent | result |
|---|---|---|
| OpenAlex | one probe, `title_and_abstract.search:"animation principles" "large language model"` (14:04 UTC) | HTTP 429, retry-after 35708 s (shared daily budget). Not retried. |
| Semantic Scholar | one probe, `/paper/search?query=animation principles large language model interface` | HTTP 429. Not retried. |
| Scholar Gateway | nothing | Not attempted: `ACCESS_DENIED` earlier today (lead's row in `SEARCH_LOG.md`). |
| DBLP | `q=animation LLM` on the publication API at dblp.org, dblp.uni-trier.de and dblp.dagstuhl.de | HTTP 202 with a bot-check page on all three; a second fetch tool got "Access Denied". I did not work around the check. The Crossref venue sweeps below stand in for it. |

### Consensus — 28 topic queries and 2 known-item lookups

No filters. C01–C03 used the default page of 20; from C04 on I set the page size to 40. C01–C10 are the
ten G3 queries of `FACETS_3_C.md`; C11–C30 are mine.

| # | exact query | n | what came back |
|---|---|---|---|
| C01 | `animation principles for the design of LLM agent interfaces` | 20 | L. Stark 2024; So et al. 2026. No close hit. |
| C02 | `chatbot as animated character design implications for user decisions` | 20 | Anthropomorphism experiments; L. Stark 2024; Maeda & Quan-Haase 2024 (10.1145/3630106.3658956). |
| C03 | `design guidelines derived from animation techniques for conversational agent interfaces` | 20 | Ávila-Muñoz et al. 2021; L. Stark 2024; `parmar2022designing`. |
| C04 | `selecting animation techniques by user task requirements decision support interface` | 40 | González & Kasper 1997; González 1996; Novick et al. 2011; Sergeev et al. 2025. All pre-LLM or not about AI. |
| C05 | `staging anticipation timing cues improve decision accuracy AI agent interface` | 40 | Jiang, Chen et al. 2026 (pacing); Silva et al. 2023. None uses animation craft for decisions. |
| C06 | `keyframes in-betweens metaphor human control of generative AI output` | 40 | Zhang & Davis 2026 first; the rest is computer graphics. |
| C07 | `animating AI agent actions preview before commit human oversight` | 40 | Oversight studies; none uses animation. |
| C08 | `puppetry animation craft design framework language model agent` | 40 | Lewis et al. 2026; L. Stark 2024; Weir 2026 (10.1145/3800645.3812869); Sun & Gualeni 2025 (10.1007/978-3-031-89037-6_3); the rest is AI for animation production. |
| C09 | `animation theory generative AI interface decision making` | 40 | Wu & Masson 2026; L. Stark 2024; the rest is generative AI in animation production. |
| C10 | `cartoon animation techniques agentic user interface agent actions` | 40 | Animated interface agents of the 1990s and 2000s; L. Stark 2024. |
| C11 | `animation principles applied to large language model interfaces to support user decision making` | 39 | Wu & Masson 2026 first; L. Stark 2024; So et al. 2026; Kasner & Dušek 2026 (10.18653/v1/2026.teachingnlp-1.1). |
| C12 | `what an animator knows about designing AI agent interfaces` | 40 | Kurian 2025; L. Stark 2024; Jones 2026. |
| C13 | `Disney principles of animation applied to chatbot design` | 40 | Kurian 2025 first; L. Stark 2024; Siskind et al. 2024; Lewis et al. 2026; Thesen 2020 (10.1177/1746847720969919). |
| C14 | `LLM as animation: the chat interface as frames, streaming text and the illusion of motion` | 40 | L. Stark 2024 first; Wu & Masson 2026; So et al. 2026; the rest is LLMs that generate animation or avatars. |
| C15 | `decision support animation techniques selection: which animation for which decision task` | 40 | González & Kasper 1997; Jiang et al. 2026 (10.1186/s41235-026-00724-y); González 1996; data visualization and instruction. No AI. |
| C16 | `we derive testable design propositions for AI interfaces from professional animation practice` | 40 | Kurian 2025 first; L. Stark 2024; Wu & Masson 2026; the rest is AI in animation production. |
| C17 | `animated preview of an AI agent's planned actions improved users' detection of errors before approval` | 40 | Grunde-McLaughlin et al. 2026 first; plan-preview and oversight systems. None uses animation. |
| C18 | `motion design guidelines for generative AI and agentic interfaces: thinking indicators, streaming, transitions` | 40 | Grella 2026 first; Wu & Masson 2026; Min & Xia 2025. |
| C19 | `timing and pacing of AI responses as a design material for user deliberation and decision quality` | 40 | `tan2026impact`; Jiang, Chen et al. 2026; Choi et al. 2026; latency studies. No animation craft. |
| C20 | `anticipation cues before an AI agent acts give the user a chance to intervene or change their mind` | 40 | Newman et al. 2020; intervention and oversight studies. None uses animation. |
| C21 | `craft knowledge from film, theatre or animation as a design framework for human-AI decision making interfaces` | 40 | Kurian 2025 first; L. Stark 2024; Clanton & Young 1994 (10.1145/259963.260524). |
| C22 | `competencies users need to make decisions through opaque AI agents and interface techniques matched to each competency` | 40 | AI-literacy and explainable-AI work. No animation. |
| C23 | `computer-use agent cursor movement animation helps users follow and understand agent actions` | 40 | Cao et al. 2026 first; García García et al. 2018. |
| C24 | `animacy and animation of AI chatbot text: effects on user judgment and decision quality rather than on liking of the character` | 40 | Anthropomorphism studies; L. Stark 2024. |
| C25 | lookup: `Just-in-Time Tokens: Adaptive Token Pacing for Cognitive-Friendly LLM Streaming` | 40 | Zhu et al. 2026 first; Xiao & Yang 2025 second. |
| C26 | lookup: `Personality Archetypes, Pantomime, Comics: New Methods to Design Interfaces with Human Traits` | 40 | Pinhanez 2019 first; Pinhanez 2017 second. |
| C27 | `users fill in the gaps between a chatbot's outputs like viewers of animation: closure, missing frames, and design for the user's decision` | 40 | Maeda & Quan-Haase 2024 first; L. Stark 2024; Jones 2026; Tellimation eighth. No close hit. |
| C28 | `mapping animation techniques to the cognitive requirements of decision makers: a selection model for interface designers` | 40 | González & Kasper 1997 first; González 1996; Jiang et al. 2026 fifth; animated-map studies; Zachary 1986. |
| C29 | `animation in automation displays: anticipation and staging cues for operator decision making, human factors` | 40 | Ebisu et al. 2025 first; García García et al. 2018 second; Hu et al. 2024; automation-transparency and trust studies without animation. |
| C30 | `framework linking what users must be able to do to decide well with an AI system to animation design choices in the interface` | 40 | Explainable-AI and decision-support design frameworks; Van den Bossche & Abdul Khalil 2026; Wu & Masson 2026; Kurian 2025. No close hit. |

### arXiv — 29 queries (export.arxiv.org)

"D" stands for `submittedDate:[202501010000 TO 202612312359]`. "Total" is arXiv's count; where it exceeds
the number I read, the note says how many I read.

| # | exact query | total | note |
|---|---|---|---|
| A01 | `all:"animation principles" AND (all:"large language model" OR all:LLM OR all:"language models") AND all:decision` | 0 | |
| A02 | `abs:animator AND (abs:"AI agent" OR abs:"AI agents" OR abs:"LLM agent") AND abs:interface` | 3 | None close. |
| A03 | `(abs:Disney OR abs:"illusion of life") AND (abs:chatbot OR abs:"conversational agent" OR abs:"language model") AND (abs:design OR abs:interface)` | 0 | The form misses Kurian (arXiv 2504.08670), so it is too tight. |
| A04 | `abs:"as animation" AND (abs:LLM OR abs:chatbot OR abs:"language model" OR abs:"AI agent")` | 472 | First 50 read by title. arXiv's stemmer matches "animal". None close. |
| A05 | `(ti:animating OR ti:animated OR ti:animation) AND (abs:"agent actions" OR abs:"agent behavior" OR abs:"agentic") AND (abs:user OR abs:users) AND cat:cs.HC` | 8 | None close. |
| A06 | `cat:cs.HC AND abs:animation AND (abs:decision OR abs:decisions OR abs:"decision-making") AND D` | 10 | None close. |
| A07 | `cat:cs.HC AND (abs:"animation principles" OR abs:"principles of animation" OR abs:"animation techniques" OR abs:animator OR abs:animators) AND D` | 194 | First 100 read by title. Returned Lewis et al., Tellimation, Wu & Masson and Kurian. No new close hit. |
| A08 | `abs:"motion design" AND (abs:LLM OR abs:"generative AI" OR abs:"AI agent" OR abs:chatbot OR abs:"conversational agent")` | 2 | None close. |
| A09 | `abs:staging AND abs:anticipation AND (abs:interface OR abs:agent OR abs:animation)` | 60 | 30 returned, 10 read by title. Off topic. |
| A10 | `abs:animacy AND (abs:LLM OR abs:"language model" OR abs:chatbot) AND (abs:interface OR abs:"interaction design")` | 1 | Off topic. |
| A11 | `(abs:"token-by-token" OR abs:typewriter OR abs:"streaming text" OR abs:"text streaming") AND abs:animation AND (abs:LLM OR abs:"language model" OR abs:chatbot)` | 0 | |
| A12 | `(abs:"token pacing" OR abs:"adaptive pacing" OR abs:"streaming speed" OR abs:"output speed") AND (abs:LLM OR abs:"language model") AND (abs:users OR abs:participants)` | 4 | Xiao & Yang 2025 (arXiv 2504.17999). |
| A13 | `(abs:"animated explanation" OR abs:"animated explanations" OR abs:"explanatory animation") AND (abs:AI OR abs:"machine learning") AND (abs:decision OR abs:decisions)` | 0 | |
| A14 | `abs:cursor AND (abs:animation OR abs:animated) AND (abs:"computer use" OR abs:"GUI agent" OR abs:"web agent" OR abs:"computer-use")` | 0 | |
| A15 | `(abs:"in-betweens" OR abs:inbetweens OR abs:"in-between frames") AND (abs:LLM OR abs:"language model" OR abs:"generative AI") AND (abs:user OR abs:users OR abs:interface)` | 4169 | Unusable: arXiv splits the hyphenated terms into words. |
| A16 | `ti:animation AND ti:interface AND D` | 1 | Off topic. |
| A17 | `abs:animated AND abs:decision AND abs:AI AND (abs:interface OR abs:interfaces) AND abs:users AND D` | 0 | |
| A18 | `(abs:puppeteer OR abs:puppeteering OR abs:ventriloquist) AND (abs:LLM OR abs:chatbot OR abs:"language model") AND (abs:metaphor OR abs:framing OR abs:frame)` | 3 | Sun & Gualeni 2025 (arXiv 2501.15346). None close. |
| A19 | `abs:"apparent motion" AND (abs:LLM OR abs:chatbot OR abs:"user interface" OR abs:"language model")` | 4 | Off topic. |
| A20 | `(ti:animation OR ti:animating OR ti:animated OR ti:animate) AND (ti:AI OR ti:LLM OR ti:agent OR ti:agents OR ti:chatbot OR ti:"language model") AND cat:cs.HC AND D` | 13 | Returned Wu & Masson. None new. |
| A21 | `abs:animation AND abs:oversight AND D` | 4 | None close. |
| A22 | `abs:animation AND (abs:agentic OR abs:"AI agents") AND (abs:"user experience" OR abs:UX OR abs:"user interface") AND D` | 4 | None close. |
| A23 | `(abs:dramaturgy OR abs:cinematography OR abs:"film editing" OR abs:"stage magic") AND (abs:"AI agent" OR abs:LLM OR abs:chatbot) AND abs:interface AND abs:design` | 0 | |
| A24 | `(abs:"animated characters" OR abs:"animated character") AND (abs:LLM OR abs:chatbot OR abs:"language model" OR abs:ChatGPT) AND (abs:design OR abs:interface)` | 3 | Off topic. |
| A25 | `abs:animation AND abs:anthropomorphism AND (abs:LLM OR abs:chatbot OR abs:"language model")` | 4 | None close. |
| A26 | `(abs:cartoon OR abs:cartoons) AND (abs:chatbot OR abs:LLM OR abs:"language model") AND (abs:metaphor OR abs:metaphors)` | 1 | Off topic. |
| A27 | `abs:animated AND (abs:"generative AI" OR abs:LLM OR abs:"AI-generated") AND (abs:review OR abs:verify OR abs:verification) AND abs:users AND cat:cs.HC AND D` | 1 | Wu & Masson only. |
| A28 | `abs:animation AND (abs:"decision quality" OR abs:"AI-assisted decision" OR abs:"human-AI decision")` | 1 | Off topic. |
| A29 | `abs:slower AND (abs:animation OR abs:animations) AND (abs:AI OR abs:LLM) AND abs:users AND cat:cs.HC` | 1 | Wu & Masson only. |

### Crossref — 12 keyword queries, 12 venue sweeps, 23 journal-scoped queries (api.crossref.org)

**Keyword queries.** Crossref ranks loosely on these, so totals run to hundreds of thousands and I read only
the top rows.

| # | field and query | filter | returned | note |
|---|---|---|---|---|
| CR01 | `query.bibliographic="animation principles" "large language model" decision` | from 2024-01-01 | 40 (12 read) | Nothing relevant. |
| CR02 | `query.bibliographic=animator "AI agent" interface` | from 2024-01-01 | 40 (12 read) | Nothing relevant. |
| CR03 | `query.bibliographic="Disney principles" chatbot` | from 2024-01-01 | 40 (12 read) | Siskind et al. 2024 among the 40. Nothing new. |
| CR04 | `query.bibliographic="LLM as animation"` | from 2024-01-01 | 40 (12 read) | LLMs that generate animation. |
| CR05 | `query.bibliographic="animating AI agent actions"` | from 2024-01-01 | 40 (12 read) | Agent-action audit and safety work. No animation. |
| CR06 | `query.bibliographic="decision support" "animation techniques" selection` | from 2024-01-01 | 40 (12 read) | Decision-support papers without animation. |
| CR07 | `query.title=animation large language model interface` | from 2023-01-01 | 100 (7 kept by title) | AI for animation production. |
| CR08 | `query.title=animation chatbot conversational agent design` | from 2023-01-01 | 100 (1 kept) | Off topic. |
| CR09 | `query.title=animating AI agent` | from 2023-01-01 | 100 (48 kept) | Returned Jones 2026. Nothing new. |
| CR10 | `query.title=animator artificial intelligence interface decision` | from 2023-01-01 | 100 (1 kept) | Off topic. |
| CR11 | `query.title=Disney animation principles AI design` | from 2023-01-01 | 100 (60 kept) | Returned Kurian 2025. Nothing new. |
| CR12 | `query.title=animation decision making interface` | from 2023-01-01 | 100 (3 kept) | Off topic. |

"Kept by title" means the title matched `animat|puppet|disney|keyfram|cartoon`.

**Venue sweeps** (`query.container-title` plus `query.title`, from 2025-01-01, 200 rows, then filtered on my
side by container name and title words). Title words: set 1 = `animation animated animating animator`;
set 2 = `puppet puppetry keyframe keyframing choreography Disney cartoon staging anticipation pacing timing
motion`.

| venue | set 1: kept | set 2: kept | note |
|---|---|---|---|
| CHI (and CHI Extended Abstracts) | 13 of 200 | 61 of 200 (40 read) | Set 2 returned Zhu et al. 2026 and Jiang, Chen et al. 2026. Nothing on an LLM or agent interface as animation. |
| PACM HCI (CSCW and others) | 0 of 200 from the right container | not run | See the journal-scoped rows. |
| DIS | 3 of 200 | 6 of 200 | Weir 2026 (puppetry for robots). |
| IUI | 1 of 200 | 4 of 200 | Nothing relevant. |
| HFES Annual Meeting | 0 of 156 | not run | See the journal-scoped rows. |
| UIST | 2 of 200 | 21 of 200 | Returned Zhang & Davis 2026. Nothing new. |
| CUI | 1 of 148 (words `animation animated animating animator puppet motion timing pacing`) | — | Nothing relevant. |
| FAccT | 0 of 200 (words `animation animated animating animator puppet character anthropomorphic`) | — | |

Each sweep is a relevance-ranked sample of at most 200 records with fuzzy container matching, and it catches
only titles that carry one of the words.

**Journal-scoped queries** (`/journals/{issn}/works`, `query.bibliographic`). Words 1 = `animation animated
animating animator`; words 2 = `animations animate animators animacy`. Crossref matches these on title-level
fields, not abstracts. Each zero has a control query on the same journal that returned records.

| journal (ISSN) | words 1 | words 2 | control and note |
|---|---|---|---|
| Proceedings of the HFES Annual Meeting (2169-5067) | from 2024: 1 (10.1177/10711813241275077, animated hurricane risk trajectories, 2024) | from 2024: 0 | 420 works dated 2026 are indexed. A third query on 2026 titles, `large language model LLM chatbot generative AI agent conversational`, returned 100 of 101; 34 matched by title; none concerns animation. |
| Theoretical Issues in Ergonomics Science (1463-922X) | from 2018: 0; `animation` alone from 2000: 1 (10.1080/14639220412331529591, biomechanics, 2005) | from 2000: 0 | |
| Human Factors (0018-7208) | from 2020: 1 (10.1177/00187208211060900, healthcare symbols) | from 2020: 0 | |
| PACM HCI (2573-0142) | from 2025: 0 | from 2025: 0 | `chatbot` from 2025: 9. |
| International Journal of Human-Computer Studies (1071-5819) | from 2024: 3 (10.1016/j.ijhcs.2024.103257; 10.1016/j.ijhcs.2024.103365, AniBalloons; 10.1016/j.ijhcs.2024.103258) | from 2024: 1 (10.1016/j.ijhcs.2025.103486) | None reads an AI interface as animation. |
| International Journal of Human–Computer Interaction (1044-7318) | from 2024: 7 (e.g. 10.1080/10447318.2025.2605190) | from 2024: 3 (10.1080/10447318.2024.2338333; 10.1080/10447318.2024.2316368; 10.1080/10447318.2026.2630289) | None reads an AI interface as animation. |
| ACM TOCHI (1073-0516) | from 2024: 0 | not run | `interface` from 2024: 2. |
| Ergonomics (0014-0139) | from 2022: 0; `animation` alone from 2010: 0 | from 2010: 0 | `automation` from 2022: 20. |
| Applied Ergonomics (0003-6870) | from 2022: 0; `animation` alone from 2010: 0 | from 2010: 0 | `automation` from 2022: 24. |
| Interacting with Computers (0953-5438) | from 2022: 0 | not run | `interface` from 2022: 6. |
| Human–Computer Interaction (0737-0024) | from 2018: 0 | not run | `interface` from 2018: 4. García García et al. (2018) has no such word in its title, so this form misses it. |

I did not check the zeros against the publishers' own search. Crossref's journal lookup found no match for
*AI & Society* or *Behaviour & Information Technology*, so I did not sweep them. My first HFES sweep hit a
stub journal record (ISSN 1541-9312, no works after 2015) and returned a false zero; the row above is the
rerun on the full record.

### OpenCitations — citing works of 13 nearest priors (index v2; titles resolved through Crossref)

| seed | citing DOIs | note |
|---|---|---|
| L. Stark 2024, 10.1145/3630106.3658995 | 12 | Animation production, AI governance, puppetry; Maeda & Quan-Haase 2024. None close. |
| Pinhanez 2017, 10.5220/0006487500270038 | 5 | Same five as the 2026-12-02 OpenAlex list. None close. |
| Pinhanez 2019, 10.1007/978-3-030-32965-5_1 | 0 | |
| Maeda & L. Stark 2025, 10.1609/aies.v8i2.36664 | 0 | |
| Jones 2026, 10.1017/s0267190526100312 | 0 | |
| Kurian 2025, 10.1016/j.ijcci.2025.100788 | 1 | 10.70577/ktb0xb43 (AI and executive functions in early education). Not close. |
| Zhang & Davis 2026, 10.1145/3830398.3830586 | 0 | |
| So et al. 2026, 10.1145/3772363.3798591 | 0 | |
| González 1996, 10.1145/238386.238396 | 61 (10 from 2022, read by title) | Visualization transitions and microinteractions. None on AI interfaces. |
| González & Kasper 1997, 10.1111/j.1540-5915.1997.tb01332.x | 19 (4 from 2022, read by title) | None on animation for AI interfaces. |
| Novick et al. 2011, 10.1145/2038476.2038478 | 7 | Mobile UI animation and animation-API tools. None on AI or decisions. |
| Wu & Masson 2026, arXiv 2607.18507 | 0 | |
| Cavez et al. 2026 (Tellimation), arXiv 2610.07039 | 0 | |

A zero for a 2025 or 2026 work means OpenCitations holds no citing record yet.

### Web search — 9 queries

| # | exact query | links | note |
|---|---|---|---|
| W1 | `"animation principles" "large language model" interface decision design paper` | 10 | Keyframer (arXiv 2402.06071); practitioner pages. No match. |
| W2 | `"animator" "AI agent" interface design craft staging timing anticipation paper 2026` | 10 | AI tools for animators; Son et al. 2026 (arXiv 2603.02050). No match. |
| W3 | `"Disney principles" chatbot OR "conversational AI" OR "LLM" interface design research` | 10 | Kurian (arXiv 2504.08670) only. |
| W4 | `"LLM as animation" OR "chatbot as animation" OR "AI as animation" OR "interface as animation" design decisions` | 10 | No page uses any of the four phrases. |
| W5 | `"animating" "agent actions" OR "agent's actions" interface users follow intervene CHI 2026 OR UIST 2026 OR arXiv` | 10 | Oversight papers (arXiv 2603.02050; arXiv 2602.16844); `feng2026cocoa`. No animation. |
| W6 | `"decision support" "animation techniques" selection framework which animation for which task AI interface` | 10 | González 1996; González & Kasper 1997; Wu & Masson 2026; an interface-pattern selection preprint (arXiv 2602.22343). No match. |
| W7 | `"principles of animation" "AI agents" OR "agentic" user interface research decision-making 2026` | 10 | Practitioner and vendor pages; Scibelli et al. 2025 (arXiv 2512.11979). No research paper applies animation principles to agent interfaces. |
| W8 | `"animate the decision" OR "animating decisions" OR "decision experience design" animation AI interface` | 10 | González 1996; González & Kasper 1997. No page uses the phrases. |
| W9 | `"illusion of life" OR "Thomas and Johnston" LLM OR chatbot OR "AI agent" interface design framework users decisions` | 19 | So et al. (arXiv 2603.04613); Diefenbach & Ullrich 2026 (arXiv 2603.16633). Neither uses animation craft. |

### Records and full texts opened

- Crossref records for 18 DOIs, to confirm authors, venue and year of the neighbours below. A nineteenth,
  the arXiv DOI of Grella 2026, is not in Crossref.
- arXiv abstracts by id: 2603.04613, 2603.16633, 2603.02050, 2602.16844, 2504.17999, 2607.00523, 2512.11979.
- Full text, in part: Grella 2026 (arXiv PDF, 16 pp.), Jiang et al. 2026 (open access, 14 pp.), Ávila-Muñoz
  et al. 2021 (open access, 28 pp.). The copies sit in the session scratchpad, outside the repo.
- Not reachable: the ACM PDF of Novick et al. 2011 (HTTP 403).

### Instrument check

Nine of the thirteen known priors came back from a topic query: L. Stark 2024 (14 of the 28 Consensus topic
queries), Wu & Masson 2026 (7 Consensus, 4 arXiv), Kurian 2025 (5 Consensus, 1 Crossref, 1 arXiv), Jones 2026
(3 Consensus, 1 Crossref), So et al. 2026 (3 Consensus), Lewis et al. 2026 (2 Consensus, 1 arXiv), Cavez et
al. 2026 (1 Consensus, 1 arXiv), Zhang & Davis 2026 (1 Consensus, 1 Crossref sweep) and Siskind et al. 2024
(1 Consensus, 1 Crossref). Four did not: Maeda & L. Stark 2025, Pinhanez 2017 (found only by the C26
lookup), Hau 2026 and Govind Reddy 2026. The queries therefore find most work of the kind sought and miss
some.

## Hits near either claim

### Known priors (not new finds)

The instrument check above says which of these came back today.

| work | where it is held | c9 | m7 |
|---|---|---|---|
| L. Stark 2024, 10.1145/3630106.3658995 | `stark2024animation` | Owns (A). No (B). | Owns (a). |
| Maeda & L. Stark 2025, 10.1609/aies.v8i2.36664 | `maeda2025anthropomorphism` | (A), extended to a network of animators. No (B). | (a). |
| Jones 2026, 10.1017/s0267190526100312 | `jones2026animating` | (A), for voice interfaces. No (B). | (a). |
| Wu & Masson 2026, arXiv 2607.18507 | `wu2026ainimation` | Animates LLM output for review; no character reading, no "decision". | One technique (transitions); no selection. |
| Kurian 2025, 10.1016/j.ijcci.2025.100788 | `kurian2025once` | Animation as design guidance for AI, for children. | Selects technique by the child's developmental stage, not by decision competency. |
| Cavez et al. 2026, arXiv 2610.07039 | `cavez2026tellimation` | None: no LLM interface read as animation. | Selects among 20 animations by what the receiver missed; no decision, no binding intermediary. |
| Pinhanez 2017, 10.5220/0006487500270038 | `pinhanez2017design` | None. | Anticipation before a binding chatbot act; puppetry as a design method. |
| Zhang & Davis 2026, 10.1145/3830398.3830586 | `zhang2026narrative` | None. | Keyframes and in-betweens in an LLM writing interface; one technique. |
| So, Cheng & Krishna Murthy 2026, 10.1145/3772363.3798591 | `GAP_CHECK_2.md` (loading-pause animations) | A spectrum of interface metaphors for LLMs; the abstract of its preprint (arXiv 2603.04613) names no animation craft and no decision. | None. |
| González 1996, 10.1145/238386.238396; González & Kasper 1997, 10.1111/j.1540-5915.1997.tb01332.x | `gonzalez1996does` | None: pre-LLM. | Animation properties and decision performance; no selection by competency. |

### New neighbours

None meets the close-hit rule. Quotations are from the abstract unless a page is given.

**Selection of animation, or of decision support, by what the person must do (bears on m7)**

| work | read | what it does | takes from m7 | does not do |
|---|---|---|---|---|
| Jiang, Matuk, Gopalakrishnan, Xu, Dykes, Bezerianos, Chevalier, Isenberg & Franconeri 2026, "Design guidelines for animated data visualization based on perceptual capacity limits", *Cognitive Research: Principles and Implications* 11:31, 10.1186/s41235-026-00724-y | full text, in part (pp. 1, 3–4, 7–8, 10–12) | Sorts what viewers do with animated data visualizations into tasks ("tracking tasks, holistic judgments, and noticing objects added to or removed from a display", p. 1), sets each against a perceptual capacity limit, and maps techniques to the tasks: "showing history traces, highlighting relevant objects, moving objects in stages, and incorporating interactivity" (p. 4). The guideline page "presents a table of suggested techniques aligned with each visual task" (p. 10). The authors present the scheme as a "hypothesis for making predictions about why some animations fail and how to fix them" (p. 4). | The selection move: a technique is chosen by what the viewer must do, in a task-by-technique table, offered as predictions to test. | No decision (the word does not occur in the text layer), no AI or LLM, no intermediary. Its tasks are perceptual, and its techniques come from visualization research (staging after Chevalier et al. 2014 and Fisher 2010, pp. 7, 10), not from the animator's craft. Takes nothing from c9. |
| Novick, Rhodes & Wert 2011, "The communicative functions of animation in user interfaces", SIGDOC '11, pp. 1–8, 10.1145/2038476.2038478 | abstract; plus the account in Ávila-Muñoz et al. 2021, p. 129 | Builds "a model that relates the purpose of the communication to the nature of the animation" and "a matrix with appropriateness/inappropriateness values for all combinations of communicative functions and animation types"; applies it to an MP3-player interface. Ávila-Muñoz et al. describe it as linking forms of animation to "their adequacy for achieving a certain communicative purpose" (p. 129). | The selection move in its oldest interface form: animation type chosen by communicative function. | The abstract names no decision, no user competency, no AI and no animation craft. Takes nothing from c9. |
| Ávila-Muñoz, Clemente-Mediavilla & Perez-Luque 2021, "Communicative Functions in Human-Computer Interface Design: A Taxonomy of Functional Animation", *Review of Communication Research* 9, 119–146, 10.12840/issn.2255-4165.030 | full text, in part (pp. 119, 121–122, 129, 141) | Proposes seven functions ("Identifying, Structural, Guide, Feedback, Didactic, Esthetic, and Emotive") from mobile design guidelines, "to help detect, classify, and assess the appropriateness of animations based on the functions they provide to an interface" (p. 119). | A function taxonomy a designer can use to judge an animation; no selection rule. | The text layer has no "chatbot" and no "Disney". The uses of "decision" I read (pp. 121–122) mean the designer's decisions. Takes nothing from c9. Held as reserve R5 in `triage/F9-F10.md`. |
| Zachary 1986, "A Cognitively Based Functional Taxonomy of Decision Support Techniques", *Human–Computer Interaction* 2(1), 25–63, 10.1207/s15327051hci0201_2 | abstract | Classifies decision-support techniques by "the six general kinds of cognitive support that human decision makers need", so that "Specific needs for assistance can then be tied to specific computational techniques in the taxonomy." | The logic of (b) → (c) for decision support at large: what the decision maker needs selects the technique. | No animation; no opaque or adaptive intermediary. Takes nothing from c9. |
| Hu, Jiang, Riedmiller & Xiong Bearfield 2024, "Motion-Based Visual Encoding Can Improve Performance on Perceptual Tasks with Dynamic Time Series", *IEEE TVCG* 31(1), 163–173, 10.1109/tvcg.2024.3456405 (online September 2024; the issue is dated January 2025); conference abstract in *Journal of Vision* 24(10), 1009, 10.1167/jov.24.10.1009 | abstracts | Tests staging and tracing in animated line charts on two judgments (mean, variance): "the benefit of dynamic displays can be task-dependent and misaligned with human preferences" (JoV abstract). | Evidence that the right animation technique depends on the viewer's task. | Perceptual judgments on charts, not decisions through an AI. The two abstracts and a Consensus excerpt of the results disagree on the direction of the staging effect; read the article before citing a number. |
| Van den Bossche & Abdul Khalil 2026, "From Pattern Libraries to Practice: Context-Aware Selection of AI Interface Patterns", IUI '26 Companion, pp. 54–56, 10.1145/3742414.3794714 | abstract | "a context-aware selection framework that translates situational factors (user, task, interface, regulatory context) into priorities over four design dimensions"; pilot with N = 6. | Selects AI interface patterns by an account of user and task. | No animation. |

**Motion or timing designed for LLM and agent interfaces (bears on c9)**

| work | read | what it does | takes from c9 | does not do |
|---|---|---|---|---|
| Grella 2026, "The Signal Rail: A Deterministic Motion Grammar for Communicating Conversational Agent State in Terminal Interfaces", arXiv 2608.10689v1 (preprint) | full text, in part (pp. 1–4, 8–9, 13) | Specifies a one-row status display with "a motion grammar (one kinetic rule per state, never color alone)" and "honesty (no invented progress or activity)" (p. 1). It ties the display to oversight: "oversight of agentic systems leans on indirect cues and on whatever status the agent shows" (p. 2). | Motion design for an agent interface, argued from the user's need to oversee. | It rejects the character reading: the rail is "mechanical rather than organic" (p. 3), and fiction offers "two failure modes to steer between: charisma without semantics, and presence without disclosure" (p. 4). Its sources are aviation alerting doctrine and railway signalling (p. 4); the text layer has no "animator", "Disney", "anticipation" or "staging", and no "decision". It selects a motion rule by the agent's state, not by what the person must do. "No user study yet" (p. 13). A footnote on p. 1 says a language model assisted in drafting the manuscript. |
| Zhu, Wang, Xie, Ma, Sun, Liu, Zheng & Li 2026, "Just-in-Time Tokens: Adaptive Token Pacing for Cognitive-Friendly LLM Streaming", CHI EA '26, pp. 1–8, 10.1145/3772363.3798936 | abstract | "a scheduling framework that aligns text delivery with individual reading rhythms and task complexity using structured units"; a controlled study (N = 24) on programming tasks "significantly reduces frustration and enhances cognitive alignment compared to standard streaming". | Timing of the LLM's token stream as a design variable set by the reader. | The abstract does not call the stream animation and reports no decision outcome. One technique, no selection among techniques. Held in the `spaces` library as `hzhu2026`. |
| Xiao & Yang 2025, "Streaming, Fast and Slow: Cognitive Load-Aware Streaming for Efficient LLM Serving", UIST '25, pp. 1–13, 10.1145/3746059.3747721 (arXiv 2504.17999) | abstract | An adaptive method that "strategically slows down the stream during complex or information-rich segments, thereby freeing computational resources for other users". | Stream pacing set by inferred cognitive load. | Its aim is to save compute; no animation, no decision. Held in the `spaces` library as `xiaoyang2025`. |
| Min & Xia 2025, "Feedforward in Generative AI: Opportunities for a Design Space", arXiv 2502.14229 (preprint) | abstract | Argues for feedforward: "designs that tell users what AI will generate before the user submits their prompt". | Anticipation in function. | No animation and no craft source. |
| Choi, Oh & Lee 2026, "Generative AI Interfaces as Cognitive Signals: How UI Structure Shapes Judgment Termination and User Revision", CHI EA '26, 10.1145/3772363.3799059 | abstract | A within-subjects experiment on how interface structure shapes "when users decide to terminate judgment"; it names "judgment timing as a distinct dimension of generative AI interaction". | The decision side of (B): an interface feature tied to when the user stops judging. | No animation. |
| Jiang, Chen et al. 2026, "Hear You in Silence: Designing for Active Listening in Human Interaction with Conversational Agents Using Context-Aware Pacing", CHI '26, 10.1145/3772318.3791238 | abstract | Five pacing strategies; a between-subjects study (N = 50) finds higher "perceived human-likeness, smoothness, and interactivity". | Timing as a design material for a conversational agent. | The outcomes are human-likeness, self-disclosure and engagement: timing spent on the character, not on the decision. |
| Cao, Hollan & Xia 2026, "Exploring Fairy Cursor as a Form of AI Agent for In-the-Flow Assistance: Design Opportunities and Challenges", DIS '26, pp. 1153–1169, 10.1145/3800645.3813082 | abstract | A cursor-centric assistant as a design probe. | An agent given a moving on-screen form. | No animation craft and no decision method. |
| Grunde-McLaughlin, Mozannar, Murad, Chen, Amershi & Fourney 2026, "Overseeing Agents Without Constant Oversight: Challenges and Opportunities", arXiv 2602.16844 (preprint) | abstract today; the `dxdfound` library holds `grundemclaughlin2026overseeing` at full text | A redesigned action trace cut the time to find errors, yet "although participants reported higher levels of confidence in their decisions, their final accuracy was not meaningfully improved". | The decision side of (B) for agent traces. | No animation. |

**Animation or craft with a measured effect on judgment (bears on m5 and the propositions, not on the gap)**

| work | read | what it reports |
|---|---|---|
| García García, Costanza, Verame, Nowacka & Ramchurn 2018, "Seeing (Movement) is Believing: The Effect of Motion on Perception of Automatic Systems Performance", *Human–Computer Interaction*, 10.1080/07370024.2018.1453815 (online 12 April 2018; Crossref gives vol. 36(1), 1–51) | abstract | Eight studies on a handwriting recognizer and a part-of-speech tagger: "animation cues can influence a participant’s perception of both systems’ performance", and the effect "persists even when the system’s performance decreases, but only when the difference in performance level between the systems being compared is small". |
| Ebisu, Yu, Aronson & Short 2025, "See What I Mean? Expressiveness and Clarity in Robot Display Design", RO-MAN 2025, pp. 2510–2516, 10.1109/ro-man63969.2025.11217606 | abstract | A collaborative navigation task (37 participants): animated displays gave "the greatest level of trust and satisfaction", while the robot with static eyes "had the highest completion success". |
| Newman, Biswas, Ahuja, Girdhar, Kitani & Admoni 2020, "Examining the Effects of Anticipatory Robot Assistance on Human Decision Making", LNCS, pp. 590–603, 10.1007/978-3-030-62056-1_49 | abstract | A user study (N = 99) finds "trends and participant comments suggesting people’s decision making changes in the presence of a robot anticipatory motion". Robots, not interfaces. |
| Silva, Rodrigues & Martinho 2023, "Believability, Anticipation, and... Timing", FDG '23, pp. 1–11, 10.1145/3582437.3582485 | abstract | "a model based on the principles of animation and anticipation that allows for emotion expression during gameplay while retaining the participants’ agency". The outcome is believability of game characters. |
| Sergeev et al. 2025, "Engineering-Psychological Aspects of Animation Application in User Interface of Robotic Systems", *Ergodesign*, 10.30987/2658-4026-2025-3-363-372 | abstract | "a classification and examples of animation application in user graphical interfaces" and general recommendations. No LLM and no selection model. |
| Pinhanez 2019, "Personality Archetypes, Pantomime, Comics: New Methods to Design Interfaces with Human Traits", CCIS, pp. 1–19, 10.1007/978-3-030-32965-5_1 | abstract (`triage/RUN3_C.md` had the title only) | "four design methods are presented, using frameworks and techniques used in social psychology, theater, comics, and movie animation", illustrated by "three student workshops in the context of designing a service recovery interface for e-commerce". It sits in the post-proceedings of the conference where `pinhanez2017design` appeared and cites that paper (OpenCitations). The methods aim at a coherent personality and at handling conflict, not at decision competencies. |

Seen and set aside, abstract only: Diefenbach & Ullrich 2026 (arXiv 2603.16633), on breaking the illusion of
human conversation at the LLM front end, with no animation; Scibelli et al. 2025 (arXiv 2512.11979), a
framework for human-agent interaction with an "intent preview" pattern, with no animation; Son et al. 2026
(arXiv 2603.02050), on concurrent human-agent work in a design tool, with no animation; Sun & Gualeni 2025
(10.1007/978-3-031-89037-6_3), on AI agency between puppet and actor, which concerns authorship. One item
from a web-search summary, "Muñoz et al. (2023), Principles of Functional Animation in Interface Design", I
could not match to a record and have not used.

## Verdicts

**c9.** I found no work that frames an LLM or agent interface as animation and draws from that frame a
design method for the user's decisions, in Consensus (28 queries), arXiv (29 queries), Crossref (12 keyword
queries; sweeps of CHI, PACM HCI, DIS, IUI, HFES, UIST, CUI and FAccT from 2025; 23 journal-scoped queries
over 11 journals), OpenCitations (citing works of 13 nearest priors) and 9 web searches, all on 3 December
2026. [Claude's wording, for the author to keep, rewrite or reject.]

**m7.** I found no work that selects professional animation techniques through the competencies a person
needs to decide through an opaque, binding, adaptive intermediary, in the same sources on 3 December 2026.
[Claude's wording, for the author to keep, rewrite or reject.]

OpenAlex and Semantic Scholar answered HTTP 429, DBLP stood behind a bot check, and Scholar Gateway was not
attempted, so both sentences hold for the sources named only. Four of the thirteen known priors did not come
back from any topic query, so the search can miss work of this kind. Most neighbours were read at abstract
level.

What is left of each claim:

1. **c9 is unchanged from `GAP_CHECK.md`.** (A) stays with L. Stark; I found nobody who reaches (B) from
   (A). Two bodies of work now sit beside the claim without the animation reading: stream pacing set by the
   reader (Zhu et al., 2026; Xiao & Yang, 2025) and interface structure tied to when the user stops judging
   (Choi et al., 2026). Grella (2026) designs motion for agent state and argues against character, which
   makes it the contrast case for a paper that proposes better animation.
2. **m7 holds only with both of its terms.** "Animation craft" has to mean the animator's professional
   techniques, and the selecting account has to be decision competencies under an opaque, binding, adaptive
   intermediary. The selection move alone has five earlier owners: Kurian (2025) and Cavez et al. (2026)
   from the earlier checks, and Jiang et al. (2026), Novick et al. (2011) and Zachary (1986) from this one.
   Hu et al. (2024) supply evidence that the right technique depends on the task.
3. **These looser sentences are false.** "No prior model selects animation techniques by what the viewer
   must do" (Jiang et al., 2026; Cavez et al., 2026). "No prior model selects animation by its function in
   the interface" (Novick et al., 2011). "No prior work ties decision-support techniques to what the
   decision maker needs" (Zachary, 1986).
4. **The status of DXD's propositions has a parallel.** Jiang et al. (2026) also offer a task-by-technique
   mapping as predictions awaiting tests (p. 4, p. 12). A human factors reviewer may ask how DXD's
   propositions differ in kind; the difference available from this check is the object (a decision through
   an AI intermediary) and the source of technique (the animator's craft).

## Hits the lead may want carded

| key (proposed) | DOI or id | access | why | my recommendation |
|---|---|---|---|---|
| `jiang2026design` | 10.1186/s41235-026-00724-y | open (CC BY 4.0), 14 pp. | Nearest prior on the selection move outside AI: task → capacity limit → technique, with a table and a "hypothesis" status. Bears on m7 and on the staging proposition. | Card. |
| `novick2011communicative` | 10.1145/2038476.2038478 | ACM, HTTP 403 today; needs the author's browser session | First function-by-animation-type matrix for interfaces; a reviewer can raise it against any loose wording of m7. | Card. |
| `avilamunoz2021communicative` | 10.12840/issn.2255-4165.030 | open; today's working link is `https://rcommunicationr.org/index.php/rcr/article/download/17/17/26` (the link in `triage/F9-F10.md`, row R5, answered 404) | Already reserve R5. Holds the published account of Novick's model (p. 129). | Promote if Novick is carded; otherwise leave in reserve. |
| `zachary1986cognitively` | 10.1207/s15327051hci0201_2 | not checked | The need-to-technique precedent in decision support; human factors readers may know it. | Lead decides; a pointer at least. |
| `garciagarcia2018seeing` | 10.1080/07370024.2018.1453815 | not checked | Experiments in which motion raises the attributed performance of a smart system: evidence for m5, not a gap item. | Card if m5 needs an experiment of this kind. |
| `grella2026signal` | arXiv 2608.10689 | open (preprint) | Contrast case for c9: motion grammar by agent state, against character; honesty constraints bear on m5. Sole-author preprint, no user study. | Pointer, or a contrast card. |

Pointers only, no card proposed: Zhu et al. 2026 and Xiao & Yang 2025 (both already in the `spaces`
library), Hu et al. 2024, Ebisu et al. 2025, Pinhanez 2019, Choi et al. 2026, Min & Xia 2025, Van den
Bossche & Abdul Khalil 2026.

## Not covered

- OpenAlex, Semantic Scholar, Scholar Gateway and DBLP (see the failed legs). Zenodo was searched on
  2026-11-11 and DOAJ on 2026-12-02; I searched neither again today.
- Full-text search. Every leg matches titles and abstracts, or Consensus excerpts of open-access full text.
  A paper that reads an interface as animation only in its body may not surface.
- *AI & Society* and *Behaviour & Information Technology* as journals; books and theses beyond what
  Consensus and Crossref index; literature not in English; practitioner pages, which appeared in web-search
  results and which I did not open.
- Novick et al. 2011 in full, and every work marked *abstract* above.
