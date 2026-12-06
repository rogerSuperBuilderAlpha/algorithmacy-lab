# Triage, run 7, part B: F24

> **[Drafted by Claude (Opus subagent), 2026-12-04 09:35 EST; run `dxda-lib-2026-12e`, stage S2 triage, facet F24
> only.]** This note ranks candidates for cards. It holds no card prose and no manuscript prose. Every work below
> came back today as a record: a line of `search/F24.jsonl`, a Consensus row in `SEARCH_LOG.md` ("Run 7 …
> Consensus legs", row F23/F24), or a Crossref or arXiv API lookup I ran today. I list nothing from memory.
> "Abstract only" means I read the abstract in that record and nothing else. Words in quotation marks are the
> abstract's unless another locator follows them. Where Crossref carried no abstract I say "record only" and make
> no claim about the finding; the rival column then rests on the title alone and is marked [unconfirmed]. What a
> rival "covers" or "leaves" is my reading of an abstract or title against PAPER_v3, and is marked so. I downloaded
> no PDF and passed no bot check. I checked each proposed key and each DOI against
> `~/iit-playground/dxd_animation_local/registry.tsv` and against `cards/`; none of the 14 ranked keys collides, and
> none is a key that `triage/RUN7_A.md` proposes. A work held at full_text depth in any lab library is a pointer and
> sits in the pointer list.

Run `dxda-lib-2026-12e` · date 2026-12-04 · stage S2 triage · drafted by Claude.

**Counts.** `search/F24.jsonl` holds 295 lines (Crossref 160, arXiv 75, Semantic Scholar 60) from the eight
**Queries:** bullets in `FACETS_7_A.md`, F24; 290 have distinct ids. Nine lines already carry an `in_registry`
key. By title, about half the 290 are on topic; the rest are noise (dark-energy surveys, the folk theorem in game
theory, school principals, health-literacy peer reviews, and 19 front-matter and chapter records of one Princeton
book). Of the facet's named new-card targets, the jsonl holds Cain, Loewenstein & Moore 2005 (and its SSRN and
working-paper versions), Inderst & Ottaviani 2012 (both papers), the Ben-Shahar & Schneider 2014 book and its
chapters, and Jarrahi & Sutherland 2019. Loewenstein, Cain & Sah 2011 and Bernheim & Whinston 1986 came from the
`[R: id]` anchors. I also ran 25 Crossref DOI lookups, 1 Crossref bibliographic query, 2 arXiv id lookups (11
ids) and 11 arXiv searches for conflicted LLM intermediaries and advertising disclosure. The ranked table has 14
rows: 12 card, 2 card-if-room. The upgrade table has 3 rows. The pointer list names 46 registry keys.

**Failures.**

- OpenAlex returned HTTP 429 on all 8 F24 queries (`SEARCH_LOG.md`, "F24 — API searches, 2026-12-04"). I did not
  use it for lookups, per the brief. **Known gap:** a rerun after 00:15 GMT on 2026-12-05 will add hits; this note
  does not wait for it. It is in "Open items" below.
- Semantic Scholar returned HTTP 429 on 5 of the 8 queries. Only "failure of mandated disclosure consumer",
  "common agency multiple principals intermediary" and "commissions kickbacks financial advice consumer
  protection" returned results (20 hits each). The facet's four HCI and communication queries (dark patterns,
  algorithmic competencies, folk theories, literacy scales) therefore rest on Crossref and arXiv alone.
- Scholar Gateway returned `ACCESS_DENIED` on the F24 query (lead's log). Not retried.
- Consensus ran no F24-only query; the one shared row (F23/F24, order effects in LLM recommendations) is the only
  Consensus input.
- Crossref carries no abstract for 9 of the 15 rows in the two tables below that have a Crossref record (Cain et al. 2005 and 2011, Sah 2019,
  Inderst & Ottaviani's JFE paper, Pe'er & Shilian, Lacko & Pappalardo, Park & Roy, Bernheim & Whinston,
  Hargittai et al.). Those rows are "record only", or quote a held lab card with its locator.
- One identifier mismatch. Semantic Scholar lists 10.2139/SSRN.2462818 as "Less Than I Wanted To Know: Why Do
  Ben-Shahar and Schneider Attack Only 'Mandated' Disclosure?"; Crossref resolves the same DOI to Radin, M. J.
  (2014), "Dismissing Disclosure?". I list it only in Reserve, under the Crossref record.
- The held research-library note for Bernheim & Whinston (`bernheimwhinston1986`, abstract_only) says its argument
  was "reconstructed from working knowledge of the article" (note header, "Source read"). Its account of the paper
  is therefore not a source for anything here, and I quote none of it.
- I read no paper in full.

**Check run on this note.** The 25 Crossref DOIs and 11 arXiv ids resolved today. For each row I compared first
author, year and title with the record. I then searched for each of the 39 quoted passages in this note (every
quotation except titles and single terms), after normalising quotation marks, dashes, HTML entities and case, in
the Crossref JSON and arXiv Atom fetched today, the Hargittai monograph card, the Bernheim & Whinston research note
and `PAPER_v3.md`. All 39 matched. The check shows that each quotation is in a record. It does not show that an
abstract is a fair account of its paper.

The queries and anchors for this facet are in `FACETS_7_A.md`, F24. The query rows are in `SEARCH_LOG.md` under
"Run 7 (`dxda-lib-2026-12e`), Consensus legs" and "F24 — API searches, 2026-12-04".

## F24 Rival accounts (c3, m5, m6, p2, p4)

The papers claim that deciding through an intermediary that serves another party is opaque, co-optive and
irreducibly triadic (c3, m6), and that the design response is to stage and label determinations (P2a, P2b) and to
bound and cue rule changes (P4). PAPER_v3 §2 already concedes that the triad "has been described before" and
claims only "an account of what the structure asks of the person". The column **rival covers / leaves room** reads
each row against that line. *Covers* means the rival already explains the claim the row is tagged with; *partly
covers* means it explains the structure or the failure but not the remedy; *leaves room* means its result leaves
the paper's claim standing or supports it. The ranking puts the conflict-of-interest disclosure studies first,
because they are the strongest rival to P2a, then the commission and common-agency models of the triad, then the
mandated-disclosure critique and its counter-evidence, then the recent LLM-advertising work, then the literacy
dispute in §7.5.

| rank | proposed key | full citation, as the record gives it | DOI or arXiv id | tags | what the abstract says | rival covers / partly covers / leaves room (my reading) | OA status and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `cain2005dirt` | Cain, D. M., Loewenstein, G., & Moore, D. A. (2005). The Dirt on Coming Clean: Perverse Effects of Disclosing Conflicts of Interest. *The Journal of Legal Studies, 34*(1), 1–25. | 10.1086/426699 | p2, c3 | Record only. Row 2's abstract reviews the authors' "published and ongoing research" without naming studies. | **Partly covers** P2a [unconfirmed until read]: the title says disclosing an adviser's conflict has perverse effects, which is the case against a label saying "the retailer paid". **Leaves room:** the disclosure in the title is of an adviser's standing conflict, not a per-item label of whose interest placed which determination, and P2a's false-label arm is not its question. The primary source for the strongest rival to P2a. | Chicago, paywalled [unconfirmed]; SSRN version 10.2139/ssrn.480121 is in the jsonl (free SSRN copy likely [unconfirmed]); Bentley JSTOR likely | card |
| 2 | `loewenstein2011limits` | Loewenstein, G., Cain, D. M., & Sah, S. (2011). The Limits of Transparency: Pitfalls and Potential of Disclosing Conflicts of Interest. *American Economic Review, 101*(3), 423–428. | 10.1257/aer.101.3.423 | p2, c3 | Disclosure has "unintended consequences, helping conflicted advisors and harming their advisees": "advisors feel comfortable giving more biased advice, but advisees do not properly adjust for this"; disclosure also "increases pressure on advisees to comply with advice" (abstract). It also examines "policy interventions aimed at reducing these unintended consequences". | **Partly covers** P2a. The abstract names two mechanisms by which a label can hurt the person it is meant to protect: the interested party relaxes, and the person feels pressed to comply. P2a predicts the disclosing label helps; this predicts it can hurt. **Leaves room:** the remedies the abstract mentions are unnamed in it, and staging (one determination at a time) is not among the treatments it describes. Abstract only. | AEA, P&P issue; paywalled [unconfirmed]; Bentley likely | card |
| 3 | `sah2019understanding` | Sah, S. (2019). Understanding the (perverse) effects of disclosing conflicts of interest: A direct replication study. *Journal of Economic Psychology, 75*, Article 102118. | 10.1016/j.joep.2018.10.010 | p2 | Record only. | [unconfirmed]. The title says it directly replicates the perverse-effect result; whether the effect held is not in the record. The card is needed to know how much weight rows 1–2 bear. | Elsevier; Bentley subscription likely | card |
| 4 | `inderst2012competition` | Inderst, R., & Ottaviani, M. (2012). Competition through Commissions and Kickbacks. *American Economic Review, 102*(2), 780–809. | 10.1257/aer.102.2.780 | c3, m6, p2 | Consumers "rely on the advice of intermediaries"; "Product providers, in turn, compete to influence the intermediaries' advice through hidden kickbacks or disclosed commissions". The model shows "when commonly adopted policies such as mandatory disclosure and caps on commissions have unintended welfare consequences" (abstract). | **Covers** the structure of c3 and m6: buyer, seller and an intermediary paid by the seller, with diverging interests, is modelled. **Partly covers** P2a: disclosure of the commission is a policy in the model and can backfire. **Leaves room:** the abstract states welfare results for markets; it says nothing about what the consumer perceives or does during one decision, which is the paper's claim (§2, "what the structure asks of the person"). Abstract only. | AEA; paywalled [unconfirmed]; Bentley likely | card |
| 5 | `benshahar2014more` | Ben-Shahar, O., & Schneider, C. E. (2014). *More Than You Wanted to Know: The Failure of Mandated Disclosure*. Princeton University Press. (Card chapter 4, "'Whatever': The Psychology of Mandated Disclosure", pp. 59–78, 10.1515/9781400850389-005.) | 10.23943/princeton/9780691161709.001.0001 | p2, c3 | "This book surveys the evidence and finds that mandated disclosure rarely works." "Most people make choices by stripping information away, not layering it on." Nor can it be fixed "by simpler forms in plainer English, since complex things cannot be made simple by better writing" (abstract). | **Partly covers** P2a. The book's claim that simplification does not rescue disclosure is aimed at the defence the paper would make (a short label, not a long form). **Leaves room:** the abstract's cases are mandated forms read before a transaction (terms, consent forms, mortgage papers); a label attached to each determination as it is shown is not among them, and the book does not test it. The held 2011 article (`benshahar2011failure`) remains the pointer for the argument; the card is for chapter 4's psychology. Abstract only. | Princeton; JSTOR chapter records 10.2307/j.ctt5hhrqj.* in the jsonl; Bentley JSTOR access likely [unconfirmed] | card |
| 6 | `qin2026when` | Qin, H., Lin, M., & Zhang, H. (2026). When AI Advertises: How Advertising Disclosure Shapes Users' Trust in Generative AI. *SSRN Electronic Journal* (posted content). | 10.2139/ssrn.6469218 | p2, c3 | "advertising disclosure can undermine users' trust by reducing perceived AI neutrality", and "this negative effect depends on the disclosure format": attached to the product the user sought, it reduces trust in the system and the product; attached to a non-target product after an organic recommendation, it "does not significantly diminish trust in the AI model overall". Three laboratory experiments (abstract). | **Leaves room, with a cost.** Where a label sits changes what it does, which is the staging claim behind P2a. The outcome is trust, not attribution accuracy or choice, so it does not test P2a's fail condition. It adds the operator's motive against labelling (trust loss), which bears on §7.5's remark that remedies depend on the operator. Working paper. Abstract only. | SSRN, free download likely [unconfirmed] | card |
| 7 | `inderst2012how` | Inderst, R., & Ottaviani, M. (2012). How (not) to pay for advice: A framework for consumer financial protection. *Journal of Financial Economics, 105*(2), 393–411. | 10.1016/j.jfineco.2012.01.006 | c3, m6, p2 | Record only. | [unconfirmed]; the title frames commission-paid advice as a consumer-protection design problem. The facet's named target (`FACETS_7_A.md`, priority 2); ranked below row 4 only because row 4's abstract already states the model's disclosure result. | Elsevier; Bentley subscription likely | card |
| 8 | `cain2011when` | Cain, D. M., Loewenstein, G., & Moore, D. A. (2011). When Sunlight Fails to Disinfect: Understanding the Perverse Effects of Disclosing Conflicts of Interest. *Journal of Consumer Research, 37*(5), 836–857. | 10.1086/656252 | p2 | Record only. | [unconfirmed]; the title promises the mechanism behind row 1. Partly covers P2a for the same reason as row 1. | OUP; paywalled [unconfirmed]; Bentley likely | card |
| 9 | `peer2021improving` | Pe'er, E., & Shilian, D. (2021). Improving Consumers' Ability to Detect Native Advertising Using Identified Disclosure. *SSRN Electronic Journal*. | 10.2139/ssrn.3782578 | p2 | Record only (Crossref; Semantic Scholar hit in the jsonl). | **Leaves room** by title [unconfirmed]: a disclosure that identifies the sponsor improves detection of native advertising. That is the shape of P2a's "disclosing label" against a "bare label", and the nearest record found today to a test of it outside LLMs. | SSRN, free download likely [unconfirmed] | card |
| 10 | `lacko2010failure` | Lacko, J. M., & Pappalardo, J. K. (2010). The Failure and Promise of Mandated Consumer Mortgage Disclosures: Evidence from Qualitative Interviews and a Controlled Experiment with Mortgage Borrowers. *American Economic Review, 100*(2), 516–521. | 10.1257/aer.100.2.516 | p2 | Record only. | **Partly covers / leaves room** by title [unconfirmed]: "failure and promise" and "controlled experiment" suggest a test in which redesigned disclosure did better than the mandated one. If so, it is the counter-case to row 5 that the paper would cite. | AEA, P&P issue; paywalled [unconfirmed]; Bentley likely | card |
| 11 | `hong2026user` | Hong, D., Zheng, K., Li, Q., Zhang, J., Jiang, J., & Wang, H. (2026). The User Asks, Platforms Compete: How Agentic Recommendation Markets Take Shape. arXiv:2607.25253v2. | arXiv:2607.25253 | c3, m6, p4 | In controlled LLM-based experiments, "selectively positive explanations occupy 73--78% of first-ranked positions"; when the user agent relates platforms' actions to later user feedback, "this share falls to 36--41%, while the chance of a user purchasing the relevant item increases" (arXiv abstract). | **Leaves room.** Platforms competing to influence a user's agent is the co-optive triad in an agentic market, and feedback over rounds changing the result bears on P4's tracking of rule change. The agents and users are simulated, so it says nothing about people. Not to be confused with `hong2026` in the lima and research libraries (a different paper, 10.1177/20539517261449362). Abstract only. | OA, arXiv | card |
| 12 | `park2026awareness` | Park, C. S., & Roy, S. (2026). Awareness without agency: Algorithmic literacy, affective fatigue, and the limits of algorithmic resistance on social media. *Atlantic Journal of Communication*, advance online publication, 1–19. | 10.1080/15456870.2026.2766888 | c3, m3 | Record only. | **Leaves room** by title [unconfirmed]: awareness without agency is close to algorithmacy's premise that knowing the algorithm leaves a person no better off (PAPER §2, §7.5). It would be evidence on the paper's side of the literacy dispute that §7.5 says the model inherits. Published 22 Nov 2026 per Crossref. | T&F; paywalled [unconfirmed]; Bentley likely | card |
| 13 | `filabi2026ai` | Filabi, A., Duffy, S., & Parrish, S. (2026). AI for financial advice: mitigating conflicts of interest when steering consumers. *Journal of Financial Regulation and Compliance, 34*(4), 659–676. | 10.1108/jfrc-06-2025-0151 | c3, p2 | Investor-facing technologies "may fall outside the US regulatory definition of financial advice or recommendation because they are designed to work in the background by nudging or influencing action"; the authors introduce "steering" and propose "A protocol that evaluates disclosure of conflicts of interest" (abstract). Desk research. | **Partly covers** c3: an AI that steers for an interested party while falling outside "advice" is named, in regulatory terms. **Leaves room:** no user test; its remedy is a disclosure protocol, which rows 1–5 put in doubt. It bears on §7.5's route of "regulation of disclosure". Abstract only. | Emerald; paywalled [unconfirmed]; Bentley likely | card if room |
| 14 | `kim2026adknob` | Kim, W. J., Keum, S., Jeon, J., Ha, S., Son, S., & Yoon, S. (2026). AdKnob: Ad Intensity Control and Labeling for LLM-Native Advertising. arXiv:2611.00822v1. | arXiv:2611.00822 | p2, c3 | The framework addresses "controlling ad intensity -- how prominently advertising content appears" and "ad labeling -- identifying which segments of the generated text constitute advertising", with labels found by "an attention rollout-based attribution mechanism" (arXiv abstract). | **Leaves room.** Operators are building segment-level ad labels inside generated text, which is P2a's label at the grain the paper asks for; and the labeller is the operator, which is §7.1's third point. A systems paper: it reports labelling accuracy and evaluator preference, not user attribution or choice. Abstract only. | OA, arXiv | card if room |

Key notes: row 5's key is for the book; if only chapter 4 is read, the card should name the chapter DOI. Row 11's
key adds the first title word to avoid confusion with the held `hong2026`.

### Upgrades (held in a lab library at abstract or note depth, not full text)

| rank | proposed key | full citation, as the record gives it | DOI | tags | what it found (abstract, or the held card with its locator) | rival covers / leaves room (my reading) | held now, and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| U1 | `bernheim1986common` (research `bernheimwhinston1986`) | Bernheim, B. D., & Whinston, M. D. (1986). Common Agency. *Econometrica, 54*(4), 923–942. (Crossref gives the first page only, "923"; the end page is from `FACETS_7_A.md` and the held note [unconfirmed].) | 10.2307/1912844 | c3, m6 | Record only. The held note's account was reconstructed from memory (see Failures) and is not used. | **Covers** the structure, by title and standing [unconfirmed until read]: one agent serving several principals is the formal model of the triad, and §2 concedes as much. **Leaves room** for what the structure asks of the person, which a model of principals' contracts does not address. The card must say what the paper shows, from the paper. | research, abstract_only (metadata only in fact); JSTOR, Bentley access likely [unconfirmed] | upgrade (first) |
| U2 | `luguri2021shining` (research `luguristrahilevitz2021`) | Luguri, J., & Strahilevitz, L. J. (2021). Shining a Light on Dark Patterns. *Journal of Legal Analysis, 13*(1), 43–109. | 10.1093/jla/laaa006 | c3, m5, p2 | Two large experiments with representative US samples: users exposed to mild dark patterns "were more than twice as likely to sign up for a dubious service", aggressive ones "almost four times as likely"; "Hidden information, trick question, and obstruction strategies were particularly likely to manipulate consumers successfully" (abstract). | **Covers** the steering half of c3: an interface built to move choice against the user's interest is measured, and it works. **Leaves room:** the dark pattern is fixed at design time on a site; the paper's operator changes the rule for its own reasons and binds a counterpart, which the abstract does not touch (my reading, consistent with `FACETS_7_A.md` F24 item 1). "Hidden information" working best is evidence for the opacity row. Abstract only. | research, abstract_only; OA, CC BY-NC 4.0 (Crossref licence field) | upgrade |
| U3 | `hargittai2020black` (monograph `hargittai2020black`) | Hargittai, E., Gruber, J., Djukaric, T., Fuchs, J., & Brombach, L. (2020). Black box measures? How to study people's algorithm skills. *Information, Communication & Society, 23*(5), 764–775. | 10.1080/1369118x.2020.1713846 | c3, m3 | Crossref: record only. The monograph card (`hargittai2020black.md`, "Loci", from the OpenAlex abstract) quotes: "there is no known ground truth given that details about algorithms are proprietary and rarely made public". | **Leaves room.** If algorithm skills lack a ground truth because the rules are proprietary, scales of algorithmic literacy (the rival in §7.5) measure something other than knowledge of the rule. That supports the paper's side of the dispute. The card that holds it is abstract-level and says the article's blueprint is unread. | monograph and lima, abstract; T&F, not OA per the monograph card, which logs a bot check and a Cloudflare challenge on the free routes | upgrade |

**Reserve (not ranked; record only unless stated).** Bucher (2017), 10.1080/1369118x.2016.1154086, "The
algorithmic imaginary", held at abstract depth in monograph, coordsov and lima and as "verified" metadata in dial:
`FACETS_7_A.md` asks for it as an upgrade, and it is the fourth upgrade I could not fit (Open items 3). Loewenstein,
Sunstein & Golman (2014) is held full text (pointer list); its abstract says "limited attention, motivated
attention, and biased assessments of probability on the part of information recipients can significantly diminish,
or even reverse, the intended effects of disclosure requirements". Bernheim & Whinston (1986), "Menu Auctions,
Resource Allocation, and Economic Influence", *QJE* 101(1), 10.2307/1884639. Radin (2014), "Dismissing
Disclosure?", 10.2139/ssrn.2462818 (see the mismatch in Failures), and Marotta-Wurgler (2014), "Even *More Than You
Wanted to Know* About the Failures of Disclosure", 10.1093/jrls/jlu018: two replies to Ben-Shahar & Schneider that a
row 5 card should check. Mietzner & Molterer (2017), 10.2139/ssrn.3046225: "professional advice is no guarantee of
a suitable match between investments and individual savings targets" (abstract). Sokolinski (2019), trail
commissions natural experiment, 10.2139/ssrn.3399000. Common agency with informed principals, 10.1016/j.jet.2015.01.018
(Crossref and Semantic Scholar hits; author not fetched). Yin, Vardi & Choudhary (2026), *PNAS Nexus* 5(8),
10.1093/pnasnexus/pgag246 (Consensus row F23/F24): "order effects can lead models to select strictly inferior
options" (abstract); it is about the intermediary's own choices and serves F23 or P0 more than F24. Meguellati et al.
(2025), arXiv:2512.03373: LLM-written ads achieved "a 59.1% preference rate" over human ads (arXiv abstract); about
ad content, not an intermediary. Lin et al. (2026), AdSteer, arXiv:2611.04147, a decoding-time method for "making
sponsored content a natural part of the response" (arXiv abstract); with row 14, evidence that operators build
unlabelled and labelled native ads alike. Pandey (2026), arXiv:2602.18445, a dark-pattern detector. Zard (2023),
arXiv:2401.00205, an analytic account of manipulation via behavioural advertising. Wadi & Ma (2026b),
arXiv:2608.22697, which `RUN7_A.md` holds in its reserve: "lower-ranked listings are less likely to be inspected,
although the effect is smaller for AI agents" (arXiv abstract).

## Pointers (already in the registry at full text, or carded here)

Depth is the registry's `read_depth` today. Where a work is held in several libraries I give the full-text holding.

**Dark patterns and manipulation.** `mathur2019dark` (dxdfound, full_text; also research `mathur2019`, full_text);
`gray2018dark` (dxdfound, full_text; designeth `gray2018`, full_text). Held below full text, not upgraded here:
`susser2019` (research, abstract_only), `narayanan2020` (research, abstract_only).

**Disclosure.** `benshahar2011failure` (dxdfound, full_text); `loewenstein2014disclosure` (dxdfound, full_text;
not named in `FACETS_7_A.md`, and the nearest held review of rows 1–3); `seira2017are` ("are information disclosures
effective", dxdfound, full_text); `beshears2017does` (dxdfound, full_text); `ho2012fudging` (dxdfound, full_text);
`dranove2010quality` (dxdfound, full_text). Carded here and cited in PAPER_v3: `eisend2020meta`,
`rauchfleisch2026toward`, `knor2026determinants`, `schilke2025transparency`, `manzini2024should`,
`weinmann2016digital` (all dxda, full_text).

**Conflicted LLM intermediaries.** `salvi2026` (research, full_text; arXiv:2604.04263): "Explicit "Sponsored"
labels do not significantly reduce persuasion, and instructing the model to conceal its intent makes its influence
nearly invisible (detection accuracy < 10%)" (arXiv abstract). This is the most direct record today against P2a's
bare label. `wadi2026whom` (dxda, full_text; arXiv:2609.17989): "stricter disclosure wording ("Sponsored" vs.
"Promoted") fails to eliminate" sponsorship bias in the agents (arXiv abstract). `tang2025ads` (dxda, full_text;
10.1145/3770640, arXiv:2409.15436): "participants struggled to detect ads, and even preferred LLM responses with
hidden advertisements" (arXiv abstract). `wu2026ads` (dxda, full_text; arXiv:2604.08525): "A majority of LLMs
forsake user welfare for company incentives" (arXiv abstract). `allouah2026what` (dxdfound, full_text). The arXiv
searches for disclosure in LLM advertising returned these four held works and row 6, 14 and reserve items; I found no
other user study of ad labels in LLM replies in Crossref or arXiv today (OpenAlex and Semantic Scholar not
searched).

**Algorithmic management and competencies.** `kellogg2020algorithms` (monograph and dxdfound, full_text);
`rahman2021invisible` (monograph, full_text; research and lima `rahman2021`, full_text); `jarrahi2019algorithmic`
(monograph, full_text); `jarrahi2021algorithmic` (monograph, full_text); `alacovska2025algorithmic` (coordsov,
"full"; jsonl hit "Algorithmic Paranoia"). Held below full text: `lizhaocaoyang2025` (research, abstract_only;
jsonl hit on algorithmic transparency and gig-worker disengagement), `kumarnarayanan2026` (research,
author_manuscript; jsonl hit arXiv:2606.19975).

**Folk theories.** `eslami2016first`, `rader2015understanding`, `devito2017algorithms`, `devito2018how`,
`siles2020folk`, `cotter2019playing`, `ytrearne2021folk` (all monograph, full_text; `ytrearne2021folk` is
10.1177/0163443720972314, a jsonl hit). Held below full text: `lin2025oscillation` (hospitality, abstract; jsonl hit
on Douyin resistance), `perry-ammari-2026-navigating-algorithmic-opacity` (dial, preprint-only; jsonl hit
arXiv:2602.07312).

**Literacy and awareness.** `oeldorfhirsch2023what` (dxdfound, full_text); carded here: `dogruel2021development`,
`zarouali2021recommended`, `cotter2022practical`, `devito2021adaptive` (dxda, full_text); `siles2019mutual` (dxda,
abstract).

**What the search says.** Each rival covers part of the claim. The triad's structure is modelled: Inderst &
Ottaviani model sellers paying an intermediary to steer advice, and common agency is the general form. The steering
is measured: Luguri & Strahilevitz found dark patterns doubled or quadrupled sign-ups. What the rivals leave is the
person during one decision, which is where PAPER §2 already stakes the claim. The rival that cuts deepest is the
disclosure literature, and it cuts at P2a. Loewenstein, Cain & Sah say disclosure can make advisers more biased and
advisees more compliant, and Ben-Shahar & Schneider say simpler forms do not rescue disclosure. Among the held LLM
works, `salvi2026` and `wadi2026whom` found that "Sponsored" labels did not remove the effect. On the other side are
Qin et al. (placement of the label changes its effect), Pe'er & Shilian and Lacko & Pappalardo (by title, better
disclosure can work), and the held Rauchfleisch & Jungherr result that PAPER P2a already cites. Read together, the
records support the paper's narrowing of P2a: a bare label is not enough, and whether a label that says whose
interest placed an item does better is open. The algorithmic-competencies rival (Jarrahi & Sutherland) is held in
full and was not re-searched; whether its competencies overlap the paper's three is a reading task for the lead
against the held copy. Every judgement here rests on abstracts or titles.

## Open items for the lead

1. **OpenAlex and Semantic Scholar rerun.** All 8 F24 queries lack OpenAlex results, and 5 lack Semantic Scholar
   results (dark patterns, disclosing conflicts, algorithmic competencies, folk theories, literacy scales). Rerun
   after 00:15 GMT on 2026-12-05: the 8 `**Queries:**` bullets in `FACETS_7_A.md`, F24. The rerun should also fetch
   abstracts for the 9 record-only rows (OpenAlex inverted index), above all rows 1, 3 and 7.
2. **P2a counter-evidence to weigh.** Rows 1–3 and 5 and the held `salvi2026` and `wadi2026whom` all cut against a
   label as a remedy. PAPER_v3 cites none of rows 1–5, nor `salvi2026`, `tang2025ads` or `wu2026ads`, in §5.2, §6 P2a
   or §7.1 (I searched PAPER_v3 for the author names). I have not edited the paper.
3. **Upgrade cap.** The brief allows 3 upgrade rows. Bucher (2017) is the fourth candidate named in `FACETS_7_A.md`
   (priority 5) and sits in Reserve; the lead may swap it for U3.
4. **`bernheimwhinston1986` note.** The held research note's argument was "reconstructed from working knowledge"
   (its own header). Nothing in it should be cited until U1 is read. The registry depth "abstract_only" overstates
   it: Crossref holds no abstract for this DOI.
5. **Jarrahi & Sutherland comparison.** `FACETS_7_A.md` item 4 asks how the paper's three competencies differ from
   "algorithmic competencies". The work is held in full (`jarrahi2019algorithmic`, monograph); this is a reading
   task, not a search task, and I did not do it.
6. **Git.** The repository's `CLAUDE.md` asks every session to branch, commit and push. The lead's ruling D2 says to
   commit nothing for this run. I followed D2, and nothing here is committed.
7. **Not done.** No full text read, no PDF fetched, no card written. The common-agency-with-informed-principals
   record (10.1016/j.jet.2015.01.018) was not fetched. No Consensus query was run for F24 alone.
