# cmr_algorithmacy library (run `cmr-lib-2026-12`)

> **[Built by Claude, 2026-12-18.]** Every card here is drafted by Claude or a Claude subagent, not by
> the authors. A card is a research note: what a source says, which version was read, and what the
> gap argument uses it for. It is not manuscript prose.

**Purpose of this run.** Find and prove a gap for Hunt & Berthon's CMR article: a serious, interesting,
open problem around the editor's reading (`../EDITOR_REPLY.md`): supervising AI, not using it, exhausts
workers; how should human–AI work be organized, and what can managers do. Every candidate gap is sent to
an independent agent whose job is to kill it (`GAP_LEDGER.md`, `gaps/`). No manuscript prose is written.

One card per work the gap argument may need that no lab library already holds. Works other libraries
hold are listed in `POINTERS.md`, not re-carded. The authors' texts are `../SOURCE.md` (never edited).
Format follows `submissions/dxd_animation/library/README.md`.

## Layout

| Path | What | Stage |
|---|---|---|
| `CITED_WORKS.md` | every work SOURCE.md cites, matched to the lab registry | S0 |
| `FACETS.md` | facets, claim tags, queries | S1 |
| `SEARCH_LOG.md`, `search/F*.jsonl` | every query: date, facet, source, n, top ids | S2 |
| `triage/DECISIONS.md` | shortlist and approved list | S3 |
| `FETCH_LOG.tsv`, `BROWSER_LIST.md` | fetch outcomes; works only the authors can open | S4 |
| `cards/<key>.md` | one card per work, written by an agent, never by script | S5–S6 |
| `GAP_LEDGER.md`, `gaps/` | candidate gaps, each kill attempt, verdicts, stakes checks | S7 |
| `HAND_CHECK.md` | the lead's read of every card a surviving gap rests on | S8 |
| `POINTERS.md`, `INDEX.md`, `TRACKER.tsv`, `references.bib`, `REFERENCES_APA.md`, `DOI_CHECK.md`, `QUOTE_CHECK.md` | index and checks | S8 |
| `GAP_REPORT.md`, `RUN_REPORT.md` | result and what waits on the authors | S9 |
| `tools/` | copied from `submissions/dxd_animation/library/tools/`, local paths changed | S0 |

Outside the repo, in `~/iit-playground/cmr_algorithmacy_local/`: `registry.tsv` (every key in 28 lab
libraries; names private paths, never committed), `pdfs/<key>/` (open copy, `.txt` text layer, registry
record), `inbox/` (the authors' browser downloads).

Facets and claim tags are defined in `FACETS.md` and mirrored in `tools/build_index.py`.

## Keys

`firstauthorsurnameYEARfirsttitleword`, lowercase ASCII, articles skipped, diacritics folded. A key
must not exist in the registry unless the card declares the earlier card under `prior_cards`. A
collision takes a title word: for example `stark2024principles` beside `stark2024`.

## Frontmatter

```yaml
---
key: stark2024animation
apa: "Stark, L. (2024). Animation and artificial intelligence. In *Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 1663–1671). ACM. https://doi.org/10.1145/3630106.3658995"
authors: "Stark, Luke"
year: 2024
title: "Animation and Artificial Intelligence"
venue: "FAccT '24"
volume: ""
issue: ""
pages: "1663–1671"
doi: "10.1145/3630106.3658995"
url: ""
type: proceedings
facets: [F1, F3]
claims: [c4, c6, c7]
role: anchor
load: load-bearing
read_depth: full_text
object_read: "<version, place, date, sha256>"
verified: pending
verified_against: ""
prior_cards: []
status: cited
added: 2026-12-18
run: cmr-lib-2026-12
---
```

Every field on one line; lists in brackets. Optional `registered_year` when the registry gives a
different year from the one cited.

| Field | Values |
|---|---|
| `type` | article, book, chapter, proceedings, report, thesis, preprint, web, legal, dataset, software |
| `role` | **anchor** (the claim rests on it), **support**, **contrast** (a position the paper argues against or past), **method**, **data** |
| `load` | **load-bearing** (the paper's claim depends on what the source says) or **exists** (the paper only says the work exists) |
| `read_depth` | **full_text**, **partial** (the card lists the parts read), **abstract**, **metadata** |
| `verified` | **pending**, **verified**, **corrected** (the card records the correction), **unverifiable** |
| `status` | **cited** (SOURCE.md or OUTLINE.md uses it), **candidate** (the author decides), **dropped** (reason under Caution) |

## Body

Four sections in this order, then the verifier's, then Fable's.

- `## What it argues` — the work's own argument, authors as agents. Only what the read version
  supports. An abstract card says so in its first line; a metadata card says only what the registry
  record shows.
- `## What the paper uses it for` — one bullet per claim tag. If the use stretches the source, say so.
- `## Loci` — verbatim quotations, one per line, each with a page or section locator and the object it
  was matched against. Only from text actually read. Metadata and abstract cards write `None`. Inner
  quotation marks become single quotes, and the card says so.
- `## Caution` — disputes, dates, homonyms, corrections to earlier cards or to `../SOURCE.md`, and what
  the read version lacks.
- `## Verification` — appended by the S6 verifier (a different agent from the writer): date, agent,
  verdict, what was checked, what changed.
- `## Hand-check` — appended by Fable at S7. A card is not indexed until this section exists.

## Rules

1. No quotation, page, author, year or DOI enters a card unless it was seen in the source or the
   registry record **this run**. Nothing from model memory. Something seen only in an earlier card or
   reference list stays out or is marked unchecked.
2. Name the object read: version, place, date, sha256.
3. Where an earlier card, `../SOURCE.md` or `../SOURCE.md` is wrong, record it under Caution and leave
   that file alone.
4. Articles take the volume year; set `registered_year` when the registry differs.
5. Cards are plain English with named agents and active verbs. They are never generated by a script.
6. A work that could not be read gets a metadata card with `## Loci` = None.
7. A non-English source is quoted in the original first, with an English gloss
   marked "[my translation]".
8. Never bypass a paywall, bot wall or captcha. A blocked work goes to `BROWSER_LIST.md`.
9. No PDF, EPUB or text layer is written under the repo.
10. The author's wording in `../SOURCE.md` is never edited.

## Tools

- `python3 -I tools/build_registry.py` — rebuild the de-duplication registry (outside the repo).
- `python3 -I tools/search.py Fn --from FACETS.md` — run a facet's queries; append to `search/`.
- `python3 -I tools/fetch.py …` — Crossref record + open copy into the local folder; `FETCH_LOG.tsv`.
- `python3 -I tools/show_record.py KEY` — print a fetched registry record.
- `python3 -I tools/build_index.py [--check]` — schema check and index outputs.
- `python3 -I tools/check_dois.py [KEY ...]` — writes `DOI_CHECK.md`.
- `python3 -I tools/quote_check.py [KEY ...]` — writes `QUOTE_CHECK.md`.
