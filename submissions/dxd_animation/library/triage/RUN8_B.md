# Triage, run 8, part B: F32

> **[Drafted by Claude (Opus 5.5 subagent), 2026-12-05; run `dxda-lib-2026-12f`, stage S3 triage, facet F32
> only.]** This is a check for misses: what the F32 search returned that the run does not hold and that could
> change a verdict on q4 or q5 (`RUN8_S0.md` §2). It holds no card prose and no manuscript prose. Every work
> below came back today as a record: a line of `search/F32.jsonl` (cited as `F32:n`, the line number), a held
> card in `cards/`, or an API lookup I ran today (Crossref, OpenAlex; Semantic Scholar refused). Works found by
> my own Crossref probes, not by F32, are marked "own lookup". I list nothing from memory. **Labels.**
> "Abstract" means I read the abstract in the named record and field and nothing else. "Title only" means no
> record carried an abstract. Words in quotation marks are the record's, with the record and field named. What
> a work would do to a verdict is my reading, not the source's, and is marked [unconfirmed]. I read no work in
> full, downloaded no PDF, saved nothing under the repository except this file, and passed no bot wall. I
> checked each proposed key against `cards/` and `~/iit-playground/dxd_animation_local/registry.tsv`: none
> collides. Nothing here enters a draft until the lead has checked it by hand.

Run `dxda-lib-2026-12f` · date 2026-12-05 · stage S3 triage · drafted by Claude.

## Counts

| | F32 |
|---|---|
| Lines | 248 |
| Crossref | 158 |
| arXiv | 70 |
| Semantic Scholar | 20 (all from one query) |
| OpenAlex | 0 |
| Distinct ids | 248 |
| Distinct titles (lower-cased) | 223 |
| On topic by title (lines) | 111 (Crossref 104, Semantic Scholar 6, arXiv 1) |
| Distinct on-topic titles | 91 |
| `in_registry` set | 1 (`F32:45`, `purves2014stopmotion`) |

"On topic" means the title concerns stop-motion practice or tools (shooting, capture, preview, post-production),
or the work, production or labour of animators and creative workers. The judgement is by title. Many on-topic
lines are chapters of a few books (Purves 2014; Gasek 2012/2017/2025; Shaw 2008/2012/2017; Walsh 2019; the
*Coraline* volume; *The Fundamentals of Animation*; Wu 2017), so the count of distinct on-topic **works** is
much smaller, about 35. The one on-topic arXiv line is Abdrashitov et al. (`F32:21`), already in RUN8_A's
reserve.

`SEARCH_LOG.md` (section "F32 — API searches, 2026-12-05") logs 20 Crossref and 10 arXiv hits for each of the
nine queries: 180 and 90. The jsonl holds 158 and 70, and no id repeats in it, so the tool seems to drop ids
already seen under an earlier query. I did not check the tool. A registry title match also flags three lines
titled "Introduction" (`F32:36, 110, 192`) against `zukindimaggio1990`; these are false matches on a generic
title, and the jsonl rightly leaves `in_registry` empty for them.

Lines by query (on topic / all):

| Query | On topic / lines |
|---|---|
| stop-motion animation shooting straight ahead no undo animator | 17 / 30 |
| frame grabber video assist stop-motion animation history | 16 / 26 |
| stop-motion animator production schedule seconds per week studio | 11 / 24 |
| animation industry labour conditions animators studio control | 9 / 25 |
| production culture animation workers creative labour | 12 / 29 |
| animation director approval dailies animator performance | 17 / 42 |
| digital frame grabber onion skin stop motion animator can review frames (rival) | 11 / 26 |
| digital rig removal post-production stop motion corrections (rival) | 14 / 25 |
| creative labour autonomy animators self-direction studio (rival) | 4 / 21 |

What the q5 queries returned: no title names stop-motion labour, Laika's or Aardman's workforce, quotas, metrics,
unions, crediting disputes or platform work. The labour titles are about Japanese animation (`F32:86, 87, 121`),
Chinese state-studio animation (`F32:85, 88, 97, 106–118`), creative labour in general (`F32:123, 230, 240`) and
higher education (`F32:167`). The "seconds per week" query returned *Coraline*-volume chapters, two Who's Who
entries for Nick Park, and Meir on Aardman's studio partners (`F32:71`, already in RUN8_A).

Gambrell 2011 (10.1386/ap3.1.1.107_1), the one article on the work process of stop motion, is not in `F32.jsonl`.
F30 returned it (`F30:148`, per RUN8_A).

## Failures

- **OpenAlex** returned HTTP 429 on all 9 F32 queries at S2 (`SEARCH_LOG.md`, F32 section). Today it answered
  one batch request of 20 DOIs (19 records came back; Sito 2019, 10.1201/9781351171168-1, did not). Two title
  searches after that were refused: "Insufficient budget … resets at midnight UTC". I did not register for a key.
- **Semantic Scholar** returned HTTP 429 on 8 of 9 F32 queries at S2. It answered only "animation director
  approval dailies animator performance" (20 hits). My two lookups today for the S2-only records
  (Sarfo-Boansi 2014, `F32:172`; Kennedy-Parr 2017, `F32:167`) both got 429. I did not retry. Both stay title only.
- **Crossref** answered every request (35 single-DOI lookups, 7 probe searches). Its relevance search returned
  mostly the F32 corpus again for my probes on stop-motion labour and on outsourcing.
- **Unpaywall** was not used (its API needs an email). Open-access status below comes from the OpenAlex
  `open_access` field; where OpenAlex was not reached the status is "not checked".
- arXiv contributed 70 lines; 1 is on topic.

Because OpenAlex gave nothing and Semantic Scholar almost nothing at S2, the F32 search rests on Crossref. It
cannot show that no labour study of stop motion exists. It shows only that Crossref's relevance ranking did
not surface one for these nine queries.

## Rival tally

Non-rival mean on topic per query: 13.7 (82 over 6 queries).

| Rival query | Answer it serves | On topic | Hits that bear on the rival answer itself |
|---|---|---|---|
| digital frame grabber onion skin … can review frames | q4-B (assisted; can see and redo) | 11 / 26 | **4 works by title**, none new in substance: Gasek, "Massaging Frames in the Edit" (2012, 2017, 2025 editions, `F32:177, 178, 180`); Gasek, "Collage (The Digital Advantage)" (`F32:181, 183`); "Onion Skin", in *Pushing Pixels* (2013, `F32:182`); Springer reference entry "frame grabber" (no date, `F32:184`). Gasek's "Shooting Frame by Frame" (`F32:188`) is the held `gasek2013frame` and already supports q4-B. |
| digital rig removal post-production … corrections | q4-B | 14 / 25 | **5 works:** the post-production chapters of Shaw (2008, 2012, 2017; `F32:68, 203, 204`), Walsh 2019 (`F32:205`) and Gasek 2025 (Sonntag, `F32:206`), all title only; Traldi & Zuanon 2012 (`F32:216`, abstract); Phillips 1997 (`F32:218`, abstract, film post-production in general). |
| creative labour autonomy animators self-direction studio | q5-B (ordinary employment; "co-optive" adds nothing) | 4 / 21 | **0 on animators.** 2 by title on creative labour in general: Holt & Lapenta 2010 (`F32:240`) and Anderson 2019 (`F32:230`). The rest are labour law, education and a folk-recording studio. |

The q4 rival queries did about as well as the others and found the post-production chapters of books the run
already partly holds. The q5 rival query did worst of the nine and found nothing on animators.

## Ranked misses

Issue tags follow `RUN8_S0.md` §2. Every DOI or ISBN was confirmed today in the record named in the "what the
record says" column. No row is held in `cards/` or in the registry, except where a row says "upgrade".

| rank | proposed key | DOI / ISBN | type | issue | what the record says (record, field) | depth read | open access | why it could change a verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | `traldi2012stop` | 10.11606/issn.1982-1689.anagrama.2012.48185 | article (Portuguese), *Anagrama* | q4 | A comparison of three films of "Wallace and Gromit: A Grand Day Out (1989), A Close Shave (1995), e The Curse of the Were-Rabbit (2005)"; production section stresses the "evolução técnica dos equipamentos de apoio e seus benefícios"; post-production "versa sobre o aprimoramento visual do filme, possibilitado pelas tecnologias digitais" (Crossref, abstract; same text in OpenAlex). Hit `F32:216`. | Abstract | OA, diamond (OpenAlex) | The only record in F32 that compares one studio's shooting kit across the film and digital eras. It could date when preview and digital correction reached a major stop-motion studio, which tests the lead's "belongs to the film era" against named films [unconfirmed]. Readable today. |
| 2 | upgrade of `gasek2013frame`: ch. "Massaging Frames in the Edit" | 2012 ch. 10.1016/b978-0-240-81728-6.00002-6 (ISBN 9780240817286); 2017 10.1201/9781315155166-11; 2025 10.1201/9781003509790-15 (ISBN 9781003509790) | book chapter | q4 | 2025 edition: "Pre-production and post-production editing can make all the difference in the refinement of a film" (OpenAlex, abstract of -15). 2012 and 2017: title only (Crossref). Hits `F32:177, 178, 180`. | Abstract (2025); title only (2012, 2017) | Closed (OpenAlex, all three) | The held card read only to ch. 2 (`gasek2013frame`, `object_read`). The lead's q4 residue is "a shot is one continuous performance". A chapter on reworking frames after shooting may show frames dropped, held or re-timed in the edit, which would narrow that residue further [unconfirmed]. Caution: Gasek's subject is pixilation, time-lapse and downshooting, not puppets (`gasek2013frame`, "What it argues"). Same Bentley e-book as the held copy. |
| 3 | upgrade of `shaw2017stop`: ch. "Post-Production" | 2017 10.1201/9781315771366-18; 2012 10.4324/9780080560878-17 (ISBN 9780080560878) | book chapter | q4 | Title only (Crossref). Hits `F32:203, 204` (and 2008, `F32:68`). | Title only | Closed (OpenAlex, 2012 chapter) | The held card says "The card's q4 reading would be stronger with the post-production chapter" (`shaw2017stop`, Caution). Shaw is the run's best puppet-animation source on rig removal; the chapter would say what digital clean-up repairs after a shot [unconfirmed]. Walsh 2019 (`F32:205`) and Sonntag 2025 (`F32:206`) are the same kind of chapter and are already in RUN8_A. |
| 4 | `okeda2011working` | 10.1386/cij.3.3.261_1 | article, *Creative Industries Journal* | q5 | Reports a 2008 survey of animators' working conditions by the Japanese Animation Creators Association; it finds "the industry's heavy reliance on outsourcing to countries such as China and South Korea" and that "young animators face poor working conditions" (OpenAlex, abstract). Hit `F32:86`. | Abstract | Closed (OpenAlex) | The only survey-based study of animators' working conditions in the results. Drawn animation, not stop motion. It may show how animators are paid and checked, which is where a device that rates the animator for a second party would appear if one exists [unconfirmed]. More likely it shows ordinary employment and subcontracting, which supports the lead [unconfirmed]. |
| 5 | `du2022chinese` | 10.1163/9789004499607; ISBN 9789004499607, 9789004499591 (Brill). Chapter: Keqin & Li, "Yilimei and the Shanghai Animation Film Studio", 10.1163/9789004499607_012 | edited book, animators' testimony | q5, q1 | "the first in English that introduces the insider viewpoints of socialist animators at the Shanghai Animation Film Studio in China"; it began at an "Animators' Roundtable Forum" (OpenAlex, abstract of the book). Reviewed in *Animation* 2026, 10.1177/17468477261456223 (Crossref, title only). Hits `F32:85, 88, 97`. | Abstract (book); title only (chapter, review) | Closed (OpenAlex) | Animators' own accounts of work under a state studio, a governance form that is neither the market nor the private firm of the run's other sources. If a review body judged studio and animator together, this is where it would show [unconfirmed]. I do not know from any record today whether the volume covers puppet films. |
| 6 | `yamamoto2014animation` | Ch. 5 10.1007/978-4-431-55093-8_5; ch. 6 10.1007/978-4-431-55093-8_6; ISBN 9784431550921, 9784431550938 (Springer Japan) | book chapters (geography) | q5 | Titles: "Animation Workers and the Studio as a Creative Nexus in Tokyo: Studio M Workers' Daily Activities"; "Promoting the Animation Industry in Local Regions: A Case Study of Working Conditions at an Animation Studio in Okinawa" (Crossref). Hits `F32:121, 87`. | Title only | Closed (OpenAlex) | The only study in the results of animators' daily work inside one studio. It is the nearest thing to the work-process study that Gambrell 2011 would be for stop motion [unconfirmed]. |
| 7 | `kennedy2021animators` | 10.1386/ap3_000028_1 | article, *Animation Practice, Process & Production* | q5, q1 | "large-scale animation studios frequently require animators to film their own reference performances"; smaller studios "may opt for an animation director/supervisor to record reference for every character" (Crossref, abstract; same in OpenAlex). Hit `F32:155`. | Abstract | OA, green (OpenAlex) | Names who sets the animator's performance and how it differs by studio size. That is evidence of direction (hierarchy), not of a device binding two parties [unconfirmed]. Readable today. Computer animation, by the abstract's context. |
| 8 | `sarfoboansi2014critical` | none; Semantic Scholar id 66a2ee03eac6e14e81bdf2df754fe62379f225e9 | thesis or report (type not given) | q5 | Title: "A critical assessment of the animator's artistic ownership over motion captured performances" (Semantic Scholar, `F32:172`). | Title only (lookup failed, 429) | Not checked | The only title in F32 about who owns or is credited for a performance shared between animator and performer. Credit is a candidate for something that rates the animator for a second party [unconfirmed]. The record needs resolving first. |
| 9 | `holt2010introduction` and `anderson2019refining` | Holt & Lapenta 2010, 10.1080/14797581003791453 (*Journal for Cultural Research*); Anderson 2019, 10.1353/llt.2019.0042 (*Labour / Le Travail*) | journal introduction; article or review essay | q5 rival | Titles: "Introduction: Autonomy and Creative Labour" (Crossref); "Refining Creative Labour: Precarity and Autonomy in Cultural and Craft Industries" (OpenAlex, title). Hits `F32:240, 230`. | Title only | Holt closed; Anderson OA, green (OpenAlex) | These are the run's only hits for the q5 rival frame (creative workers' autonomy under ordinary employment). Not about animators. Useful only if the lead wants a general creative-labour frame against which to say "co-optive adds nothing" [unconfirmed]. |
| 10 | `kennedyparr2020british` | 10.64864/8d0ec045-29ef-4d31-8405-897d2043a8f7 (Society for Animation Studies, posted content) | essay | q5 | Title: "British Animation Women and the Myth of Meritocracy". The Crossref `abstract` field holds only a figure caption: "A still from the documentary British Animation Women Breaking the Mold (2019)." Own lookup (Crossref probe for `F32:167`, which is the same author's 2017 S2-only title). | Title only | Not checked | Meritocracy is about how animators are judged for hiring and advancement. It may describe informal evaluation by networks rather than by employers [unconfirmed]. |

**Reserve (record seen; not ranked).**
- Phillips 1997, "Crossing the Line: Bridging Traditional and Digital Post Production Processes", 10.5594/m00198 (SMPTE). "It has been just over 4 years that a digital non-linear editing system has been creating to work at 24 frames per second" (OpenAlex, abstract; closed). It dates digital editing for film, not stop-motion capture.
- Wu 2017, *Chinese Animation, Creative Industries, and Digital Culture*, 10.4324/9781315108780: the state's creative-industry policies and "a national style by Chinese animators" (OpenAlex, abstract; closed). Policy, not work process.
- Primorac 2016, 10.1057/978-1-137-47919-8_8: virtual work and "new forms of networking and unionisation among creative workers" (OpenAlex, abstract; closed). Not animation.
- Sofian 2018, 10.3366/edinburgh/9780748694112.003.0014 (OpenAlex returned it as 10.1515/9780748694129-017): a maker's account of documentary animation production (Crossref, abstract; closed). Not about who judges the animator.
- Sito 2019, "Life in an Animation Studio", in *Eat, Drink, Animate*, 10.1201/9781351171168-1 (Crossref, title only; OpenAlex returned no record).
- White 2012, "The Paperless Animation Studio", 10.1201/9780080475851-14 (title only). Drawn-animation workflow.
- Springer reference entry "frame grabber", 10.1007/springerreference_14947 (title only, no date); "Onion Skin", *Pushing Pixels* 2013, 10.4324/9780240818443-8 (title only). Neither is known to be about stop motion.
- Mars 2025, three SIGGRAPH items on physical puppet twins driving digital characters (`F32:156, 164, 166`). They bear on q6 and the PT link, not q4 or q5.
- Fisk 2015, "Will Work for Screen Credit", in *Hollywood and the Law* (BFI), 10.1007/978-1-84457-929-7_10 (Crossref, title only). Own lookup, not in F32. Screen credit in film labour by title; not about animators.
- Joskow 2018 (`F32:57`) is a Wesleyan art-studio thesis record of "10 photographs" (OpenAlex, abstract); off topic.

## Does any hit cut against the lead's reading of q4 or q5?

**q4. No.** No record in F32 or in my lookups says that present-day stop-motion animators cannot see or correct
their work, and none dates preview or clean-up later than the held cards do. The records that speak to it lean
the lead's way, at abstract depth: Traldi & Zuanon describe support equipment and digital post-production
improving over three Aardman films from 1989 to 2005 (row 1), and Gasek's 2025 edit chapter treats
post-production editing as routine (row 2). The held cards already date the change: Gasek learned "with no
video assist or instant feedback" before frame grabbers (`gasek2013frame`, Introduction); in Shaw, Anthony
Scott says "I did use a frame grabber" on *The Nightmare Before Christmas* (`shaw2017stop`, p. 185); in Purves,
Adam Wyrwas "couldn't reshoot them because of schedule and budget pressure" (`purves2012stop`, p. 212). One
open point could narrow the lead's residue rather than break it: if Gasek's "Massaging Frames in the Edit"
shows frames being dropped or re-timed after shooting, "one continuous performance" holds on set but not in
the finished shot. That is my question, not a finding.

**q5. No.** Nothing in F32 shows a device that evaluates the animator together with a second party and binds
both. What the records show is the lead's picture: working conditions and outsourcing (Okeda, row 4), a state
studio (Du, row 5), directors or supervisors setting the reference performance (Kennedy, row 7). The held
`tschang2010outsourcing` is the closest: storyboards and "bibles" are "codified interfaces" that let a client
oversee work done elsewhere, and the client has "almost complete authority" over the chain (card, loci 11 and
14). That is a client commanding a vendor through documents, which reads as contract and hierarchy, not
co-optation [unconfirmed]. The search cannot show that none exists. OpenAlex gave nothing at S2, Semantic
Scholar answered one query in nine, and no hit addresses stop-motion labour, quotas, metrics, unions, crediting
or platform work. Gambrell 2011 stays the unread source most likely to settle it; Sarfo-Boansi (row 8) is the
one title that points at crediting.

## Works that only duplicate what is held or already listed

- Held: Gasek 2012/2017/2025 "Shooting Frame by Frame" and the book records (`F32:4, 5, 32, 33, 185, 188`;
  `gasek2013frame`); Shaw 2008/2012/2017 records and the Drilling masterclass (`F32:14, 16, 20`; `shaw2017stop`);
  Purves 2008 Elsevier chapters (`F32:67, 213`; `purves2012stop`); *Coraline* items (`F32:58, 59, 62, 64`;
  `mihailova2021coraline`, `mihailova2021armatures`, `torre2021replacing`).
- Registry, owed: Purves 2014 chapters, including "A brief history of stop-motion" (`F32:31–45`,
  `purves2014stopmotion`). FACETS_8_A names that chapter as the first place to date video assist.
- Already in RUN8_A: Giesen & Khan chapters (`F32:2, 3, 13, 15`); Meir 2019 (`F32:71`); Holliday 2019
  (`F32:212`); Sonntag 2025 (`F32:206`); Walsh 2019 chapters (`F32:11, 12, 60, 205, 209, 210`); Shadbolt
  (`F32:61`); Abdrashitov et al. (`F32:21`); Weng 2022 (`F32:211`); Giesen & Bendazzi 2018 (`F32:217`);
  *The Fundamentals of Animation* "animator as" chapters (`F32:10, 135, 137, 144, 145`).
- Owed from 5 Dec: MacKinnon 2019 and the *Crafty Animator* volume (`F32:1, 138, 152`).

## What should go to the loan list

- Okeda & Koike 2011, *Creative Industries Journal* 3(3) (closed).
- Du (ed.) 2022, *Chinese Animation and Socialism* (Brill, ISBN 9789004499591), with the Keqin & Li chapter.
- Yamamoto 2014, chapters 5 and 6 (Springer Japan, ISBN 9784431550921).
- Holt & Lapenta 2010, if the lead wants the q5 rival frame.
- Not loans, same route as held copies: Gasek "Massaging Frames in the Edit" (Bentley e-book, as
  `gasek2013frame`); Shaw "Post-Production" (same copy route as `shaw2017stop`).
- Readable today, open access: Traldi & Zuanon 2012 (diamond), Kennedy 2021 (green), Anderson 2019 (green).

## Open items

1. Rerun OpenAlex for the 9 F32 queries after 00:00 UTC on 2026-12-06. Rerun Semantic Scholar for the 8 failed
   queries and resolve Sarfo-Boansi 2014 and Kennedy-Parr 2017.
2. Gambrell 2011 remains unlicensed and unread. Nothing in F32 substitutes for it on stop-motion work process.
3. The q5 verdict cannot be "none exists" on this search. At most it is "none found in Crossref for nine
   queries, with the other indexes down".
4. **Not done.** No full text read, no PDF fetched, no card written, no git command run. OA status not checked
   for Sarfo-Boansi and Kennedy-Parr 2020. I did not open Traldi's article, though it is open access. My seven
   Crossref probes (labour, outsourcing, credit, platform work) are not logged in `SEARCH_LOG.md`, since I may
   write only this file. They were: "animator artistic ownership motion captured performances Sarfo-Boansi"; "Kennedy-Parr British higher education graduate animation students industry"; "stop-motion animators labour studio work ethnography"; "animation outsourcing quality control animators"; "animators screen credit labour"; "freelance animators platform gig work"; "animators credits authorship labour animation industry" (Crossref, `query.bibliographic`, 10 rows each). Only two new works came of them: Kennedy-Parr 2020 and Fisk 2015.
5. **Quote check.** See the next section.

## Quote check

I checked each quoted string, after normalising quotation marks and dashes, against the record named, using the
records saved today in `/private/tmp/claude-501/s/093102777317/scratchpad/triageB/` (Crossref `cr_*.json`,
`cr2_*.json`; OpenAlex `oa_batch.json`) and the held cards. The result is in the line below the list.

1. "Wallace and Gromit: A Grand Day Out (1989), A Close Shave (1995), e The Curse of the Were-Rabbit (2005)" — Crossref, Traldi, abstract
2. "evolução técnica dos equipamentos de apoio e seus benefícios" — Crossref, Traldi, abstract
3. "versa sobre o aprimoramento visual do filme, possibilitado pelas tecnologias digitais" — Crossref, Traldi, abstract
4. "Pre-production and post-production editing can make all the difference in the refinement of a film" — OpenAlex, 10.1201/9781003509790-15, abstract
5. "the industry's heavy reliance on outsourcing to countries such as China and South Korea" — OpenAlex, Okeda, abstract
6. "young animators face poor working conditions" — OpenAlex, Okeda, abstract
7. "the first in English that introduces the insider viewpoints of socialist animators at the Shanghai Animation Film Studio in China" — OpenAlex, Du, abstract
8. "Animators' Roundtable Forum" — OpenAlex, Du, abstract
9. "large-scale animation studios frequently require animators to film their own reference performances" — Crossref, Kennedy, abstract
10. "may opt for an animation director/supervisor to record reference for every character" — Crossref, Kennedy, abstract
11. "A critical assessment of the animator's artistic ownership over motion captured performances" — `F32:172`, title
12. "Refining Creative Labour: Precarity and Autonomy in Cultural and Craft Industries" — OpenAlex, Anderson, title
13. "A still from the documentary British Animation Women Breaking the Mold (2019)." — Crossref, Kennedy-Parr 2020, abstract
14. "It has been just over 4 years that a digital non-linear editing system has been creating to work at 24 frames per second" — OpenAlex, Phillips, abstract
15. "a national style by Chinese animators" — OpenAlex, Wu, abstract
16. "new forms of networking and unionisation among creative workers" — OpenAlex, Primorac, abstract
17. "10 photographs" — OpenAlex, Joskow, abstract
18. "Insufficient budget … resets at midnight UTC" — OpenAlex error message (ellipsis mine)
19. "The card's q4 reading would be stronger with the post-production chapter" — `cards/shaw2017stop.md`, Caution
20. "with no video assist or instant feedback" — `cards/gasek2013frame.md`, locus 1
21. "I did use a frame grabber" — `cards/shaw2017stop.md`, locus 15
22. "couldn't reshoot them because of schedule and budget pressure" — `cards/purves2012stop.md`, q4 bullet
23. "codified interfaces" and "almost complete authority" — `cards/tschang2010outsourcing.md`, summary and locus 14

Result: all 25 strings matched (items 18 and 23 hold two strings each), checked by a script
(`qc.py` in the scratch folder) that searches the normalised record text. I also checked the 15 quoted titles
(Gasek, Shaw, Yamamoto, Holt, Phillips, Sito, Fisk, Kennedy-Parr and others) against the saved Crossref records
and `F32.jsonl`: all 15 found. The note gives the Yamamoto title with a straight apostrophe where Crossref has a
curly one.

The check shows that each quotation is in a record. It does not show that an abstract is a fair account of its
work.
