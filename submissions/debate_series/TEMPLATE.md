# Post template, derived from "Are texts knowledge?"

Derived from the published Longino/Kitcher post (https://rogerhuntphdcand.substack.com/p/are-texts-knowledge), full text in [`longino-kitcher/SOURCE_POST.md`](longino-kitcher/SOURCE_POST.md). Section order, headings, and word counts below are measured from that post (4,471 words by Substack's count). The "proposed departures" at the end are suggestions, not features of the model.

## Format of the model post

- **Title:** a short question naming the shared topic, not the two philosophers. "Are texts knowledge?" Pattern: *a question both thinkers answer differently.*
- **Subtitle:** none set. The Substack description field carries the first sentence of the intro.
- **Length:** 4,471 words.
- **Body voice:** third person, plain, explanatory. Terms are bolded and glossed in the sentence that introduces them. Examples are everyday (footprints in mud, a subway map, two methods to cure a disease).
- **Citations in the model:** inline, by author and book title and year ("*The Advancement of Science* (1993)"), with no reference list. Scholars are often named in the sentence ("Philosopher Sabina Leonelli shows..."). The series standard below differs.
- **Visual:** one five-row, two-column comparison table in the middle.

## Section by section

| # | section | words | what it does | model heading or text |
|---|---|---|---|---|
| 1 | Algorithmacy frame | 160 | Roger's own voice, in a blockquote, first person. States the algorithmacy claim, the literacy analogy and a joke, names the debate, and tells the reader how to use the post: put it through an LLM, add your contribution, document it, go do something. | "Algorithmacy is a new way of navigating the world, in the same way literacy became a new way of navigating the world..." |
| 2 | Thesis line | 35 | One bolded sentence: what the two agree on and where they split. | "Two philosophers of science agree that no book or journal article ever settles the truth for good, yet they disagree deeply on what makes science trustworthy." |
| 3 | Hook and stakes | 225 | An everyday scene (a breakthrough arrives as a paper). Both thinkers reject the common picture. They also reject the opposite extreme. Then name the real disagreement in one paragraph and promise to trace it. | four paragraphs after the thesis line |
| 4 | The picture both reject | 300 | Name the older view (Kitcher's "Legend"), give it in two or three sentences, then three numbered problems with it. | "How the Old Storybook Picture of Science Fell Apart" |
| 5 | Side A | 950 | A heading in the form *Name: their claim as a sentence.* A short intro. Then four numbered subsections, each a claim as its own heading, then a concrete example, a bolded term glossed once, and one contrast with a view the reader might mistake it for. | "Helen Longino: Knowledge Lives in the Conversation, Not on the Page" |
| 6 | Side B | 800 | Same shape as Side A, opening with how B reaches the same verdict from the opposite direction. Three numbered subsections. | "Philip Kitcher: Knowledge Is the Refined Content in Our Public Library" |
| 7 | The exchange | 590 | Say where and when it was published and who wrote what. Then three numbered fault lines, each about 100 to 120 words: A's charge, B's reply, the stake. Then the comparison table. Then one bridge figure who sits between them. | "The 2002 Showdown: Three Fault Lines"; table rows: where does knowledge live, what role does community play, what is a scientific text, how do multiple models relate, where does democracy belong; bridge: Hugh Lacey |
| 8 | Friction | 330 | Later critics of each side, one sentence per critic, bolded problem name, a named scholar, a concrete failure case. Four for A, two for B in the model. | "Where Both Ideals Run Into Real-World Friction" |
| 9 | Wider chorus | 420 | Five or six other thinkers who converge on the same conclusion from different traditions. Bullet each: name, work and year, one sentence on the claim, one bolded term. | "A Wider Chorus Against the Final Text" |
| 10 | Today | 350 | The algorithmacy section in effect: three numbered present-day developments that put the philosophers' dispute into practice (databases, opaque simulations, living documents), each with a named scholar or product. | "Why Today's Science Is Outgrowing the Static PDF" |
| 11 | What remains | 150 | Two paragraphs. First: what survives the dispute (the shared conclusion). Second: where the two divide, stated plainly in one sentence each, then a one-sentence synthesis. | "What Remains" |

Total about 4,300 words in these blocks, with headings and table making up the 4,471.

## How the model brings in algorithmacy

Only in two places. The opening blockquote (section 1) does the explicit work: the literacy analogy, the three terms intent specification, idempotent interpretation and governance intuition, and the instruction to run the post through an LLM. Section 10 does the implicit work by showing documents becoming live, versioned and machine-checked. The body of the post, sections 3 to 9, stays inside the philosophy. Keep that split: frame at the top, philosophy in the middle, practice near the end.

## Style rules (Roger's, for the series)

1. **Claim-first sentences.** Open each paragraph with its claim. Put the evidence after.
2. **APA 7 citations at the end of the sentence, in parentheses. No author-leading.** Write "Observation is theory-laden (Hanson, 1958)." Do not write "Hanson (1958) argues that." The model post names scholars in the sentence; the series does not.
3. **No em dashes.** Use a period, a comma, or parentheses. (The model post's live HTML carries seven broken ones.)
4. **No AI slop.** No "not X, it's Y" pivots. No "it's worth noting" or "let's unpack." No rhetorical-question stacks. No summary aphorism at the end of a paragraph. No triads used only for cadence. No hedging filler. Name the actor and use the active voice.
5. **Gloss on first use.** Bold the term and define it in the same sentence.
6. **One example per abstraction.** Every abstract claim touches a concrete case.
7. **Quote only from the text itself, with the page.** A quotation that comes from a secondary source is labeled as such or dropped.

Note on conflict. The repo's house style in [`../../CLAUDE.md`](../../CLAUDE.md) says to keep citations off the ends of sentences (end-focus) and to put the scholar in subject position. That rule governs repo manuscripts. These Substack posts follow rule 2 above as Roger specified. Do not apply the repo rule to the posts or the post rule to repo manuscripts.

## Proposed departures from the model (PROPOSAL)

- **A References section in APA 7** at the end of every post, drawn from the exchange file's verified citations. The model has none, and the audit that produced this folder found that several pasted citations were wrong or incomplete.
- **A closing exercise block** of three lines: one prompt to run the post through an LLM, one question to answer in the comments, one pointer to the next exchange. The model puts this idea only in the intro.
- **A fixed sources line** under the title giving the venue, year and DOI of the exchange. The model gives the venue in the middle of the post.

Roger decides which of these apply. The tracker and [`README.md`](README.md) list the open decisions.

## Checklist before a post goes out

- Every paper named is in the exchange file with a VERIFIED status, or the gap is said in the post.
- Every quotation was read in the paper, with its page.
- The three style rules most often broken are clean: no em dashes, no author-leading citations, no stacked "not X, it's Y" pivots.
- The tracker row and `tracker.csv` are updated.
