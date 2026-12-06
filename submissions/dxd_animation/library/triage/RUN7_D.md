# Triage, run 7, part D: F26

> **[Drafted by Claude (Opus subagent), 2026-12-04 10:30 EST; run `dxda-lib-2026-12e`, stage S3 triage, facet F26
> only.]** This note ranks candidates for cards and upgrades. It holds no card prose and no manuscript prose. Every
> work below came back today as a record: a line of `search/F26.jsonl`, an `[R: id]` anchor in `FACETS_7_B.md`, F26,
> or a lookup I ran today (Crossref, Unpaywall, Open Library, Internet Archive metadata, PubMed, arXiv). I list
> nothing from memory. "Abstract only" means I read the abstract in that record and nothing else. Words in quotation
> marks are the record's unless another locator follows them. Where a record carries no abstract I say "record only"
> and make no claim about the content; the for/against column then rests on the title, or on how the papers use the
> work, and is marked [unconfirmed]. Every direction below is unconfirmed until the text is read. I downloaded no
> PDF, opened no lending copy and passed no bot check; ScienceDirect's CAPTCHA was not approached. I checked each
> proposed key and each DOI against `~/iit-playground/dxd_animation_local/registry.tsv` and against `cards/`; no
> proposed key collides, and none is a key that `RUN7_A.md`, `RUN7_B.md` or `RUN7_C.md` proposes. A work held at
> full_text depth in any lab library is a pointer.

Run `dxda-lib-2026-12e` · date 2026-12-04 · stage S3 triage · drafted by Claude.

**Counts.** `search/F26.jsonl` holds 180 lines (Crossref 120, arXiv 60; no OpenAlex or Semantic Scholar lines),
30 from each of the six **Queries:** bullets in `FACETS_7_B.md`, F26; all 180 ids are distinct. Eight lines carry an
`in_registry` key (`silvio2019puppets`, `silvio2010animation`, `ribeiro2012illusion`, `ruddell2008from`,
`kaplin1999puppet`, `cui2023eye`, `bai2008reading`, `winskel2009eye`). By title, about 30 of the 180 are on topic,
nearly all from the LaMarre and unspaced-text queries. All 60 arXiv lines are noise except arXiv:1812.06784
(Schulz 2018), which is the held `schulz2019animation` under another id. The Lachman query returned no Lachman: the
thesis has no Crossref or arXiv record. This facet is a depth facet, not a search facet: its rows come from the
nine named works, Silvio's second text and the records I fetched today (16 Crossref DOI lookups, 13 Crossref
chapter lookups for Silvio 2019, 5 Crossref bibliographic queries, 12 Unpaywall lookups, 2 Open Library edition
records, 4 Internet Archive metadata records, 1 PubMed abstract, 1 arXiv id). The ranked table has 4 rows: 2 card,
1 card if room, 1 pointer. The upgrade table has 4 rows: 2 upgrade, 1 upgrade held for the lead's ruling, 1 skip.
Two named anchors are pointers. Against the F26 cap of 5 new cards I propose 3 (2 firm); with upgrades, F26 asks
for 5 to 6 of the 12 slots left for F26–F29.

**Failures.**

- OpenAlex returned HTTP 429 on all 6 F26 queries and Semantic Scholar returned 0 or 429 on all 6
  (`SEARCH_LOG.md`, "F26 — API searches, 2026-12-04"). I did not use OpenAlex for lookups. Unpaywall stood in for
  open-access status.
- MIT DSpace answered HTTP 429 (its web firewall page) to an OAI-PMH metadata request for hdl 1721.1/61831 today. I
  did not retry or work around it. The Lachman row therefore rests on the OpenAlex record `S1` saved this morning
  (`pdfs/lachman1997animist/openalex.json`, FETCH_LOG row `lachman1997animist`).
- Crossref answered HTTP 429 to the 14th Silvio chapter lookup (`10.1515/9780824880989-014`); chapters -001 to -013
  came back, and -013 is "Notes", so the main text is covered.
- Bentley holdings were not checked for any work: Primo needs a browser session.
- I did not run `tools/fetch.py --records-only`. It writes `crossref.json` into the existing key folders, and the
  silvio cards' `object_read` lines pin the sha256 of those files. I saved today's records in the session scratchpad
  instead (`/private/tmp/claude-501/s/308960743813/scratchpad/f26/`). FETCH_LOG has no rows for today's lookups.
- Crossref carries no abstract for Silvio 2019, Saenger 1997, Rayner et al. 1998, Lachman (no Crossref record) or
  any of the four book reviews. The Rayner abstract comes from PubMed (PMID 9666972).
- I read no full text, except to re-find the Silvio citations in the two held Stark texts (next section).

**Check run on this note.** The 16 Crossref DOIs resolved today, and for each row I compared first author, year,
title, volume, issue and pages with the record. I then compared every quoted fragment in this note with the fetched
records, the two held Stark texts, `PAPER_v3.md`, `COURSE_v3.md` and `registry.tsv`. The result is in "Open items",
item 9.

## F26 Primary craft and theory sources (c4–c8, m4, r23)

PAPER_v3 relies on several works it has not read: Silvio (2019) in §1 for the definition of animation (Note 4);
Saenger (1997) in §3.2 for the history of word spacing (Note 9); Lachman (1997), which must be read before the
novelty sentence in §8 can stand (Note 11). §1.1 says Thomas and Johnston "was not read, and it is cited only as
others quote it". COURSE_v3 has the same uses (§1, §2; Notes 5, 9, 12). Neither paper cites Rayner et al. (1998)
(Note 9: "owed"), Kaplin (1999) or LaMarre (2009). D. Stark & Vanden Broeck (2024) and Burrell (2016) are cited in
§1 and are held in full elsewhere. The column **does for / against** reads each row against the sentence it would
source. Each reading is mine, from an abstract or a record, and stays unconfirmed until the text is read.

### Silvio 2010 vs 2019: what each paper cites, and what the records show

| source | what it cites for the definition | locator of the citation (held full text, re-found today) |
|---|---|---|
| L. Stark (2024), `stark2024animation` (dxda, full_text) | Silvio **2019**, p. 52: "Silvio defines animation is a genre of human expression: "the projection of qualities perceived as human—life, power, agency, will, personality, and so on—outside of the self, and into the sensory environment, through acts of creation, perception, and interaction" [89:52]". His [89] is "Teri Silvio. 2019. Puppets, Gods, and Brands". He cites Silvio **2010** ([88]) for other words: "‘structuring trope’" [88:422], "illusion of life" [88:428], "[hard] to separate" [88:432]. | `pdfs/stark2024animation/stark2024animation.readorder.txt` lines 121–125 (definition), 97–100, 125–126, 598–599, reference list lines 923–925; printed p. 1664 for the definition (card locus, `cards/stark2024animation.md` line 98) |
| Maeda & L. Stark (2025), `maeda2025anthropomorphism` (dxda, full_text) | Silvio **2010**, no page: "As Silvio (2010) defines it, animation is "the projection of qualities perceived as human—life, power, agency, will, personality, and so on—outside of the self, and into the sensory environment, through acts of creation, perception, and interaction."" Its reference list holds "Silvio, T. 2010. Animation: The new performance?" and no Silvio 2019 (the text has 2 Silvio hits in all). | `pdfs/maeda2025anthropomorphism/maeda2025anthropomorphism.readorder.txt` lines 147–149 and 961–962; printed p. 1662 (card locus, `cards/maeda2025anthropomorphism.md` line 93) |
| PAPER_v3 §1 and COURSE_v3 §1 | Silvio (2019), no page, paraphrased as "the projection of human agency and persona onto non-human objects". | `PAPER_v3.md` line 43; `COURSE_v3.md` line 41 |

**What today's records show.**

1. *Silvio 2019 has a page 52, and it is the last page of chapter 1.* Crossref chapter records for the book
   [R: 10.1515/9780824880989-006] give "CHAPTER 1 Animation versus Performance", pages "18-52". The introduction is
   pp. 1–17 [R: -005], chapter 2 begins on p. 53 [R: -007] and the notes are pp. 209–224 [R: -013]. So Stark's
   locator falls inside one 35-page chapter, and the notes to that chapter are in one known range.
2. *Silvio 2010's abstract does not contain the definition.* The Crossref abstract [R: 10.1111/j.1548-1395.2010.01078.x]
   says the essay "attempts to bring together the insights of recent scholarship in various disciplines in order to
   outline a general animation model". The words "projection of qualities perceived as human" are not in it. That
   is an abstract, so it does not show the words are absent from the article.
3. *The two texts share a subject.* The 2010 article is titled "Animation: The New Performance?" and the 2019
   chapter "Animation versus Performance". That the chapter reworks the article is a guess from the titles and is
   [unverified]. If it does, the definition may appear in both, and both attributions could be right.
4. *Silvio 2010's deposited references* [R: same DOI; 46 references] include Kaplin (2001) in *Puppets, Masks and
   Performing Objects* (first page 18) and LaMarre (2009), *The Anime Machine*. Two of this facet's named works are
   therefore sources of Silvio's 2010 model.

**Settled so far.** The records cannot settle the attribution, because neither record contains the words. They do
show which reading is cheaper to check. Stark gives a page and it exists; Maeda & Stark give none. One chapter
(pp. 18–52) answers whether p. 52 carries the words. The 2010 article (pp. 422–438) answers whether it carries
them too. Until both are read, the papers' current wording is right to cite Silvio (2019) for the definition only as
"quoted in Stark, 2024" (the `silvio2019puppets` card's Caution). No text that could settle it was opened in this
run.

### Ranked: new cards

| rank | proposed key | full citation, as the record gives it | DOI / id | tags | what the record says | does for / against (unconfirmed) | OA status and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `lachman1997animist` | Lachman, R. (1997). *Animist interface: Experiments in mapping character animation to computer interface* [M.S. thesis, Massachusetts Institute of Technology, Program in Media Arts & Sciences]. | no DOI; hdl 1721.1/61831; OpenAlex W2229141576 [R: OpenAlex record saved 2026-12-04 05:46 by S1; DSpace 429 to me today] | c8, c9, m7 | Record only. OpenAlex's abstract field holds only the degree statement "Thesis (M.S.)--Massachusetts Institute of Technology, Program in Media Arts & Sciences, 1997." Type "dissertation"; 4 citing works. | **Possibly against the novelty claim** (title only; my reading). A thesis whose title maps character animation onto the interface is the nearest work to §8's "I found none that selects techniques by the competencies a person needs". If it selects techniques by what the user needs, §8 must name it as a predecessor. If it maps character animation for liveliness, it belongs with the "character" side that §5.2's placement rule warns against. Not in any lab library. | OA, green (OpenAlex: `oa_url` http://hdl.handle.net/1721.1/61831, `any_repository_has_fulltext` true). DSpace firewall returns 429 to scripts (POINTERS rows 311, 320; again today). **Browser list:** Roger downloads from the handle page. | card |
| 2 | `rayner1998unspaced` (same key as dxdfound, partial) | Rayner, K., Fischer, M. H., & Pollatsek, A. (1998). Unspaced text interferes with both word identification and eye movement control. *Vision Research, 38*(8), 1129–1144. | 10.1016/s0042-6989(97)00274-5 [R] | r23, c4 | PubMed abstract (PMID 9666972): "In two experiments, reading rate decreased by approx. 50% when space information was not available"; removing spaces "increased the effect of word frequency on the fixation times", and "influenced the initial landing positions on words, indicating that eye movement control was affected by the absence of spaces". The space-absent condition pools two forms: "spaces were removed filled with x" [sic]. | **For** §3.2's premise that the display, not only the words, shapes reading (my reading): the same words, laid out without spaces, were read at about half the rate. Two limits: the 50% pools spaces removed and spaces filled with x, which the dxdfound card already notes; and the subjects read English set unspaced, so the result supports the scriptura continua analogy only as an analogy. It does not test streamed text. | OA, bronze (Unpaywall: best location the ScienceDirect PDF; Crossref licence includes Elsevier's open-access user licence). The open route meets a Cloudflare CAPTCHA, and the Bentley proxy got a bot error (POINTERS row 318). **Not attempted.** **Browser list:** Roger downloads it in his own browser; otherwise interlibrary loan. | card |
| 3 | `kaplin1999puppet` (same key as ptanim, abstract) | Kaplin, S. (1999). A puppet tree: A model for the field of puppet theatre. *TDR/The Drama Review, 43*(3), 28–35. | 10.1162/105420499760347306 [R] | c7, c4 | Crossref abstract: "Kaplin proposes a new theory of puppet theatre based on distance and ratio—where distance is the degree of separation between performer and object, and ratio the number of objects compared to the number of performers." | **For c7, and for §7.3's "puppetry … may be closer still"** (my reading, from the abstract). "Ratio" is a measure of how many performers stand behind each object, which fits L. Stark's many animators and the paper's "seat several parties fill". "Distance" is a scale of how far the performer is from the object, which could place a live agent between puppet and film. Neither paper cites it. Silvio (2010) cites Kaplin's 2001 version (Crossref references), so it is also a source of the Silvio model. | Closed (Unpaywall). MIT Press journal; the issue is a TDR special issue whose opening article is Bell, "Puppets, Masks, and Performing Objects at the End of the Century" [R: 10.1162/105420499760347298]. JSTOR or Project MUSE through Bentley [unverified]. 8 pp.; interlibrary loan is cheap. | card if room |
| 4 | `saenger1997space` (dxdfound partial; monograph abstract; dial notes) | Saenger, P. (1997). *Space between words: The origins of silent reading*. Stanford University Press. | 10.1515/9781503619081 [R; Crossref type "edited-book", issued 1997-12-01]; ISBN 9781503619081 [R] | r23 | Record only. | [unconfirmed] by title. The papers cite it only for the history behind the scriptura continua analogy (Note 9). The dial library's card records that classicists contest a "made silent reading possible" reading of the book, and names Gavrilov 1997 and Burnyeat 1997. Both are real [R: 10.1093/cq/47.1.56; 10.1093/cq/47.1.74] and held in dxdfound at partial depth. Whether either bears on the papers' narrower use is to be read. | Closed (Unpaywall). Bentley holds no e-book (POINTERS row 319). The archive.org scan `spacebetweenword0000saen` is in `printdisabled` only, not `inlibrary` (IA metadata today), so it cannot be borrowed. Interlibrary loan only. | pointer (keep "history only"; an ILL loan is unlikely to arrive before 15 Dec, the D4 precedent for `ostinelli2024unintended`) |

### Upgrades (dxda cards at metadata or abstract depth)

| rank | key | full citation, as the record gives it | DOI / ISBN | tags | what the record says | does for / against (unconfirmed) | held now, and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| U1 | `silvio2019puppets` | Silvio, T. J. (2019). *Puppets, gods, and brands: Theorizing the age of animation from Taiwan*. University of Hawaii Press. (Crossref lists Allison Alexy under "editor"; chapter 1 is "Animation versus Performance", pp. 18–52.) | 10.1515/9780824880989 [R]; ISBN 9780824880989 [R]; chapter 1: 10.1515/9780824880989-006 [R] | c4, c7 | Record only; chapter titles and pages from Crossref chapter records (see the Silvio section). | **Bears on c4's definition** (my reading): p. 52 is where Stark says the definition sits. Read with chapter 1's notes (pp. 209–224), it settles the attribution and whether the papers' paraphrase ("human agency and persona onto non-human objects") is fair to Silvio. The title says the book theorises an "age of animation", so it may also bear on c7. | dxda metadata; ptanim metadata. Closed (Unpaywall). De Gruyter Brill e-book; chapter DOIs exist, so Bentley may hold the chapter through a De Gruyter or MUSE package [unverified]. **Browser list** row 1. Only ch. 1 and its notes are needed. | upgrade |
| U2 | `silvio2010animation` | Silvio, T. (2010). Animation: The new performance? *Journal of Linguistic Anthropology, 20*(2), 422–438. | 10.1111/j.1548-1395.2010.01078.x [R] | c4, c7 | Abstract (quoted in the Silvio section). 46 deposited references, including Kaplin 2001 and LaMarre 2009. | **Bears on c4 and c7** (my reading): the source of Stark's "structuring trope" (p. 422) and "[hard] to separate" (p. 432). Silvio's own word behind Stark's bracketed "[hard]" is unseen. The abstract says the two models "interact", which leans against a sharp performance/animation line. If the article treats them as blended, the papers' triad rests on an analytic distinction (the card's Caution). | dxda abstract. Closed (Unpaywall). Wiley; Bentley's Wiley Online Library route [unverified]. **Browser list** row 2. | upgrade |
| U3 | `thomas1981illusion` | Thomas, F., & Johnston, O. (1981). *Disney animation: The illusion of life*. Abbeville Press. (575 pp.; by-statement "Frank Thomas and Ollie Johnston.") | ISBN 0896592324, 0896592332 [R: OL4266737M]; LCCN 81012699; work OL2924612W [R] | c8 | Record only. The edition record supplies the year, subtitle and 1981 publisher that the dxda card marks unchecked. | [unconfirmed]. The paper's craft column rests on Lasseter (1987), read in full, which quotes the book. Reading the book would let §4 cite the staging, anticipation and timing pages directly rather than "as quoted" (§1.1). It would not change a claim unless the book's account differs from Lasseter's. | dxda metadata; dxdanimator partial (no locus; the dxda card's Caution lists four claims it made without a source); ptanim metadata. Internet Archive controlled lending: `bwb_S0-EDM-533` (dated 1981, 586 images) and `disneyanimationi0000fran` (Abbeville, March 1990), both in `inlibrary` and access-restricted (IA metadata today). Loan on Roger's account. | upgrade **held for the lead**: D5 (4 Dec) rules the book "stays cited only as Lasseter (1987) and Chang and Ungar (1993) quote it". Either way, correct the card's metadata from OL4266737M; that needs no copy. |
| U4 | `lamarre2009anime` | LaMarre, T. (2009). *The anime machine: A media theory of animation*. University of Minnesota Press. | ISBNs 9780816651542, 9780816651559, 9780816670604 [R: OL24115832M; work OL17203968W] | c5, c8 | Record only. The edition record gives the subtitle "a media theory of animation", which the dxda card leaves out. | [unconfirmed]. Neither PAPER_v3 nor COURSE_v3 cites LaMarre, so an upgrade changes no sentence. `ruddell2008from` (dxda, full_text) carries the limited-animation claim meanwhile (card). | dxda metadata; dxdanimator partial. Closed. IA scan `animemachinemedi0000lama` is in `printdisabled` only, not `inlibrary` (IA metadata today), so it cannot be borrowed. JSTOR or MUSE through Bentley [unverified]. | skip this run (correct the subtitle from OL24115832M; that needs no copy) |

Key notes: rows 2 and 3 reuse the key the other library already uses, which is this library's pattern. Row 1's key
takes "animist", the first content word of the title.

### Named anchors decided as pointers

| key (holding) | citation | DOI | what the record says | bears on | OA | rec |
|---|---|---|---|---|---|---|
| `stark2024principles` (monograph, full_text; also `stark2024` research, full_text; `starkvandenbroeck2024` lima, full_text) | Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. *Organization Theory, 5*(2). | 10.1177/26317877241257213 [R] | Abstract: "Whereas actors in hierarchies command, in markets they contract, and in networks collaborate, on platforms they are co-opted. The co-optation of actors, assets, and activities is undertaken by algorithmic management." | **For** §1 and §2's "co-optive" (my reading). One word differs: PAPER_v3 §1 has "co-opting external actors, assets, and behaviors"; the abstract has "activities". This is Note 3's flag, now confirmed against the record. The paper text was not edited. | Gold, CC BY-NC (Unpaywall; Crossref licence) | pointer |
| `burrell2016how` (monograph, full_text; `burrell2016` designeth, full_text) | Burrell, J. (2016). How the machine 'thinks': Understanding opacity in machine learning algorithms. *Big Data & Society, 3*(1). | 10.1177/2053951715622512 [R] | Abstract: "three forms of opacity: (1) opacity as intentional corporate or state secrecy, (2) opacity as technical illiteracy, and (3) an opacity that arises from the characteristics of machine learning algorithms and the scale required to apply them usefully." | **For** §1's opacity sentence (my reading). One term differs: PAPER_v3 §1 has "technical specialization"; the abstract has "technical illiteracy". This is Note 3's flag, confirmed against the record. | Gold, CC BY-NC (Unpaywall) | pointer |

**Reserve (not ranked; record only unless stated).** *LaMarre, if the lead wants him cited.* LaMarre (2002), "From
animation to anime: drawing movements and moving drawings", *Japan Forum 14*(2), 329–367, 10.1080/09555800220136400
(closed, T&F; record only): article length, so a cheaper route to his account than the book [unconfirmed by title].
Reviews of the book: van Zoggel (2012), *TMG Journal for Media History 15*(1), 10.18146/tmg.421 (gold OA, CC BY-SA;
record only); Johnson (2010), *Journal of Asian Studies 69*(2), 601–604, 10.1017/s0021911810001142 (closed);
*Monumenta Nipponica 66*(1), 205–207, 10.1353/mni.2011.0015 (closed, no author in Crossref). A review is secondary
and would not carry a locus of the book. *Silvio.* Orenstein (2021), review of *Puppets, Gods, and Brands*, *Asian
Theatre Journal 38*(1), 344–347, 10.1353/atj.2021.0019 (closed; record only). *Unspaced reading.* Rayner & Pollatsek
(1996), "Reading unspaced text is not easy", *Vision Research 36*(3), 461–465, 10.1016/0042-6989(95)00132-8 (bronze
OA, same ScienceDirect route as row 2; record only), a comment on Epelboim, Booth & Steinman (1994), *Vision Research
34*(13), 1735–1766, 10.1016/0042-6989(94)90130-9 (record only). The two papers disagree over what unspaced reading
shows [unconfirmed, by title]. If row 2 is carded, the card should say which side it is on. Rayner, Yang, Schuett &
Slattery (2013), *Experimental Psychology 60*(5), 354–361, 10.1027/1618-3169/a000207: "Global analyses yielded large
effects of spacing with unspaced text leading to much longer reading times for both groups, but the older readers
had much more difficulty with unspaced text than younger readers" (abstract). That is a second, later record of the
same effect, with an age limit. *Puppetry.* Bell (1999), TDR 43(3), 15–27, 10.1162/105420499760347298, the opening
article of Kaplin's issue (record only).

**Pointers (already in the registry at full text).** Silvio through Stark: `stark2024animation` (dxda; the
definition and the three 2010 loci), `maeda2025anthropomorphism` (dxda; the 2010 attribution). Craft:
`lasseter1987principles` (dxda, full_text; dxdanimator partial; ptanim abstract). Two Crossref records exist with the
same title and pages: 10.1145/37401.37407 (SIGGRAPH '87 proceedings), which dxda and PAPER_v3 use, and
10.1145/37402.37407 (*ACM SIGGRAPH Computer Graphics*), which the dxdanimator registry row uses. Both are [R] today;
this is not an error, but cite one consistently. Also `chang1993animation` and `thomas2001applying` (dxda,
full_text), `ruddell2008from` (dxda, full_text; limited animation), `schulz2019animation` (dxda, full_text;
arXiv:1812.06784 in the jsonl), `ribeiro2012illusion` (dxda, full_text). Algorithmic management and opacity:
`stark2024principles`, `burrell2016how` (table above). Reading: `garrett1998saenger` and `odonnell2000saenger`
(dxdfound, full_text; reviews of Saenger), `ozkan2026wordinitial`, `bai2008reading`, `cui2023eye`,
`winskel2009eye` (dxdfound, full_text). Held below full text and not ranked: `gavrilov1997techniques` and
`burnyeat1997postscript` (dxdfound, partial; the dial library's `johnson-2000-sociology-of-reading`,
10.1353/ajp.2000.0053 [R], is "probably-real-check").

**What the search says.** F26 needs copies more than searches, and today's records changed three things. First,
the Silvio question is now one chapter wide: Crossref puts Stark's p. 52 at the end of chapter 1, "Animation versus
Performance" (pp. 18–52), whose title echoes the 2010 article's. Reading that chapter and the article together
answers Note 4, and may show that both attributions hold. Second, Silvio's 2010 article cites both Kaplin and
LaMarre, so the puppetry and limited-animation sources the facet names belong to the same model the paper builds on.
Kaplin's "ratio" (objects to performers) is the closest record found today to the paper's many animators. Third,
two of the paper's §1 sentences differ in one word from the abstracts they paraphrase ("behaviors" for "activities";
"technical specialization" for "technical illiteracy"). Note 3 already flags both; today's records confirm them.
On the negative side, Lachman stays unread because DSpace refused a metadata request today. Until it is read, the
§8 novelty sentence remains open (Note 11). Rayner et al. (1998) supports §3.2's premise by its abstract, but its 50%
figure pools two conditions. Every judgement here rests on abstracts, records or titles.

## Open items for the lead

1. **Instruction conflict: D5 against this brief.** D5 (DECISIONS, "Delegated decisions, 4 Dec 2026") rules "Q10
   books: no library copies needed", with both Silvio texts "held and carded" and Thomas and Johnston "cited only as
   Lasseter (1987) and Chang and Ungar (1993) quote it". The brief asks me to prefer upgrades of
   `silvio2019puppets`, `silvio2010animation` and `thomas1981illusion`, and `FACETS_7_B.md` ranks the Silvio pair
   second. The two Silvio cards are metadata and abstract depth, which is "carded" but not "read". PAPER_v3 Note 4
   still asks for Silvio to be checked before submission. I have proposed U1 and U2 as upgrades and held U3 for
   your ruling. Which instruction governs is yours to decide, and it should be recorded as a new entry that replaces
   D5 in part or keeps it.
2. **Browser list for Roger (no bot checks by any agent).** (a) Lachman thesis: https://dspace.mit.edu/handle/1721.1/61831.
   (b) Rayner et al. 1998: the ScienceDirect PDF (bronze OA) in his own browser. (c) Silvio 2019 ch. 1, pp. 18–52,
   and notes pp. 209–224, via Bentley (De Gruyter or MUSE) or interlibrary loan. (d) Silvio 2010 via Bentley Wiley.
   (e) If U3 is approved, an Internet Archive loan of `bwb_S0-EDM-533`. (f) If row 3 is approved, Kaplin 1999 via
   JSTOR or MUSE. Under the earlier ruling that a loan stops the source (DECISIONS, "What the browser reached"),
   items (c) and (e) may need his decision as well as his browser.
3. **Card metadata corrections that need no copy.** `thomas1981illusion`: year 1981, subtitle "the illusion of
   life", Abbeville Press, 575 pp., from OL4266737M. `lamarre2009anime`: subtitle "a media theory of animation", from
   OL24115832M. Both cards say the items are unchecked. A corrector should save the two edition records into the
   key folders through `fetch.py --openlibrary`, which logs to FETCH_LOG, rather than from my scratchpad.
4. **Note 3 confirmed.** "behaviors" versus "activities" (D. Stark & Vanden Broeck) and "technical specialization"
   versus "technical illiteracy" (Burrell) are confirmed against today's Crossref abstracts. Both are word-level
   fixes for Roger, in §1 of both papers. I have not edited either paper.
5. **Silvio attribution.** Until U1 and U2 are read, the definition should be cited as "quoted in Stark, 2024"
   (the `silvio2019puppets` card's Caution). If ch. 1 and the article both carry the words, both papers are right,
   and the card should say which text is earlier.
6. **Lachman before §8.** Both papers keep the novelty sentence's OWED note. F29's plan says Lachman must be read
   first. I found no other record of the thesis (no Crossref or arXiv record; Crossref's 20 hits for the Lachman
   query are character-animation tools).
7. **OpenAlex and Semantic Scholar rerun.** The rerun queued for 00:15 GMT on 5 Dec covers F26's six queries. For
   this facet it matters least: the works are named and their records are in hand.
8. **Git.** Nothing is committed, as the brief says. The repo `CLAUDE.md` asks for a branch, a commit and a push
   after every step. D2 settles this for the lead ("Commit locally, at the end of each stage; never push"). D2 does
   not say "commit nothing", which is how `RUN7_B.md` and `RUN7_C.md` (open item 6) paraphrase it. The stage-end
   commit is the lead's to make.
9. **Quote check.** My checker took every double-quoted string of 12 or more characters in this note: 55 strings,
   counting false pairs. It normalised quotation marks, dashes, case and whitespace, and split each string at
   ellipses and brackets. It then searched for each string in the records I fetched today (Crossref, Unpaywall,
   PubMed), the Lachman OpenAlex abstract, the two held Stark texts, `PAPER_v3.md`, `COURSE_v3.md`, `DECISIONS.md`,
   `SEARCH_LOG.md`, `cards/` and `registry.tsv`. 38 matched. All 17 misses were false pairs: text of mine that sat
   between two quotations, an artefact of the nested quotation marks in the Stark and Maeda passages. I checked those
   two passages, the Stark reference [89] and the three Stark loci for 2010 by direct string match against the held
   texts. All matched. One true miss on the first pass: I had written "quoted in L. Stark, 2024", but the card says
   "quoted in Stark, 2024". I corrected the note. The check shows that each quotation is in a record. It does not
   show that an abstract is a fair account of its work.
10. **Not done.** No full text read; no card written; Bentley holdings not checked; `fetch.py` not run; Lachman
    abstract not obtained; the Kaplin 2001 reprint not traced to a record (Silvio's reference gives only volume title,
    year and first page 18).
