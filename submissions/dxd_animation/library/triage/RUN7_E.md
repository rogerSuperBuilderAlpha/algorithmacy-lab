# Triage, run 7, part E: F27

> **[Drafted by Claude (Opus 5.5 subagent), 2026-12-04 10:20 EST; run `dxda-lib-2026-12e`, stage S3 triage, facet F27
> only.]** This note ranks candidates for cards. It holds no card prose and no manuscript prose. Every work below
> came back today as a record: a line of `search/F27.jsonl`, an `[R: id]` anchor in `FACETS_7_B.md`, F27, a Consensus
> row in `SEARCH_LOG.md` ("Run 7, Consensus legs F27–F29"), or a lookup I ran today (Crossref, OpenAlex single-work
> records, Unpaywall, the arXiv API, two Consensus searches). I list nothing from memory. Works that Consensus surfaced
> are listed only after their arXiv id or DOI came back from arXiv, Crossref or OpenAlex today. "Abstract only" means
> I read the abstract in that record and nothing else. Words in quotation marks are the record's; the record is named
> in the row or in brackets after the quotation. Where no record carries an abstract I say "record only" and make no
> claim about the content. Every for/against reading is mine, from an abstract, and stays **unconfirmed** until the text
> is read. I downloaded no PDF, opened no full text except two held cards' first pages (named below), and passed no bot
> check. I checked each proposed key and each DOI or arXiv id against `~/iit-playground/dxd_animation_local/registry.tsv`
> and against `cards/`; no proposed key collides, and none is a key that `RUN7_A.md` to `RUN7_D.md` proposes. A work
> held at full_text depth in any lab library is a pointer.

Run `dxda-lib-2026-12e` · date 2026-12-04 · stage S3 triage · drafted by Claude.

**Counts.** `search/F27.jsonl` holds 243 lines (Crossref 160, arXiv 75, Semantic Scholar 8; no OpenAlex lines) from
the eight **Queries:** bullets in `FACETS_7_B.md`, F27. Four lines carry an `in_registry` key
(`nolteernsting2025european`, `sovrano2024empirical`, `sotero2026development`, `markus2025`). By title, about 20 of
the 243 are on topic; the rest are noise (portfolio habit formation, NMR ensembles, stellar clusters, OECD figures,
peer-review letters for one digital-literacy scale). The "AI mediator between two human negotiators" query found no
mediator experiment, and the reservation-price query found no work in which a counterpart infers a buyer's limit from
an agent. Those two gaps were filled by the facet's anchors and by two Consensus searches I ran today, whose hits I
confirmed at arXiv, Crossref or OpenAlex. Lookups today: 25 Crossref DOI records, 11 OpenAlex single-work records,
22 Unpaywall records, 4 arXiv id batches (17 ids), 11 arXiv searches, 2 Consensus searches (15 hits each). The ranked
table has 4 rows (4 card). The reserve table has 10 rows. The pointer list names 23 registry keys. Against the 9 slots
left for F27–F29 I propose **4**.

**Failures.**

- OpenAlex returned HTTP 429 on all 8 F27 queries in S2 (`SEARCH_LOG.md`, "F27 — API searches, 2026-12-04"). Today
  at 15:13 GMT its single-work endpoint answered 200 to me (11 records), but its search endpoint answered 429 to all
  6 searches I tried ("$0 remaining; resets at midnight UTC"). I did no OpenAlex search; S2's OpenAlex leg is still
  owed (rerun queued for 00:15 GMT 5 Dec, per DECISIONS, F23).
- Semantic Scholar returned 0 or 429 on 7 of 8 F27 queries (same log rows).
- Crossref answered 429 to 3 of 28 DOI requests; two succeeded on retry. The third (Nolteernsting 2025) I took from
  OpenAlex instead.
- Crossref carries no abstract for Hale & Gratch 2026, Kobiella et al. 2025, Holliday et al. 2016, Yang et al. 2020,
  Weisz et al. 2024, Yildirim et al. 2023, Biswas et al. 2026, Erlei et al. 2022 or Fer et al. 2025 (SSRN). For all but
  Fer I took the abstract from OpenAlex or arXiv today. Fer et al. (SSRN 5185212) is record only.
- My 11 arXiv searches with field-and-phrase syntax returned almost nothing on topic; they added no row.
- I did not run `tools/fetch.py --records-only`: it writes into `pdfs/` key folders and `FETCH_LOG.tsv`, and the
  brief allows this note only. Today's records are in the session scratchpad
  (`/private/tmp/claude-501/s/308960743813/scratchpad/f27/`), not in the library. FETCH_LOG has no rows for them.
- EUR-Lex and eCFR texts were not opened (FACETS_7_B: EUR-Lex answers HTTP 202 bot challenges). No legal text is
  proposed as a card here; see Open items 3.
- I read no full text.

## F27 Gaps in the model (c1, m2, m3, m6, p3, p6, p7)

PAPER_v3 names three of the seven gaps itself. §7.5: "no instrument yet measures algorithmacy"; "how the moves
interact over a long relationship with an operator, as people learn its habits, is outside them"; and the remedies
"depend on the operator", with "regulation of disclosure" the first of three untested routes. §7.4 says the first
study "does not test the triad, P2 to P4 or P6". P3b's fail condition is that the counterpart "can infer the private
limits". P6 and P7 are "untested". COURSE_v3 has the same limits (Implications, ¶ "The model has limits") and the same
P3b, P6 and P7 rows (Table, lines 148–156). Neither paper cites any work in the ranked, reserve or pointer lists below
except Lee & Ariely (2006) and Amershi et al. (2019), which are already cited.

**What changed today.** The counterpart's-inference gap is the best covered of the seven, and the coverage is
*against* P3b's premise. Two held full texts report that a seller can recover a buyer's limit from what the buyer's
agent says. Alavi & Nozari (2026; `alavi2026when`, monograph and dxdfound, full_text) find that "seller-side inference
from dialogue alone recovers willingness to pay nearly one-for-one" and that "it cannot be mitigated at the prompt
level" (arXiv:2604.26220 abstract). Liu (2026; `liu2026sovereignnegotiation`, dxdfound, full_text) finds that "models
disclose the principal's reservation value in 2-80% of episodes" and that "a single disclosing sentence erases the
entire negotiated surplus (0.70 to 0.00)" (arXiv:2607.02814 abstract). Neither paper cites either. They need no card
slot, only a pointer and a sentence the author writes. Against that, Cosentino et al. (2026) find that agents which
model the other side do not turn it into gains (reserve row R5), and Acquisti & Varian (2005) find that a monopolist
who can condition on purchase history "will never find it optimal to do so" in their baseline model (R9). So
inference is shown; exploitation is mixed.

### Ranked: new cards

| rank | proposed key | full citation, as the record gives it | DOI / id | gap; claim | what the record says | does for / against (unconfirmed) | OA status and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `hale2026ai` | Hale, J., & Gratch, J. (2026). AI mediators regulate emotion and create value in disputes. In *2026 14th International Conference on Affective Computing and Intelligent Interaction (ACII)* (pp. 1–9). IEEE. | 10.1109/acii71584.2026.11799230 [R: Crossref]; arXiv:2609.17933 [R: arXiv, same title and authors] | (6) the triad in people; **P6** | Abstract (OpenAlex W7213513576; arXiv): "a between-subjects experiment, where participants engage in a dispute mediated by a human, AI, or no mediator"; "finding AI mediators perform significantly better than humans at reducing negative emotion"; on joint gains, "a marginally significant interaction between IP and condition (AI versus human)"; "the AI sent significantly more messages suggesting trade-offs compared to the humans". N is not in the abstract. | **Narrows P6** (my reading): an AI third party between two people changed emotion and, marginally, joint gains, so the triad can be run in people. But the mediator advises and has no interest of its own, as far as the abstract shows, so it is not P6's binding, interested intermediary. Gives P6 a test-bed design and a no-intermediary control. [unconfirmed] | Green OA: arXiv PDF (Unpaywall best location, repository). IEEE version closed. | card |
| 2 | `erlei2022for` | Erlei, A., Das, R., Meub, L., Anand, A., & Gadiraju, U. (2022). For what it's worth: Humans overwrite their economic self-interest to avoid bargaining with AI systems. In *CHI Conference on Human Factors in Computing Systems* (pp. 1–18). ACM. | 10.1145/3491102.3517734 [R: Crossref, OpenAlex W4225006930] | (2) counterpart's side, (6) triad; **P6**, **P3b** | Abstract (OpenAlex): 480 participants; "responders choose to bargain with either another human, another human with an AI decision aid or an autonomous AI-system acting on behalf of a passive human proposer"; "most responders opt for a human opponent and demand higher compensation to reach a contract with autonomous agents"; responders who predict income maximization by the AI "overwhelmingly override economic self-interest to avoid the algorithm". | **Bears on P6 from the counterpart's side; may cut against** (my reading): when an AI binds on a person's behalf, the counterpart demands more or walks away. P6 predicts larger *gains* from the moves in the triad; this shows a cost the triad imposes before any move is made, which a test of P6 must hold constant. It sits beside Farmer & Harding (2026), which PAPER_v3 §1 cites for a buyer-side penalty. [unconfirmed] | Hybrid OA, CC BY (Unpaywall: ACM PDF). | card |
| 3 | `yildirim2023investigating` | Yildirim, N., Pushkarna, M., Goyal, N., Wattenberg, M., & Viégas, F. (2023). Investigating how practitioners use human-AI guidelines: A case study on the People + AI Guidebook. In *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems* (pp. 1–13). ACM. | 10.1145/3544548.3580900 [R: Crossref, OpenAlex W4366549649]; arXiv:2301.12243 [R: arXiv, journal ref gives the CHI DOI] | (5) designers; **P7** | Abstract (arXiv; OpenAlex identical): "We conducted interviews with 31 practitioners (i.e., designers, product managers)"; "practitioners use the guidebook not only for addressing AI's design challenges, but also for education, cross-functional communication, and for developing internal resources"; "practitioners desire more support for early phase ideation and problem formulation". | **Supports P7's premise and narrows its measure** (my reading): designers do use a list of guidelines, which is P7's comparison condition, but use it for more than placing techniques. P7's measure (coded placement in briefs) would miss the education and communication uses. An interview study, not a test of P7. [unconfirmed] | Hybrid OA, CC BY-ND (ACM PDF); arXiv copy. | card |
| 4 | `biswas2026belief` | Biswas, S., Erlei, A., & Gadiraju, U. (2026). Belief updating and delegation in multi-task human–AI interaction: Evidence from controlled simulations. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–23). ACM. | 10.1145/3772318.3790775 [R: Crossref, OpenAlex W7127374940] | (4) learning over time; §7.5 limit; **P4c**; intuitive governance tracking | Abstract (OpenAlex): "a preregistered experiment (N = 240, 7,200 trials)"; "participants do not reset beliefs between tasks"; "belief updating follows the Bayesian direction but is substantially conservative, proceeding at roughly half the normative Bayesian rate"; delegation "is driven primarily by subjective beliefs about AI accuracy rather than self-confidence". | **Cuts against a fast "feel of results"** (my reading): if people update about half as fast as the evidence warrants and carry beliefs across tasks, sensing a rule change from results alone is slow. That supports bounding the change first (P4c, cognition move) and narrows the claim that the competency works unaided. Reliability was fixed per task, so no rule changed during the study. [unconfirmed] | Hybrid OA, CC BY (Unpaywall: ACM). | card |

Key notes: keys take the literal first word of the title, the library's pattern (`alavi2026when`, `sun2026when`). Row 2
is therefore `erlei2022for`. Rows 2 and 4 share an author (Erlei); they are different studies.

### Reserve (ranked; card only if F28–F29 leave slots)

| rank | proposed key | citation, as the record gives it | DOI / id | gap; claim | what the record says | for / against (unconfirmed) | OA | rec |
|---|---|---|---|---|---|---|---|---|
| R1 | `nolteernsting2025european` (coordsov, abstract) | Nolteernsting, K. (2025). The European regulatory framework of ranking transparency on platform markets – P2B + P2C = P2U. *IIC – International Review of Intellectual Property and Competition Law, 56*(7), 1359–1391. | 10.1007/s40319-025-01625-1 [R: OpenAlex; Crossref 429] | (3) ranking rules; §7.5 "regulation of disclosure" | Abstract (OpenAlex): ranking-transparency requirements have existed in the EU "Since 2020 at the latest"; it cites "the present, according to the European Commission insufficient, information level on platforms"; it argues the P2B and P2C requirements "are not only similar, but are to be treated identically". | **Narrows §7.5's first route** (my reading): the rules exist, but the Commission judges the information they produce insufficient, so regulation alone does not show operators will adopt honest labels. It also reads the P2B ranking article from a legal journal, which avoids the EUR-Lex bot check. Not a proposition test. | Hybrid OA, CC BY (Springer PDF). | card if room; the best route for gap 3 |
| R2 | `li2026learning` | Li, Z., & Steyvers, M. (2026). Learning to trust: How humans mentally recalibrate AI confidence signals. arXiv:2603.22634. | arXiv:2603.22634 [R] | (4); **P4c** | arXiv abstract: N = 200; participants improved "accuracy, discrimination, and calibration alignment over 50 trials"; in a "reverse confidence" mapping "a substantial proportion of participants struggled to override initial inductive biases". | **For P4c** (my reading; RUN7_C also flagged it): a reversed rule was the hardest to learn, which is the case a bounded update rules out. Preprint. | arXiv | card if room |
| R3 | `kobiella2025when` | Kobiella, C., Isroilov, U., & Schmidt, A. (2025). When AI joins the negotiation table: Evaluating AI as a moderator. In *Proceedings of the 7th ACM Conference on Conversational User Interfaces* (pp. 1–18). ACM. | 10.1145/3719160.3736630 [R] | (6); **P6** | Abstract (OpenAlex): "a pilot study with 14 participants followed by a final user study with 16 participants"; "Quantitative findings indicate a negative effect of AI-assisted moderation on relationship-building, while qualitative insights suggest that AI moderation fosters collaboration". | **Against** an AI third party helping two people (my reading), on 16 participants and with a moderator that advises. Counter-evidence to row 1; if row 1 is carded, its card should name this result. | Hybrid OA, CC BY | card if room |
| R4 | `warren2010values` | Warren, C., McGraw, A. P., & Van Boven, L. (2010). Values and preferences: Defining preference construction. *WIREs Cognitive Science, 2*(2), 193–205. | 10.1002/wcs.98 [R: Crossref issued 2010; the abstract's own line says "WIREs Cogni Sci2011 2 193–205"] | (1) goal formation; §1 drafted paragraph, Note 1 | Crossref abstract: "preferences are influenced by goals and goals are highly context sensitive"; "the degree to which decision makers calculate preferences is influenced by goals, cognitive constraints, and experience". | **For** the drafted reframing (my reading): goals shape which preferences are built, and goals vary with context. It treats goals as inputs, not as built during the choice, so it supports Note 1 only in part. | Green: SSRN copy (Unpaywall). Wiley closed. | card if room |
| R5 | `cosentino2026counterparty` | Cosentino, R., Shekkizhar, S., Earle, A., & Savarese, S. (2026). Counterparty modeling is not strategy: The limits of LLM negotiators. arXiv:2605.16575. | arXiv:2605.16575 [R] | (2); **P3b** | arXiv abstract: "current LLM agents can model a counterparty's preferences, but do not reliably turn that knowledge into strategic bargaining"; agreements are "heavily dictated by surface-level opening anchors rather than actual utility weights". | **Narrows the threat behind P3b** (my reading): inference without exploitation, for current agents. Agent against agent; no people. | arXiv | reserve |
| R6 | `sato2026inferring` | Sato, M., Gratch, J., & Terada, K. (2026). Inferring social and material preferences from emotional signals shapes outcomes in human–AI negotiation. SSRN. | 10.2139/ssrn.7351054 [R]; earlier version 10.2139/ssrn.6171929 [R] | (2); **P3b** | Crossref abstract (7351054): N = 50; "Participants inferred both components---which issues the agent valued and how it weighed its own outcomes against theirs---though accuracy varied across SVO profiles". | **Against P3b's premise, reversed roles** (my reading): people inferred an agent's private preferences from its signals. Here the human infers the agent; P3b asks whether a counterpart infers the person. | Green (SSRN, per Unpaywall) | reserve |
| R7 | `holliday2016user` | Holliday, D., Wilson, S., & Stumpf, S. (2016). User trust in intelligent systems: A journey over time. In *Proceedings of the 21st International Conference on Intelligent User Interfaces* (pp. 164–168). ACM. | 10.1145/2856767.2856811 [R; Crossref gives the main title only, OpenAlex the subtitle] | (4) | Abstract (OpenAlex): "When provided with explanations, participants' trust levels initially increased, before returning to their original level. Without explanations, participants' trust reduced over time." | Background for §7.5's long-relationship limit; case study, record gives no N. | Green: City, University of London repository PDF | reserve |
| R8 | `yang2020re` | Yang, Q., Steinfeld, A., Rosé, C. P., & Zimmerman, J. (2020). Re-examining whether, why, and how human-AI interaction is uniquely difficult to design. *CHI 2020* (pp. 1–13). | 10.1145/3313831.3376301 [R] | (5); P7 | Abstract (OpenAlex): two sources of difficulty, "uncertainty surrounding AI's capabilities" and "AI's output complexity"; "four levels of AI systems". | Background for P7 (my reading): a designer-side account, not a test of guideline use. | Hybrid OA, CC BY | reserve |
| R9 | `acquisti2005conditioning` | Acquisti, A., & Varian, H. R. (2005). Conditioning prices on purchase history. *Marketing Science, 24*(3), 367–381. | 10.1287/mksc.1040.0103 [R] | (2) | Crossref abstract: in the baseline, "the merchant will never find it optimal to do so"; under generalizations, "sellers will, in general, find it profitable to condition prices on purchase history". | **Mixed** (my reading): the theory behind the seller's inference, with a case where it does not pay. | Closed (Unpaywall) | reserve |
| R10 | `weisz2024design` | Weisz, J. D., He, J., Muller, M., Hoefer, G., Miles, R., & Geyer, W. (2024). Design principles for generative AI applications. *CHI 2024* (pp. 1–22). | 10.1145/3613904.3642466 [R] | (5); P7 | Abstract (OpenAlex): "six principles for the design of generative AI applications", each "coupled with a set of design strategies". | A candidate *list of principles* for P7's comparison arm (my reading). | Hybrid OA, CC BY | reserve |

**Further records, not ranked.** P7: Li, Vorvoreanu, DeBellis & Amershi (2023), *ACM TOCHI 30*(5), 10.1145/3511605
(bronze OA): factorial surveys "to compare user perceptions when a guideline is applied versus violated" (Crossref
abstract); a protocol for testing guidelines with users, not designers. Wright et al. (2020), arXiv:2010.11761: a
"single, unified structure" of Apple, Google and Microsoft guidelines (arXiv abstract). Kalving, Colley & Häkkilä
(2024), 10.1145/3679318.3685388, record only. Counterpart's inference: Bergemann, Ghili, Hu, Li & Yang (2026),
arXiv:2604.16472: "effective strategies implement price discrimination through sequential offers" (arXiv abstract);
Liu, Chen, Xiao, Chen & Simchi-Levi (2026), arXiv:2607.05863 (seller agent with several buyers); Li & Shi (2026),
arXiv:2606.30383 ("PrincipalBench", leak probes; agent loyalty to its principal). Triad in people: Tessler et al.
(2024), *Science 386*(6719), 10.1126/science.adq2852 (closed; an AI mediator of group deliberation, N = 5734 in the
Crossref abstract; a mediator without its own interest). Learning: Kahr, Rooks, Willemsen & Snijders (2024), *ACM TiiS
14*(4), 10.1145/3686164 (CC BY): "reliance does not decline over the trial sequence" (Crossref abstract); Bansal,
Nushi, Kamar, Lasecki, Weld & Horvitz (2019), HCOMP 7, 2–11, 10.1609/hcomp.v7i1.5285 (gold OA; mental models of the
"error boundary"); Fer, Lafond, Coppin & Grisvard (2025), AHFE 198, 10.54941/ahfe1006776 (53 participants over
"several weeks"; closed). Goal formation: McKenzie, Sher, Leong & Müller-Trede (2018), *Review of Behavioral
Economics 5*(3–4), 337–360, 10.1561/105.00000091 (CC BY); Lichtenstein & Slovic (2006), 10.1017/cbo9780511618031
(FACETS anchor; not re-fetched). Naito & Shirado (2026), arXiv:2603.28944: AI predictions about a person's own
behaviour changed choices in 1,305 participants (arXiv abstract), a lead for goal formation under an agent [unverified
relevance]. Measurement: Andalibi & Haimson (2026), *ACM J. Responsible Computing 3*(3), 10.1145/3831367 (CC BY): "no
validated scales exist to systematically measure individuals’ experiences and perceptions of algorithmic harm"
(Crossref abstract); Hou, Zhu, Sudarshan, Lim & Ong (2025), *Computers & Education 234*, 105329,
10.1016/j.compedu.2025.105329 (from arXiv:2610.30195 journal ref; DOI not resolved today [unverified]). Ranking:
Eckles (2022), 10.31235/osf.io/c8za6 (OSF preprint); Burnat & Davidson (2025), arXiv:2505.11577.

### Upgrade considered

| key | holding | DOI | gap | decision |
|---|---|---|---|---|
| `mackenziepodsakoffpodsakoff2011` | research, abstract_only | 10.2307/23044045 [R] | (7) measuring algorithmacy | **Hold.** Closed (Unpaywall); JSTOR via Bentley would need Roger's browser. `hinkin1998brief` (monograph, full_text) already gives a held scale-development procedure. Upgrade only if the lead rules that §7.5's measurement sentence needs MacKenzie et al. by name. |

### Pointers (held at full_text; neither paper cites them)

Counterpart's inference (gap 2; against P3b): `alavi2026when` (monograph, dxdfound; `alavinozari2026` research,
abstract_only), `liu2026sovereignnegotiation` (dxdfound). Triad and delegation (gap 6; P6): `zhu2026choose`
(dxdfound, **partial**: main text read in full, appendices skimmed, per the card's read-depth line). It is the closest
human experiment to P6: a Delegate "acts alone and cannot be vetoed" (card, §3.2), and the abstract's Delegate claim
is "suggestive" after correction (card, "Facet check": p = .033 raw, .100 adjusted). I recommend a pointer, not a
card, because the main text is read. `wadi2026whom` (dxda; cited), `hancock2020ai` (dxda, dxdfound, monograph),
`hohenstein2020ai` (monograph; `hohenstein2020` lima). Operator incentives and ranking (gap 3):
`abdollahpouri2020multistakeholder` (dxda), `sovrano2024empirical` (dxdfound; `sovrano2024` research). Goal formation
(gap 1): `klein2007flexecution` (dxda), `kim2026discoverllm` (dxda), `lee2006shopping` (dxda; cited),
`shen2016asymmetric` (dxda). Learning (gap 4): `bansal2019updates` (dxda, dxdfound, monograph; cited as Bansal et
al., 2019). Designers (gap 5): `amershi2019guidelines` (dxda, monograph; cited in PAPER_v3). Measuring algorithmacy
(gap 7): `dogruel2021development` (dxda), `zarouali2021recommended` (dxda), `cotter2022practical` (dxda),
`sotero2026development` (dxda; in the jsonl), `hinkin1998brief` (monograph), `long2020` (lima), `markus2025` (lima; in
the jsonl as arXiv:2503.12921). Held below full text and not ranked: `bettman1998constructive` (dxda, abstract),
`simonson2008will` (dxda, abstract), `payne1992behavioral` (dxda, metadata), `slovic1995construction` (dxda,
metadata), `nolteernsting2025european` (coordsov, abstract; reserve R1).

**What the search says.** Of the seven gaps, two now have direct evidence and five have background only. The
counterpart's inference has the strongest record, and it runs against P3b: two held full texts show sellers
recovering a buyer's limit from the agent's talk, and one says prompts cannot stop it. P3b's fail condition is
therefore already met in agent-to-agent settings, though no study tests the paper's remedy (shared notes that carry
intent without the keys). The triad in people has three experiments, all with an intermediary that advises or acts
for one side without its own interest (Hale & Gratch; Kobiella et al.; Zhu et al.), plus one on the counterpart's
reaction to a binding AI (Erlei et al.). They point two ways: an AI mediator reduced negative emotion, but an AI
moderator lowered relationship-building, and counterparts avoided a binding AI at a cost to themselves. No record
found today has an intermediary with its own interest that binds both sides, which is the gap P6 names (my reading,
from abstracts). For learning, the records agree that people update slowly and carry beliefs forward, and that a
reversed rule is hardest to learn; that favours the bounding move and weighs against unaided tracking. For designers,
one interview study shows guidelines in use, but nothing tests whether a different framing changes where designers
put techniques. For measurement, the held scales measure literacy, awareness or harm; none measures navigating a
triad. Every judgement here rests on abstracts.

## Open items for the lead

1. **P3b and the two held texts.** Alavi & Nozari (2026) and Liu (2026) meet P3b's stated fail condition ("can
   infer the private limits") in agent settings. This is a finding for the author, not a card. The papers currently
   say P3b is "untested". Whether that word stands, or the support column becomes "against, in agent-to-agent
   settings", is Roger's to write. I have not edited either paper.
2. **P6's design.** Row 2 (Erlei et al.) implies a P6 test must measure the counterpart's acceptance, not only the
   person's outcome. Flag for the second study the papers name in §7.4 and in COURSE_v3's research-agenda section.
3. **Legal texts (gap 3).** P2B Art. 5, DSA Art. 27 and Art. 38, AI Act Art. 50 and 16 CFR Parts 255 and 465 remain
   located but unread (FACETS_7_B). EUR-Lex needs Roger's browser. R1 (Nolteernsting 2025, CC BY) reads the P2B
   ranking article in a legal journal and would let the §7.5 route sentence rest on a held source. Its claims about
   the Regulation still need the official text before a sentence quotes an article.
4. **`zhu2026choose` depth.** It is `partial` in dxdfound only because the appendices were skimmed. I list it as a
   pointer. If the lead treats `partial` as below full text, it becomes a card candidate for P6 and would outrank
   row 1.
5. **Key year for Dogruel.** The dxda card is `dogruel2021development`; the research and lima rows give the same DOI
   (10.1080/19312458.2021.1968361) the key year 2022, and Unpaywall gives year 2021 today. Online-first against issue
   year is the likely cause [unverified]. Citations should use one year consistently.
6. **Warren et al. year.** Crossref issues 10.1002/wcs.98 in 2010, but the abstract's own citation line reads
   "WIREs Cogni Sci2011 2 193–205". FACETS_7_B used 2010. If R4 is carded, the card should give both and say which
   the reference list uses.
7. **OpenAlex and Semantic Scholar rerun.** The rerun queued for 00:15 GMT 5 Dec covers F27's eight queries. Its hits
   are screened as a supplement. Today's OpenAlex single-work lookups succeeded, but searches still returned 429.
8. **Consensus provenance.** Rows 2 and R3, and the pointers `alavi2026when`, `liu2026sovereignnegotiation` and
   `zhu2026choose`, were found again by two Consensus searches today ("AI agent negotiating on behalf of a human user
   leaks private preferences …"; "experiment with human participants delegating negotiation …"). The lead may want
   them logged in `SEARCH_LOG.md`; I wrote nothing there.
9. **Git.** Nothing committed. D2 (commit locally per stage, never push) is the lead's to apply.
10. **Not done.** No full text read; no card written; Bentley holdings not checked; `fetch.py` not run; the Hou et
    al. DOI not resolved; Lichtenstein & Slovic (2006) not re-fetched (FACETS_7_B record stands).
