# Triage, run 7, part G: F29 (novelty check)

> **[Drafted by Claude (Opus 5.5 subagent), 2026-12-04; run `dxda-lib-2026-12e`, stage S3 triage, facet F29 only.]**
> This note documents the F29 gap search, places the two owed anchors (González & Kasper 1997; Lachman 1997), and
> rules on each novelty or precedent sentence in `../PAPER_v3.md` and `../COURSE_v3.md`. It holds no card prose and no
> manuscript prose. Every work below came back today as a record: a line of `search/F29.jsonl`, a row of `SEARCH_LOG.md`
> (F29 API table; "Run 7, Consensus legs F27–F29"), a held card in `cards/`, or a lookup I ran today (Crossref, OpenAlex,
> Unpaywall, Semantic Scholar, the arXiv API, three Consensus searches, one web search, one fetch of Lachman's thesis).
> Nothing is from memory. Works that Consensus surfaced are listed only after their DOI came back from Crossref today.
> "Abstract" means I read the abstract in the named record and nothing else; "title only" means no record carried an
> abstract. Quoted words are the record's or the text's, with the locator beside them. Every for/against reading of a
> work I have not read in full is mine and **unconfirmed**. I read one full text today: Lachman (1997). I checked each
> proposed key and DOI against `~/iit-playground/dxd_animation_local/registry.tsv` and `cards/`; none is in either.

Run `dxda-lib-2026-12e` · date 2026-12-04 · stage S3 triage · drafted by Claude.

**Counts.**
- `search/F29.jsonl`: 244 lines (Crossref 138, arXiv 66, Semantic Scholar 40; no OpenAlex lines) from the seven
  **Queries:** bullets of `FACETS_7_B.md`, F29. Four lines carry `in_registry` (`gomez2024how` twice, `wu2026ainimation`,
  `chang1993animation`). One more is held but not flagged: the Semantic Scholar record "PRINCIPLES OF FUNCTIONAL ANIMATION
  IN INTERFACE DESIGN" (no DOI) matches the title of `avilamunoz2023principles` (full_text) [unverified as the same item:
  the record has no year or venue]. By title, about 35 of the 244 are on topic. The rest are noise: LLM decision-making for
  driving and medicine, Disney film-studies chapters, and character-animation graphics.
- Consensus: the lead's S2 query (n = 20) and my three queries today (the three strings `FACETS_7_B.md` planned, page_size
  50 each, 150 records; I read all 150 titles and the abstracts of the 13 nearest).
- Lookups today: 23 Crossref DOI records, 1 OpenAlex work record (then HTTP 429), 4 Unpaywall records, 3 Semantic Scholar
  records, 1 arXiv record, 1 web search, 1 thesis PDF (56 pp.) read in full.
- Ranked: **3** new cards (the F29 ceiling). Reserve: 6. Lachman 1997 was approved under F26 and does not use an F29 slot.

**Failures.**
- OpenAlex answered HTTP 429 on all seven F29 queries in S2 and on my single-work request for Lachman (W2229141576) today
  ("Insufficient budget … resets at midnight UTC"). Semantic Scholar answered 429 on five of seven S2 queries.
- Scholar Gateway: one query today ("Which studies select animation techniques for user interfaces according to the
  decision-making needs or competencies of the user…") returned `ACCESS_DENIED: Access denied`. Leg not run.
- The two arXiv field strings in `FACETS_7_B.md` (`abs:"animation" AND abs:"large language model" AND abs:"decision"`;
  `abs:"animation principles" AND abs:"interface"`) are not in `SEARCH_LOG.md`. Not run today.
- ACM DL web-search leg and OpenCitations chase: not run today. The run-3 gap check ran both on 3 Dec (below).
- MIT DSpace (hdl 1721.1/61831) answered "Web Firewall · 429" again today; not bypassed. The thesis came from the MIT Media
  Lab Interactive Cinema group's own page instead (see Lachman, below). ProQuest not searched.
- The thesis PDF's text layer encodes most fonts with every character shifted by 29 code points ("5LFKDUG" for "Richard").
  I decoded it in the scratchpad; `quote_check.py` will fail on the raw layer. Apostrophes and quotation marks decode to
  "·", "´", "µ"; I give them as ' and " in the quotations below. One or two lines at the PDF p. 42/43 boundary were not
  displayed in my read; nothing I cite is near them.
- I did not run `tools/fetch.py`; the brief allows this note only. Today's records and the thesis sit in
  `/private/tmp/claude-501/s/308960743813/scratchpad/f29/` (thesis: `lach/richMS.pdf`, decoded text `lach/lach_dec.txt`).

## What the papers claim, and where

Novelty and precedent sentences, verbatim, with line numbers as of today.

**PAPER_v3.md**
- P1, line 19 (Abstract): "From algorithmacy … the paper derives decision experience design and takes three competencies
  and uses them to select techniques from the animator's craft". A contribution statement; it claims no priority.
- P2, line 25 (Relevance): "This paper offers algorithmacy as a candidate account for bringing the animator's craft into
  decision interfaces."
- P3, line 97 (§4): "Gonzalez (1996) supplies the one test against decisions: transitions changing "only one element in
  each display frame" produced more accurate decisions than abrupt ones, *F*(1, 78) = 5.84, *p* < .05 (pp. 29, 32); her
  tasks had one correct answer and one user." (The same finding supports P0 at lines 85 and 140.)
- P4, line 113 (§5.2, perception): "The move restates guidance already given to designers, and the model adds its placement
  in time and the counterpart. Amershi et al. (2019) ask systems to explain why they acted, and the disclosure of paid
  placement has its own literature, which Eisend et al. (2020) meta-analyzed across 61 papers."
- P5, line 115 (§5.2, action): "Two precedents built parts of this for one user. … The model adds the counterpart and the
  split between private keys and shared notes."
- P6, line 117 (§5.2, cognition): "Amershi et al. (2019) state the design principles as guidelines … (G14) and … (G18)
  (p. 3). The model orders them, bounding first, and places the notice in time."
- P7, line 133 (§5.2, after Table 1): "Each part of the model has a precedent. Pinhanez (2017) …, Zhang and Davis (2026) …,
  Kurian (2025) …, and Cavez et al. (2026) …. What the model adds is a selection made through the competencies of a person
  who decides with a counterpart, a placement rule over manner, and the timing of change relative to decisions."
- P8, line 205 (§8): "Among the works I searched, the nearest predecessors select animation techniques by a viewer's task
  and its perceptual capacity limits (Jiang et al., 2026) or by what a receiver missed (Cavez et al., 2026), or carry
  animation methods into chatbot design without such an account (Pinhanez, 2017); I found none that selects techniques by
  the competencies a person needs to decide through an interested intermediary that binds a counterpart. [Note 11]"
- Line 224, Note 11: "OWED: Lachman (1997) must be read before the novelty sentence stands."
- Line 59 ("What algorithmacy adds is an account of what the structure asks of the person") is a triad claim, not an
  animation claim; F29 does not test it.

**COURSE_v3.md**
- C1, line 91: "Algorithmacy is offered here as that account: it says what a viewer who must also decide needs from the
  frames."
- C2, lines 63 and 85: "Gonzalez (1996) found that transitions changing "only one element in each display frame" produced
  more accurate decisions than abrupt ones" (63); "the transition between frames changed decision accuracy (Gonzalez,
  1996)" (85). No "one test" wording here.
- C3, line 172 (Conclusion): "Among the works I searched, the nearest predecessors select animation by what a receiver
  missed (Cavez et al., 2026) or carry animation methods into chatbot design (Pinhanez, 2017); I found none that selects
  techniques by the competencies a person needs to decide through an interested intermediary. [Note 12]"
- Line 192, Note 12: the same OWED note for Lachman.
- Line 57 ("What algorithmacy adds is the competency the structure asks of the person"): triad claim; not tested here.

COURSE_v3 carries no Amershi or Eisend precedent sentence (grep today).

## Gap search record

### Sources, dates and queries

| # | source | date | who | queries (exact) | n | note |
|---|---|---|---|---|---|---|
| 1 | Crossref via `tools/search.py` | 2026-12-04 | S2 | the seven F29 Queries: `animation principles large language model interface decision making`; `selecting animation techniques by user decision needs`; `Disney principles of animation conversational agent interface`; `animated transitions AI generated response user verification`; `animation design guidelines human-AI interaction`; `functional animation taxonomy user interface`; `character animation mapped to computer interface` | 20 each (140 logged; 138 lines after dedupe) | `SEARCH_LOG.md` lines 1629–1660 |
| 2 | arXiv via `search.py` | 2026-12-04 | S2 | same seven | 10 each (70 logged; 66 lines) | same |
| 3 | Semantic Scholar via `search.py` | 2026-12-04 | S2 | same seven | 20 on queries 1 and 6; 429 on five | same |
| 4 | OpenAlex via `search.py` | 2026-12-04 | S2 | same seven | 0 (429 on all) | rerun queued for 00:15 GMT 5 Dec (DECISIONS, F23 entry) |
| 5 | Consensus | 2026-12-04 | lead | `selecting animation techniques or principles for user interface design based on the user's decision-making needs` | 20 | `SEARCH_LOG.md` line 1417 |
| 6 | Consensus | 2026-12-04 | me | `applying animation principles to large language model or chatbot interfaces to support user decisions` | 50 | not yet in `SEARCH_LOG.md` |
| 7 | Consensus | 2026-12-04 | me | `animation techniques chosen according to what users need to decide` | 50 | not yet logged |
| 8 | Consensus | 2026-12-04 | me | `principles of traditional animation applied to human-AI interaction design` | 50 | not yet logged |
| 9 | Scholar Gateway | 2026-12-04 | me | see Failures | 0 (ACCESS_DENIED) | not yet logged |
| 10 | Thesis leg: MIT DSpace; MIT Media Lab IC page | 2026-12-04 | me | hdl 1721.1/61831; web search `Lachman 1997 "Animist interface" experiments in mapping character animation to computer interface MIT thesis abstract` | DSpace 429; IC page 200; PDF 200 (56 pp.) | CORE copy (core.ac.uk/download/4426334.pdf) answered 403 |
| 11 | Run-3 gap check G3 (the documented prior search) | 2026-12-03 | S9 | Consensus 28 queries (`GAP_CHECK_3.md`, Verdicts; the log has 30 consensus rows), arXiv 29 queries, Crossref 12 keyword queries plus venue sweeps (CHI, PACM HCI, DIS, IUI, HFES, UIST, CUI, FAccT) and 23 journal-scoped queries over 11 journals, OpenCitations on 13 priors (incl. González 1996, 61 citing; González & Kasper 1997, 19 citing; Novick 2011, 7), 9 web searches | see `SEARCH_LOG.md` lines 1176–1330 | OpenAlex and Semantic Scholar 429; DBLP bot check |

Today's legs add one thing the 3 Dec search lacked: the full reading of Lachman (1997). Four of the thirteen known priors
did not come back from any topic query on 3 Dec (`GAP_CHECK_3.md`, instrument check), so the instrument can miss work of
this kind. Today, rows 5–8 returned the held priors Wu & Masson, L. Stark, Jones, Kurian, Jiang, Novick, Thomas & Calder,
Lasseter, Ávila-Muñoz 2021 and González 1996, and González & Kasper 1997; they did not return Lachman, Cavez, Pinhanez or
Zhang & Davis.

### Hits near the papers' contribution

The contribution, in the papers' terms (P7, P8, C3): animation techniques selected (a) from the animator's craft, (b) by
the competencies a person needs to decide, (c) through an interested intermediary that binds a counterpart, with (d) a
placement rule over manner and (e) change timed relative to decisions. A hit is close if it does (a)+(b); none does.

**Read in full today**

| work | does | does not do | bears on |
|---|---|---|---|
| Lachman, R. W. (1997). *Animist interface: Experiments in mapping character animation to computer interface* [Master's thesis, MIT]. hdl 1721.1/61831 [R: OpenAlex W2229141576 per FACETS_7_B; MIT IC page today] | Maps character animation and film craft (camera, lighting, mise-en-scène) onto software-agent interfaces: "This thesis explores new techniques of embodying information: using computer interfaces which draw upon what we already know about the language of cinema and the reactions of characters" (PDF p. 5). Draws on Thomas & Johnston (PDF pp. 14, 32: "A character's animation should not be designed to convey what the user already knows"). Selects presence by message importance: "we want to be able to scale presence to match importance" (PDF p. 27); "The simplest, most readable character should be chosen for the task at hand" (PDF p. 28). In the Maitre-D sketch a recommender's output drives the character: "The strength of Maitre-D's highest recommendation … is used to create behaviours in the client-side character" (PDF p. 36). Proposes a counterpart: "a two-party agent-interaction: a user-agent, with a model of the tastes and current interests of its user, negotiates with the site-based agent" (PDF p. 36), with the user-agent choosing fields "depending on both how much it wanted to reveal about its user" (PDF p. 36). Wants the user "made more aware of what the agent is doing on their behalf" (PDF p. 25). Cites González 1996 for the craft: "smooth animations allow users to make more accurate judgements about what's happening than instantaneous transitions" (PDF p. 45). Argues against humanoid characters: lightweight characters "may represent intelligence and functionality more accurately than overly human-like representations" (PDF p. 52). Names the open problem: "Cinematic language is familiar to us, but that familiarity is based on someone else making the decisions. How an animist system can find a working balance between user-control and system-control is still unknown" (PDF p. 51). | No decision is designed for or measured: the person's decision appears only in "requiring the user to decide to examine system performance" (PDF p. 41). Selection runs from message priority or system state to technique, not from what the person must be able to do. No user study: "they are not sufficiently polished to warrant regular use" and a study is only proposed (PDF p. 50). The counterpart is a design proposal; the animation shows recommendation strength, not whose interest placed an item, and the site agent's interests are not adverse in the text. The character still carries emotion: the system lets "the emotional impact of a message to be more closely tailored to its dramatic meaning" (PDF p. 48), so it is not a rule over manner. | P7, P8, C3 (nearest predecessor on the agent side; it is older and closer than Pinhanez); P4, P5 (a counterpart and a reveal choice existed in 1997 as a proposal); P3 (an earlier writer already joined animator craft to González's decision result for an agent interface) |

Locators are PDF pages; the printed page numbers are not in the text layer, and the table of contents' numbers do not
map to PDF pages by one constant offset (my check: "Dealing with Overload «5" is on PDF p. 4; "Personified Software
Agents«10" on PDF p. 8). The PDF has no abstract page; the abstract is on the IC page: the problem area is "how can we use
character-based interfaces to make agent communication more efficient, meaningful, and enjoyable?" (ic.media.mit.edu,
richlachMS page, read today).

**Abstract or record only (new today)**

| work | read | does | does not do | bears on |
|---|---|---|---|---|
| González, C., & Kasper, G. M. (1997). Animation in user interfaces designed for decision support systems: The effects of image abstraction, transition, and interactivity on decision quality. *Decision Sciences, 28*(4), 793–823. 10.1111/j.1540-5915.1997.tb01332.x [R: Crossref] | abstract (Crossref; same in OpenAlex) | "proposes a framework to investigate the efficacy of animation in these interfaces"; "principal properties affecting the efficacy of animation in user interfaces designed for DSS are identified"; a lab experiment with two tasks. Results: parallel navigation raised decision quality in both tasks; for one task "decision quality did not vary by transition effect"; for the other it "was significantly greater for subjects that used gradual as compared to abrupt transition". | Selects animation *properties* by their effect on decision quality, not the animator's techniques by a decider's competencies; no intermediary, no counterpart, no AI. | P3, C2 (**cuts against**: the journal report splits the transition effect by task and finds it in one of two); P7, P8, C3 (nearest predecessor on the decision side) |
| Henz Luehrmann, M. A., & Byrkett, D. L. (1989). A pilot study of the impact of animation on decision-making. *SIMULATION, 53*(4) [issue per DOI suffix, unverified]. 10.1177/003754978905300403 [R: Crossref] | abstract (Consensus record) | Animated vs non-animated simulation model as a decision aid; "decision quality, decision speed, task performance, problem comprehension, and viewer preference". | Pilot; no selection of technique; no craft. | P3 (**against "the one test"**: an earlier test of animation against decision quality) |
| Lanini-Maggi, S., Fabrikant, S. I., Imbert, J.-P., et al. (2016). How do display design and user characteristics matter in animations? *Cartographica, 51*(1). 10.3138/cart.51.1.3176 [R: Crossref, year 2016; Consensus dates it 2015-12-16; authors beyond the first three not checked] | abstract (Consensus) | "visuospatial decision-making with animated displays showing aircraft movements"; differences "across animation design types and domain expertise levels based on viewers' visuospatial skill differences"; aims at "animation display design guidelines … for decision-making with and about moving objects". | Perceptual detection, not choice; no selection rule; no craft. | P3 (another test of animation design against a decision-type task, moderated by user skill); P7 (user skill moderates which design works) |
| Jaiswal (2026). A decision-aligned framework for selecting and governing data visualisation techniques in managerial analytics [Preprint]. Cambridge Open Engage. 10.33774/coe-2026-ql8hr [R: Crossref, posted 2026-11-28; given name not in record] | abstract (Crossref) | "the choice of chart … is still often made by habit … rather than by the decision it is meant to support"; DAVS framework "for selecting and governing visualisation techniques"; "a technique is effective only when it fits the decision context, the analytical task"; "testable propositions". | Visualisation, not animation; no animator's craft; manager as decider, no AI intermediary or counterpart. | P7, P8, C3 (**the selection move by decision, outside animation**: a reviewer can raise it against any wording that drops "animation craft") |
| Dessart, C.-E., Genaro Motti, V., & Vanderdonckt, J. (2011). Showing user interface adaptivity by animated transitions [proceedings not checked]. 10.1145/1996461.1996501 [R: Crossref] | title only (Crossref, Semantic Scholar elide the abstract) | By title, animates a change in the interface's own behaviour (adaptation). | Unknown beyond the title. | P6, P7 "timing of change relative to decisions" (a predecessor for showing a change of rule by animation) [unconfirmed] |
| Maehigashi, A., & Yamada, S. (2025). Interaction design for AI interfaces and robots incorporating motion. *AHFE International*. 10.54941/ahfe1006245 [R: Crossref] | abstract (Consensus) | Categorises "the affective impact of different types of motion" and tests "interactions with AI and robots that incorporate different types of motion". | Affect, not decisions; no selection by competency; no craft named. | P7 placement rule (motion spent on affect in AI interfaces) |
| Guo, P., Dong, Z., Zhang, A.-D., Li, Y., & Xu, H.-Y. (2026). How do older and younger users understand functions in digital interfaces? *IJHCI*. 10.1080/10447318.2025.2605190 [R: Crossref] | abstract (Semantic Scholar, truncated) | 40 "age-inclusive" image-schematic metaphors for functional animation; "older users with lower digital literacy primarily rely on" shared metaphors. | Selects animation metaphors by user characteristics, not decision competencies; no AI. | P7 (receiver-based selection of animation, a sixth owner of the loose move) |
| Fukuchi, Y., et al. (2024). User decision guidance with selective explanation presentation from explainable-AI. arXiv:2402.18016 [R: arXiv abstract; author list not checked] | abstract (arXiv) | X-Selector selects which explanations to show so as to "guide users to an AI-suggested decision". | No animation. | Contrast for P4 and the placement rule: a selection rule that serves the system's suggestion rather than the person [my reading] |
| Almaral Martínez et al. (2023), IVSP, 10.1145/3591156.3591180 [R] | abstract (Consensus) | Animation "is incorporated ad-hoc … without any a priori guarantee of usefulness". | No selection rule; no decision. | States the gap from the UI side |
| So, Cheng & Krishna Murthy (2026), CHI EA, 10.1145/3772363.3798591 [R] | abstract (Consensus) | "repositioning anthropomorphism as a design variable" for LLM interfaces. | No animation craft, no decision. | Placement rule's neighbour (character as a variable) |
| Marenko & van Allen (2016), *Digital Creativity*, 10.1080/14626268.2016.1145127 [R] | abstract (Consensus) | "animistic design as an uncertainty-driven strategy" for interaction. | No decision; no selection. | Name neighbour of Lachman's "animist"; not a predecessor of the selection |
| Xing et al. (2026), *Design and Artificial Intelligence*, 10.1016/j.daai.2026.100086 [R] | abstract (Consensus) | Review of mobile motion design "from foundational animation principles to contemporary AI-augmented practices". | No selection by decider. | Background only |

**Held cards that bear on the claims (pointers).** `gonzalez1996does` (its m7 bullet already calls the AUID framework "an
earlier model that selects animation features by their effect on decision performance", card line 37); `jiang2026design`
(task → capacity limit → technique); `cavez2026tellimation`; `novick2011communicative` (function × animation-type matrix);
`kurian2025once`; `pinhanez2017design`; `zhang2026narrative`; `wu2026ainimation`; `may2003using` (film-cutting craft
selected through a model of the viewer, card line 106); `harrison2011kineticons`; `schulz2019animation` (none of 27 HRI
studies selects by decision competence, card line 34); `avilamunoz2023principles` (nine principles, no selection by
decider); `chevalier2016animations`; `amershi2019guidelines` and `eisend2020meta` (the P4/P6 precedents, outside F29's
search); `jones2026animating` (c9 near-miss, card line 36). Pointer-only by D4: `avilamunoz2021communicative`.

**Seen and set aside today (titles or abstracts):** Wu & Masson 2026 (held); Weisz et al. 2024, design principles for
generative AI (no animation); Kasner & Dušek 2026, AnimatedLLM (animation to teach how LLMs work); Zhang et al. 2025, LLMs
in text-animation editing (authoring tool); Tseng et al. 2024, Keyframer (authoring tool); Ayyappan & Nirmala 2026 (AI in
animation production); Ribeiro & Paiva 2014, 2020 (robot animation); Aysolmaz & Reijers 2021 (animation for process-model
comprehension, moderated by expertise; no decision selection); Chalbi 2018 thesis (animation roles and staging in
visualisation); Thompson et al. 2020, Shi et al. 2021 (animated data graphics design spaces); Jenkinson 2017 (craft
knowledge in scientific animation); Merz et al. 2016, Huhtala et al. 2010, Dessart et al. 2012 (transition UX; titles
only); Zhou et al. 2025 (human-like typing), Maslych et al. 2025 (response delays) (arXiv titles). None selects animation by
a decider's competencies.

### Verdicts on the novelty sentences

From records read today and held cards. Narrower forms are in plain words for the lead, not manuscript prose.

| sentence | verdict | why (records today) | narrower form |
|---|---|---|---|
| P1 (PAPER 19) | survives | Claims a derivation, not priority. | — |
| P2 (PAPER 25), C1 (COURSE 91) | survives | Lachman brings animator and film craft into agent interfaces but gives no account of what a decider needs; González & Kasper give a framework of animation properties judged by decision quality but no craft. "Candidate account" holds. | — |
| P3 (PAPER 97) "the one test against decisions" | **dies as worded** | Luehrmann & Byrkett (1989) measured decision quality with and without animation (abstract); Lanini-Maggi et al. (2016) tested animation designs on visuospatial decision tasks (abstract); González & Kasper (1997) is a second report with a different breakdown (abstract). | González (1996) is an early test, not the only one; there are at least two others on record (1989, 2016), and the 1997 journal report finds the transition effect in one task of two. |
| C2 (COURSE 63, 85); PAPER 85, 140 (P0 support) | survives, with a flag | The 1996 sentence is accurate to the 1996 paper (card, loci 9, 12). But González & Kasper (1997) report that for one task "decision quality did not vary by transition effect" (abstract). Whether the 1997 data are the 1996 data is **[unverified]**: both have two tasks and the same three factors (card; abstract). | If the data are the same, "transitions changed decision accuracy" should say "in one of two tasks". This is a possible wrong-fact flag for Roger, not a fix. |
| P4 (PAPER 113) "the model adds its placement in time and the counterpart" | **narrows** | Lachman (1997) already pairs an animated agent with a counterpart in design: a user-agent that "negotiates with the site-based agent" (PDF p. 36), and wants the user aware of "what the agent is doing on their behalf" (PDF p. 25). His animation shows recommendation strength, not whose interest placed an item. | The counterpart is not new as a setting for an animated agent; what is new is a label, staged per determination, that says which party's instruction or interest produced it. |
| P5 (PAPER 115) "The model adds the counterpart and the split between private keys and shared notes" | **narrows** | Lachman's user-agent chooses what to send "depending on both how much it wanted to reveal about its user" (PDF p. 36). That is a reveal choice made by the agent, in a proposal, with no animation of it. | The split of what a buyer's agent reveals to a seller appears in Lachman (1997) as the agent's choice; the model's addition is that the person sets it, as keys, and sees which keys travel. |
| P6 (PAPER 117) "places the notice in time" | survives [unconfirmed] | No record read today times a change notice relative to the person's decisions. Dessart et al. (2011) animate interface adaptation (title only). | — (re-check if Dessart is carded) |
| P7 (PAPER 133) precedent list and "What the model adds …" | **narrows** (list); the three additions survive | The list omits the two oldest predecessors: Lachman (1997) carries animator and film craft into agent interfaces and selects presence by importance (PDF pp. 27–28); González & Kasper (1997) and González (1996) select animation properties by decision quality. Lachman also argues against human-like characters (PDF p. 52), an ancestor of the placement rule; he still animates emotion (PDF p. 48), so "over manner" stays the model's. | Each part has a precedent, and the oldest are Lachman (agent interfaces, 1997) and González (decision support, 1996–97). What stays new: selection through the decider's competencies, a rule that keeps animation off the manner, and change timed between decisions. |
| P8 (PAPER 205) "nearest predecessors … I found none that …" | **survives in its final clause; the predecessor list narrows** | No record read today selects techniques by the competencies a person needs to decide through an interested intermediary that binds a counterpart. But Lachman (1997) is nearer than Pinhanez on the agent side (an animated agent fronting a recommender, with a counterpart proposed), and González & Kasper (1997) is nearer than Jiang on the decision side (a framework judged by decision quality). Jaiswal (2026) selects visualisation techniques by the decision they support (abstract). | Name Lachman (agent side) and González/González & Kasper (decision side) among the nearest; keep "animation techniques" and "competencies" in the clause, because Jaiswal owns "techniques selected by the decision" for charts. |
| C3 (COURSE 172) | **survives in its final clause; the list narrows more** | As P8; the COURSE clause lacks "binds a counterpart", so it is broader, and its list lacks Jiang. Lachman's user-agent is an intermediary in a loose sense, but he selects by message importance, not by competency. | As P8, and add Jiang (as PAPER does). |
| Notes 11 (PAPER 224), 12 (COURSE 192) | can be discharged when the Lachman card is indexed | Lachman is now read. | — |

### Note for the lead: the sentence the papers may safely use

Not manuscript prose. The form the evidence supports today:

"I found no work that selects animation techniques, from the animator's or the filmmaker's craft, by the competencies a
person needs to decide through an AI intermediary that serves another party, in Consensus (32 queries, 3–4 Dec 2026),
arXiv (29 queries 3 Dec; 7 on 4 Dec), Crossref (12 keyword queries, eight venue sweeps and 23 journal-scoped queries
3 Dec; 7 queries 4 Dec), Semantic Scholar (2 queries answered, 4 Dec), OpenCitations (works citing 13 nearest priors,
3 Dec), 9 web searches (3 Dec) and a full reading of Lachman (1997). OpenAlex and Scholar Gateway did not answer."

The narrow form must keep all three terms (animation craft; decision competencies; an intermediary that serves another
party). Dropping the first is refuted by Jaiswal (2026) for charts and by Zachary (1986) for decision support
(`GAP_CHECK_3.md`); dropping the second by Lachman (1997), Jiang (2026), Cavez (2026), Novick (2011) and Guo (2026);
dropping the third leaves González & Kasper (1997) as the nearest prior on decisions.

## Ranked: new cards (F29 slots: 3)

| rank | proposed key | full citation, as the record gives it | DOI / id | claim | what the record says | for / against (unconfirmed) | OA and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `gonzalez1997animation` | González, C., & Kasper, G. M. (1997). Animation in user interfaces designed for decision support systems: The effects of image abstraction, transition, and interactivity on decision quality. *Decision Sciences, 28*(4), 793–823. | 10.1111/j.1540-5915.1997.tb01332.x [R: Crossref] | m7, c9; P3, P0, C2 | Abstract above; 43 citations (OpenAlex), 21 (Crossref). | **Against P3 and qualifies P0** (transition effect in one task of two); nearest decision-side predecessor for P7, P8, C3. Must settle whether its data are the 1996 data. | Closed (Unpaywall; OpenAlex). Wiley through the Bentley proxy in Roger's browser → **browser list**. | card |
| 2 | `jaiswal2026decision` | Jaiswal, [given name not in record]. (2026). *A decision-aligned framework for selecting and governing data visualisation techniques in managerial analytics* [Preprint]. Cambridge Open Engage. | 10.33774/coe-2026-ql8hr [R: Crossref] | m7; P8, C3 | Abstract above. | **Narrows the loose form** of m7 on the "decision" term: technique chosen by the decision it supports, with propositions. Not animation, not AI. A preprint. | Green OA, CC BY-NC-ND, via SSRN 10.2139/ssrn.7741098 (Unpaywall). | card |
| 3 | `dessart2011showing` | Dessart, C.-E., Genaro Motti, V., & Vanderdonckt, J. (2011). Showing user interface adaptivity by animated transitions. [Proceedings title not yet taken from the record; Crossref date 2011-06-13]. ACM. | 10.1145/1996461.1996501 [R: Crossref] | P6, P7 ("timing of change") | Title only. | Possibly the nearest predecessor for showing a change of the system's own rule by animation; unknown whether it times the change relative to the user's tasks. | Green OA, hdl 2078/118205 (Unpaywall; repository not identified). | card |

Key notes: library pattern (surname + year + first content word). Dessart's proceedings title is not in the Crossref
fields I printed; the writer must take it from the record.

## Reserve (card only if a slot frees)

| rank | key | citation (record) | DOI | why | OA |
|---|---|---|---|---|---|
| R1 | `henzluehrmann1989pilot` | Henz Luehrmann & Byrkett (1989), *SIMULATION* | 10.1177/003754978905300403 | Second test of animation against decision quality; kills "the one test" | not checked |
| R2 | `maggi2016how` | Lanini-Maggi et al. (2016), *Cartographica* 51(1) [Crossref lists the first author's family name as "Maggi"] | 10.3138/cart.51.1.3176 | Third test; user skill moderates design | not checked |
| R3 | `maehigashi2025interaction` | Maehigashi & Yamada (2025), AHFE | 10.54941/ahfe1006245 | Motion in AI interfaces spent on affect | closed |
| R4 | `guo2026how` | Guo et al. (2026), *IJHCI* | 10.1080/10447318.2025.2605190 | Animation selected by user characteristics | closed |
| R5 | `fukuchi2024user` | Fukuchi et al. (2024), arXiv | arXiv:2402.18016 | A selection rule that steers the user toward the AI's suggestion | arXiv |
| R6 | `almaralmartinez2023understanding` | Almaral Martínez et al. (2023), IVSP | 10.1145/3591156.3591180 | States the ad-hoc gap | not checked |

If the lead prefers that P3's death rest on a read text rather than an abstract, R1 should displace rank 3.

## Lachman 1997: what the F26 card must hold

Approved under F26 (DECISIONS, F26 entry). A copy now exists outside DSpace:
- URL: https://ic.media.mit.edu/Publications/Thesis/richlachMS/PDF/richMS.pdf, linked from the MIT Media Lab Interactive
  Cinema group's thesis page (https://ic.media.mit.edu/icSite/icpublications/Thesis/richlachMS.html, "Get the entire thesis
  in PDF form (484 KB)"). Fetched today: HTTP 200, 495,070 bytes, 56 pages, PDF 1.2, created 19 Aug 1997 (Acrobat
  Distiller 3.0), sha256 `0a43e880572b48a96be276291d2b1d660065a736300a86e124139a4e1e9f1ecc`.
- Title page (PDF p. 1): Richard W. Lachman; Master of Science in Media Arts and Sciences, MIT, September 1997; supervisor
  Glorianna Davenport; readers Pattie Maes and Bruce M. Blumberg (PDF p. 2).
- Whether this file is identical to the DSpace deposit is **[unverified]**: a web-search summary today said DSpace lists
  bibliographic references on leaves 55–58; this PDF's bibliography is on PDF pp. 53–56, and it has no abstract page.
- Companion paper: "Experiments in Mapping Character Animation to Computational State", IJCAI '97 Workshop on Animated
  Interface Agents, Nagoya (the thesis's own bibliography, PDF p. 54). Not fetched.
- The card should quote from the decoded layer and check each quotation on the page image, because the raw text layer is
  shifted (Failures).

## Open items for the lead

1. **P3 and C2 (Roger's call).** "The one test against decisions" fails on two records (1989, 2016) at abstract depth,
   and González & Kasper (1997) may report the 1996 data by task, with a null transition effect in one task. Until rank 1
   is read, the safe statement is that González (1996) pooled the two tasks.
2. **Predecessor lists (P7, P8, C3).** Lachman (1997) and González & Kasper (1997) are the oldest and nearest predecessors
   on the agent and decision sides; neither paper names them. Wording is Roger's; the [NEEDS] sits with him.
3. **P4 and P5.** The counterpart and the reveal choice appear in Lachman's 1997 design proposal. The model's additions
   survive only as the label of whose interest and the person-set keys.
4. **Lachman copy.** Move the PDF into `pdfs/lachman1997animist/` through `fetch.py` (URL above) so provenance and hash are
   logged; drop it from `BROWSER_LIST.md` and update `POINTERS.md`. Not done by me.
5. **SEARCH_LOG.** My three Consensus queries (rows 6–8), the Scholar Gateway denial (row 9) and the thesis leg (row 10)
   are not logged. The lead logs them at S10; I wrote nothing there.
6. **Unrun legs.** The two arXiv field strings and the OpenAlex leg (rerun queued 00:15 GMT 5 Dec). Their hits are a
   supplement; any hit that does (a)+(b) reopens P8 and C3.
7. **Tally.** F28 left 3 slots for F29 (DECISIONS, F28 entry); this note proposes 3, which closes the ceiling at 50.
8. **Git.** Nothing committed. D2 (commit locally per stage, never push) is the lead's to apply.
9. **Not done.** No card written; González & Kasper, Dessart and Jaiswal not read beyond records; Lachman's IJCAI paper not
   fetched; Bentley access not checked.

## Addendum, OpenAlex leg (lead, 2026-12-05 00:50 GMT)

The rerun queued for after the quota reset ran all seven F29 queries against OpenAlex: 167 new hits appended to `search/F29.jsonl` (the other sources re-ran too; 1,336 new hits across F23–F29). I read all 167 titles. Already held: stark2024animation, kurian2025once, lewis2026invisible, schulz2019animation, lachman1997animist (the OpenAlex record of the thesis). I read the OpenAlex abstracts of the five nearest unheld records (fetched 2026-12-05):

| Record | What it does | Bearing on the novelty verdicts |
|---|---|---|
| Ávila Muñoz, Clemente Mediavilla & Pérez-Luque 2021, 10.12840/issn.2255-4165.030; and their 2024 expert validation, 10.18848/2325-1581/cgp/v18i02/1-21 | A taxonomy of "functional animation" in interfaces, built from Jakobson's communication functions and the mobile platforms' design guidelines; aims to prevent "gratuitous and unwarranted use of animation" (2024 abstract) | A further precedent for choosing interface animation by its function, which PAPER l. 133's list could name. No decision competencies, no intermediary: the final clause survives |
| Ploetzner, Berney & Bétrancourt 2020, 10.1111/jcal.12476 | A review of 194 studies; re-analyses one meta-analysis with a moderator for whether "the features of the displayed changes were relevant to learning" (abstract) | This is the re-analysis the `berney2016does` card marked [unverified]; it supports the selection rule (animate what must be seen to change). No bearing on novelty |
| Aysolmaz & Reijers 2021, 10.1016/j.im.2021.103478 | Adaptive animation improved process-model comprehension, moderated by modelling expertise (U-shape) (abstract) | Expertise moderates animation's benefit; no selection by decision competencies. No bearing on novelty |
| Duman 2017, 10.17760/d20253675 | Thesis on helping users make security decisions against deceptive banners and email (abstract) | Not animation. None |

Verdicts unchanged. The OpenAlex leg is now run; the final clause of PAPER l. 205 survives it. All four records are pointers (ceiling reached); none carded.
