# S2B search log

Run `cmr-lib-2026-12`, stage S2 (search), part B. Facets F4, F5, F6, F7, F10, F11 and the F8 venue scan.
All searches ran on 2026-12-18. Hits are in `S2B.jsonl`; what matters for the gap test is in
`S2B_NOTES.md`. I did not write to `SEARCH_LOG.md` or any `F*.jsonl`, and I did not run `tools/search.py`.

## Totals

| | Count |
|---|---|
| Consensus searches that returned results | 20 (14 facet Questions, 6 extra questions) |
| Consensus citation-graph calls | 2 (citing works and references for five F4 seeds) |
| Semantic Scholar graph lookups | 56 calls for 28 seeds (26 seeds returned records) |
| Crossref reference lists | 6 seeds |
| OpenAlex venue listings | 4 sources (CMR 118, MIT SMR 103, HBR 0, Business Horizons 333) |
| Web searches for the venue scan | 12 |
| Venue pages read through WebFetch | 54 fetches (47 cmr.berkeley.edu, 6 hbr.org, 1 sloanreview.mit.edu) |
| Hits written to `S2B.jsonl` | 4,484 |
| Unique works (by DOI, else title and year) | 3,535 |
| Unique works already in `registry.tsv` | 232 (228 distinct keys) |

Per facet (hits / unique works / distinct registry keys): F4 646 / 537 / 37; F5 847 / 692 / 76;
F6 659 / 605 / 48; F7 452 / 417 / 25; F10 846 / 677 / 61; F11 492 / 440 / 64; F8 542 / 541 / 10.
A work found under two facets counts in each.

By source: consensus 880; consensus_snowball_citing 40; consensus_snowball_refs 40;
s2_snowball_citing 1,233; s2_snowball_refs 1,416; crossref_snowball_refs 491; openalex_venue 295;
venue_site 89 (86 pieces; three carry two facets).

## Sources and their state on 2026-12-18

| Source | State | What I did |
|---|---|---|
| Consensus (`search`) | Worked. One call of 21 was rate-limited and succeeded on retry. | Ran every facet Question once at page_size 50, no filters except `year_min=2023` on F11 (FACETS rule 6). Six extra questions at page_size 30. No sign-up or upgrade message came back. |
| Scholar Gateway (`semanticSearch`) | **Unavailable.** Three attempts, each `ACCESS_DENIED: Access denied`. | Nothing retrieved. No facet has a Scholar Gateway hit. |
| Semantic Scholar paper search | **Unusable.** The first facet Question returned HTTP 200 with total 0; the next calls returned HTTP 429 through five retries. I stopped the job. | FACETS rule 1 names Semantic Scholar for the Questions, so I tried it when Scholar Gateway failed. No hits. |
| OpenAlex | Worked for the venue listings early in the session. **The shared no-key daily budget then ran out** (HTTP 429, "Insufficient budget", `x-ratelimit-remaining: 0`; resets 10:11 UTC). | Venue listings only. No OpenAlex snowball and no OpenAlex enrichment. I did not request an API key because that needs an email address. |
| Semantic Scholar graph (`/paper/{id}/citations`, `/references`) | Worked. | Substitute for the OpenAlex snowball. |
| Crossref | Worked. | Reference lists for six seeds; type, title, first author and year for 1,241 DOIs. |
| WebSearch, WebFetch | Worked. | F8 venue scan. |

## Deviations from the brief

1. **Second source.** The brief asked for Consensus and Scholar Gateway. Scholar Gateway was denied and
   Semantic Scholar search was rate-limited, so the Questions ran on Consensus alone. The second source
   for these facets is the snowball below and the lead's own `search.py` runs.
2. **Snowball source.** The brief asked for OpenAlex. Its budget was spent, so I used the Semantic Scholar
   graph for citing works and references, Crossref for six reference lists that Semantic Scholar did not
   hold, and the Consensus citation graph for the five F4 seeds. The `source` values are
   `s2_snowball_citing`, `s2_snowball_refs`, `crossref_snowball_refs`, `consensus_snowball_citing` and
   `consensus_snowball_refs`.
3. **No `search.py-x` runs.** `search.py` calls OpenAlex first, and OpenAlex was out of budget. The six
   extra questions went to Consensus and are marked "extra" in the table.
4. **Venue listings carry a further source value,** `openalex_venue`, for records listed by OpenAlex
   source id. `venue_site` is kept for pieces found on the venues' own sites.
5. **Screened lists.** Three citing lists had more than 200 entries (Parent-Rocheleau 2021, 550;
   Möhlmann 2021, 430; Green 2022, 384). I kept a citing work from these only when its title held an
   AI or algorithm word and a strain, coordination or oversight word. Those rows carry
   `title_screened: true`. Every other list is written whole. For *Business Horizons* I wrote the 74
   records with an AI word in the title (69) or the abstract (5), of 333.

## Access notes

- **robots.txt.** I read the three sites' robots.txt after a first pass, not before it. That first pass
  used `curl` with the user agent `algorithmacy-cmr-library/1.0` on 22 hbr.org pages, 10
  sloanreview.mit.edu pages, 9 cmr.berkeley.edu pages and the cmr.berkeley.edu sitemap.
  - `sloanreview.mit.edu` disallows all paths for a group that names ClaudeBot, Claude-Web, Claude-User,
    Claude-SearchBot and anthropic-ai. I stopped, deleted the ten downloaded files, and used no body
    text from them. One WebFetch of "The AI Governance Paradox" also preceded the check; the notes flag
    its author, date and one-line summary as unconfirmed. MIT SMR web pieces are listed as "located by
    search, not read". MIT SMR records with DOIs come from OpenAlex and Crossref.
  - `hbr.org` disallows ClaudeBot and anthropic-ai, not Claude-User; `User-agent: *` allows article
    paths. From hbr.org I used the title, date, authors, meta summary and teaser of each landing page.
    Every article body is paywalled (`isAccessibleForFree: false`) and I did not read one.
  - `cmr.berkeley.edu` blocks a list of AI training crawlers (ClaudeBot and anthropic-ai among them, not
    Claude-User); `User-agent: *` disallows only its PDF paths. CMR Insights pages are public; I read
    them through WebFetch.
  - The lead may want to rule on whether the curl first pass on hbr.org and cmr.berkeley.edu is
    acceptable, and whether WebFetch may read those two sites at all.
- **SAGE.** `journals.sagepub.com` returned HTTP 403 for the Ho and Yeung article. I did not retry. The
  abstract comes from OpenAlex and from the article's page on cmr.berkeley.edu.
- **Nothing was bypassed:** no paywall, bot wall or captcha.
- **Reference lists not available.** Crossref holds no reference list for Ho and Yeung (2026) or
  Kolbjørnsrud (2023); Semantic Scholar holds none for Ho and Yeung. Whether Ho and Yeung cite the
  strain literature is unknown until someone reads the article.

## Query table

`n` is the number of hits written. For snowball rows the query is the seed id and the label in brackets
is my shorthand for the seed. Top ids are the first three returned.

| # | Facet | Source | Query or seed | n | Top ids |
|---|---|---|---|---|---|
| 1 | F4 | consensus | Do people who treat AI as a collaborator fare better than people who treat it as a tool to check? (facet Question, page_size 50) | 50 | 10.1038/s41598-026-42312-6; 10.1038/s41598-025-98385-2; 10.1145/3764591 |
| 2 | F4 | consensus | Which ways of dividing work between a person and generative AI improve performance and wellbeing? (facet Question, page_size 50) | 50 | 10.1038/s41598-025-98385-2; 10.1287/orsc.2025.20702; 10.1093/qje/qjae044 |
| 3 | F5 | consensus | Does algorithmic management increase worker stress and burnout, and what buffers it? (facet Question, page_size 50) | 50 | 10.3390/bs14121123; 10.5271/sjweh.4270; 10.1108/lodj-06-2025-0424 |
| 4 | F5 | consensus | How do platform workers coordinate with customers through an algorithm? (facet Question, page_size 50) | 50 | 10.25300/misq/2021/15333; 10.1002/job.2831; 10.1002/joom.1354 |
| 5 | F6 | consensus | How should work be designed when employees collaborate with generative AI? (facet Question, page_size 50) | 50 | 10.1016/j.dss.2026.114699; 10.1145/3757595; 10.1002/job.2735 |
| 6 | F6 | consensus | Which coordination mechanisms make human–AI work effective and less demanding? (facet Question, page_size 50) | 50 | 10.3389/frobt.2026.1733942; 10.5465/amr.2024.0546; 10.1093/pnasnexus/pgag030 |
| 7 | F6 | consensus | Is generative AI a job demand or a job resource? (facet Question, page_size 50) | 50 | https://consensus.app/papers/details/w:bcb0ced2-f1f7-4b43-a756-a74f36a8ff69/; 10.3389/frai.2026.1774525; 10.1108/ejim-11-2025-1496 |
| 8 | F7 | consensus | What can managers do to reduce the strain of working with AI, and what is the evidence? (facet Question, page_size 50) | 50 | 10.1002/job.2735; 10.1007/s44163-026-01855-3; 10.4102/sajbm.v57i1.5903 |
| 9 | F7 | consensus | Does training employees to use generative AI reduce stress or improve performance? (facet Question, page_size 50) | 50 | 10.1080/23311975.2026.2706234; 10.1007/s44163-026-01855-3; 10.3389/fpubh.2026.1798423 |
| 10 | F7 | consensus | Which organizational practices make human–AI collaboration sustainable? (facet Question, page_size 50) | 50 | 10.1177/00081256231211020; 10.1007/s00146-022-01391-5; 10.5281/zenodo.21251440 |
| 11 | F10 | consensus | Is human oversight of AI effective, and what does it demand of the overseer? (facet Question, page_size 50) | 50 | 10.1145/3630106.3659051; 10.1007/s00146-023-01777-z; 10.69985/vwck1626 |
| 12 | F10 | consensus | Who bears the cost of human-in-the-loop requirements for AI? (facet Question, page_size 50) | 50 | 10.31274/cc-20261111-182; 10.1080/17579961.2023.2245683; 10.1613/jair.1.11345 |
| 13 | F11 | consensus | What does supervising several AI agents demand of a worker? (facet Question, page_size 50, year_min 2023) | 50 | 10.1080/10447318.2026.2618568; 10.48550/arxiv.2609.24234; 10.2139/ssrn.6503239 |
| 14 | F11 | consensus | Does orchestrating AI agents raise productivity at a cost in fatigue? (facet Question, page_size 50, year_min 2023) | 50 | 10.2139/ssrn.6958934; 10.2139/ssrn.5187466; 10.1093/qje/qjae044 |
| 15 | F4 | consensus | Does framing or using AI as a teammate or partner rather than a tool to supervise reduce employee stress, exhaustion or burnout? (extra, page_size 30) | 30 | 10.1002/job.70000; 10.3389/fpsyg.2026.1922281; 10.5281/zenodo.19368185 |
| 16 | F10 | consensus | Workload, stress and fatigue of human reviewers who oversee or verify AI decisions under human-in-the-loop requirements (extra, page_size 30) | 30 | 10.1145/3772318.3791176; 10.2196/93618; 10.1162/99608f92.0e98898d |
| 17 | F4 | consensus | Does using generative AI together as a team, compared with individual solitary use, change coordination, workload or wellbeing? (extra, page_size 30) | 30 | 10.1287/orsc.2025.20702; 10.1007/s12599-025-00974-y; 10.1145/3757595 |
| 18 | F11 | consensus | How many AI agents can one person supervise? Span of control, cognitive load and attention limits when a worker manages multiple AI agents (extra, page_size 30, year_min 2023) | 30 | 10.1080/10447318.2026.2618568; 10.2139/ssrn.6503239; 10.5281/zenodo.19563034 |
| 19 | F6 | consensus | Coordination theory or work design theory applied to human-AI work to reduce employee strain: roles, routines, accountability, interdependence (extra, page_size 30) | 30 | 10.1002/job.70000; 10.5465/amr.2024.0546; 10.1002/job.2735 |
| 20 | F7 | consensus | Field experiment or intervention study: redesigning work or team practices around AI to reduce employee burnout, technostress or cognitive overload (extra, page_size 30) | 30 | 10.1007/s44163-026-01855-3; 10.3389/fpsyg.2026.1922281; 10.36948/ijfmr.2026.v08i04.83720 |
| 21 | F4 | consensus_snowball_citing | 10.1002/job.70000;10.1038/s41598-026-42312-6;10.1287/orsc.2025.20702;10.2139/ssrn.6197938;10.1145/3764591 | 40 | 10.1287/isre.2024.1361; 10.1287/mnsc.2024.06740; 10.3386/w35123 |
| 22 | F4 | consensus_snowball_refs | 10.1002/job.70000;10.1038/s41598-026-42312-6;10.1287/orsc.2025.20702;10.2139/ssrn.6197938;10.1145/3764591 | 40 | 10.1093/qje/qjae044; 10.1126/sciadv.adn5290; 10.1038/s41562-024-02024-1 |
| 23 | F4 | s2_snowball_citing | DOI:10.1002/job.70000 [klonek2025] | 30 | 10.1016/j.leaqua.2026.102020; 10.1007/s10664-026-10985-2; 10.1080/0144929x.2026.2771839 |
| 24 | F4 | s2_snowball_refs | DOI:10.1002/job.70000 [klonek2025] | 76 | 10.5465/amr.2023.0117; 10.1177/01492063241289892; 10.1016/j.jvb.2024.104054 |
| 25 | F4 | s2_snowball_citing | DOI:10.1038/s41598-026-42312-6 [lee2026] | 32 | 10.1016/j.tmp.2026.101569; 10.1007/s10516-026-09844-y; 10.3389/fpsyg.2026.1970893 |
| 26 | F4 | s2_snowball_refs | DOI:10.1038/s41598-026-42312-6 [lee2026] | 39 of 45 returned | 10.3389/fpsyg.2025.1645795; 10.1596/1813-9450-11125; 10.1016/j.tics.2025.04.009 |
| 27 | F4 | s2_snowball_citing | DOI:10.1287/orsc.2025.20702 [dellacqua2026cyb] | 34 | 10.1016/j.ijinfomgt.2026.103140; 10.58830/ozgur.pub1694; 10.1016/j.mar.2026.100980 |
| 28 | F4 | s2_snowball_refs | DOI:10.1287/orsc.2025.20702 [dellacqua2026cyb] | 0 | — |
| 29 | F4 | s2_snowball_citing | DOI:10.2139/ssrn.6197938 [spiliotopoulou2026] | 1 | 10.48550/arxiv.2611.22793 |
| 30 | F4 | s2_snowball_refs | DOI:10.2139/ssrn.6197938 [spiliotopoulou2026] | 0 | — |
| 31 | F4 | s2_snowball_citing | DOI:10.1145/3764591 [flathmann2025] | 9 | 10.1145/3874664; 10.1145/3872955; 10.18653/2026.luhme-1.4 |
| 32 | F4 | s2_snowball_refs | DOI:10.1145/3764591 [flathmann2025] | 0 | — |
| 33 | F5 | s2_snowball_citing | DOI:10.5271/sjweh.4270 [bowdler2025] | 17 | 10.1080/02642069.2026.2772349; 10.20961/paedagogia.v29i3.126337; 10.3390/bs16111970 |
| 34 | F5 | s2_snowball_refs | DOI:10.5271/sjweh.4270 [bowdler2025] | 30 of 34 returned | 10.5271/sjweh.4238; 10.5271/sjweh.4180; 10.1002/hrm.22211 |
| 35 | F5 | s2_snowball_citing | DOI:10.1108/itp-02-2022-0079 [kinowska2022] | 114 | 10.1016/j.jbusres.2026.116626; 10.1016/j.jbusres.2026.116665; 10.38124/ijisrt/26nov1248 |
| 36 | F5 | s2_snowball_refs | DOI:10.1108/itp-02-2022-0079 [kinowska2022] | 94 of 110 returned | 10.1016/j.hrmr.2021.100876; 10.1016/j.hrmr.2021.100838; 10.1145/3411764.3445304 |
| 37 | F5 | s2_snowball_citing | DOI:10.1016/j.hrmr.2021.100838 [parentrocheleau2021] | 175 of 550 returned (title-screened) | 10.1016/j.ijinfomgt.2026.103140; 10.1016/j.ijinfomgt.2026.103146; 10.1016/j.jbusres.2026.116626 |
| 38 | F5 | s2_snowball_refs | DOI:10.1016/j.hrmr.2021.100838 [parentrocheleau2021] | 0 | — |
| 39 | F5 | s2_snowball_citing | DOI:10.1108/jmp-05-2025-0483 [duggan2026] | 4 | 10.1016/j.jbusres.2026.116665; 10.1016/j.jbusres.2026.116628; 10.1108/jeim-02-2026-0271 |
| 40 | F5 | s2_snowball_refs | DOI:10.1108/jmp-05-2025-0483 [duggan2026] | 43 | 10.1111/1748-8583.12599; 10.1146/annurev-orgpsych-110622-070928; 10.1111/1748-8583.12587 |
| 41 | F5 | s2_snowball_citing | DOI:10.25300/misq/2021/15333 [mohlmann2021] | 117 of 430 returned (title-screened) | 10.55927/eajmr.v5i11.35; 10.3389/fsoc.2026.1962487; 10.1108/ijm-04-2026-0468 |
| 42 | F5 | s2_snowball_refs | DOI:10.25300/misq/2021/15333 [mohlmann2021] | 0 | — |
| 43 | F6 | s2_snowball_citing | DOI:10.5465/amr.2024.0546 [li2026amr] | 11 | 10.1016/j.techsoc.2026.103622; 10.1002/sej.70062; 10.1007/s11573-026-01290-x |
| 44 | F6 | s2_snowball_refs | DOI:10.5465/amr.2024.0546 [li2026amr] | 0 | — |
| 45 | F6 | s2_snowball_citing | DOI:10.1016/j.bushor.2025.12.001 [zheng2025bh] | 5 | 10.1016/j.bushor.2026.11.005; 10.1016/j.bushor.2026.09.001; 10.3390/admsci16070341 |
| 46 | F6 | s2_snowball_refs | DOI:10.1016/j.bushor.2025.12.001 [zheng2025bh] | 45 | 10.1080/07421222.2025.2487312; 10.1016/j.ijinfomgt.2024.102853; 10.1016/j.technovation.2024.103123 |
| 47 | F6 | s2_snowball_citing | DOI:10.1016/j.techsoc.2026.103533 [bakker2026] | 2 | 10.1177/00187267261506540; 10.1016/j.actpsy.2026.108047 |
| 48 | F6 | s2_snowball_refs | DOI:10.1016/j.techsoc.2026.103533 [bakker2026] | 145 of 146 returned | 10.48550/arxiv.2604.18849; 10.1111/1748-8583.70041; 10.1108/itp-01-2025-0020 |
| 49 | F6 | s2_snowball_citing | DOI:10.1007/s41469-021-00095-2 [puranam2021] | 142 | 10.35912/ahrmr.v6.n4.p279-291.2026; 10.3390/jtaer21120466; 10.1080/08853134.2026.2767589 |
| 50 | F6 | s2_snowball_refs | DOI:10.1007/s41469-021-00095-2 [puranam2021] | 33 of 34 returned | 10.5465/annals.2018.0015; 10.2139/ssrn.3425696; 10.1093/icc/dtz071 |
| 51 | F7 | s2_snowball_citing | DOI:10.1007/s44163-026-01855-3 [wankhede2026] | 4 | 10.1007/s41347-026-00772-7; 10.53365/nrfhh.4100; 10.63363/aijfr.2026.v07i05.8148 |
| 52 | F7 | s2_snowball_refs | DOI:10.1007/s44163-026-01855-3 [wankhede2026] | 58 of 60 returned | 10.1108/jhtt-05-2025-0366; 10.1177/20552076261425344; 10.1002/joe.70025 |
| 53 | F7 | s2_snowball_citing | DOI:10.3389/fpsyg.2026.1922281 [fang2026] | 0 | — |
| 54 | F7 | s2_snowball_refs | DOI:10.3389/fpsyg.2026.1922281 [fang2026] | 54 of 55 returned | 10.1093/jamia/ocag018; 10.1108/pr-05-2025-0478; 10.1016/j.actpsy.2025.106074 |
| 55 | F7 | s2_snowball_citing | DOI:10.1016/j.ijhcs.2025.103649 [passalacqua2025] | 20 | 10.1016/j.technovation.2026.103746; 10.1108/ijoa-06-2026-7275; 10.1108/ijwhm-08-2025-0208 |
| 56 | F7 | s2_snowball_refs | DOI:10.1016/j.ijhcs.2025.103649 [passalacqua2025] | 101 of 106 returned | 10.1287/mnsc.2024.05585; 10.55041/isjem02420; 10.1007/s41347-025-00486-2 |
| 57 | F7 | s2_snowball_citing | ARXIV:2604.08678 [farach2026] | 1 | 10.48550/arxiv.2611.03946 |
| 58 | F7 | s2_snowball_refs | ARXIV:2604.08678 [farach2026] | 34 of 37 returned | 10.1287/orsc.2025.21838; 10.1007/s41469-025-00199-z; 10.2139/ssrn.5207588 |
| 59 | F10 | s2_snowball_citing | DOI:10.1145/3742413.3789100 [faas2026] | 13 | 10.1145/3847401.3847416; 10.48550/arxiv.2611.13287; 10.48550/arxiv.2610.16410 |
| 60 | F10 | s2_snowball_refs | DOI:10.1145/3742413.3789100 [faas2026] | 86 of 99 returned | 10.1038/s44387-025-00041-7; 10.1145/3706598.3713295; 10.1007/978-3-032-07132-3_11 |
| 61 | F10 | s2_snowball_citing | DOI:10.1145/3630106.3659051 [sterz2024] | 146 | 10.48550/arxiv.2612.20213; 10.48550/arxiv.2612.13140; 10.1007/s43681-026-01575-5 |
| 62 | F10 | s2_snowball_refs | DOI:10.1145/3630106.3659051 [sterz2024] | 83 of 90 returned | 10.1007/s10676-024-09769-3; 10.48550/arxiv.2404.18736; 10.1007/s00146-023-01777-z |
| 63 | F10 | s2_snowball_citing | DOI:10.1007/s11023-024-09701-0 [langer2024] | 84 | 10.3389/fhumd.2026.2056109; 10.48550/arxiv.2612.04113; 10.1016/j.sftr.2026.102193 |
| 64 | F10 | s2_snowball_refs | DOI:10.1007/s11023-024-09701-0 [langer2024] | 106 of 113 returned | 10.1145/3630106.3659051; 10.1007/s10703-024-00445-2; 10.1016/j.artint.2023.103945 |
| 65 | F10 | s2_snowball_citing | DOI:10.1016/j.clsr.2022.105681 [green2022] | 108 of 384 returned (title-screened) | 10.5617/issrj.14054; 10.68217/70wnra87; 10.2139/ssrn.7571169 |
| 66 | F10 | s2_snowball_refs | DOI:10.1016/j.clsr.2022.105681 [green2022] | 90 of 152 returned | 10.19181/smtp.2023.5.1.14; 10.16930/2237-7662202132202; 10.1080/10848770.2021.2010304 |
| 67 | F11 | s2_snowball_citing | DOI:10.1145/3772318.3791176 [fan2026] | 8 | 10.48550/arxiv.2611.36197; 10.48550/arxiv.2611.24165; 10.48550/arxiv.2610.27801 |
| 68 | F11 | s2_snowball_refs | DOI:10.1145/3772318.3791176 [fan2026] | 43 | 10.1145/3706598.3713336; 10.1145/3660765; 10.1016/j.infsof.2024.107610 |
| 69 | F11 | s2_snowball_citing | DOI:10.1080/10447318.2026.2618568 [narayanan2026] | 5 | 10.1080/10447318.2026.2751764; 10.63108/ijlmh.12775; 10.48550/arxiv.2608.23642 |
| 70 | F11 | s2_snowball_refs | DOI:10.1080/10447318.2026.2618568 [narayanan2026] | 74 of 83 returned | 10.1109/cogsima64436.2025.11079477; 10.32996/jcsts.2025.7.5.24; 10.1016/j.chb.2025.108560 |
| 71 | F11 | s2_snowball_citing | DOI:10.1145/3805689.3812402 [dhanorkar2026] | 35 | 10.48550/arxiv.2612.11858; 10.48550/arxiv.2612.04648; 10.48550/arxiv.2612.01143 |
| 72 | F11 | s2_snowball_refs | DOI:10.1145/3805689.3812402 [dhanorkar2026] | 137 of 161 returned | 10.1145/3772318.3791081; 10.48550/arxiv.2512.14012; 10.48550/arxiv.2511.15080 |
| 73 | F11 | s2_snowball_citing | DOI:10.2139/ssrn.6503239 [tripp2026] | 0 (HTTP 404) | — |
| 74 | F11 | s2_snowball_refs | DOI:10.2139/ssrn.6503239 [tripp2026] | 0 (HTTP 404) | — |
| 75 | F11 | s2_snowball_citing | DOI:10.1177/00081256261470827 [hoyeung2026] | 0 | — |
| 76 | F11 | s2_snowball_refs | DOI:10.1177/00081256261470827 [hoyeung2026] | 0 | — |
| 77 | F8 | s2_snowball_citing | DOI:10.1177/00081256231211020 [kolbjornsrud2023] | 116 | 10.1016/j.orgdyn.2026.101314; 10.1007/s10796-026-10848-7; 10.1016/j.ssaho.2026.104171 |
| 78 | F8 | s2_snowball_refs | DOI:10.1177/00081256231211020 [kolbjornsrud2023] | 45 of 70 returned | 10.1111/1748-8583.12478; 10.1016/j.foar.2019.12.008; 10.5465/2018.0072 |
| 79 | F6 | crossref_snowball_refs | DOI:10.5465/amr.2024.0546 [li2026amr] | 95 of 120 returned | 10.1609/aimag.v35i4.2513; 10.1177/00018392211016755; 10.1287/orsc.2022.1651 |
| 80 | F4 | crossref_snowball_refs | DOI:10.1287/orsc.2025.20702 [dellacqua2026cyb] | 99 of 121 returned | 10.2307/2393475; 10.1287/orsc.2022.1651; 10.1287/mnsc.2020.3693 |
| 81 | F4 | crossref_snowball_refs | DOI:10.1145/3764591 [flathmann2025] | 87 of 107 returned | 10.1016/j.orgdyn.2015.05.003; 10.1002/jsc.2413; 10.1109/tec.2003.811739 |
| 82 | F5 | crossref_snowball_refs | DOI:10.1016/j.hrmr.2021.100838 [parentrocheleau2021] | 106 of 206 returned | 10.1177/1461444816676645; 10.1111/1748-8583.12090; 10.1016/j.chb.2020.106572 |
| 83 | F5 | crossref_snowball_refs | DOI:10.25300/misq/2021/15333 [mohlmann2021] | 47 of 74 returned | 10.1177/0162243915606523; 10.1111/j.1756-2171.2006.tb00037.x; 10.1257/jep.29.3.3 |
| 84 | F11 | crossref_snowball_refs | DOI:10.2139/ssrn.6503239 [tripp2026] | 58 of 79 returned | 10.1016/j.dss.2024.114193; 10.17705/1jais.00971; 10.2307/41409963 |
| 85 | F8 | openalex_venue | California Management Review (S172782825) | 118 | — |
| 86 | F8 | openalex_venue | MIT Sloan Management Review (S196034224) | 103 | — |
| 87 | F8 | openalex_venue | Business Horizons (S113237667) | 74 of 333 returned | — |
| 88 | F8 | venue_site | hbr.org, cmr.berkeley.edu, sloanreview.mit.edu | 86 | — |
| 89 | F4 | semantic_scholar | Do people who treat AI as a collaborator fare better than people who treat it as a tool to check? (facet Question as typed; paper search) | 0 (HTTP 200, total 0) | — |

Calls that returned nothing: Scholar Gateway, three attempts, all denied; Semantic Scholar paper search
for F4 question 2 and F5 question 1, HTTP 429; Semantic Scholar graph for Tripp (2026), HTTP 404, and
for Ho and Yeung (2026), found with no citing works and no references; OpenAlex source S41416626
(*Harvard Business Review*), no work dated 2023 or later.

## F8 venue scan: steps

1. **OpenAlex by source id,** works dated 2023-01-01 or later, all titles read: *California Management
   Review* S172782825, 118; *MIT Sloan Management Review* S196034224, 103; *Harvard Business Review*
   S41416626, 0; *Business Horizons* S113237667, 333. Crossref lists 102 works under MIT SMR's DOI
   prefix 10.63383 for the same window, so the DOI set is near complete and the web-only pieces are not
   in it.
2. **cmr.berkeley.edu sitemap:** 4,682 URLs, 507 dated 2023 to 2026 (98, 113, 154, 140 by year). CMR
   prints web-only "CMR Insights" pieces outside the journal's DOI records. I screened the 507 slugs for
   AI, oversight, burnout, agent, workload and related words and read 45 Insights pages and the two
   named article pages.
3. **Web search,** restricted to each site, twelve queries:
   - `hbr.org AI "brain fry" oversight burnout employees 2026`
   - `hbr.org AI doesn't reduce work intensifies it employees burnout`
   - `hbr.org managing AI agents employees as managers of agents orchestrating 2025 2026`
   - `hbr.org "human in the loop" AI review oversight employees accountability 2025 2026`
   - `hbr.org redesign work human-AI collaboration teams coordination generative AI teammate tool 2025 2026`
   - `hbr.org AI oversight fatigue reviewing AI output exhausting workers "verification" cognitive load research 2026`
   - `hbr.org employees managing AI agents "manager of agents" new role every employee becomes a manager agents 2025 2026`
   - `sloanreview.mit.edu AI oversight burnout cognitive load supervising AI agents employees`
   - `sloanreview.mit.edu generative AI workers verify output "human in the loop" work design agents manage 2026`
   - `cmr.berkeley.edu AI agents workers oversight burnout human-AI collaboration 2025 2026`
   - `cmr.berkeley.edu "Principal Workers" orchestrating AI agents Ho Yeung` (no site restriction)
   - `"supervising" OR "overseeing" AI exhausting employees "cognitive" fatigue verification burden manager redesign` (cmr.berkeley.edu)
4. **Landing pages:** 25 hbr.org pieces (22 from the first pass, 3 by WebFetch teaser); 6 more hbr.org
   items and 8 sloanreview.mit.edu items are listed from search results without a fetch.

The FACETS queries for F8 (`human-AI collaboration`, `generative AI employees burnout`, and the rest)
were not run as typed. Reading every title in the three OpenAlex listings and screening every 2023 to
2026 slug in the CMR sitemap covers them for CMR, MIT SMR's DOI set and *Business Horizons*. For HBR and
for MIT SMR's web pieces the coverage is the twelve site searches above, which is thinner.

## Fields in `S2B.jsonl`

- The sixteen fields in the brief come first on every line. Extra fields appear where they apply:
  `cited_by_source`, `consensus_id`, `study` (Consensus's study-type tag), `linked_seeds`,
  `title_screened`, `ai_screen` (`title` or `abstract`), `pub_date`, `authors`, `accessed`,
  `read_depth`, `makes_argument`, `note`.
- `id` is the DOI URL when there is a DOI, the OpenAlex id for venue listings, the page URL for venue
  pieces, and otherwise the Consensus or Semantic Scholar paper URL.
- `first_author` is the last word of the first author's name, as in `search.py`; where Crossref gave a
  family name for a Consensus or Crossref hit, I used its last word.
- `type` is the Crossref type for Consensus and Crossref hits, the Semantic Scholar publication type
  for its hits, the OpenAlex type for venue listings. 234 rows have none.
- `cited_by` comes from the source named in `cited_by_source`; the counts differ between sources.
- `source_tier` is **provisional and rule-based**: preprint by DOI prefix (arXiv, SSRN, OSF, PsyArXiv,
  Zenodo, Research Square, NBER and others), by venue name, by Consensus's "Preprint" tag or by Crossref
  type `posted-content`; grey for *Harvard Business Review*, *MIT Sloan Management Review*, CMR Insights
  and reports; proceedings by Crossref type, venue name or the AoM Proceedings prefix; peer-reviewed for
  journal articles. I did not check any journal's standing. Two values go beyond FACETS rule 5:
  `book-or-chapter` (41 unique works) and `unclassified` (114, no type information).
- `in_registry` follows `search.py`: DOI first, then first-author surname, year and a title match of
  0.85 or more. I also tried the Crossref family name.
- One reference DOI that Crossref could not resolve to a title was dropped. One Consensus record had no
  authors (10.48550/arxiv.2504.21848); its first author and year come from the arXiv API.
- No abstract is stored in `S2B.jsonl`.

## Not done

- No Scholar Gateway results (access denied).
- No `search.py-x` keyword runs.
- No OpenAlex ids, OpenAlex types or open-access URLs for Consensus and snowball hits (budget spent).
  `oa_url` is filled only for venue listings and public venue pages.
- No full text was read. Every statement about a paper in `S2B_NOTES.md` rests on an abstract, a landing
  page or a title, and says which.
- MIT SMR web pieces were not read.

## Added while writing the notes (2026-12-18)

- **Crossref byline check.** For the 31 journal articles in Table 1 of `S2B_NOTES.md` I fetched the
  Crossref work record (`api.crossref.org/works/<doi>`, 31 DOIs; some calls returned HTTP 429 and
  succeeded on retry) and compared authors and dates with the OpenAlex record. OpenAlex's author
  profiles differ from the deposited byline in three ways that matter for citing: Norman Azabagic
  appears as "Nermin Azabagic" (10.1177/00081256261445458); Hong Yan appears as "Yan Hong"
  (10.1016/j.bushor.2026.09.001); Byeongsu Koo is missing from Kooa, Koo and Chung
  (10.1016/j.bushor.2026.11.002). The notes use the Crossref bylines. The Crossref record for
  10.63383/jaxe2583 lists no authors.
- **Two corrections to `S2B.jsonl`.** `first_author` for two `openalex_venue` rows came from a faulty
  OpenAlex display name: 10.1177/00081256231161628 ("B" corrected to "Rayna") and 10.63383/gqvn6120
  ("Rofcanın" corrected to "Rofcanin"). Neither matches a registry entry. I checked the other 293
  `openalex_venue` rows against the byline in the OpenAlex record and found no other mismatch. The
  file still has 4,484 lines and passes the field check.
- **Checks on `S2B_NOTES.md`.** By script: every DOI cited in the facet lists and Table 1 is a row in
  `S2B.jsonl` (the one exception, 10.23775/20250616, is listed under Unverified leads on purpose);
  every registry key cited is an `in_registry` value; every quotation from an abstract matches the
  stored abstract; quotations from web pages match the stored page HTML or the stored WebFetch
  output, and the notes say which.
