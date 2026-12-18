# S3 triage decisions: run cmr-lib-2026-12

Written 18 Dec 2026 by the S3 triage agent. This file decides which works get new cards, which lab
cards need a deeper read, and which lab cards the run can reuse. It holds no card text and no
manuscript prose.

## How I built this file, and what it cannot tell you

- **Sources.** Every reference field below comes from the gap reports (`gaps/*.md`), the ledger, the
  search notes and search records (`search/`), `BROWSER_LIST.md`, `FACETS.md`, `CITED_WORKS.md`, or
  `registry.tsv`. I took nothing from memory and searched nothing on the web.
- **Method.** Six extraction subagents copied every work named in the 20 gap reports into scratch
  notes, with a `file:line` locator on each field, under the run's guards (nothing from memory, every
  quotation with a locator, unverified items labelled). I read those notes, the two search-notes
  files, the ledger and the registry, and wrote this file by hand. Section 8 lists the checks I ran.
- **Limit.** I read no source work. A reference "as retrieved" is what a gap or search agent
  recorded; it is **not verified against the work**. S4 must check each reference against the fetched
  object before a card is written.
- **Locators.** `[A1:49-51]` means `gaps/A1.md`, lines 49 to 51. `S2A` and `S2B` are the two notes
  files in `search/`. "srch" means the merged records in `search/*.jsonl`.
- **Copies.** `M/` stands for `~/iit-playground/cmr_algorithmacy_local/scratch_mirror/`. I list a
  copy only where I saw the file there. "none seen" means the reading agent kept its text in a
  session scratchpad that the mirror does not hold.
- **Depth.** full_text, partial, abstract or metadata: the deepest read any gap agent reports, with
  the report named.
- **Tier.** FACETS Rule 5: peer-reviewed article, proceedings, preprint, grey, web.
- **Role and load.** Card vocabulary from `README.md`. I mark a work `contrast` when it bears against
  a claim (FACETS Rule 7) or against a gap sentence.
- **Keys.** `firstauthorsurnameYEARfirsttitleword`, volume year for articles. All 70 proposed keys
  are free in `registry.tsv` (check in section 8).

## Counts

| | n |
|---|---|
| Approved for new cards (section 1) | 70 |
| Upgrades of existing lab cards (section 2) | 22 |
| Pointers to reuse as they are (section 3) | 134 keys in 13 facet lists |
| Set aside but logged (section 5) | about 165 named works in 11 groups (counted by hand) |
| Reference conflicts and flags (section 7) | 30 (27 on approved works, 3 on logged works) |

Of the 70 approved, 31 carry the role `contrast` and one more (`gong2026cognitive`) is a contrast on
one outcome. Forty-five are load-bearing and 25 are marked `exists`. Thirty-eight are strain studies
and appear in the table in section 4.

## 1. Approved for new cards (70), ranked

Rank follows load on the surviving gaps (D, D3a, A; B and E unsettled) and on the 5Cs introduction.
Each entry gives: key, role, load, the gap it bears on; the reference as retrieved; tier, depth and
copy; facets and claims; and one line on why it earns a card.

### Ranks 1–20

**1. `grote2026taming`** · anchor, and the main threat to c12 · load-bearing · D (and F, merged)
- Ref: Gudela Grote, Sharon K. Parker and Kevin Crowston, "Taming Artificial Intelligence: A Theory of
  Control-Accountability Alignment among AI Developers and Users", *Academy of Management Review*
  51(2), 278–299, April 2026, DOI 10.5465/amr.2023.0117 [F1:62]. Search records give 2024 (online
  2024-10-30); card needs `registered_year: 2024`.
- Tier: peer-reviewed article. Depth: full_text of the accepted manuscript only (F1, 53 pages);
  passages in D3b. Journal version unread, so page numbers are manuscript pages [F1:400]. Copy:
  `M/d3b/dl/grote/grote.pdf` and `grote.txt`.
- Facets F6, F9, F10; claims c7, c8, c12.
- Why: the gap of record must differ from this paper. It ties accountability, one of the three
  conditions, to worker stress under AI and names levers [D3b:83-86, 148-153].

**2. `li2026from`** · support; could close gap D · load-bearing · D
- Ref: Li, L. Z., Masood, A., & Singer, S. J. (2026). From technostress to team resilience: Artificial
  intelligence, health information technology, and clinician burnout. *SSM - Qualitative Research in
  Health*, 10, 100902. https://doi.org/10.1016/j.ssmqr.2026.100902 [D4b:138-176]. Crossref: CC BY 4.0.
- Tier: peer-reviewed article. Depth: abstract plus the deposited reference list (D4b). **Body
  UNVERIFIED.** Copy: none seen.
- Facets F6, F2, F7; claims c6, c8, c9, c12.
- Why: D4b calls it "the item most likely to move the verdict" [D4b:626-629]. Relational coordination
  is a named finding with interventions; only the words "as its source" keep it outside the gap
  [D4b:70].

**3. `zhang2026when`** · anchor · load-bearing · A
- Ref: Zhang, Yifan; Li, Tianyou; Chen, Chunming (2026). "When AI works, employees worry: the
  vigilance cost of AI delegation in hybrid work." *Frontiers in Psychology*, 17, article 1914119.
  Published 2026-09-24. https://doi.org/10.3389/fpsyg.2026.1914119 [A1:49-51].
- Tier: peer-reviewed article. Depth: full_text (A1, A2). Copy: `M/a1/dl/zhang2026vigilance/full.txt`;
  `M/a2/ft/zhang2026.txt`.
- Facets F1, F2; claims c1, c2, c3.
- Why: the nearest peer-reviewed field study to gap A. It measures felt vigilance over AI and controls
  use frequency, but reports no coefficient for use and has no burnout scale as its main outcome
  [A1:58-68, 85-88].

**4. `fan2026when`** · anchor · load-bearing · A
- Ref: Fan, Guangrui; Liu, Dandan; Pan, Lihu; Zhang, Rui (2026). "When Help Hurts: Verification Load
  and Fatigue with AI Coding Assistants." *Proceedings of the 2026 CHI Conference on Human Factors in
  Computing Systems*, pp. 1–25. Published 2026-04-13. https://doi.org/10.1145/3772318.3791176
  [A1:99-102].
- Tier: proceedings. Depth: full_text through Consensus (A1; 10,199 words). Copy:
  `M/a1/dl/fan2026chi/fulltext_from_consensus.txt`. No publisher copy.
- Facets F1, F2, F4; claims c2, c3, c5.
- Why: a lab experiment that ties a verification-load measure to fatigue and stress scales and runs
  three interaction modes. It is acute and single-session, so it leaves gap A open [A1:108-133].

**5. `pisano2026dual`** · anchor for D3a · load-bearing · D3a, E
- Ref: Pisano, P., Caligaris, M., Pescarollo, M., Rossi, M., & Aureli, A. (2026). A "dual-purpose"
  teammate: working with GenAI. In *Sinergie-SIMA Management Conference Proceedings*, 28–29 May 2026,
  University of Pavia, short papers, from p. 659. ISBN 979-12-243-4261-8. Handle 2318/2163053. No DOI
  found [D3a:124-130]. OpenAIRE lists Rossi before Pescarollo.
- Tier: proceedings (one referee, double-blind, per the preface [D3a:131]). Depth: full_text of the
  short paper, pp. 659–675 (D3a); the reference list unread. Copy: none seen.
- Facets F4, F7; claims c5, c9, c10.
- Why: "the nearest study on the strain side" [D3a:59]. Pairs with GenAI reported smaller rises in
  frustration and stress than people working alone, on ratings with no named instrument
  [D3a:145-158].

**6. `farach2026scaffolding`** · contrast · load-bearing · D3a, E
- Ref: Farach, A., Cambon, A., Tankelevitch, L., Hsueh, C., & Janssen, R. (2026). Scaffolding
  Human–AI Collaboration: A Field Experiment on Behavioral Protocols and Cognitive Reframing.
  arXiv:2604.08678v2, 19 Apr 2026. Affiliation on the title page: Microsoft Corporation
  [D2a:150-153].
- Tier: preprint, named institution. Depth: full_text (D2a, 47-page PDF; sections 3–5 and the survey
  appendix closely). Copy: `M/e2/ax_2604.08678.txt` and `.html`.
- Facets F4, F7; claims c5, c9, c10.
- Why: the only item found that varies a routine among people with the AI tool held constant. The
  routine lowered document quality and moved no experience scale; it has no validated strain scale
  [D2a:162-171; D1:433].

**7. `klonek2026does`** · contrast · load-bearing · D, E
- Ref: Florian Erik Klonek and Sharon Kaye Parker, "Does AI at Work Increase Stress? Text Mining Social
  Media About Human–AI Team Processes and AI Control", *Journal of Organizational Behavior* 47(8),
  1423–1437, DOI 10.1002/job.70000; online 2025-06-23, print October 2026 [F1:88; D_STAKES:696]. The
  reports call it "Klonek & Parker 2025"; card needs `registered_year: 2025`. Open access [D1:439].
- Tier: peer-reviewed article. Depth: partial (abstract and Consensus passages in D1, F1, E3;
  section 6.2 not retrieved [D1:440-441]). Copy: none seen.
- Facets F4, F6, F12; claims c5, c6, c10.
- Why: stress rose where the AI held control, and human–AI team processes went with lower stress.
  E3 says one result "runs against the claim's premise". Tweets, correlational [D1:442-446].

**8. `dellacqua2026cybernetic`** · contrast · load-bearing · D3a, E
- Ref: Dell'Acqua, F., Ayoubi, C., Lifshitz, H., Sadun, R., Mollick, E., Mollick, L., Han, Y.,
  Goldman, J., Nair, H., Taub, S., & Lakhani, K. R. (2026). The Cybernetic Teammate: A Field
  Experiment on Generative AI and Teamwork. *Organization Science*, 37(4), 1217–1242. DOI
  10.1287/orsc.2025.20702 [D2a:200-203]. Earlier versions: NBER 10.3386/w33641; SSRN
  10.2139/ssrn.5207588.
- Tier: peer-reviewed article. Depth: abstract only, in every report. Copy: a secondary summary page
  only, `M/d1data/d3_cybernetic/page.txt`.
- Facets F4, F7; claims c5, c10.
- Why: a 2×2 of AI by solo or pair with self-reported emotions. D2a and D3a call it "the lead most
  worth a hand-check" [D2a:841-844; D3a:640-645]. It is **not** the lab card `dellacqua2026`
  (conflict 2).

**9. `stoiacovici2026trusted`** · support · load-bearing · A
- Ref: Stoiacovici, Carla Aurelia; Tănase, Alina Doina; Marin, Karina Cristina; Ilie, Adrian Cosmin
  (2026). "Trusted but Not Fully Verified: Generative AI Use and Exposure to Errors in Clinical
  Documentation Among Healthcare Professionals." *Healthcare*, 14(21), 3660. Published 2026-10-28.
  https://doi.org/10.3390/healthcare14213660. PMCID PMC13762670 [A2:110-114].
- Tier: peer-reviewed article. Depth: full_text (A2). Copy: `M/a2/ft/PMC13762670.txt` and `.xml`.
- Facets F1, F2; claims c2, c3.
- Why: it collects use hours, the share of outputs verified and MBI emotional exhaustion from the
  same 56 clinicians and never relates them [A2:41-43, 146-147]. Gap A's sentence rests on this.

**10. `firth2026designing`** · support · load-bearing · D
- Ref: Firth, D., Triche, J., & Tama-Sweet, I. (2026). Designing for Tension: Balancing the Pace of
  Trust and the Pace of Innovation in AI-Integrated Higher Education. *Information Systems Education
  Journal*, 24(6), 75–88. https://doi.org/10.62273/MONF8056 [D4b:104-136].
- Tier: peer-reviewed journal, invited article; review status of the piece unknown [D4b]. Depth:
  partial (publisher PDF: abstract, sections 3.2–3.4, Table 1, section 5). Copy: none seen.
- Facets F6; claims c8, c12.
- Why: it reads AI as exposing "low levels of relational coordination" and prescribes "Prioritize
  Relational Coordination", but assigns overload and burnout to another framework and never cites
  Okhuysen or Bechky [D4b:57-64, 115].

**11. `zhou2026efficiency`** · contrast to c12 · load-bearing · D (F core)
- Ref: Zhou, H., & Liu, S. (2026). "The Efficiency-Accountability Tension in High-Accountability
  AI-Augmented Work: A Process Framework of Verification, Decision Density, and Anxiety."
  *International Journal of Human-Computer Interaction*.
  https://doi.org/10.1080/10447318.2026.2688931 [A1:249-251].
- Tier: peer-reviewed article, conceptual. Depth: abstract only (A1, B1, B2, F1). Body blocked
  (tandfonline 403). Copy: none seen.
- Facets F1, F6, G; claims c2, c3, c12.
- Why: it states the accountability-and-verification argument for generative-AI knowledge work
  without data. F1 treats it as the core of the old gap F [F1:106].

**12. `kazienko2026artificial`** · contrast to c12 · load-bearing · D
- Ref: Kazienko, P., Mieleszczenko-Kowszewicz, W., Kocoń, J., Bajcar, B., Sienkiewicz, J., Hołyst, J.,
  Mayr, P., Frommholz, I., & Cambria, E. (2026, May). "Artificial Intelligence Overload: A Multilevel
  Taxonomy and the Path Forward." *IEEE Intelligent Systems*, 41(3), 5–12. DOI
  10.1109/mis.2026.3666685 [C1:342-344].
- Tier: peer-reviewed article (magazine). Depth: partial (Consensus passages; C1, D2b, E3). Copy:
  none seen.
- Facets F2, F6, G; claims c6, c12.
- Why: the ledger concedes that it makes the coordination diagnosis without the theory:
  "coordination burdens" sit among its seven AI overload types.

**13. `guo2026governance`** · contrast to c12 · load-bearing · D
- Ref: Guo, X. (2026). *The Governance of Human Capacity in the AI Age, Vol. 1: The Burnout of
  Possibility — Capability-Bandwidth Mismatch in the Early AI Era.* Zenodo. DOI
  10.5281/zenodo.19563035. Author listed as independent researcher. CC BY-NC-ND 4.0 [B1:173-176].
  Vol. 2 (the volume with the levers) was read in full by D2b; its reference line is in D2b.
- Tier: preprint, self-published, **no named institution**. Depth: full_text of both volumes (B1,
  D2b). Copy: `M/b1/dl/guo2026/paper.pdf`; `M/d2b/dl_guo1/guo_v1.pdf` (Vol. 1);
  `M/d2b/dl_guo/guo_v2.pdf` (Vol. 2).
- Facets F6, G; claims c8, c12.
- Why: the ledger's D2b concession rests on it: a neighbouring coordination-cost theory that yields
  role separation, handoffs and sign-off. **Rule 5 would hold it as a lead.** I approve it as a
  contrast card for the gap statement only; the lead may overrule. One card for both volumes, or two,
  is S4's call.

**14. `ranganathan2026ai`** · anchor · load-bearing · Common ground; D
- Ref: Ranganathan, A., & Ye, X. M. (2026, February 9). AI Doesn't Reduce Work—It Intensifies It.
  *Harvard Business Review* (digital article).
  https://hbr.org/2026/02/ai-doesnt-reduce-work-it-intensifies-it [D1:69-71]. Cited in SOURCE
  (CITED_WORKS, "new").
- Tier: grey. Depth: full_text in a licensed reprint at physicianleaders.org, not the publisher's
  version (D1, D2b) [D1:73-76]. Copy: `M/d1data/aapl_ranganathan/page.txt`; `M/d2b/dl_ry/page.txt`.
- Facets F2, F8; claims c1, c9, c11.
- Why: D1 calls it the "strongest single item" among management-venue prescriptions: an "AI
  practice" of norms and routines against overload, prescribed and not tested [D1:67, 77-79].

**15. `choi2026burnout`** · contrast to c11 · load-bearing · Contribution
- Ref: Choi, Y., Kenin, D., & Jamison, J. (2026, December 1). The Burnout Tax on AI Productivity Gains.
  *California Management Review Insights*.
  https://cmr.berkeley.edu/2026/12/the-burnout-tax-on-ai-productivity-gains/ [D1:117-119].
- Tier: grey (the target journal's online outlet, not a journal article). Depth: full_text of the
  page (D1, D_STAKES, E2). Copy: `M/c2/dl/cmr_burnout_tax.txt`; `M/e2/cmr_burnout.html`. **Every
  quotation is unchecked** until a hand-read (BROWSER_LIST Tier 3).
- Facets F8, F2; claims c9, c11.
- Why: the target venue's own statement that AI adoption taxes workers with burnout, with roles and
  routines prescribed. It has no data of its own [D1:123-126, 143].

**16. `ho2026principal`** · contrast · load-bearing · Contribution
- Ref: Ho, T.-H., & Yeung, C. (2026, August 20). "Principal Workers: Orchestrating AI Agents Improves
  Productivity." *California Management Review*. DOI 10.1177/00081256261470827 [C1:443-444].
- Tier: peer-reviewed article (target journal). Depth: abstract. **Full text UNVERIFIED** [C2:557].
  Copy: none.
- Facets F8, F11; claims c7, c11.
- Why: CMR already printed the "worker as manager of agents" advice. C1 says the abstract does "not
  count worker strain"; no agent read the body, so that absence is not evidence.

**17. `grisold2025guardrails`** · support · load-bearing · D
- Ref: Grisold, T., Berente, N., & Seidel, S. (2025). Guardrails for Human-AI Ecologies: Norm-Based
  Coordination and Design for Predictability. *MIS Quarterly*, 49(4), 1239–1266. DOI
  10.25300/misq/2025/18058 [D2b:193-220].
- Tier: peer-reviewed article. Depth: abstract, plus the Crossref reference deposit (D2b, D3b). Copy:
  none.
- Facets F6; claims c8, c12.
- Why: coordination theory already yields AI levers, aimed at predictability and not at strain
  (ledger, D2b). The gap sentence needs this boundary.

**18. `jackson2026division`** · support; unread and close · load-bearing · D
- Ref: Jackson, M., Cook, B., & Roeser, K. (2026). The Division of Labor Under Strain: Increasing Task
  Burdens, Insufficient Coordination Capacity, and the Possible Impacts of Artificial Intelligence.
  *Annual Review of Sociology*, 52(1), 281–299. https://doi.org/10.1146/annurev-soc-031524-110734
  [D3b:155-185].
- Tier: peer-reviewed article (review journal). Depth: abstract plus the deposited reference list.
  **Body unread** (annualreviews.org 403). Copy: none (`M/d3b/dl/jackson/ar.pdf` is a 5 KB stub).
- Facets F6; claims c6, c8, c12.
- Why: by its title it joins coordination capacity, strain and AI. The ledger lists it as "unread
  and close".

**19. `sanmark2026evaluation`** · support · load-bearing · A
- Ref: Sanmark, Enni; Vartiainen, Ville; Sanmark, Johan; Wettin, Katarina; Saari, Lukas; Entezarjou,
  Artin (2026). "Evaluation of an AI Medical Scribe After 236,153 Notes Generated Across Care Levels
  in a European Health System: Mixed Methods Retrospective Observational Study." *JMIR Medical
  Informatics*, 14, e90052. https://doi.org/10.2196/90052. PMCID PMC13354122 [A2:65-69].
- Tier: peer-reviewed article. Depth: full_text (A2). Copy: `M/a2/ft/sanmark2026.txt`;
  `M/a2/ft/PMC13354122.xml`.
- Facets F1, F2, F13; claims c2, c3.
- Why: A_STAKES calls it "the one field result in the gap's direction": less logged editing time went
  with less administrative stress, on one recalled item [A2:94-96; A_STAKES:217].

**20. `hinds2026work`** · data · load-bearing · A
- Ref: Hinds, Rebecca; Hoffman, Mark; Baladi, Stephanie; Cao, Hancheng; Lee, Yong Suk; Leonardi,
  Paul; Ranganathan, Aruna; Rhymer, Jen; Rogelberg, Steven; Sutton, Bob (2026). *The Work AI Index
  2026: Global. Botsitting, botshitting, and the hidden human labor of AI at work.* Glean Work AI
  Institute. https://www.glean.com/work-ai-institute/reports/work-ai-index [A1:193-197]. No date on
  the page.
- Tier: grey (vendor report with academic co-authors). Depth: partial (web page text; A1, A_STAKES);
  the PDF unread. Copy: `M/a1/dl/glean2026index/page.txt`. The page changed between two fetches on
  18 Dec [A_STAKES:347].
- Facets F1, F2; claims c2, c3.
- Why: the only survey found that reports supervising hours, an adjustment for use intensity and a
  strain item together. It cuts both ways: "Supervising outputs" carries the lowest exhaustion
  multiplier, 1.1× [A1:206-229].

### Ranks 21–45

**21. `leon2026governing`** · support · load-bearing · D3a, D
- Ref: León, M. (2026-08-16). Governing generative AI in organizations: a design theory and
  quasi-experimental field study of sociotechnical guardrails. *The Journal of Supercomputing*,
  82(12). DOI 10.1007/s11227-026-08760-7 [D2a:102-104]. Crossref spells the author "Leon, Maikel".
- Tier: peer-reviewed article (computing journal). Depth: partial (abstract and ten Consensus
  passages; D1, D2a). Copy: none seen.
- Facets F6, F7, F10; claims c8, c9.
- Why: a stepped-wedge test of approval and escalation rules across 20 teams. The rules cost 12% in
  task time and, at first, satisfaction. No strain scale in the passages read; "A strain scale
  reported outside those passages would change the tables" [D2a:872-873].

**22. `liu2026first`** · support · load-bearing · A, E
- Ref: Xufei Liu, Hummy Song, and Christian Terwiesch, "The First Draft Problem: Productivity, Quality,
  and Physiological Strain in LLM-Assisted Writing", SSRN Electronic Journal, 2026, DOI
  10.2139/ssrn.7309400 [E3:127].
- Tier: preprint. The files record no institution; confirm one at fetch (Rule 5). Depth: abstract
  (E3). Copy: none.
- Facets F1, F2; claims c2, c3.
- Why: "the reviewing role is manipulated and strain is the named outcome" [E3:133]. The two strain
  measures disagree: self-reported workload falls and physiological fatigue rises [E3:131-133].

**23. `han2027cognitive`** · support if it measures checking; **UNVERIFIED** · load-bearing · A
- Ref: Han, Ruixia, "Cognitive friction in AI use and emotional exhaustion: The mediating role of
  cognitive exploitation and the moderating role of fear of missing out", *Computers in Human
  Behavior* 186, 109154 (issue dated 2027-01), https://doi.org/10.1016/j.chb.2026.109154
  [A3:551-555].
- Tier: peer-reviewed article. Depth: metadata (title and record). Copy: none.
- Facets F2; claims c2.
- Why: "'Cognitive friction' may include checking; I could not see how it is measured" [A3:551-555].
  A3 names it as able to close gap A. Card only after a hand-read.

**24. `yang2026fatigued`** · support; **UNVERIFIED** · load-bearing · A
- Ref: Yang, Zeng, Xing & Hu (2026), "Fatigued by uncertainties: Exploring the cognitive and
  emotional costs of generative AI usage", *International Journal of Information Management* 87,
  103010, https://doi.org/10.1016/j.ijinfomgt.2025.103010 [A3:556-560]. The files give no given
  names.
- Tier: peer-reviewed article. Depth: metadata. A secondary site describes prompt and response
  uncertainty leading to fatigue; A3 did not check it against the paper. Copy: none.
- Facets F2; claims c2.
- Why: A3 names it as able to close gap A. Card only after a hand-read.

**25. `wang2026workplace`** · contrast · load-bearing · A
- Ref: Wang, Kaiyue; Li, Yongxin. "Workplace AI Usage, Intrinsic Motivation, and Job Burnout: Evidence
  from a Longitudinal Study." *Behavioral Sciences* 16(9), 1587, 2026-09-07.
  https://doi.org/10.3390/bs16091587. PMC13603196 [A3:134-136].
- Tier: peer-reviewed article. Depth: full_text (A3). Copy: none seen.
- Facets F2, F12; claims c1, c2.
- Why: "Use amount predicts strain by itself" on the MBI-GS across two waves. It has no checking
  measure, "so it cannot refute the premise" [A_STAKES:211].

**26. `savolainen2026social`** · contrast · load-bearing · A
- Ref: Savolainen, Iina; Osma, Teijo, and 3 others (2026). "Social comparison contributes to work
  exhaustion in the context of workplace AI use: A three-wave follow-up study of Finnish workers."
  *SSM - Population Health*. https://doi.org/10.1016/j.ssmph.2026.101945 [A2:403-405].
- Tier: peer-reviewed article. Depth: abstract. Copy: the abstract, in
  `~/iit-playground/cmr_algorithmacy_local/s2a_parsed/consensus_records.json`.
- Facets F2, F12; claims c1, c2, c6.
- Why: a rival account. Frequent AI use showed no main association with exhaustion; the association
  appears among workers high in social comparison. The two search notes disagree on this (conflict 1).

**27. `liu2024artificial`** · contrast · load-bearing · A
- Ref: Liu, Hui; Ding, Ning, and 9 others (2024). "Artificial Intelligence and Radiologist Burnout."
  *JAMA Network Open*. https://doi.org/10.1001/jamanetworkopen.2024.48714 [A2:400-401].
- Tier: peer-reviewed article. Depth: abstract (A2, A_STAKES). Copy: none.
- Facets F2, F12, F13; claims c1, c2.
- Why: frequency of AI use shows a dose-response association with burnout among 6,726 radiologists
  [A_STAKES:74]. Use amount alone, no checking measure.

**28. `coker2026generative`** · contrast · load-bearing · A
- Ref: Coker, Michael C.; Shin, Inyoung; Riforgiate, Sarah E.; Godager, Emily A. (2026). "Generative
  Artificial Intelligence Use Related to Worker Wellbeing: An Exploration of GenAI Use Frequency,
  GenAI Use Functions, and Burnout Dimensions Across Workers." *Behavioral Sciences*, 16(11), 2180.
  https://doi.org/10.3390/bs16112180 [A2:386-389].
- Tier: peer-reviewed article. Depth: full_text (A2). Copy: `M/a2/ft/PMC13800057.txt` and `.xml`.
- Facets F2, F12; claims c1, c2.
- Why: GenAI use frequency against an 11-item MBI. The use functions were coded from open answers
  and "checking is not among them" [A2:391-392]. An extractor noted that the quoted b = −0.061,
  SE = 0.038 and "p < 0.05" do not agree; check at source.

**29. `afshar2025pragmatic`** · contrast · load-bearing · A, D3a
- Ref: Afshar, M., Ryan Baumann, M., Resnik, F., Hintzke, J., Gravel Sullivan, A., Wills, G., and 16
  others (2025-11-26). A Pragmatic Randomized Controlled Trial of Ambient Artificial Intelligence to
  Improve Health Practitioner Well-Being. *NEJM AI*, 2(12). DOI 10.1056/aioa2500945. NCT06517082
  [D2a:301-304].
- Tier: peer-reviewed article. Depth: abstract. Copy: none.
- Facets F2, F7, F13; claims c1, c2.
- Why: A_STAKES rates it "High" against the premise (section 3, item 1): clinicians must review the
  scribe's notes, yet work exhaustion fell. D2a: "each arm differs in the tool, and nothing among
  people is assigned" [D2a:322-323].

**30. `olson2025use`** · contrast · load-bearing · A
- Ref: Olson, K. D., Meeker, D., and 9 others (2025). *JAMA Network Open*.
  10.1001/jamanetworkopen.2025.34976 [A_STAKES:360]. The reports give no title; the search record
  gives "Use of Ambient AI Scribes to Reduce Administrative Burden and Professional Burnout".
- Tier: peer-reviewed article. Depth: abstract. Copy: none.
- Facets F2, F13; claims c1, c2.
- Why: A_STAKES files it against the premise with the scribe trials: review-required AI went with
  lower burnout. The reports do not state its design.

**31. `lukac2025ambient`** · contrast · load-bearing · A, D3a
- Ref: Lukac, P. J., Turner, W., Vangala, S., Chin, A. T., Khalili, J., Shih, Y.-C. T., Sarkisian, C.,
  Cheng, E. M., & Mafi, J. N. (2025-11-26). Ambient AI Scribes in Clinical Practice: A Randomized
  Trial. *NEJM AI*, 2(12). DOI 10.1056/aioa2501000. NCT06792890 [D2a:308-310].
- Tier: peer-reviewed article. Depth: abstract; the reports hold no outcome values. Copy: none.
- Facets F2, F7, F13; claims c1, c2.
- Why: a three-arm trial with Mini-Z 2.0, physician task load and PFI work exhaustion as secondary
  end points [D2a:312-314].

**32. `kemp2026how`** · contrast; data · load-bearing · A
- Ref: Kemp, A. (2026, November 16). How AI Is Changing the Way Employees Spend Time at Work. Gallup.
  https://www.gallup.com/workplace/716585/ai-changing-employees-spend-time-work.aspx
  [A_STAKES:343; A2:551].
- Tier: grey (pollster, probability panel). Depth: full_text of the page, body and methods
  (A_STAKES); A2 saw it only at second hand. Copy: none seen.
- Facets F2, F12; claims c1, c2.
- Why: A_STAKES lists it against the premise (section 3, item 2). It has direction-of-change items,
  "AI" broadly, and no strain scale [A_STAKES:209].

**33. `lu2026syncing`** · support · exists · D
- Ref: Lu Li and Bei Yan, "Syncing Minds and Machines: Hybrid Cognitive Alignment as an Emergent
  Coordination Mechanism in Human–AI Collaboration", *Academy of Management Review*, 2026-03-18, DOI
  10.5465/amr.2024.0546 [F1:388]. D2b prints "Lu, L., & Yan, B." [D2b:601-604]; the key assumes the
  family name is Li (conflict 4).
- Tier: peer-reviewed article. Depth: abstract (F1); record only (D2b). Copy: none.
- Facets F4, F6; claims c8, c10, c12.
- Why: a coordination mechanism for human–AI work in AMR that cites Okhuysen and Bechky. D2b: "A new
  coordination mechanism; no strain."

**34. `srivastava2025organizational`** · support · exists · D
- Ref: Srivastava, A., Ayyalasomayajula, S., Bao, C., Ayabakan, S., & Delen, D. (2025). An
  Organizational Routines Theory of Employee Well-Being: Explaining the Love-Hate Relationship Between
  Electronic Health Records and Clinicians. *Journal of the Association for Information Systems*,
  26(3), 589–632. https://doi.org/10.17705/1jais.00940 [D3b:230-250].
- Tier: peer-reviewed article. Depth: partial (four Consensus passages; D3b). Copy: none.
- Facets F6, F13; claims c8, c12.
- Why: D3b files it as a nearest-neighbour theory: routines, a coordination mechanism, explain
  clinician well-being under another technology. The gap sentence must say how AI differs.

**35. `baygi2026generative`** · support · exists · D, E
- Ref: Baygi, R. M., & Huysman, M. (2025). Generative AI and the social fabric of organizations.
  *Strategic Organization*, 24(2), 374–387. https://doi.org/10.1177/14761270251385456 (online
  2025-11-09) [D3b:187-207]. The files do not give the issue year; if it is 2026 the key becomes
  `baygi2026generative`.
- Tier: peer-reviewed article (essay). Depth: partial (six Consensus passages; D3b, E3). Copy: none.
- Facets F4, F6; claims c5, c10.
- Why: D3b files it as a relational neighbour theory and E3 as a mode construct.

**36. `woolley2026generative`** · support · exists · D, E
- Ref: Woolley, A. W. (2025). Generative AI and collaboration: opportunities for cultivating
  collective intelligence. *Journal of Organization Design*, 15(1), 45–50. DOI
  10.1007/s41469-025-00199-z [D2b:222-237].
- Tier: peer-reviewed article (short essay). Depth: partial (Consensus passages; D2b, E1, E3). Copy:
  none.
- Facets F4, F6; claims c5, c10.
- Why: it sets AI as "an individual production technology" against AI as "a coordination technology"
  (E1). That is c10's distinction, without strain.

**37. `karunakaran2026experimentalist`** · support · exists · D
- Ref: Karunakaran, A., Kellogg, K. C., & Wiesenfeld, B. M. (2026). Experimentalist Intensification
  Governance: Managing Worker Negative Consequences Associated with Generative AI Experimentalist
  Work. SSRN. DOI 10.2139/ssrn.7088100 [D1:459-461].
- Tier: preprint; an MIT Sloan press release of 9 Sep 2026 names the institution. Depth: abstract and
  the press release (D1); an unretrieved lead in D2a. Copy: none.
- Facets F6, F7; claims c8, c9.
- Why: D1 calls it the nearest observational evidence on shared artifacts, roles and rules: a
  comparative field study of two organizations, with no strain scale [D1:466].

**38. `gera2026when`** · contrast · load-bearing · D
- Ref: Mudit Gera, "When AI value creation becomes value erosion: work reconfiguration and the risk of
  employee fatigue", *International Journal of Organizational Analysis*, 2026, DOI
  10.1108/ijoa-06-2026-7275. Crossref: pp. 1–15, issued 2026-12-01 [F1:141].
- Tier: peer-reviewed article, conceptual. Depth: abstract; full text blocked [F1:142]. Copy: none.
- Facets F2, F6, G; claims c6, c12.
- Why: D_STAKES files it against the coordination diagnosis, with coordination as a demand
  [D_STAKES:695]. F1 treats it as a prior statement of the old gap F.

**39. `adami2026cognitive`** · contrast · exists · D
- Ref: Adami, G., Mülder, L. M., and 3 others (2026). Cognitive demands of flexible work and role
  stressors: Daily and weekly links with strain and positive adaptation. *Journal of Occupational and
  Organizational Psychology*. DOI 10.1111/joop.70174 [D_STAKES:307-311].
- Tier: peer-reviewed article. Depth: abstract. Copy: none.
- Facets F6, F12; claims c6, c8.
- Why: D_STAKES files it against the coordination diagnosis (section 3.1): coordinating is itself a
  cognitive demand. Two diary studies; "not about AI" [D_STAKES:309].

**40. `hall2006relationships`** · contrast · load-bearing · D
- Ref: Hall, A. T., Royle, M. T., and 4 others (2006). Relationships between felt accountability as a
  stressor and strain reactions. *Journal of Occupational Health Psychology*. DOI
  10.1037/1076-8998.11.1.87 [D_STAKES:345-347, 698].
- Tier: peer-reviewed article. Depth: abstract. Copy: none.
- Facets F6, F12; claims c6, c8.
- Why: accountability is one of the three integrating conditions, and here it is a stressor, with
  autonomy as the moderator. Grote et al. make the same point (manuscript p. 9) [D3b:141-142].

**41. `gittell2020impact`** · support · exists · D
- Ref: Gittell, J. H., Logan, C. K., and 5 others (2018). Impact of relational coordination on staff
  and patient outcomes in outpatient surgical clinics. *Health Care Management Review*. DOI
  10.1097/hmr.0000000000000192 [D_STAKES:139-142, 686].
- Tier: peer-reviewed article. Depth: abstract (D_STAKES); record only (D2b). Copy: none.
- Facets F6; claims c8.
- Why: it ties relational coordination to burnout before AI: the base rate for the coordination
  diagnosis. Cross-sectional, 11 clinics [D_STAKES:140].

**42. `yuan2025effects`** · contrast to the D3a sentence · load-bearing · D3a
- Ref: Yuan, X., Zhang, X., He, J., & Sun, L. (2025). Effects of Dual-Operator Modes on Team Situation
  Awareness: A Non-Dyadic HMI Perspective in Intelligent Coal Mines. *Applied Sciences*, 15(24),
  13222. DOI 10.3390/app152413222 [D3a:235-237].
- Tier: peer-reviewed article. Depth: partial (abstract and keyword passages of the HTML page; D3a).
  Copy: none seen.
- Facets F3, F4, F9; claims c4, c5.
- Why: a controlled experiment that varies how two operators share a task, a Supervised mode among
  them, with the interfaces held the same and NASA-TLX as outcome [D3a:241-249]. Not generative AI.
  A reader could cite it against D3a if a workload index counts as strain.

**43. `kozuka2026when`** · support · exists · D3a, A
- Ref: Kozuka, K. (2026-07). When AI Supervises and is Supervised: The Algorithmic Sandwich Model of
  Work. *Academy of Management Proceedings*. DOI 10.5465/amproc.2026.17571abstract [D1:488-489].
- Tier: proceedings (abstract). Depth: abstract (A1, D1, E1, E3, F1); title only in A3 and D3a.
  Crossref holds titles only for these proceedings [D3a:473]. Copy: none.
- Facets F4, F7, F11; claims c3, c5, c7.
- Why: fsQCA on a simulated work experiment with 40 participants, on "the configuration design of
  evaluation and verification responsibility", with well-being as an outcome [D1:489-493]. D3a lists
  it among unread titles that "could describe a filling study".

**44. `mukhopadhyay2026exploring`** · support · load-bearing · E, D3a
- Ref: Mukhopadhyay, Salubre, Javed, Mehrotra and Akash, "Exploring The Impact of Proactive
  Generative AI Agent Roles In Time-Sensitive Collaborative Problem-Solving Tasks", *Proceedings of
  the 2026 CHI Conference on Human Factors in Computing Systems*, pp. 1–25, 2026-04-13, DOI
  10.1145/3772318.3791592 [E1:63; E3:49].
- Tier: proceedings. Depth: partial (abstract and 12 Consensus passages; E3). Copy: none.
- Facets F1, F4; claims c3, c5, c10.
- Why: the same groups worked with a peer agent whose contributions "had to be read, checked, and
  often queried" and with a facilitator agent; NASA-TLX was 47.5 against 30.4 (ledger, E3). It has no
  solitary arm.

**45. `marupudi2026hidden`** · contrast · exists · D3a, E
- Ref: Marupudi, V., Zheng, Z., Zahedi, Z., Akash, K., & Mehrotra, S. (2026). Hidden Cost of
  Re-Engagement: Workload in Dynamic Multi-Operator Supervision of Autonomous Systems. *Proceedings
  of the Human Factors and Ergonomics Society Annual Meeting*, 70(1), 1866–1871. DOI
  10.1177/10711813261475191 [D_STAKES:328-331, 694].
- Tier: proceedings. Depth: abstract. Copy: none.
- Facets F3, F4, F9; claims c4, c10.
- Why: "Shared supervision raised reported effort" [E2:125]. Autonomous systems, not generative AI.

### Ranks 46–70

**46. `mese2026comparing`** · contrast · exists · D3a, E
- Ref: Meşe, S., Pan, Y., Meşe, C., & Sirganci, G. (2026). Comparing individual and peer-supported
  ChatGPT use in nursing case analysis: Effects on nursing diagnostic skills and cognitive load in a
  randomized controlled trial. *Nurse Education in Practice*, 96, 104949. DOI
  10.1016/j.nepr.2026.104949 [D3a:300-303].
- Tier: peer-reviewed article. Depth: abstract (D3a, E2). Copy: none.
- Facets F4, F7; claims c5, c10.
- Why: a randomized trial with ChatGPT held constant in two arms. Cognitive load did not differ
  between individual and peer-supported use [D3a:305-309]. Nursing students.

**47. `krzywdzinski2026how`** · method · exists · D3a
- Ref: Krzywdzinski, M., Wotschack, P., Gonnermann-Müller, J., & Gronau, N. (2025). How team
  organization influences the ability to solve automation failures: an experimental study on
  human–AI decision-making in teams. *AI & Society*, 41(4), 3605–3620. DOI
  10.1007/s00146-025-02761-5 [D3a:315-318]. The files do not give the issue year.
- Tier: peer-reviewed article. Depth: partial (abstract and a keyword scan of the Springer page;
  sample size not found). Copy: none seen.
- Facets F4, F6, F7; claims c8, c9.
- Why: hierarchical against self-managed teams with the same AI assistance system, by random
  assignment. No strain measure [D3a:325-331]. It shows the mechanism half of D3a can be run.

**48. `trimboli2026structured`** · support · exists · D3a
- Ref: Trimboli, H. (2025-12-17). Structured Dialogue as a Change Readiness Intervention for AI
  Adoption: Sensemaking and Employee Well-being in a Global Organization. *Journal of Change
  Management*. DOI 10.1080/14697017.2025.2603191 [D1:405-407].
- Tier: peer-reviewed article. Depth: abstract (D1, D2a). Copy: none.
- Facets F7; claims c9.
- Why: D1 calls it "the closest match to the tests clause": a team routine with a validated
  well-being survey. It has 20 employees, no comparison group and a null change [D1:409-413].

**49. `fang2026artificial`** · support · load-bearing · A, D3a
- Ref: Fang, Zicheng; Han, Liangliang; Ma, Te. "Artificial intelligence-driven work systems and
  employee burnout: a systematic review of mechanisms, moderators, and a dynamic meta-system
  framework." *Frontiers in Psychology*, 17, 1922281. Published 2026-10-02.
  https://doi.org/10.3389/fpsyg.2026.1922281 [A2:177-180].
- Tier: peer-reviewed article (review). Depth: full_text (A2, D1, D2a). Copy: `M/a2/ft/fang2026.txt`.
- Facets F2, F7, G; claims c1, c6, c9, c12.
- Why: a review of 43 studies: assistive AI goes with lower burnout, monitoring and control with
  higher (ledger). A2 found no included study whose predictor measures checking of AI output
  [A2:183-185].

**50. `gong2026cognitive`** · support, and contrast on burnout · load-bearing · A
- Ref: Gong, Eun Jeong; Bang, Chang Seok; Lee, Jae Jun. "Cognitive Workload and Mental Burden in
  Health Care Professionals Interacting With AI: Systematic Review and Meta-Analysis." *Journal of
  Medical Internet Research*, 28, e93618. Published 2026-08-04. https://doi.org/10.2196/93618. PMCID
  PMC13437520 [A2:165-168].
- Tier: peer-reviewed article (meta-analysis). Depth: full_text (A2, D2a). Copy:
  `M/a2/ft/gong2026.txt`.
- Facets F2, F13, G; claims c2, c12.
- Why: it states gap A's absence: "none of the 21 studies directly measured the subtler costs of
  working with AI. These unmeasured costs include the effort required to verify its output"
  [A2:171-173]. A_STAKES uses its pooled burnout result against the premise [A_STAKES:208].

**51. `klimaschewski2026artificial`** · support · exists · D3a
- Ref: Klimaschewski, L. K., Harth, V., Klußmann, A., & Mache, S. (2026-11-25). Artificial intelligence
  and the changing work of healthcare professionals: a scoping review of work- and health-related
  outcomes. *Frontiers in Artificial Intelligence*, 9. DOI 10.3389/frai.2026.1998157. PMCID
  PMC13849051 [D2a:422-425].
- Tier: peer-reviewed article (scoping review, 27 reports). Depth: full_text (D2a). Copy: none seen.
- Facets F2, F7; claims c9, c12.
- Why: it asks, in separate paragraphs, for controlled designs and for team-based studies of
  coordination (D2a). A published statement that D3a's study is missing.

**52. `wankhede2026systematic`** · support · exists · D3a
- Ref: Wankhede, V., & Khandelwal, K. (2026-07-26). A systematic review of AI induced technostress and
  human resource development interventions. *Discover Artificial Intelligence*. DOI
  10.1007/s44163-026-01855-3 [D1:504-506].
- Tier: peer-reviewed article (review). Depth: full_text (D1). Copy:
  `M/d1data/wankhede2026/page.txt`.
- Facets F2, F7; claims c6, c9.
- Why: a review of interventions that asks for empirical studies of whether they work (D1). It
  supports c9.

**53. `feng2026from`** · support · exists · A
- Ref: Feng, Zixuan; Afroz, Sadia; Sarma, Anita. "From Gains to Strains: Modeling Developer Burnout
  with GenAI Adoption." *Proceedings of the IEEE/ACM 48th International Conference on Software
  Engineering*, pp. 125–136, 2026-04-12. https://doi.org/10.1145/3786581.3786934 [A3:107-110].
  A2 listed it as an arXiv preprint (2510.07435); A3 settled the venue from Crossref.
- Tier: proceedings. Depth: partial (Consensus passages; A1, A3). Copy: none.
- Facets F2; claims c1, c6.
- Why: adoption raises burnout through job demands among 442 developers. Checking is "Discussed, not
  measured" [A1:240].

**54. `warm2008vigilance`** · anchor for c4 · load-bearing · B (unsettled); Common ground
- Ref: Warm, Parasuraman and Matthews 2008, "Vigilance Requires Hard Mental Work and Is Stressful",
  *Human Factors*, 10.1518/001872008x312152 [S2A:379-382]. The search record gives Joel S. Warm,
  Raja Parasuraman, and Gerald Matthews. No volume or pages in the files. No gap report names it.
- Tier: peer-reviewed article (review). Depth: abstract (S2A quotes it). Copy: none.
- Facets F3; claims c4.
- Why: S2A's anchor for c4: "the workload of vigilance is high" and vigilance tasks "reduce task
  engagement and increase distress" (abstract, via S2A).

**55. `endsley2023ironies`** · contrast to c12 on the human factors side · load-bearing · B
- Ref: Endsley 2023, "Ironies of artificial intelligence", *Ergonomics*,
  10.1080/00140139.2023.2243404 [S2A:742-745]. The search record gives Mica Robertson Endsley. No
  volume or pages in the files. No gap report names it.
- Tier: peer-reviewed article. Depth: metadata (title only). Copy: none.
- Facets F3, F9, G; claims c4, c12.
- Why: by its title a human factors author carries Bainbridge to AI. S2A: "S3 should read it with
  Simkute." Unread, so its bearing on gap B is unknown.

**56. `pak2026genai`** · contrast · load-bearing · B
- Ref: Pak, R., Rovira, E. M., & McLaughlin, A. C. (2026). GenAI as complete cognitive automation for
  untrained users at population scale: implications for human factors and ergonomics. *Ergonomics*.
  https://doi.org/10.1080/00140139.2026.2686284 (commentary) [B2:335-337].
- Tier: peer-reviewed journal, commentary; review status not stated. Depth: abstract (B2, B3). Copy:
  none.
- Facets F3, F9; claims c4.
- Why: it argues that classical automation findings may not transfer to generative AI and sets
  research questions, not remedies [B2:339-341]. B2 and B3 describe its third contrast point
  differently; read the body.

**57. `graf2025more`** · contrast · load-bearing · B; Common ground
- Ref: Graf, Müller and 2 others 2025, "More or less? Effects of different levels of automation of a
  software agent on information overload, workload, and stress perceptions", *Computers in Human
  Behavior Reports*, 10.1016/j.chbr.2025.100727 [S2A:427-433]. The search record gives Benedikt Graf,
  Rebecca Müller, and 2 others. No gap report names it.
- Tier: peer-reviewed article. Depth: abstract (S2A). Copy: none.
- Facets F3, F12; claims c4, c6.
- Why: S2A's contrast for c4 in office work: stress and technostrain "decreased with higher
  automation of software agents" (abstract, via S2A). S2A adds that four F3 hits find the automated
  condition no worse than the manual one on self-reported strain.

**58. `shemtob2026human`** · contrast · exists · B
- Ref: Shemtob, L., Sarkar, A., & Asanati, K. (2026). Human–AI interaction is the new frontier of
  occupational health. *Occupational Medicine*, 76(2), 81–83. https://doi.org/10.1093/occmed/kqaf123.
  Online 6 January 2026; print 1 March 2026 [B2:158-161].
- Tier: peer-reviewed journal, editorial; external review not verified [B2:162]. Depth: metadata
  plus secondary quotations; **full text not read** (OUP 403). Copy: secondary pages only,
  `M/b2/dl/shemtob_*`.
- Facets F2, F3, F9; claims c4, c9.
- Why: the ledger records that it cites Bainbridge and wants oversight "built into roles". That
  wording comes from secondary reports (conflict 20).

**59. `ajitha2026invisible`** · contrast · load-bearing · B
- Ref: Ajitha, V. A., Dinarajan C, A., George, A., Rajasekar, F. V., Panackal, M. B., Babu, J., & Jose,
  J. (2026). The invisible psychological burden of AI-assisted work: cognitive vigilance,
  responsibility, and digital fatigue. *Frontiers in Human Dynamics*, Volume 8, published 11 December
  2026 (Perspective article). https://doi.org/10.3389/fhumd.2026.2056109 [B2:114-119].
- Tier: peer-reviewed article (perspective). Depth: partial (B2 read the openings of sections 2–5,
  most of section 7, Table 1). Copy: `M/b2/dl/ajitha2026/page.txt`.
- Facets F1, F3, F9; claims c3, c4, c9.
- Why: the ledger says gap B's "journal clause falls" on it: verification is "a valid part of the
  work", and managers should count it in workload and alternate review with other duties.

**60. `kolbjornsrud2024designing`** · support · exists · Contribution
- Ref: Kolbjørnsrud, V. (2023). Designing the Intelligent Organization: Six Principles for Human-AI
  Collaboration. *California Management Review*, 66(2), 44–64. DOI 10.1177/00081256231211020
  [D_STAKES:582, 643]. Online 2023-11-30; the CMR page dates the issue February 2024 [S2B:392, 445].
  The key takes the issue year; card needs `registered_year: 2023`.
- Tier: peer-reviewed article (target journal). Depth: partial (Crossref abstract, eight Consensus
  passages, the CMR abstract page). Copy: none.
- Facets F4, F8; claims c5, c11.
- Why: the target journal's design principles for human–AI collaboration. S2B: "Design principles
  for organizational intelligence, not strain."

**61. `trattner2026your`** · contrast to c11 · exists · B, Contribution
- Ref: Trattner, C. (12 Nov 2026). *Your AI Productivity Gains May Be Hiding a Capability Gap.*
  California Management Review Insights.
  https://cmr.berkeley.edu/2026/11/your-ai-productivity-gains-may-be-hiding-a-capability-gap/
  [B1:255-257].
- Tier: grey. Depth: full_text of the page (B1). Copy: `M/b1/dl/cmr_trattner2026`. Quotations
  unchecked until a hand-read (BROWSER_LIST Tier 3).
- Facets F3, F8, F9; claims c4, c11.
- Why: B1 says the target venue's own site "already carries the move from Bainbridge to management
  remedies for generative AI in knowledge work (Trattner 2026), for a different outcome (retained
  capability, not strain)" [B1:40-42].

**62. `grimes2026blind`** · support · exists · Contribution
- Ref: Grimes, M., Jennings, D., Eberhart, R. N., Mueller, J. S., & Lin, Y.-T. (2026, October 21).
  "Blind Overseers: AI and the Erosion of Judgment." *California Management Review* Insights.
  https://cmr.berkeley.edu/2026/10/blind-overseers-ai-and-the-erosion-of-judgment/ [A1:285-287].
- Tier: grey. Depth: partial (a model-mediated read in A1; two lines of raw HTML in A_STAKES). Copy:
  `M/c2/dl/cmr_blind.txt`. Quotations unchecked until a hand-read.
- Facets F8, F10; claims c7, c11.
- Why: the target venue on oversight: "Checking an output costs far more than generating one, so as
  volume rises, verification gets skipped" [A1:288-289].

**63. `tripp2026supervisory`** · contrast to c12 · load-bearing · A, B, E
- Ref: Tripp, J. F. (2026). "The Supervisory Paradox: How AI Delegation Transforms Productive Labor
  into Cognitive Vigilance." SSRN. https://doi.org/10.2139/ssrn.6503239 [A1:261-262]. Crossref gives
  "Tripp, John". B reports list it as "Revise and resubmit".
- Tier: preprint. Depth: abstract, in every report (SSRN 403). Copy: none of the paper.
- Facets F1, F3, F11, G; claims c2, c3, c12.
- Why: a theory of "supervisory cognitive load" that names "accountability without authorship" and a
  co-production/delegation construct [B1:240-251; E1:97]. Its nine propositions are unread.

**64. `coqueret2026from`** · contrast to c12 · load-bearing · A, B, E
- Ref: Coqueret, G. (2026). "From Burnout to Bot-out: AI Supervision and Isolation in Managerial
  Exhaustion." SSRN. https://doi.org/10.2139/ssrn.7743840 [A1:265-266].
- Tier: preprint. Depth: abstract, in every report (SSRN 403). B2 read the French column behind it
  (`M/b2/dl/coqueret_courriercadres`), which names no human factors source. Copy: none of the paper.
- Facets F2, F3, F11, G; claims c2, c4, c12.
- Why: by its abstract it links exhaustion from supervising AI to the ironies of automation and
  derives organizational interventions [B1:153-155]. The reports disagree on whether the abstract's
  note about AI-assisted production is verified (conflict 21).

**65. `parker2022automation`** · support · exists · D
- Ref: Parker, S. K., & Grote, G. (2022). Automation, Algorithms, and Beyond: Why Work Design Matters
  More Than Ever in a Digital World. *Applied Psychology*, 71(4), 1171–1204. DOI 10.1111/apps.12241;
  online 2020-02-13, print 2022-10 [B1:386-388; F1:204]. Card needs `registered_year: 2020`.
- Tier: peer-reviewed article. Depth: partial (Consensus passages; B1, F1). Copy: none.
- Facets F6, F9; claims c6, c8.
- Why: the work-design account that Grote et al. build on. F1: "The passages I read state the
  principle and do not tie it to strain" [F1:209].

**66. `song2026impact`** · data · exists · D (seriousness)
- Ref: Song, F., Agarwal, A., & Wen, W. (2026). The Impact of Generative AI on Collaborative
  Open-Source Software Development: Evidence from GitHub Copilot. *Information Systems Research*. DOI
  10.1287/isre.2024.1361 [D_STAKES:73].
- Tier: peer-reviewed article. Depth: partial (six Consensus passages; D_STAKES). Copy: none.
- Facets F4, F5; claims c10.
- Why: Copilot adoption went with 5.9% more project-level contributions and "an 8% increase in
  coordination time for code integration" [D_STAKES:73]. No strain.

**67. `liebscher2026workslop`** · data · exists · D (seriousness), E
- Ref: Liebscher, A., Lee, A. Y., Rapuano, K., Kellerman, G., Niederhoffer, K., & Hancock, J. (2026).
  Workslop: Examining the prevalence, antecedents and consequences of low-quality AI-generated content
  at work. PsyArXiv. DOI 10.31234/osf.io/5f78h_v1 [D_STAKES:65, 651].
- Tier: preprint. The files record no institution for it; confirm one at fetch (Rule 5). Depth:
  abstract (Crossref). Copy: none.
- Facets F1, F5; claims c3, c10.
- Why: the checking burden moves to colleagues: 38% reported receiving workslop, at "around 3.4 hours
  per month" [D_STAKES:65]. Three sources give three prevalence figures (conflict 15).

**68. `kim2024mental`** · contrast · exists · A
- Ref: Kim, B.-J., & Lee, J. (2024). The mental health implications of artificial intelligence
  adoption: the crucial role of self-efficacy. *Humanities and Social Sciences Communications*. DOI
  10.1057/s41599-024-04018-w [D_STAKES:677]. Crossref: volume 11, article 1561, 17 Nov 2024
  (FACETS R2). SOURCE cites it with three authors and a DOI that resolves to another article.
- Tier: peer-reviewed article. Depth: abstract. Copy: none.
- Facets F2, F12; claims c1, c6.
- Why: a rival account by individual difference: adoption works on burnout through job stress, with
  self-efficacy as moderator; 416 professionals, three waves [D_STAKES:97].

**69. `hogemann2025technostress`** · support · exists · Common ground
- Ref: "Technostress and generative AI in the workplace: a qualitative analysis of young
  professionals", by Högemann, Hein, Britsche & Thomas, *Frontiers in Artificial Intelligence* 8,
  article 1728881, 10.3389/frai.2025.1728881, 12 Dec 2025 (FACETS R1, from Crossref). SOURCE cites a
  different title, coauthors, article number and DOI.
- Tier: peer-reviewed article. Depth: abstract (D1). Copy: none.
- Facets F2, F7; claims c1, c6, c9.
- Why: SOURCE already cites it, and the reference is wrong. Fifteen interviews; the abstract
  "underscores the importance of AI literacy, clear organizational governance, and supportive work
  design to mitigate negative technostress" [D1:336-339].

**70. `sakamoto2025translators`** · data · exists · A
- Ref: Akiko Sakamoto, Darren Van Laar, Joss Moorkens and Félix do Carmo. "Translators' Work-Related
  Quality of Life Survey Report 2025." Kansai University, University of Portsmouth, Dublin City
  University, University of Surrey, with the Institute of Translation and Interpreting (ITI). Cover
  date November 2025. No DOI. https://www.iti.org.uk/resource/twrqol-iti-final-report.html
  [A3:71-76].
- Tier: grey. Depth: full_text (28-page PDF; A3). Copy: none seen.
- Facets F13, F1; claims c3, c4.
- Why: a profession that moved from producing to checking. The share of work that is post-editing
  goes with seven worse work-life factors, but "Stress at Work is in neither list" [A3:96-100].
  Machine translation, not generative AI.

## 2. Upgrades: lab cards that carry load but sit below full text (22)

Library and depth are the registry's. The first ten carry a claim or a gap; read those first. The
registry stores titles in lower case with the punctuation stripped; I restored capitals and
punctuation here, so copy titles from the cards, not from this table.

| # | Key | Library · depth | Work (registry title, DOI) | Why it needs the deeper read |
|---|---|---|---|---|
| 1 | `bedard2026` | lima · full_text | "When Using AI Leads to 'Brain Fry'", HBR, 5 Mar 2026 | c1 and c2 rest on it. The registry says full text, yet no gap agent could read the body (paywall), and the lima card has no line on the team-integration finding that D1 and E2 report at second hand. Hand-read the article and settle the two sets of figures (conflict 5). A check, not a depth change. |
| 2 | `dellacqua2026` | lima · abstract_only | "Navigating the jagged technological frontier", 10.1287/orsc.2025.21838 | SOURCE's only evidence for c5. FACETS: the abstract reports a contrast between tasks, not between modes. |
| 3 | `zhengrichter2025` | research · abstract_only | "The agentic shift: making human–AI coordination work…", 10.1016/j.bushor.2025.12.001 | Human–AI coordination in a managers' journal: bears on c8 and c11, and on how gap D is worded. |
| 4 | `anthony2023` | lima · abstract_only | "'Collaborating' with AI: taking a system view to explore the future of work", 10.1287/orsc.2022.1651 | c10's nearest source in a top journal. E3: "The body is unread." |
| 5 | `gittell_relational_coordination` | lima · abstract_plus_author_secondary | "Coordinating mechanisms in care provider groups: relational coordination as a mediator…", 10.1287/mnsc.48.11.1408.268 | Firth et al. and Li, Masood & Singer both reach coordination through this theory, not through Okhuysen and Bechky. Gap D needs the difference stated. |
| 6 | `microsoft2025` | lima · extended_preview | "2025 Work Trend Index annual report: the year the Frontier Firm is born" | c7: the "manager of agents" framing. C2, A_STAKES and D_STAKES read the page at source this run. |
| 7 | `park2026` | spaces · no depth recorded | "The work behind delegation: a framework for supervising AI coding agents" | c3 and c7. B1 and B3 read it by keyword only. |
| 8 | `dhanorkar2026` | spaces · no depth recorded | "Human oversight of agentic systems in practice…", 10.1145/3805689.3812402 | c3 and c7: it names "oversight work". C1 saw the record only. |
| 9 | `lebovitz2022` | lima · abstract_only | "To engage or not to engage with AI for critical judgments…", 10.1287/orsc.2021.1549 | c3: professionals checking AI output under accountability, in a field study. |
| 10 | `mahy2026` | lima · abstract_only | "GenAI meets psychometrics: development and validation of the human–AI collaboration…", 10.1080/10447318.2026.2623216 | c5 says mode can be measured; this is an instrument for it. |
| 11 | `hillebrand2025` | research · abstract_only | "Managing with artificial intelligence: an integrative framework", 10.5465/annals.2022.0072 | F4 review; frames c5 for a management reader. |
| 12 | `hemmer2025complementarity` | hospitality · abstract | "Complementarity in human–AI collaboration: concept, sources and evidence", 10.1080/0960085x.2025.2475962 | F4; c5. |
| 13 | `brynjolfsson2025` | lima · abstract_only | "Generative AI at work", 10.1093/qje/qjae044 | Common ground: who gains from AI. `brynjolfsson2025generative` (eth1212) is a second card. |
| 14 | `noy2023` | lima · abstract_only | "Experimental evidence on the productivity effects of generative artificial intelligence", 10.1126/science.adh2586 | A_STAKES uses it as the researcher's case that AI relieves work (contrast). |
| 15 | `bick2024rapid` | eth1212 · "corrected" | "The rapid adoption of generative AI", NBER 10.3386/w32966 | The journal version is out: *Management Science* 72(10), 8440–8456, 10.1287/mnsc.2025.02523 [A_STAKES:342]. Re-point the card; prevalence for the Common ground. |
| 16 | `humlum2026` | lima · abstract_only | "Still waters, rapid currents: early labor market transformation under generative AI" | A_STAKES cites it for new tasks that adoption creates [A_STAKES:60]. |
| 17 | `stelmaszak2024` | research · abstract_only | "When algorithms delegate to humans…", 10.25300/misq/2024/17911 | SOURCE cites it with another year (FACETS R7); c10. |
| 18 | `puranam2018` | research · extended_preview | "The microstructure of organizations", 10.1093/oso/9780199672363.001.0001 | c8: division of labour and integration of effort. |
| 19 | `endsleykiris1995` | designeth · abstract_only | "The out-of-the-loop performance problem and level of control in automation", 10.1518/001872095779064555 | c4. |
| 20 | `strauch2018` | spaces · no depth recorded | "Ironies of automation: still unresolved after all these years", 10.1109/thms.2017.2732506 | c4, with `endsley2023ironies`. |
| 21 | `parasuraman1997humans` | monograph · abstract | "Humans and automation: use, misuse, disuse, abuse", 10.1518/001872097778543886 | c4. |
| 22 | `mosier1998` | designeth · abstract_only | "Automation bias: decision making and performance in high-tech cockpits", 10.1207/s15327108ijap0801_3 | c4. |

Two cards the brief named are already at full text and need no upgrade: `simkute2024ironies`
(dxdfound) and `okhuysen2009` (research, lima). Both still need a second read for this run's
questions. B1 read the preprint of Simkute et al., not the version of record. D_STAKES read Okhuysen
and Bechky by passage and keyword count; the gap of record quotes its three conditions.

## 3. Pointers: lab cards to reuse as they are, by facet (134 keys)

A bare key has a full-text card. A bracket gives the library and registry depth when the best card
is below full text. "corrected" is the eth1212 libraries' audit status, not a depth. Keys in section 2
are left out here.

- **F1 (17).** `simkute2024ironies` `lee2025impact` `cheng2026sycophantic` `fok2024search`
  `si2024large` `bucinca2021trust` `kazemitabaar2024improving` `knor2026determinants`
  `yazan2026decision` `dissanayake2026looks` `grundemclaughlin2026overseeing`
  `villavicencio2026` [spaces: none] `zhu2026` [spaces: none] `santos2026` [spaces: none]
  `alakmeh2026` [spaces: none] `chen2026chi` [spaces: none] `fernandes2026ai` [eth1212v: corrected]
- **F2 (5).** `moganadas2026wellbeing` `microsoft2026agents` [eth1212w: corrected] `yuan2026augment`
  [hospitality: abstract] `cui2026` [lima: abstract_only] `peng2023` [lima: abstract_only]
- **F3 (20).** `bainbridge1983ironies` `parasuraman2010complacency` `parasuraman2000types`
  `onnasch2014human` `lee2004trust` `metzger2001role` `alonbarkat2023human` `skitka1999`
  `norman1990` `endsley2017from` `mumaw2001analysis` `bowden2021detecting` `ancker2017effects`
  `goddard2012automation` [eth1212v: corrected] `berberian2012automation` [eth1212v: corrected]
  `sheridan1978human` [dxdfound: partial] `dismukes2010checklists` [dxdfound: partial]
  `sheridan2002humans` [dxda: metadata] `sarterwoods1995` [designeth: abstract_only] `lindgren2024`
  [spaces: none]
- **F4 (13).** `vaccaro2024when` `raisch2021paradox` `seeber2020` `hindsvonkrogh2024`
  `oneill2022human` `wan2026` `fugener2022cognitive` [eth1212v: corrected] `pinski2023ai`
  [eth1212v: corrected] `spitzer2025human` [eth1212v: corrected] `baird2021next` [eth1212v:
  corrected] `raischfomina2025` [research: abstract_only] `krakowski2025` [research: abstract_only]
  `murrayrhymersirmon2021` [research: abstract_only]
- **F5 (18).** `alacovska2025algorithmic` `jhaver2018algorithmic` `lee2018understanding`
  `bucher2021pacifying` `jarrahi2019algorithmic` `spektor2023designing` `lin2026voice`
  `duggan2026tensions` `jianu2025` `noponen2023` `kadolkar2024` `healy2025triangular`
  `lamers2024blinded` `kalra2021` `keeganmeijerink2025` [research: abstract_only]
  `leavittbarnesshapiro2025` [research: abstract_only] `lizhaocaoyang2025` [research:
  abstract_only] `liangpenghonggu2023` [research: abstract_only]
- **F6 (13).** `okhuysen2009` `okhuysen2009coordination` `powell1990` `bechky2006` `faraj2006`
  `malone1994` `puranam2014` `lave1991situated` [monograph: abstract] `humberdlatham2025` [research:
  extended_preview] `galbraith1973` [research: abstract_only] `kellogg2006` [research: abstract_only]
  `thompson1967` [research: citing_reconstruction] `spreitzer1995psychological` [coordsov: abstract]
- **F7 (8).** `bo2025to` `huang2026from` [eth1212v: corrected] `brenoe2026using` [eth1212r: corrected]
  `dsit2026evaluation` [eth1212r: corrected] `roodman2026reviewing` [eth1212r: corrected]
  `hashim2026use` [eth1212w: corrected] `bastani2025generative` [eth1212v: corrected] `beane2024`
  [lima: metadata_only]
- **F8 (1).** `vanesch2026` [research: abstract_only]. This card is "From agentic AI to
  AI-orchestrated organizations" (10.1016/j.bushor.2026.03.003), not the November 2026 "rubber stamp"
  article in section 5.
- **F9 (6).** `klein2004ten` `dewinter2014fitts` `shneiderman2020human` `amershi2019guidelines`
  `chiou2023trusting` [dxda: abstract] `horvitz1999principles` [dxdanimator: partial]
- **F10 (17).** `lermannhenestrosa2026human` `turan2026oversight` `green2022flaws`
  `crootof2023humans` `enqvist2023human` `eu2024regulation` `sterz2024quest` `langer2024effective`
  `laux2024institutionalised` `koulu2020proceduralizing` `enarsson2022approaching`
  `elish2019moral` `green2019principles` `fink2025oversight` `baum2026anticipatory`
  `kong2026delegation` `kaurnagpal2026human`
- **F11 (5).** `mitchell2026agents` `chen2026comparing` `he2025plan` `wheeler2026what` `liu2026adalens`
  [spaces: none]
- **F12 (9).** `risko2016cognitive` `grinschgl2021consequences` `carolus2023mails`
  `lintner2024systematic` `zhou2025algorithmic` `otis2025uneven` [eth1212: corrected]
  `budzyn2025endoscopist` [eth1212v: corrected] `qazi2026a` [spaces: none] `rheucho2025` [spaces:
  none]
- **F13 (2).** `gorwabinnskatzenbach2020` `power1997` [research: abstract_plus_reviews]
- **G.** No further keys: FACETS points G at `simkute2024ironies`, `grundemclaughlin2026overseeing`,
  `turan2026oversight`, `bedard2026` and `zhengrichter2025`, all listed above or in section 2.

A pointer below full text may be cited only for what its card's depth supports. If the draft leans on
one, move it to section 2.

## 4. Strain-study table (FACETS Rule 4): the 38 approved strain studies

Each cell holds only what the gap or search files report; "n/r" means not reported there. "Strain
study" is read widely: any approved study with a strain, workload, well-being or negative-emotion
outcome, plus four near items with no such measure (marked "none"), because the gap tests turn on
them.

**The gap test on this table.** Gap A: no row has a peer-reviewed field study that enters use amount
and checking amount together against a validated strain scale. Stoiacovici et al. collects all three
and never relates them; Zhang et al. controls use and measures felt vigilance, not an amount; Hinds
et al. is a vendor survey with one unvalidated item. Gap D3a: no row varies a named coordination
mechanism with the AI tool held constant and measures a validated strain scale. Pisano et al. and
Dell'Acqua et al. vary pairing with unnamed emotion ratings; Farach et al. and Krzywdzinski et al.
vary a mechanism without strain; Yuan et al. varies the mode with a workload index and no generative
AI. Both statements hold only for the depths in section 1: the unread bodies of
`dellacqua2026cybernetic`, `leon2026governing`, `han2027cognitive`, `yang2026fatigued` and
`liu2026first` could change them.

### 4a. Field and survey studies (gap A)

| Key | Design | Strain measure | Use volume measured or controlled? | Supervision, checking or mode measured? | Setting and sample |
|---|---|---|---|---|---|
| `zhang2026when` | Two-wave survey, seven weeks apart | Recovery (main); emotional exhaustion and sleep quality as robustness outcomes; no burnout scale as focus | Yes, as a control: AI-use days per week; coefficient not reported | Yes, as a state: "AI process vigilance", 12 items; felt, not an amount | 642 hybrid and remote knowledge workers using AI tools weekly; "AI tools" in general [A1:56-88] |
| `stoiacovici2026trusted` | Cross-sectional survey; users against non-users after overlap weighting | MBI emotional exhaustion, nine items, Romanian | Yes: hours per week; not entered as a predictor of exhaustion | Yes: self-estimated share of AI text checked line by line; related to trust and errors, not to exhaustion | One Romanian tertiary centre; 126 respondents, 56 regular users [A2:118-147] |
| `sanmark2026evaluation` | Observational; logged editing data linked to a survey | One 5-point item on administrative stress, as a recalled change score | In the data, not used as a predictor of strain | Yes, logged: median editing time per clinician | Capio Ramsay Santé, Sweden; 1,295 clinicians, 177 surveyed [A2:73-93] |
| `hinds2026work` | Survey; logistic regression | One item: "worn out" by AI; no validated scale | Yes: share of work time with AI, three bands; adjusted for "AI usage intensity" | Yes: hours per week supervising outputs (2.2) and debugging (1.7), with exhaustion multipliers | 6,000 full-time digital workers, US, UK, Australia; Dec 2025 to Jan 2026 [A1:201-229] |
| `wang2026workplace` | Two-wave survey | MBI-GS, 15 items | Yes: three-item AI usage scale; a rated extent, not hours | None | 313 enterprise employees, four Chinese provinces [A3:140-148] |
| `savolainen2026social` | Three-wave follow-up | Work exhaustion (A2 names the MBI) | Yes: frequent AI use at work | None | 2,109 employed adults, Finland [A2:404-406; A_STAKES:76] |
| `liu2024artificial` | n/r (weighted prevalence, AI group against non-AI group) | Burnout (A2 names the MBI) | Yes: frequency of AI use, dose-response | None | 6,726 radiologists, 1,143 hospitals, China, May–Oct 2023 [A_STAKES:74] |
| `coker2026generative` | n/r | MBI, 11 items | Yes: GenAI use frequency | Use functions coded from open answers; "checking is not among them" | 382 US full-time workers [A2:389-392] |
| `feng2026from` | Survey, PLS-SEM, with qualitative part | Burnout, four adapted statements; not a standard inventory | Frequency item collected; not shown entering the model | None; "Discussed, not measured" | 442 developers [A3:116-124; A1:240] |
| `kim2024mental` | Three waves | Burnout through job stress; instruments n/r | "AI adoption"; measure n/r | n/r | 416 professionals, South Korea [D_STAKES:97] |
| `hogemann2025technostress` | Interview study | Technostress, qualitative | n/r | n/r | 15 young professionals (search record) |
| `kemp2026how` | Probability-panel survey | None: direction-of-change items | Frequency of AI use (bands); not related to a strain scale | One item: more or less time "reviewing and correcting work" | 21,648 U.S. employees, 5–19 Aug 2026; "AI", not only generative AI [A_STAKES:37, 51, 209] |
| `sakamoto2025translators` | Survey; pairwise correlations only | T-WRQoL, six factors; Stress at Work, four questions | None; machine translation, not generative AI | Yes: share of work that is post-editing | 381 freelance ITI members, Aug–Sep 2024 [A3:81-95] |
| `afshar2025pragmatic` | Stepped-wedge, individually randomized, 24 weeks | Stanford PFI: work exhaustion and interpersonal disengagement | n/r | n/r; the tool is the treatment | 66 practitioners [D2a:304-307] |
| `olson2025use` | n/r for this study | Burnout, as a prevalence; scale n/r | n/r | No: "None enters editing or review time as a predictor" [A2:504] | Clinicians with an ambient scribe; sample n/r |
| `lukac2025ambient` | Randomized, three arms (two scribes, usual care) | Mini-Z 2.0; four-item physician task load; PFI work exhaustion | n/r | n/r; the tool is the treatment | 238 physicians [D2a:311-314] |
| `han2027cognitive` | n/r (title only) | Emotional exhaustion (title) | n/r | "Cognitive friction", measure unseen | n/r |
| `yang2026fatigued` | n/r (title only) | Fatigue (title) | n/r | n/r | n/r |
| `klonek2026does` | Correlational text mining | Stress, mined from text; instrument n/r | n/r | Predictors: "AI control" and "human–AI team processes" | Tweets; sample n/r [D1:442-446] |
| `li2026from` | Qualitative accounts (abstract only) | Burnout, technostress, distress; no scale | n/r | Verifying outputs appears as a theme | Clinicians; sample n/r [D4b:154-170] |
| `srivastava2025organizational` | Econometric models | Clinician well-being or burnout; instrument n/r | n/r | n/r | Clinicians and health records in hospitals; sample n/r [D3b:244] |
| `adami2026cognitive` | Two diary studies | Daily and weekly exhaustion; instrument n/r | Not about AI | n/r; role ambiguity as moderator | N = 92 (n = 585) and N = 78 (n = 476) [D_STAKES:308] |
| `hall2006relationships` | n/r | "Strain reactions" (title) | Not about AI | Felt accountability is the predictor | n/r |
| `gittell2020impact` | Cross-sectional | Burnout, job satisfaction, engagement; instruments n/r | No AI | Relational coordination is the predictor | 11 outpatient surgical clinics [D_STAKES:140] |

### 4b. Experiments and interventions (gaps D3a and E)

| Key | Design | Strain measure | Use volume measured or controlled? | Supervision, checking or mode measured? | Setting and sample |
|---|---|---|---|---|---|
| `fan2026when` | Lab experiment; AI cohort (36) and no-AI cohort (24), blocked randomization; one session | KSS sleepiness; SSSQ stress; raw NASA-TLX | Only AI against no AI, and task order | Yes: a verification-load composite from behaviour (α = 0.80); three interaction modes | 60 software engineers and advanced students [A1:108-133] |
| `pisano2026dual` | Field experiment, random assignment: alone, same-seniority pair, mixed pair; one day | Anxiety, frustration, stress and a composite, before and after; no instrument named | AI access constant; tool not fixed; amount n/r | Not measured; one fixed rule in each pair (one member shares the screen and prompts) | Accenture consultants, 291 after the task [D3a:134-160, 181-182] |
| `farach2026scaffolding` | Field experiment, pairs randomized; control in the morning, treatment in the afternoon (a confound the authors name) | None validated; flow, helpfulness and intent scales | Tool constant; amount n/r | The mode is the treatment: a three-step "Create-Out-Loud" protocol | 388 employees in 194 pairs at one retailer [D2a:157-185; D3a:210-224] |
| `dellacqua2026cybernetic` | Preregistered randomized 2×2: AI or not, alone or in a pair | "Self-reported emotional responses"; instrument unread | AI access randomized; amount n/r | n/r; the registry names a leader rule inside teams | 791 professionals at Procter & Gamble (776 in an earlier version) [D2a:211-227] |
| `leon2026governing` | Stepped-wedge quasi-experiment, 20 teams, 28 weeks | None in the passages read; satisfaction, accountability understanding, fairness | Interactions logged; analysis n/r | In part: approvals and rejections logged; review time drove the added task time | Consultants; 10,200 interactions [D2a:110-138] |
| `yuan2025effects` | Lab experiment, repeated measures, four working modes | Weighted NASA-TLX | Interfaces the same in every mode; amount n/r | Yes, manipulated: how two operators share the task, a Supervised mode among them | 60 participants in 30 dyads; simulated coal-mine control room [D3a:241-249] |
| `kozuka2026when` | Simulated work experiment, fsQCA | Well-being; instrument n/r | n/r | "Evaluation and verification responsibility"; how varied is n/r | 40 participants [D1:489-493] |
| `mukhopadhyay2026exploring` | Within subjects: no AI, peer agent, facilitator agent | NASA-TLX composite | n/r | Manipulated as agent role, not measured | 24 participants in six groups of four; no solitary arm [E1:65; E3:51-56] |
| `marupudi2026hidden` | n/r | Perceived performance and effort | n/r | Yes: multi-operator supervision is the condition | Autonomous systems; sample n/r [D_STAKES:329] |
| `mese2026comparing` | Randomized trial, three arms, three weeks | Cognitive Load Measurement Scale | ChatGPT constant in two arms; amount n/r | Alone against with a peer, manipulated | 108 nursing students randomized, 91 analysed [D3a:305-309] |
| `krzywdzinski2026how` | Lab experiment, random assignment | None | AI held constant | Hierarchical against self-managed team, manipulated | Sample size not found [D3a:320-331] |
| `trimboli2026structured` | Pre-post, no control group | "Validated surveys" of well-being; instrument n/r | n/r | n/r; the treatment is a structured dialogue | 20 employees in three teams [D1:409-413] |
| `liu2026first` | Editing an LLM draft against writing from scratch; design unread | Self-reported workload; physiological markers of fatigue | n/r | Manipulated for one worker | "Writing documentation"; a second study with 100 students [E3:125-134] |
| `graf2025more` | Pre-registered within-subject experiment, four automation levels | Rated stress and technostrain | Fixed | Automation level; the supervising burden at each level is not in the abstract | 108 participants [S2A:431-433] |

## 5. Not approved but logged

One line each on why. "Promote on read" marks a lead that S4 should card if a hand-read shows it
bears on a surviving gap.

**5a. Held for quality (Rule 5 or venue).**
- Kanzin et al. 2025, *Advanced Research Journal* 13(1), 10.71350/30621925105: a cluster trial with
  NASA-TLX that D2a says "a hostile reader could cite". The journal's indexing is not established and
  the text contradicts itself (18 months against 12; NNT 9 against a 2.1% risk reduction). Cite it
  from D2a if the draft must concede it.
- Jovanovic 2026, "The AI Oversight Tax" (Zenodo): self-published, no institution; two DOIs in the
  files (conflict 28).
- Li 2026, "The Emotional Work of Managing AI Agents" (Zenodo): no institution; abstract only.
- Blakely 2026, "Self-Concealing Oversight Theory" (Zenodo, 10.5281/zenodo.23744849): preprint; gap C
  retired.
- Westover 2026, two pieces in *Human Capital Leadership Review*: low-tier outlet.
- Garousi 2026 (arXiv) and Siddiqui & Hossain 2026 (Zenodo): preprints on oversight; gap C retired.

**5b. Gap C retired: mandated oversight and agent-manager advice.** Section 3's F10 and F11 pointers
cover c7. Revive these if C reopens.
- Oullier 2026, "The Agentic Oversight Tax" (SSRN 10.2139/ssrn.7705539; NeurIPS position paper):
  abstract only; every route blocked. On BROWSER_LIST Tier 2. Promote on read: it calls for the
  cost of supervision to be measured.
- Passi & Singh 2026, "The Oversight Fallacy" (Data & Society, 10.69985/vwck1626): workload, not
  strain; "0 hits for 'burnout'" [C1:159].
- Toro-Tobón et al. 2026, *BMJ* 393, e089213 (10.1136/bmj-2025-089213): clinical; analysis article.
- Faas, Kerstan et al. 2026, IUI (10.1145/3742413.3789100), and Faas, Dargasz et al. 2026 (preprint):
  interface considerations for oversight.
- Lawton et al. 2024, "liability sinks" (10.1016/j.fhj.2024.100007); Oezdemir et al. 2026, FAccT
  (10.1145/3805689.3812344): accountability without a strain measure.
- Alami, Paja & Tiwari 2026 (arXiv 2609.03456): "accountability anxiety" in interviews (N = 21).
  Preprint. Promote if the draft uses the term. Copy: `M/d3b/dl/ax_2609.03456/p.pdf`.
- Leyden & Scur 2026, CESifo (10.65864/iozbn1w8ld): abstract; "No strain in the abstract".
- Aloisi 2026; Kwarsick 2026; Banks 2026; Lambeth 2026; Mantzios 2026: legal or policy items at
  abstract or record level.

**5c. Venue pieces beyond the six approved.**
- Gruda & Aeon 2025, "Seven Myths about AI and Productivity" (CMR Insights; D1 read it in full): a
  review of reviews with one section on stress. Promote if the venue paragraph names every CMR
  prescriber.
- Mann 2026; Nishimura et al. 2026; Shaik 2025 (CMR Insights; read by D1); Jarrahi et al. 2026 and
  Ivaturi 2026 (CMR Insights; record only).
- Niederhoffer, Robichaux & Hancock 2026, HBR, "Why People Create AI 'Workslop'": the copy D1 read is
  an EBSCO printout on a university server. `liebscher2026workslop` carries the study. Niederhoffer
  et al. 2025, HBR: teaser only.
- van Esch, Cui & Nirjar 2026, "When the gate is a rubber stamp" (10.1016/j.bushor.2026.11.003):
  abstract; blocked; an oversight audit. On BROWSER_LIST Tier 2.
- Kooa, Koo & Chung 2026, "When accountability outruns control" (10.1016/j.bushor.2026.11.002):
  record only. Promote on read: by its title it sits beside `grote2026taming`.
- Tsai & Su 2026, *ICHRIE Research Reports* (10.61701/491015.469): Executive Summary only; PDF 403.
- HBR pieces that only S2B lists (Choudary; Kropp et al.; Friedman; Mayer et al.; Srinivasan & Wei):
  listings, unread.
- Parker & Knight 2024 (10.63383/nzhr5052) and Anderson, Parker & Tan 2025, both MIT SMR: the site
  disallows automated clients; unread.

**5d. Second-line items for gap D.**
- Reif & Cummings 2026, AMR (10.5465/amr.2024.0538): "team satisfaction, not strain" [D4b:587]; no
  levers.
- Li, Liu & Yu 2022 (10.3389/fpsyg.2022.904946); Han, Hwang et al. 2025
  (10.1080/14719037.2025.2483328); Colder, Schmidt et al. 2025: accountability as a stressor.
  `hall2006relationships` and `grote2026taming` carry the point. Han et al. adds role clarity and
  autonomy as moderators; promote it if the draft argues that mechanisms buffer accountability.
- House, Wilmoth & Kitzmiller (10.1080/13561820.2021.1965101); Cao & Naruse; Mihalca et al. 2021:
  relational coordination and burnout without AI. `gittell2020impact` carries the point.
- Windeler, Chudoba & Sundrup 2017: coordination as a demand. `adami2026cognitive` carries the point.
- Dakin et al. 2025 (10.3399/BJGP.2024.0322) and Dakin, Meier et al. 2026 (10.3399/BJGP.2025.0603):
  relational strain in UK general practice under digital work, open in PMC. Not about AI. Ladds et
  al. 2026 (ambient scribes) sits with them.
- Lindley et al. 2026 and Abdulhamid et al. 2026 (industry preprints); Hall, Gardner & Wright 2026
  (10.1177/10591478251407777): coordination applied to AI without strain.
- Veldsman 2026 (AIHR) and Sands 2026 (Atlassian): vendor pages that state the coordination
  diagnosis. The ledger concedes them; cite from D2b.
- Ulfert, Georganta & Grote 2026 (10.1002/job.70125): editorial; body blocked. On BROWSER_LIST
  Tier 2.
- Bakker, Junker, Scharp & Černe 2026 (10.1016/j.techsoc.2026.103533): job demands–resources and AI
  job design; abstract only. Promote if the rival-accounts paragraph (c6) needs it.
- Chaudhry 2026 (SSRN); Peng, Yu & He 2026 (preprint); Guthier, Dormann & Voelkle 2020.

**5e. Near items for D3a and E.**
- Zhu et al. 2026 (10.3390/educsci16111866): role rules crossed with AI support, but one intact
  school class per condition.
- Krakowski et al. 2026, *Management Science* 72(1), 57–72 (10.1287/mnsc.2022.03849): outcome is
  sales; abstract only. Not the lab card `krakowski2025`, as far as the registry DOI shows.
- Chowdhury et al. 2026, JAMIA (10.1093/jamia/ocag018): a fourth scribe trial, with the Copenhagen
  Burnout Index; it compares two scribes and the files hold no results. Open in PMC; promote if the
  scribe contrast needs it.
- Capito et al. 2026 (10.1370/afm.250432): one page; a "who checks AI output" rule in use, evaluation
  said to be under way.
- Ciftci 2026 (10.3233/faia260498): AI role and NASA-TLX, N = 15, descriptive. Copy:
  `M/e3/dl_ciftci_pdf/ciftci.pdf`.
- Daryanto et al. 2026, CHI (10.1145/3772318.3791773): no workload measure in the arXiv version.
- Najari et al. 2026 (CEUR Vol-4268): workshop paper; baseline technostress only.
- Narayanan & Feigh 2026 (10.1080/10447318.2026.2618568); Amiot, Charoy & Dinet 2025; Xu et al. 2026;
  Sun, Islam & Wang 2025; Yousefi et al. 2025; Yan 2024: gap E near misses at abstract level.
- Kappelhoff & Born 2026; Tafvelin et al. 2026 (two DOIs in the files): Academy of Management
  abstracts and a leader-role paper, abstract only.
- García et al. 2024 and Tai-Seale et al. 2024 (10.1001/jamanetworkopen.2024.6565): AI-drafted
  patient replies. D1 and D2a describe García's outcomes differently (conflict 29).

**5f. Near items for gap A.**
- Sigursteinsdóttir 2026, *WORK* 85(4) (10.1177/10519815261491690): AI use beside the Burnout
  Assessment Tool, no checking measure; abstract only. Promote on read.
- Asmi et al. 2026 (10.1108/jeim-10-2025-1027): overload and decision fatigue; no use volume.
- Pham et al. 2026 (10.1016/j.actpsy.2026.107428); Zeng & Kasim 2026 (10.3389/fpsyg.2026.1931597);
  Zhao & Liu 2026: checking sits inside a scale item and cannot be separated.
- Lutter & Grothe 2026 (OSF, 10.17605/osf.io/85vbz): a null on use and stress; preprint, no title in
  the files.
- Dwivedi, Crick et al. 2026, "Botsitting" (10.1080/08874417.2026.2749411): conceptual; abstract only.
- Fiala & Maier 2026 (ICIS short paper): proposes "verification burden" as a construct; abstract
  only. Promote on read as a method card.
- Becker, Rush et al. 2025 (arXiv 2507.09089): a measured checking share, no strain.
- Software review burden: Afroz et al. 2026; Baltes, Cheong & Treude 2026
  (10.1109/ms.2026.3730626); Newman et al. 2026 (arXiv 2611.18939); Rahman et al. 2026; Yu, Liu et
  al. 2026; Asdaque et al. 2026. None reports a strain instrument.
- St. Aubin et al. 2026; Xiao et al. 2026 (review); Götmann 2026 (OSF registration); Wiles et al.
  (trial registration).
- Vendor and pollster figures: Workday 2026; BetterUp Labs; Atlassian 2025 and 2026; Upwork 2024 and
  2025 (second hand, unverified); Pew 2025; Stack Overflow 2025 and 2026; Faros AI 2025; Gillespie
  et al. 2025 (KPMG); Microsoft New Future of Work 2025. Cite from A_STAKES and D_STAKES with their
  cautions.

**5g. Human factors, second line (gap B).**
- Hancock 2020, "Months of monotony – moments of mayhem", TIES 22(1), 63–82
  (10.1080/1463922x.2020.1753260), and Hancock 2026, *Ergonomics* (10.1080/00140139.2025.2609813):
  abstracts only. B1 says the first "might fill clause (1)". Promote on read; the key would be
  `hancock2020months`, because the registry holds `hancock2020` for another author.
- Grey prior statements that B1–B3 read in full: Nielsen 2026 (UX Tigers); Jarrahi 2026 (two Substack
  essays); Hallsworth 2026; Soon 2026; Benoit & Baschet 2026; Malpani 2026; Nooh 2026; Friedrichsen
  2025. Web tier. Cite from the B reports if the draft concedes them.
- Morales 2026 (MDPI); Lim & Lim 2026; Miura, Takahashi & Kubota 2026; Pan, Liu & Liu 2026:
  clinical opinion and review pieces.
- Tankelevitch et al. 2024 (10.1145/3613904.3642902); Parsons 2026; McCabe et al. 2024; Armstrong &
  Shah 2026 (MIT Industrial Performance Center).
- Search-only: Cabrall et al. 2019; Stapel et al. 2018; Greenlee et al. 2022; Passalacqua et al. 2025
  (10.1016/j.ijhcs.2025.103649). S2A names Greenlee with Harris and Figalová as contrasts for c4;
  `graf2025more` carries that contrast, and S2A holds their strain records.

**5h. SOURCE-cited works with no card and no load on a surviving gap.** Bogen & Rieke 2018; Doherty
2026; Gerlich 2025; Hanelt et al. 2026; Jiang, Hu & Li 2025; Meng et al. 2025; Microsoft 2025a and
2025b; Peñalver 2014; Seeling Smith 2026; Super 2013; Willison 2026; Yale Law Journal Forum 2020. Card
one only if the draft keeps its sentence.

**5i. Search-only hits for facets the gaps no longer lean on.** Parent-Rocheleau & Parker 2021;
Bowdler et al. 2025; Shao et al. 2024; Tang et al. 2023; Lee 2026 (NTWE); Lee, Yin et al. 2026;
Memmert et al. 2025; Ohde, Rost & Overgaard 2025; Koponen 2016; Zhou & Lu 2026; Tsamados et al. 2024.
S2A and S2B hold their records.

**5j. Unverified leads to watch.**
- The Relational Coordination Roundtable abstracts for 2024–2026 (heller.brandeis.edu 403). D4b calls
  them the main unverified risk to gap D. On BROWSER_LIST Tier 1.
- The West Virginia University evaluation that Capito et al. call ongoing; Seth & Edmondson 2026;
  the Abdullah et al. review (title only).

**5k. Late records: raw search files written while I worked.** Another process wrote
`search/F12.jsonl` (09:01), `search/F13.jsonl` (09:18) and `search/G.jsonl` (09:33) during this
session. I screened the titles in those three files and in `F11.jsonl` for a strain word together
with a supervision or coordination word and an AI word. Four hits appear in no gap report. No agent has read any of them;
each is a title from a keyword search.
- Dhiman 2026, "Verification Fatigue in Human-in-the-Loop Creative Review Pipelines", subtitled
  "Structured Checklists as a Countermeasure to Automation Bias in Brand-Asset Review" (SSRN,
  10.2139/ssrn.7479579): preprint, institution unknown (Rule 5). Promote on read: by its title it
  bears on gap A and tests a checklist as a lever.
- Miller 2026, "Adaptive Human Oversight for Maritime Agentic AI Systems: Balancing Operator Workload
  and Safety Through Risk-Aware Governance", *Applied Sciences* (10.3390/app16146903): oversight
  workload outside knowledge work.
- Bouha 2025, "Managing Cognitive Load for a Human-Centric AI Integration: Balancing Efficiency and
  Employee Well-Being in the Digital Workplace", IEEE ICTMOD (10.1109/ICTMOD66732.2025.11371942):
  conference paper.
- Xie 2025, "Beyond Procedural Compliance: Human Oversight as a Dimension of Well-being Efficacy in
  AI Governance" (arXiv 2512.13768): gap C retired.

The screen matches words in titles. It is not a reading of the roughly 1,000 records in those four
files, and the lead should decide whether they need a full pass.

## 6. Fetch plan for the 70 approved keys

The route is the best open-access route a gap or search file records. "Browser" means no agent could
reach the text and Roger or the lead must read it by hand; see `BROWSER_LIST.md`. "Add" marks a work
that needs the browser and is not yet on that list. A route from a search record ("srch") is an
address a database returned; no agent opened it.

| # | Key | Route |
|---|---|---|
| 1 | `grote2026taming` | Accepted manuscript: https://par.nsf.gov/servlets/purl/10571258 [F1:338]. Journal version: browser (Tier 1), for page numbers. |
| 2 | `li2026from` | Browser (Tier 1). DOI 10.1016/j.ssmqr.2026.100902; CC BY per Crossref, but ScienceDirect returned 403. |
| 3 | `zhang2026when` | Open: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1914119/full |
| 4 | `fan2026when` | DOI 10.1145/3772318.3791176; no publisher route recorded. The Consensus text is in the mirror. |
| 5 | `pisano2026dual` | Open proceedings PDF: https://www.sijmsima.it/wp-content/uploads/2026/07/SinergieSIMA-Conference-Proceedings-2026-2.pdf, pp. 659–675 [D3a:561]. |
| 6 | `farach2026scaffolding` | arXiv 2604.08678 |
| 7 | `klonek2026does` | DOI 10.1002/job.70000, "Open access" [D1:439]; no agent opened the publisher copy. |
| 8 | `dellacqua2026cybernetic` | Browser (Tier 1). DOI 10.1287/orsc.2025.20702; NBER w33641 and the HBS page returned 403. |
| 9 | `stoiacovici2026trusted` | PMC13762670 |
| 10 | `firth2026designing` | Publisher PDF at isedj.org; DOI 10.62273/MONF8056 |
| 11 | `zhou2026efficiency` | Browser; **add**. DOI 10.1080/10447318.2026.2688931 (tandfonline 403). |
| 12 | `kazienko2026artificial` | DOI 10.1109/mis.2026.3666685. Consensus holds an open copy; no address recorded. |
| 13 | `guo2026governance` | Zenodo record 19563035 (Vol. 1); Vol. 2 as D2b records it. Both in the mirror. |
| 14 | `ranganathan2026ai` | Licensed reprint: https://www.physicianleaders.org/articles/ai-doesnt-reduce-work-it-intensifies-it [D1:73-76]. hbr.org is paywalled; check quotations against it by hand. |
| 15 | `choi2026burnout` | Open page at cmr.berkeley.edu; hand-read (Tier 3). |
| 16 | `ho2026principal` | Browser (Tier 1). DOI 10.1177/00081256261470827; Crossref shows CC BY, SAGE returned 403. |
| 17 | `grisold2025guardrails` | Browser; **add**. DOI 10.25300/misq/2025/18058; no route recorded. |
| 18 | `jackson2026division` | Browser (Tier 2). DOI 10.1146/annurev-soc-031524-110734. |
| 19 | `sanmark2026evaluation` | PMC13354122 |
| 20 | `hinds2026work` | Open page: https://www.glean.com/work-ai-institute/reports/work-ai-index. Fetch the PDF too; no agent read it. |
| 21 | `leon2026governing` | DOI 10.1007/s11227-026-08760-7; Consensus returned passages; no publisher route recorded. Read the whole paper. |
| 22 | `liu2026first` | Browser; **add**. DOI 10.2139/ssrn.7309400 (SSRN 403). |
| 23 | `han2027cognitive` | Browser (Tier 1). DOI 10.1016/j.chb.2026.109154. |
| 24 | `yang2026fatigued` | Browser (Tier 1). DOI 10.1016/j.ijinfomgt.2025.103010. |
| 25 | `wang2026workplace` | PMC13603196 |
| 26 | `savolainen2026social` | DOI 10.1016/j.ssmph.2026.101945; no route recorded. |
| 27 | `liu2024artificial` | Open PDF at jamanetwork.com (srch); DOI 10.1001/jamanetworkopen.2024.48714. |
| 28 | `coker2026generative` | PMC13800057 |
| 29 | `afshar2025pragmatic` | PMC12858090 (srch); DOI 10.1056/aioa2500945. |
| 30 | `olson2025use` | Open PDF at jamanetwork.com (srch); DOI 10.1001/jamanetworkopen.2025.34976. |
| 31 | `lukac2025ambient` | Browser; **add**. DOI 10.1056/aioa2501000; no open route recorded. |
| 32 | `kemp2026how` | Open page: https://www.gallup.com/workplace/716585/ai-changing-employees-spend-time-work.aspx |
| 33 | `lu2026syncing` | Browser; **add**. DOI 10.5465/amr.2024.0546. |
| 34 | `srivastava2025organizational` | DOI 10.17705/1jais.00940; no route recorded. |
| 35 | `baygi2026generative` | DOI 10.1177/14761270251385456; Consensus returned passages; no address recorded. |
| 36 | `woolley2026generative` | DOI 10.1007/s41469-025-00199-z; Consensus returned passages; no address recorded. |
| 37 | `karunakaran2026experimentalist` | Browser; **add**. DOI 10.2139/ssrn.7088100 (SSRN 403). |
| 38 | `gera2026when` | Browser; **add**. DOI 10.1108/ijoa-06-2026-7275 (Consensus: blocked). |
| 39 | `adami2026cognitive` | DOI 10.1111/joop.70174; no route recorded. |
| 40 | `hall2006relationships` | DOI 10.1037/1076-8998.11.1.87; no route recorded. |
| 41 | `gittell2020impact` | DOI 10.1097/hmr.0000000000000192; no route recorded. |
| 42 | `yuan2025effects` | Open: https://www.mdpi.com/2076-3417/15/24/13222/htm |
| 43 | `kozuka2026when` | DOI 10.5465/amproc.2026.17571abstract; no route recorded. The abstract may be the whole published object. |
| 44 | `mukhopadhyay2026exploring` | DOI 10.1145/3772318.3791592; Consensus returned passages; no address recorded. |
| 45 | `marupudi2026hidden` | DOI 10.1177/10711813261475191; no route recorded. |
| 46 | `mese2026comparing` | DOI 10.1016/j.nepr.2026.104949; no route recorded. |
| 47 | `krzywdzinski2026how` | Open: https://link.springer.com/article/10.1007/s00146-025-02761-5 |
| 48 | `trimboli2026structured` | DOI 10.1080/14697017.2025.2603191; no route recorded. |
| 49 | `fang2026artificial` | Open at Frontiers; DOI 10.3389/fpsyg.2026.1922281 |
| 50 | `gong2026cognitive` | PMC13437520 |
| 51 | `klimaschewski2026artificial` | PMC13849051 |
| 52 | `wankhede2026systematic` | Open at Springer; DOI 10.1007/s44163-026-01855-3 |
| 53 | `feng2026from` | arXiv 2510.07435; version of record DOI 10.1145/3786581.3786934. |
| 54 | `warm2008vigilance` | Browser; **add**. DOI 10.1518/001872008x312152. |
| 55 | `endsley2023ironies` | Browser; **add**. DOI 10.1080/00140139.2023.2243404. |
| 56 | `pak2026genai` | Browser; **add**. DOI 10.1080/00140139.2026.2686284; not open access (Europe PMC). |
| 57 | `graf2025more` | DOI 10.1016/j.chbr.2025.100727; no route recorded. |
| 58 | `shemtob2026human` | Browser (Tier 2). DOI 10.1093/occmed/kqaf123. |
| 59 | `ajitha2026invisible` | Open at Frontiers; DOI 10.3389/fhumd.2026.2056109 |
| 60 | `kolbjornsrud2024designing` | DOI 10.1177/00081256231211020; D_STAKES searched for a repository copy and recorded none. Browser; **add**. |
| 61 | `trattner2026your` | Open page at cmr.berkeley.edu; hand-read (Tier 3). |
| 62 | `grimes2026blind` | Open page at cmr.berkeley.edu; hand-read (Tier 3). |
| 63 | `tripp2026supervisory` | Browser (Tier 2). DOI 10.2139/ssrn.6503239. |
| 64 | `coqueret2026from` | Browser (Tier 2). DOI 10.2139/ssrn.7743840. |
| 65 | `parker2022automation` | Open (srch): https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/apps.12241 |
| 66 | `song2026impact` | DOI 10.1287/isre.2024.1361; Consensus returned passages; no address recorded. |
| 67 | `liebscher2026workslop` | PsyArXiv, DOI 10.31234/osf.io/5f78h_v1 |
| 68 | `kim2024mental` | Open (srch): https://www.nature.com/articles/s41599-024-04018-w.pdf |
| 69 | `hogemann2025technostress` | Open at Frontiers (srch); DOI 10.3389/frai.2025.1728881 |
| 70 | `sakamoto2025translators` | Open PDF: https://www.iti.org.uk/asset/099555C6-D927-4380-B517DD0B844D2B13 |

Tally: 30 with an open route on record, 12 for the browser and already on `BROWSER_LIST.md`, 11 for
the browser and to add, and 17 with a DOI and no route on record. For those 17, try the DOI and the
repositories first; a block sends the work to the browser list. Nobody bypasses a paywall or a bot
wall.

Upgrades use the DOIs in section 2. `bedard2026` needs the browser (Tier 1): hbr.org is paywalled, and
the page saved as `M/d1data/aapl_when-using-ai-leads-to-brain-fry/page.html` is a "404 Not Found"
page, not a reprint.

## 7. Reference conflicts and flags

Where two files disagree I give both values. None is resolved here; each needs the source.

**On approved works**

1. **Savolainen et al. 2026, finding.** S2A: frequent AI use "was not associated with work
   exhaustion". S2B quotes "frequent AI use at work was associated with elevated exhaustion (B = 0·05
   …)" as a main effect [S2B:69-72, 599-601]. The stored abstract gives no main association; the
   B = 0·05 result is exploratory, among employees high in social comparison. S2B's quotation is cut
   short.
2. **Dell'Acqua: two works under one label.** The lab card `dellacqua2026` is "Navigating the jagged
   technological frontier" (10.1287/orsc.2025.21838). "The Cybernetic Teammate"
   (10.1287/orsc.2025.20702) has no card, yet S2B tags it `reg: dellacqua2026` [S2B:752].
3. **Cybernetic Teammate, fields.** n = 791 (journal abstract) against 776 (SSRN version; a Warwick
   page). D1 dates it 2026-06-12 with no volume; D2a gives 37(4), 1217–1242. The −0.233 and −0.235 SD
   figures come from a secondary page only [D1:396-397].
4. **"Li & Yan" or "Lu & Yan".** F1 and the search records give "Lu Li and Bei Yan"; D2b and the
   ledger print "Lu, L., & Yan, B."; S2B writes "Li and Yan". Same DOI, 10.5465/amr.2024.0546.
5. **Bedard et al. 2026.** (a) SOURCE has 33% higher decision fatigue and 39% higher turnover intent;
   Fortune has 12% more mental fatigue, 19% more information overload and 34% against 25% intending
   to leave [D_STAKES:163-171]. The lima card quotes both sets. (b) The registry marks the lima card
   full_text; A1, D1, D_STAKES, E1–E3 and BROWSER_LIST treat the body as unread. (c) E1 has "workers
   at large companies", E2 "full-time US workers". (d) E1 could not tell whether the team finding was
   measured; E2 says four secondary accounts state it as a survey finding.
6. **Grote, Parker & Crowston.** Year 2024 in the search records (online), 2026 in Crossref (print).
   One search record spells "Control-Acountability". BROWSER_LIST says "read in selected passages
   only"; F1 read the accepted manuscript in full.
7. **Klonek & Parker.** The reports cite it as 2025 (online 2025-06-23); Crossref gives 47(8), print
   October 2026, the issue that also holds Ulfert et al. 2026. I keyed it by issue year.
8. **Parker & Grote.** 2020 in F1 and the search records (online); 2022 in B1 (print, 71(4)).
9. **Kolbjørnsrud.** 2023 in D_STAKES and S2B's text (online 2023-11-30); the CMR page dates issue
   66(2) February 2024. I keyed it by issue year.
10. **Issue years not in the files.** Baygi & Huysman (*Strategic Organization* 24(2), cited as 2025);
    Woolley (*Journal of Organization Design* 15(1), cited as 2025); Krzywdzinski et al. (*AI &
    Society* 41(4), cited as 2025). An extractor found items dated 2025 and 2026 in the same volumes.
    Keys may shift by a year.
11. **Han, CHB 186, 109154.** Crossref dates the issue 2027-01; BROWSER_LIST writes "2026/27".
12. **León 2026.** "León" in most places, "Leon, Maikel" in Crossref. Only D2a gives 82(12). D1
    treats the approval rules as the tested lever; D2a says they are bundled with output filters.
13. **Farach et al. 2026.** Dated 2026-04-09 in D1 and 19 Apr 2026 (v2) in D2a and D3a. The employer
    is "a Fortune 500 retailer" in D1 and D2a and "Gap Inc." in D3a.
14. **Pisano et al. 2026.** Author order differs between the paper and OpenAIRE. Sample: 330 before,
    291 after, 289 or 290 per model. Consensus labels it non-randomized; the abstract says "randomly
    assigned". An extractor noted that Table 2's "n = 226, 51.36%" does not fit a base of 291.
15. **Workslop prevalence.** 40% of 1,150 (BetterUp page), 41% of 1,150 (HBR, January 2026, via D1),
    38% of 962 (Liebscher preprint) [D_STAKES:63-66].
16. **Feng, Afroz & Sarma.** Proceedings in A1 and A3; an arXiv preprint in A2.
17. **Kozuka 2026.** A1 and D1 read the abstract; A3 and D3a list it as title only. C1 lists it as
    peer-reviewed; F1 as a conference abstract.
18. **Glean (Hinds et al.).** "Grey" in A1, "Vendor" in A_STAKES. The page hash differs between the
    two fetches. The release date (10 June 2026) is unverified.
19. **Afshar et al.** Second author "Ryan" in D1, "Ryan Baumann" in D2a.
20. **Shemtob et al.** "2026, January 6" (C1) against Europe PMC 2026-03-01 (C2). "Job descriptions"
    is The Register's paraphrase (C1); "built into roles" is the sentence C2 quotes. No agent read a
    raw copy. B1 says paywall; B2 says a 403 bot wall.
21. **Coqueret (SSRN).** B1 and B3 quote the abstract's note on AI-assisted production; B2 lists it
    as unverified. The posting date is unconfirmed. B1 did not find the French original; B2 read it.
22. **Tripp.** "J. F.", "John F." and Crossref's "Tripp, John"; a title variant ending "into
    Cognitive Supervision" is unconfirmed.
23. **Ho & Yeung.** "Catherine Yeung" in the database records; "Catherine W. M. Yeung" on the CMR
    page (S2B). C1's zero-passage queries cannot show that the article ignores strain, because
    Consensus holds no text for it [C2:341].
24. **Kemp (Gallup).** Unverified and unfetched in A2; fetched and read in A_STAKES.
25. **Coker et al.** The quoted b = −0.061, SE = 0.038 and "p < 0.05" do not agree (an extractor's
    arithmetic note; no report flags it).
26. **SOURCE's own references.** Högemann et al. 2025 and Kim (& Lee) 2024 are cited in SOURCE with
    wrong titles, authors or DOIs (FACETS R1, R2). The cards should carry the Crossref versions and
    the mismatch.
27. **CMR Insights pages and robots.txt.** F1 reports that cmr.berkeley.edu disallows named Anthropic
    clients, and deleted its copy unread [F1:420]. Other rounds fetched those pages. Until the lead
    rules, treat `choi2026burnout`, `trattner2026your` and `grimes2026blind` as hand-read items.
    Choi et al. also cites "McBride, 2024" with no matching reference (BROWSER_LIST).

**On logged works**

28. **Jovanovic 2026.** DOI zenodo.20309159 (C1) against zenodo.20309158 (F1). Mantzios 2026 shows the
    same kind of split (C1 against C2).
29. **García et al. 2024.** D1 gives utilization and response time as outcomes; D2a quotes work
    exhaustion scores.
30. **Smaller differences.** Krakowski et al.: 2025 in the search record, 2026 with 72(1) in D2a. Tsai
    & Su (D1) against Su & Tsai (Consensus). Kooa, Koo & Chung: names as Crossref lists them. Gruda &
    Aeon: first names differ between the byline and another page's list. House et al.: 2021 against
    2022. Faas et al. (IUI): 2026 against 2025. Workday: "37%" in a search summary against "Nearly
    40%" in the release. Tafvelin et al. 2026: two DOIs.

## 8. Checks I ran, and what I did not check

I ran each check with a read-only script on 18 Dec 2026, after the last edit to sections 1 to 7.
Every check compares this file with the library files. None compares it with a source work.

| Check | Result |
|---|---|
| Approved keys | 70 entries, ranked 1 to 70, no key repeated. None exists in `registry.tsv`. |
| Entry fields | All 70 entries carry Ref, Tier, Depth, Copy, Facets and Why. |
| Upgrades | 22 keys; all 22 exist in `registry.tsv`. |
| Pointers | 134 keys, none repeated, all in `registry.tsv`, none also listed as an upgrade. |
| Identifiers | 142 DOIs, 18 other identifiers (PMC, arXiv, NBER) and 41 web addresses. Each occurs in a gap report, a search file, the notes, the ledger, `BROWSER_LIST.md`, `FACETS.md`, `CITED_WORKS.md` or the registry. |
| Locators | 196 locators; each falls inside the line range of the file it names. In section 1, each entry has a locator whose lines name the work; 121 of the 142 locators there name the work within five lines. |
| Quotations | 179 quoted strings of 12 or more characters. 163 match a library file character for character. Nine match once punctuation is folded (a nested quotation and titles I re-punctuated). Four are registry titles with capitals restored. Three are my own label or the "404 Not Found" page title I saw in the mirror. |
| Names | Every capitalised name in sections 2 and 4 to 7 occurs in a library file. |
| Strain table | 38 rows; each key is approved in section 1. |
| Fetch plan | 70 rows in the order of section 1: 30 open, 12 on the browser list, 11 to add to it, 17 with no route recorded. |
| Files written | I wrote `triage/DECISIONS.md` and nothing else under the library. No card, no manuscript prose, no commit, no push. |

**What changed under me.** Four library files changed during the session (it began at 09:01:28), and
I did not write them: `search/F12.jsonl` (09:01:38), `search/F13.jsonl` (09:18), `search/G.jsonl` and
`SEARCH_LOG.md` (09:33). No gap report, ledger or notes file changed after I started, so the locators
stand. Section 5k covers the late records.

**What I did not check.**
- No reference, quotation or number was checked against the work it comes from. Sections 1 and 4
  repeat what a gap or search agent recorded.
- I did not re-open every locator. The range check and the name check above are mechanical.
- The count of works in section 5 is a hand count.
- I resolved none of the conflicts in section 7.

**Three rulings for the lead.**
1. `guo2026governance` is approved against FACETS Rule 5: a preprint whose author names no
   institution. I approved it because the ledger treats it as the nearest statement of the gap D
   argument, and the draft must answer it. Overrule if Rule 5 should hold.
2. `liu2026first` and `liebscher2026workslop` are preprints. Confirm a named institution at fetch, or
   they fall back to leads.
3. Conflict 27: whether pages on cmr.berkeley.edu may be fetched by an agent at all, or only read by
   hand.
