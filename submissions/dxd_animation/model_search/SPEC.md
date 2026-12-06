# Model-paper search: specification

Frozen on 6 Dec 2026, before the first search (S0). Written by hand by Claude (Fable 5.2) from the plan Roger
approved that day (`~/.claude/plans/purrfect-prancing-torvalds-of-3786a30d-4bd8-4b27-8c38-d6e4f696d448.md`;
ruling R39 in `../library/triage/DECISIONS.md`). Nothing in sections 1 to 4 changes after the first query.

**Purpose.** Find a published, peer-reviewed, well-cited paper that makes the same *kind* of argument as
`../ARGUMENT_250_R34.md`, on any subject, to serve as the model in a sentence-by-sentence rebuild. The run ends
with a shortlist. Roger picks.

## 1. The kind of argument

The argument carries one craft's practice knowledge to the design of another field. Six moves:

| Move | In our argument (R34) | In a candidate, on any subject |
|---|---|---|
| M1 Reframe | An AI reply is staged; it is closer to animation than to text | The target activity is usually treated as one kind of thing and is better seen as another |
| M2 Conditions | Opaque, co-optive, triadic | Names the conditions under which people in the target field act |
| M3 Source craft | Stop-motion animators build this arrangement on purpose | Names an established craft or profession that already works under those conditions, and says why this craft and not its neighbours |
| M4 Strategies | Ten strategies in three groups, from animators' books and interviews | Draws a named set of principles from practitioners' accounts or a practice literature, not from new data |
| M5 Transfer | The designer holds the animator's seat; each strategy becomes a design question | Maps the roles across the two fields and turns each principle into a principle, question or proposition for the target |
| M6 Status | What rests on sources, what is new, what is untested | States where the analogy stops and what remains untested |

**Required:** M3, M4 and M5. **Wanted:** M1, M2 and M6.

**Not this kind**, screened out on sight:
- a metaphor used as a label and never worked through (no M4);
- a study whose backbone is its own data (interviews, an experiment, an intervention trial);
- a review that compares two fields and carries no principles across;
- an analogy to nature (biomimicry), where no practitioner speaks;
- a book, a chapter, or a piece in a trade magazine.

## 2. Gates and scorecard

**Gates.** A candidate must pass all six.

1. A journal article, or a full paper in archival peer-reviewed proceedings, with a Crossref or OpenAlex record.
2. At least 150 citations in OpenAlex on the day checked; for papers from 2017 on, at least 15 a year.
3. Not on the exclusion list (section 3).
4. Full text reachable by open access or through Bentley, and read in full before shortlisting.
5. No retraction or correction that touches the argument (Crossref).
6. Between 5,000 and 14,000 words.

**Scores**, 0 to 2 each, 20 in all. Every score cites a quoted sentence with its page or section.

| Criterion | 2 points when |
|---|---|
| M1 … M6 (six scores) | the move is made in the open, in its own passage |
| Share | at least a third of the body does M4 and M5 |
| Prose | plain verbs, terms held fixed, no ornament; judged by reading the introduction and the transfer section |
| Skeleton | its sections can carry our five steps with at most two sections left over |
| Distance | outside animation, HCI and robotics, and not a source in our library (1 = HCI but not a source; 0 = already carded) |

Ties go to citations a year, then to kinship with *Theoretical Issues in Ergonomics Science*.

## 3. Exclusion list

Sixteen models chosen in earlier projects (sweep of every project folder, 6 Dec):

Capezio, Keshavarzsaleh & Shrestha 2026 (*Annals* 20(2)); Olekalns 2026 (*Annals* 20(2)); Kellogg, Valentine &
Christin 2020 (*Annals* 14(1)); Okhuysen & Bechky 2009 (*Annals* 3(1)); Räcker, Geiger & Seidl 2024
(*Organization Theory*); Schoeneborn, Dobusch & Seidl 2026 (*Organization Theory*); Aytac 2024 (*Political
Studies*); Muldoon & Raekstad 2023 (*EJPT*); Bulley 2015 and Germann Molz 2018 (*Hospitality & Society*);
Diamantis 2025 (*BEQ*); Kroll, Smart, Geiger & Jacobs 2026 (*HDSR*); Luchs 2026 (*Information, Communication &
Society*); Cutting & Deterding 2022 (*Human–Computer Interaction*); Dorin & Stepney 2024 (*Artificial Life*);
Poulaki 2014 (*Screen*) and the McLoughlin essay.

Also excluded: every candidate weighed and passed over in those searches. `excluded_dois.tsv` holds the 50
DOIs those files give. Four of the files name papers without a DOI (`MODEL_CHOICE.md`, `MODEL_PAPERS.md`, the
five memos in `lima_pdw/literature/models/`, `information_exemplars.md`), so each finalist's first author is
also checked against them by hand at S5.

## 4. Controls

Nine known papers test whether the queries can find this kind of argument at all. I confirmed their form from
the OpenAlex abstracts on 6 Dec (`_controls/records.tsv` in the raw folder, section 7); none has been read in full.

| # | Control | DOI | Citations | From the abstract | Role |
|---|---|---|---|---|---|
| 1 | Jazz improvisation → organizational learning (*Organization Science*, 1998) | 10.1287/orsc.9.5.605 | 821 | "outlines seven characteristics that allow jazz bands to improvise"; "implications for organizational design" | positive |
| 2 | Theatrical improvisation → organizations (*Organization Studies*, 2004) | 10.1177/0170840604042412 | 466 | "extract three main lessons from improvisational theatre"; "translate them into concepts" | positive |
| 3 | Stage magic → interface design (CHI, 1993) | 10.1145/169059.169284 | 135 | "principles, techniques and ethical positions for their craft"; "applicable to the design of" interfaces | positive; fails gate 2 |
| 4 | Aviation → error management in medicine (*BMJ*, 2000) | 10.1136/bmj.320.7237.781 | 1,615 | no abstract in OpenAlex | unconfirmed |
| 5 | Human teamwork → automation as "team player" (*IEEE Intelligent Systems*, 2004) | 10.1109/mis.2004.74 | 748 | "10 challenges"; "adapted from a more comprehensive examination of common ground" | partial: the source is a theory, not a craft |
| 6 | Delegation "playbook" → supervisory control (*Human Factors*, 2007) | 10.1518/001872007779598037 | 546 | "based on the metaphor of a sports team's 'playbook'"; a prototype follows | partial |
| 7 | Stage magic → attention research (*Nature Reviews Neuroscience*, 2008) | 10.1038/nrn2473 | 234 | no abstract in OpenAlex | unconfirmed |
| 8 | Formula 1 pit stops → surgical handover (*Pediatric Anesthesia*, 2007) | 10.1111/j.1460-9592.2006.02239.x | 574 | "A prospective intervention study" | negative: own data |
| 9 | Cartoon animation → the user interface (UIST, 1993) | 10.1145/168642.168647 | 234 | cartoon techniques applied in one interface | in our library |

**Recall rule.** Controls 1, 2, 3, 5 and 6 are the test set. Searchers in channels A, B, C, E and F are not
told of the controls. Their raw returns must contain at least four of the five (two-thirds, rounded up). If
they do not, the queries are revised once (wave 1b) before any screening. Channel D starts from controls 1 and
2, so its returns do not count. A control that passes the gates competes like any other candidate.

## 5. Channels and caps

| Channel | What it does | Rows returned |
|---|---|---|
| A | Transfer wording, a practice word and a design word together, outside the life and health sciences | 15 |
| B1 | Source crafts, performing and making | 25 |
| B2 | Source crafts, operations, professions, games and sport | 25 |
| C | Papers *about* this kind of argument; their reference lists | 20 |
| D | Snowball from controls 1 and 2: citing works and references | 20 |
| E | Transfer wording inside about 16 venues across fields | 25 |
| F | Semantic search on plain descriptions of the six moves | 20 |

The plan gave channel B to one searcher with 25 rows. The pilot showed that B carries the search, so I split it
in two and took ten rows from channel A. The long list still holds at most 150 rows.

Funnel: long list ≤ 150 → abstract screen keeps ≤ 40 → skim keeps ≤ 12 → full read ≤ 6 → shortlist of 3 plus 2
alternates. No candidate skips a stage.

**Stop rules.** A channel stops at its cap, or when two queries in a row add no row. The run stops when three
candidates score 15 or more with M3 to M5 all at 2, or after wave 1b; it then reports what it found.

## 6. Out of scope

Library cards; notes on a candidate's subject beyond its move map; changes to any outline or draft; the
partition of a model.

## 7. Files

- `SPEC.md`: this file. `STATE.md`: where the run stands; read it first after any break.
- `LEDGER.tsv`: one row per candidate, with the stage it reached and why.
- `rows/<channel>.tsv`: what each searcher returned.
- `~/iit-playground/dxd_animation_local/model_search/raw/<channel>/`: every query's full return and a log.
  The returns hold publishers' abstracts, so they stay outside the repository.
- `SEARCH_LOG.md`: every query with its date, source and count. `reads/<key>.md`: one note per paper read.
- `SHORTLIST.md`: the result. `tools/oa.py`: the OpenAlex helper every searcher uses.
