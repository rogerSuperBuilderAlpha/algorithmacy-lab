# Triage, run 7, part A: F23

> **[Drafted by Claude (Opus subagent), 2026-12-04 09:20 EST; run `dxda-lib-2026-12e`, stage S2 triage, facet F23
> only.]** This note ranks candidates for cards. It holds no card prose and no manuscript prose. Every work below
> came back today as a record: a line of `search/F23.jsonl`, a Consensus row in `SEARCH_LOG.md` ("Run 7 …
> Consensus legs", rows F23 and F23/F24), or a Crossref or arXiv API lookup I ran today. I list nothing from memory.
> "Abstract only" means I read the abstract in that record and nothing else. Words in quotation marks are the
> abstract's unless another locator follows them. Where Crossref carried no abstract I say "record only" and make
> no claim about the finding; the for/against column then rests on the title alone and is marked [unconfirmed]. I
> downloaded no PDF and passed no bot check. I checked each proposed key and each DOI against
> `~/iit-playground/dxd_animation_local/registry.tsv` and against `cards/`; none of the 16 ranked keys collides. A
> work held at full_text depth in any lab library is a pointer and sits in the pointer list.

Run `dxda-lib-2026-12e` · date 2026-12-04 · stage S2 triage · drafted by Claude.

**Counts.** `search/F23.jsonl` holds 251 lines (Crossref 160, arXiv 71, Semantic Scholar 20) from the eight
**Queries:** bullets in `FACETS_7_A.md`; 250 have distinct ids. By title, about 50 of the 250 are on topic. The
rest are noise: medical image segmentation, cluster algebras, LLM serving and transport systems. Of the facet's
named targets, the jsonl holds only Kang & Muter 1989, Berney & Bétrancourt 2016, Spanjers et al. 2012, Craswell
et al. 2008, Xiao & Yang 2025, `tan2026impact` and `smith2008edit`. The others came from the `[R: id]` anchors in
`FACETS_7_A.md`, the two Consensus rows (15 records each) and 42 Crossref DOI lookups and 4 arXiv API calls (one returned
an empty body) that I ran today. The ranked table has 16 rows: 15 card, 1 skip. The upgrade table has 4 rows. The pointer list names 16 registry keys.

**Failures.**

- OpenAlex returned HTTP 429 on all 8 F23 queries (`SEARCH_LOG.md`, "F23 — API searches, 2026-12-04"). It was
  not used for lookups either, per the brief. **Known gap:** a rerun after 00:15 GMT on 2026-12-05 will add hits;
  this note does not wait for it. It is in "Open items" below.
- Semantic Scholar returned HTTP 429 on 7 of the 8 queries. Only "streaming LLM response token rate user
  comprehension" returned results (20 hits).
- Scholar Gateway returned `ACCESS_DENIED` on the F23 query (lead's log). Not retried.
- Crossref carries no abstract for 13 of the 20 rows in the two tables below (all ACM proceedings, most
  Elsevier, APA, T&F and Springer records here). Eleven of them are "record only"; rows 9 and U4 use the arXiv abstract instead. I could not get abstracts
  without OpenAlex. Semantic Scholar was not tried for single records, because the brief limits lookups to
  Crossref and arXiv.
- My first arXiv call (plain http) returned an empty body; a retry over https succeeded.
- I read no paper in full. The Spaces notes for the four upgrade rows were read as notes, not as sources.

**Check run on this note.** The 42 Crossref DOIs and 7 arXiv ids resolved today. For each row I compared first
author, year and title with the record. I then compared every quoted fragment of 12 characters or more in the two
tables with the fetched records (Crossref JSON, arXiv Atom and the Spaces notes cited in the upgrade rows). The
output is in "Open items" item 6.

The queries and anchors for this facet are in `FACETS_7_A.md`, F23. The query rows are in `SEARCH_LOG.md` under
"Run 7 (`dxda-lib-2026-12e`), Consensus legs" and "F23 — API searches, 2026-12-04".

## F23 Dynamic and generated text as display (r23, p0, c4, m1, p5)

R23 holds that on-screen text is an image, and that its display, order and content are the animation. P0
(PAPER_v3 §6) predicts that, with the information held constant, these three "change what people detect and
choose, not only how they rate the system". It fails if "detection and choice do not differ across display and
order" (§6). The column **cuts** reads each row against that test. A result on ratings only counts as *mixed*,
because P0 itself concedes ratings. The ranking puts the display-paced reading evidence first, then order
studies that measured choice, then the segmenting and animation-versus-static literature, then the
event-boundary and change-detection counter-cases, then LLM display.

| rank | proposed key | full citation, as the record gives it | DOI or arXiv id | tags | what the abstract says it found | cuts for / against / mixed (P0, R23) | OA status and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `rayner2016so` | Rayner, K., Schotter, E. R., Masson, M. E. J., Potter, M. C., & Treiman, R. (2016). So Much to Read, So Little Time. *Psychological Science in the Public Interest, 17*(1), 4–34. (Crossref gives the title without the subtitle that `FACETS_7_A.md` quotes.) | 10.1177/1529100615623267 | r23, p0, m1 | "there is a trade-off between speed and accuracy"; readers are unlikely to "double or triple their reading speeds … while still being able to understand the text as well" (abstract). It also says "language skill is at the heart of reading speed" (abstract). | **Mixed.** For: when pace rises, comprehension falls, so pace is not neutral. Against, in part: the abstract puts the limit in the reader ("language skill"), not in the display. It is a review of speed-reading apps (RSVP among them), and it is the summary source behind `schotter2014dont`. Abstract only. | SAGE; paywalled [unconfirmed]; Bentley subscription likely [unconfirmed] | card |
| 2 | `epstein2015search` | Epstein, R., & Robertson, R. E. (2015). The search engine manipulation effect (SEME) and its possible impact on the outcomes of elections. *Proceedings of the National Academy of Sciences, 112*(33). (Crossref gives no page range.) | 10.1073/pnas.1419828112 | p0, r23 | "biased search rankings can shift the voting preferences of undecided voters by 20% or more", and "such rankings can be masked so that people show no awareness of the manipulation" ("Significance" statement in the Crossref abstract field). Five experiments, two countries. | **For.** Order alone changed a choice (stated vote preference) without awareness, which is the shape P0 predicts. Not a streamed reply; the order is of results, not of text within one reply. Abstract only. | PNAS; free-access status not checked [unconfirmed]; Bentley likely | card |
| 3 | `ursu2018power` | Ursu, R. M. (2018). The Power of Rankings: Quantifying the Effect of Rankings on Online Consumer Search and Purchase Decisions. *Marketing Science, 37*(4), 530–552. | 10.1287/mksc.2017.1072 | p0 | A field experiment at Expedia with random ranking: rankings "affect what consumers search, but conditional on search, do not affect purchases"; the position effect is "lower than literature estimates obtained without experimental variation" (abstract). | **Against, in part.** With rank randomized, order moved search (what was looked at), not purchase among the options searched. That is close to the Cho & Lim result the paper already cites (first look, not choice). The strongest counter-case in this facet to the claim that order changes choice. Abstract only. | INFORMS; paywalled [unconfirmed]; Bentley subscription likely [unconfirmed] | card |
| 4 | `harvey2018reading` | Harvey, H., & Walker, R. (2018). Reading comprehension and its relationship with working memory capacity when reading horizontally scrolling text. *Quarterly Journal of Experimental Psychology, 71*(9), 1887–1897. | 10.1080/17470218.2017.1363258 | r23, p0, m1 | Against static multi-line text, "literal comprehension can be reasonably well maintained with scrolling text, although small decrements are seen at faster scrolling rates"; the format "makes it more difficult to answer questions requiring an inference to be made" (abstract). | **Mixed, leaning for.** Display format moved inference but left literal comprehension largely intact, so the effect sits in what the reader builds and not in what the reader takes in. This bears on whether display effects reach decisions, which are inferences. Abstract only. | SAGE (DOI prefix is T&F's; Crossref lists SAGE as publisher); paywalled [unconfirmed]; Bentley likely | card |
| 5 | `kang1989reading` | Kang, T. J., & Muter, P. (1989). Reading dynamically displayed text. *Behaviour & Information Technology, 8*(1), 33–42. (Crossref gives the first author as "KANG, T.JIN".) | 10.1080/01449298908914536 | r23, m1 | Record only. | [unconfirmed]; the title names the display condition. The facet's primary display-paced study (with or instead of row 15). | T&F; paywalled [unconfirmed]; Bentley subscription likely | card |
| 6 | `berney2016does` | Berney, S., & Bétrancourt, M. (2016). Does animation enhance learning? A meta-analysis. *Computers & Education, 101*, 150–167. | 10.1016/j.compedu.2016.06.005 | r23, m1, p5 | Record only. Ploetzner, Berney & Bétrancourt (2021, row 13) summarize "three meta-analyses" as showing the advantage of animation over static pictures "is rather limited" (row 13's abstract), and say "a recent re-analysis of one of these meta-analyses" finds a larger effect when "the specifics of the displayed changes need to be learned". Which meta-analyses they mean is not stated in that abstract. | [unconfirmed] until read; the 2021 abstract suggests *mixed*: a small overall advantage, larger for learning change. | Elsevier; Bentley subscription likely | card |
| 7 | `spanjers2012explaining` | Spanjers, I. A. E., van Gog, T., Wouters, P., & van Merriënboer, J. J. G. (2012). Explaining the segmentation effect in learning from animations: The role of pausing and temporal cueing. *Computers & Education, 59*(2), 274–280. | 10.1016/j.compedu.2011.12.024 | p5, m1, c4 | Record only. Moreno (2007), 10.1002/acp.1348 (reserve), reports in its abstract that "SE groups outperformed no‐SE groups on all learning measures and reported lower levels of cognitive load". | [unconfirmed] until read. The title asks whether the segmenting effect comes from the pause or from the cue, which is the question behind H2 (breaks at decision units versus clause breaks). | Elsevier; Bentley subscription likely | card |
| 8 | `huff2012visual` | Huff, M., Papenmeier, F., & Zacks, J. M. (2012). Visual target detection is impaired at event boundaries. *Visual Cognition, 20*(7), 848–864. | 10.1080/13506285.2012.705359 | p5, p0, m1 | Record only. The title states the finding. | **Against** (P4b, P5b), by title [unconfirmed until read]: if detection falls at boundaries, breaks placed at decision units may lower detection at the moment the paper wants it to rise. | T&F; paywalled [unconfirmed]; Bentley subscription likely | card |
| 9 | `zhou2025thoughtful` | Zhou, D., Gallagher, J. R., & Sterman, S. (2025). Thoughtful, Confused, or Untrustworthy: How Text Presentation Influences Perceptions of AI Writing Tools. In *Proceedings of the 2025 Conference on Creativity and Cognition* (pp. 573–589). ACM. | 10.1145/3698061.3726907; arXiv:2504.20365 | p0, r23, c4 | In an online study (n=297) that varied "text generation speed", "speed is correlated with perceived humanness and trustworthiness of the AI tool, as well as the perceived quality of the generated text" (arXiv abstract). The abstract says speed "potentially" influences "whether AI suggestions are accepted or rejected" but reports no acceptance result. | **Mixed.** For R23: the display rate of generated text alone moved how the tool was judged. For P0 it is the ratings-only case that P0 says is not enough; it sits with Bhat 2025 and Tan et al. 2026. Abstract only (arXiv version). | OA, arXiv:2504.20365; ACM copy via Bentley | card |
| 10 | `tversky2002animation` | Tversky, B., Morrison, J. B., & Betrancourt, M. (2002). Animation: can it facilitate? *International Journal of Human-Computer Studies, 57*(4), 247–262. | 10.1006/ijhc.2002.1017 | r23, m1, p5 | Record only. | **Against** expected [unconfirmed until read]: the run brief takes it as the case where animation did no better than static display. The record shows only the question title. | Elsevier; Bentley subscription likely | card |
| 11 | `guo2023first` | Guo, X., Wang, L., Zhang, M., & Chen, G. (2023). First Things First? Order Effects in Online Product Recommender Systems. *ACM Transactions on Computer-Human Interaction, 30*(1), 1–35. | 10.1145/3557886 | p0, c4 | Presenting the most recommended product "in the second place will result in stronger consumer purchase intentions and willingness to pay" in two of three cases; three laboratory experiments, with random and with collaborative-filtering recommendations (abstract). | **For, with a caveat.** Order within a two-item sequence moved purchase intention and willingness to pay. Both are stated intentions, not choices; P0's line between choice and rating falls inside this paper. Abstract only. | ACM; Bentley subscription likely | card |
| 12 | `hur2026converting` | Hur, E. Y., Woolley, K., & Tu, Y. (2026). Converting preference to actual commitment: The role of option presentation order. *Journal of the Academy of Marketing Science, 54*(3), 948–967. | 10.1007/s11747-026-01150-8 | p0 | Record only (Consensus row F23/F24, "presentation order and commitment"). | [unconfirmed]; the title separates preference from commitment, which is P0's line between rating and choice. | OA, CC BY 4.0 (Crossref licence field); Springer | card |
| 13 | `ploetzner2021when` | Ploetzner, R., Berney, S., & Bétrancourt, M. (2021). When learning from animations is more successful than learning from static pictures: learning the specifics of change. *Instructional Science, 49*(4), 497–514. | 10.1007/s11251-021-09541-w | r23, m1, p5 | N = 88, gear mechanism: the animation group did best at identifying "motions", the picture groups did best at identifying "spatial arrangements"; "The effect sizes are large" (abstract). | **Mixed.** The display form changed what was learned, but each form won on a different measure. That supports the claim that display is not neutral and denies a general animation advantage. Abstract only. | OA, CC BY 4.0 (Crossref licence field) | card |
| 14 | `simons2005change` | Simons, D. J., & Rensink, R. A. (2005). Change blindness: past, present, and future. *Trends in Cognitive Sciences, 9*(1), 16–20. | 10.1016/j.tics.2004.11.006 | p0, p5, m1 | Record only. | [unconfirmed]. The review P4b needs beyond `smith2008edit`. Direction to be read: change blindness may undercut detection-based measures as well as support them. | Elsevier; Bentley subscription likely | card |
| 15 | `masson1983conceptual` | Masson, M. E. J. (1983). Conceptual processing of text during skimming and rapid sequential reading. *Memory & Cognition, 11*(3), 262–274. | 10.3758/bf03196973 | r23, m1 | Record only. | [unconfirmed]. The second primary display-paced study ("rapid sequential reading" in the title). Lower than row 5 only because Rayner et al. 2016 (row 1) lists Masson as a co-author and will summarize this line. | Springer; Bentley subscription likely | card |
| 16 | `lee2006using` | Lee, J., Jun, S., Forlizzi, J., & Hudson, S. E. (2006). Using kinetic typography to convey emotion in text-based interpersonal communication. In *Proceedings of the 6th conference on Designing Interactive Systems* (pp. 41–49). ACM. | 10.1145/1142405.1142414 | r23, p5 | Record only. | Probably neither, by title: the target is "emotion" (manner), not comprehension or choice. That would place kinetic type with the ratings evidence P5a already predicts. | ACM; Bentley subscription likely | skip (card only if the lead wants a kinetic-type source for §1) |

Key notes: row 1's key uses the first word of the Crossref title ("So"). Row 9's ACM record has no abstract; the
abstract quoted is the arXiv version, whose title matches.

### Upgrades (held in a lab library at note depth, not full text)

| rank | proposed key | full citation, as the record gives it | DOI or arXiv id | tags | what it found (abstract, or the Spaces note with its locator) | cuts | held now, and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| U1 | `zacks2009segmentation` (Spaces `zacks2009`) | Zacks, J. M., Speer, N. K., & Reynolds, J. R. (2009). Segmentation in reading and film comprehension. *Journal of Experimental Psychology: General, 138*(2), 307–327. | 10.1037/a0015305 | r23, p5, m1 | Record only in Crossref. The Spaces note (`notes/zacks2009.md`, "Key results", citing Exp. 3) reports "Each additional situation change added 92.8 ms reading time, t(31) = 22.53". It also records a software-paced, one-clause-at-a-time condition (Exp. 1 Method). | **For** R23 and §3.4: readers segment text into events, including when the software sets the pace. It is about reading time and segmentation, not choice. | Spaces note, no depth in registry; local text at `~/phd1750-litreview/texts/zacks2009.txt` (18,710 words); PMC author manuscript PMC8710938 (per the note) | upgrade (first) |
| U2 | `zhu2026just` (Spaces `hzhu2026`) | Zhu, H., Wang, J., Xie, L., Ma, R., Sun, Y., Liu, F., Zheng, C., & Li, Q. (2026). Just-in-Time Tokens: Adaptive Token Pacing for Cognitive-Friendly LLM Streaming. In *Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–8). ACM. | 10.1145/3772363.3798936 | p0, r23, c4, p5 | Crossref: record only. Spaces note (`notes/hzhu2026.md`, "Claim (abstract)"): in a controlled study (N = 24) on programming tasks, it reduced frustration and improved "cognitive alignment" compared with standard streaming. | **Mixed.** The one token-pacing study that measured a user outcome; the outcomes in the note are subjective (frustration, alignment). The note's reader did not check the statistics. Extended abstract. | Spaces, read partial; local ACM PDF and text at `pyphi-experiments/spaces/research/texts/user-2026-10-23/3772363.3798936.txt` | upgrade |
| U3 | `sun2026when` (Spaces `sun2026reason`) | Sun, X., Pan, T., Wang, Y., Wei, S., Bosch, J. A., Echizen, I., El Ali, A., & Sugawara, S. (2026). When LLM Rationales Become User-Facing: Effects on Trust Perception, Decision-Making, and Gaze Behaviors. arXiv:2606.25489v1. | arXiv:2606.25489 | p0, c4 | "Study 1 showed no reliable presentation-format effects; instead, rationale correctness and certainty framing influenced the trust in the information, trust in the LLM system, and decision confidence" (arXiv abstract). Format was "instant, delayed, on demand"; N=68. | **Against** P0 for timing of display: when the rationale appeared did not matter; what it said did. Content selection survives; display timing does not, in this task. A related CHI EA paper, 10.1145/3772363.3798613 (Sun, Wei, Bosch, Echizen, Sugawara, El Ali 2026, "Seeing the Reasoning…", Consensus row F23), may report Study 1; the Spaces note flags the overlap. Abstract only. | Spaces, read partial; OA arXiv; local PDF and text at `spaces/research/texts/run-2026-10-23/sun2026reason.txt` | upgrade |
| U4 | `xiao2025streaming` (Spaces `xiaoyang2025`) | Xiao, C., & Yang, Z. (2025). (Crossref gives "Yang, Zixiaofan"; the arXiv record gives "Brenda Yang".) Streaming, Fast and Slow: Cognitive Load-Aware Streaming for Efficient LLM Serving. In *Proceedings of the 38th Annual ACM Symposium on User Interface Software and Technology* (pp. 1–13). ACM. | 10.1145/3746059.3747721; arXiv:2504.17999 | r23, c4 | LLM interfaces stream "at a rate determined by computational budget, often neglecting actual human reading speeds"; the method keeps "streaming speed above user's normal reading speed" while saving compute (arXiv abstract). | **For** R23 as a premise only: the rate is set by compute, so it is a design choice. No outcome on comprehension or choice; the Spaces note says the comprehension check "is a filter, not an outcome" (note, "My concerns"). | The Spaces note says "full text body §1–§6 (arXiv v2)", but the registry records no depth. If the lead counts that as full_text, this row becomes a pointer. OA arXiv | upgrade (or pointer; lead's call) |

**Reserve (not ranked; record only unless stated).** Craswell, Zoeter, Taylor & Ramsey (2008),
10.1145/1341531.1341545, and Pan, Hembrooke, Joachims, Lorigo, Gay & Granka (2007), 10.1111/j.1083-6101.2007.00351.x,
both named targets: they model or observe clicks and trust in rank, and Ursu and Epstein (rows 2–3) cover choice.
Agarwal, Hosanagar & Smith (2011), 10.1509/jmr.08.0468: in a field experiment, "click-through rate decreases with
position" but "conversion rate increases with position" (abstract), a second case where order moves looking and
choosing differently. Höffler & Leutner (2007), 10.1016/j.learninstruc.2007.09.013, the other animation-versus-static
meta-analysis. Moreno (2007), 10.1002/acp.1348, segmenting with an abstract (see row 7). Castelhano & Muter (2001),
10.1080/01449290110069400, and Di Nocera, Ricciardi & Juola (2018; Crossref files the first author as "Nocera, Francesco Di"), 10.1504/ijhfe.2018.096118, RSVP studies, the latter
titled "degradation of inferential reading comprehension as a function of speed". Ford, Forlizzi & Ishizaki (1997),
10.1145/1120212.1120387, whose Crossref title is only "Kinetic typography" (the facet file's subtitle is not in the
record), and Lee, Forlizzi & Hudson (2002), 10.1145/571985.571997, "The kinetic typography engine": both describe
systems by title. Levin & Simons (1997), 10.3758/bf03214339. Spanjers, Wouters, van Gog & van Merriënboer (2011),
10.1016/j.chb.2010.05.011, the expertise reversal of segmenting. Mayer & Chandler (2001), 10.1037/0022-0663.93.2.390,
learner-paced segments (H5). Carver (1970), 10.1037/h0029266, "chunked" typography and comprehension. Wadi & Ma
(2026b), arXiv:2608.22697: for AI shopping agents, "lower-ranked listings are less likely to be inspected, although the
effect is smaller for AI agents" (abstract); it bears on F24 and P6 more than on F23. Anderson & Renault (2025),
10.1093/restud/rdaf051, a position-auction model in which "consumers optimally follow the firms' position ordering"
(abstract). Liu et al. (2024), Andes, arXiv:2404.16283, a serving system (Spaces `andes2024`). Potter's RSVP chapter,
10.4324/9780429505379-5, is dated 2018 in Crossref; the 1984 year is not fixed, so it stays out.

**Pointers (already in the registry).** dxda, full text: `tan2026impact` and `gonzalez1996does` (as the brief says),
`fernandes2026explaining` (arXiv 2605.25856; the abstract reports that a full trace "impaired performance" with one
model, so it bears on P0's content-selection arm), `schotter2014dont`, `zacks2007event`, `smith2008edit`,
`riggs2016development`, `harrison2011kineticons`, `bhat2025dynamic`, `park2024effect`, `cho2026how`. dxdfound,
full text: `steyvers2025large` (10.1038/s42256-024-00976-7; the abstract reports that "longer explanations increased
user confidence, even when the extra length did not improve answer accuracy"), `lee2023learning`. research, full
text: `salvi2026` (arXiv 2604.04263; "LLM-driven persuasion nearly triples the rate at which users select sponsored
products compared to traditional search placement (61.2% vs. 22.4%)", abstract). This is the strongest P0-shaped
result in the facet, with choice as the outcome and content and manner as the treatment. Spaces, notes with no
depth: `andes2024`; `ongchoco2023` ("visual event boundaries restrict anchoring effects in decision making",
10.1073/pnas.2303883120, title from the registry), which may be a candidate for F23 or F25; I did not fetch its
record.

**What the search says.** Display is not neutral for reading: comprehension falls as the display sets a faster
pace (Rayner et al.), and scrolling costs inference more than literal recall (Harvey & Walker). No record seen
today streamed a generated reply and measured detection or choice. Zhou et al. varied generation speed and
measured perceptions; Zhu et al. measured frustration; Xiao & Yang measured compute; and Sun et al. found that
when the rationale appeared had no effect. Order changes choice in Epstein & Robertson and in `salvi2026`, but with
rank randomized in a field experiment Ursu found that it changed search and not purchase among the options
searched; Agarwal et al. found that clicks and conversions moved in opposite directions with position. On
segmenting and animation, the one abstract read (Ploetzner et al.) says the advantage of animation is "rather
limited" overall and depends on what is to be learned. Huff et al.'s title states the counter-case for P4b and P5b.
Read together, the evidence supports R23's premise and the content-selection arm of P0. It is split on order. It
is thin or null on display timing for generated text. Every judgement here rests on abstracts or titles.

## Open items for the lead

1. **OpenAlex and Semantic Scholar rerun.** All 8 F23 queries lack OpenAlex results, and 7 lack Semantic Scholar
   results. Rerun after 00:15 GMT on 2026-12-05: the 8 `**Queries:**` bullets in `FACETS_7_A.md`, F23. The rerun
   should also fetch abstracts for the 11 "record only" rows (OpenAlex inverted index).
2. **P0 counter-evidence to weigh.** Ursu (row 3: order moves search, not purchase among the options searched) and
   Sun et al. (U3: no effect of presentation timing) both cut against P0 as worded. Huff et al. (row 8) cuts against
   P4b and P5b by title. I have not edited the paper.
3. **Sun et al., two versions.** The CHI EA record 10.1145/3772363.3798613 (Consensus row) and arXiv:2606.25489 may
   report the same Study 1. The registry matches the CHI EA DOI to `sun2026reason`, whose note cites the arXiv
   version. One card should name both, or the lead should pick one.
4. **`xiaoyang2025` depth.** The Spaces note claims a full-text reading, but the registry records no depth. Pointer
   or upgrade is the lead's call (U4).
5. **Git.** The repository's `CLAUDE.md` asks every session to branch, commit and push. My brief says to commit
   nothing. I followed the brief, and nothing here is committed.
6. **Quote check.** I took the 59 quoted strings of 12 characters or more in this note (line breaks joined) and searched for each, after normalising quotation marks, dashes and case, in the Crossref JSON and arXiv Atom fetched today, the Spaces notes, `PAPER_v3.md`, `registry.tsv` and `SEARCH_LOG.md`. On the first pass 51 matched. Of the 8 misses, 4 were my own phrases in quotation marks, which I rewrote without them; 1 lost a match to markdown asterisks in PAPER_v3 §6, and I moved the quotation mark; 3 match the record but were stored with escaped characters or split fields (Moreno's "no‐SE", Anderson & Renault's "firms’", and the two Crossref author names), and I checked them by eye. The check shows that each quotation is in a record. It does not show that an abstract is a fair account of its paper.
7. **Not done.** No full text read, no PDF fetched, no card written. Ford et al. 1997 and Potter's chapter left
   unresolved. `ongchoco2023`'s record not fetched.
