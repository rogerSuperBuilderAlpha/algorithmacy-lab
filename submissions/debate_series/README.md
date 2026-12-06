# Debate series: philosophy's paired exchanges, read through algorithmacy

A Substack series, one post per paired exchange, modeled on the published post on the 2002 Longino/Kitcher exchange, ["Are texts knowledge?"](https://rogerhuntphdcand.substack.com/p/are-texts-knowledge). This folder holds the concept, the post template, the tracker of 22 exchanges (the anchor plus 21 more), and the verified citations behind each one. It exists so any session can pick up the series from the repo.

Status as of 2026-11-28: concept drafted, tracker built, citations checked, post 0 (Longino/Kitcher) published, post 1 (Derrida/Searle, "Who prompts?") written and scheduled for 2026-12-01 (draft of record in `exchanges/derrida-searle-post.md`), a Gemini Deep Research prompt for post 2 (Goldman/Kitcher) written (`exchanges/goldman-kitcher-gemini-prompt.md`). Everything marked PROPOSAL is a suggestion for Roger to accept or replace.

## The premise (PROPOSAL)

Philosophy's best-documented disagreements are texts arguing with texts: a claim, a reply, a rejoinder, preserved with page numbers. Each post reads one exchange as an exercise in algorithmacy. In the opening of the published post, Roger puts the idea this way: algorithmacy is a new way of navigating the world, in the same way literacy became one, and handing someone a text and saying "read it" is the old way. The post then tells the Longino/Kitcher exchange for a general reader and asks what a text is once it is no longer simply read. Every later post repeats the move with a different exchange.

One line for a series blurb: *Two philosophers, one issue, one argument. Read it the way you now read everything: with a model in the loop.*

Working series titles (PROPOSAL; none is chosen):

1. **Rejoinders**: names the form, a reply to a reply.
2. **Both Sides of the Page**: names the symmetry that makes these exchanges usable.
3. **Read the Reply First**: a rule for the reader, and a nod to the intro's instruction to run the text through an LLM.

## Audience

General readers of Roger's Substack who are curious and educated but not philosophers: people who work with AI systems, organizations, or platforms. The model post defines every term on first use (underdetermination, veritism, tacit knowledge) and uses everyday examples (footprints in mud, a London Underground map). The series keeps that register.

## Cadence (PROPOSAL)

One post every two weeks. The first six, in the order proposed in [`TRACKER.md`](TRACKER.md), would run about twelve weeks. All 22 would take about ten months. Exchanges with only two papers (Strawson/Russell, Hart/Fuller, Bloor/Lynch, Habermas/Rawls) can run shorter than the model's 4,471 words; Roger decides whether the series keeps one length.

## How a post is built

1. Pick the next row in [`TRACKER.md`](TRACKER.md) and set it to Researching.
2. Open the exchange file in [`exchanges/`](exchanges/): verified citations, what is at stake, where to get the papers, open questions.
3. Get the papers themselves. The exchange files list sources; several are paywalled and a few need interlibrary loan (Glyph 1 for Searle's reply).
4. Resolve the exchange file's open questions by reading the texts. Do not paraphrase a position from a secondary summary.
5. Draft from [`TEMPLATE.md`](TEMPLATE.md), section by section, against the word targets.
6. Check every attribution against the paper it names. Add a References section in APA 7. Set the row to Citation-checked.
7. Roger revises and posts it himself. Nothing in this repo posts to Substack.
8. Set the row to Published, add the Substack URL to the row in `TRACKER.md` and `tracker.csv`, and open a pull request.

## Files

| file | what it is |
|---|---|
| [`TEMPLATE.md`](TEMPLATE.md) | the post template derived from the Longino/Kitcher post, with word targets and style rules |
| [`TRACKER.md`](TRACKER.md), [`tracker.csv`](tracker.csv) | one row per exchange, proposed order for the first six posts |
| [`exchanges/`](exchanges/) | one file per exchange, with verified citations |
| [`longino-kitcher/`](longino-kitcher/) | the published model post (text and HTML) and its verified citations |
| [`CITATION_CHECK.md`](CITATION_CHECK.md) | every correction and open item against the pasted list the series started from |

## Where this sits in the repo

Series with a Substack companion live under [`../`](../) (see [`../hegel_coordination/`](../hegel_coordination/) and [`../triad_thinkers/`](../triad_thinkers/)). Posts about lab experiments live in `substack/experiments/` (on `contrib`) and are a different thing. This series cites no lab numbers, so nothing here registers in `ci/reproduce.json`.

## Decisions for Roger

1. A series title (three options above).
2. Whether every post gets a References section. The model post has none (see [`TEMPLATE.md`](TEMPLATE.md)).
3. One length for all posts, or a shorter form for two-paper exchanges.
4. Where post drafts live. Suggested: `posts/<exchange-id>.md` in this folder, as in the other series.
5. Whether the closing "exercise" prompt (a line inviting the reader to run the post through an LLM) becomes a fixed part of the format. The model post does this in its intro, not at the end.
6. Accept or replace the one-line angle for each exchange in the tracker.

## Two things found in the model post

- The published HTML has seven garbled em dashes ("â€”") and one garbled name ("FernÃ¡ndez Pinto"). The real dashes also break the no-em-dash rule. The copy in [`longino-kitcher/`](longino-kitcher/) is corrected; the live post needs the same edit.
- The post's claims about later scholars and several quotations were not checked against their sources. Only the four 2002 papers and three book years were. See [`longino-kitcher/CITATIONS.md`](longino-kitcher/CITATIONS.md).
