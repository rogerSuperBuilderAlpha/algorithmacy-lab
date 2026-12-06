# Triage, run 8, part A: F30 and F31

> **[Drafted by Claude (Opus 5.5 subagent), 2026-12-05; run `dxda-lib-2026-12f`, stage S3 triage, facets F30 and
> F31 only.]** This is a check for misses: what the F30 and F31 searches returned that the run does not hold and
> that could change a verdict on q1–q4 (`RUN8_S0.md` §2). It holds no card prose and no manuscript prose. Every
> work below came back today as a record: a line of `search/F30.jsonl` or `search/F31.jsonl` (cited as `F30:n`,
> the line number), a held card in `cards/`, or an API lookup I ran today (Crossref, OpenAlex, arXiv; two
> extra registries, DataCite and HAL, are named where used). I list nothing from memory. **Labels.** "Abstract"
> means I read the abstract in the named record and field and nothing else. "Title only" means no record
> carried an abstract. "Chapter opening" means the OpenAlex `abstract_inverted_index` holds the first lines of
> the chapter, not an abstract. Words in quotation marks are the record's, with the record and field named.
> What a work would do to a verdict is my reading, not the source's, and is marked [unconfirmed]. I read no
> work in full, downloaded no PDF, saved nothing under the repository, and passed no bot wall. I checked each
> proposed key against `cards/` and `~/iit-playground/dxd_animation_local/registry.tsv`: none collides.
> Nothing here enters a draft until the lead has checked it by hand.

Run `dxda-lib-2026-12f` · date 2026-12-05 · stage S3 triage · drafted by Claude.

## Counts

| | F30 | F31 |
|---|---|---|
| Lines | 262 | 227 |
| Crossref | 152 | 138 |
| arXiv | 72 | 68 |
| Semantic Scholar | 38 | 21 |
| OpenAlex | 0 | 0 |
| Distinct titles (lower-cased) | 240 | 210 |
| On topic by title (lines) | 133 | 85 |
| On topic among arXiv lines | 1 (`F30:76`, Abdrashitov et al.) | 1 (`F31:38`, same paper) |
| `in_registry` set | 2 (both `purves2014stopmotion`) | 0 |

Across both files there are 443 distinct ids and 407 distinct titles. "On topic" means the title concerns stop
motion, puppet or character animation practice, or the drawn/computer/stop-motion contrast that q3 needs. Many
on-topic lines are chapters of a handful of books, so the count of distinct on-topic **works** is much smaller:
about 45. The books are Purves 2008/2012 and 2014, Gasek 2012/2017/2025, Shaw 2008/2012/2017, Walsh 2019,
Sawicki 2010/2012, Giesen & Khan 2017, Ruddell & Ward 2019 and the *Coraline* and *Aardman Animations* volumes.

`SEARCH_LOG.md` (sections "F30 — API searches, 2026-12-05" and "F31 — API searches, 2026-12-05") logs 20
Crossref and 10 arXiv hits for every query. That makes 180 Crossref and 90 arXiv per facet, against 152/138 and
72/68 in the jsonl files. The jsonl files seem to drop repeated ids across queries. I did not check the tool.

Lines by query (on topic / all):

| Facet | Query | On topic / lines |
|---|---|---|
| F30 | stop-motion animator interview performance puppet acting frame by frame | 20 / 30 |
| F30 | Barry Purves stop motion performance animator | 29 / 50 |
| F30 | Laika Wildwood Travis Knight stop-motion animators interview | 8 / 28 |
| F30 | Clyde Henry Productions Lavis Szczerbowski stop-motion puppets interview | 16 / 24 |
| F30 | stop-motion practitioner account making puppet appear alive | 3 / 13 |
| F30 | practice-based research stop-motion animation process reflection | 14 / 26 |
| F30 | stop-motion animators believability character performance audience | 15 / 39 |
| F30 | stop-motion making-of promotional discourse studio publicity critique (rival) | 13 / 28 |
| F30 | animation acting invisible technique audience forgets animator (rival) | 15 / 24 |
| F31 | stop-motion animation materiality handmade trace animator's hand | 26 / 47 |
| F31 | replacement animation faces 3D printing Laika Coraline | 5 / 28 |
| F31 | stop motion versus computer animation texture tactile audience perception | 11 / 26 |
| F31 | indexicality photography stop-motion animation real objects | 3 / 7 |
| F31 | cel animation drawn animation versus stop motion medium specificity | 5 / 10 |
| F31 | The Proud Family animation production Jambalaya Studio 2D | 1 / 26 |
| F31 | hybrid stop motion digital visual effects Laika no longer stop motion (rival) | 9 / 26 |
| F31 | digital cinema all cinema is animation medium specificity collapse (rival) | 10 / 29 |
| F31 | virtual production stop-motion digital tools convergence (rival) | 15 / 28 |

The seed queries returned little on the seeds themselves. The Laika query returned three Laika SIGGRAPH talks
(`F30:81–83`) and one German-language study of Laika's films (`F30:84`). The Clyde Henry query returned
nothing on Lavis or Szczerbowski: its 16 on-topic lines are chapters of Purves 2014 and Sawicki, plus two
SIGGRAPH sketches. The *Proud Family* query returned nothing on the show. Its one on-topic line is a dictionary
entry on Aardman (`F31:127`). So the search does not settle the show's technique, which stays open as
`RUN8_S0.md` §4 left it.

## Failures

- **OpenAlex** returned HTTP 429 on all 18 F30/F31 queries at S2 (`SEARCH_LOG.md`, both sections). For my own
  lookups, OpenAlex answered 35 single-DOI requests today. Then its search endpoint refused a title search
  with "Insufficient budget … resets at midnight UTC". I did not register for a key, because that needs an
  email address.
- **Semantic Scholar** returned HTTP 429 on 7 of 9 F30 queries (it answered "Barry Purves…" with 20 hits and
  "…believability…" with 20) and on 6 of 9 F31 queries (it answered "…materiality…" with 17, "…versus computer
  animation…" with 1 and "cel animation…" with 3). My three attempts today to fetch two Semantic Scholar-only
  records, with waits between them (Howell 2014, `F31:24`; Strood 2016, `F31:21`), all got 429. Both stay
  title only.
- **Unpaywall** was not used, because its API requires an email parameter. Open-access status below comes
  from the OpenAlex `open_access` field of each record. Where OpenAlex was not reached, the status is marked
  "not checked".
- **Crossref** returned 404 for 10.25904/1912/5 (Linhart 2020), which is a DataCite DOI. I confirmed it in
  OpenAlex and in the DataCite API. DataCite is outside the brief's list of APIs, so I name it as extra. I used
  the HAL API once to date Lepot's thesis, also outside the list.
- arXiv contributed 140 lines across both facets, and 2 of them (the same paper twice) are on topic.

## Rival tally

The plan asks how many on-topic hits each rival query returned against the non-rival queries. It also asks
whether the hits bear on the rival answer itself.

| Facet | Rival query | On topic | Non-rival mean on topic per query | Hits that bear on the rival answer itself |
|---|---|---|---|---|
| F30 | making-of promotional discourse (rival 1: testimony is promotional) | 13 / 28 | 15.0 (105 over 7 queries) | **0.** The on-topic lines are *Coraline*-volume chapters, Walsh, Gadassik, Lepot's thesis and Meir on Aardman's studio partners. No title addresses making-of or publicity as discourse. The four "promotional" titles (`F30:211, 217, 226, 227`) are about maritime exhibitions and corporate video. |
| F30 | acting invisible technique (rival 2: hide the making) | 15 / 24 | 15.0 | **1 by title:** Guzmán, "Acting as an Invisible Force in Animation" (`F30:250`, 2018, no record read). The rest are Giesen & Khan interview chapters and *Fundamentals of Animation* "animator as …" chapters, which bear on q1 rather than q2. |
| F31 | hybrid Laika (rival: no longer stop motion) | 9 / 26 | 8.5 (51 over 6 queries) | **4:** Brummelman et al. 2023 and Fermelis 2024 (Laika digital fabrication, `F31:145, 152`), Gasek's "Collage (The Digital Advantage)" (`F31:155`), Sawicki's "Stop Motion" chapter in *Filming the Fantastic* (`F31:146–148`). |
| F31 | digital cinema is animation (rival: medium specificity collapses) | 10 / 29 | 8.5 | **4 by title:** Telotte 2010, "Digital Effects Animation and the New Hybrid Cinema" (`F31:185`); Lamarre 2006 (`F31:174`); Gaudreault & Marion, *The End of Cinema?* (`F31:176, 181, 183, 186`); Takahashi 2019 on medium specificity (`F31:172`). None of them mentions stop motion in its title. |
| F31 | virtual production convergence (rival) | 15 / 28 | 8.5 | **4:** Gray et al. 2025 (Aardman VP R&D, `F31:204`), Holliday 2019 on Aardman's "digital thumbprint" (`F31:216`), Choi & Ok 2026 on generative-AI "stop-motion style" (`F31:208`), Weng 2022 (`F31:215`). |

In F30 the rival queries did as well as the others, but they found the same practice literature rather than
work on the rival claim. Neither rival answer for q1 or q2 gained a source from the search. In F31 the rival
queries did better than the non-rival mean. The rival answer to q3 (digital workflows erased the difference)
gained sources: one Aardman R&D talk and one chapter on Aardman, two Laika fabrication talks, and one study of
an AI-made stop-motion look.

## Ranked misses

Issue tags follow `RUN8_S0.md` §2. Priority class (i)–(v) follows the brief. Every DOI or ISBN was confirmed
today in the record named in the "what the record says" column. All rows are not held in `cards/` and not in
the registry.

| rank | proposed key | DOI / ISBN | type | issue, class | what the record says (record, field) | depth read | open access | why it could change a verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | `sawicki2012animating` | 10.4324/9780080959405; ISBN 9780080959405 (Routledge 2012). First issued by Elsevier/Focal: chapter "Animate Puppets", 10.1016/b978-0-240-81219-9.00005-2, ISBN 9780240812199, 2010 | book (software manual) | q4, (ii) | "Gone are the days of stop motion guesswork and waiting to see the finalized result of your meticulous, labor intensive animations" (OpenAlex, abstract). With the software, animators can "Re-visualize stop motion character movements, graph these movements and composite characters" (same field). Hits `F30:110, 113`; `F31:112, 113`. | Abstract | Closed (OpenAlex `oa_status` "closed") | The run has no dated source for frame-grabber software. Gasek's card gives one animator's before and after, and Owen dates video assist to "the 1990s" in an aside (`owen2021world`, p. 136). A capture-software manual from 2010 would anchor the lead's reading of q4 (assisted) in a named tool and date. It may also show whether a captured frame can be deleted and reshot during a shot, which bears on "cannot be rewound" [unconfirmed; the abstract does not say]. |
| 2 | `giesen2017stop` | Book 10.4324/9781315155036, ISBN 9781315155036. Chapters "The Stop-Motion Animator and VFX Director" 10.4324/9781315155036-51; "The German Puppet Animator" -65; "The Experimental Stop-Frame Animator" -68 | book, interview chapters | q1, q2, (i) | Book: "Through exhaustive research and interviews with people ranging from the late Ray Harryhausen, Jim Danforth, Joe Letteri, and Bruno Bozzetto" (OpenAlex, abstract of 10.4324/9781315155036). Ch. -51 is on "Jim Danforth (born in 1940) … one of the leading traditional American stop-motion animators" (OpenAlex, chapter opening). Ch. -65 is on Heinrich Sabl, a puppetry-trained stop-motion maker (OpenAlex, chapter opening). Hits `F30:239–247`; `F31:8–9`. | Abstract (book); chapter opening (-51, -65); title only (-68) | Closed | Q1 needs strategies "attested by more than one animator". Interviews with several stop-motion animators about acting would test that directly, against the run's current base of Purves, Gasek and Shaw (practitioner handbooks) and two seeds. The book is also a rival-2 hit for q2 (animation as acting) [unconfirmed]. |
| 3 | `gasek2025frame` (upgrade of `gasek2013frame`, 3rd ed.) | 10.1201/9781003509790; ISBN 9781003509790. Chapters "Post-production Techniques" by Andrew Sonntag, 10.1201/9781003509790-14; "Artist Critique: Tom Gasek", -17 | book (edition), guest chapter | q4, q1, (i), (ii) | Crossref, title and author fields only. The held card says "The 'Artist Critique' chapters that `FACETS_8_A.md` names belong to the 2025 edition, which was not read" (`gasek2013frame`, line 73). Hits `F30:2, 4, 8, 9, 16, 20`; `F31:103`. | Title only | Not checked (OpenAlex budget gone) | A guest chapter on post-production in a 2025 practice book is the likeliest place in these results to say what digital clean-up can and cannot repair after a shot. That is the second half of the lead's q4 reading. The "Artist Critique" chapters may add testimony for q1 [unconfirmed]. |
| 4 | `linhart2020how` | 10.25904/1912/5 (DataCite; Griffith University) | practice-based thesis (exegesis + film) | q3, q4, (i) | "many current big budget stop-motion features utilise digital technology for seamless high production values at the expense of stop-motion's particular charm and idiosyncrasies"; a balance can be struck so that "its emphasis on materials and tactility, on real-world space and lighting, and on signature performances" is "enhanced rather than compromised by digital processes" (OpenAlex, abstract; same text in DataCite `descriptions`). Hit `F30:57`. | Abstract | OA, green (OpenAlex) | A maker's own account of balancing digital processes against stop-motion features within one production. For q3 it names candidate properties and claims digital work erodes them, which sits between answers A and B [unconfirmed]. Readable today. |
| 5 | `holliday2019between` | 10.5040/9781350130319.ch-015; ISBN 9781350130319 (also 9781350114555, 9781350130296) | book chapter | q3, (iv), (v) | Title: "Between Plasticine and Pixel: Aardman's Digital Thumbprint", in *Aardman Animations* (Bloomsbury Academic 2019) (Crossref). Hit `F31:216`. | Title only | Closed | It is the one scholarly chapter in the results on how a stop-motion studio's handmade mark survives digital work. It is the scholarly counterpart to `livingstone2025virtual` (Aardman, full text, held). It could decide whether q3's "the hand's trace" is a property or a brand [unconfirmed]. |
| 6 | `holliday2018pixar` | 10.3366/EDINBURGH/9781474427883.003.0007; ISBN 9781474427883 | book chapter | q3, q2, (iv) | Computer-animated film "cross-pollinates stop-frame techniques with those associated with marionette theatre"; "puppet-like forms of acting holds the computer-animated film distinct from performances in popular Hollywood cinema achieved through stop-motion frame-by-frame techniques and traditional hand-drawn methods" (Crossref, abstract). Hit `F30:66`. | Abstract | Closed | **Against q3-A.** The abstract claims puppet-like performance for computer animation and separates it from stop-motion performance. If that holds, "the puppet" is not what makes stop motion the right model [unconfirmed]. |
| 7 | `choi2026study` | 10.9728/dcs.2026.27.10.3075 | article (qualitative case study) | q3, q4, AI link, (iv) | A "stop-motion style animation produced with multiple generative AI tools"; temporal consistency managed by "treating unintended deformation as a generation error subject to selection and regeneration"; the director "selected and modified generated outputs" (OpenAlex, abstract). Hit `F31:208`. | Abstract | OA, hybrid (OpenAlex) | The stop-motion look without one-way shooting: a bad frame is regenerated, not lived with. For q3 this cuts against answer A if the property is visual. It supports answer A if the property is the process [unconfirmed]. For q4 it marks the AI case as the one where the output **can** be undone, which sharpens the lead's "cannot be rewound" as the contrast. It also bears on F36 (q11). |
| 8 | `lepot2021nouvelle` | Thesis, HAL tel-03339003, Université Panthéon-Sorbonne Paris I, defended 2021 (HAL); DOI 10.70675/5dba3ba5z3ce7z4d73z91dezd8b53932159e (Crossref, no year) | doctoral thesis (French) | q3, q4, q1, (iv) | Stop motion "instaure un rapport étroit entre un effort de créativité lié à une capacité cognitive (visualisation mentale) et la création qui en découle (visualisation de simulations sur écran)" (Crossref, abstract). The thesis claims a "spécificité du stop motion" (title). Hit `F30:225`. | Abstract | OA, green (OpenAlex; HAL `openAccess_bool` true) | The run holds Lepot 2023 (`lepot2023understanding`) but not the thesis that argues stop motion's specificity at length. For q3 it is the strongest case for answer A in the results. For q4 its pairing of mental visualisation with on-screen simulation may say what the screen shows the animator and what it does not [unconfirmed]. |
| 9 | `sergeant2019crafted` | 10.1007/978-3-030-13943-8_8; ISBN 9783030139421, 9783030139438 | book chapter | q2, q3 | Title: "Crafted Wonder: The Puppet's Place Within Popular Special Effects Reception", in *The Crafty Animator* (Crossref). Hit `F31:12`. | Title only | Closed | It is the only title in either file about audience **reception** of the puppet, which is what q2 asks. It is in the same volume as the four owed chapters (Hosea, Husbands, Kirkland, MacKinnon), so one loan serves five [unconfirmed]. |
| 10 | `meir2019from` | 10.5040/9781350130319.ch-005; ISBN 9781350130319 | book chapter | q5 (and q4 by way of who approves), (iii), (v) | Title: "From Europe to Hollywood and Back Again: Aardman and Its Studio Partners", in *Aardman Animations* (Crossref). Hit `F30:228`. | Title only | Closed | It is the only production or industry study of a stop-motion studio in the results. Q5 asks what binds the animator to another party (studio, client, schedule) [unconfirmed]. It is in the same volume as row 5. |

**Reserve (record seen; not ranked).**
- Gray, Bolotova, Ling & Cresdee 2025, "Digital Meets Handmade: Can VP enhance stop-motion?", 10.1145/3721239.3734092. An Aardman R&D initiative using "real-time tools, digital twins, and a cross platform XR sandbox" (OpenAlex, abstract; closed). It likely duplicates `livingstone2025virtual`.
- Abdrashitov, Jacobson & Singh 2019, arXiv:1907.10163. Computes a "library of replacement parts and per-animation-frame assignment" from a computer animation, with results "critiqued by a professional animator" (arXiv, summary; OA). It shows that the facial performance of a printed-face shot is authored and revisable in software **before** shooting.
- Brummelman, Craney & Stringer 2023, 10.1145/3587421.3595453: LAIKA "integrated digital design methods into its traditional puppet fabrication process" (OpenAlex, abstract; OA bronze).
- Henrie 2025, 10.1145/3721239.3734073: *Wildwood* puppets via "CG-assisted silicone casting" (OpenAlex, abstract; closed).
- Shadbolt 2013, 10.64864/02a24d08-9255-4ebe-bc9b-7c5bdbefa998, on "digital photorealism" against stop motion in *King Kong* and Gondry (OpenAlex, abstract; OA diamond, CC BY).
- Walsh 2019, *Stop Motion Filmmaking*, 10.5040/9781474268066. Its "Production" and "Post-production" chapters are title only; closed.
- Howell 2014, "Investigating how computational tools can improve the production process of stop-motion animation" (`F31:24`, Semantic Scholar only). Title only; the lookup failed. It is the one title in the results that promises tools against production, which is class (ii).
- Gadassik 2015, *Discourse*, 10.13110/discourse.37.3.0269 (chapter opening only; closed).
- Teh, Perumal & Abdul Hamid 2023, 10.33093/ijcm.2023.4.2.2 (OA diamond). The abstract describes analysis of published examples, not a measurement of audiences, so it does not settle q2.
- Telotte 2010, 10.5810/kentucky/9780813125862.003.0011 (title only).
- Giesen & Bendazzi 2018, "The Stop-Motion Chronicles", 10.1201/9781351209311-11 (title only).
- Yekti 2017, 10.1166/asl.2017.7289: "visual tactility" of 3D printing in stop motion (OpenAlex, abstract; closed).
- Nah 2016, 10.14400/jdc.2016.14.11.489, on Bardin's films (abstract; OA diamond).
- Budach et al. 2020, 10.4324/9780429491702-10, students' stop-frame making (abstract; OA green). An education case.
- Werner 2018, 10.54717/kidsmedia.8.1.2018.3. The abstract is about rites of passage in Laika's four films and quotes Knight's maxim "We want to make movies that matter" (Crossref, abstract). It does not bear on q1–q4.

## Does any hit cut against the lead's reading of q3 or q4?

**q4.** The lead reads digital preview and clean-up as ordinary practice: "blind" shooting belongs to the film
era, and what remains is that a shot cannot be rewound. **No record seen today cuts against that reading.**
The one record that speaks to it supports it. Sawicki's abstract says that with capture software "Gone are the
days of stop motion guesswork and waiting to see the finalized result" (OpenAlex, abstract of
10.4324/9780080959405). Two records speak to undoing, and neither is about the animator's shot. Choi & Ok
describe regeneration in an AI pipeline that imitates stop motion. Abdrashitov et al. move part of the facial
performance into software before the shoot. I saw no record on whether a capture tool lets the animator
delete and reshoot frames during a shot. That is the one question that could narrow "cannot be rewound". The
places to read for it are Sawicki (row 1) and the Gasek 2025 post-production chapter (row 3). This is
my question, not a finding.

**q3.** Two records cut against answer A, both read at abstract depth only. Holliday 2018 (row 6) claims
puppet-like performance for **computer** animation. Choi & Ok 2026 (row 7) produce the stop-motion look
without stop-motion shooting. Lepot's thesis (row 8) and Linhart (row 4) argue for stop motion's own features.
Linhart concedes that big-budget features trade them away for digital polish. None of this is a verdict;
`RUN8_S0.md` already marks q3 as needing Roger's ruling.

## Works that only duplicate what is held

Duplicates of held cards: the Purves 2008 Elsevier chapters (`F30:31–49`, `F31:149, 160, 202`; same book as
`purves2012stop`); the Shaw 2008/2012/2017 chapters, including the Teresa Drilling masterclass
(`shaw2017stop`); the Gasek 2012/2017 chapters (`gasek2013frame`); the *Coraline*-volume items
(`mihailova2021armatures`, `mihailova2021coraline`, `torre2021replacing`). Shadbolt's chapter `F30:216` is
quoted in `mihailova2021coraline` at p. 10 but not held. Already owed or known: Purves 2014 chapters
(`F30:109–125`); Gambrell 2011 (`F30:148`); Hosea, Husbands, Kirkland and MacKinnon 2019
(`F31:1–3, 11`); Darlington 2018 (`F31:26`); Lepot 2023 (`F31:22`, held); Lepot 2013 (`F30:147`).

## What the lead should card if capacity allows (at most 3)

1. **`sawicki2012animating`**, for q4. It is the only class (ii) record with substance and would date the
   tool. It is closed, so the copy has to come through the Bentley e-book route. If no copy can be had today,
   take row 4 in its place.
2. **`giesen2017stop`**, two or three interview chapters, for q1's "more than one animator" test. Closed.
3. **`linhart2020how`**, for q3 and q4 in a maker's own words. It is open access and can be read today.

If one slot must go to a q3 counter-case instead, take `holliday2018pixar` (closed) or `choi2026study` (OA).
Lepot 2021 is OA but in French and long. It suits an upgrade note on `lepot2023understanding` better than a
new card.

## What should go to the loan list

- Sawicki 2010/2012, *Animating with Stop Motion Pro*, if not on the Bentley e-book shelf.
- Giesen & Khan 2017, *Acting and Character Animation*.
- *Aardman Animations* (Bloomsbury 2019, ISBN 9781350130319), for Holliday 2019 and Meir 2019 together.
- Ruddell & Ward (eds) 2019, *The Crafty Animator* (ISBN 9783030139421). Sergeant's chapter joins the four
  chapters already owed.
- Holliday 2018, *The Computer-Animated Film* (ISBN 9781474427883), chapter "Pixar, Performance and Puppets".
- Gasek 2025, *Frame-By-Frame Stop Motion*, 3rd ed. (ISBN 9781003509790), for Sonntag's post-production chapter
  and the "Artist Critique" chapters.
- Walsh 2019, *Stop Motion Filmmaking* (ISBN 9781474268066), if the production chapters are wanted.
- Howell 2014: the record needs resolving first (Semantic Scholar only; lookups failed).

## Open items

1. Rerun OpenAlex for the 18 F30/F31 queries after 00:00 UTC on 2026-12-06. Rerun Semantic Scholar for the 13
   failed queries and for Howell 2014 and Strood 2016.
2. The repository's `CLAUDE.md` asks each session to branch, commit and push. My brief says no git. I followed
   the brief, and nothing here is committed.
3. **Quote check.** I listed the 37 quoted strings that come from records, titles or cards. I searched for
   each one, after normalising quotation marks, dashes and case, in these sources: the Crossref, DataCite and
   arXiv records fetched today, the third batch of OpenAlex records (saved in scratch), `cards/gasek2013frame.md`,
   `cards/owen2021world.md`, `RUN8_S0.md` and the two jsonl files. 33 matched. The 4 misses (Danforth's chapter
   opening, Gray et al., Brummelman et al., Henrie) are in OpenAlex records from my first two batches. My
   scratch file for those batches was overwritten, and OpenAlex then refused further requests. I compared those
   4 by eye with the API output shown in this session, and they match, the Danforth one with my ellipsis. The
   check shows that each quotation is in a record. It does not show that an abstract is a fair account of its
   work.
4. **Not done.** No full text read, no PDF fetched, no card written. Howell 2014 and Strood 2016 are unresolved.
   The OA status of Gasek 2025 was not checked.
