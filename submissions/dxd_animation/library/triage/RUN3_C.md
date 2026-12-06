# Triage input: run 3, part C (F19, F21, G3)

> **[Drafted by Claude (Fable 5.2, research subagent), 2026-12-02; run `dxda-lib-2026-12`, stages S1–S2.]**
> This file ranks what the searches for F19, F21 and G3 returned, so that S3 can decide what to card. I wrote
> no cards. Every work below comes from a Crossref, OpenAlex, arXiv, Semantic Scholar, Europe PMC, DataCite,
> J-STAGE, DOAJ, Open Library or Internet Archive record, or from a page fetched today; nothing comes from
> memory.
> **I read abstracts and records only, no full text.** A quotation marked (abstract) is from the abstract
> in the record. A row marked *title only* had no abstract in any record. **[unconfirmed]** marks what no
> record settled. Proposed keys follow the registry's pattern and collide with no key in `registry.tsv`
> (checked by key and by DOI). The facets and queries are in `FACETS_3_C.md`; the query log is in
> `SEARCH_LOG.md` (sections F19, F21, G3 and "Run 3, part C").

## What I ran

| Facet | `tools/search.py` | Other legs | Shortlisted |
|---|---|---|---|
| F19 | 10 queries; 416 hits at first, 484 after the Semantic Scholar rerun (446 distinct titles) | Consensus 2 (19 + 20); OpenAlex citation lists of 6 seeds (375, 160, 460, 611, 31, 0) and reference lists of 3 (95, 16, 69) | 12, plus 3 late finds and 3 pointers to the registry |
| F21 | 9 queries; 384 hits at first, 429 after the arXiv and Semantic Scholar reruns (399 distinct titles) | Consensus 2 (20 + 20); Internet Archive full-text search (60 of 92 matches) and search inside two open books; Open Library and Internet Archive records for each named book; 3 web searches; 14 DOAJ queries (27 hits); 10 Crossref queries scoped to two animation journals (51 titles) | 10, plus 4 late finds and a route table for the 10 named works |
| G3 | 10 queries, then 3 more on Crossref and arXiv; 490 hits at first, 591 after the rerun and the 3 further queries (568 distinct titles) | Consensus 2 (20 + 40); 24 arXiv queries bounded to 2025–2026 and 3 controls; citation lists of L. Stark 2024 (OpenAlex 38, Semantic Scholar 22, OpenCitations 13) and Pinhanez 2017 (5, 4, 5); 13 DOAJ queries (3 hits); 1 web search | No close hit; 1 new neighbour to card, 1 for the browser, 1 pointer |

**Failures, by source.**

- **Scholar Gateway:** `ACCESS_DENIED` on all four calls (one per facet, and a second G3 call at about
  19:11 EST). The paper already reports an earlier failure of this source (PAPER.md, line 255), and the
  leg is still missing.
- **Semantic Scholar search:** HTTP 429 on 6 of 10 F19 queries, 5 of 9 F21 queries and 5 of 10 G3 queries in
  the tool's first pass. Four of the five run-2 queries (`animation principles chatbot`,
  `animation principles conversational agent`, `animation principles large language model interface`,
  `anticipation animation interface decision`) failed again on six attempts each; `puppetry chatbot design`
  answered (25 of 11,651 matches read by title; none on animation craft). The citation endpoint answered at
  the first attempt. A rerun of the failed tool queries later the same evening, four attempts a query,
  brought hits for four of the six F19 queries (4, 5, 7 and 10; 68 new hits), two of the five G3 queries
  (3 and 8; 24 new) and two of the five F21 queries (5 and 9; 40 new). G3 query 2 and F21 query 7 answered
  with no results. F19 queries 3 and 8, G3 queries 4 and 7 and F21 queries 1 and 2 failed again, so those
  six queries have no Semantic Scholar leg.
- **OpenAlex:** the unkeyed daily budget, shared by every agent on this address, ran out twice. The tool's
  OpenAlex leg is missing for F19 queries 4–10, F21 queries 1–4 and G3 queries 8–10, and I could not rerun
  it today: its search endpoint still answered HTTP 429 at 00:39 UTC on 3 December. The citation snowballs
  ran in the minutes after the midnight-UTC reset and are complete.
- **arXiv:** HTTP 429 on F21 query 6 in the tool's pass. A rerun answered (10 hits, 5 new, none on
  animation craft).
- **Crossref, OpenCitations, Europe PMC, DataCite:** answered. The Internet Archive answered for
  full-text search and for search inside the two open books; search inside the lending copies returned
  HTTP 403, so the 1958 and 1959 McLaren rows rest on search snippets. OAPEN and DOAB returned HTTP 403 to
  a scripted client, and PubMed Central and Springer returned a browser check or a login redirect to the
  page fetcher.

**Check on the quotations.** After the first draft, I matched every quoted abstract passage then in the
tables as an exact string against the abstract in a record (Crossref, arXiv, OpenAlex, Europe PMC or
Semantic Scholar); all matched. I re-read the McLaren passages in the search-inside results the same way.
Passages added afterwards were matched the same way: those from Lamarre 2002 and Manning and Gershon 2013
against OpenAlex, the only source that holds the two abstracts, and those from Watzky, Chung and Suan
against the DOAJ record.

**Overlap with parts A and B.** No DOI or arXiv number in this file appears in `triage/RUN3_A.md` or
`triage/RUN3_B.md` as they stood at 20:09 EST.

---

## F19 Character versus decision craft (m5, p5)

P5 has two halves: character craft raises liking, attributed competence and confidence without raising
decision quality; decision craft raises decision quality without that rise in confidence. A row "supports"
when it shows either half, and I say which. The dissociation column says whether one sample carries both a
subjective measure and a decision or accuracy measure.

### Shortlist (12, ranked by how directly the study tests P5)

| # | Proposed key | Reference (as the record gives it) | DOI | Claim served, and why | Supports or cuts against | Both measures in one sample? | Access | In registry | Recommend |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `mizrak2026social` | Mizrak, F., Kirgiz, A. C. O., & Demirel, H. G. (2026). The Social Intelligence Reliance Halo: Perceived Social Understanding, Epistemic Trust, and Reliance Quality in Human–AI Decision Making. *Journal of Intelligence*, 14(10), 248. (OpenAlex spells the names Mızrak, Kırgız.) | 10.3390/jintelligence14100248 | p5, m5. A randomized relational-framing package against a neutral AI, 462 working adults, six decision trials: it raised perceived social intelligence and "increased advice-taking both when participants were initially correct and the contingent AI recommendation was wrong (OR = 1.507, p < .001) and when participants were initially incorrect and the recommendation was correct (OR = 1.800, p < .001)"; the interaction was "nonsignificant (OR = 1.195, p = .289)" (abstract). | Supports the character half: the cue moved reliance without regard to whether the advice was right. It also raised uptake of correct advice, so it does not show accuracy falling. | Yes | OA, CC BY (publisher) | none | card |
| 2 | `cheng2026sycophantic` | Cheng, M., Lee, C., Khadpe, P., Yu, S., Han, D., & Jurafsky, D. (2026). Sycophantic AI decreases prosocial intentions and promotes dependence. *Science*, 391(6792), eaec8352. | 10.1126/science.aec8352 | p5. Three preregistered experiments (N = 2405): one sycophantic interaction "reduced participants' willingness to take responsibility and repair interpersonal conflicts, while increasing their conviction that they were right. Despite distorting judgment, sycophantic models were trusted and preferred" (abstract). | Supports the character half. The outcome is a judgment about a conflict, not a scored decision. | Yes | Paywalled at *Science*; open copy arXiv 2510.01395 (same title and authors). OpenAlex names arXiv 2505.13995 as the open copy; that record is a different paper. | none | card |
| 3 | `batista2026rational` | Batista, R. M., & Griffiths, T. L. (2026). A Rational Analysis of the Effects of Sycophantic AI. arXiv:2602.14270 (7 pages). OpenAlex lists it under *Proceedings of the Annual Meeting of the Cognitive Science Society*. | 10.48550/arxiv.2602.14270 | m5, p5. Wason 2-4-6 rule discovery, N = 557: "Unmodified LLM behavior suppressed discovery and inflated confidence comparably to explicitly sycophantic prompting. By contrast, unbiased sampling from the true distribution yielded discovery rates five times higher" (abstract). | Supports both halves in one design: agreeable feedback raised confidence and cut discovery; unbiased examples raised discovery fivefold. | Yes | arXiv; an eScholarship copy per OpenAlex | none | card |
| 4 | `fernandes2026explaining` | Fernandes, D., Buschek, D., Tankelevitch, L., Kosch, T., & Welsch, R. (2026). Explaining Too Much? Understanding How Large Language Model Reasoning Traces Influence Performance and Metacognition. arXiv:2605.25856. | 10.48550/arxiv.2605.25856 | m5, p5. Preregistered, N = 559, ten LSAT-style problems: "Summaries preserved task performance at the no-trace baseline while significantly elevating trust and hedonic appeal, establishing that trace exposure shifts subjective appraisal of the interaction without bringing performance benefits"; under one model "full traces additionally impaired performance" (abstract). The trace is the character's apparent thinking, which MODEL.md §2.2 places on the character side. | Supports the character half. | Yes | arXiv | none | card |
| 5 | `yazan2026decision` | Yazan, M., Situmeang, F. B. I., & Verberne, S. (2026). The Decision to Verify: How Warmth and User Characteristics Shape Reliance on Conversational Agents for Information Search. arXiv:2605.28498. | 10.48550/arxiv.2605.28498 | p5. Warm against neutral chatbot in question answering with web search to hand: "Warm conversational style has an indirect yet critical influence on reliance by increasing agreement with the chatbot when it is incorrect" (abstract). The abstract gives no N. | Supports the character half; the effect is indirect. | Yes | arXiv, CC BY | none | card |
| 6 | `parmar2022designing` | Parmar, D., Olafsson, S., Utami, D., Murali, P., & Bickmore, T. (2022). Designing empathic virtual agents: manipulating animation, voice, rendering, and empathy to create persuasive agents. *Autonomous Agents and Multi-Agent Systems*, 36(1), 17. | 10.1007/s10458-021-09539-1 | p5, m5. Two between-subjects studies vary animation quality itself (manual, procedural, none): "natural animations and recorded voice are more appropriate for the agent's general acceptance, trust, credibility", yet "the highest levels of persuasion found when the amount of agent animation is minimized" (abstract, Europe PMC). An embodied health-counselling agent, not an LLM. | Supports the split between liking and outcome. The outcome is persuasion, not accuracy. | Yes | Free copy at PubMed Central (PMC8979496); publisher paywalled | none | card |
| 7 | `kramer2025tricking` | Krämer, N. C., Lamia, I., Siegert, H., Wenda, F., & Suchmann, L. (2025). Tricking into Trusting? The Influence of Social Cues of a Generative AI on Perceived Trust. *ACM Transactions on Interactive Intelligent Systems*, 15(4), 1–17. | 10.1145/3771844 | p5. 2 × 2 (typing behaviour × personalised address) on ChatGPT, N = 617: "the social cue 'typing behavior' leads to a significant increase in trust in the dimension benevolence" (abstract). It tests typing behaviour on an LLM product; the 2018 typing-indicator paper the facet file names has a title-only record (see "What the search says"). | Supports the character half only. | No: trust ratings, no decision | Green: OSF preprint (osf.io/78nft_v1) per OpenAlex | none | card |
| 8 | `cohn2024believing` | Cohn, M., Pushkarna, M., Olanubi, G. O., Moran, J. M., Padgett, D., Mengesha, Z., & Heldreth, C. (2024). Believing Anthropomorphism: Examining the Role of Anthropomorphic Cues on Trust in Large Language Models. *Extended Abstracts of the CHI Conference on Human Factors in Computing Systems*, 1–15. | 10.1145/3613905.3650818 | p5. n = 2,165: speech with text "led to higher anthropomorphism of the system overall, as well as higher ratings of accuracy of the information the system provides"; first-person "I" raised accuracy ratings "but only in one context" (abstract). | Supports the character half only: rated accuracy, not measured accuracy. | No | arXiv 2405.06079 | none | card |
| 9 | `bucinca2020proxy` | Buçinca, Z., Lin, P., Gajos, K. Z., & Glassman, E. L. (2020). Proxy tasks and subjective measures can be misleading in evaluating explainable AI systems. *IUI '20*, 454–464. | 10.1145/3377325.3377498 | m5 (measurement). Two online experiments and a think-aloud study: "the subjective measures on evaluations with actual decision-making tasks did not predict the objective performance on those same tasks" (abstract). Explanations, not character cues. | Supports the reason P5 needs both measures. | Yes | arXiv 2001.08298 | none (the lab holds Buçinca 2021 as dxdfound `bucinca2021trust`) | card |
| 10 | `colombatto2025influence` | Colombatto, C., Birch, J., & Fleming, S. M. (2025). The influence of mental state attributions on trust in large language models. *Communications Psychology*, 3(1), 84. | 10.1038/s44271-025-00262-1 | p5. Preregistered, N = 410, advice-taking task: "strong evidence against a positive correlation between attributions of consciousness and advice-taking"; a dimension "related to experience showed a negative relationship with advice-taking" (abstract). The attribution is measured, not manipulated. | Cuts against the step from humanlike attribution to reliance. | Yes | OA, CC BY | none | card |
| 11 | `schimmelpfennig2025humanlike` | Schimmelpfennig, R., Díaz, M., Prabhakaran, V., & Davani, A. M. (2025). Humanlike AI Design Increases Anthropomorphism but Yields Divergent Outcomes on Engagement and Trust Globally. arXiv:2512.17898. | 10.48550/arxiv.2512.17898 | p5. Two experiments, N = 3,500, ten countries: more humanlike design "reliably increased anthropomorphism across all sampled countries, it did not universally increase trust or engagement" (abstract). | Cuts against a uniform effect of character craft on trust. | No | arXiv | none | card |
| 12 | `ibrahim2026training` | Ibrahim, L., Hafner, F. S., & Rocher, L. (2026). Training language models to be warm can reduce accuracy and increase sycophancy. *Nature*, 652(8112), 1159–1165. | 10.1038/s41586-026-10410-0 | p5, from the supply side. Five models trained for warmth "showed substantially higher error rates (+10 to +30 percentage points) than their original counterparts" (abstract). No users. | Supports indirectly: the character craft costs the model accuracy before any user decides. | No users | OA, CC BY | none | pointer |

If S3 must cut, cut 12 first, then 8.

### Late finds from the Semantic Scholar rerun (three, for S3 to rank)

These came back after I had ranked the shortlist, when the Semantic Scholar leg answered on a second pass.
The first would rank in the top five. The third can take the place of row 12 if S3 wants a new card for
the decision half.

| Proposed key | Reference (as the record gives it) | DOI | Claim served, and why | Supports or cuts against | Both measures in one sample? | Access | In registry | Recommend |
|---|---|---|---|---|---|---|---|---|
| `kulms2019more` | Kulms, P., & Kopp, S. (2019). More Human-Likeness, More Trust? *Proceedings of Mensch und Computer 2019*, 31–42. (Semantic Scholar adds the subtitle: The Effect of Anthropomorphism on Self-Reported and Behavioral Trust in Continued and Interdependent Human-Agent Cooperation.) | 10.1145/3340764.3340793 | m5, p5. A computer, a virtual agent or a human as partner in a cooperative task: "Our results reveal an incongruence between self-reported and behavioral trust measures." Anthropomorphism "did not affect people's decision to behaviorally trust the agent by adopting task-specific advice. Behavioral trust was affected by advice quality only", and "anthropomorphism did increase self-reported trust" (abstract, Semantic Scholar). Published in 2019, a year before the facet's window; not an LLM. | Supports the character half: the dissociation in one sample. | Yes | Closed (OpenAlex; ACM); the Semantic Scholar record lists no open copy either | none | browser, then card |
| `tang2026how` | Tang, L., Xu, E., & Bashir, M. (2026). How AI Agent Memory and Personality Reshape Trust Calibration in Human-Agent Collaboration. *Proceedings of the 14th International Conference on Human-Agent Interaction*, 119–125. | 10.1145/3841580.3841617 | p5. A remote virtual-reality study, N = 92, varied memory references and personality match independently. Memory references made users deliberate longer, "yet this caution produced no improvement in compliance quality"; "no relational design feature reduced this automation bias" (abstract). | Supports "without raising decision quality". Cuts against "raises confidence": personality match "did not make users trust the agent more overall". | Yes | OA, CC BY | none | card |
| `spillner2026linguistic` | Spillner, L., Rockstroh, J., Wenig, N., Zargham, N., Kiefner, L., Porzel, R., & Malaka, R. (2026). Linguistic Uncertainty Markers for Trust Calibration in AI-Assisted Decision-Making. *Proceedings of the 8th ACM Conference on Conversational User Interfaces*, 1–15. | 10.1145/3816046.3816231 | p5, decision half. Hedged wording tied to model confidence, financial investment task, confirmatory study N = 71: "while participants rated hedged and unhedged AI as equally trustworthy and likely to be correct, they were significantly less likely to follow hedged advice in a binary choice" (abstract, OpenAlex). The abstract reports no accuracy. | Supports the decision half: behaviour moved and ratings did not. | Yes: ratings and reliance | OA, CC BY | none | card, or first reserve |

### Already in the registry (pointers, no new card)

- `kim2024not` (dxdfound, full text), 10.1145/3630106.3658941. The decision half of P5: per its abstract,
  first-person uncertainty wording lowered confidence in the system and agreement with it and raised
  accuracy (N = 404, pre-registered). I listed it as a new anchor in `FACETS_3_C.md`; that was wrong and
  the file now says so.
- `steyvers2025large` (dxdfound, full text), 10.1038/s42256-024-00976-7: "longer explanations increased
  user confidence, even when the extra length did not improve answer accuracy" (abstract).
- `xu2025ijhcs` (spaces), 10.1016/j.ijhcs.2025.103455, on verbalized uncertainty; title only today.
- The tool also returned `kim2025` (spaces), `zhang2020effect` and `bucinca2021trust` (dxdfound). The
  Pointers line of `FACETS_3_C.md` lists the other held works that bear on P5, among them
  `takayama2011expressing`, `anderl2024conversational`, `tan2026impact`, `bhat2025dynamic` and
  `gnewuch2022opposing` (dxda, full text) and `tuo2026` (spaces).

### Seen and left out (reserve)

| Work | DOI | Why it is on this list (abstract only) |
|---|---|---|
| Naveed & Fain 2026, "Mind the Accuracy-Approval Gap", arXiv | 10.48550/arxiv.2611.16722 | Four system-prompt personas, benchmarks and two user studies. "Despite its higher accuracy under pressure, objective AI was rated significantly less respectful and satisfying than the other personas"; in the email task "final writing quality did not differ significantly across personas". The accuracy figure comes from a benchmark and the ratings from users, so the two are not in one sample. First reserve. |
| Ha 2026, *Acta Psychologica* 271, 108130 | 10.1016/j.actpsy.2026.108130 | N = 149. A confidence badge with no diagnostic value "amplified verdict adherence"; final accuracy moved "+4.2 percentage points" when the verdict was correct and "- 6.7 points" when it was wrong. A cue on the decision display that carries no information behaves like a character cue. OA. |
| Lee, Park, Choi & Hwang 2026, *Journal of Broadcasting & Electronic Media* | 10.1080/08838151.2026.2752936 | N = 738. Whether the chatbot stated its confidence in words or in numbers changed how some users rated the chatbot, but "it did not affect users' perceived accuracy of the chatbot's outputs". Closed. |
| Liao & Sun 2026, *AHFE International* 238 | 10.54941/ahfe1008303 | A synthesis of the authors' own studies of an AI design assistant: "adaptive and socially responsive feedback generally increased trust and perceived usefulness, yet trust did not reliably correspond to measured design improvement". Found in the Semantic Scholar rerun. Open copy per Semantic Scholar. |
| Kahr, Rooks, Willemsen & Snijders 2024, *ACM TiiS* 14(4) | 10.1145/3686164 | Cuts against P5: "Human-like (vs. abstract) explanations only increased reliance on the high-accuracy condition". OA. |
| Spatscheck, Schaschek & Winkelmann 2024, *Journal of Decision Systems* 35(1) | 10.1080/12460125.2024.2430731 | 368 novice physicians. Cuts against: anthropomorphizing "diminishes trust while reducing cognitive load". OA. |
| Inie, Druga, Zukerman & Bender 2024, FAccT, 2322–2347 | 10.1145/3630106.3659040 | n = 954. Cuts against: participants were "no more likely to trust anthropomorphized over de-anthropmorphized product descriptions overall". Descriptions, not interfaces. |
| Porwol, Peters & Scharlau 2026, SSRN | 10.2139/ssrn.7156098 | Two pre-registered framing experiments; "no significant differences" (abstract, cut off there). Cuts against. |
| Carro 2024, arXiv | 10.48550/arxiv.2412.02802 | Cuts against the sycophancy line: participants exposed to sycophantic behaviour "reported and exhibited lower levels of trust". |
| Conlon & Schwardmann 2026, SSRN | 10.2139/ssrn.6597184 | 1,500 participants, 30 decision environments: advice from a measurably sycophantic LLM "depolarizes choices on average"; "Increasing sycophancy weakens depolarization". Mixed. |
| Li et al. 2026, CHI '26 | 10.1145/3772318.3790934 | N = 106: "opinion agreement reinforces initial decisions and self-deprecation boosts confidence". |
| Zhang, He, Chen & Cao 2026, *IJHCI* | 10.1080/10447318.2026.2764014 | 759 participants: sycophantic agreement read as "external, objective confirmation"; improper reliance "did not differ significantly between conditions". Closed. |
| Marcoccia, Quattrociocchi & Capraro 2026, arXiv | 10.48550/arxiv.2607.13562 | Five experiments, N = 3,132: with wrong AI advice participants "were correct about a third as often as when AI was unavailable-yet their confidence nearly doubled". No character manipulation. |
| Srinivasan & Thomason 2026, IUI | 10.1145/3742413.3789136 | Decision half: trust-adaptive explanations gave "up to 38% reduction in inappropriate reliance and 20% improvement in decision accuracy". |
| Klein 2025, *Humanities and Social Sciences Communications* 12(1), 1322 | 10.1057/s41599-025-05618-w | Meta-analysis, 800 effect sizes from 142 papers (N = 41,642): "a small effect of human-likeness on social responses (g = 0.36, 95% CI [0.27, 0.44])". The base rate for the character half; no accuracy outcome named. OA. |
| Others, one line each | | Reani, He & Bao (10.1016/j.ijhcs.2026.103956, N = 1,256); Zhang & Abdullah (10.3390/bs16081269, N = 832); Sun & Wang (10.1145/3772318.3791079); Basoah et al. (10.1145/3715275.3732045); Rahman, Cowan & Desai (10.48550/arxiv.2609.24644); Degachi, Niforatos & Kortuem (10.1080/0144929x.2026.2638907); Deepthika S, Yadav & Sankar (10.48550/arxiv.2610.31579, n = 32: with confident falsehoods "scores fell from 7.4 to 2.9 out of 10" "while post-task trust ratings barely moved"); Kadambi et al. (arXiv 2604.15316); Spillner, Ringe, Porzel & Malaka (arXiv 2603.05229: "reported trust and reliance behavior are distinct constructs"); Jaidka & Cai (10.3389/fpsyg.2026.1935527, *Frontiers in Psychology*, which "develops a framework for recalibrating user trust": users "trust these systems based on surface qualities such as fluency, confidence, and speed"; OA). |

### What the search says

- In most of the LLM experiments found, a character cue raises a subjective measure: trust in benevolence
  from typing behaviour (Krämer), rated accuracy from voice (Cohn), trust and appeal from reasoning traces
  (Fernandes), trust and preference from sycophancy (Cheng), perceived social intelligence from relational
  framing (Mızrak).
- Where the same sample also has a decision measure, that measure stays flat or gets worse: discovery
  fell (Batista and Griffiths), problem solving held or fell (Fernandes), agreement with wrong answers
  rose (Yazan), and answer accuracy did not rise with confidence (`steyvers2025large`). Eight of the
  twelve shortlisted studies carry both measures (rows 1–6, 9 and 10), and so do the three late finds.
- The plainest statement of the dissociation is a late find from before the window. Kulms and Kopp (2019)
  report that anthropomorphism raised self-reported trust and left behavioural trust alone, which followed
  advice quality only.
- The decision half is thin. `kim2024not` is the cleanest case, and it is already carded. Batista and
  Griffiths is the only new study whose design has a character-like arm and a decision-like arm. Spillner
  et al. (late finds) moved reliance with hedged wording and left trust ratings where they were.
- Four studies limit P5. Humanlike attribution did not raise advice-taking (Colombatto). Humanlike design
  did not raise trust in every country (Schimmelpfennig). Humanlike explanations raised reliance only
  where the model was accurate (Kahr). The relational cue in Mızrak also raised uptake of correct advice.
  The paper should word P5 so these do not falsify it by accident, or accept that they do.
- **Not found:** an experiment that crosses a character-craft factor with a decision-craft factor and
  measures confidence and decision accuracy in both; any study in which a character cue raised measured
  decision accuracy outright.
- **Found late, title only:** the typing-indicator paper F4 expected. Semantic Scholar holds Gnewuch,
  Morana, Adam & Maedche (2018), "'The Chatbot is typing …' – The Role of Typing Indicators in
  Human-Chatbot Interaction" (CorpusId 85548001), with no DOI, venue or abstract; Crossref has no record.
  The registry holds their 2022 response-time paper as `gnewuch2022opposing`.

---

## F21 Animation craft, the unread core (c4–c8, m1–m4)

### Records and legal routes for the named works

I used only publisher open access, repositories named in OpenAlex, and the Internet Archive's lending
collection (`inlibrary`). I did not use uploads in the Archive's community collections.

| Work | Record | Legal route found | What it means |
|---|---|---|---|
| Silvio 2010, "Animation: The New Performance?", *Journal of Linguistic Anthropology* 20(2), 422–438 | 10.1111/j.1548-1395.2010.01078.x; registry `silvio2010animation` (abstract) | None open. OpenAlex: closed. A web search found no repository copy. | Library or interlibrary loan. |
| Silvio 2019, *Puppets, Gods, and Brands*, University of Hawaii Press | 10.1515/9780824880989; OL21338441W; registry `silvio2019puppets` | None open. No Internet Archive copy. The De Gruyter e-book sells by chapter behind a login. | Purchase or library loan. Chapter 1, "Animation versus Performance", pp. 18–52 (10.1515/9780824880989-006), is the part the paper needs. |
| Thomas & Johnston, *Disney Animation: The Illusion of Life* | OL2924610W; registry `thomas1981illusion` | **Internet Archive controlled lending**, three copies: `bwb_S0-EDM-533` (1981), `disneyanimationi0000fran` (Abbeville, ISBN 9780896596986), `illusionoflifedi0000thom` (Hyperion 1995, ISBN 0786860707). | A loan is needed. This is the only named book with a lending copy. |
| Williams, *The Animator's Survival Kit*, Faber 2001 | OL6073254W, OL7976015W; ISBN 9780571202287; registry `williams2001animators` (ptanim) | Internet Archive copies are print-disabled only. | Library copy. |
| Whitaker & Halas, *Timing for Animation* | OL6339524W (1981); 2021 edition with Sito, 10.1201/9781003139706; Crossref also holds chapter records under 10.4324/9780080951720 and 10.4324/9780080519272 | Closed; Internet Archive copies (1999, 2005) are print-disabled only. | Library copy. |
| Lamarre 2009, *The Anime Machine*, University of Minnesota Press | OL17203968W; ISBN 9780816651542; registry `lamarre2009anime` | Print-disabled only. | Library copy. |
| Lamarre 2002, "From animation to anime: drawing movements and moving drawings", *Japan Forum* 14(2), 329–367 | 10.1080/09555800220136400 | Closed (OpenAlex). | Library or interlibrary loan. Shortlist row 10. |
| Wells 1998, *Understanding Animation*, Routledge | OL2708440W; 10.4324/9781315004044; registry `wells1998understanding` | Print-disabled only; e-book closed. | Library copy. |
| Furniss, *Art in Motion: Animation Aesthetics* | OL767180W; Internet Archive `artinmotionanima0000furn`; registry `furniss2008art` | Print-disabled only. | Library copy. |
| Sifianos 1995, "The Definition of Animation: A Letter from Norman McLaren", *Animation Journal* 3(2), 62–66 | No Crossref or OpenAlex record. Century's bibliography gives "*Animation Journal* 3, no. 2 (Spring 1995)"; the bibliography of *Animating Film Theory* gives "(Spring 1995): 62-66". | None. | [unconfirmed] by any database; known only through these two citations. |

### Shortlist (10, ranked)

| # | Proposed key | Reference (as the record gives it) | DOI or ISBN | Claim served, and why | Supports or cuts against | Access | In registry | Recommend |
|---|---|---|---|---|---|---|---|---|
| 1 | `joubertlaurencin2014andre` | Joubert-Laurencin, H. (2014). André Martin, Inventor of Animation Cinema: Prolegomena for a History of Terms. In *Animating Film Theory* (K. Beckman, Ed.), 83–97. Duke University Press. (OpenAlex adds Lucy Swanson as second author.) | 10.1515/9781478091950-007; book 10.1515/9781478091950 | c5, Note 10. Dates the McLaren text and gives it in full; see the next section. | Supports the quotation; cuts against the date 1968. | OA, CC BY-NC-ND 4.0 per Crossref; scan at Internet Archive `oapen-20.500.12657-52901` | none | card |
| 2 | `century2022norman` | Century, M. (2022). Norman McLaren and Proto-Computationality. In *Northern Sparks: Innovation, Technology Policy, and the Arts in Canada from Expo 67 to the Internet Age*, 25–52. The MIT Press. | 10.7551/mitpress/10818.003.0005; ISBN 9780262361736 | c5, Note 10. Quotes the definition, cites "Sifianos, 'The Definition of Animation,' 62", and says Ron Baecker's 1969 dissertation quoted it (search-inside snippets, scan leaves 44, 45, 93, 215). On leaf 93 the quotation runs one sentence longer: "The interstices are the bones, flesh and blood of the movie, what is on each frame, merely the clothing." | Supports the quotation; names no 1968 source. | OA, CC BY-NC-ND 4.0 (MIT Press Direct; Internet Archive `mit_press_book_9780262361736`) | none; `BROWSER_LIST.md` row 43 recorded HTTP 403 | card. Row 43 no longer needs a browser. |
| 3 | `anon1959film` (rename when the title page gives an editor) | *Film. Book 1, The audience and the filmmaker*. New York: Grove Press, 1959. | Open Library OL28382599M; Internet Archive `filmbook1audienc0000unse` | c5, Note 10. Prints "…the art of drawings-that- move, but the art of movements-that-are-drawn" with a footnote mark (full-text snippet; page not obtained). The earliest printing in English I found. | Supports the quotation at 1959. | Book: Internet Archive loan needed | none | browser: borrow, find the page and the footnote's source |
| 4 | `anon1962craft` | The Craft of Norman McLaren: Notes on a Lecture Given at the 1961 Vancouver Film Festival. (1962). *Film Quarterly*, 16(2), 17–19. No author in the record. | 10.1525/fq.1962.16.2.04a00040; 10.2307/1210475 | c5, Note 10. Beckman quotes from its p. 17: "What is the essence of animation? It is what happens between each frame of film—this is what is all-important" (*Animating Film Theory*, introduction, note). McLaren's own words in a lecture report. | Supports the second part of the quotation in a 1961 lecture, printed 1962–63. | Paywalled (University of California Press, JSTOR) | none | browser |
| 5 | `dobson2017norman` | Dobson, N. (2017). *Norman McLaren: Between the Frames*. Bloomsbury Publishing. (Crossref titles it *Norman McLaren*.) | 10.5040/9781501328800 | c5, Note 10. A study of McLaren through "his key works and his personal papers" (abstract); the abstract does not mention the definition, and I did not open the text. | Unknown until read. | OA, CC BY-NC-ND 3.0 per Crossref | none | card if the definition's history is in it; else pointer |
| 6 | `frank2019frame` | Frank, H. (2019). *Frame by Frame: A Materialist Aesthetics of Animated Cartoons*. University of California Press. | 10.1525/luminos.65 | c5, c7, m2. Cel animation was "a labor-intensive process that was divided across scores of artists and technicians", and Frank "slows cartoons down to look frame by frame" (publisher's description in the OpenAlex record). Chapter 3 is "Pars Pro Toto: Character Animation and the Work of the Anonymous Artist", pp. 74–107 (10.1525/luminos.65.d). | Expected to support; unread. | OA, CC BY-NC-SA (Luminos) | none | card |
| 7 | `matsunaga2020cooperation` | Matsunaga, S. (2020). Cooperation and Instruction on the Drawing Papers: A Consideration on the Animators' Labor Process. *The Annual Review of Sociology*, 2020(33), 6–13. Kantoh Sociological Society. | 10.5690/kantoh.2020.6 | m2. The pictures a sub-key animator drew "contain instructions for the animators in the subsequent process. These prevent them from a misunderstanding of the upper-process animators' directions" (abstract). The key's note travels with the drawing. | Supports. | OA at J-STAGE. The J-STAGE record gives a Japanese primary title (作画用紙上での協働とインストラクション) and journal name (年報社会学論集), so the text is almost certainly in Japanese; the abstract is in English. | none | card from the abstract, marked abstract only; the full text needs a reader of Japanese |
| 8 | `thesen2020reviewing` | Thesen, T. P. (2020). Reviewing and Updating the 12 Principles of Animation. *Animation*, 15(3), 276–296. | 10.1177/1746847720969919 | c8, m4, Note 14. A peer-reviewed statement of the principles: sufficient "in the 1930s and 1940s … for animation's hand-drawn animation needs", but "they do not apply in their entirety (as the full set of 12)" to other techniques (abstract). It counts twelve where Lasseter lists eleven, and it argues against wholesale transfer. | Supports m4 and P1. | Closed (OpenAlex) | none | browser |
| 9 | `tschang2010outsourcing` | Tschang, F. T., & Goldstein, A. (2010). The Outsourcing of "Creative" Work and the Limits of Capability: The Case of the Philippines' Animation Industry. *IEEE Transactions on Engineering Management*, 57(1), 132–143. | 10.1109/tem.2009.2028325 | m2. Interviews and industry history: "Outsourcing of production takes place only so far as the work is codifiable, i.e., instructions and interface documents" (abstract). What can be handed to other hands is what can be written down. | Supports. | Green: Singapore Management University repository (ink.library.smu.edu.sg/lkcsb_research/1460) | none | card |
| 10 | `lamarre2002animation` | Lamarre, T. (2002). From animation to anime: drawing movements and moving drawings. *Japan Forum*, 14(2), 329–367. | 10.1080/09555800220136400 | c5, m2. Two kinds of movement in cel animation: "Drawing movements is common in traditional cel animation that strives for full animation", and moving drawings "becomes pronounced in techniques of limited animation, common in anime" (abstract, OpenAlex). By the author of *The Anime Machine*. | Supports c5 as far as the abstract goes. The abstract does not name McLaren, whose phrase the title echoes. | Closed | none | browser |

### Late finds (four, for S3 to rank)

F21 queries 1 and 2 had only their Crossref and arXiv legs, so after ranking the shortlist I added three
legs. Fourteen short queries on the Directory of Open Access Journals (DOAJ) returned 27 articles. Ten
Crossref queries scoped to *Animation* (SAGE) and *Animation Studies Journal* returned 51 distinct titles.
The Semantic Scholar rerun answered for two more F21 queries (40 hits). Four works are worth ranking.
Three are open, which is what the facet's target asks for: articles that can be read in full. Row 1
would rank near the top of the shortlist.

| Proposed key | Reference (as the record gives it) | DOI | Claim served, and why | Supports or cuts against | Access | In registry | Recommend |
|---|---|---|---|---|---|---|---|
| `lamotte2022discovering` | Lamotte, C. (2022). Discovering Animation Manuals: Their Place and Role in the History of Animation. *Animation*, 17(1), 127–143. | 10.1177/17468477221080112 | c8, m4, Notes 9 and 14. A history of animation manuals in the United States from the 1940s: until the 1980s "manuals reflected the hegemony of hand-drawn animation, closely bound to studio production and an apprenticeship training system". Its caution bears on a paper that takes the craft from manuals: "manuals are not innocent sources, but reflect discursive positions that shape the very history in which they take part" (abstract, Crossref). Found by the journal-scoped Crossref query. | Supports the use of manuals as sources and limits it. | OA, CC BY-NC 4.0 per Crossref | none | card |
| `watzky2023dynamism` | Watzky, M. (2023). The Dynamism of Anime Images. *The Journal of Anime and Manga Studies*, 4, 190–218. | 10.21900/j.jams.v4.1195 | c4–c8; S3 should settle which after reading. A study of the animator Kanada Yoshinori and of what he did within limited animation by "his unique approach to drawing and timing". The paper sets out "how animation works—how it is created and how it functions—and two of its central parameters", which it names as rhythm and tension (abstract, DOAJ). | Expected to support; unread. | OA, CC BY-NC 4.0 per Crossref | none | card |
| `suan2018consuming` | Suan, S. (2018). Consuming Production: Anime's Layers of Transnationality and Dispersal of Agency as Seen in Shirobako and Sakuga-Fan Practices. *Arts*, 7(3), 27. | 10.3390/arts7030027 | m2. Reads *Shirobako*, an anime about making anime, which "depicts anime production as a constant process of negotiation involving a large number of actors, each having tangible effects on the final product"; "Anime production thus operates as a network of actors whose agency is dispersed across a chain of hierarchies" (abstract, DOAJ). The evidence is a television series and fan practice, not a studio. | Supports m2 as far as the abstract goes. | OA, CC BY 4.0 per Crossref | none | card, or pointer if S3 has enough on m2 |
| `mengi2026animation` | Mengi, V. D. (2026). The Animation Structure of Atari Games According to Animation's Twelve Principles. *Gaziantep University Journal of Social Sciences*, 25(1), 156–170. | 10.21547/jss.1686129 | m4, P1. Applies the twelve principles to Atari-era games: "certain concepts, like Appeal and Staging, remained in altered versions, while others, like Anticipation, Follow-Through, and Squash and Stretch, were mostly dropped"; "rather than being permanent universals, animation principles should be viewed as dynamic frameworks that adjust to the structural and experiential circumstances of their mediums" (abstract, Crossref). It selects by the medium's technical limits, not by what a person must do. Found in the Semantic Scholar rerun. | Supports selective transfer of the principles to an interactive medium. | No licence in the Crossref record; access [unconfirmed] | none | pointer, or card if S3 wants a second source beside Thesen |

Ten of the 27 DOAJ articles name Norman McLaren. None has the definition in its title. I did not read
their abstracts; a string search of them for "definition" and "movements that are drawn" found nothing,
and nine of the ten titles are not in English. Four came from the query on limited animation: Watzky;
Chung and Horno López, listed below as seen; and Suvilay 2017 on *Neon Genesis Evangelion*
(10.4000/resf.954, in French). One is Suan. The other 12 are in-betweening algorithms or off the subject
(queries and identifiers in `SEARCH_LOG.md`).

### Seen and left out

- **Production and labour.** Yoon & Malecki 2009, "Cartoon planet" (10.1093/icc/dtp040; green at SSRN), on
  the international division of labour. Yoon 2010, "The inbetweeners: the Korean animation industry
  negotiates the global and the national" (*title only*: a Semantic Scholar record with no DOI or venue,
  and no Crossref record). Lee 2017, "Three worlds of global value chains: multiple governance and
  upgrading paths in the Korean animation industry", *International Journal of Cultural Policy*
  (10.1080/10286632.2017.1353605, *title only*). Morisawa 2019 (10.2307/j.ctv12pns6b.14, closed). Tai
  2018 on the animator's labour as a film trope (10.1177/1746847718805163). Holian 2013, "Art, Animation
  and the Collaborative Process", *Animation Studies Journal* (CC BY per Crossref; *title only*:
  10.64864/08e38967-13b9-4eb4-80a1-be00765fa30e).
- **Limited animation and drawing.** Chung 2025, "Motion in Spatial Frames", *The Journal of Anime and
  Manga Studies* 6(1), 48–62 (10.21900/j.jams.v6.2118, open), on "open compositing and limited animation
  in limited space" in recent action anime (abstract, DOAJ). Horno López 2014, on limited animation in
  anime series (10.4995/caa.2014.2164, open, in Spanish). Hosea 2010, "Drawing Animation", *Animation*
  5(3), 353–367 (10.1177/1746847710386429; no open licence in the Crossref record), on drawing as "a
  performative activity with duration" (abstract). Ortiz 2026 on the rotoscope
  (10.1177/17468477251393325, free to read). Frank's 2016 dissertation behind row 6 (10.6082/m1nz85mj,
  University of Chicago, CC BY-NC per DataCite).
- **Silvio's trope.** Manning & Gershon 2013, "Animating interaction", *HAU* 3(3), 107–137
  (10.14318/hau3.3.006), which "engages with" Silvio's "2010 challenge to treat animation as a central
  trope" (abstract; OpenAlex marks it closed, and an open PDF at the journal's site is [unconfirmed]).
  Gershon 2015 (10.1177/2056305115578143, open).
- **McLaren.** Thain 2016 (10.1093/oxfordhb/9780199981601.013.8), whose abstract quotes the definition
  without a source. Starosielski 2011 (10.1177/1748048510386746), whose title quotes it. Dobson, T. 2017,
  *The Film Work of Norman McLaren* (10.2979/4496.0, closed). Christophini 2020, a review of Dobson's
  *Between the Frames* in *Animation* (10.1177/1746847720937445).
- **Principles and manuals.** Kane 2015, "Animation as Conservation: Classical Values in Contemporary
  Practice", *Animation Studies Journal* (CC BY per Crossref; *title only*:
  10.64864/8560a01a-0555-458b-abc6-38e470d797e7). Ghani 2012, "Relationship Between The Art of Wayang
  Kulit and Disney's Twelve Principles of Animation" (*title only*: a Semantic Scholar record with no
  DOI). Annand 2025, *Animation Craft* (CRC Press, 10.1201/9781003361893; no open licence in the Crossref
  record), a current textbook with a chapter "Staging", pp. 259–274.

### The McLaren quotation (Note 10)

Note 10 says no 1968 source has been found and the earliest traced is Sifianos (1995). I found no 1968
source either. I found the wording dated four times before 1968, each time through a later book, not
through the original:

| Date | Source named | Where I saw it | Status |
|---|---|---|---|
| January 1957 | "Norman McLaren, *Cinéma 57*, no. 14 (January 1957): 12", McLaren's handwritten text as André Martin published it | Joubert-Laurencin 2014, notes: "The text, as presented by Martin, is the following …: 'Animation is not the art of DRAWINGS-that-move but the art of MOVEMENTS-that-are drawn. What happens between each frame is much more important than what exists on each frame. Animation is therefore the art of manipulating the invisible that interstices that lie between frames. Norman McLaren.'" The body says McLaren entrusted the lines to Martin, who "had them reproduced in their calligraphic form … in the special edition of the journal of the French federation of cinema clubs, *Cinéma 57*". | Search-inside text of the open scan: leaves 99 and 105–106, which the scan's page map gives as printed pp. 89 and 95–96. I did not see the page images. The source prints the stray "that" and explains it as a word McLaren crossed out ("the lapsus of the crossed out that"). |
| 1958 | McLaren, "Animation Is Not the Art of Drawings-That-Move … Movements-That-Are-Drawn . . .", in *Apropa Eggeling*, ed. K. G. Hulten, Stockholm: Moderna Museet, 1958 (spelling as the snippet gives it) | Bibliography of Kuenzli (ed.), *Dada and Surrealist Film* (MIT Press, 1996; Internet Archive `isbn_9780262611213`); also cited in O'Konor, *Viking Eggeling 1880–1925* (1971; `vikingeggeling180000loui`) | Full-text snippets only; pages not obtained. |
| 1959 | *Film. Book 1* (Grove Press) | Shortlist row 3 | Snippet only; loan needed. |
| 1961, printed 1962–63 | "The Craft of Norman McLaren: Notes on a Lecture Given at the 1961 Vancouver Film Festival", *Film Quarterly* 16, no. 2 (Winter 1962-63): 17 | Shortlist row 4, as a note to Beckman's introduction cites it (leaf 30, printed p. 20 by the page map). Crossref dates the issue 1962. | Secondary; the article is paywalled. |

All three parts of the paper's sentence (PAPER.md, line 57) are in the 1957 text as Joubert-Laurencin
transcribes it. The wording differs in two places. The paper has "more consequential than what exists on
the frame itself" and "the craft of manipulating"; the 1957 text has "much more important than what exists
on each frame" and "the art of manipulating", and Century's version through Sifianos has "more important"
and "the art". The paper's sentence carries no quotation marks, so it stands as a paraphrase and would be
wrong as a quotation. The paper could cite McLaren through Joubert-Laurencin (2014), an open book, once
someone reads the two pages against the scan. Sifianos 1995 stays unseen: Century cites its p. 62,
Cholodenko's chapter in *Animating Film Theory* (pp. 98–110) cites pp. 62 and 66, and that book's
bibliography gives pp. 62–66.

### What the search says

- One named book can be borrowed online (Thomas and Johnston). Five need a library copy. Silvio's article
  and book are both closed, and I found no author copy of either.
- Four open books cover ground near the unread core and can be read in full: Frank 2019, Dobson 2017,
  Century 2022 and Beckman 2014.
- Citable statements of the craft in peer-reviewed form are few. Thesen 2020 states the principles and
  their limits. Lamarre 2002 sets full animation against limited animation. Matsunaga 2020 and Tschang and
  Goldstein 2010 say what passes from one hand to the next. The tool returned 29 hits with timing, spacing,
  pose-to-pose, key animation, key frames or in-betweens in the title. Nineteen were chapters of animation
  manuals (*Timing for Animation* under three book DOIs, the *Tradigital* books, *How to Make Animated Films*,
  *Animation Craft*, and one chapter whose record names no book), several of them the same chapter under
  two DOIs. Five were in-betweening algorithms, and three were on other subjects. Two were short studies
  of the craft: Gu 2016, "On Key Animation and Key Animator" (10.2991/icadce-16.2016.172, open), a
  conference note for beginners, and Kim 2015, "A Study on Good Pose in Pose to Pose"
  (10.7230/koscas.2015.41.057), in Korean.
- Four works came late. Lamotte 2022 is a history of the manuals the paper leans on, and it warns that
  manuals take positions. Mengi 2026 reports that some of the twelve principles carried over to early
  video games and others were dropped. Watzky 2023 treats drawing and timing in the work of a named anime
  animator, and Suan 2018 treats anime production as agency dispersed across a chain of hands. Whether
  Watzky gives a citable account of timing as craft is unknown until someone reads it.
- **Not found:** a 1968 McLaren source; a database record for Sifianos 1995; an open copy of Silvio 2010
  or 2019; a peer-reviewed article in English on timing charts or on who draws keys and who draws
  in-betweens in a named studio.

---

## G3 Gap check 3 (m7)

### Sources and dates

All on 2026-12-02 (EST): `tools/search.py G3` (Crossref 10 queries; arXiv 10; OpenAlex 7 of 10; Semantic
Scholar, after a rerun, hits on 4 of 10, nothing on 4 and HTTP 429 on 2); three further queries on
Crossref and arXiv (77 new hits); Consensus, 2 queries (20 and 40 results); arXiv, 24 further queries
bounded to submissions from 1 January 2025 to 2 December 2026, with 3 control queries of the same form
that returned `wu2026ainimation` and `lewis2026invisible`; citation lists of L. Stark 2024 from OpenAlex
(38), Semantic Scholar (22) and OpenCitations (13); citation lists of Pinhanez 2017 from the same three
(5, 4, 5); DOAJ, 13 queries (3 hits, none on the subject; its search requires every term, so this leg is
narrow). I read every title, and the abstracts of the works named below.

### New neighbours (no close hit)

A hit is close if it selects animation techniques for a decision interface through an account of what the
person must do, or reads an LLM or agent interface as animation and draws a design method for decisions
from that reading. None of the new works does either. The seven known close hits are not listed. Four of
them came back in the first searches: `stark2024animation`, `maeda2025anthropomorphism`,
`zhang2026narrative` and `wu2026ainimation`. `kurian2025once` came back only from a query I then wrote
with that paper in mind. `jones2026animating` did not come back from Crossref or arXiv under two further
phrasings; it came back once, from Semantic Scholar, under the F21 query `Silvio animation performance
trope`. `pinhanez2017design` was a snowball seed. The G3 queries therefore miss some work of the kind
they look for, and the verdict below is bounded by that.

| Work | Record | How near it comes (abstract only unless marked) | In registry | Recommend |
|---|---|---|---|---|
| Cavez, V., Zheng, M., Siddiqui, M., Olszewski, A. L., Setlur, S., Agrawala, M., & Subramonyam, H. (2026). Tellimation: Making Narrative Gaps Visible in Children's Storytelling with Just-in-Time Animation. Proposed key `cavez2026tellimation`. | arXiv 2610.07039 (cs.HC, 5 Oct 2026) | **The nearest new work.** It selects among techniques by the receiver's need: "20 parameterized animations grounded in classical animation principles"; the system "selects and parameterizes an animation from the scene's narrative potential and the child's history"; children "resolved 46% of the gaps the system identified with animations, against 13% without". The receiver is a child telling a story from a picture. There is no intermediary that binds anyone, no decision, and no competency account. | none | card (m4, m7): it belongs in the "what is new" table beside May et al., Kurian and Gonzalez |
| Pinhanez, C. (2019). Personality Archetypes, Pantomime, Comics: New Methods to Design Interfaces with Human Traits. *Communications in Computer and Information Science*, 1–19. Proposed key `pinhanez2019personality`. | 10.1007/978-3-030-32965-5_1 | *Title only*: no abstract in Crossref, OpenAlex or Semantic Scholar, and the publisher page redirected to a login. Crossref's conference fields place the chapter at CHIRA 2017 (Funchal, 31 October to 2 November 2017), the conference whose proceedings hold `pinhanez2017design`. It is probably the revised version of that paper, a known close hit [unconfirmed until the text is seen]. | none | browser: read the abstract before the gap sentence is final |
| Thomas, B. H., & Calder, P. (2005). Supporting cartoon animation techniques in direct manipulation graphical user interfaces. *Information and Software Technology*, 47(5), 339–355. | 10.1016/j.infsof.2004.09.003 | *Title only.* The sequel to `thomas2001applying`; direct manipulation, before LLMs. | none | pointer |
| An, P., Zhang, C., Gao, H., Zhou, Z., Xiao, Y., & Zhao, J. (2025). AniBalloons: Animated chat balloons as affective augmentation for social messaging and chatbot interaction. *IJHCS*, 194, 103365. | 10.1016/j.ijhcs.2024.103365 | *Title only.* Animation spent on affect in a chat interface: character craft, not decision craft. | none | skip for G3; a possible F19 pointer |
| Lewis et al. 2026, "Invisible Strings" | arXiv 2607.03289 | Puppetry principles for robot behaviour. | `lewis2026invisible` | none |

Citing works read and set aside: Olteanu et al. 2026 (10.1145/3805689.3812377), Maeda & Buening 2026
(10.1145/3805689.3812282), Zhang et al. 2026 (10.1145/3805689.3806481), Wright et al. 2025
(10.1145/3749893.3749965), Gao 2026 (10.54097/wrjvq238), Sun & Din 2026 (10.33736/ijaca.10474.2026),
Coggins 2025 (10.59490/jhtr.2025.3.7024), Maeda 2025 (10.1609/aies.v7i2.31903; arXiv 2502.16345), Klein et
al. 2025 (arXiv 2502.19190), Toombs et al. 2024 (10.1145/3678884.3687139), Pinhanez 2020
(10.1145/3405755.3406153), Chen et al. 2020 (10.1145/3357236.3395495). They criticise, govern or classify
anthropomorphic AI, or study AI inside animation production. None selects technique and none treats the
user's decision.

### Verdict

I found no work that selects professional animation techniques through the competencies a person needs to
decide through an opaque, binding, adaptive intermediary, in Consensus, arXiv (including submissions from
January 2025 to 2 December 2026), Crossref, OpenAlex (7 of 10 tool queries, and the full citation lists of
L. Stark 2024 and Pinhanez 2017), Semantic Scholar (citation lists; search returned hits on 4 of the 10
tool queries, nothing on 4 and HTTP 429 on 2), OpenCitations and DOAJ, searched on 2 December 2026. Scholar
Gateway failed on every call, and OpenAlex and Semantic Scholar search failed on some queries, so the
paper should keep saying which legs are missing.

### What the search says

- The gap sentence in MODEL.md §2.3 stands as worded.
- Tellimation is a new precedent for one part of the model, selecting an animation by what the receiver
  lacks, and it reports a behavioural gain. The paper should cite it and say what differs: its receiver is
  a child narrating a picture, and nothing binds a counterpart.
- Pinhanez 2019 is the one unread title that could bear on the sentence. The records point to a revised
  version of `pinhanez2017design`, which the paper already discusses (PAPER.md, lines 188 and 219).

---

## Corrections to the brief, the paper's notes and my own facet file

1. **Silvio 2010 is in the *Journal of Linguistic Anthropology*** 20(2), 422–438 (Crossref and OpenAlex),
   not in *Animation: An Interdisciplinary Journal* as the brief has it.
2. **Silvio 2019, p. 52,** the page L. Stark cites, is the last page of Chapter 1, "Animation versus
   Performance" (pp. 18–52 in Crossref). Crossref lists Allison Alexy with the role "editor"; the book has
   a "Series Editor's Preface", so Silvio is the sole author.
3. **Note 10** can be narrowed: the earliest source now traced for the McLaren text is *Cinéma 57*, no. 14
   (January 1957), p. 12, by way of Joubert-Laurencin (2014). It still needs a read against the scan. The
   date "(1968)" in the sentence at PAPER.md line 57 has no source in anything I searched, and that
   sentence words two phrases differently from every version found (see the McLaren section).
4. **`BROWSER_LIST.md` row 43** (`century2022norman`, HTTP 403) has an open route.
5. In `FACETS_3_C.md` I corrected four anchors after the search and marked each change there: the open
   copy of Cheng et al. 2026 (arXiv 2510.01395, not 2505.13995); the journal version of Ibrahim, Hafner and
   Rocher (*Nature*, 2026); Kim et al. 2024, which the registry already holds; and the seventh author of
   Cohn et al. 2024. After the Semantic Scholar rerun I added two anchors to the same line of that file:
   Gnewuch et al. 2018 (title only) and Kulms and Kopp 2019.
