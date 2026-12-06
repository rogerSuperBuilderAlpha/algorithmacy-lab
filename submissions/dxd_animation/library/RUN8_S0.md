# Run 8 (`dxda-lib-2026-12f`), S0: issues, rival answers, held works and the owed list

Lead (Claude Fable 5.2), 2026-12-05. Plan: `~/.claude/plans/purrfect-prancing-torvalds-…md`, approved by Roger
today. The run serves ruling R34 (`triage/DECISIONS.md`): the restart on stop motion. I rebuilt the registry
with `tools/build_registry.py` today (4,866 rows across the lab libraries) and matched each named work against
it by surname and title words.

Rule carried from run 7: a work held **full_text** in another lab library with verbatim loci is a **pointer**;
a work held at metadata, abstract or partial depth, or not held, is a **card or upgrade** here, under the same
key with the earlier card named in `prior_cards`.

## 1. Roger's four answers (5 Dec 2026)

| Point | Answer | Effect on the run |
|---|---|---|
| Size | "45 cards, 1 day" | target 45 counting depth upgrades; ceiling 50; cards not hand-checked by the end stay unindexed |
| Seeds | "Laika (wildwood), The Proud Family, Chris Lavis" | read first in F30 and F31; checked in §4 below |
| Trade sources | yes, labelled as testimony | `type: web`; URL and page date in the card; kept apart from scholarship in every verdict |
| Paywalled copies | Roger allows downloads for the Bentley proxy in Chrome | I save copies to the local folder; until the setting changes, one PDF a site |

## 2. Issues and rival answers, fixed before reading (5 Dec 2026)

I wrote these answers before run 8's searches and reading. Six works were read on 5 Dec before this file
(SEARCH_LOG section H): Grant 2020, Flabat 2022 and Maselli 2018 in full; Stark 2024, Lewis et al. 2026 and
Pinhanez 2017 from their cards. Their findings shaped the rival answers for Q6, Q7 and Q8, so those three rows
are not blind. This file is a dated record, not a registration.

Claim tags for run-8 cards are `q0`–`q12`. "Chain link" says which step a source covers: puppet theatre (PT),
stop motion (SM), or AI.

| Tag | Issue | Answer A | Answer B (rival) | What would settle it |
|---|---|---|---|---|
| q0 | Is AI interaction "animation rather than text"? | Order, pace and display change what readers detect and choose | They change ratings only, or nothing at normal reading rates | Held F23 cards: outcome measures, not ratings |
| q1 | How do stop-motion animators carry a story frame by frame? | A describable set of strategies, attested by more than one animator | Each animator reports idiosyncratic habits; scholars describe something else | Two practitioners agreeing with loci; scholarship set against testimony |
| q2 | What makes an audience accept the puppet? | Hiding the making | Showing it, or both by design | Practitioner and audience sources; any measured effect |
| q3 | Why stop motion and not drawn or computer animation? | A property only stop motion has (real material, the hand's trace, no undo) | None: digital workflows have erased the difference | Laika's hybrid method; comparison sources |
| q4 | Opaque: what can the animator not see or undo? | Blind, one-way work | Assisted since video preview and digital clean-up; only the audience's view is blocked | History of preview tools; practitioner accounts |
| q5 | Co-optive: does anything in stop-motion work evaluate and bind the animator with another party? | Studio, director, client or schedule | Camera and material only; or nothing that fits Stark and Vanden Broeck's term | Production and labour sources read against the term's definition |
| q6 | Triadic: who are the three parties, and where does the animator sit? | The animator is the hidden operator of the triad | The animator navigates a triad run by others; or the relation is dyadic | Puppet-theory sources; a ruling |
| q7 | What state is the audience in? | Suspended disbelief | Double vision; make-believe; depiction; momentary forgetting | Primary sources for each account |
| q8 | Does showing the operator keep the operator in mind? | Yes (Pinhanez 2017) | No: the operator fades (a puppeteer's report in Lewis et al. 2026) | Any measured study of attention to a visible operator |
| q9 | What does belief in an AI character do to people? | Helps | Harms; or depends on holding fiction and fact together | Empirical studies with outcomes |
| q10 | What has already been carried from animation and puppetry to agents and robots? | Much, and some of it tested on users | Much, and little tested | Map of transfers with their evidence |
| q11 | Has anyone applied stop-motion craft to human–AI interaction? | No work found | Prior work exists | The F36 search, logged |
| q12 | Where do audiences of puppets and animation look? | Eye-movement evidence exists and bears on the operator question | None, or none that transfers | Gaze studies |

Reading cannot settle q3, q5, q6 or the choice between belief and double vision (q7, q9). Those rows report the
evidence under each answer and end "needs Roger's ruling".

## 3. Registry matches

"—" means no lab library holds the work. Decision: **card** (new here), **upgrade** (same key, deeper read),
**pointer** (held in full elsewhere).

| Issue | Work | Key held | Library | Depth | Decision |
|---|---|---|---|---|---|
| q1, q2 | Purves 2012, *Stop Motion: Passion, Process and Performance* | — | — | — | card |
| q1, q2 | Purves 2014, *Stop-motion Animation* | `purves2014stopmotion` | ptanim | abstract | upgrade |
| q4, q5 | Gambrell 2011, "In visible hands" | — | — | — | card |
| q2, q3 | Mihailova (ed.) 2021, *Coraline*; Torre's chapter and three others | — | — | — | cards by chapter |
| q1, q4 | Lepot 2023; Maselli 2018 | — | — | — | cards |
| q2, q3 | Hosea 2019; Husbands 2019; MacKinnon 2019; Kirkland 2019 (Ruddell and Ward volume) | — | — | — | cards if fetched |
| q3 | Darlington 2018 | — | — | — | card |
| q6 | Grant 2020; Flabat 2022 | — | — | — | cards |
| q6, q7 | Tillis 1992 | `tillis1992toward` | ptanim | metadata | upgrade |
| q6, q7 | Barker 2019; Hamilton 2015; Gross 2011; Buchan 2013; Lehouillier 2016 | — | — | — | cards if fetched |
| q7 | Coleridge 1817 | `coleridge1817biographia` | ptanim | partial | pointer if ptanim holds the ch. XIV locus; else upgrade |
| q7 | Walton 1990 | `walton1990mimesis` | ptanim | metadata | upgrade |
| q7 | Crafton 2012 | `crafton2012shadow` | ptanim | metadata | upgrade |
| q7 | Tomko 2015 | `tomko2015beyond` | ptanim | abstract | upgrade if fetched |
| q7, q9 | Clark and Fischer 2023 | `clark2023social` | ptanim | abstract | upgrade |
| q8, q12 | Díaz Barriga 2024 | — | — | — | card |
| q9 | Bernini 2025 | `bernini2025ai` | ptanim | abstract | upgrade |
| q9 | Diefenbach and Ullrich 2026; So et al. 2026; Maeda and Quan-Haase 2024; Peter et al. 2025 | — | — | — | cards |
| q9 | Shanahan et al. 2023 | `shanahan2023role` | dxda | full_text | held |
| q9 | Reeves and Nass 1996 | `reeves1996media` | dxdanimator | partial | pointer; card only if a chapter is read |
| q8, q9 | Chalmers and Galani 2004 (seamful design) | `chalmersgalani2004` | designeth | full_text | pointer |
| q5 | D. Stark and Vanden Broeck 2024 | `starkvandenbroeck2024` and two more | lima, research, monograph | full_text | pointer (P49) |
| q10 | Hayes-Roth and van Gent; Sun 2026; Govind 2026 | `hayesroth2006puppetry`, `sun2026between`, `govind2026illusion` | ptanim | abstract, full, abstract | pointer for Sun; upgrade the others if fetched |

Two false matches from the pattern search are left out (a "visible hands" title in the research library; an
uncanny-valley match for Hamilton).

## 4. The seeds

| Seed | Checked today | Still to confirm |
|---|---|---|
| Laika, *Wildwood* | Web search, 5 Dec: Associated Press and Animation World Network pages name Travis Knight as director and 23 Oct 2026 as the release | The pages themselves: a scripted fetch got HTTP 404 (the syndicated AP address) and HTTP 403 (Animation World Network). I read them in the browser at S4 |
| Chris Lavis | Web search, 5 Dec: National Film Board of Canada director page; Animation World Network interview on *The Girl Who Cried Pearls* | The interview page (HTTP 403 to a script; browser at S4) |
| *The Proud Family* | Wikipedia page fetched today (sha256 in the local folder): created by Bruce W. Smith; Jambalaya Studio; development from 1998. **The page does not name the animation technique** | A published source for the technique (asked of the F31 facet writer). Until then it is "apparently drawn animation", and its place in a stop-motion argument is a question for Roger |

## 5. What the library already holds for each issue

Counts are of this library's cards by their earlier claim tags; depth is full text unless marked.

- **q0** (animation, not text): the thirteen F23 cards of run 7, among them `rayner2016so`, `kang1989reading`,
  `masson1983conceptual`, `sun2026when`, `xiao2025streaming`, `zhu2026just`, `berney2016does`,
  `epstein2015search`, `zacks2009segmentation`. Run 7's review found that display timing made no difference
  at normal reading rates in three of them (R28).
- **q6** (triad): `stark2024animation`, `cameron2024social`, `maeda2025anthropomorphism`, `shanahan2023role`;
  `silvio2010animation` (abstract; not licensed, loan owed), `silvio2019puppets` (metadata).
- **q8, q10** (prior transfers): `bates1994role`, `ribeiro2012illusion`, `pinhanez2017design`,
  `lewis2026invisible`, `thomas2001applying`, `takayama2011expressing`, `schulz2019animation`,
  `kurian2025once`, `wu2026ainimation`, `lachman1997animist`, `gonzalez1996does`.
- **q9** (belief in AI characters): `abercrombie2023mirages`, `natale2019if`, `shanahan2023role`,
  `maeda2025anthropomorphism`; `weizenbaum1966eliza`, `epley2007seeing`, `gambino2020building` (abstracts).
- **q1–q5** (stop motion): nothing.

## 6. Owed list and order of work

Fetch first (decisive for a verdict): Purves 2012 and 2014; Gambrell 2011; the *Coraline* chapters; Tillis 1992;
Crafton 2012; Walton 1990; Clark and Fischer 2023; Barker 2019; Díaz Barriga 2024; Darlington 2018; Hamilton
2015; the Knight and Lavis pages.

Card first (wave 1, texts in hand or open): Grant 2020, Flabat 2022, Maselli 2018, Lepot 2023, Diefenbach and
Ullrich 2026, So et al. 2026, Maeda and Quan-Haase 2024, Peter et al. 2025, and whatever else S4 lands before
the writers start.

Search first: F36 (the gap search), because q11 decides how the paper may describe its own contribution.
