# Run 9 (`dxda-lib-2026-12g`): brief for the three card writers (S5) and verifiers (S6)

Lead (Claude Fable 5.2), 2026-12-05. Read `triage/RUN8_BRIEF_S5.md` first. Everything in it binds this run:
the four guards, the bans on git and on the shared index tools, the body rules, the locators, the verifier's
duties and the report format. This file gives only what differs.

## Guards, repeated

1. Nothing from model memory. A fact enters a card only if you saw it today in the source file or in the saved
   database record.
2. Every quotation carries a locator.
3. Unverified items are labelled as such.
4. Nothing from a card enters a draft until the lead has checked the card by hand against its source. You
   write research notes, not paper prose.

Make no network request of any kind. Every source is already in its local folder.

## What differs from run 8

- `run: dxda-lib-2026-12g`; `added: 2026-12-05`; `verified: pending`; `status: candidate`; `prior_cards: []`.
- The issues are still `q0`–`q12` in `RUN8_S0.md` §2, each with answer A and rival answer B, fixed on 5 Dec
  before run 8's reading. Do not restate or change them.
- Facet text: F30–F36 in `FACETS_8_A.md` and `FACETS_8_B.md`; F23 in `FACETS_7_A.md`.
- Model cards: `cards/pinhanez2017design.md` for form; `cards/rauchfleisch2026toward.md` for an experiment
  reported in a preprint.

## Where the three works came from

Roger pasted an outside deep-research report on the 250-word argument (`../ARGUMENT_250_R34.md`). The report
is a list of leads and is not a source. Each batch note below lists what that report says about the work.
Treat every item as a claim to test. For each one, the card says whether the text supports it, contradicts
it or does not address it, with a locus. A card that only confirms the list has not done its job: look as
hard for what the report left out and for what cuts against the argument.

## The batch

| key | source folder holds | facets | claims to consider | type |
|---|---|---|---|---|
| `chen2026worth` | arXiv v1 PDF (25 pp.), `.txt`, `csl.json` | F23 | q0 | preprint |
| `gnewuch2024more` | INFORMS "Articles in Advance" PDF from the KIT repository (21 pp.), `.txt`, `crossref.json`, `openalex.json` | F35 | q8 | article |
| `ivinshulley2008ontology` | `page.html`, the lead's text layer `.txt` with `[¶n]` marks, `provenance.txt`, `crossref.json` | F33, F34, F31 | q2, q3, q6, q7 | article |

Use a claim tag only if the source bears on it.

### `chen2026worth`

The argument's first step says a reply is staged in order, pace and omissions. Run 7 found that display
timing made no reliable difference to understanding at normal reading rates, and Roger answers that as a
limitation (ruling R28). The card must let the lead decide whether this preprint changes that limitation.
Record: each of the three sources of variation, how assignment happened and what the authors say makes it as
good as random; the outcome in each (vote, rating, follow-up, continuation); every sample size by analysis;
effects with intervals; the robustness checks; what the authors say they cannot identify. State plainly
whether anything in the paper measures comprehension or memory of the answer. It is version 1 of a preprint.

The report's claims to test: (a) repeated prompts in compar:IA were answered at random with a fresh streamed
reply (median 4.3 s) or a stored reply from the same model shown at once (median 0.3 s); (b) a replay lowered
the chance of winning a decisive blind vote by 25.8 percentage points, and the same stored text won 57% of
decisive votes streamed and 29% replayed; (c) voters called the replayed answer less complete, more
superficial and more often incorrect; (d) congestion across 324,029 compar:IA conversations and 4,378,514
WildChat replies made follow-up questions less likely; (e) the paper's cautions are two corpora, congestion
shifts of about 10%, and the exclusion assumption of its instruments; (f) it cites the labor illusion (Buell
and Norton, 2011) and a study in which waits of 9 or 20 seconds raised rated thoughtfulness over 2 seconds
(Tan et al., 2026).

### `gnewuch2024more`

Row q8 asks whether showing the operator keeps the operator in mind. Record exactly what was disclosed, in
the authors' words and with the stimulus text if printed; whether a human in fact took part; each study's
design, sample and setting; every outcome; whether the studies measured what customers believed about who
they were talking to, and when; and whether any outcome is trust, a decision or memory of the human. Name the
version read: the first page says "Articles in Advance", published online 23 Aug 2023, and the Crossref
record gives the volume, issue and pages.

The report's claims to test: (a) the study disclosed human involvement behind a hybrid customer-service
chatbot; (b) awareness of a human operator triggered impression-management concerns; (c) customers adopted a
more human-oriented communication style; (d) that style increased the human employees' workload.

### `ivinshulley2008ontology`

The article has no page numbers. Cite loci by the `[¶n]` marks and say in the Loci note that the lead added
them to the text layer. The page header prints the author as "Laura Ivins Hulley"; the author note inside the
article prints "Laura Ivins-Hulley". Record both and build the `apa` string from the article and the Crossref
record. Record who the article says performs in a stop-animated film (figure, animator, audience); what it
says the audience knows about the animator while watching; which of its claims rest on the two films it
analyses and which on theory; and every source it uses for the audience's state. Its reference list spells
one author "Tilles"; quote it as printed and say so.

The report's claims to test: (a) the article "formalizes stop-motion's uniqueness as paradoxical
indexicality": a real puppet stood before the lens, yet its continuous movement never existed before the
camera; (b) it builds on Dell Hymes and Erving Goffman and defines stop-motion performance through emergence,
which exists only when audiences join as "collaborators in unreality"; (c) spectators shift across worlds
inside a keyed frame in Goffman's sense. Search the text for each quoted phrase and report the count.
