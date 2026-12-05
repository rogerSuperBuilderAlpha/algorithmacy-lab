# Run 8 (`dxda-lib-2026-12f`): brief for card writers (S5) and verifiers (S6)

Lead (Claude Fable 5.2), 2026-12-05. Every writer and verifier reads this file first. The lead's message
names your batch: keys, facets and claim tags.

## Guards (binding on every agent in the run)

1. Nothing from model memory. A fact enters a card only if you saw it today in the source file or in the saved
   database record.
2. Every quotation carries a locator.
3. Unverified items are labelled as such.
4. Nothing from a card enters a draft until the lead has checked the card by hand against its source. You
   write research notes, not paper prose.

Also: no git commands. Do not run `tools/build_index.py`, `tools/quote_check.py`, `tools/check_dois.py` or
`tools/search.py`. Edit only the cards in your batch. Write no PDF, HTML or text layer under the repository.
Never get round a paywall, bot wall or CAPTCHA. Put no personal name, email or project name in a request to an
outside service.

## Read before writing

- `library/README.md`: frontmatter, body sections, rules 1–10.
- `library/RUN8_S0.md` §2: the thirteen issues (`q0`–`q12`), each with answer A and rival answer B.
- Your facet's section in `library/FACETS_8_A.md` (F30–F33) or `library/FACETS_8_B.md` (F34–F36).
- `library/cards/pinhanez2017design.md`: the model card.

## Sources

Each key has a folder `~/iit-playground/dxd_animation_local/pdfs/<key>/` holding the copy, its text layer
`<key>.txt`, `provenance.txt` and, where one exists, `crossref.json`. Recompute the sha256 of the file you
read (`shasum -a 256`) and give it in `object_read`. If a PDF is set in two columns, make a reading-order layer
in the same local folder (`pdftotext -raw <key>.pdf <key>.ro.txt`) and match quotations against it.

Locators:
- **PDF article:** printed page number, with the PDF page in brackets when the two differ.
- **Book or chapter read in the browser:** the `[p. N]` mark that precedes the passage in the text layer.
  Say in the Loci note that the marks are the e-book's page anchors, unchecked against print.
- **Web page:** the nearest heading, or the paragraph's first five words; give the speaker.

## Frontmatter for run 8

- `facets`: from F30–F36. `claims`: from q0–q12, only those the source bears on.
- `type`: `web` for trade press and interviews; `book` or `chapter` for the books.
- `read_depth`: `full_text` only if you read the whole work; a book read by chapters is `partial`, and the
  card lists the parts read and the parts not held.
- `verified: pending`; `prior_cards: []` unless the lead's message gives one; `status: candidate`;
  `added: 2026-12-05`; `run: dxda-lib-2026-12f`.
- `apa`: built from the record or the page. For a web page: author, full date, title, site, URL.

## Body

Follow the README's sections in order. Three additions for this run:

1. **Testimony is labelled.** A card of `type: web` opens "What it argues" with "**Testimony** (trade press)"
   or "**Testimony** (published interview)". It separates the journalist's sentences from the practitioner's
   quoted words, and every locus names the speaker. Say what the piece was published to promote.
2. **Each claim bullet names the answer and the chain link.** In "What the paper uses it for", one bullet per
   claim tag says whether the source supports answer A, rival answer B, or neither, and which link it
   covers: puppet theatre (PT), stop motion (SM) or AI. A source about puppets that says nothing about AI
   covers one link only; say so. If the use stretches the source, say so.
3. **Look for what cuts against the restart.** R34 holds that AI interaction is opaque, co-optive and triadic
   and that stop-motion animators are expert at such conditions. Record, with loci, any passage that says
   otherwise: the animator sees and corrects the shot (previews, frame grabbers, digital clean-up); the
   animator answers to nobody; the audience never forgets the puppet is made; the craft is ordinary film
   production. Put these under the relevant claim bullet and again under Caution.

Loci: 8 to 16 verbatim quotations a card, up to 25 for a book; at least one for every claim tag used. Inner
double quotation marks become single, and the card says so. Quote only as much as the claim needs.

Caution: what the copy lacks, promotional context, dates, anything the lead must decide.

## Verifiers (S6)

You are not the writer. For each card: recompute the sha256; check the `apa` string against the record or the
page; find every locus in the text layer and check its locator and speaker; check that `read_depth` is honest;
check each claim bullet against the loci it rests on, and say where a bullet claims more than the source.
Correct plain errors in the card and record each change. Append `## Verification` (date, "S6 verifier, not the
writer", verdict: verified, corrected or unverifiable; what you checked; what you changed) and set `verified`
and `verified_against` in the frontmatter.

## Report back (under 200 words)

One line a card: key, read depth, number of loci, and the single finding the lead most needs. Then anything
that needs the lead's decision.
