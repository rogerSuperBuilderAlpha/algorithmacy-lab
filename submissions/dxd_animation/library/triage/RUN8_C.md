# Triage, run 8, part C: F36 (prior transfers and the novelty check)

> **[Drafted by Claude (Opus 5.5 subagent), 2026-12-05; run `dxda-lib-2026-12f`, stage S3 triage, facet F36 only.]**
> This note documents the F36 gap search for q11 (has anyone applied stop-motion craft to human–AI interaction?) and
> maps the nearest neighbours for q10 (prior transfers from animation and puppetry to agents and robots). It holds no
> card prose and no manuscript prose. Every work below came back today as a record: a line of `search/F36.jsonl`, a
> row of `SEARCH_LOG.md` (F36 API table, lines 2028–2071), a held card in `cards/`, or a lookup I ran today (Crossref,
> Unpaywall, OpenCitations, the arXiv API, five Consensus searches, six web searches, four page fetches). Nothing is
> from memory. Works that Consensus or a web search surfaced are listed only after their DOI came back from Crossref
> today. "Abstract" means I read the abstract in the named record and nothing else; "title only" means no record I
> reached carried an abstract. Quoted words are the record's, with the record and field beside them. Every reading of
> a work I have not read in full is mine and **unconfirmed**. I read no full text today. I checked each proposed key and
> DOI against `~/iit-playground/dxd_animation_local/registry.tsv` and `cards/`; only the works marked "held" are in
> either.

Run `dxda-lib-2026-12f` · date 2026-12-05 · stage S3 triage · drafted by Claude.

## 1. Counts

**`search/F36.jsonl`**: 277 lines from the ten **Queries:** bullets of `FACETS_8_B.md`, F36: Crossref 180, arXiv 92,
Semantic Scholar 5, OpenAlex 0.

| query (S2, `tools/search.py`, 2026-12-05) | Crossref | arXiv | S2 |
|---|---|---|---|
| `stop-motion animation human-AI interaction` | 20 | 10 | 429 |
| `stop motion large language model conversational agent` | 20 | 10 | 429 |
| `stop-motion animation principles applied to robot behavior design` | 5 (20 logged; rest duplicates) | 10 | 429 |
| `animator frame by frame posing applied to chatbot or agent design` | 20 | 10 | 429 |
| `users perceived agent as animated character stop-motion study results` | 17 | 9 | 5 |
| `straight ahead versus pose to pose animation token-by-token generation` | 20 | 10 | 429 |
| `replacement animation regeneration language model responses` | 18 | 9 | 429 |
| `Wizard of Oz method puppetry hidden operator` | 20 | 10 | 429 |
| `animation principles applied to robots user study evaluation` | 20 | 8 | 429 |
| `puppetry principles conversational agents social robots` | 20 | 6 | 429 |

- Distinct titles: 257 (182 distinct DOIs; arXiv lines carry none). Three lines carry `in_registry` (`lewis2026invisible`,
  `lasseter1987principles` twice).
- On topic by title, my count: about 25. They are Dima et al. 2010; Schulz et al. 2018 (held as `schulz2019animation`);
  Ribeiro & Paiva 2019 ("Nutty-based Robot Animation"); Lewis et al. 2026 (held); Abdrashitov et al. 2019 (3D-printed
  stop-motion faces, a graphics system); Saini (haptic stop-motion camera tool); Zhou & Hu ("Beyond Words", typing
  behaviours); Korre 2023; Perez 2005; Kotsios et al. 2024; Grill 2015 (ConWIZ); Schlögl et al.; Hu et al. 2023
  (Wizundry); Fang et al. 2024 (LLM wizards); Jansen 2023 (Wizard of Errors); Marge 2017; Thies 2019 ("Neural Voice
  Puppetry", a graphics system); van Breemen 2004 and 2006; Lasseter 1987/1998; Li 2020 (Animated Cassie); Cho et al.
  2024; Roche 2009 ("Conversational puppetry: Priming via pseudo-confederate"); Luria et al. 2019. The rest is noise:
  stop-motion craft books and their front matter, LLM agents for chemistry, pose-estimation tokens, frame theory,
  steel frames, and chapters of *The Wizard of Oz*.
- No line of the file applies stop-motion craft to an AI system, chatbot, agent or robot.

**What failed.**
- OpenAlex: HTTP 429 on all ten S2 queries (`SEARCH_LOG.md` lines 2032–2068), and on my two queries and their two
  retries today ("Insufficient budget … resets at midnight UTC"). Hence no OpenAlex lines, and no OpenAlex `cites:`
  snowball.
- Semantic Scholar: HTTP 429 on nine of ten S2 queries, and on my three queries today after two retries each. No
  Semantic Scholar citation chase.
- Madill et al. 2025, author PDF at `ilab.ucalgary.ca/static/publications/chi-2025-madill.pdf`: HTTP 404 to my fetch
  today, although a web search indexed it (see §3). Not bypassed.
- TU Delft thesis on LLMs in physical prototypes (`repository.tudelft.nl/file/File_a25b22c9-…`): the fetch failed on
  size (over 10 MB). Title and author not taken from a record; not listed below.
- Consensus files: `~/iit-playground/dxd_animation_local/consensus/` holds two run-8 files, `…_run8_q10_puppetry_
  principles_agents.json` and `…_run8_q12_eye_tracking_puppeteer.json` (20 records each). Neither holds the first
  query whose 20 results the brief lists (Stark 2024; Samet et al. 2026; …). I could not check that list against a
  saved file. My own searches re-found nine of its works (Stark, Samet, Al-Badry, Jones, Hendry, Hau, Heisler, Rashik,
  Łukasik); Kurian 2025 was not among my results.
- Scholar Gateway, ACM DL, IEEE Xplore and Google Scholar: not searched.

## 2. Query log (mine, 2026-12-05)

Scripts and raw results: `/private/tmp/claude-501/s/093102777317/scratchpad/f36/querylog.jsonl` (APIs),
`…/f36/recs.jsonl` (DOI records), `…/f36/citing_recs.jsonl` and `oc_*.json` (snowball). User-Agent `lit-search/1.0`.

| # | source | query (exact) | hits |
|---|---|---|---|
| 1 | Crossref | `stop-motion chatbot` | 20 (none on AI) |
| 2 | Crossref | `stop-motion conversational agent design` | 20 (none on stop motion and agents together) |
| 3 | Crossref | `stop motion animation generative AI interaction design` | 20 (He 2026, generative AI in stop-motion script teaching: reverse direction) |
| 4 | Crossref | `stop-motion human-robot interaction` | 20 (Al-Badry 2019 only) |
| 5 | Crossref | `frame-by-frame language model output interaction design` | 20 (none) |
| 6 | Crossref | `puppetry large language model` | 20 (none) |
| 7 | Crossref | `wizard visibility Wizard of Oz study participants` | 20 (Kotsios 2024) |
| 8 | Crossref | `operator disclosure teleoperated robot users revealed` | 20 (none) |
| 9 | Crossref | `puppeteer chatbot AI agent design` | 20 (none) |
| 10 | Crossref | `stop-motion robot animation social robot` | 20 (Weymouth 2019; Al-Badry 2019; Balit 2016) |
| 11 | Crossref | `streaming text animation large language model user perception` | 20 (none) |
| 12 | Crossref | `stop-motion interaction design prototyping` | 20 (Bonanni & Ishii 2009) |
| 13 | arXiv | `all:"stop motion" AND (all:chatbot OR all:"language model" OR all:"conversational agent" OR all:"AI assistant")` | 1 (Vocal Sandbox 2024; "stop motion" in another sense, by title) |
| 14 | arXiv | `all:"stop-motion" AND all:"human-robot interaction"` | 0 |
| 15 | arXiv | `all:"stop motion" AND all:"interaction design"` | 0 |
| 16 | arXiv | `all:puppetry AND (all:"language model" OR all:chatbot OR all:LLM)` | 0 |
| 17 | arXiv | `all:"wizard of oz" AND (all:visibility OR all:disclosure OR all:visible OR all:deception)` | 4 (none on visibility, by title) |
| 18 | arXiv | `all:streaming AND all:"language model" AND (all:animation OR all:"frame by frame" OR all:typing) AND all:user` | 15 (Xiao 2025, held) |
| 19 | arXiv | `abs:puppeteer AND (abs:robot OR abs:agent) AND abs:"user study"` | 3 (Wang 2022 end-user puppeteering; Zhang 2025 LLM-assisted robot "puppeteer" teleoperation) |
| 20 | arXiv | `abs:"animation principles" AND (abs:chatbot OR abs:"conversational agent" OR abs:"language model")` | 0 |
| 21 | arXiv | `abs:"stop motion" AND abs:robot` | 1 (as #13) |
| 22 | arXiv | `abs:ventriloquism AND (abs:robot OR abs:agent OR abs:AI)` | 1 (off topic) |
| 23 | arXiv | `abs:"stage magic" AND (abs:robot OR abs:agent OR abs:AI OR abs:interface)` | 2 (off topic) |
| 24 | arXiv | `abs:"wizard of oz" AND abs:operator AND (abs:reveal OR abs:aware OR abs:revealed)` | 5 (Wizundry; none on visibility) |
| 25–27 | Semantic Scholar | `stop-motion animation conversational agent`; `stop motion animation human-AI interaction design`; `stop-motion prototyping robot` | 0 each (429 after two retries) |
| 28–29 | OpenAlex | `stop-motion chatbot`; `stop-motion conversational agent` | 0 each (429 after two retries) |
| 30 | Consensus | `applying stop-motion animation craft or techniques to the design of chatbots, conversational agents, large language model interfaces or social robots` | 50 (none on stop motion; nearest Stark 2024, Jones 2026, Lewis 2026, Hendry 2023) |
| 31 | Consensus | `effect of revealing or hiding the human wizard operator on user behavior in Wizard of Oz studies` | 30 (Nasir 2022; Kotsios 2024; Song 2022; Thomason & Litman 2013; Elmers 2024; Porcheron 2021) |
| 32 | Consensus | `streaming token-by-token text output of language models as animation, typing animation effects on user perception of chatbots` | 30 (Zhou et al. 2025 and Park & Lee 2024, both held; Zhou & Hu 2024; Cox 2026) |
| 33 | Consensus | `ventriloquism, object theatre or stage magic principles applied to designing social robots, voice assistants or chatbots` | 30 (Siskind 2024 held; Ramati 2024; Vermeulen 2017; Weir 2026; Hau 2026) |
| 34 | Consensus | `stop-motion animators interviewed to inform robot or interactive agent motion design` | 30 (Al-Badry 2019 held; Ribeiro & Paiva 2014, 2020; Samet 2026; Hwang 2026) |
| 35 | web | `"stop-motion" animators craft applied to designing AI chatbot OR "conversational agent" OR "large language model" interaction` | 10 links; none applies stop motion to an AI system |
| 36 | web | `"stop motion" prototyping robot behavior human-robot interaction design study` | 10 links; one (Madill et al. 2025) said to use stop motion |
| 37 | web | `LLM token streaming "frame by frame" animation metaphor user interface paper` | 10 links; practitioner blog posts only, no paper |
| 38–40 | web | known-item: Madill et al. 2025 title; Bonanni & Ishii 2009 abstract; (and the Crossref known-item lookups for both) | see §4 |
| 41 | OpenCitations v2 | works citing Al-Badry 2019, Bonanni 2009, Nasir 2022, Madill 2025, Kotsios 2024 | 0, 9, 10, 0, 2 |

Topic queries of my own: 37 (#1–37), over Crossref, arXiv, Semantic Scholar, OpenAlex, Consensus and the web; 32
returned records.

**Snowball** (OpenCitations, because OpenAlex and Semantic Scholar refused). Citing works resolved through Crossref
today. Nearer than the seed:
- Of Bonanni & Ishii 2009: Fallman & Moussette 2011, "Sketching with stop motion animation", *Interactions*,
  10.1145/1925820.1925833 (title only; stop motion as sketching in interaction design, not AI); Vistisen, Jensen &
  Poulsen 2016, "Animating the ethical demand", 10.1145/2874239.2874286 (Crossref abstract: "proposes animation-based
  sketching as a design method"; not stop motion by the abstract, not AI); Abdrashitov et al. 2019 (graphics).
- Of Nasir et al. 2022: nothing nearer by title. Vonschallen et al. 2025, "Exploring Persuasive Interactions with
  Generative Social Robots", 10.1145/3765766.3765866 (title only) is the only LLM-era citing work.
- Of Kotsios et al. 2024: Gamboa et al. 2025, "We Are the Robots: Tapping Into the Lived Experiences of Wizards of Oz",
  10.1145/3706599.3720149 (title only; the operator's side, not the user's).
- Of Al-Badry 2019 and Madill 2025: no citing works in OpenCitations.

## 3. Verdict on (a): stop-motion craft carried into interaction with AI, chatbots, agents or robots

**For conversational agents, LLM interfaces and AI assistants:** I found no work that applies stop-motion technique,
stop-motion animators' practice or stop-motion theory to the design or analysis of interaction with conversational
agents, chatbots, LLM interfaces or AI assistants, in Crossref, arXiv, Consensus and a general web search on
2026-12-05, with 37 queries of my own and the ten S2 queries (277 lines). OpenAlex and Semantic Scholar refused every
request today (HTTP 429), so their own indexes were not searched directly; Consensus draws on both. ACM DL, IEEE
Xplore, Google Scholar, Scholar Gateway, the animation journals by issue, and theses outside the web index were not
searched.

**For robots, one candidate I could not confirm:**
- Madill, P., Newton, M., Zhao, H., Lian, Y., [McKendrick, Z., Finn, P., Nittala, A. S., Sharlin, E. — the last four
  from the project page]. (2025). Playing with robots: Performing arts techniques for designing and understanding
  robot group movement. *CHI '25*. 10.1145/3706598.3713996 [R: Crossref, 2026-12-05; no abstract in the record].
  - What I read: the abstract on the lab's project page (`ilab.ucalgary.ca/publications/chi-2025-madill/`, fetched
    today): "we introduce a formal design approach derived from the performing arts to design robot group behaviour";
    twelve "common group movement patterns" were "transposed … into a performance script", with "a scale model to
    support the performance process"; "We evaluated our refined models with 20 volunteers in a user study"; "participants
    performed better than chance in identifying the motion patterns without prior training". **The abstract does not
    contain "stop-motion".**
  - Why it may count: two web-search summaries today (queries #36 and #38) said the paper used stop-motion techniques
    to prototype the quadruped robots' movement patterns. I could not read the sentence: the indexed PDF answered 404.
    **Unconfirmed.** If the full text bears it out, this is stop-motion technique used as a design method for robot
    behaviour, with a user test, and the q11 sentence must not include "robots". It would still not be stop-motion
    craft applied to conversational agents or LLMs.
  - Open access: closed (Unpaywall, `is_oa: false`).

**Works that use stop motion in interaction design, but not for AI or robots** (they bound the claim from the other
side; a reviewer could cite them against an unscoped "nobody has brought stop motion into interaction design"):
- Bonanni, L., & Ishii, H. (2009). Stop-motion prototyping for tangible interfaces. *TEI '09*. 10.1145/1517664.1517729
  [R: Crossref]. Abstract (MIT Media Lab publication page, fetched today): "Building on the tradition of video
  prototyping for interaction design, stop motion is an effective technique for concept development in the design of
  Tangible User Interfaces"; "two workshops based on stop-motion techniques including pixillation, claymation and
  time-lapse photography". Tangible interfaces, not AI. Closed (Unpaywall).
- Fallman, D., & Moussette, C. (2011). Sketching with stop motion animation. *Interactions*. 10.1145/1925820.1925833
  [R: Crossref]. Title only. Closed (Unpaywall).

**Reverse direction (robots or AI used to make stop motion)**, already known to the run: Al-Badry & Sandoval 2019
(held, `albadry2019possibilities`, full text); Dima, Lee & Wright 2010, "Exploration of direct bi-manual interaction
in digitally mediated stop-motion animation", NordiCHI, 10.1145/1868914.1868992 [R: Crossref; title only; green OA at
`pure.ed.ac.uk`]: an interface for animators, not stop motion carried into AI. He 2026 (generative AI in stop-motion
script teaching, 10.1051/shsconf/202624401011, title only) is the same direction.

## 4. Nearest neighbours: (b) puppetry, theatre, magic, ventriloquism, animation principles; (c) operator shown or hidden; (d) streamed output as animation

"Tested" is from the abstract only. Depth is what I read today, or the held card's depth.

| key (proposed) | DOI [R: Crossref today] | type | what the record says it does (field) | direction | tested on users | depth | OA (Unpaywall) | held |
|---|---|---|---|---|---|---|---|---|
| **(a)/(b)** `madill2025playing` | 10.1145/3706598.3713996 | CHI paper | "a formal design approach derived from the performing arts to design robot group behaviour" (project-page abstract) | theatre (and, unconfirmed, stop motion) → robots | yes: "20 volunteers in a user study" (same) | abstract (project page) | closed | no |
| (b) `weir2026puppet` | 10.1145/3800645.3812869 | DIS paper | "We introduce puppetry as an embodied design practice in which designers and users inhabit and control physical prototypes to examine relational qualities before technical implementation" (Consensus abstract) | puppetry → robot design method | not stated as a test; "our findings show that puppeteering functions as a generative practice" | abstract | hybrid OA | no |
| (b) `samet2026embodied` | 10.1109/iccsic69301.2026.11521693 | conference review | "examines how AI interprets and applies principles of bodily articulation to puppet animation"; "A systematic search … (2014–2025) identified studies applying AI to puppet or object animation" (Consensus abstract) | AI → puppet animation (reverse) | review; reports "practitioner acceptance (75%)" | abstract | closed | no |
| (b) `vermeulen2017objection` | none (Utrecht University repository thesis) | MA thesis | "dramaturgical principles used in object theatre … offer a less anthropocentric perspective on … designs of social robots" (Consensus abstract) | object theatre → social robots | no (theory) | abstract | not checked (no DOI) | no |
| (b) `ribeiro2020practice` | 10.1007/978-3-030-46732-6_12 | book chapter | "we describe the 12 principles of robot animation" (Consensus abstract) | character animation → robots | review | abstract | closed | no (`ribeiro2012illusion` held) |
| (b) `weymouth2019good` | 10.64864/c8f396ec-5c19-4714-8ea6-4264a3a696ed | journal article, *Animation Studies* 14(1) | "Animation approaches such as storyboarding, character design and the Disney twelve principles" (Introduction, journal page) for "Social robots" | animation principles → social robots | no: "lay the groundwork" (Conclusion) | journal page read via fetch; no abstract on page | gold OA | no (named in `albadry2019possibilities` as an interviewee) |
| (b) `hendry2023are` | 10.1609/aiide.v19i1.27538 | AIIDE paper | "Stanley's personality is shaped by traditional acting methods applied to a large language model" (Crossref abstract) | acting and directing → LLM character | not stated (public encounters) | abstract | bronze OA | no |
| (b) `ramati2024algorithmic` | 10.1177/20563051231224401 | journal article | AI speaking agents "are performing algorithmic ventriloquism" (Crossref abstract) | ventriloquism → analysis of AI voices | no (theory) | abstract | gold OA | no |
| (b) `hau2026prosopopoeia` | 10.1080/15358593.2026.2619407 | journal article | "deliberate prosopopoeia treats the machine as a performance to be managed rather than a subject to be believed" (Consensus abstract) | rhetoric/performance → LLM use | classroom "empirical material", no test | abstract | hybrid OA | no |
| (b) held | `siskind2024would`, `lewis2026invisible`, `pinhanez2017design`, `ribeiro2012illusion`, `takayama2011expressing`, `schulz2019animation`, `bates1994role`, `stark2024animation`, `jones2026animating` | — | magic → chatbots (tested: "human evaluators preferred interactions that incorporated magical principles", Siskind card); puppetry → robots (Lewis); others as carded | — | — | full text (cards) | — | held |
| (c) `nasir2022questioning` | 10.1109/ro-man53752.2022.9900718 | RO-MAN paper | "three conditions where the robot reveals the wizard, lies about the wizard, and does not say anything"; "a significant difference in the participants willingness to follow robots suggestions … there isn't any significant difference in their robot perception" (Consensus abstract) | reveal of hidden operator | yes, 29 adults (exploratory) | abstract | green OA (EPFL Infoscience) | no |
| (c) `kotsios2024only` | 10.1145/3640792.3675738 | AutomotiveUI paper | one group "observed a wizard with a remote control"; "Results … indicate similar results. However, participants' knowledge of the wizard necessitates careful interpretation when system errors are simulated" (Consensus abstract) | operator visible vs hidden | yes (n not in abstract) | abstract | closed | no |
| (c) `song2022costume` | 10.1109/hri53351.2022.9889665 | HRI paper | "showing or not showing the photo of an operator's face … and using or not using voice conversion"; "customers behaved significantly different"; "moderate presence of the operator (costume form) achieved the overall best performance" (Consensus abstract) | operator presence shown at three levels | yes, field study in a supermarket | abstract | closed | no |
| (c) `thomason2013differences` | none found (NAACL 2013 per Consensus) | workshop/conference paper | "examines whether user behavior changes when user belief is held constant and the system's operator is varied"; "user responses are different" (Consensus abstract) | operator varied, belief fixed | yes, post hoc | abstract | not checked | no |
| (c) `elmers2024analysis` | 10.1109/o-cocosda64382.2024.10799979 | conference paper | "significant differences in … speech length, speaking rate, fillers … between operator-controlled and autonomous conditions" (Consensus abstract) | operator vs autonomous | yes, corpus | abstract | green OA (arXiv 2410.03147) | no |
| (c) `porcheron2021pulling` | 10.1145/3432942 | PACM HCI paper | "the 'technical work' … is completed by human operators yet presented to study participants as if computed by a machine"; "the performative, collaborative, and methodological nature of their work" (Crossref abstract) | Wizard of Oz as staged performance | ethnomethodological, no manipulation | abstract | green OA (Nottingham) | no |
| (c) held | `korywestlund2016transparency` | — | as carded (F35) | — | — | held | — | held |
| (d) `zhou2024beyond` | 10.1145/3640794.3665560 | CUI paper | "simulating human-like typing behaviors, including patterns such as hesitation and self-editing"; users preferred "the agent that incorporates both behaviors, suggesting an improvement in perceived naturalness and trustworthiness" (Consensus abstract) | typing performance → LLM agent display | yes, "preliminary user experiment" | abstract | green OA (arXiv 2510.08912) | no |
| (d) `cox2026watching` | 10.48550/arxiv.2601.16720 [Consensus DOI; not checked in Crossref] | preprint | "3 x 2 mixed design experiment" on chatbots that show "visible thinking" (Consensus abstract) | display of process → chatbot | yes | abstract | arXiv | no |
| (d) held | `zhou2025thoughtful`, `park2024effect`, `xiao2025streaming`, `zhu2026just`, `tan2026impact`, `wu2026ainimation` | — | display speed, text movement and token pacing of LLM output, tested (cards); `wu2026ainimation` animates "the move from a prompt" to the response (card) | — | yes (most) | full text (cards) | — | held |

Lead's unread candidates, settled: Weir 2026, Kotsios 2024 and Zhou & Hu (CUI 2024; the arXiv copy is 2025) are in the
table. Dima 2010 is reverse direction (§3). van Breemen 2004 and 2006 (10.1109/iros.2004.1389845,
10.1109/iros.2006.282225), Cho et al. 2024 "Olfactory Puppetry" (10.1145/3643834.3660733, hybrid OA) and Luria et al.
2019 "Re-Embodiment and Co-Embodiment" (10.1145/3322276.3322340, bronze OA): Crossref records today, title only; none
names stop motion in its title.

On (d): no record I reached treats token-by-token output as frame-by-frame production or as stop motion. The held F23
cards and Zhou & Hu treat it as display timing or typing performance. The only "frame" framing I found is a
practitioner blog post on batching tokens to animation frames (web query #37), which is engineering advice, not a
paper.

## 5. Works to card if capacity allows (run at 45 of 50)

| rank | key | why (one line) |
|---|---|---|
| 1 | `madill2025playing` | The only record that may break q11 for robots; the card must settle whether stop motion is in the method. Closed → browser list (Bentley proxy). |
| 2 | `nasir2022questioning` | The nearest measured test for q8: revealing the wizard changed compliance but not robot perception. Green OA. |
| 3 | `song2022costume` | A field test where showing the operator at three levels changed customer behaviour; bears on q8 and the "show the making" side of q2. Closed. |
| 4 | `bonanni2009stop` | Stop motion already used as an interaction-design method (tangible UIs); the gap sentence has to be scoped past it. 2 pp.; closed. |
| 5 | `kotsios2024only` | Second measured test of wizard visibility, with a null on most measures; pairs with Nasir. Closed. |

Reserve: `zhou2024beyond` (d; green OA), `weir2026puppet` (q10, hybrid OA), `fallman2011sketching` (q11 scope),
`samet2026embodied` (reverse direction, review), `vermeulen2017objection` (q10, object theatre), `thomason2013differences`.

## 6. Wording the evidence will bear for the gap sentence

1. "I found no work that applies the craft of stop-motion animators to the design of conversational agents, chatbots
   or interfaces to large language models, in Crossref, arXiv, Consensus and a web search on 5 December 2026 (47
   queries); OpenAlex and Semantic Scholar refused requests that day."
2. If Madill et al. (2025) is read and does not use stop motion: "Stop motion has served interaction design as a
   prototyping method (Bonanni & Ishii, 2009), and robots have been proposed as tools for making stop-motion films
   (Al-Badry & Sandoval, 2019), but I found no work that carries the animator's craft the other way, into the design
   of AI agents or robots [sources, date]."
3. If Madill et al. (2025) does use stop motion: "Stop-motion technique has been used to prototype robot movement
   (Madill et al., 2025) and tangible interfaces (Bonanni & Ishii, 2009); I found no work that applies it to
   conversational agents or language-model interfaces [sources, date]."

Each sentence needs the lead's hand-check of the cited records before it enters a draft.
