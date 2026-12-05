# RUN_REPORT — library run `dxda-lib-2026-11` (S10)

> [Built by Claude, 2026-11-05.] What ran, the counts, and what waits on Roger at Checkpoint D.

## What ran

| Stage | Model | Output | Result |
|---|---|---|---|
| S0 setup | Haiku + main | `tools/`, `CITED_WORKS.md` | 44 cited works de-duplicated against 14 lab libraries (4,525 registry rows, outside the repo) |
| S1 facets | Fable | `FACETS.md` | F1–F10 + G; Checkpoint A approved |
| S2 search | Haiku + main | `search/`, `SEARCH_LOG.md` | 3,125 hits; 6 Consensus searches |
| S3 triage | Opus; Fable for decisions | `triage/` | 60 new + 17 upgrades approved; Checkpoint B rulings recorded |
| S4 fetch | Haiku + main | `FETCH_LOG.tsv`, `BROWSER_LIST.md`, `HELD_COPIES.tsv` | 26 PDFs held plus text-only copies; 55 rows for Roger's browser |
| S5–S6 cards | Workflow: Sonnet/Opus writers, Opus verifiers | `cards/` | 77 cards, 24/24 agents, writer ≠ verifier on every card; 40 verified, 37 corrected, 0 pending |
| S7 hand-check | Fable ×5 | `HAND_CHECK.md` | 78/78 (incl. wu2026ainimation, added 2026-11-06): 75 index, 3 index after fix, 0 hold |
| S8 index | scripts + Haiku | `INDEX.md`, `TRACKER.tsv`, `references.bib`, `REFERENCES_APA.md`, `DOI_CHECK.md`, `QUOTE_CHECK.md` (+ `_NOTES`), `POINTERS.md` | schema 0 malformed; DOIs 68/68 ok; quotations 0 unsupported after hand trace; 107 pointers, 0 missing paths, 30 pointer-weak |
| S9 critic + gap | Opus | `CRITIC.md`, `GAP_CHECK.md` | c9 open but narrowed; 5 new candidate works |

Plan checks: `build_index.py --check` exits 0; DOI title mismatches 0; quote misses all traced
(`QUOTE_CHECK_NOTES.md`); hand-check rows = live cards (77); 0 `pending`; every POINTERS path
exists; `SOURCE.md` unchanged; no PDF, text layer or registry in the tree.

## Read depth

| read_depth | cards |
|---|---|
| full_text | 24 |
| partial | 6 |
| abstract | 25 |
| metadata | 23 |

**26 load-bearing cards have no full or partial text.** Those that matter most to the argument:
`silvio2019puppets`, `silvio2010animation` (Silvio reached only through Stark);
`thomas1981illusion`, `lasseter1987principles` (the animator's methods, §5);
`wertheimer1912experimentelle`, `anderson1993myth`, `hoerl2015seeing`, `steinman2000phi` (the §4.2
perception claim and its contest); `ananny2018seeing` (§3.2); `norman1986cognitive`,
`bettman1998constructive` (§2); `chiou2023trusting` (ruling 4). The full list is in `CRITIC.md`;
the browser routes are in `BROWSER_LIST.md`, with S9's top-10 ranking in `CRITIC.md`.

`hoerl2015seeing`: the Warwick accepted version is now held locally; the card needs a re-write,
verify and hand-check to move to full text. No browser needed.

## For Roger (Checkpoint D)

1. **c1 has no source for a *moving* goal.** Every full or partial c1 card keeps the goal fixed
   (Saracay, Wadi, Subramonyam, Weinmann, Jachimowicz); Chen 2026 is abstract only. Decide whether
   the moving goal is your contribution, stated as such, or needs a source.
2. **c9: open but narrowed.** Stark 2024, Maeda & L. Stark 2025 and Jones 2026 already read LLM
   interfaces as animation. None turns that into a design method for the user's decision. Wu & Masson
   2026, "AInimation" (arXiv, 10.48550/arxiv.2607.18507), comes nearest. **[Updated 2026-11-06]:**
   now carded from the full text (`wu2026ainimation`). It animates prompt-to-response transitions as
   UI technique (n = 16; review tasks). It has no "decision", no animation theory and no character
   reading. It also gives the lab's only datum that a crafted, slower display beats an instant one,
   which bears on c8. Draft §6 wording, marked as Claude's, is in `GAP_CHECK.md`.
3. **Ruling 4 (HF triads):** Stanton 2006 has task-role agents and no interested third party.
   Cameron 2024's Deployer has interests, but they are not modelled, and the model is proposed and
   untested. Chiou 2023 is unread beyond the abstract, which names no third party. O'Neill 2022 is a
   pointer. The §3.2 wording is yours.
4. **Where the cards cut against the outline** (quoted in `CRITIC.md`):
   - Stark's animators are many, not one.
   - Stark's opacity is hidden labour, not missing frames.
   - His answer is regulation, not craft.
   - Shi treats authorship as diffuse.
   - Tan reads deliberate pacing as possible deception.
5. **Course coverage:** Action (§4.3) is the thinnest heading, followed by Cognition (§3.1). Nothing
   supports "biological" or "emotional".
6. **Your text, flagged and not changed** (`CHECK.md`, S10 section):
   - Stark's "structuring trope" is on p. 1664.
   - The ELIZA effect is defined at p. 1665.
   - Silvio: 2010 or 2019 for the definition?
   - "proves" → "shows".
   - "58 datasets from 55 studies".
   - Chevalier does not carry the animator's methods.
   - Gnewuch 2022 is cited by its file name.
7. **Untagged fits the hand-check offered:**
   - `abercrombie2023mirages` c6
   - `natale2019if` c3/c5
   - `ruddell2008from` c6
   
   **c1 scope rulings** for `saracay2026beyond` and `subramonyam2024bridging`.
8. **Records the title page must settle:**
   - Allison Alexy: editor or second author of Silvio 2019?
   - Ngai and Sheridan: author names are in no record.
   - Wertheimer 2012: translator credit.
   - Thomas & Johnston: edition and year.
   - Schwan: umlaut.
   - Clark & Fischer: 2022 or 2023?
9. **New candidates, not carded:** Kurian 2025 (10.1016/j.ijcci.2025.100788);
   Chen & He 2025 (10.1080/10447318.2025.2527847); Clark & Fischer (BBS). Maeda & Buening 2026 does
   not pre-empt c9.
10. **Pointer overlap:** POINTERS lists six works that also have cards here (Thomas & Johnston,
    Wertheimer 1912, Anderson & Anderson, Johnson 2012, Jachimowicz 2019, Ananny & Crawford). These
    are the approved upgrades, outside the ceiling (Checkpoint A).
11. **Open from S1:** Albantakis is the IIT 4.0 paper; the Huq 2026 title does not match its record.
12. **Pull request:** draft PR #878, branch `research/dxd-animation-library`, into `contrib`. Your
    approval is needed before it leaves draft.

---

# RUN_REPORT — run 2 (`dxda-lib-2026-11b`, 2026-11-11)

> [Written by Claude (Opus 5.5, lead), 2026-11-11.] The model-paper pass (`../SOURCE.md`, Pass 3;
> rulings in `triage/DECISIONS.md`, "Run 2").

## What ran

| Stage | Who | Output | Result |
|---|---|---|---|
| S0–S1 | lead | facets F11–F13, G2; claims m1–m7 (`tools/build_index.py`, `README.md`) | — |
| S4 fetch | lead, through the author's Chrome session and arXiv/SciTePress | `~/iit-playground/dxd_animation_local/pdfs/` | 7 ACM papers, 2 arXiv papers, 1 SciTePress paper held; the three craft books need a loan (not obtained) |
| S5 cards | lead (Lasseter, Chang & Ungar, Thomas & Calder, Pinhanez, Zhang & Davis, Leveson, Vaithilingam); three writer subagents (Ribeiro & Paiva, Takayama, Schulz, Gonzalez, Kurian, Lewis, Hoerl, May) | `cards/` | 15 cards new or rewritten |
| S6 verify | three verifier subagents, batches A–C, none a writer | Verification sections | 6 verified, 9 corrected |
| S7 hand-check | lead | Hand-check sections | 15/15 index |
| S8 index | tools | `INDEX.md`, `TRACKER.tsv`, `references.bib`, `REFERENCES_APA.md` | 88 cards, 0 malformed, 0 stale; DOIs 14/14 ok; quotations 0 unsupported (`QUOTE_CHECK_NOTES.md`) |
| S9 gap | subagent | `GAP_CHECK_2.md` | gap holds only narrowed (Pinhanez 2017; Zhang & Davis 2026; Kurian 2025); three search legs failed |

Every agent ran on Opus 5.5 after the author's switch from Fable 5.2 (DECISIONS, "Run 2").

## Read depth of the run-2 cards

Full text: Lasseter 1987, Chang & Ungar 1993, Thomas & Calder 2001, Gonzalez 1996, Ribeiro & Paiva 2012,
Takayama et al. 2011, Schulz et al. 2019, Kurian 2025 (arXiv submitted version), Lewis et al. 2026,
Hoerl 2015 (Early View version of record), May et al. 2003, Pinhanez 2017. Partial: Zhang & Davis 2026.
Abstract: Leveson 2000, Vaithilingam et al. 2025.

## What changed the model

1. **Takayama et al. 2011**: a robot's forethought raised viewers' sureness and the robot's appeal but
   not correct readings. Row 3's cue must announce the rule, not show the character deliberating; P5
   has its strongest datum.
2. **Lasseter 1987**: eleven principles, not twelve; the timing chart as an instruction to the
   in-betweener; the overshooting machine in-betweener and the keys that lock it; "The change must come
   before, or after, the move" (p. 42).
3. **Pinhanez 2017** and **Zhang & Davis 2026** already do parts of rows 2 and 3 (anticipation before a
   binding charge; keyframes with LLM in-betweens). The novelty claim is narrowed to the selection by
   decision competencies in a triadic setting.
4. **Thomas & Calder 2001** do not show liking dissociated from performance (verifier); cited for "no
   measured performance gain" only.
5. **"Intent specification"** is used by Leveson 2000 and Vaithilingam et al. 2025; the paper contrasts
   them.

## For Roger

- Decisions D-a to D-m (`../MODEL.md`, §8).
- The three craft books (Thomas & Johnston; Williams; Whitaker & Halas) need an Internet Archive loan
  or a library copy; until then Thomas & Johnston is cited only as quoted.
- Rerun the failed gap-check legs (Scholar Gateway, OpenAlex, Semantic Scholar) before submission.
- Uncarded leads: Dragan, Lee & Srinivasa 2013 and Szafir, Mutlu & Fong 2014 (legible robot motion,
  via Schulz); So et al. 2026; Hau 2026; Govind Reddy 2026 (sibling library, abstract).

## Run 2, second day (2026-11-12)

[Written by Claude (Opus 5.5, lead).]

- **Gap check rerun** (`GAP_CHECK_2.md`, rerun section): OpenAlex ran (eight searches; citation snowballs
  on L. Stark 2024, Pinhanez 2017, Lasseter 1987, Takayama 2011); no new close hit; verdict unchanged.
  Scholar Gateway (access denied) and Semantic Scholar (HTTP 429) failed again.
- **Four cards**: `szafir2014communication` (full), `dragan2014analysis` (full), `dragan2013legibility`
  (abstract; full text paywalled on the ACM page), `zhang2026narrative` (upgraded to full). Writer:
  subagent; S6 verifier batch D: 4 corrected; S7 hand-check by the lead: 4 index. Index rebuilt (91 cards,
  0 malformed, 0 stale); DOIs 3/3 ok; quotations 41 found, 1 found-nospace.
- **What changed the model:** no read study shows an anticipatory cue raising prediction accuracy
  (Szafir 2014; Takayama 2011), so row 3's cue takes anticipation's function, not its form, and P4 has
  no support yet. Dragan 2014's "confidently wrong" is a property of their model, not a measured result.
  Zhang & Davis claim keyframing as new only within AI-assisted writing, and their generated material
  can rewrite the writer's keys.
- **Draft checks closed:** Hoerl p. 690, Dragicevic p. 2017, Takayama p. 74, Pinhanez pp. 31 and 34
  (inferred from Crossref ranges and PDF page counts); Burrell and D. Stark references completed.
  **Still open:** Kurian's version-of-record pages (ScienceDirect showed a CAPTCHA to the automated
  browser); the TIES reference-style name (its link names none); the two failed search legs.

---

# RUN_REPORT — run 3 (`dxda-lib-2026-12`), interim at the pause (2026-12-02)

> [Written by Claude (Opus 5.5, lead), 2026-12-02.] Paused by ruling R13 (Fable limit until 9 Dec, 2 pm).

## Done

| Stage | Who | Result |
|---|---|---|
| S0 setup | lead | registry 4,695 rows (adds `ptanim` and this worktree's cards); facets F14–F21, G3; claims p1–p7 |
| S1–S2 facets, search | 3 Fable agents | `FACETS_3_A/B/C.md`, `triage/RUN3_A/B/C.md`, `search/F14–F21,G3.jsonl`; Scholar Gateway ACCESS_DENIED on every call; OpenAlex and Semantic Scholar 429s (reruns owed) |
| S3 triage | lead | 65 approved (`triage/DECISIONS.md`, "Run 3, S3") |
| S4 fetch | tool + Fable Chrome fetcher | 52 of 65 full texts held; 13 paywalled → `BROWSER_LIST.md`, "Run 3" |
| S5 cards, batch 1 | Fable W1–W4 | 31 cards, all full text (cheng2026sycophantic re-fetched: the first copy was a different paper) |
| S6 verify, batch 1 | Fable V-W1–V-W4, none a writer | 30 corrected, 1 verified |
| S7 hand-check, batch 1 | lead | 31/31 index (load-bearing quotations and statistics re-found in the sources) |

## Open at the pause

- **Batch-2 cards, written but unverified (6):** frank2019frame, century2022norman, joubertlaurencin2014andre,
  tschang2010outsourcing (writer B2); balebako2015impact, riggs2016development (writer B3; Riggs's
  locators were being corrected when it stopped: re-check them).
- **Batch-2 cards not written (15):** B1: beaudouinlafon2021generative, hook2012strong, stanton2002developing,
  gentner1983structure, dewinter2024ergonomics, poornikoo2023model, bartosiak2026toward. B2:
  vonhippel2016identifying, hermann2026uncertainty, manzini2024should. B3: wang2023watch, eisend2020meta,
  kramer2025tricking, kulms2019more, cheng2026sycophantic.
- **Then:** S6 verify batch 2 → S7 → S8 index (dates in batch-2 cards say 2026-12-03 for work done on
  2 Dec local; fix at S8) → S9 `CRITIC_3.md`, `GAP_CHECK_3.md` → S10 thesis brief → drafting on Fable.
- **Roger's browser (done 3 Dec):** 12 of the 13 fetched through Bentley (see `BROWSER_LIST.md`, "Run 3");
  they need cards in the resumed S5. Ostinelli 2024 is not held (interlibrary loan). Search reruns owed (OpenAlex F20 q3–10
  and 14 legs; Semantic Scholar).

## What batch 1 already changes (from the hand-checked cards)

c1 (moving goal) has no measured support; PAPER.md §4.4 "never on an interface" is wrong (May & Gamble);
row 1/P2 holds only for disclosing what the operator instructed, not for naming a seat; P3, P4 and P6
are untested; P5's first half holds (character craft never raised accuracy) but its confidence and
competence clauses are weak and decision craft is untested; the gap claim holds only with "to decide"
and "binding intermediary" (Tellimation, cavez2026tellimation).

## Run 3 resumed (2026-12-03)

Fable answered a probe at 08:00 ET on 3 Dec, so the R13 pause ended early and the run went on.

| Stage | Who | Result |
|---|---|---|
| S4 fetch (browser) | lead in Roger's Chrome, Bentley Library | 12 of 13 paywalled works held (`BROWSER_LIST.md`, run 3); ostinelli2024unintended not held by Bentley |
| S2 reruns | lead, `tools/search.py` | 6 arXiv legs rerun (24 new hits; 1 carded: ai2026llmadbench); OpenAlex (budget) and Semantic Scholar (429) still owed; Scholar Gateway ACCESS_DENIED again |
| S5 cards, batch 2 | Fable W5–W9 | 28 cards (15 owed from batch 2 + 12 fetched through Bentley + ai2026llmadbench) |
| S6 verify | Fable V-B, V-W5–V-W9, none a writer | 34 cards (28 + 6 written before the pause), all `corrected` |
| S7 hand-check | lead | 34/34 index; cheng2026sycophantic after a fix (cites the arXiv preprint read, not the unread *Science* version) |
| S8 index | tools | 156 cards, 0 malformed, 0 stale; `check_dois.py` 144/144 ok (12 without DOI); `quote_check.py` 200 not-found, all traced, 0 unsupported (`QUOTE_CHECK_NOTES.md`, run 3) |
| S9 critic, gap | Fable | `CRITIC_3.md` (0 supported as stated, 10 narrowed, 8 weak, 5 untested; 24 fact problems in PAPER.md); `GAP_CHECK_3.md` (c9 and m7 hold in narrow form; 4 works to card) |
| S10 thesis brief | lead | below, "S10 — thesis brief" |

Run 3 total: 65 new cards, all full text: 64 of the 65 approved at S3 (ostinelli2024unintended is not held, so not
carded) plus ai2026llmadbench, added from the 3 Dec arXiv rerun. Two are not the version of record:
parmar2022designing (PMC author manuscript) and bates1989design (author's HTML copy, section locators only).

## S10 — thesis brief (lead, 2026-12-03)

This is the brief for drafting PAPER_v2.md and COURSE_v2.md. It proposes; Roger decides. Every change is tied to
hand-checked cards. The verdicts come from `CRITIC_3.md` (§1, checked against the cards at S9) and the novelty
wording from `GAP_CHECK_3.md`. Nothing here is manuscript prose.

### What run 3 found, in four sentences

The setting is better supported than before: an intermediary that acts for a person can serve a third party, and
people often cannot tell (c3). The model's own parts are not: no card has a counterpart bound together with the
person, none sets decision craft against character craft, and none has designers as participants, so P1, P3, P6
and P7 are untested and P2, P4 and P5 are weak. The craft half has two repaired sources (McLaren, printed January
1957; the May programme, tested in five interface experiments). The novelty claims hold only in their narrow form.

### 1. Central claim

- **Now (abstract, §1, §5.1):** agent interfaces are opaque, co-optive and triadic; three competencies name the
  person's work; the competencies select animator techniques; the techniques go on the decision, not the
  character.
- **Proposed:** keep the claim's shape and change its status. State it as a model for selecting and placing
  techniques, offered as propositions at Poornikoo's prediction levels 1–2 (`poornikoo2023model`, Table 1, p. 428;
  the card's application), with the evidence named as dyadic and indirect. Drop "must" from c8 (no card supports
  it; `maeda2025anthropomorphism`, p. 1670, ends in guardrails against animation).
- **Why it survives:** m5's split between ratings and outcomes is supported in narrowed form across a dozen
  cards (`fernandes2026explaining`, `mizrak2026social`, `yazan2026decision`, `kulms2019more`,
  `parmar2022designing`, `kramer2025tricking`); that split is the paper's best evidence for "animate the decision,
  not the character".

### 2. The setting (§1–§2; c1–c3)

- **c1, the moving goal.** Replace "breaks conversion-era design" with: goals are often unformed at the start
  and firm up during a choice; once formed they tend to hold. Sources: `lee2006shopping` (unformed at the door;
  "largely adhere" once set), `kim2026discoverllm` (4 of 75 genuine reversals), `bates1989design` (the 1989
  precedent: a design model built on a static need misfits evolving queries; section locators only),
  `klein2007flexecution` (argument). The raincoat-to-umbrella example should be framed as goal formation, not
  reversal.
- **Flag (F):** L31 "Designer and buyer both knew the end goal before the interaction started" — `lee2006shopping`
  shows unformed goals and their co-option predate agents.
- **Flag (F):** L33 cites Weinmann et al. for a site "engineered to push raincoat conversions"; the IS nudging
  literature sets sales recommenders and dark patterns apart from nudging (`bartosiak2026toward`, §2.3.1, p. 7).
- **c3.** Keep, narrowed: the cards' triads are user–assistant–developer (`manzini2024should`) or customer–proxy–
  seller (`pattabhiramaiah2026agentic`), never person–intermediary–bound counterpart. Say the paper's triad is its
  own construction. `farmer2026artificial` (p. 388) shows people infer a seller agent's interest unprompted, which
  qualifies L92 ("interests the other two cannot see").

### 3. The animation frame (§3–§4; c4–c8)

- **c4:** keep as an argued frame from one lineage (L. Stark 2024; Maeda & L. Stark 2025; Jones 2026); Silvio is
  unread. L51 "demonstrates" → "argues".
- **c5:** keep the maker's definition, drop "literal missing frames" (L57): nothing is missing between the frames
  a viewer sees (`frank2019frame`, p. 93, locus 16). Cite McLaren as printed in January 1957 (via
  `joubertlaurencin2014andre`, n. 12), quote it exactly, and attribute the third sentence.
- **c6:** keep "the user also animates" (argued); drop "the viewer locks in … supply continuity" (L58), which
  `hoerl2015seeing` denies and L122 already concedes.
- **c7:** "many hands" behind a character, not a triad (`frank2019frame`, loci 12, 15).
- **§4.4 / m4:** keep the warrant without "only". The May programme did test its principle on interfaces
  (`may2014collocating`, `gamble2016transitions`: helped on intermediate steps of a map task, no clear advantage in
  a list database), so L168 "never on an interface" is wrong. Theory is one of three warrants for transfer
  (`hook2012strong`, locus 9); a grounding account should be established theory (`beaudouinlafon2021generative`),
  which the paper's account is not yet. Do not say earlier borrowers had no account of the receiver
  (`mckendree1991film` had an informal one).

### 4. The two rules (§5.1)

- **Selection rule:** keep. Add that a technique chosen by a rule must still be read: in `cavez2026tellimation`
  adults decoded selected animations 49.6% of the time against 20% chance (locus 11).
- **Placement rule:** keep. Fix L176 ("the robot studies show what such techniques do in an interface: they raise
  appeal and confidence"): the robot studies did not test squash and stretch, appeal or exaggeration
  (`schulz2019animation`, Table 4), and a robot is not an interface. The confidence result rests on
  `takayama2011expressing` alone, and the technique there was anticipation, which row 3 keeps.
- **Add, for P5 and the placement rule:** sycophancy is a character disposition that acts through the evidence
  shown (`cheng2026sycophantic`, preprint; `batista2026rational`). The two-way split needs a place for it.

### 5. The three rows (§5.2–§5.4)

| Row | Keep | Change | Cards |
|---|---|---|---|
| 1 opaque → idempotent interpretation → staging and labelled seats | staging one determination at a time | the label should disclose what the operator instructed or whose interest placed the item, not merely name the seat; a bare seat label did nothing and a false one was believed | `rauchfleisch2026toward` (d = 0.25, against a null for "this is AI"), `gallegos2026labeling`, `eisend2020meta`, `manzini2024should` (the labeller is the interested party: outside audit) |
| 2 co-optive → intent specification → key poses and provisional in-betweens | "a few" commitments | allow commitments to be set after a first provisional output; structure raised felt control, not quality | `feng2026cocoa`, `kazemitabaar2024improving` (null), `wu2022ai` (untested preference), `yang2026what` (models only), `klein2007flexecution` |
| 3 triadic → intuitive governance tracking → anticipation and change between moves | an explicit cue before the change | the cue must show what changed on a case where old and new differ; it has a cost (it was the least liked display while it helped); "intuitive" has no source (F13 holds no card) | `bowden2021detecting`, `riggs2016development`, `solomon2025assessing`, `perry2022impact` (null), `vallieres2016supporting` |

### 6. Propositions P1–P7

| | Now | Verdict (CRITIC_3) | Proposal |
|---|---|---|---|
| P1 Selection | rule-chosen techniques beat principles applied wholesale, at equal liking | untested | keep; define the wholesale arm; measure liking instead of holding it equal; add a legibility check |
| P2 Staged seats | labelled staging stabilises attribution, beats explanation | weak | split: (a) disclosure of the operator's instruction (supported in narrowed form); (b) stability across regenerations (untested; add a two-replies-at-once arm after `lee2024one`); (c) against explanation; add a false-label arm and a decision outcome |
| P3 Key poses | fixed commitments raise quality and the counterpart's tracing of intent | untested | split: (a) decision quality (one untested preference result, one null); (b) the counterpart can trace intent (no card; the paper's own half, make it its own proposition); add a fail condition for reduced scrutiny (`ma2026zoro`) |
| P4 Anticipated change | cued, between-decision change detected and calibrated | weak | split: (a) explicit acknowledged cue vs silent (partial support, two nulls for weak cues); (b) between vs inside a decision (no card); (c) calibration (no card); delete L235 "P4 has none yet" |
| P5 Dissociation | character craft raises liking and confidence, not quality; decision craft the reverse | weak | split: (a) manner raises ratings and reliance without better discrimination between right and wrong advice (supported in narrowed form); drop or mark the confidence clause (`fernandes2026explaining`, p = .129); (b) decision craft raises quality (untested); delete "P5 has the most support" and "new" (`hermann2026uncertainty`, locus 6) |
| P6 Boundary | gains larger when a counterpart is bound | untested | keep, say it has no evidence, and consider testing it first, since P2–P4 are otherwise dyadic; two cards hint the gain may not be larger (`farmer2026artificial`, `wadi2026whom`) |
| P7 Designers | competencies beat a principles list for designers | untested | drop as a numbered proposition, or give it an outcome that does not presume P1–P4; `may2014collocating` reports designers did not adopt the published account |

### 7. Novelty sentences

- **c9:** "I found no work that frames an LLM or agent interface as animation and draws from that frame a design
  method for the user's decisions, in Consensus, arXiv, Crossref, OpenCitations and web search, on 3 December
  2026." OpenAlex and Semantic Scholar did not answer; say so in the methods note, not in the sentence.
- **m7:** holds only as "selects professional animation techniques through the competencies a person needs to
  decide through an opaque, binding, adaptive intermediary". The looser forms are false: selecting animation by
  what the viewer must do (`cavez2026tellimation`; Jiang et al. 2026), by its function (Novick et al. 2011), or
  decision-support techniques by the decision maker's needs (Zachary 1986). Cite these as the predecessors of the
  selection move.

### 8. Wrong facts to flag in v2 (never fix silently)

`CRITIC_3.md` §3 lists 24, each with the correct value and its card. The six that matter most: the McLaren date
and wording (L57, L345); "never on an interface" (L168); Szafir "found the same" with no confidence measure (L156);
Bhat cited for accuracy and confidence it did not measure (L162); "the robot studies show … in an interface"
(L176); Thomas & Johnston 1981 with no record behind the year, subtitle or publisher (L365). The AI-use
declaration (L268) says every citation, quotation and number was checked against a source; rows 1–5 of §3 show
that was not so, and v2's declaration should say what was checked.

### 9. Owed before drafting

- Cards for jiang2026design, novick2011communicative, zachary1986cognitively, garciagarcia2018seeing (S5–S7).
- Interlibrary loan or author copies: ostinelli2024unintended; the *Science* version of cheng2026sycophantic;
  the *Online Review* pages for bates1989design quotations; Thomas & Johnston; Silvio 2010 and 2019.
- Search legs: OpenAlex (budget resets about 19:00 ET), Semantic Scholar, Scholar Gateway (denied).

### 10. For Roger only [NEEDS]

- Whether the paper keeps seven propositions or splits P2–P5 as above (about eleven), within 10,000 words.
- Whether P7 stays.
- Whether the raincoat-to-umbrella example stays as the opening case once c1 is reworded to goal formation.
- Whether row 3 keeps the word "intuitive", which no card supports.

### Owed cards done (S5–S8, 2026-12-03, afternoon)

The four cards owed in §9 are written (Fable), verified by a different Fable agent (all four "corrected"), hand-checked
by the lead and indexed. Library: 160 cards; run 3: 69 of its 70-card ceiling. Checks: `build_index.py --check`
0 malformed, 0 stale; `check_dois.py` 148/148 ok; `quote_check.py` 58 not-found, all traced (QUOTE_CHECK_NOTES.md).

What they change in the brief:
- **m7 (§7).** All three are predecessors of the selection move, each in a looser form: Zachary (1986), need selects
  decision-support technique; Novick et al. (2011), communicative function selects a kind of visual change; Jiang et al.
  (2026), perceptual task and capacity limit select visualization techniques, offered as one untested hypothesis. The
  narrow m7 sentence still stands. Rest the difference on the interested intermediary, the rule changed for its own
  reasons and the bound counterpart; not on the bare words "opaque" or "adaptive" (Zachary has adaptive aids and an aid
  that hides its algorithm). "P1, P5 and P7 are new" (§6 of PAPER.md) needs narrowing for P1 and P7 (Jiang proposes
  the with/without-guidelines designer test).
- **P5 (§6).** garciagarcia2018seeing supports P5(a) only in narrowed form: process animation with no persona raised a
  performance rating and a best-system choice on identical output, and held against one extra error in 16 but not two.
  No liking, confidence, trust or reliance measure. Open for Roger: PAPER.md already files a typed-out reply (Bhat 2025)
  as character craft; this animation is the same kind of thing. Either both go under character craft, or showing a
  process raises ratings without a character, which moves P5's line.
- **New in favour of the model's limits.** Jiang has a do-not-animate option (static "should be used instead") and warns
  that techniques mapped one task at a time may interfere when tasks co-occur; the three rows have the same exposure.

## Run 4 — Gemini intake (`dxda-lib-2026-12b`), S4–S8, 2026-12-03 (lead, Claude Opus 5.5)

**What ran.** Ruling R18 put 66 Gemini leads on the run-4 list (`triage/DECISIONS.md`, run-4 table). Each went through
S4 fetch, S5 writer, S6 verifier (a different agent) and S7 hand-check in the main session. Under R19 every subagent
from the Fable limit onward ran on Opus 5.5; each card's Verification section names the model.

**Result.** 60 of the 66 are carded and indexed. All 60 S6 verdicts were "corrected"; none was "verified" as written.
At S7, 55 were indexed as they stood and 5 after a tag fix by the lead (hamman2010self, harteis2013intuitive,
jakesch2019ai, jakesch2023human, liu2022will); the F18 drop on navajasfernandez2026through was the verifier's. Library: 220 cards.

**Checks (S8).**
- `build_index.py`: full rebuild; `--check` gives 220 cards, 0 malformed, 0 stale.
- `check_dois.py`: 205 of 205 DOIs ok (no title or year mismatch); 15 cards have no DOI and are listed in `DOI_CHECK.md`.
- `quote_check.py`: 134 not-found, 58 on earlier cards (already traced) and 76 on 29 run-4 cards, all traced
  (`QUOTE_CHECK_NOTES.md`, run 4). No quotation is unsupported by the held text.

**Not carded (6).** No full text could be fetched: gielniak2011generating, ostinelli2024unintended (interlibrary loan),
anonymous2026evaluating (OpenReview, login), avilamunoz2021communicative, kahneman2009conditions,
hogarth2003deciding (SSRN). Listed in `POINTERS.md` (run 4). One more lead found by a card, not by Gemini: the same
team's "Romancing the Algorithm" (CSCW 2022; ref. [134] of sharma2023it), likelier than Sharma 2023 to answer Q8.

**Tag rulings at S7.**
- **F18** (commitments and provisional output) is kept where a paper has a commit step or accept-or-edit AI output
  (he2025plan, dissanayake2026looks, hancock2020ai, mieczkowski2021ai, purcell2025writing, wheeler2026what) and dropped
  where it has neither (jakesch2019ai, jakesch2023human, liu2022will, navajasfernandez2026through).
- **shen2016asymmetric** moved from F14 to F5: constructed preference, no conversation or agent.
- **harteis2013intuitive** lost p4; **hamman2010self** tags changed (its hand-check gives them).

**Mid-run incidents.** Two writers ran shared tools without the `--check` flag. One rebuilt `INDEX.md`, `TRACKER.tsv`,
`references.bib` and `REFERENCES_APA.md`; another rewrote `QUOTE_CHECK.md`. Both files are generated, and the S8 rebuild
replaced them. Two verifiers shared a scratch folder once; no card was affected. Later briefs barred both.

**What the cards change in the brief (for drafting).**
- **P2 / row 1.** kaurnagpal2026human is the strongest evidence against P2 as drafted: a label naming who reviewed the
  AI's output lowered credibility, while a disclosure of process matched a human-written report. schilke2025transparency
  (12 experiments) shows that disclosing AI use costs the discloser trust; this supports §7.1 (the operator answers for
  label accuracy) but measures trust, not attribution. purcell2025writing and jakesch2019ai add nulls and costs for bare
  labels. vasconcelos2023explanations shows that "an explanation" is not one comparator: the result depends on its form
  and on task difficulty.
- **P3 / row 2.** mieczkowski2021ai and purcell2025writing give the receiver's side: AI-assisted text went unremarked and
  was trusted about as much as unaided text. dissanayake2026looks is a fail condition for the commit step. No card tests
  commitments with provisional in-betweens.
- **P4 / row 3.** dragan2015effects: legible motion cut coordination time by 33%, against `PAPER.md` line 235 ("neither
  read test … raised accuracy … P4 bets on an explicit cue … doing what motion cues did not"); the clause needs
  narrowing to accuracy, with Dragan cited as contrast. popowski2026people supports the premise that learning a rule
  from its results is limited (85% against 54%). devito2021adaptive's untested change signal is the nearest prior to
  row 3's cue. The literacy scales (dogruel2021development, zarouali2021recommended, sotero2026development) measure
  knowing the system and give R17's "intuitive governance tracking" no measured counterpart.
- **P5.** roethlingshoefer2026whats, yan2026anthropomorphic, ma2025effect and olszewski2024designing cut against the
  competence and confidence clauses (mao2026how neither supports nor refutes them: no character was varied); navajasfernandez2026through shows trust moving without accuracy, in the
  opposite direction from P5's wording.
- **P6.** wheeler2026what and lee2018understanding state the binding-versus-advisory line; neither tests it.
- **c1.** shen2016asymmetric supports only a narrow form (attribute weights form during a choice and carry over).
  shah2025using and yang2026realworldshop treat intent as fixed and are contrasts, not counter-evidence.
- **P7.** avilamunoz2023principles is the published "list of principles" arm; its first principle already selects by
  purpose, so P7 sets one criterion against another.

**Wrong numbers in sources (for v2, cite with care).** kosch2022placebo (F(2,252) = 5.36 gives p = .0053, printed
p < .001); baker2013data (F(1,10) = .346 gives p = .569; printed result impossible); jakesch2019ai (F = 4.534 gives
p = .033, printed p < .001; "285" should be 286); dogruel2021development; schelble2026human (AVEs .558–.655 against the
text's ">.80"); purcell2025writing (two p-values; N 971 against 941); popowski2026people (61% against about 50%);
schilke2025transparency (forest-plot intervals 3–12 times too narrow); bartlett2018no; guo2025vogue; bjorklund2006mode
(40/47/13 is per pilot, not per crew). Each card's Caution and Hand-check give the computation.

**Owed.**
- The per-card comparison with Gemini's own claims ran after S8 (an Opus agent; log in `triage/GEMINI_ERRORS_run4.md`). It finds Gemini substantively wrong on 57 of 60 carded leads: overstated or reversed findings 51, wrong bearing 40, wrong record 32, wrong or unsupported numbers 19, read depth misstated 16, quotations altered 2 (none invented). The worst for the paper: Gemini tags Zhu, Hamman, Wheeler and Baker as supporting P6, which no card allows. The agent hand-checked about 25 flagged loci; the lead has not re-read the rows. It also found that the lead's S7 entry on mao2026how contradicted the card; corrected and marked on the card.
- Semantic Scholar's 54 owed legs (HTTP 429 all evening). The OpenAlex rerun ran (27 legs, 568 new hits; `SEARCH_LOG.md`); its screen (25 shortlisted from abstracts, four cutting against P2, P4 or P5 as drafted) is in `triage/SCREEN_openalex_rerun.md`. Carding any of it needs a new run and Roger's ruling on its ceiling.
- Q10 books need library copies (Thomas & Johnston, Williams, Silvio 2019).
- `provenance.txt` in four folders (kosch, roethlingshoefer, yan, mao) still holds text from the interrupted Fable
  writers; stray `<key>.ro.txt` layers from those writers sit in several source folders (harmless).

## Run 5 (`dxda-lib-2026-12c`), S4–S8, 2026-12-04 (lead, Claude Opus 5.5)

**What ran.** Decision D6 (`triage/DECISIONS.md`, delegated decisions of 4 Dec) set a ceiling of 15: eight works from
the OpenAlex screen that bear against or test P2, P4 or P5, four needed for novelty or a comparison condition, and two
from D4. Each went through S4 fetch, S5 writer, S6 verifier (a different agent) and S7 hand-check in the main session,
all on Opus 5.5 (R19). Writers and verifiers were barred from the OpenAlex screen and the Gemini files.

**Result.** 12 carded and indexed; library 232 cards. All 12 S6 verdicts were "corrected". At S7, 10 were indexed as
they stood and 2 after a fix by the lead: `gomez2024how` (a locator) and `knor2026determinants` (claim p4 and facet F15
removed: a static disclaimer is not a cue that a rule will change; D6 had listed it for P4).
Not carded: `lachman1997animist` (MIT DSpace web firewall, HTTP 429; not bypassed; retry owed) and
`gielniak2011generating` (no copy found; IEEE not licensed; stays a pointer under D4). One slot of 15 is unused.

**Checks (S8).** `build_index.py`: full rebuild; `--check` gives 232 cards, 0 malformed, 0 stale. `check_dois.py`:
217 of 217 ok. `quote_check.py`: 140 not-found, the 134 of earlier runs (traced) and 6 on run 5, each traced in its
card's hand-check (gomez 1 and zindulka 1, split by running heads; konopka 4, three of them fragments of the card's own
Loci note and one a table cell matched on the page image). The lead added reading-order layers (`<key>.ro.txt`) for
every run-5 PDF, because the `-layout` layers interleave two-column pages.

**What the cards change in the brief (for drafting).**
- **P5 is weaker than run 4 left it.** `pak2024polite` is a direct contrast: with only politeness markers varied, the
  polite arm told hallucinated from correct answers slightly better (A′ 0.79 against 0.80) while trust and ratings
  stayed flat. `zhang2026ai` correlates perceived anthropomorphism with decision quality (r = .18–.24) but reports no
  quality result by randomised condition, and its peaks do not follow from its coefficients. `kramer2025my` and
  `gomez2024how` are weak nulls on the first clause (cues or persona did not raise trust or liking; both manipulations
  were partly not perceived). `konopka2026explainability` splits rated trust from continued use (apology raised the
  first only). `bo2025to` is a null for P5(b): no reliance intervention raised accuracy. P5 needs to be stated as a
  testable bet, with these as its contrasts, not as the best-supported proposition.
- **P2 / row 1.** `zindulka2026ai` gives an unaided baseline on P2's outcome (attribution of self against AI degrades
  over a week, with overconfidence). `knor2026determinants` shows a source label can reassure rather than inform.
  `wallat2025correctness` shows a correct-looking citation can be post hoc, so the known source in a P2 test must be
  fixed by the experimenter. None tests a seat label.
- **P4.** `bo2025to` (confidence rose more after wrong than right reliance on LSAT) and `kahneman2009conditions`
  (confidence is not a guide to accuracy) support P4(c)'s confidence-against-accuracy measure; neither tests a cue.
  `sharma2022romancing` describes unannounced rule changes from the workers' side (premise only).
- **R17.** `kahneman2009conditions` is the account the naming sentence for "intuitive governance tracking" must stand
  beside. Reading an operator-changed rule as a "wicked" environment is the card's reading, not the article's.
- **P7.** `kruse2022how` describes the comparison arm: designers given a principles list applied a principle as given
  in about half the coded uses (47%), modified it in 39%, ignored it in 14%.
- **Corrections to earlier cards.** `harteis2013intuitive` locus 14 attributes to Kahneman and Klein (2009) an
  explanation that article does not contain (correction entry on the card). `sharma2023it` and `sharma2022romancing`
  are one study (same 124 respondents, 15 interviews, NSF IIS 1937207): never cite them as independent evidence.
- **Flags for CHANGES_v2.** §5.4's "intuition learns only from valid cues" overstates Kahneman and Klein (skilled
  intuition only); §6 line 235 (D7, Dragan et al. 2015).

**Wrong or inconsistent numbers in sources (cite with care).** bo2025to (LSAT second-stage accuracy 46.1% in the text
against 49.6% from Figure 4); konopka2026explainability (H3 χ² = 10.89 matches neither 71/88, χ² = 13.50, nor 69/88,
11.05); zhang2026ai (reported peaks 4.62 and 4.31 against 4.10 and 3.43 from Table 12); zindulka2026ai (Table 2 row 1,
97.6% [97.6, 98.8]); gomez2024how (t(46) for 21 + 28; pooled t 2.16 against 2.26); pak2024polite (accuracy called both
"significantly higher" and "similar"); kramer2025my (abstract "neither influenced" against a reported drop in use
intention); kruse2022how (Table 12 column, 37/28/17 against Figure 5's 39/32/11). Each card's Caution and Hand-check
give the computation.

**Owed.** Lachman 1997 (MIT DSpace, retry; needed before any novelty sentence about mapping character animation onto
interfaces). Semantic Scholar's 54 legs (background retry running). Pointers unchanged from run 4 except as D4 rules.

## Run 6 (`dxda-lib-2026-12d`), S4–S8, 2026-12-04

**Why.** Rulings R20–R22 (`triage/DECISIONS.md`): the paper takes Roger's PHD1750 proposal ("Spaces in the
Stream: How People See AI") into its research-agenda section and argues that deciding through the intermediary is
predominantly an animation problem rather than a text problem. Run 6 cards the proposal's sources the paper will
cite. Ceiling 9; six carded. New facet F22 (watching the stream).

**Fetched (S4).** Parasuraman & Manzey 2010 (copy from the Spaces research store; original route unrecorded);
Schotter, Tran & Rayner 2014 (Bentley EZproxy, SAGE); Zacks et al. 2007 (Bentley Primo → ProQuest, APA
PsycArticles); Wolfe 2021 and Cho & Lim 2026 (`tools/fetch.py`, open copies); Park & Lee 2024 (publisher
full-text HTML, Korean body). Three of the Spaces store's "PDFs" (zacks2007, parklee2024, cholim2026) were HTML
pages, one a reCAPTCHA page; none was used.

**Not fetched (POINTERS.md, run 6).** Rayner, Fischer & Pollatsek 1998 (ScienceDirect bot check and CAPTCHA, not
completed); Saenger 1997 (no e-book at Bentley); Lachman 1997 (DSpace bitstream still HTTP 429).

**Cards (S5 Opus writer, S6 separate Opus verifier, S7 lead hand-check).** All six verified "corrected"; all
indexed. One lead change: `cho2026how` loses the p2 tag (index after fix).

| key | role | claims | what it allows the paper to say |
|---|---|---|---|
| wolfe2021guided | support (narrowed) | c6 | attention follows a priority map with five sources; salience is stimulus-driven and short-lived. Not "onset/motion captures", not "locks in" |
| schotter2014dont | support | c4, m1, p2 | a display that removes words already read cuts regressions and comprehension. Not timing, streaming or RSVP |
| cho2026how | support | m1 | source-cue placement decides whether and when it is seen; trust ratings did not move. Static screens |
| parasuraman2010complacency | support | c2, c3, p4, m3 | complacency and bias are attentional; failure experience raises checking. Contrast for P4a's cue; fixation ≠ processing |
| zacks2007event | support for m1; **contrast** for c4/R21 | m1, c4, c5 | perceived boundaries help memory, imposed ones can hurt; one segmentation mechanism for film and narrative text |
| park2024effect | support | c4, c2 | bottom-origin streaming raises fixations and saccade amplitude (Tables 11–13 only; topic confounded). Moving text, not animation |

**Checks (S8).** `build_index.py` rebuilt; `--check`: 238 cards, 0 malformed, 0 stale. `check_dois.py`: 223/223
ok. `quote_check.py`: 3,827 rows, 140 problems, all from earlier runs and traced (QUOTE_CHECK_NOTES.md); none
from run 6. Park & Lee's 21 Korean loci were matched by exact string by the writer and the verifier (the tool
folds to ASCII).

**What run 6 changes in the argument.** None of the six cards supports "predominantly an animation problem"
directly. Three support "not only a text problem" (Schotter, Park & Lee; Zacks for the event as unit). Zacks
applies one mechanism to film and to narrative text, so the event-boundary argument cannot carry the
animation-over-text claim. That claim rests on the argument that the timing, order and staging of the frames
are set by a party with interests of its own (`stark2024animation`, `tan2026impact`, `bhat2025dynamic`,
`garciagarcia2018seeing`). SKELETON_v2.md §3.1 is revised to put that argument first.

**Wrong facts in sources (for citing sentences).** Park & Lee 2024: §5.2(1) swaps two F rows against Table 11;
a p of .060 (printed .052) counted as an effect, including in the abstract; sphericity df printed 3 for 5;
one-tailed t-tests unstated. Parasuraman & Manzey 2010: Molloy & Parasuraman 2006 vs 1996; May et al. 1993 vs
1983. Zacks et al. 2007: "error prediction" for "prediction error" (p. 275).

**For the Spaces study design (SKELETON_v2 §5.3).** Add a segmentation check that the planted decision units are
perceived as units (Zacks); pair gaze outcomes with a recall or processing measure (Parasuraman & Manzey); keep
earlier content on screen in the staged arm (Schotter); score checking against what a calibrated supervisor
would check, not detection alone.

## Run 7 (`dxda-lib-2026-12e`), S0–S10, 2026-12-04 (lead, Claude Opus 5.5)

**Why.** Roger asked for a deep research pass on the six groups of topics the v3 papers leave under-researched, adding cards, and for a review of the papers based on what it found (plan `agile-prancing-flamingo`). Seven facets, F23–F29. Target 40 new cards and 6 upgrades; ceiling 50.

**Searched (S2).** `tools/search.py` over Crossref, arXiv, Semantic Scholar and OpenAlex for F23–F29 (F23 to F29 jsonl files in `search/`), plus Consensus legs logged in SEARCH_LOG.md and in the triage notes RUN7_E–G. OpenAlex returned 429 (quota) and Semantic Scholar mostly 429 all day; Scholar Gateway returned ACCESS_DENIED. A full rerun is queued for after 00:15 GMT, 5 Dec; it is a supplement and is not screened in this report.

**Approved (S3).** 50 against the ceiling (DECISIONS.md, "Run 7 S3 approvals" and the F25–F29 entries), counting upgrades.

**Fetched (S4).** Open copies through `tools/fetch.py` (arXiv, Frontiers, PMC, ACM open, Cambridge Engage, an Inderst & Ottaviani working paper); Bentley proxy downloads through Chrome for SAGE, T&F and Springer items until Chrome stopped saving script- and navigation-triggered downloads (no prompt was shown or answered); ScienceDirect article HTML for berney2016does; Lachman 1997 from the MIT Media Lab IC group's open copy after DSpace refused with 429 (not bypassed).

**Not fetched.** 28 approved works: `BROWSER_LIST.md`, "Run 7" tables (one save each in Roger's browser; Huff, Tversky and Simons need interlibrary loan; Rayner et al. 1998 sits behind a bot check never attempted).

**Cards (S5 Opus writers, S6 separate Opus verifiers, S7 lead hand-check).** 24 written; 23 corrected and 1 verified at S6; 24 index at S7 (`hand_check/part7.md`). 20 new keys and 4 upgrades (zhu2026just, sun2026when, xiao2025streaming, zacks2009segmentation). Short of the target of 40 because of fetch limits, not ceiling.

| facet | cards |
|---|---|
| F23 | hur2026converting, zhu2026just, sun2026when, xiao2025streaming, epstein2015search, zacks2009segmentation, zhou2025thoughtful, ploetzner2021when, rayner2016so, harvey2018reading, kang1989reading, masson1983conceptual, berney2016does |
| F24 | inderst2012competition |
| F25 | berger2026beyond, marusich2026human, benk2026same, peters2025interacting |
| F26/F29 | lachman1997animist, jaiswal2026decision |
| F27 | hale2026ai, erlei2022for, yildirim2023investigating, biswas2026belief |

**Checks (S8).** `build_index.py` rebuilt; `--check`: 262 cards, 0 malformed, 0 stale. `check_dois.py`: 245/245 ok. `quote_check.py`: 4,521 rows, 174 problems; run 7's 46 non-found rows all traced (QUOTE_CHECK_NOTES.md, run 7).

**Gap check (S9).** `GAP_CHECK_7.md`.

**What run 7 changes in the argument.** Order and content selection now have behavioural support (Epstein & Robertson; Hur et al.; Sun et al.); display timing and form are mostly null at normal reading rates (Sun et al.; Kang & Muter; Rayner et al.; Zhou et al.; Zhu et al.), with effects when rate or control is taken from the reader (Harvey et al.; Masson). P3b's fail condition is observed in agent-only settings (pointers alavi2026when, liu2026sovereignnegotiation, zhu2025automated). The "one test against decisions" sentence is wrong as worded; the counterpart and keys sentences narrow under Lachman 1997; the final novelty clause survives. Full argument: `../reviews/2026-12-04/REVIEW_RUN7.md`.

**Wrong facts found in sources.** Rayner et al. 2016 retell Schotter et al. 2014 as 75% vs about 50%; Schotter's own text gives 84% vs 71% (and 84% vs 56% in a speculative passage). Berney & Bétrancourt 2016: text and Table 3 disagree on several values (pacing p .003 vs .03; recomputed .030). Kang & Muter 1989 cite Masson 1983 for a result Masson does not report. Benk & Miller 2026: text says thresholds fell, Figure 3 shows them rising. Erlei et al. 2022: t = 0.95 reported with p < .001 (two-sided p ≈ .34). Berger et al. 2026: minimum tiebreak rate 22% in Results, 20% in Discussion and Table S2. Biswas et al. 2026: introduction and Table 5 disagree on confidence; Fig. 2a 0.425 vs text 0.432.

**For Roger.** The review's §7 lists six decisions. The browser list is the main owed work: González & Kasper 1997, Henz Luehrmann & Byrkett 1989 and the two Silvio items bear directly on sentences in the papers.

**Addendum (2026-12-05 00:50 GMT).** The OpenAlex rerun finished: 1,336 new hits across F23–F29. F29 screened by the lead (167 titles, five abstracts; `triage/RUN7_G.md` addendum): novelty verdicts unchanged. The F23–F28 additions (1,169 hits) are not screened; with the ceiling reached they can only become pointers or feed a later run.

## Run 8 (`dxda-lib-2026-12f`), S0–S10, 2026-12-05 (lead, Claude Fable 5.2)

**Why.** Roger restarted the paper on 5 Dec (R34): AI interaction as animation; AI as opaque, co-optive and triadic; stop-motion animators as experts in such conditions; which of their strategies carry to human–AI interaction. He asked for a plan of deep research "to track down all these issues", approved it the same day (plan `purrfect-prancing-torvalds`) and gave four answers (R35–R38). Thirteen issues, q0–q12, each with an answer and a rival answer fixed before the run's reading (`RUN8_S0.md` §2). Seven facets, F30–F36. Target 45 cards counting upgrades; ceiling 50; one day.

**Searched (S2).** `tools/search.py` over Crossref, arXiv, Semantic Scholar and OpenAlex for F30–F36: 262, 227, 248, 190, 286, 280 and 277 lines (`search/F30.jsonl` to `F36.jsonl`). OpenAlex answered HTTP 429 to every facet query and Semantic Scholar to most, and each facet took ten minutes or more. Consensus: nine queries (H1–H6 and three more). OpenAlex: seven full-text phrase searches in the morning, before the refusals. Scholar Gateway: ACCESS_DENIED. All in `SEARCH_LOG.md`.

**Chosen (S3).** Selection followed access, not triage: to keep the one-day limit I chose works from the decisive list, the facet writers' confirmed anchors and Roger's seeds before the searches finished (`triage/DECISIONS.md`, "what was carded and why"). Three Opus agents then screened the hits for misses (`triage/RUN8_A.md`, F30–F31; `RUN8_B.md`, F32; `RUN8_C.md`, F36, briefed to break the novelty claim). I screened F33, F34 and F35 by title. Two works from triage C were carded as wave 3. 47 against the ceiling of 50.

**Fetched (S4).** `FETCH_LOG.tsv` records an open copy for 15 of the 47 keys. The other 32 were read in Roger's Chrome or held from the morning's reading (`triage/FETCH_2026-12-05.tsv`): a Bentley e-book (Purves), O'Reilly through the Bentley sign-on (Gasek, Shaw), Project MUSE, SAGE, ProQuest (Clark and Fischer), Bloomsbury Collections open access (five parts of the *Coraline* volume), three ACM full-text pages, and seven open web pages for the testimony cards. No bot check was answered, no paywall was passed and no credential was entered.

**Not fetched.** 66 works in `BROWSER_LIST.md`, "Run 8". The ones that bear on a verdict: Tillis 1992 (interlibrary loan), Walton 1990 (print, on the shelf at Bentley), Crafton 2012, Gambrell 2011, four chapters of *The Crafty Animator*, Purves 2014, two measured studies of operator visibility found late (Kotsios et al. 2024; Song et al. 2022), and two surveys of companion-chatbot users found in the last screen (Liu et al. 2024; Guingrich and Graziano 2023; both open access). SAGE paused the session after seven PDF requests. IEEE Xplore answered error 418 to my tab.

**Cards (S5 Opus writers, S6 separate Opus verifiers, S7 lead hand-check).** 47 written in ten batches; 39 corrected and 8 verified at S6; 47 index at S7 (`hand_check/part8.md`), five after a field fix. 45 new keys and two depth upgrades of ptanim keys (clark2023social, kaplin1999puppet). Seven are testimony (`type: web`, R37). Eight are `partial`. Agents: 2 facet writers, 10 card writers, 10 verifiers and 3 triage agents, all on Opus.

| first-listed facet | cards |
|---|---|
| F30 | purves2012stop, gasek2013frame, shaw2017stop, lepot2023understanding, coyle2026fall, pearson2026wildwood, bennett2026behind, sarto2026why, mitchell2025girl, davis2025chris, guillen2007madame, mihailova2021coraline |
| F31 | torre2021replacing, harris2021mixing, mihailova2021armatures, owen2021world, frank2016traces, voci2023paraanimation, wilson2018diagrams, maselli2018evolution, livingstone2025virtual, livingstone2026virtual, tillis1999art |
| F32 | omidvarnia2025dichotomies |
| F33 | grant2020objects, flabat2022experience, barker2019intersubjective, tillis1996actor, kaplin1999puppet |
| F34 | diazbarriga2024in, sussman1999performing, clark2023social, kuhn2005magic, hetherington2017make, korywestlund2016transparency |
| F35 | peter2025benefits, diefenbach2026why, so2026beyond, maeda2024when, metzger2024empowering, coghlan2024anthropomorphizing, osler2026hallucinating, ivarsson2023suspicious, jaidka2026why, nasir2022questioning |
| F36 | albadry2019possibilities, madill2025playing |

**Checks (S8, rerun after wave 3).** `build_index.py` rebuilt; `--check`: 309 cards, 0 malformed, 0 stale. `check_dois.py`: 285 DOIs, 284 ok and 1 ok by year convention (gasek2013frame); 24 cards have no DOI. `quote_check.py`: 5,475 rows and 189 problems across the library; run 8 has 954 rows, 925 found, 8 found-nospace, 6 found-partial and 15 not-found, each read at S7 (`QUOTE_CHECK_NOTES.md`, run 8).

**Gap check (S9).** `GAP_CHECK_8.md`.

**What run 8 found.** The findings and the wording they bear are in `../reviews/2026-12-05/REVIEW_RUN8.md`. In four sentences: the stop-motion sources describe a teachable craft of ten strategies, none of them carried to AI by any source. Opaque, co-optive and triadic hold in stop motion for the audience's position, and the sources do not show them for the animator's, so R34's third sentence does not hold as worded. Whether showing an operator keeps the operator in mind is contested on three small studies of three different outcomes. I found no work applying stop-motion craft to conversational AI; stop motion has been used to prototype tangible interfaces and robot group movement.

**Wrong or inconsistent facts found in sources (flagged, none corrected in a card).**
- Maselli 2018 names "The director Jason Walker" for *Madame Tutli-Putli*; the 2007 interview with the film's directors, Lavis and Szczerbowski, contradicts it (`guillen2007madame`).
- Metzger et al. 2024 print 47.74% for the failed manipulation check; 282 of 594 is 47.47%.
- Nasir et al. 2022 call two results significant at "p-value = 0.05"; the printed H values give .0526 and .0547 with one degree of freedom. Their discipline shares (35, 35 and 30%) do not fit 29 participants.
- Madill et al. 2025 print "95% of movements" for twelve movements, where 11 of 12 is 91.7%. One correlation printed as p < 0.05 gives .052 if n = 20, which the paper does not state.
- Kuhn and Tatler 2005 give sixteen participants in the text and seventeen in the captions for the second trial.
- Owen 2021 dates video assist to the 1990s in one sentence with no source.
- The four Knight pieces disagree on Laika's founding year (2003, 2005).

**Mistakes on my side.**
1. I ran `quote_check.py --help`; the tool has no help flag and rewrote `QUOTE_CHECK.md` mid-run. Regenerated at S8.
2. I re-ran `fetch.py` on `siskind2024would`, a card from an earlier run; the script replaced its saved copy with a new download of the same length and a different hash. The card's 11 quotations are still found; `FETCH_LOG.tsv` has both rows.
3. Each browser copy passed through the system clipboard and overwrote Roger's clipboard, several times.
4. I did not save the results of one Consensus query; the triage agent re-found nine of its works.
5. I wrote the per-facet table in `DECISIONS.md` from memory and then corrected it from the frontmatter.
6. I wrote "IEEE, not licensed" for Song et al. 2022 without trying the route, and corrected it the same day.
7. `fetch.py` wrote two repository download addresses with an expiring signed query string into `FETCH_LOG.tsv` (korywestlund2016transparency, nasir2022questioning). They are addresses of public files, not credentials of Roger's. I removed the query strings from both rows before this commit; the earlier commit of 5 Dec still holds the first. One row from an earlier run (kellij2025judging) has the same form and is on main; I left it.

**Not done.**
- The OpenAlex and Semantic Scholar legs of every facet (refused all day). A rerun is owed.
- F35 finished last and I screened it by title after the cards were chosen. It returned two of the 13 cards tagged F35 and, by title, surveys of companion-chatbot users that no card covers. Two are known by abstract (Liu et al. 2024; Guingrich and Graziano 2023) and are first in line for q9.
- In hand and not carded: deloache1997credible, bell1999puppets, and five PDFs fetched for run 7.
- No paper prose and no outline. The review edits no draft.

**For Roger.** The review's §5 lists five rulings: the seat, co-optive, why stop motion, belief against double awareness (with the phrase "suspend belief"), and *The Proud Family*. From the loan list, the works most likely to change a row: Kotsios et al. 2024 and Song et al. 2022 (q8; one save each in his browser), Walton 1990 (on the shelf), Tillis 1992 and Gambrell 2011 (interlibrary loan). `fetch.py` should strip query strings before it logs an address.

## Run 9 (`dxda-lib-2026-12g`), S4–S8, 2026-12-05 (lead, Claude Fable 5.2)

**Why.** On 5 Dec Roger pasted an outside deep-research report that stress-tests `ARGUMENT_250_R34.md`. I triaged it against the library, corrected my own Status sentence, and recommended carding three of the works it names. Roger answered "go" (R39). The report is saved outside the repository and is a list of leads, not a source.

**Searched.** Nothing. Each work was named by the report, and I found each in an arXiv or Crossref record before fetching it. The run has no triage stage and no gap check.

**Fetched (S4).** Chen, Zhu and Zheng (2026) from arXiv, v1, 25 pp. Gnewuch et al. (2024) from the KIT repository through OpenAlex: the INFORMS online-first PDF, 21 pp., without the 22 online appendices. Ivins-Hulley (2008) is an open-access web page with no PDF; `tools/fetch.py` logged it closed, so I saved the page with a plain request and made a text layer with numbered paragraphs (`provenance.txt` in its local folder).

**Cards (S5 Opus writers, S6 separate Opus verifiers, S7 lead hand-check).** Three written, one writer and one verifier a card; 3 corrected at S6; 3 index at S7 (`hand_check/part9.md`). All three are `full_text`.

| key | facets | issues | what the review takes from it |
|---|---|---|---|
| chen2026worth | F23 | q0 | A stored answer shown at once lost 25.8 points of its chance of winning a blind vote; nothing measures understanding; R28 stands |
| gnewuch2024more | F35 | q8 | One sentence announcing a "human colleague" changed how 8,966 customers wrote; the human was never shown and belief was not measured in the field |
| ivinshulley2008ontology | F33, F34, F31 | q2, q3, q6, q7 | The handprint case; the audience knows the animator and need not acknowledge him; the hidden act extended to animated film in general |

**Checks (S8).** `build_index.py` rebuilt; `--check`: 312 cards, 0 malformed, 0 stale. `check_dois.py`: 288 DOIs, 287 ok and 1 ok by year convention (gasek2013frame); the three new DOIs match their records; 24 cards have no DOI. `quote_check.py`: 5,528 rows and 189 problems across the library, the same 189 as after run 8; run 9 has 53 rows, 37 found and 16 found without spaces (the Gnewuch layer runs words together), none not found.

**What run 9 found.** No verdict in the review's ledger changes. Dated additions carry the three cards into `../reviews/2026-12-05/REVIEW_RUN8.md` (§1, q0, q2, q7, q8, §5.1, §5.3, §7 and fifteen rows of the verification table) and into the foot of `../ARGUMENT_250_R34.md`.
- q0 stays qualified. Chen et al. show display changing a preference vote in one field case and measure nothing about understanding.
- q8 stays contested. Gnewuch et al. add a field experiment in which an announced human changed what users did. Like Nasir et al. (2022), they announced the human and showed no one.
- §5.1 and §5.3 gain a scholar on each side. Ivins-Hulley supports the hidden operator and the dyad at viewing, and she states the hidden act while giving it to animated film generally.

**The outside report against the three sources.** The cards test thirteen of its statements. Nine are supported, most with a correction or an omission; three are partly supported; one is not supported (it gives Buchan's sentence about shifting between worlds to a Goffman frame). The omissions matter: the online disclosure in Gnewuch et al. was false and no human took part; Chen et al.'s 57% against 29% is not a randomised comparison; "paradoxical indexicality" occurs once in Ivins-Hulley and she builds nothing on it.

**Wrong or inconsistent facts found in sources (flagged, none corrected in a card).**
- Gnewuch et al. give the interaction on impression-management concerns as p < 0.001 in the text (p. 15) and mark it p < 0.01 in Table 5 (p. 16); −0.291 with SE 0.101 gives .004. In the same table "Need for human interaction", 0.148 (0.063), carries no star and gives .019. In Table 3, 0.049 (0.026) carries a star and gives .060.
- Chen et al. count 644 voted appearances of the 265 texts (§4.4) and "1,336 decisive votes on stored texts" in the notes to Table 5; the two are different quantities and the paper does not derive the second.
- Ivins-Hulley's reference list spells Tillis "Tilles" and omits Purves (2008), whom she quotes. The page header prints her name "Ivins Hulley"; her author note prints "Ivins-Hulley", which the card follows.

**Mistakes on my side.**
1. My first text layer of the Ivins-Hulley page ended in a stray HTML fragment. I trimmed it and re-hashed the layer before the writer read it.
2. My first draft of the review's q0 note gave 62.5% as the share of all eligible answers with no vote. The figure is for conversations in which neither answer was replayed, a point the verifier had already corrected in the card. I fixed the note before this commit.
3. The Loci note of `gnewuch2024more` put two signs in quotation marks, and `quote_check.py` read the words between them as a quotation. I reworded the note; no locus changed.

**Not done.**
- Gnewuch et al.'s online appendices and issue version. How the chatbot in their online experiment introduced itself is in Online Appendix B.1.
- The nine other leads from the outside report (`BROWSER_LIST.md`), each read at most by abstract.
- The report's studio figures, 2026 legal claims and experiment blueprint, which I did not check.
- No paper prose and no outline.

**For Roger.** The five rulings in the review's §5 are still open, and run 9 adds evidence to two of them (§5.1, §5.3). `tools/check_dois.py` sends a client name that contains the project's name; I ran it with a generic name and left the tool as it is. Nothing is pushed (D2).
