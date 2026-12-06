# DELTA — run_2026_12r, synthesis stage Y

> Agent-written (Opus 5.5, stage Y), 4 Dec 2026. None of it is the author's. Nothing here is manuscript text, and
> no sentence here is written for the paper. DRAFT_v6 (`manuscript/DRAFT_v6.md`, frozen 7fc23dbc…) is cited by line
> number only. "Card" means `run_2026_12r/cards/<key>.md`; every one of the 63 is `verified: true` or `corrected`.
> Locators are the card's (as corrected at stage R). Where a card and its facet report differ, the card is followed
> (e.g. `brenoe2026using` is a university-run RCT with independence UNVERIFIED, not "independent"; ECLI:NL:GHAMS:2023:804
> is the **Ola** appeal, not Uber). Items marked LIBRARY_L are the lead's browser readings (`verify/LIBRARY_L.md`),
> not cards. Items marked "held card" are cards from earlier runs in `literature/cards/`, cited as the run's facet
> reports cite them; I did not re-read their sources. Conflict numbers C1… refer to `CONFLICTS_FOR_LEAD.md`.

## 0. How to read the error numbers

The cards carry run_2026_12 §4 tags. They match DRAFT_v6's error numbers only for E1–E2; from E4 on the tag is one
ahead (STATUS, R-3 note). This file uses **DRAFT_v6 numbers** and gives the tag in brackets.

| DRAFT_v6 | Tag | DRAFT_v6 | Tag |
|---|---|---|---|
| 1 gate | E1 | 8 capture by intermediaries | E9 |
| 2 self-justifying gate | E2 | 9 restriction by reader class | E10 |
| §5 accommodated veto (L712–728) | E3 | 10 notice she cannot answer | E11 |
| 3 withheld competence | E4 | 11 blame and stigma | E12 |
| 4 selective provision | E5 | 12 oversold promise | E13 |
| 5 literacy for docility | E6 | 13 mismeasured progress | E14 |
| 6 custody of the medium | E7 | | |
| 7 record over the voice | E8 | | |

Tagging slips found while reading: the RL cards use "E7" for "a record she can obtain" (content = record over the
voice, tag E8, DRAFT_v6 error 7); `balan2026skills` uses E7 where its content (product-tied curriculum) bears on
custody and capture. I map by the content the card states, and say so where it matters.

---

## Topic 1. Law in practice (facet RL; 12 cards + LIBRARY_L §§1–2)

**Question.** Do GDPR arts. 15(3), 22(3) and AI Act art. 86 give the person acted on a record or remedy in practice
(DRAFT_v6 L27, L79–80, L604, L712–728, L821)?

### What the cards establish

1. **Every remedy found came from law or a regulator; none from a firm's own terms.**
   - The Garante fined Foodinho EUR 2,600,000 in 2021 for missing art. 22(3) safeguards ("la società ha pertanto violato
     l'art. 22, par. 3", `garante2021foodinho` §3.3.6; fine, ORDINA) and EUR 5,000,000 in 2024, with an order to
     provide "almeno il diritto di ottenere l'intervento umano … di esprimere la propria opinione e di contestare la
     decisione" within 60 days (`garante2024foodinho` dispositive; fine, ORDINA).
   - FPF's survey of more than 70 cases to April 2022 concludes the GDPR "has been effectively applied to protect the
     rights of individuals in such cases" (`fpf2022automated` p. 3), and in "virtually all cases" DPAs also ordered
     specific measures (p. 4). Interested source; its "effectively applied" judges case outcomes, not how many people
     obtained a record.
   - The Amsterdam Court of Appeal ordered Ola to give drivers access and art. 15(1)(h) information on the fraud score,
     earning profile and ride allocation "binnen twee maanden", under EUR 3,000 a day (LIBRARY_L §2, Beslissing; rov.
     3.48: pointing to the privacy policy did not comply). Lead's reading; the Uber appeal is UNVERIFIED.
2. **The art. 15(3) copy is broader in law than "a copy of her personal data" suggests.**
   - It must be "a faithful and intelligible reproduction of all those data", with extracts or whole documents where
     essential (`cjeu2023ff` ruling 1, para 45); it includes "the assessment of that person's creditworthiness"
     (para 26). The EDPB names "algorithmic results" and credit scores (`edpb2023guidelines` para 97, p. 33) and holds
     that the art. 15(4) limit "is not applicable" to the art. 15(1)(h) information (para 169, p. 52).
   - The first copy is free and needs no reasons, even to build a claim against the controller (`cjeu2023ft` paras 38,
     43; ruling 1).
   - Limit: trade secrets and "the copyright protecting the software" (`cjeu2023ff` para 43), though the balancing
     must not end in "a refusal to provide all information" (para 44).
3. **The access right is enforceable by the person herself, in damages, with the burden on her.** Art. 82(1)
   confers "a right to compensation for the damage resulting from an infringement of the right of access"
   (`cjeu2026brillen` para 55, ruling 2); she must prove actual damage and causation (paras 60, 62); a first request
   can be refused as abusive if the controller proves intent (para 45). The extension to the art. 15(3) copy is the
   card's inference from `cjeu2023ff` para 32, not the Court's holding.
4. **In practice the record often does not arrive, or arrives partial.**
   - 2017 test requests to 66 online providers: 26% never answered (`ausloos2018shattering` PDF p. 12); 67% of answers
     insufficient (p. 12); (very) satisfactory in 22% (p. 13). Pre-GDPR (1995 Directive).
   - 26 insurers asked for "meaningful information about the logic involved": two did not respond, three revealed no
     pricing variable (`dexe2022explaining` Table 2 note, p. 680); "not one seems to contain an exhaustive explanation"
     (p. 693); only three clear breaches, all on delay (p. 693). Requests: Sweden Dec 2018–Mar 2019, the rest Dec
     2020–May 2021 (p. 678). Insurers cited secrecy and "not a decision" (p. 686).
   - The EDPB's 2024 coordinated action: about 74% of 1,185 controllers had 0–10 requests in 2023 (`edpb2025implementation`
     p. 12); some copies "never include extracts of documents" (p. 16); enforcement "often derives from individual data
     subjects' complaints" (p. 28). Interested source (regulators grading their regime; questionnaire, not test
     requests). Silent on automated decisions and art. 15(1)(h).
   - In *F.F.* the controller sent a summary and the authority sided with it; the copy came only through the courts
     (`cjeu2023ff` paras 11, 13).
5. **Art. 22(3) holds even where the contract exception applies, in regulators' reading and in one authority's
   enforcement.** The Garante answered that it found not "l'assenza di base giuridica … bensì l'omessa adozione delle
   necessarie misure" (`garante2024foodinho` §4.5.1), under a contract for platform work "con conseguente applicazione
   dell'art. 22, par. 2, lett. a)" (§4.5.4). WP29: "necessary" is read narrowly ("If other effective and less intrusive
   means … exist, then it would not be 'necessary'", `wp292018guidelines` PDF p. 23); the floor includes "a simple way"
   to use the rights (p. 27); no "fabricating human involvement" (p. 21). The limits: both Garante decisions were
   own-motion, the 2024 decision followed press reports of a death and an IT experts' report (`garante2024foodinho`
   Summary; press release), and the company "non ha posto in essere alcuna significativa modifica" in three years
   (§6(f)). What the rider gets is an order to the firm, not a remedy she brings.
6. **Art. 86 is the weakest of the three routes.** BEUC, which says it obtained art. 86 (`beuc2026consumers` p. 5),
   asks for guidelines (p. 4), reads art. 86(3) as "if the explanation under the GDPR applies, Art. 86 AI Act will not"
   (p. 7, n. 5), notes explanation is on request (p. 10), and warns it "risks becoming a purely formal obligation"
   (p. 11). Interested source. Arnesen (LIBRARY_L §1, lead's reading, no card): "There is no right to human
   intervention, and affected parties have no explicit right to express their opinions and contest decisions"; art.
   85's complaint right has "no direct connection to the right to explanation"; art. 86 reaches beyond the GDPR only
   where no personal data are processed or the decision is not "solely" automated. No Commission or AI Office guidance on
   art. 86 found to Jan 2026 (`beuc2026consumers` pp. 4, 11); none after that is UNVERIFIED.
7. **No new CJEU judgment on art. 22 after *SCHUFA* other than C-203/22** (RL report §3, CELLAR metadata search; not a
   card). The prohibition-in-principle reading matches `wp292018guidelines` p. 23.

### Cells and sentences it would change

- No Table 1 or Table 2 cell rests on EU law (the L604 C-edit sets it "outside the Article 4 row"). If the author
  wants law shown as a row, the cards support, for the data subject: record **partial** (copy enforced, often late or
  incomplete: `cjeu2023ff`; `edpb2025implementation` pp. 15–16; `ausloos2018shattering` p. 12; `dexe2022explaining`
  p. 693); recourse **partial** (22(3) floor enforced by authority order, `garante2024foodinho`; damages for refused
  access, `cjeu2026brillen` ruling 2; art. 86 explanation without contest, LIBRARY_L §1). This is a proposal for a cell,
  not a ruling.
- Sentences touched: L27 (C1), L79–80 (C2), L604 (C3–C5), L712–728 (C6–C7), L821 (C8), L823/L868–869 (C9).

### Counter-evidence (new)

- Law delivers, and courts enforce it under penalty (Ola appeal, LIBRARY_L §2; Garante 2021 and 2024; FPF p. 3):
  counts against any reading of the routes as paper only.
- The contract exception does not leave her nothing (`garante2024foodinho` §4.5.1; `wp292018guidelines` pp. 23, 27).
- Three quarters of providers did answer (`ausloos2018shattering` p. 12); most insurers answered within the law
  (`dexe2022explaining` p. 693), and pricing may fall below art. 22's threshold (p. 686).

### Still open

- Uber appeal (Amsterdam, 2023): not read; UNVERIFIED. Turin and Palermo labour judgments cited in the 2024 Garante
  decision: not opened. Whether Foodinho appealed or complied in 2024: not searched.
- Any art. 86 guidance after Jan 2026; any art. 86 case: none found, UNVERIFIED.
- No independent test-request study after 2021 on art. 15(1)(h) answers; the newest field evidence is `dexe2022explaining`.
- Whether art. 86(1) bites before Annex III obligations apply on 2 Dec 2027 (UNVERIFIED, carried from `eu2024aiact`).
- Arnesen on art. 86(3) itself: not recorded in LIBRARY_L.

---

## Topic 2. Affected persons (facet RA, part; 5 cards)

**Question.** What do people acted on by automated systems actually receive, seek and get (Table 1 record/recourse
columns; L27, L604 context)?

### What the cards establish

1. **Two official inquiries show the record withheld and formal review failing until courts or parliament acted.**
   - Robodebt (Australia, rule-based averaging, not ML): the onus was on recipients "to provide details to contradict
     it" (`rcrobodebt2023report` p. xxiv); no compliance phone number, "so as to force them to respond online" (p. xxvi);
     "no-one could understand how the debts were calculated, because the debt notices gave no explanation" (p. xxvii);
     review "required some understanding of what had actually happened, which was virtually impossible to ascertain"
     (p. xxviii); DHS fixed individual cases while "ignoring the decisions" of the unpublished first-tier tribunal
     (p. xxviii). Redress by Federal Court, a class action and $746 million refunded to some 381,000 people (p. xxix),
     as the Commission reports it; "some people paid amounts they did not owe" (p. xxix).
   - Toeslagen (Netherlands; a self-learning risk model selected, officers checked, `tk2020ongekend` p. 11): objections
     were hard to ground because the service "niet had aangeven welke bewijsstukken er ontbraken" (p. 57); parents who
     appealed were "dikwijls in het ongelijk gesteld door de Raad van State" (p. 26) until its October 2019 reversal
     (p. 26); information came "slechts gedeeltelijk, vertraagd of niet" (p. 6). Dutch renderings are the drafter's.
2. **Affected users seek recourse inside the system; the one systemic change came through the press.** Facebook was
   persuaded "by turning to the press" (`vaccaro2021contestability` p. 318:1); participants saw "the cost to platforms
   as a major issue" (p. 318:18). Nine small workshops (pp. 318:5–6).
3. **A contest route raises perceived procedural fairness, and can make people accept bad outcomes.** Strong effect of
   contestability on procedural fairness, F(2, 254) = 20.60, p < 0.001 (`yurrita2023disentangling` §5.2, p. 9, page
   image); moderate evidence that human oversight had no effect, BF01 = 7.43 (p. 9); "participants were happy to
   endorse negative outcomes if explanations and contestation mechanisms were in place" (p. 15). Third-person
   vignettes, n = 267.
4. **Competence is unequally held among workers, and employers both restrict and fail to train.** 36% report
   employers restrict use; 42% need training (`humlum2025unequal` §4.2); women 16 points less likely to use it
   (Abstract). No bearing on docility (card).

### Cells and sentences it would change

- Table 1 has no state-deployer row. If admitted as cases (not voices), Robodebt and Toeslagen would read: tool no;
  competence no; control no; record no (`rcrobodebt2023report` p. xxvii; `tk2020ongekend` p. 57); recourse partial
  (formal review existed, rarely reached or succeeded; redress by court, class action, parliament: p. xxviii–xxix;
  pp. 19, 26, 56–57).
- Present instances, by content, for DRAFT_v6 error 10 (notice she cannot answer: debt notices without explanation)
  and error 7 (record over the voice). See C11.
- Sentences touched: L27/L604 in practice (C10), error 10/7 present form (C11), L289–291 (C12), Table 1 recourse /
  §7 (C13).

### Counter-evidence (new)

- Contestability can legitimate adverse decisions (`yurrita2023disentangling` p. 15). The paper's recourse duty does
  not discuss this risk.
- Human oversight added nothing to perceived fairness (p. 9): bears on any reliance on "a person can stop or review it"
  (L149–150) as a good in itself.

### Still open

- Robodebt chapters on individual impacts and ch. 17 (ADM), vols 2–3, corrigendum, government response: not read.
  Masterton, Amato and the class action are the Commission's account; orders not opened.
- Toeslagen: whether parents obtained their files by access request is UNVERIFIED; Raad van State judgments not opened.
- Are 2024 (de-platformed users' appeals): abstract only, LIBRARY_L §4; not carded.

---

## Topic 3. Supplier–deployer contracts (facet RC, part; 6 cards)

**Question.** Who is controller, who holds the record, who can approve or stop an agent (L268–273, L393–402,
L468–477, L609–613, L650–657)?

### What the cards establish

1. **All three suppliers' business terms make the deployer controller and the supplier processor, and redirect the
   person to the deployer.**
   - Microsoft: "Customer is the controller of Personal Data and Microsoft is the processor", save product-specific
     exceptions (`microsoft2026products`, "Processor and Controller Roles and Responsibilities"); "Microsoft will redirect
     the data subject to make its request directly to Customer" ("Data Subject Rights; Assistance with Requests"); data
     subjects include the customer's "customers" ("Data Subjects"). Microsoft "logs, or enables Customer to log, access
     and use" (Appendix A, Event Logging). No mention of AI, Copilot or agents (keyword search, 0 hits).
   - Google: "Google is a processor and Customer is a controller or processor" (`google2026cloud` s. 4.1); Google will
     "not otherwise respond to that data subject's request without authorization from Customer" (s. 9.2.1).
   - OpenAI: "OpenAI acts as a Data Processor on the Customer's behalf" (`openai2026data` s. 1.1); "OpenAI will not
     respond to any such request without Customer's prior written authorization" (s. 2.4); data subjects include the
     customer's "customers" (Schedule 1, item 4).
   - All three are interested sources; none corroborates another independently. The allocation is the GDPR's default
     controller–processor split, so her route is the statute against the deployer (`microsoft2026products` Critical
     notes).
2. **Third persons have no right under the business terms, save one narrow Microsoft exception.** OpenAI: "There are
   no intended third-party beneficiaries" (`openai2026services` s. 16.10); the customer is "solely responsible for all
   use of the Outputs" (s. 4.3) and indemnifies OpenAI (s. 13.2). Microsoft's DPA indemnifies "a data subject" for
   damage from Microsoft's disclosure to a non-EU/EEA government (`microsoft2026products` Appendix C s. 2), with "The
   data subject bears the burden of proof" (s. 3) and individual claims only (s. 5).
3. **The supplier, not only the deployer, keeps a stop.** OpenAI may suspend an End User if the customer does not (s.
   8.1) and may suspend the customer for a "Security Emergency" (s. 8.2), defined to include "credible risk of harm,
   infringement of third-party rights" (Definitions). She cannot invoke it (`openai2026services` Critical notes).
4. **The human-review step in Copilot Studio is bounded to the deployer's tenant.** "Requests can't be sent to users
   outside of your tenant" (`microsoft2026request`, "Important" box); reviewers are named by e-mail by the maker; the
   use cases are the deployer's own staff. RFI is an information step, not the tool-call approval gate L270–271 cites
   (`microsoft2026enabling`, held card).
5. **Responsibility fragments along the supply chain in contested cases.** Workday positioned itself "as a technical
   vendor rather than an employer" (`pi2026push` p. 8, C15); "Contestation can be preemptively limited through
   contractual design" (p. 9, C40).

### Cells and sentences it would change

- New Table 1 rows, if the author admits supplier terms (each "third person acted on by the deployer's system"):
  Microsoft DPA — tool no, competence no, control no, record no (redirected), recourse partial (government-disclosure
  indemnity only, Appendix C); Google Cloud DPA — no / no / no / no / no (s. 9.2.1); OpenAI DPA and Services Agreement —
  no / no / no / no / no (s. 2.4; s. 16.10). They would duplicate the existing "Microsoft, Services Agreement (third
  person acted on)" row (L580) across suppliers.
- Sentences touched: L396–398 (C14), L650–657 (C15–C16), L609–613 and L475–477 (C17), L471–477 (C18), L268–273 (C19–C20).

### Counter-evidence (new)

- The supplier retains a stop power that can be triggered by harm to a third person (`openai2026services` s. 8.2,
  Definitions): the deployer does not hold every control.
- Microsoft's terms give a data subject one direct right (`microsoft2026products` Appendix C).
- `microsoft2026enabling` (held card) places approval "inline in the channel where the agent is deployed"; the card
  infers that "the approver is whoever is chatting with the agent". If an agent is deployed on a customer-facing
  channel, the approval could sit with the customer. Not tested (RC report §5); UNVERIFIED.

### Still open

- Product-specific exceptions for Copilot and agents (Microsoft "(b)"), Google's Service Specific Terms for Gemini:
  not opened; UNVERIFIED whether roles differ for agents.
- Which channels Copilot Studio approval can be deployed on (public website vs Teams/M365): not tested.
- The Transparency Report p. 19 audit-log gap rests on the held card `microsoft2026responsible` (RC report §3).

---

## Topic 4. Present counterparts (facet RA, part; 7 cards)

**Question.** Do the errors DRAFT_v6 says lack a present counterpart have one (L234, L289–291, L344–348, L684–690,
L700–708)?

### What the cards establish

1. **L234 holds for the voices' programmes; outside them evaluation exists.**
   - DSIT commissioned Ipsos "to undertake an independent evaluation" of a £7.4 million UK AI-upskilling fund
     (`dsit2026evaluation` §1); process and baseline phase only; £381,096 awarded (Executive summary); RCT dropped for
     too few applications (Executive summary); the Fund "reached a lot of firms who were already committed" (§7).
     Interested source (funder's evaluation of its own fund).
   - A university-run cluster RCT of a 90-minute generative-AI workshop, 74 schools, ends 31 Dec 2028
     (`brenoe2026using` Abstract; Additional Trial Information). Sponsors not public; independence UNVERIFIED.
   - Randomized job-training evidence: employment +1.7 points, earnings $800 a year on average; "doubtful that we
     currently have programs capable of meeting the moment" (`roodman2026reviewing` report pp. 1–2). Anthropic-authored;
     general job training, not AI skilling. Matched evidence: about $1,470 a quarter for AI-exposed trainees, and "a 29
     percent earnings return penalty" for AI-targeted training (`hyman2025how` pdf p. 2); preliminary, not randomized.
2. **L684–690: AI skills already act as a stated hiring screen; an AI-literacy credential as an observed screen is
   still not shown.**
   - Experiment, 1,725 recruiters: "AI skills significantly increase interview invitation probabilities by
     approximately 8 to 15 percentage points" (`stephany2026ai` pdf p. 1); credentials add a "moderate increase" over
     self-report (p. 1), "rarely statistically different" (p. 3); for office assistants without tertiary education a
     university certificate up to 25 points (p. 3). Stated preferences (p. 19). Funded by the Microsoft AI Economy
     Institute (p. 1); all authors Oxford Internet Institute, and the university arm's example is an Oxford certificate
     (p. 6). One arm is a LinkedIn Learning AI certificate (p. 6).
   - "66% of leaders say they wouldn't hire someone without AI skills" (`microsoft2024ai` l. 104); stated intent;
     interested source; leader subsample size not given.
   - Observed postings: 1.7% of US postings in 2024 require an AI skill (`galeano2025degrees` p. 1), concentrated where
     a degree is also required (p. 6); technical skills; whether any of the 349 is a general-use skill is not shown
     (p. 11).
3. **L700–708: a present datum on "who benefits" from public AI-skilling money, not on taxation.** The UK fund reached
   firms already committed (`dsit2026evaluation` §7), deterred micro-firms by match funding (§7), and drew applications
   mainly from London and the South East (Executive summary). Brazil's plan gives training 5.0% against 59.9% for
   business innovation (`mcti2025ai` p. 26; recomputed 4.99%). Neither shows the excluded paying through a tax aimed at
   them.
4. **L289–291: nothing found** for a present voice faulting people for not understanding (`rcrobodebt2023report`,
   `tk2020ongekend`, pages read; `vaccaro2021contestability` no direct bearing).
5. **L344–348: nothing new for the fifteen voices.** `humlum2025unequal` bears on who gets competence, not docility.
   China: see Topic 5.

### Cells and sentences it would change

- No cell; L234 (C21), L513–514 (C22), L515–517 (C23), L684–690 (C24), L700–708 (C25), L779–789 (C26).

### Counter-evidence (new)

- A voice (Anthropic) publishes evidence against its sector's skilling promise (`roodman2026reviewing` pp. 1–2).
- A state published its own fund's shortfall rather than a success claim (`dsit2026evaluation` Executive summary, §7).
- `stephany2026ai`'s authors read AI credentials as opening opportunity to older and non-degree candidates (pdf pp.
  1–2), the reverse of Wilson's "tests of opportunity" (L686–688).
- Training returns for AI-exposed workers are positive in the US data (`hyman2025how` pdf p. 2).

### Still open

- Independent evaluation of Microsoft Elevate, Google AI Essentials, OpenAI Academy: none found (scout, search-limited).
- Public AI-skilling budgets beyond the UK and Brazil: not searched.
- Sponsors of `brenoe2026using`; leaders' n in `microsoft2024ai`; LinkedIn's ownership (UNVERIFIED on any saved file).
- `roodman2026reviewing` thanks Hyman and Humlum (title page): not independent corroboration of one another.

---

## Topic 5. Voices beyond the US and EU (facet RV; 8 cards)

**Question.** Do the non-US/EU voices say what Tables 1 and 2 credit them with, and does a wider set change the
finding (L561–566, L589–593, L602–608, L627–640, L344–346)?

### What the cards establish

1. **The coverage gap is real.** The fifteen voices include no African or Latin American text (L561–566). Six texts
   now carded: AU (`au2024continental`), Kenya (`kenya2025ai`), Nigeria (`fmcide2025national`), Brazil (`mcti2025ai`),
   Chile (`chile2024aprueba`), Japan (`japan2025act`). All give competence; none gives an enforceable record or remedy.
2. **Record and recourse appear in form only.**
   - AU: support states to set up institutions to "provide access to redress and remedy where violations occur"
     (`au2024continental` printed p. 34); registers listing "details on how to submit complaints or inquiries" (p. 35).
     Recommendation to member states; implementation UNVERIFIED.
   - Kenya: "7.1.4 Develop a complaints and redress mechanism for citizens to report AI-related concerns" (`kenya2025ai`
     Table 5.8, printed p. 81); "define AI rights" (p. 82); existing statutes give "some redress mechanisms" (p. 53).
     Planned; existence by Dec 2026 UNVERIFIED.
   - Chile: systems are to inform users "cómo el sistema ha obtenido sus predicciones o resultados" (`chile2024aprueba`
     Principle 1(d), p. 5); no procedure; keyword search found no individual remedy in 18 pp.
   - Japan, Nigeria, Brazil: no record or recourse (`japan2025act` art. 16 and search for 罰, 申立, 苦情, 救済: 0 hits;
     `fmcide2025national` keyword search: 0 hits; `mcti2025ai` pages read).
3. **Competence framed as the citizen's duty or burden.** Japan: citizens "shall … deepen their understanding of and
   interest in AI-related technology" (`japan2025act` art. 8, card's rendering; no official translation opened). AU:
   "People who are in the workplace will need to demonstrate that their skills are up to date" (printed p. 47).
   Nigeria: skills to "advocate for their rights" (p. 29).
4. **China: CSET's translation holds; a companion 2025 text widens the competence cell.**
   - No mistranslation changes what L344–346 or Tables 1–2 rely on (`jcwyh2025shiyong` Summary, Critical notes); three
     rendering notes (育人 as "training", the "[detection]" gloss, 弱势群体).
   - The same use guide asks pupils "学会批判性使用生成式人工智能" (§四(四), L130), so the docility reading rests on the
     values clauses (§一 L91, §二 L93, L95).
   - The general-education guide posted the same day teaches "基础质疑意识" in primary school (`jcwyh2025tongshi`
     §三(一), L102) and "批判意识" in junior school (§三(二), L107), for "全体中小学生" (preamble, L89); keeps an
     AI-literacy growth file on each pupil (§四(三)2, L126) and encourages literacy as an evaluation item (§四(三)3,
     L127). Provenance of the eol.cn reprints is UNVERIFIED.
5. **Brazil weights the plan to market and sovereignty.** Training 5.0%, business innovation 59.9%, regulation 0.4%
   (`mcti2025ai` p. 26); requalification "to meet the growing market demand" (p. 32); "a real race to guarantee
   dominance" (p. 9).
6. **Nigeria's success claim.** Equip "at least 70%" of 16–35-year-old workers with AI skills to "reduce unemployment by
   five percentage points" (`fmcide2025national` box 1.4.3.2.1, p. 35); outcome counted as "Increased number of
   individuals with AI skills" (p. 40).

### Cells and sentences it would change

Sentences: L561–566 (C27), L602–604 and L80–81 (C28), L344–345 with L592 and L629 (C29), CSET reliance (C30), L631
and L633 (C31), L593 (C32), L605–608 (C33), L496–497 (C34), Table 2 candidate cells (C35).

**Table 1 (L575–596).**

| Row | Tool | Competence | Control | Record | Recourse | Change |
|---|---|---|---|---|---|---|
| China (L592) | partial | **yes, as a norm** (`jcwyh2025tongshi` L89; carded `moe2026notice` gives yes) | no | partial | no | competence narrowed upward; other cells supported (`jcwyh2025shiyong` L99, L102, L118, L120, L124) |
| India (L593) | partial | partial | partial? | no | partial? | not a new card: held `meity2025india` gives control partial (p. 12) and recourse partial (pp. 32–33, 42); admission question already open (V5_NOTES §5, ADJUDICATION G16) |
| new: African Union | no | partial | no | partial, in form | partial, in form | `au2024continental` pp. 34–35, 46–48 |
| new: Kenya | no | partial | partial, in form | no | partial, planned | `kenya2025ai` pp. 68, 76, 81 |
| new: Nigeria | no | partial | no | no | no | `fmcide2025national` pp. 29, 35 |
| new: Brazil | no | partial | no | no | no | `mcti2025ai` pp. 26, 31–32, 50 |
| new: Chile | no | partial | partial, in form | partial, in form | no | `chile2024aprueba` pp. 5, 7, 10 |
| new: Japan (statute) | no | partial | no | no | no | `japan2025act` arts. 8, 15, 16 |

**Table 2 (L623–637)**, cells the cards support or would add (DRAFT_v6 numbers):

| Error | Current cell | Card effect |
|---|---|---|
| 5 docility | China (2025 guide) made | supported on values clauses; narrowed by the guide's own critical-use clause (`jcwyh2025shiyong` L130) and by `jcwyh2025tongshi` L102, L107 |
| 7 record over the voice | China in part | supported (`jcwyh2025shiyong` L118, L120; `jcwyh2025tongshi` L126) |
| 9 reader class | China made | supported (`jcwyh2025shiyong` L99, use graded by stage) |
| 4 selective provision | — | Brazil in part, if admitted (`mcti2025ai` pp. 26, 32) |
| 12 oversold promise | — | Nigeria, if admitted (`fmcide2025national` p. 35) |
| 13 mismeasured progress | — | Nigeria (p. 40), China 2025 general guide (`jcwyh2025tongshi` L127, L139), if admitted |
| 11 blame and stigma | — | Japan art. 8, AU p. 47: duty and burden placed on the citizen, not blame; bears on the [NEEDS] at L496–497 (author's call 3) |

### Counter-evidence (new)

- Non-binding African texts name redress, remedy and complaint routes for affected persons (`au2024continental` p. 34;
  `kenya2025ai` p. 81). The draft's "No row gives a record or a remedy" (L604) survives only because "can enforce" is
  in it.
- The Chinese use guide does teach critical use (`jcwyh2025shiyong` L130).

### Still open

- UNESCO teachers' framework (`miao2024ai`): BLOCKED (UNESDOC 403).
- Official English translation of Japan's Act: not opened; every rendering on `japan2025act` is the drafter's.
- moe.gov.cn originals of the two 2025 Chinese guides; Brazil's Portuguese edition; Chile's AI bill: not opened.
- Whether AU registers or Kenya's 7.1.4 mechanism exist: UNVERIFIED.

---

## Topic 6. Scholarship and novelty (facet RS, part; 6 cards + RS_NOVELTY_SEARCH.md)

**Question.** Is the contribution new (L86–108 and the [NEEDS] at L97–103)?

### What the cards establish

1. **The comparison with literacy's history is not unclaimed.** Knaus sets AI beside print literacy "genealogically"
   and faults AI-literacy concepts that "reduce the subject to a mere (tool) user" (`knaus2025why` p. 473), but reads
   the history as a success to copy ("The school became the social venue for this literacy", p. 483). Balán likens
   Microsoft's African skilling to "colonial education's production of clerks" (`balan2026skills` p. 9, §7).
2. **One voice's programme is already criticised as product-tied and credential-counted.** Balán: the rhetoric
   "conceals a product-first strategy" (p. 6, §4.2; Table 2, p. 7); "turning ethical fluency into a form of digital
   credentialism" (p. 8, §6.1); 15 Microsoft texts, one coder (p. 3). Her subject is the learner; "recourse",
   "contest", "redress" do not occur (whole text searched).
3. **AI literacy has been turned toward the affected person, with recourse named as a principle.** Civil society
   defined as "the groups of individuals affected by AI systems" (`dominguez2023responsible` p. 4); recourse principle
   quoted from Murad (p. 4, Table 1). Remedy: more teaching of the affected person (p. 11).
4. **Making the system carry the interpretive burden is prior.** "Health-literate AI" (`ivic2026building`, abstract
   only); Nama (held card, abstract only).
5. **One more skills-gap critique** (`shapiro2026metacognitive`, abstract only).
6. **Agent records and who controls them are a 2026 ethics topic.** "the record is evidence without a court"
   (`li2026accountability` p. 1); "The organization chooses which workflow receives integrated capture" (p. 15).
   Read as the author's R1 manuscript, not the version of record.
7. **Novelty search verdict (RS_NOVELTY_SEARCH.md, 4 Dec 2026).** C1 (error-by-error test against named voices) and C2
   (the five-goods sort) survive, narrowed; C3 (republican domination of the deployer over the people its system acts
   on; design carrying the burden) does not hold as novelty (Maas 2022; Nama; Ivic). Searched: Consensus, Crossref,
   arXiv, web search. Scholar Gateway denied; OpenAlex and Semantic Scholar keyword search HTTP 429; ACM DL, Google
   Scholar, Scopus, Web of Science, PhilPapers not searched.

### Cells and sentences it would change

- No table cell. Sentences: L87–97 (C36), the novelty [NEEDS] L97–101 (C37), the business-ethics [NEEDS] L102–103
  (C38), Table 3 competence row L822 (C39), and Balán's independent support for errors 4, 8, 13 at L321–325,
  L415–418, L510–514, L548–549 (C40).

### Counter-evidence (new)

- Knaus draws the opposite lesson from the same history (`knaus2025why` p. 483): the remedy for a new medium is more
  education.
- Balán's colonial analogy (p. 9) means the paper is not the first to read a firm's AI skilling through colonial
  education.

### Still open

- Full texts of Nama 2026b (`nama2026from`), Shapiro 2026, Ivic 2026: BLOCKED.
- Databases not searched (above). Unopened lead, title only: "Limitations of AI Skilling Programs in India"
  (doi 10.52783/jier.v4i2.1173), UNVERIFIED.
- Martin 2019 pp. 837–843 not read closely (held card partial).

---

## Topic 7. Normative theory (facet RS, part; 3 cards + held cards re-read)

**Question.** Are Pettit, Gädeke and Bartha used correctly (L196–200, L217–225, L712, L762–772, L823, L840)?

### What the cards establish

1. **Gädeke's test is structural enablement, not the length of the relation.** Held card `gadeke2020mugger`:
   episodic power counts "only where the power is structurally enabled (p. 214)"; RS report §4.2 quotes p. 214:
   "episodic forms of power are only instances of domination when the relevant power is itself structurally enabled".
   On Pettit's own view, as Gädeke reports it, the mugger is domination (p. 202, n. 13, per RS §4.2 and the held card).
   Hoeksema 2025 n. 19 (p. 28 by page markers) asks whether digital environments leave any episodic power (RS §4.2;
   not on the held card; UNVERIFIED by me).
2. **Republican domination has been applied to the deployer and the people its system acts on, with a bank case.**
   "The user is the bank that implements the system and applies it to its customers: the system's end-users"
   (`maas2022machine` p. 1495); domination by degree rises "if there is only one bank available" (p. 1497); remedies:
   "external control mechanisms" (p. 1498) and contestability by design (p. 1499). Maas cites Gädeke for structure
   (p. 1495, n. 2).
3. **Explanation is necessary but not sufficient; law gives the teeth.** "Whereas explainability is arguably a
   necessary condition for accountability, it is not sufficient." (`maas2025making` p. 33); what does provide the
   guarantee is "regulation and legislation enforced by a democratically legitimate body" (p. 33).
4. **A procedural-legitimacy ground for "owed" that does not turn on episodic vs structural.** "those subject to the
   decision should have the opportunity and ability to understand why the decision has been made" and should have
   contestation and review (`lazar2024automatic` p. 14); participation is not enough while "the ultimate decision …
   sits with the company deploying it" (p. 16). Narrowed: the "how" and "who" standards "matter most when the stakes are
   high, and when power is used for the purposes of governance" (p. 16). Preprint pagination.
5. **Bartha used accurately** (RS §4.1, held card `bartha2019analogy`, SEP §3.5.2 re-read this run), with one caveat:
   the draft does not state the "prior association" for the accommodated veto, which §3.5.2 says is "The first order of
   business".

### Sentences it would change

- L217–219 (C41), L220–225 (C42), L762–765 (C43), L767–772 (C44), L823/L840 (C45), L839–845 (C46), L196–200 and
  L712/L728 (C7, C47).

### Counter-evidence (new)

- Maas treats a second provider as lowering domination (`maas2022machine` p. 1497), close to the Pettit–Taylor view
  the draft rejects at L767–772.

### Still open

- Pettit 2012, Bartha 2010, Almada 2019, Buhmann et al. 2020: BLOCKED. Hoeksema n. 19: on RS's reading only.
- Kim and Routledge 2022, Scherer et al. 2023: held, not re-read this run.

---

## Topic 8. Historical primaries (facet RH; 10 cards + LIBRARY_L §3)

**Question.** Do the primary texts say what the secondary sources report (L251, L254–255, L281–283, L296–302,
L337–340, L387–388, L432–433, L736–738, L775–776)?

### What the cards establish

1. **The 1919 decree reads eight.** "Все население Республики в возрасте от 8 до 50 лет, не умеющее читать или писать,
   обязано обучаться грамоте" (`snk1919dekret` para. 1, pp. 845–846, 1943 reprint page image and zoomed crop).
   Gluschenko prints "от 6 до 50 лет" in her own words, citing a 1920 pamphlet not seen (`gluschenko2015sovetskiy`
   p. 250).
2. **Para. 8 does not plainly reach the learner.** It makes liable "Уклоняющиеся от установленных настоящим декретом
   повинностей и препятствующие неграмотным посещать школы" (`snk1919dekret` para. 8, p. 846); the literate's teaching
   duty is "трудовой повинности" (para. 3); the learner "обязано обучаться" (para. 1). "Up to criminal liability" for
   the learner is Gluschenko's reading (`gluschenko2015sovetskiy` p. 250).
3. **Boutwell objected to a proposed restriction in the District.** "My chief objection to this proposed restriction
   is …" (`congress1866globe` p. 310, col. 1, 18 Jan 1866); the South Carolina and Alabama sentence predicts
   administration there; "Our inspectors and examiners are in favor of suffrage … Every doubt is given to the
   applicant" (Massachusetts, same page). Which motion "this proposed restriction" names is UNVERIFIED.
4. **Scofield verified** at Globe p. 180, 10 Jan 1866, with a next sentence applying the loop to the District
   (`congress1866globe` p. 180, col. 1).
5. **"Quoting Stevens" is Edward W. Stevens Jr. 1988, p. 85** (`branch2015mockery` p. 48 and works cited).
6. **Antonio reports the women's complaint and concedes it.** The quoted sentence is in oratio obliqua under "Queritur
   … alter sexus" (`antonio1672bibliotheca` p. 337, page image); his own voice begins "At nec audebimus" (p. 338).
   "Around 1648" is Castillo Gómez and Martínez's dating of BNE Mss/7343 (`castillogomez2024writing` p. 25); UNVERIFIED.
7. **Phule's page cannot be settled.** The words are verbatim, subject "the Bhats", in Part 7 "Brahma, Mahar, Kunbi
   (Tiller)" (`phule1991slavery`); "49" and "50" are a 98-page transcription's footers, not the 144-page 1991 book's.
8. **My Duties: the seven-quality list is Murray's.** Murray 1929 p. 177, checked on the page image by the lead
   (LIBRARY_L Addendum): "There are many examples of self-help, punctuality, industriousness, benevolence,
   truthfulness, thrift, and obedience." The same page: "I found the book-shop at Lovedale well stocked with copies of
   *My Duties*." Murray p. 180 (snippet reading, LIBRARY_L §3; not page-image checked): "It is by no means clear for
   instance why these business-like habits of the British are to be preferred to the unbusiness-like habits of the
   African." Kallaway p. 63 quotes the list (`kallaway2022knowledge`); the 1912 edition differs and has a civic lesson
   to "make known to their rulers any evils" (`murdoch1912duties` p. 162, OCR) alongside lessons on reverence.
9. **Whitbread argues for schooling the poor on docility grounds.** "an enlightened peasantry, frugal, industrious,
   sober orderly, and contented" (`hansard1807poorlaws` c. 917); in June he rejects Wharton's sorting examination
   (c. 802) and keeps "a lower order" (c. 801), per the held card `hansard1807parochial`.
10. **Castillo Gómez and Martínez pp. 23, 27 verified** (`castillogomez2024writing`).

### Cells and sentences it would change

- No table cell. Sentences: L736 (C48), L737 (C49), L254–255 and L775 (C50), L281–283 (C51), L251 (C52), L300–302
  (C53), L297–298 (C54), L339–340 (C55), L432–433 / L775–776 and error 5 (C56), L337–338 and L387–388 (C57).

### Counter-evidence (new)

- Boutwell contrasts Massachusetts examiners who give "every doubt" to the applicant (`congress1866globe` p. 310).
- Antonio concedes the complaint and builds a register of learned women (`antonio1672bibliotheca` p. 338).
- *My Duties* (1912) teaches petitioning rulers "in a proper spirit" (`murdoch1912duties` p. 162 image, per R-3).
- The 1919 decree shortens learners' working day by two hours with pay (`snk1919dekret` para. 5).

### Still open

- Phule 1991 page image; BNE Mss/7343; the 1920 Gosizdat pamphlet; the 1926 Bowman revision of *My Duties*; Murray
  p. 180 on the page image; the Globe locus of Cowan (not in the draft since the C-edit).

---

## Topic 9. Feasibility of the duties (facet RC, part; 6 cards)

**Question.** Are the §7 duties technically feasible now, and is "pointed the other way" right (L862–881)?

### What the cards establish

1. **Signed receipts and holder-held credentials are standardized.** RFC 9943 (Standards Track, June 2026): "Once the
   signed statement is registered, the TS issues a receipt" (`birkholz2026architecture` s. 1); a Receipt "is
   universally verifiable without online access to the TS" (s. 4). W3C VC 2.0 (Recommendation, 15 May 2025): "Example
   holders include students, employees, and customers" (`sporny2025verifiable` s. 1.2); selective disclosure (s. 2).
2. **What a receipt does not give.** "registering a Statement only proves it was produced by an Issuer"
   (`birkholz2026architecture` s. 9.2); issuers can "selectively submit some but not all the Statements they issue"
   (s. 9.3); "Verifiability of a credential does not imply the truth of claims encoded therein" (`sporny2025verifiable`
   s. 1.1); a firm may move contested cases off recorded workflows, "accountability avoidance" (`li2026accountability`
   p. 1); a record without a forum is "evidence without a court" (p. 1).
3. **Signed delegation and agent receipts already exist for the principal who sends the agent.** South et al.: users
   "securely delegate and restrict the permissions and scope of agents" (`south2025authenticated` p. 1); an agent can
   "provide an auditable receipt of the actions taken and the resources accessed" (p. 10, between agents). Unreviewed
   preprint. Mastercard: "Consumers will have complete control over what the agent is allowed to purchase on their
   behalf" and a "process to help clarify agentic transactions that may be unfamiliar or unrecognized"
   (`mastercard2025unveils` "Going deeper"); announced, future tense.
4. **Visa's TAP serves the merchant; adoption is at test stage.** Every problem the launch names is the merchant's,
   e.g. "Preserving visibility into the consumer behind the agent" (`visa2025introduces` para. 2). Agentic Ready:
   "more than 140 participants" and "175+ issuers" (`visa2026expands` para. 1; subhead), a way "to test and validate
   agent-initiated transactions" (penultimate paragraph); live use claimed only by partners. Visa's own figures.
5. **No source gives a receipt to a third person a deployer's agent acts on.** South (between agents; principal),
   Mastercard (the consumer as principal), Visa (merchant), AP2 (held cards: delegating user). The step the paper
   names is unclaimed in what was read (RC report §3).

### Sentences it would change

- L862 (C58), L863–866 adoption (C59), L866–869 receipt feasibility (C60) and limits (C61), L868–869 novelty of the
  step (C62), L876–879 reader conditions (C63).

### Counter-evidence (new)

- Feasibility is not the obstacle (`birkholz2026architecture`; `sporny2025verifiable`): the duty's novelty lies in
  the holder, not the technique.
- A consumer-side limit and dispute route are announced for agent payments (`mastercard2025unveils`).

### Still open

- AP2 "non-repudiable" passages rest on held cards (`google2026agentic`, `parikh2025powering`), not re-checked at R.
- VC 2.0 implementation report; any SCITT deployment for agent actions; `mastercard2026australia` (403): not opened.
- Unopened leads, title only, UNVERIFIED: Figuera 2026 "Notarized Agents" (arXiv 2606.04193); Zhang 2026 "Right to
  History" (arXiv 2602.20214).

---

## 10. Net effect on the central finding

- **Supported:** the voices give tool and competence (all eight new voice cards); record and recourse reach the person
  only through law or regulators (Topic 1 §1; Topic 2 §1); suppliers' terms place the record and the answer with the
  deployer (Topic 3 §1).
- **Narrowed:** "a record she can obtain or a remedy she can enforce" is true in law and often false in practice
  (Topic 1 §4; Topic 2 §1); art. 86 adds little to the GDPR (Topic 1 §6); the allocation is not Microsoft's alone
  (Topic 3 §1); the supplier keeps a stop (Topic 3 §3); "no row" survives the new voices only on "enforce" (Topic 5 §2).
- **Contested:** the duration test credited to Gädeke (Topic 7 §1); "no evaluation I found has measured" what a
  credential does (Topic 4 §2, C22); possibly "no route past the agent" if approval sits in a customer-facing channel
  (Topic 3, held card, untested).
