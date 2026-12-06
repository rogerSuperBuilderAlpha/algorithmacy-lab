# Evidence map for the course paper (v4)

Written by hand by Claude (Opus 5.5) on 7 December 2026, before any prose of the paper. It maps each claim
the paper will make to the cards that support it, cut against it, or leave it open. Keys are card files in
`../library/cards/` unless marked otherwise. Page and section locators are the cards' own, checked by hand on
the dates in each card's Hand-check section; any locator quoted in the paper is re-checked against the card's
Loci before the sentence is kept.

**How I reviewed the cards.** I read a one-line record (key, run, role, load, read depth, verification) of all
312 cards. I read the "What it argues" section of all 50 cards from runs 8 and 9, the stop-motion and
puppet-theatre runs, and of the 25 earlier cards that the run-8 review or the accepted proposal relies on. I
re-read `../reviews/2026-12-05/REVIEW_RUN8.md` in full, §1 to §7, and the display findings of
`../reviews/2026-12-04/REVIEW_RUN7.md` (F23). Cards from runs 1 to 7 on nudging, recommender systems,
delegation and automation reliance were read only as one-line records: the restart (R34) set aside the
selection and placement rules they served.

**Weights.** *Full* means the card's writer read the whole work and a verifier and I checked it. *Partial*
means a named part was read. *Testimony* is a practitioner's statement in a teaching book, interview or trade
piece (R37). *Abstract* means only the abstract was read; such a card never carries a sentence alone.
*Preprint* means not yet peer reviewed.

## C0. An AI reply is staged, and the staging matters (Introduction)

| Claim | Supports | Cuts against or limits | Weight |
|---|---|---|---|
| A chatbot is an animated character, in Silvio's sense: qualities projected outward into a figure that many hands move | `stark2024animation` (§3.1, "the final uncompensated animator"); `jones2026animating` | `silvio2010animation` is abstract only; the projection/introjection contrast reaches the paper only through Stark | full, conceptual; no study |
| Order and content selection change what people choose | `epstein2015search`; `hur2026converting`; `sun2026when` (run 7) | Hur: no order effect when people watched someone else search | full |
| Display timing and form mostly do not change understanding at normal reading rates | `kang1989reading`; `rayner2016so`; `zhou2025thoughtful`; `zhu2026just`; `zacks2009segmentation` | — | full; R28 answers it as a limitation |
| Display effects appear when the rate outruns the reader, or when pauses or look-back are removed | `masson1983conceptual` (a pause after each sentence helped, F(1,30) = 5.42); `rayner2016so`; `schotter2014dont` (trailing mask); `harvey2018reading` | pace and visibility confounded in Harvey | full |
| One system, not the reader, sets the pace of a stream | `xiao2025streaming` (the user "(Unaware of Change)") | the authors assume, untested, that pace above reading speed does not matter | full |
| The same words, shown at once instead of unfolding, lost blind votes | `chen2026worth` (−25.8 points, SE 4.4, 1,005 decisive votes, Table 3, p. 9) | preprint; outcome is a preference vote, not understanding (§4.4, p. 10) | full, preprint |
| Chatbot text in motion changes eye movements | `park2024effect` | body in Korean; the card's renderings are the card writer's | full |

## C1. Three conditions of the AI exchange (Theoretical foundations)

| Claim | Supports | Limits | Weight |
|---|---|---|---|
| Algorithmacy: navigating opaque, co-optive, irreducibly triadic environments | Roger's wording, ruling R24 (`../library/triage/DECISIONS.md`) | — | the author's definition |
| Co-optive: on platforms actors are co-opted, against command, contract and collaboration | Stark and Vanden Broeck (2024, p. 1), card `../../lima_pdw/literature/cards/starkvandenbroeck2024.md`, PDF held | conceptual essay | full (sibling library) |
| Opaque: the black box is a feature of chatbot design that leaves room for projection | `maeda2024when` (§3.1.3) | conceptual, no data | full |
| Opaque: a robot's controls are hidden where a puppet's are in view | `clark2023social` (§8.2) | target article; no study of its own | full |
| Triadic: character, the people who interact with it, and the authorities behind it | `clark2023social` (§§8, 10) | — | full |
| Triadic: customers told of a human behind a chatbot address "two immediate addressees" | `gnewuch2024more` (§3.1, p. 5) | the human was announced, not shown | full |
| The user does part of the animating, unpaid | `stark2024animation` (§3.1); `maeda2024when` (§3.1.1, co-produced) | no source uses "co-opt" for this; placing it there is my reading (review §5.2) | full; reading flagged |

Opacity in Burrell's sense (2016) is held in sibling libraries at abstract depth only and is not used.

## C2. The craft: stop-motion animation (Theoretical foundations)

| Claim | Supports | Limits | Weight |
|---|---|---|---|
| The animator moves the puppet between frames, where the audience cannot see | `purves2012stop` (pp. 3, 9); `tillis1999art` (pp. 191–192: "all one can see … is the effect of its movement"); `omidvarnia2025dichotomies` (p. 142) | Purves partial; Tillis body without notes | partial, testimony and scholarship |
| The same property, stated for stop motion and extended to animated film | `ivinshulley2008ontology` (¶6, ¶21) | close reading of two films; no viewers | full |
| Stop-action figures are puppets; cel animation is not | `tillis1999art` (pp. 190–192) | Tillis also counts computer figures as "virtual" puppets | partial |
| A shot is one continuous performance with no rewind | `shaw2017stop` (p. 169); `purves2012stop` (pp. 232–233); `sarto2026why` (Knight) | animators now see and replay each frame: `shaw2017stop` (pp. 18, 22); `livingstone2025virtual` (p. 379); `gasek2013frame` | partial; testimony |
| The audience knows the puppet is made and responds anyway | `purves2012stop` (pp. 6, 104); `wilson2018diagrams` (p. 150); `lepot2023understanding` (p. 3); `barker2019intersubjective` (pp. 5–6); `clark2023social` (§6.3); `coghlan2024anthropomorphizing` (pp. 13–17); `sussman1999performing` (p. 92); `ivinshulley2008ontology` (¶2, ¶21); `tillis1996actor` (p. 115) | none rests on a measurement of viewers; Tillis 1992 ("double vision") and Walton 1990 unread | full or partial; argument |
| "Suspension of disbelief" is the practitioners' phrase | `purves2012stop` (p. 4); `pinhanez2017design` (p. 31) | Coleridge's wording is "suspension of disbelief"; R34 wrote "suspend belief" | partial |
| Why stop motion over other animation: the hidden act | `tillis1999art`; `purves2012stop` (p. 9); `ivinshulley2008ontology` (¶6) | against: Knight calls the computer "just another tool" (`pearson2026wildwood`); printed faces read as CGI (`shaw2017stop` p. 6; `torre2021replacing`; `harris2021mixing`); Ivins-Hulley gives the property to animated film generally | mixed; the paper rests the choice on the hidden act and says so |

## C3. Ten strategies in three groups (Analysis and synthesis)

From review §4, each strategy with its sources. Group A makes movement readable (1–6); group B governs what the
audience sees of the making (7–9); group C is the animator's own check (10).

| # | Strategy | Sources | Kind |
|---|---|---|---|
| 1 | Plan the whole film before shooting | `purves2012stop` (pp. 197, 241); `shaw2017stop` (pp. 33, 45); `gasek2013frame` (pp. 18–25); `sarto2026why`; `mitchell2025girl` | testimony |
| 2 | Shoot straight ahead; the shot is one performance | `shaw2017stop` (pp. 30, 169); `purves2012stop` (pp. 196, 243); `sarto2026why` | testimony |
| 3 | Act the character | `purves2012stop` (p. 11); `shaw2017stop` (pp. 1, 159–160) | testimony |
| 4 | Give a gesture time to read; hold | `purves2012stop` (pp. 11, 221); `shaw2017stop` (pp. 160–161) | testimony |
| 5 | Lead with the eyes | Drilling in `shaw2017stop` (p. 209) | testimony, one animator |
| 6 | Leave things out; the viewer fills the gap | `shaw2017stop` (p. 163); `mitchell2025girl` | testimony |
| 7 | Move the puppet where the audience cannot see | `purves2012stop` (pp. 3, 9); `tillis1999art` (p. 191); `omidvarnia2025dichotomies` | testimony and scholarship |
| 8 | Show that the puppet is made | `purves2012stop` (pp. 104, 208); `shaw2017stop` (p. 6); `coyle2026fall`; `mihailova2021armatures` (p. 69); `voci2023paraanimation` (p. 36) | testimony and scholarship |
| 9 | Hide the digital work and show the hand work | `davis2025chris`; `pearson2026wildwood`; `bennett2026behind`; `torre2021replacing` | testimony and scholarship |
| 10 | Judge by eye, frame against frame, and replay | `purves2012stop` (pp. 242–243); `shaw2017stop` (pp. 213–215); `gasek2013frame` (p. 27); `livingstone2025virtual` (p. 379) | testimony and scholarship |

Limits on the set: Purves edited his guests' replies and Shaw quotes Purves, so the two books are not
independent; Knight's four interviews count as one source; `lepot2023understanding` argues that animators
misdescribe their craft (pp. 1, 3, 8), on the evidence of one reported conversation.

## C4. Carrying the strategies to AI (Implications)

| Claim | Supports | Limits | Weight |
|---|---|---|---|
| Craft from drawn animation has been carried to interfaces and robots, little of it tested on users | `bates1994role`; `chang1993animation`; `thomas2001applying` (two experiments); `takayama2011expressing` (273 adults); `ribeiro2012illusion`; `schulz2019animation` (27 studies); `lachman1997animist` | — | full |
| Craft from live puppetry and magic has been carried to robots and chatbots | `pinhanez2017design` (p. 31; no evidence for the trust claim); `lewis2026invisible`; `siskind2024would` (34 raters); `so2026beyond` (Brecht, untested) | — | full |
| Showing the operator: gaze at visible puppeteers about a fifth of the time | `diazbarriga2024in` (20.67%, SD 5%, n = 10, pp. 201–202) | exploratory, a recording, no belief measure | partial |
| An announced robot operator changed no ratings | `nasir2022questioning` (n = 29, Table II) | p-values printed as 0.05 | full |
| A notice of a chatbot's limits did not change rated trust | `metzger2024empowering` (N = 594; 282 failed the check) | no no-notice arm; watched, did not converse | full |
| Disclosures of source: mixed effects | `luo2019frontiers` (purchases cut 79.7%); `gallegos2026labeling` (no change); `rauchfleisch2026toward` (instruction disclosure halved persuasion; preprint); `kaurnagpal2026human`; `schilke2025transparency` | none measures whether people keep the source in mind | full |
| An announced human behind a chatbot changed how customers wrote | `gnewuch2024more` (8,966 customers; 8.75 against 7.12 words a message, Table 2, p. 10) | belief measured once, in a separate online study | full |
| Knowing did not protect one companion-chatbot user | `osler2026hallucinating` (fn. 19, p. 15) | one case, second-hand | full, argument |
| Disclosure has been argued to be inert unless it asks the user to act | `jaidka2026why` (p. 7) | conceptual | full |

## C5. Status (Conclusion)

| Claim | Supports | Weight |
|---|---|---|
| I found no work that applies stop-motion craft to interaction with conversational AI | `../library/GAP_CHECK_8.md` (57 queries, 5 Dec 2026; sources listed there) | search record |
| Stop motion has served as a prototyping method for robot movement | `madill2025playing` (§5.1.2, §7.1.2) | full |
| The strategies, as a set, are untested on users of AI | C4 above | inference from the held studies |

## C6. Research agenda (the accepted proposal)

| Claim | Supports | Weight |
|---|---|---|
| The proposal's question: how users see streamed AI output, and whether boundaries at decision points help | Roger's PHD1750 proposal v2 (outside the repo, `~/Downloads/PHD1750 Paper Proposal v2.pdf`) | the author's |
| Readers who cannot look back understand less | `schotter2014dont` | full |
| Event boundaries regulate attention and memory | `zacks2007event` | full, theory and review |
| Attention is guided by a priority map | `wolfe2021guided` | full, theory |
| Complacency and bias in automation use run through attention | `parasuraman2010complacency` | full, review |
| Source layout changes where chatbot users look | `cho2026how` (23 analysed) | full |
| A pause at sentence ends helps comprehension | `masson1983conceptual`; `rayner2016so` | full |

Not carded and not cited: Rayner, Fischer and Pollatsek (1998), Saenger (1997), Gibson (1979) and O'Regan
(2011), all named in the proposal. Rayner 1998 sits behind a bot check at ScienceDirect (run 6). If the paper
cites any of them, it needs a card first; until then the agenda section names them as the proposal's sources
and does not state their findings.

## Read this session, outside the library

- Vera and Crossan (2004), the model: `../model_search/reads/vera2004theatrical.md`. Not cited in the paper.
- Cornelissen (2004): `../model_search/reads/cornelissen2004what.md`. Its two tests (distant domains; a
  correspondence built on structure, p. 719) shape how the introduction argues for the comparison. Cited once,
  if at all.
