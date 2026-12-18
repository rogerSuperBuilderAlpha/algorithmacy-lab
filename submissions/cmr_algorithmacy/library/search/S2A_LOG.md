# S2A search log: facets F1, F2, F3, F9, F12, F13 and G

Run `cmr-lib-2026-12`, stage S2 (search), part A. Every search below ran on 2026-12-18 between 06:26
and 07:05 local time (EST; 11:26 to 12:05 UTC). I wrote the prose by hand. A script generated the
tables from `S2A.jsonl` and the fetch logs, so the tables and the file agree by construction.

Companion files: `S2A.jsonl` (every hit, one JSON line each) and `S2A_NOTES.md` (the hits that matter
to the gap test).

## 1. Counts

Searches run:

| Kind | Count | Result |
|---|---|---|
| Consensus question searches (one per FACETS question) | 17 | 1,688 hits |
| Consensus title lookup (to resolve one seed) | 1 | 5 hits |
| Scholar Gateway semantic searches | 3 attempts | 0 hits; all refused (section 3) |
| Consensus citing-list calls | 9 calls on 35 seed DOIs | 897 hits |
| OpenAlex snowball seeds | 38 | 2,316 reference hits; 475 citing hits (citing lists for 4 seeds only) |
| Extra keyword queries through `tools/search.py`, facet `Gx` | 8 queries, each sent to 4 sources | 204 hits (two sources answered) |
| OpenAlex lookups by DOI | 3 | 3 hits |

Hits, unique works and registry matches by source:

| Source value | Hits | Unique works | Hits in registry | Unique works in registry |
|---|---|---|---|---|
| consensus | 1693 | 1160 | 95 | 46 |
| consensus_snowball_citing | 897 | 860 | 27 | 21 |
| openalex_snowball_refs | 2316 | 2033 | 200 | 122 |
| openalex_snowball_citing | 475 | 472 | 6 | 5 |
| search.py-x | 204 | 204 | 0 | 0 |
| openalex_lookup | 3 | 3 | 0 | 0 |
| all | 5588 | 4484 | 328 | 168 |

By facet:

| Facet | Hits | Unique works | Unique works in registry |
|---|---|---|---|
| F1 | 1060 | 986 | 54 |
| F2 | 843 | 748 | 22 |
| F3 | 772 | 636 | 18 |
| F9 | 714 | 653 | 50 |
| F12 | 686 | 674 | 35 |
| F13 | 727 | 673 | 12 |
| G | 582 | 551 | 65 |
| Gx | 204 | 204 | 0 |

A unique work is one DOI, or, for the 314 hits without a DOI, one normalized title with its year. The
facet rows do not sum to the total, because one work can be a hit in several facets. `Gx` is my own
facet for the extra keyword queries.

## 2. What failed or fell short

Read this section before relying on the counts.

1. **One source for the questions, not two.** Scholar Gateway refused all three attempts with
   `ACCESS_DENIED`. Each FACETS question therefore ran in Consensus only. Rules for S2 ask for two
   sources per facet. For my facets the second source is the lead's `tools/search.py` run. The
   citation snowball and the `Gx` queries below add to it but do not replace a second question
   search.
2. **OpenAlex refuses list queries.** From about 06:33 EST every OpenAlex query with `filter=` or
   `search=` returned HTTP 429. The response headers at 07:02 EST read `x-ratelimit-limit: 1000`,
   `x-ratelimit-remaining: 0` and `retry-after: 79749`, which puts the reset near 05:11 EST on
   2026-12-19. Lookups of a single work (`works/<id>`, `works/doi:<doi>`) still answer. My own run made
   12 list calls that succeeded before the refusal. I sent no key and no email, so the limit is
   presumably counted per network address and shared with other processes on this machine; I did not
   confirm that. Three effects:
   - I have OpenAlex citing lists for four seeds only (section 6).
   - `tools/search.py` got nothing from OpenAlex for any `Gx` query.
   - As of 07:02 EST, `SEARCH_LOG.md` shows the same 429 on 26 of its 35 OpenAlex rows (F2, F3 and
     `Gx`; the nine F1 rows succeeded) and a 429 from Semantic Scholar on 32 of 35 rows. The lead's
     facet runs are therefore resting on Crossref and arXiv for most queries.
3. **Consensus citing lists are capped.** Each call returns at most 100 citing works for its whole
   group of seeds, in Consensus's default order. Eight of nine calls hit the cap, so those lists are
   partial.
4. **Three seeds have no reference list in OpenAlex**: Tang 2023, Sun 2025 and Jovanovic 2026.
5. **Abstracts only, and not stored.** I read no full text. `S2A.jsonl` holds no abstracts. The
   abstracts I quote in `S2A_NOTES.md` came from the Consensus results of this session; a parsed copy
   is in the scratch folder named in section 9, which a reboot can clear.
6. **Five records did not parse fully** (section 8).

## 3. Scholar Gateway

Tool `mcp__claude_ai_Scholar_Gateway__semanticSearch`. Each attempt returned
`ACCESS_DENIED: Access denied` and no records. I did not try to get around it.

| Time (UTC) | Query | Parameters | Result |
|---|---|---|---|
| 11:27:23 | Does checking and correcting generative AI output take back the time the tool saves? | start_year=2023, topN=20 | ACCESS_DENIED |
| 11:27:28 | Is monitoring an automated system more tiring or stressful for human operators than performing the task manually? | topN=15 | ACCESS_DENIED |
| 11:37:05 | Is it the supervision of artificial intelligence output, rather than the amount of artificial intelligence use, that exhausts knowledge workers? | topN=20 | ACCESS_DENIED |

## 4. Consensus question searches

Tool `mcp__claude_ai_Consensus__search`, between 11:26:48 and 11:28:01 UTC. One search per question.
The query is the question from FACETS.md, word for word (checked by script: all 17 strings occur in
FACETS.md). `page_size=100` on every call. `year_min=2023` on F1, F2 and G, whose date window is 2023
to 2026; no filter on F3, F9, F12 and F13. To repeat a search, send the same three arguments.

| Facet | Q | Question (query text, verbatim) | Filter | n | In registry | Top three ids (DOI) |
|---|---|---|---|---|---|---|
| F1 | 1 | Does checking and correcting generative AI output take back the time the tool saves? | year_min=2023 | 99 | 9 | 10.1080/17439884.2025.2537959; 10.2139/ssrn.6469865; 10.1145/3803437.3806710 |
| F1 | 2 | How much of knowledge workers' AI-assisted work is verification, and is it tiring? | year_min=2023 | 99 | 8 | 10.1145/3706598.3713778; 10.2139/ssrn.6469865; 10.1145/3772318.3791176 |
| F1 | 3 | Do workers skip verification of AI output when they are tired or overloaded? | year_min=2023 | 98 | 11 | 10.2139/ssrn.6832998; https://consensus.app/papers/details/w:e20754d4-2565-4edf-8f40-c13d6db25f62/; 10.2139/ssrn.6473740 |
| F2 | 1 | Does using generative AI at work raise or lower burnout? | year_min=2023 | 100 | 7 | 10.1145/3786581.3786934; 10.5281/zenodo.21071873; 10.3389/fpsyg.2026.1922281 |
| F2 | 2 | Why do some employees find AI-assisted work exhausting while others find it a relief? | year_min=2023 | 100 | 0 | 10.5281/zenodo.19368185; 10.1177/10596011261442927; 10.1016/j.ssmph.2026.101945 |
| F2 | 3 | Does generative AI intensify work rather than reduce it? | year_min=2023 | 100 | 7 | 10.1016/j.chbr.2025.100652; 10.1126/science.adh2586; 10.1093/qje/qjae044 |
| F3 | 1 | Is monitoring an automated system more tiring or stressful than doing the task by hand? | none | 100 | 3 | 10.1177/00187208221103922; 10.1177/00187208261470933; https://consensus.app/papers/details/w:f6a26660-a2c6-4dc5-9c27-02306da7d57a/ |
| F3 | 2 | What does human factors research conclude about the workload of supervising automation? | none | 99 | 6 | 10.1177/00187208221077804; 10.1016/j.chb.2025.108690; 10.1016/j.trf.2018.11.006 |
| F3 | 3 | Does supervising reliable automation cause fatigue, boredom or stress in operators? | none | 98 | 4 | 10.1093/iwc/iws011; 10.1177/1541931218621019; 10.1088/1361-6579/ae45e9 |
| F9 | 1 | What remedies did human factors research propose for the burden of supervising automation? | none | 99 | 6 | 10.1177/00187208221077804; 10.1080/1463922x.2018.1528484; 10.1080/1463922x.2020.1753260 |
| F9 | 2 | Do the lessons of automation research apply to knowledge workers using generative AI? | none | 100 | 7 | 10.1080/10447318.2024.2405782; 10.1093/qje/qjae044; 10.3390/knowledge5040022 |
| F12 | 1 | What explains why generative AI helps some workers and harms others? | none | 96 | 9 | 10.1093/qje/qjae044; 10.1002/job.2735; 10.48550/arxiv.2509.15265 |
| F12 | 2 | Do self-efficacy and AI literacy protect employees from AI-related stress? | none | 100 | 1 | 10.1057/s41599-024-04018-w; 10.63544/ijss.v4i4.191; 10.3389/fpubh.2026.1857108 |
| F13 | 1 | How did translators experience the move from translating to post-editing machine translation? | none | 100 | 0 | 10.5565/rev/tradumatica.504; 10.1075/ts.18014.moo; 10.26034/cm.jostrans.2019.177 |
| F13 | 2 | Does reviewing machine-generated output tire professionals more than producing it themselves? | none | 100 | 5 | 10.1080/10447318.2024.2405782; 10.5281/zenodo.20309158; 10.2139/ssrn.7260822 |
| G | 1 | Is it the supervision of AI, rather than the amount of AI use, that exhausts workers? | year_min=2023 | 100 | 0 | 10.2139/ssrn.6503239; 10.3389/fpsyg.2026.1922281; 10.12961/aprl.2024.27.03.02 |
| G | 2 | Has anyone shown that coordinating with AI is less straining than supervising it? | year_min=2023 | 100 | 11 | 10.1007/s43681-024-00489-4; 10.1002/job.70000; 10.1145/3581641.3584052 |

Consensus returned fewer than 100 records for seven questions. Each record carries a title, a Consensus
link, a truncated author string, a date, a citation count, a venue, usually a DOI, an abstract, and
Consensus's own study-type label. It carries no OpenAlex id, work type or open-access link, so `type`
and `oa_url` are null on these lines and the study-type label sits in `consensus_study`.

**Title lookup.** One more search, at 11:36:56 UTC, used the title "Ten challenges for making
automation a team player in joint human-agent activity" with `page_size=5`. Its purpose was to find
which Consensus id belongs to Klein et al. 2004 (section 5). The five hits are in `S2A.jsonl` under
F9 with `"lookup": true`: 10.1109/mis.2004.74; 10.1002/aaai.70092; 10.1177/21695067231193646;
10.1109/tem.2023.3331369; 10.1002/jls.70003.

## 5. Citing works from Consensus

Tool `mcp__claude_ai_Consensus__get_citations`, between 11:34:40 and 11:35:47 UTC. Arguments: the seed
DOIs of one group, `page_size=100`, and `year_min=2023` on the two calls whose seeds are old and
heavily cited. I left the sort at its default. The tool accepts one call per second; calls I had sent
together were refused and returned nothing, and I sent them again one at a time. Source value in
`S2A.jsonl`: `consensus_snowball_citing`.

| Call | Facet(s) | Seed DOIs | Filter | n | In registry | Top three ids |
|---|---|---|---|---|---|---|
| C1 | F2 | 10.1057/s41599-024-04018-w; 10.1002/job.70000; 10.1177/01492063241266503; 10.1037/apl0001103; 10.3389/fpsyg.2026.1922281; 10.1016/j.ssmph.2026.101945 | none | 100 | 1 | 10.1016/j.ssci.2025.106872; 10.1016/j.hrmr.2026.101152; 10.1016/j.techsoc.2026.103533 |
| C2 | G | 10.2139/ssrn.6503239; 10.3389/fpsyg.2026.1914119; 10.1038/s41598-026-42312-6; 10.1145/3742413.3789100; 10.12961/aprl.2024.27.03.02; 10.5281/zenodo.20309158; 10.1109/haxd70072.2026.11621047 | none | 97 | 2 | 10.1145/3805689.3812265; 10.1145/3772318.3790696; 10.3389/fpubh.2026.1857108 |
| C3 | F3 | 10.1518/001872008x312152; 10.1016/0005-1098(83)90046-8 | year_min=2023 | 100 | 6 | 10.1080/10447318.2024.2405782; 10.1145/3637865; 10.1016/j.oceaneng.2024.117257 |
| C4 | F3 | 10.1177/00187208221103922; 10.1016/j.trf.2018.11.006; 10.1093/iwc/iws011 | none | 100 | 2 | 10.1177/00187208251323132; 10.1016/j.trf.2025.03.022; 10.1080/00140139.2024.2425953 |
| C5 | F9 | 10.1080/10447318.2024.2405782; 10.1007/s43681-024-00489-4; 10.1177/00187208211037457; 10.1080/00140139.2026.2686284; 10.48550/arxiv.2412.15030 | none | 100 | 2 | 10.1145/3706598.3713778; 10.1145/3706599.3706745; 10.48550/arxiv.2508.21036 |
| C6 | F12 | 10.1145/3613904.3642902; 10.1037/apl0001296; 10.1016/j.actpsy.2026.107841; 10.1057/s41599-026-09184-7 | none | 100 | 11 | 10.48550/arxiv.2609.20143; 10.1007/s11573-026-01290-x; 10.1145/3706598.3713778 |
| C7 | F13 | 10.26034/cm.jostrans.2016.303; 10.1075/ts.18014.moo | none | 100 | 0 | 10.1007/s10579-021-09537-5; 10.1057/s41599-023-02285-7; 10.4324/9781315311258 |
| C8 | F13 | 10.1056/aip2400979; 10.1001/jamanetworkopen.2024.48714; 10.1001/jamanetworkopen.2024.6565 | none | 100 | 1 | 10.1038/s41746-026-02450-7; 10.3348/kjr.2025.0071; 10.1145/3706598.3713118 |
| C9 | F13, F9 | 10.1109/mis.2004.74; 10.1093/jamia/ocw105; 10.1186/s12911-017-0430-8 | year_min=2023 | 100 | 2 | 10.2196/96152; 10.63125/ac09sa31; 10.3389/fdgth.2026.1887161 |

Call C2 returned 97 records, which is the whole list for its seven seeds. The other eight calls
returned 100, the cap.

Links per seed (a citing work can cite several seeds of its call):

| Call | Seed DOI | Citing records linked |
|---|---|---|
| C1 | 10.1057/s41599-024-04018-w | 33 |
| C1 | 10.1002/job.70000 | 15 |
| C1 | 10.1177/01492063241266503 | 40 |
| C1 | 10.1037/apl0001103 | 65 |
| C1 | 10.3389/fpsyg.2026.1922281 | 0 |
| C1 | 10.1016/j.ssmph.2026.101945 | 2 |
| C2 | 10.2139/ssrn.6503239 | 1 |
| C2 | 10.3389/fpsyg.2026.1914119 | 1 |
| C2 | 10.1038/s41598-026-42312-6 | 50 |
| C2 | 10.1145/3742413.3789100 | 17 |
| C2 | 10.12961/aprl.2024.27.03.02 | 18 |
| C2 | 10.5281/zenodo.20309158 | 1 |
| C2 | 10.1109/haxd70072.2026.11621047 | 9 |
| C3 | 10.1518/001872008x312152 | 42 |
| C3 | 10.1016/0005-1098(83)90046-8 | 95 |
| C4 | 10.1177/00187208221103922 | 19 |
| C4 | 10.1016/j.trf.2018.11.006 | 65 |
| C4 | 10.1093/iwc/iws011 | 31 |
| C5 | 10.1080/10447318.2024.2405782 | 59 |
| C5 | 10.1007/s43681-024-00489-4 | 16 |
| C5 | 10.1177/00187208211037457 | 18 |
| C5 | 10.1080/00140139.2026.2686284 | 0 |
| C5 | 10.48550/arxiv.2412.15030 | 12 |
| C6 | 10.1145/3613904.3642902 | 93 |
| C6 | 10.1037/apl0001296 | 9 |
| C6 | 10.1016/j.actpsy.2026.107841 | 0 |
| C6 | 10.1057/s41599-026-09184-7 | 0 |
| C7 | 10.26034/cm.jostrans.2016.303 | 62 |
| C7 | 10.1075/ts.18014.moo | 61 |
| C8 | 10.1056/aip2400979 | 17 |
| C8 | 10.1001/jamanetworkopen.2024.48714 | 24 |
| C8 | 10.1001/jamanetworkopen.2024.6565 | 62 |
| C9 | 10.1109/mis.2004.74 | 10 |
| C9 | 10.1093/jamia/ocw105 | 69 |
| C9 | 10.1186/s12911-017-0430-8 | 38 |

Four seeds have no citing work in the page returned: 10.3389/fpsyg.2026.1922281,
10.1080/00140139.2026.2686284, 10.1016/j.actpsy.2026.107841 and 10.1057/s41599-026-09184-7.

Three things to know about these records:

- **Seed ids.** Consensus names the seeds a record cites by its own ids. I matched those ids to DOIs
  from my search records. Three ids were not in my records. One I confirmed with the title lookup
  above (Klein et al. 2004, 10.1109/mis.2004.74). Two I inferred, because each was the only seed of
  its call left unmatched: Bainbridge 1983 (10.1016/0005-1098(83)90046-8, call C3) and Ancker et al.
  2017 (10.1186/s12911-017-0430-8, call C9).
- **Facet of call C9.** Its seeds belong to F9 (Klein) and F13 (Lyell, Ancker). Each record takes the
  facet of the first seed it cites: 7 records went to F9 and 93 to F13.
- **Summaries are not abstracts.** For many citing records Consensus returned a one-line "Takeaway"
  that it wrote itself. I stored none of them and quoted none.

## 6. OpenAlex snowball

Seeds: 38 works, four to six per facet. Thirty-five are the strongest hits of the question searches.
Three are anchors the lab already holds, which the question searches did not return; I took their
DOIs from the registry (Bainbridge 1983, `bainbridge1983ironies`; Klein et al. 2004, `klein2004ten`;
Ancker et al. 2017, `ancker2017effects`). For each seed I fetched its reference list; for four seeds I also
fetched citing works before OpenAlex refused list queries. Every request carried the
header `User-Agent: algorithmacy-cmr-library/1.0` and no key, email or name.

Requests, so that the run can be repeated:

- Seed: `https://api.openalex.org/works/doi:<doi>?select=id,doi,title,publication_year,cited_by_count,referenced_works,authorships,primary_location,type,open_access`
- References, list mode (first four seeds): `https://api.openalex.org/works?filter=openalex:<id>|<id>|…&per-page=50&select=<fields>`
- References, singleton mode (the other 34 seeds): `https://api.openalex.org/works/<id>?select=<fields>`, one call per reference, 0.25 s apart
- Citing works (first four seeds): `https://api.openalex.org/works?filter=cites:<id>&per-page=200&page=<n>&sort=cited_by_count:desc&select=<fields>`, at most two pages
- `<fields>` is `id,doi,title,publication_year,type,authorships,primary_location,open_access,cited_by_count`

For a seed with more than 400 citing works the script adds a keyword condition to the citing query.
Only Lee et al. 2025 met it (1,797 citing works). The condition was
`title_and_abstract.search:verification OR verifying OR oversight OR supervision OR supervising OR supervisory OR fatigue OR burnout OR exhaustion OR workload OR strain OR technostress OR "well-being"`;
335 citing works matched and I kept all of them.

| Facet | Seed (my label) | Seed DOI | OpenAlex id | Refs listed | Refs kept | Citing hits kept | Fetch |
|---|---|---|---|---|---|---|---|
| F1 | Lee 2025 CHI critical thinking | 10.1145/3706598.3713778 | W4409885395 | 122 | 122 | 335 of 1,797 (keyword filter) | list |
| F1 | Fan 2026 CHI When Help Hurts | 10.1145/3772318.3791176 | W7153857744 | 54 | 54 | 14 of 14 | list |
| F1 | Selwyn 2025 When the prompting stops | 10.1080/17439884.2025.2537959 | W4412647175 | 26 | 26 | 126 of 128 | list |
| F1 | Kelley 2026 AIES Why and how people check | 10.1609/aies.v9i2.43242 | W7215094607 | 25 | 25 | 0 of 0 | list |
| F1 | Huemmer 2026 Verification bottleneck three-wave | 10.1109/haxd70072.2026.11621047 | W7171517979 | 62 | 62 | not run (429) | singleton |
| F2 | Kim 2024 HSSC self-efficacy | 10.1057/s41599-024-04018-w | W4404448165 | 93 | 93 | not run (429) | singleton |
| F2 | Klonek 2025 JOB AI stress text mining | 10.1002/job.70000 | W4411568224 | 101 | 101 | not run (429) | singleton |
| F2 | Shao 2024 JOM daily augmentation AI | 10.1177/01492063241266503 | W4401185653 | 154 | 154 | not run (429) | singleton |
| F2 | Tang 2023 JAP No person is an island | 10.1037/apl0001103 | W4380354469 | 0 | 0 | not run (429) | singleton |
| F2 | Fang 2026 Front Psych burnout systematic review | 10.3389/fpsyg.2026.1922281 | W7215066948 | 55 | 55 | not run (429) | singleton |
| F2 | Savolainen 2026 three-wave work exhaustion | 10.1016/j.ssmph.2026.101945 | W7166554594 | 40 | 40 | not run (429) | singleton |
| F3 | Warm 2008 Vigilance requires hard mental work | 10.1518/001872008x312152 | W2056699334 | 77 | 77 | not run (429) | singleton |
| F3 | Bainbridge 1983 Ironies of automation | 10.1016/0005-1098(83)90046-8 | W2008653298 | 24 | 24 | not run (429) | singleton |
| F3 | Greenlee 2022 vigilance decrement automated driving | 10.1177/00187208221103922 | W4281701806 | 58 | 58 | not run (429) | singleton |
| F3 | Stapel 2018 monitoring higher cognitive load | 10.1016/j.trf.2018.11.006 | W2904863956 | 46 | 46 | not run (429) | singleton |
| F3 | Cummings 2013 Boredom and distraction supervisory control | 10.1093/iwc/iws011 | W1920314056 | 70 | 70 | not run (429) | singleton |
| F9 | Simkute 2024 Ironies of generative AI | 10.1080/10447318.2024.2405782 | W4403430763 | 137 | 137 | not run (429) | singleton |
| F9 | Tsamados 2024 from supervision to teaming | 10.1007/s43681-024-00489-4 | W4399070176 | 74 | 74 | not run (429) | singleton |
| F9 | Klein 2004 Ten challenges team player | 10.1109/mis.2004.74 | W2026272086 | 17 | 17 | not run (429) | singleton |
| F9 | Calhoun 2021 Adaptable not adaptive automation | 10.1177/00187208211037457 | W3195834837 | 38 | 38 | not run (429) | singleton |
| F9 | Pak 2026 Ergonomics GenAI complete cognitive automation | 10.1080/00140139.2026.2686284 | W4417528724 | 62 | 62 | not run (429) | singleton |
| F9 | Sarkar 2024 When Copilot becomes Autopilot | 10.48550/arxiv.2412.15030 | W4405644691 | 75 | 75 | not run (429) | singleton |
| F12 | Tankelevitch 2024 Metacognitive demands | 10.1145/3613904.3642902 | W4396832139 | 203 | 203 | not run (429) | singleton |
| F12 | Sun 2025 JAP how and for whom | 10.1037/apl0001296 | W4411346982 | 0 | 0 | not run (429) | singleton |
| F12 | Yadav 2026 AI awareness systematic review | 10.1016/j.actpsy.2026.107841 | W7213543699 | 111 | 111 | not run (429) | singleton |
| F12 | Liu 2026 HSSC AI literacy one-year longitudinal | 10.1057/s41599-026-09184-7 | W7215063865 | 76 | 76 | not run (429) | singleton |
| F13 | Koponen 2016 Is MT post-editing worth the effort | 10.26034/cm.jostrans.2016.303 | W2990147021 | 33 | 33 | not run (429) | singleton |
| F13 | Moorkens 2018 literary post-editing perceptions | 10.1075/ts.18014.moo | W2901987885 | 64 | 64 | not run (429) | singleton |
| F13 | Ohde 2025 NEJM AI Burden of reviewing LLM content | 10.1056/aip2400979 | W4406307474 | 5 | 5 | not run (429) | singleton |
| F13 | Liu 2024 JAMA Netw Open AI and radiologist burnout | 10.1001/jamanetworkopen.2024.48714 | W4404634677 | 39 | 39 | not run (429) | singleton |
| F13 | Lyell 2016 Automation bias and verification complexity | 10.1093/jamia/ocw105 | W2512902140 | 53 | 53 | not run (429) | singleton |
| F13 | Ancker 2017 alert fatigue | 10.1186/s12911-017-0430-8 | W2605753964 | 40 | 40 | not run (429) | singleton |
| G | Tripp 2026 SSRN Supervisory paradox | 10.2139/ssrn.6503239 | W7148913222 | 70 | 70 | not run (429) | singleton |
| G | Zhang 2026 Front Psych vigilance cost of AI delegation | 10.3389/fpsyg.2026.1914119 | W7214164878 | 49 | 49 | not run (429) | singleton |
| G | Lee 2026 Sci Rep relying vs active collaboration | 10.1038/s41598-026-42312-6 | W7136034691 | 41 | 41 | not run (429) | singleton |
| G | Faas 2026 oversight work design theory | 10.1145/3742413.3789100 | W4416057971 | 88 | 88 | not run (429) | singleton |
| G | Castiblanque 2024 AI uses psychosocial risks Europe | 10.12961/aprl.2024.27.03.02 | W4407305925 | 34 | 34 | not run (429) | singleton |
| G | Jovanovic 2026 Zenodo AI oversight tax | 10.5281/zenodo.20309158 | W7161821109 | 0 | 0 | not run (429) | singleton |

Notes on this table:

- "Refs listed" is the length of the seed's `referenced_works`; "Refs kept" is the number of lines in
  `S2A.jsonl`. They agree for every seed.
- Fourteen references needed a second try, all by singleton lookup, and all then came back. List mode
  had dropped one reference for each of the four F1 seeds (three distinct works: W6884737364,
  W6959573698, W7072300843). Singleton mode had failed on four references of Liu 2026 and six of
  Moorkens 2018. These lines carry `"fetch": "singleton-retry"`.
- Selwyn 2025: OpenAlex counts 128 citing works and returned 126.
- The 34 seeds marked "not run (429)" have no OpenAlex citing list. Their citing works come from
  Consensus (section 5).
- `rank` on a reference line fetched in singleton mode is its position in the seed's reference list;
  in list mode it is the order in which OpenAlex returned the references. On a citing line it is the
  position in the result sorted by citation count.

## 7. Extra keyword queries (facet `Gx`) and DOI lookups

The brief allows extra keyword queries through `tools/search.py` under a facet id that ends in `x`. I
ran one command, from the library folder, at 11:37:37 UTC:

```
python3 -I tools/search.py Gx "supervisory cognitive load AI delegation" "AI process vigilance employees delegation" "accountability without authorship AI output" "AI brain fry employees monitoring verifying" "AI fatigue monitoring AI systems workload employees" "verification burden role conflict cognitive exhaustion generative AI" "human-AI team processes AI control employee stress" "passive reliance versus active collaboration with AI employee well-being"
```

The queries come from the vocabulary of the near-rival papers the question searches had found. The
tool wrote `search/Gx.jsonl` (204 lines) and, as it always does, appended its own 32 rows to
`SEARCH_LOG.md`; those rows start `| 2026-12-18 | Gx |`. The tool writes a hit only once per facet
file, so 204 of the 240 records returned are in the file. I copied the 204 into `S2A.jsonl` with
source `search.py-x` and the original source in `sub_source`.

| Query | Source | n returned | New hits written to Gx.jsonl | Top three ids, or error |
|---|---|---|---|---|
| supervisory cognitive load AI delegation | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| supervisory cognitive load AI delegation | crossref | 20 | 20 | 10.2139/ssrn.6503239; 10.2139/ssrn.6810021; 10.2139/ssrn.5934297 |
| supervisory cognitive load AI delegation | semanticscholar | 0 | 0 | HTTPError: HTTP Error 429: |
| supervisory cognitive load AI delegation | arxiv | 10 | 10 | arxiv:2604.04522v1; arxiv:2611.23795v1; arxiv:2507.07037v2 |
| AI process vigilance employees delegation | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| AI process vigilance employees delegation | crossref | 20 | 18 | 10.3389/fpsyg.2026.1914119; 10.2139/ssrn.6503239; 10.2139/ssrn.4807392 |
| AI process vigilance employees delegation | semanticscholar | 0 | 0 | HTTPError: HTTP Error 429: |
| AI process vigilance employees delegation | arxiv | 10 | 3 | arxiv:2604.04522v1; arxiv:2603.28944v2; arxiv:2610.30752v1 |
| accountability without authorship AI output | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| accountability without authorship AI output | crossref | 20 | 20 | 10.2139/ssrn.6001254; 10.2139/ssrn.7148562; 10.31219/osf.io/teymn |
| accountability without authorship AI output | semanticscholar | 0 | 0 | HTTPError: HTTP Error 429: |
| accountability without authorship AI output | arxiv | 10 | 6 | arxiv:2603.28944v2; arxiv:2501.02842v1; arxiv:2611.09870v1 |
| AI brain fry employees monitoring verifying | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| AI brain fry employees monitoring verifying | crossref | 20 | 20 | 10.14740/aicm29; 10.58806/ijsshmr.2026.v5i8n16; 10.4095/308297 |
| AI brain fry employees monitoring verifying | semanticscholar | 0 | 0 | HTTPError: HTTP Error 429: |
| AI brain fry employees monitoring verifying | arxiv | 10 | 4 | arxiv:2603.28944v2; arxiv:0412590v2; arxiv:2611.09870v1 |
| AI fatigue monitoring AI systems workload employees | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| AI fatigue monitoring AI systems workload employees | crossref | 20 | 18 | 10.4018/979-8-3693-5385-1.ch002; 10.2139/ssrn.5434605; 10.63646/datamind.2025.030202 |
| AI fatigue monitoring AI systems workload employees | semanticscholar | 0 | 0 | HTTPError: HTTP Error 429: |
| AI fatigue monitoring AI systems workload employees | arxiv | 10 | 4 | arxiv:2603.28944v2; arxiv:2611.09870v1; arxiv:2501.02842v1 |
| verification burden role conflict cognitive exhaustion generative AI | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| verification burden role conflict cognitive exhaustion generative AI | crossref | 20 | 20 | 10.3389/fpsyg.2026.2047718; 10.83842/generativeaiver; 10.26619/2183-4822.2026.cj.5 |
| verification burden role conflict cognitive exhaustion generative AI | semanticscholar | 0 | 0 | HTTPError: HTTP Error 429: |
| verification burden role conflict cognitive exhaustion generative AI | arxiv | 10 | 4 | arxiv:2501.02842v1; arxiv:2603.28944v2; arxiv:2611.09870v1 |
| human-AI team processes AI control employee stress | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| human-AI team processes AI control employee stress | crossref | 20 | 20 | 10.1002/job.70000; 10.1007/s43681-024-00647-8; 10.4324/9781003474265-3 |
| human-AI team processes AI control employee stress | semanticscholar | 0 | 0 | HTTPError: HTTP Error 429: |
| human-AI team processes AI control employee stress | arxiv | 10 | 9 | arxiv:2504.16770v1; arxiv:2504.14689v1; arxiv:2504.14996v1 |
| passive reliance versus active collaboration with AI employee well-being | openalex | 0 | 0 | HTTPError: HTTP Error 429: Too Many Requests |
| passive reliance versus active collaboration with AI employee well-being | crossref | 20 | 20 | 10.1145/3749728.3749732; 10.1145/3749728.3749731; 10.4018/979-8-3373-4227-6.ch014 |
| passive reliance versus active collaboration with AI employee well-being | semanticscholar | 0 | 0 |  |
| passive reliance versus active collaboration with AI employee well-being | arxiv | 10 | 8 | arxiv:2203.12318v1; arxiv:2412.04796v1; arxiv:2511.23376v1 |

Crossref and arXiv returned titles without abstracts, so every `Gx` hit is a title-only lead.

**DOI lookups.** FACETS.md names three leads for G by DOI. The searches returned one of them. I looked
all three up at `https://api.openalex.org/works/doi:<doi>` (source value `openalex_lookup`):

| DOI | OpenAlex id | Record |
|---|---|---|
| 10.17605/osf.io/p47cy | W7166744605 | Götmann 2026, "Thriving or Straining with AI: Motivational Pathways of Resources and Demands in AI-Augmented Work"; OpenAlex type `study-registration` |
| 10.2139/ssrn.7479579 | W7213611386 | Dhiman 2026, "Verification Fatigue in Human-in-the-Loop Creative Review Pipelines Structured Checklists as a Countermeasure to Automation Bias in Brand-Asset Review"; type `preprint` |
| 10.2139/ssrn.7743840 | W7242389824 | Coqueret 2026, "From Burnout to Bot-out: AI Supervision and Isolation in Managerial Exhaustion"; type `preprint` |

## 8. How `S2A.jsonl` is built

One line per hit; 5,588 lines; nothing is merged, so a work returned by three searches has three
lines.

- **Fields on every line:** `facet`, `source`, `query` or `seed`, `rank`, `id`, `doi`, `title`, `year`,
  `first_author`, `venue`, `type`, `oa_url`, `cited_by`, `date`, `source_tier`, `tier_basis`,
  `in_registry`. A field the source did not give is null.
- **`source` values:** `consensus`, `openalex_snowball_refs`, `openalex_snowball_citing` and
  `search.py-x` are the brief's. I added two: `consensus_snowball_citing` (section 5) and
  `openalex_lookup` (section 7). `scholar_gateway` does not occur, because that source returned
  nothing.
- **`id`:** the OpenAlex id where OpenAlex gave the record; otherwise `doi:<doi>`; otherwise the
  Consensus link or the arXiv id.
- **`seed`:** on OpenAlex lines, the seed's OpenAlex id, with its DOI in `seed_doi`. On Consensus citing
  lines, the list of seed DOIs the record cites, with the whole call in `seed_call`.
- **`in_registry`:** the key in `~/iit-playground/cmr_algorithmacy_local/registry.tsv`, or null. I
  match on DOI first. Without a DOI match I match on first-author surname, year and a normalized title
  at least 0.85 similar. Of the 328 matched lines, 298 matched on DOI and 30 on the second rule; I
  checked the 16 works behind those 30 by eye and all are right. Where a DOI has several keys,
  `in_registry` is the first in file order and `in_registry_all` lists them.
- **`source_tier`:** a rule applied to the record, not a check of the venue.
  - Consensus lines: `preprint` if Consensus flags a preprint, or the venue or DOI prefix is a preprint
    server (arXiv, SSRN, OSF, Zenodo, Research Square, PsyArXiv and similar, and working-paper series);
    `grey` for *Harvard Business Review*, *MIT Sloan Management Review* and consultancy outlets;
    `proceedings` if the venue string names a conference, symposium, workshop or proceedings;
    `peer-reviewed` for any other named venue; `unknown` with no venue.
  - OpenAlex lines: `preprint` for type preprint or a repository source; `book` for books and chapters;
    `thesis` for dissertations; `grey` for reports, datasets, registrations, editorials and letters;
    `proceedings` for a conference source; `peer-reviewed` for a journal source; `unknown` otherwise.
  - `Gx` lines: the same idea from the Crossref type.
  - `peer-reviewed` therefore means "a journal is named"; nobody confirmed peer review. `book`,
    `thesis` and `unknown` are my additions to the brief's five tiers. No line is tiered `web`.

| Tier value | Hits | Unique works |
|---|---|---|
| peer-reviewed | 3913 | 3105 |
| preprint | 672 | 546 |
| proceedings | 649 | 503 |
| book | 243 | 237 |
| unknown | 62 | 59 |
| grey | 46 | 45 |
| thesis | 3 | 2 |

The unique-work column sums to more than 4,484 because a few works carry different tiers from
different sources.

Known defects in the records:

- Five records did not parse fully and are flagged in the file (`parse_ok: false` or `meta_unparsed`):
  F3 question 3, rank 69 (a header reading NASA/TM-2001-211413, no date or venue), and four citing
  records of call C2 (ranks 32, 39, 43 and 71) whose author and date line had an unexpected form.
- Two `Gx` lines have no title; both are Crossref grant records.
- Tier misfires I noticed while reading: AHFE International is tiered `peer-reviewed` though it is a
  conference series; a 1980 report with the venue "PsycEXTRA Dataset" is tiered `peer-reviewed`; some
  repository copies of conference papers are tiered `preprint`.
- Years are as returned. Crossref dates Han's *Computers in Human Behavior* article 2027. Consensus
  dates a Sheridan paper 2002 whose DOI carries 1995.

## 9. Checks run on the three files

- `S2A.jsonl`: 5,588 lines, each parses as JSON; no line lacks a required field, an `id`, or a `query`
  or `seed`; every `date` is 2026-12-18.
- `S2A_NOTES.md` against the records, after folding curly quotes and non-breaking hyphens:
  - 98 strings are marked "(abstract)". 82 occur word for word in the abstract of a question-search
    record. 15 occur in the abstract text of a citing-list record, which is the unlabelled text
    Consensus returns where it has no "Takeaway". One (Johnson and Bradshaw 2026) occurs in the
    abstract shown by the title lookup; I confirmed it in the saved tool result.
  - 136 DOIs appear in the notes; all are in `S2A.jsonl` as a hit or a seed.
  - 130 entries give author, year, title and DOI together. 118 give the record's full title, 12 a
    shortened one, and none a wrong title or year.
  - The 21 title-only leads (G items 8 to 10 and "From the reference lists") match their records on
    title, first author and year.
- I did not check any record against the publisher's page, and I read no full text.

The scripts and parsed records are in the session scratch folder,
`/private/tmp/claude-501/s/109015803550/scratchpad/s2a/` (`parse_consensus.py`, `parse_citations.py`,
`snowball.py`, `snowball_refs.py`, `build_s2a.py`, `log_tables.py`, `check_notes.py`;
`consensus_records.json` holds the abstracts). The folder is temporary. I changed no file in the
library other than `search/S2A.jsonl`, `search/S2A_LOG.md` and `search/S2A_NOTES.md`; `tools/search.py`
wrote `search/Gx.jsonl` and the `Gx` rows of `SEARCH_LOG.md`. I committed nothing.
