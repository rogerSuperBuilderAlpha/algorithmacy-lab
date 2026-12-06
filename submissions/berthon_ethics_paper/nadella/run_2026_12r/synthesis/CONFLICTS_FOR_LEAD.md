# CONFLICTS_FOR_LEAD — run_2026_12r

> Agent-written (Opus 5.5, synthesis stage Y), 4 Dec 2026. None of it is the author's. Nothing here is manuscript
> text, and no option below is worded for the paper: each names a decision, not a sentence. DRAFT_v6 (frozen,
> 7fc23dbc…) is cited by line, with at most fifteen of its words, checked against the file this session. "Card" means
> `run_2026_12r/cards/<key>.md` (all verified true or corrected); "held card" means an earlier run's card in
> `literature/cards/`, cited as this run's facet reports cite it and not re-read by me; "LIBRARY_L" is the lead's
> browser reading (`verify/LIBRARY_L.md`), not a card. Error numbers are DRAFT_v6's; the run's E-tag is given in
> brackets (tag = DRAFT_v6 number + 1 from error 3 on; the accommodated veto is E3). Where a draft fact is wrong, the
> correct value and source are given for the author to flag; nothing is fixed here.

**Kinds.** *supports*: a card confirms the sentence as written. *narrows*: the sentence holds only in a smaller
scope than its words. *contests*: a card's evidence runs against the sentence. *new*: the cards raise something the
draft does not address at that line.

**Count: 63 conflicts — 25 supports, 25 narrows, 5 contests, 8 new.** The five bearing most on the central finding
are marked ★ (see the end).

---

## Topic 1. Law in practice

**C1 — "only law" gives the enforceable record or remedy. [supports]** ★
- Draft: L27 "[only law] gives the person a system acts on an enforceable record or remedy"; L79 "only European Union
  law gives".
- Cards: `garante2021foodinho` §3.3.6, ORDINA (EUR 2.6m); `garante2024foodinho` §4.5.1, dispositive (EUR 5m, order to
  provide intervention, view, contest); `fpf2022automated` p. 3 ("has been effectively applied"), p. 4; `cjeu2026brillen`
  ruling 2; LIBRARY_L §2 (Ola appeal, Beslissing). No card shows a firm's own terms giving the person a record or remedy
  (RC cards; `openai2026services` s. 16.10).
- Conflict: none. Every remedy found came from law, a regulator or a court. FPF is an interested source; Ola is the
  lead's reading.
- Options: (a) stand; (b) stand and add the enforcement cases as support (author's call whether the abstract's claim
  needs a case).

**C2 — "a record she can obtain or a remedy she can enforce". [narrows]** ★
- Draft: L79–80 "a record she can obtain or a remedy she can enforce".
- Cards: `ausloos2018shattering` PDF p. 12 (26% silent; 67% of answers insufficient), p. 13 (22% satisfactory);
  `dexe2022explaining` p. 680 Table 2 note (2 of 26 no response, 3 empty), p. 693 ("not one seems to contain an exhaustive
  explanation"); `edpb2025implementation` p. 12 (74% of controllers had 0–10 requests), p. 16 ("never include extracts
  of documents"); `cjeu2023ff` paras 11, 13 (controller sent a summary; authority rejected the complaint).
- Conflict: true in law, often false in practice: the record arrives late, partial or not at all, and the person must
  start and often litigate the route. Ausloos is pre-GDPR (2017); Dexe's requests date Dec 2018–May 2021 (p. 678);
  the EDPB report is a regulator's questionnaire.
- Options: (a) keep as a statement of law and mark the practice gap elsewhere; (b) narrow "can obtain"/"can enforce" to
  what the law entitles; (c) add the field evidence as a limit in §5 or §6. Author's call.

**C3 — art. 86 listed beside arts. 15(3) and 22(3). [narrows]** ★
- Draft: L604 "for some high-risk systems, an explanation from the deployer"; L80 and L27 rest on the same three
  articles.
- Cards: `beuc2026consumers` p. 4 (asks for guidelines), p. 7 n. 5 ("if the explanation under the GDPR applies, Art.
  86 AI Act will not"), p. 10 (on request), p. 11 ("risks becoming a purely formal obligation"); LIBRARY_L §1 (Arnesen,
  lead's reading, no card): "There is no right to human intervention, and affected parties have no explicit right to
  express their opinions and contest decisions"; art. 85 has "no direct connection to the right to explanation".
- Conflict: art. 86 is not of the same standing as 15(3) and 22(3): no contest right, possibly displaced by the GDPR,
  no guidance found, no case found. L604's wording is already narrow ("some high-risk systems"); L27 and L80 treat the
  three together. BEUC is an interested source; Arnesen is uncarded.
- Options: (a) keep L604 and cite art. 86 as the weakest route; (b) drop art. 86 from L27/L80's support and keep it at
  L604 only; (c) card Arnesen before any use (LIBRARY_LIST).

**C4 — "a copy of her personal data" (art. 15(3)). [supports]**
- Draft: L604 "a copy of her personal data".
- Cards: `cjeu2023ff` ruling 1, para 45 ("faithful and intelligible reproduction of all those data"), para 26
  (creditworthiness assessment is personal data); `cjeu2023ft` paras 38, 43, ruling 1 (first copy free, no reasons, any
  purpose); `edpb2023guidelines` para 97 p. 33 ("algorithmic results"), para 169 p. 52.
- Conflict: none; the right is wider than the draft's words (scores derived about her, documents where essential).
  Limit: trade secrets and "the copyright protecting the software" (`cjeu2023ff` para 43).
- Options: (a) stand; (b) the author decides whether the scope (scores, documents, free) matters to the argument.

**C5 — "a remedy she can enforce": damages for refused access. [supports]**
- Draft: L79–80 "a remedy she can enforce".
- Cards: `cjeu2026brillen` para 55 and ruling 2 (art. 82 compensation for "an infringement of the right of access");
  paras 60, 62 (she proves damage and causation); para 45 (first request refusable as abusive if the controller proves
  intent). Provisional text.
- Conflict: supports "enforce" for the access right; the burden sits with her. The reach to the art. 15(3) copy is
  the card's inference from `cjeu2023ff` para 32, not the Court's holding.
- Options: (a) stand; (b) cite *Brillen* if a case for "enforce" is wanted, with the inference labelled.

**C6 — art. 22(3) holds under the contract exception; "The stronger party writes the contract." [supports]**
- Draft: L715 "at least the right to obtain human intervention"; L716 "The stronger party writes the contract."
- Cards: `garante2024foodinho` §4.5.1 (not "l'assenza di base giuridica … bensì l'omessa adozione delle necessarie
  misure"), §4.5.4 (contract for platform work, "con conseguente applicazione dell'art. 22, par. 2, lett. a)");
  `garante2021foodinho` §3.3.6; `wp292018guidelines` PDF p. 23 (narrow necessity), p. 27 ("a simple way"), p. 21 (no
  "fabricating human involvement"); `pi2026push` p. 9 ("Contestation can be preemptively limited through contractual
  design").
- Conflict: none for L715–716. The Garante also shows the floor arriving only after own-motion inquiries and missing
  three years after the first order (`garante2024foodinho` §6(f)).
- Options: (a) stand; (b) add an enforcement case as support for the L715 sentence.

**C7 — the accommodated veto: "the yielding is the legislature's", and Bartha's second condition. [contests]** ★
- Draft: L727–728 "no voice I read relies on the contract exception, and the yielding is the legislature's"; L712
  "fails Bartha's second condition".
- Cards: `garante2024foodinho` §4.5.1 (the company argued the contract exception against art. 22) and §4.5.4; `pi2026push`
  p. 9 (contractual foreclosure of contestation, C40); RS report §4.1 on held card `bartha2019analogy` (SEP §3.5.2:
  "The first order of business is to make the prior association explicit").
- Conflict: deployers outside the fifteen voices do rely on the contract exception and write the contracts; the
  yielding in the Foodinho case is a deployer's invocation, met by a regulator holding the 22(3) floor. "No voice I
  read" stays true of the fifteen, but the disanalogy the draft calls critical (a feature of law, not of distribution)
  depends on which feature carries the historical error, and the draft does not state the prior association. If the
  critical feature is the outcome (the weaker party shut out under the stronger party's terms), the disanalogy may not
  be critical; if it is who yields (the institution professing openness), the draft's reading holds.
- Options: (a) keep the error out and state the prior association explicitly (author's call); (b) reconsider whether
  the error returns to Section 3 with a deployer-side present form; (c) keep as is and note the Garante cases as the
  floor that limits the veto.

**C8 — Table 3 precedent: art. 22(1) as a prohibition in principle (*SCHUFA*). [supports]**
- Draft: L821 "GDPR art. 22(1) as a prohibition in principle".
- Cards: `wp292018guidelines` PDF p. 23 (art. 22(1) read as a general prohibition with exceptions). RL report §3:
  CELLAR metadata search found no CJEU art. 22 judgment after *SCHUFA* other than C-203/22 (not a card).
- Conflict: none.
- Options: stand.

**C9 — third duty: "a copy of the part that concerns her" and its legal precedent. [narrows]**
- Draft: L868–869 "gives her a copy of the part that concerns her"; L823 "a record and a reader owed to them".
- Cards: `cjeu2023ff` ruling 1, para 32; `cjeu2023ft` ruling 1; `edpb2023guidelines` para 99 p. 33. Card notes
  (`cjeu2023ff` Critical notes): the GDPR copy covers her personal data, not a log of an agent's actions that is not
  her personal data.
- Conflict: the GDPR copy is a close precedent but stops where the agent's action log is not personal data about her.
- Options: (a) cite the GDPR copy as the nearest legal precedent with that limit; (b) leave §7 without a legal
  precedent for the copy. Author's call.

## Topic 2. Affected persons

**C10 — law's route in practice: two official inquiries. [narrows]**
- Draft: L27 "an enforceable record or remedy"; L604 "European Union law … does".
- Cards: `rcrobodebt2023report` p. xxvii ("the debt notices gave no explanation"), p. xxviii (review "virtually
  impossible to ascertain"; DHS "ignoring the decisions"), p. xxix (redress by Federal Court, class action, refunds);
  `tk2020ongekend` p. 57 (objections could not be grounded), p. 26 (parents lost at the Raad van State until Oct 2019),
  p. 7 ("nog niet rechtgezet"); `vaccaro2021contestability` p. 318:1 (change "by turning to the press").
- Conflict: "law put it there" did not mean she got it: formal objection and review existed and failed until courts,
  class actions, parliament or the press acted. Robodebt is Australian and rule-based, not GDPR; Toeslagen is in the
  EU but the pages read do not show the GDPR route being used; court outcomes are the inquiries' accounts.
- Options: (a) use as evidence that law's route is slow and incomplete (supports the need for §7's design duties);
  (b) leave out, since neither tests the GDPR routes the draft cites.

**C11 — a state deployer as a present instance of errors 10 and 7. [new]**
- Draft: L465 "Disclosure, the first remedy of AI ethics, gives notice of this kind." (error 10 [E11]); L398 "The
  record exists" (error 7 [E8]).
- Cards: `rcrobodebt2023report` p. xxvii (notices "gave no explanation"), p. xxiv (onus on recipients), p. xxvi (no
  phone number, "so as to force them to respond online"); `tk2020ongekend` p. 57 (missing documents not named), p. 6
  (information "slechts gedeeltelijk, vertraagd of niet").
- Conflict: the draft's present forms of errors 10 and 7 rest on firms; two official findings show the same allocation
  by a state deployer of an automated system. The voices are firms, states and international bodies, but no state is
  shown here as a deployer.
- Options: (a) admit as present instances (cases, not voices); (b) leave out to keep the voices as distributors.

**C12 — the self-justifying gate's second half "is not shown in the present". [supports]**
- Draft: L290–291 "the second half of the loop, and with it the error, is not shown in the present".
- Cards: `rcrobodebt2023report` pp. xxiv, xxvi–xxvii and `tk2020ongekend` (pages read): deployers act on a failure to
  answer or prove, not on lack of understanding; `vaccaro2021contestability` (no direct bearing).
- Conflict: none found; search was limited to these cards (RA report §6).
- Options: stand.

**C13 — contest routes can legitimate adverse outcomes. [new]**
- Draft: Table 1 recourse column (L576–596); §7 reader duty L871–881, "The person chooses the reader" (L876).
- Cards: `yurrita2023disentangling` p. 15 ("participants were happy to endorse negative outcomes if explanations and
  contestation mechanisms were in place"), p. 9 (contestability raises procedural fairness; human oversight no effect,
  BF01 = 7.43).
- Conflict: the draft treats recourse as a good owed; this card shows a risk it does not discuss (a contest route that
  produces acceptance). Third-person vignettes, one scenario.
- Options: (a) meet it in §6 objections; (b) note it as a limit of the recourse duty; (c) leave out (perception study).

## Topic 3. Supplier–deployer contracts

**C14 — the record "is kept for the deployer". [supports]**
- Draft: L398 "and it is kept for the deployer".
- Cards: `microsoft2026products` Appendix A (Microsoft "logs, or enables Customer to log"), "Data Subject Rights"
  (redirect to Customer), "Processor and Controller Roles"; `google2026cloud` s. 9.2.1; `openai2026data` s. 2.4;
  `li2026accountability` p. 15 ("The organization chooses which workflow receives integrated capture").
- Conflict: none; the cards give the contractual basis the line lacks. All three firm documents are interested
  sources; the DPA nowhere mentions AI, Copilot or agents (keyword search).
- Options: (a) stand; (b) cite the DPA as the contract basis.

**C15 — "Microsoft's products and terms answer it in the deployer's favour". [narrows]** ★ (with C16)
- Draft: L653–654 "Microsoft's products and terms answer it in the deployer's favour".
- Cards: `google2026cloud` s. 4.1, s. 9.2.1; `openai2026data` s. 1.1, s. 2.4, Schedule 1 item 4; `openai2026services`
  s. 4.3, s. 16.10; `pi2026push` p. 8 (Workday "positioning itself as a technical vendor rather than an employer").
- Conflict: the allocation is common to all three suppliers' business terms and follows the GDPR's default
  controller–processor split (`microsoft2026products` Critical notes); it is not Microsoft's alone.
- Options: (a) keep Microsoft as the case and note the pattern is shared; (b) widen the claim to the suppliers; (c)
  leave as is (L677 already says the argument rests on allocation across voices).

**C16 — the deployer "holds every control". [narrows]** ★
- Draft: L656–657 "the organization deploying it … holds every control".
- Cards: `openai2026services` s. 8.1 (OpenAI may suspend an End User if the customer does not), s. 8.2 and Definitions
  ("Security Emergency" includes "credible risk of harm, infringement of third-party rights").
- Conflict: the supplier keeps a stop power that harm to a third person can trigger; the affected person cannot invoke
  it. "Every control" is too wide by one control, and that one is not hers either.
- Options: (a) narrow "every control" to the controls the person could use; (b) note the supplier's retained stop as
  part of the allocation (it strengthens "not hers").

**C17 — "The duty runs to the customer"; the third person has no right under the terms. [supports]**
- Draft: L611 "The duty runs to the customer"; L475 "She has no right under it".
- Cards: `openai2026services` s. 4.3 ("solely responsible for all use of the Outputs"), s. 13.2 (indemnity), s. 16.10 ("no
  intended third-party beneficiaries").
- Conflict: none; a cross-supplier pattern.
- Options: stand.

**C18 — one direct right of the data subject in Microsoft's business terms. [new]**
- Draft: L611–612 "the person whose safety is at stake has no claim under the terms"; L475.
- Cards: `microsoft2026products` Appendix C s. 2 ("Microsoft shall indemnify a data subject" for damage from disclosure to
  a non-EU/EEA government), s. 3 (she "bears the burden of proof"), s. 5 (individual claims only).
- Conflict: the draft's sentences concern the Product Terms and Services Agreement and stay true; the DPA gives a data
  subject one narrow direct right, which the draft does not mention.
- Options: (a) leave out (not the terms cited); (b) note as the single exception if the draft generalizes about
  Microsoft's terms.

**C19 — "The customer has no route past the agent": the request-information step. [supports]**
- Draft: L271 "The customer has no route past the agent".
- Cards: `microsoft2026request` "Important" box ("Requests can't be sent to users outside of your tenant"), field list
  (reviewers named by e-mail by the maker), "Common use cases" (deployer's staff).
- Conflict: none for this feature; it is not the approval gate L270–271 cites (`microsoft2026enabling`, held card).
- Options: (a) stand; (b) add the tenant sentence as the stronger quotation if wanted.

**C20 — approval "inline in the channel where the agent is deployed" may put the customer in the approver's seat.
[contests]** ★ (runner-up)
- Draft: L271–272 "no say over who may halt it"; L271 C-edit quoting the roadmap.
- Cards: held card `microsoft2026enabling` Summary ("so the approver is whoever is chatting with the agent"; the card's
  inference) and key fact ("Approval requests appear inline in the channel where the agent is deployed, including
  Microsoft Teams and Microsoft 365 Copilot"); RC report §5 flag.
- Conflict: if an agent with approval gating is deployed on a customer-facing channel, the approval prompt would reach
  the customer chatting, which would give her a say over one action. Not tested: which channels are supported, and
  whether the toggle is usable there, are UNVERIFIED; the held card's "whoever is chatting" is an inference.
- Options: (a) check the channel list before relying on L271–272 (LIBRARY_LIST); (b) narrow the sentence to
  deployments on the deployer's own channels; (c) keep, if the check shows customer channels are excluded.

## Topic 4. Present counterparts

**C21 — "I found no independent evaluation of any of the programmes". [narrows]**
- Draft: L234 "I found no independent evaluation of any of the programmes".
- Cards: `dsit2026evaluation` §1 (Ipsos "independent evaluation"), Executive summary (process phase; RCT dropped);
  `brenoe2026using` Abstract (university-run RCT, ends 31 Dec 2028; independence UNVERIFIED); `roodman2026reviewing` pp.
  1–2 (Anthropic-authored review of job training); `hyman2025how` pdf p. 2.
- Conflict: true of the fifteen voices' programmes as far as searched; evaluations of other AI-skilling programmes
  exist or are under way. The DSIT evaluation is the funder's own commission.
- Options: (a) keep, scoped to the voices' programmes; (b) note that other programmes are being evaluated.

**C22 — "no evaluation I found has measured" what a credential does. [contests]**
- Draft: L513–514 "What a credential will do for its holder, no pledge says and no evaluation I found has measured."
- Cards: `stephany2026ai` pdf p. 1 (AI skills raise interview invitations by about 8–15 points; credentials a
  "moderate increase" over self-report), p. 3 (up to 25 points for office assistants without tertiary education, with a
  university certificate), p. 6 (one arm is a LinkedIn Learning AI certificate), p. 19 (stated preferences).
- Conflict: an experiment measures what AI credentials (including one Microsoft-affiliated platform's certificate) do
  for interview chances, in recruiters' stated choices. It is not an evaluation of Microsoft's 20 million credentials
  and not an observed outcome. Funded by the Microsoft AI Economy Institute (p. 1); all authors at the Oxford Internet
  Institute; LinkedIn's ownership by Microsoft is UNVERIFIED on any saved file.
- Options: (a) narrow to "no evaluation of these pledges' credentials"; (b) cite Stephany as the nearest measure with its
  limits and funder; (c) keep and justify why a stated-preference experiment does not count. Author's call.

**C23 — "Some voices hedge." [supports]**
- Draft: L515 "Some voices hedge."
- Cards: `roodman2026reviewing` report p. 2 ("doubtful that we currently have programs capable of meeting the
  moment"); post para. 2.
- Conflict: none; Anthropic publishes evidence against its sector's retraining promise (Anthropic-authored; general job
  training, not AI skilling).
- Options: (a) stand; (b) add as a second Anthropic hedge beside L516–517.

**C24 — "no case of an AI-literacy credential used to screen people out"; "It is not one yet." [narrows]**
- Draft: L687 "I found no case of an AI-literacy credential used to screen people out."; L688 "It is not one yet."
- Cards: `stephany2026ai` pdf pp. 1, 3, 9 ("Even self-reported skills … confer a statistically significant advantage"),
  p. 19; `microsoft2024ai` l. 104 ("66% of leaders say they wouldn't hire someone without AI skills"; interested; stated);
  `galeano2025degrees` p. 1 (1.7% of US postings in 2024), p. 6 (concentrated where a degree is required), p. 11.
- Conflict: AI skills already act as a stated screen with a measured penalty for their absence, and as an observed
  posting requirement for technical skills; the sentence holds only for "credential" and "observed screen". Valence
  differs: Stephany's authors read credentials as opening opportunity (pdf pp. 1–2).
- Options: (a) keep, scoped to credentials and observed screens; (b) cite the skill evidence as the screen forming;
  (c) reconsider "It is not one yet" (L688). Author's call.

**C25 — taxation for one's own exclusion: "who pays, and who benefits". [narrows]**
- Draft: L705–706 "I found no present counterpart the sources establish."; L706–707 "who pays, and who benefits".
- Cards: `dsit2026evaluation` §7 (reached firms "already committed"; micro-firms deterred), Executive summary (London and
  South East); `mcti2025ai` p. 26 (training 5.0%, business innovation 59.9%).
- Conflict: a present datum answers "who benefits" (the better-placed); nothing shows the excluded paying through a tax
  aimed at them, so the error still lacks a counterpart. Both sources are governments on their own programmes.
- Options: (a) keep the error out and cite the datum under the question; (b) leave as is.

**C26 — objection 4: "The evidence is mixed". [supports]**
- Draft: L788 "The evidence is mixed"; L780 "Some studies find this."
- Cards: `hyman2025how` pdf p. 2 (about $1,470 a quarter; 29% penalty for AI-targeted training; preliminary, matched);
  `roodman2026reviewing` report p. 1 (+1.7 points, $800 a year); `humlum2025unequal` Abstract (women 16 points less
  likely; prior earnings).
- Conflict: none; adds training-return and adoption-gap evidence on the same mixed side. Humlum and Hyman are thanked in
  Roodman (not independent of each other).
- Options: (a) stand; (b) add one study per side if the objection needs it.

## Topic 5. Voices beyond the US and EU

**C27 — the fifteen voices have no African or Latin American text. [new]**
- Draft: L565 "three governments (the United States, China and India)"; L563–566.
- Cards: `au2024continental`, `kenya2025ai`, `fmcide2025national`, `mcti2025ai`, `chile2024aprueba`, `japan2025act` (all
  outside the fifteen).
- Conflict: the coverage gap is confirmed; six texts are now carded. All are interested sources (governments on their
  own policy).
- Options: (a) admit some or all as voices (Table 1 rows in DELTA §5); (b) keep fifteen and state the gap as a limit;
  (c) cite them in a note only. Admission is the author's call (as ADJUDICATION G16 for the 12g texts).

**C28 — "No row gives a record or a remedy"; "nearly empty"; "The nearest approaches". [supports]**
- Draft: L604 "No row gives a record or a remedy"; L602 "nearly empty"; L80 "The nearest approaches".
- Cards: `au2024continental` printed p. 34 ("provide access to redress and remedy"), p. 35 (registers with complaint
  routes); `kenya2025ai` printed p. 81 (7.1.4, planned); `chile2024aprueba` p. 5 (Principle 1(d)); `japan2025act` art. 16
  and search (0 hits); `fmcide2025national` keyword search (0 hits); `mcti2025ai` (none in pages read).
- Conflict: holds as worded because of "enforce": the African texts give record or recourse in form only
  (recommendation, plan). Admitted, they would add "partial, in form" cells, so "nearly empty" would hold with more
  partials. None is nearer than Korea's statute or the teachers' agreement.
- Options: (a) stand; (b) if admitted, record the in-form cells.

**C29 — China: "makes the error" (error 5) and the competence cell. [narrows]**
- Draft: L344–345 "China's 2025 guide for schools makes the error (Table 2), and its 2026 framework narrows it";
  L592 China competence "partial"; L629 error 5 "China (2025 guide)".
- Cards: `jcwyh2025shiyong` §四(四) L130 ("学会批判性使用生成式人工智能"), §一 L91, §二 L93, L95 (values clauses);
  `jcwyh2025tongshi` preamble L89 ("面向全体中小学生"), §三(一) L102 ("基础质疑意识"), §三(二) L107 ("批判意识").
- Conflict: the 2025 use guide itself teaches critical use, and a companion 2025 guide posted the same day teaches a
  questioning attitude to all pupils; the error-5 cell rests on the values clauses only, and the competence cell is
  "yes, as a norm" on the companion text. The 2026 framework is not the only narrowing. eol.cn reprints; provenance
  UNVERIFIED.
- Options: (a) keep error 5 for China on the values clauses and note the critical-use clauses; (b) move China to "in
  part" for error 5; (c) change the L592 competence cell. Author's call (R-2 note).

**C30 — reliance on CSET's translation of the 2025 guide. [supports]**
- Draft: L344–346 and Tables 1–2 China cells (resting on held card `moe2025guide`).
- Cards: `jcwyh2025shiyong` Critical notes (every passage `moe2025guide` quotes compared; no mistranslation changes a
  cell; three rendering notes: 育人, "[detection]", 弱势群体).
- Conflict: none; the renderings are the drafter's reading, unverified by a second translator.
- Options: stand.

**C31 — China, errors 7 and 9 (L631, L633). [supports]**
- Draft: L631 error 7 "Microsoft; China" (in part); L633 error 9 "Nvidia, China".
- Cards: `jcwyh2025shiyong` §三(三) L118 (crisis reports), L120 (archive data for management), §三 L99 (use graded by
  stage); `jcwyh2025tongshi` §四(三)2 L126 (growth file, access not stated).
- Conflict: none.
- Options: stand.

**C32 — India row. [narrows]**
- Draft: L593 India "partial | partial | no | no | no".
- Cards: none new. Held card `meity2025india` p. 12 (control partial), pp. 32–33, 42 ("Mandate grievance redressal
  mechanisms"; recourse partial); RV report §3.
- Conflict: the row rests on `pib2025soar` alone (run_2026_12 VOICES_MAP §7); the held MeitY card would change control
  and recourse to partial. Already open under V5_NOTES §5.
- Options: (a) rebuild the row on MeitY; (b) keep and state the text the row rests on.

**C33 — Korea's art. 3(2) right is unique among the voices. [supports]**
- Draft: L605–608 (Korea's "impacted person" explanation).
- Cards: `japan2025act` arts. 8, 15, 16; search for 罰, 申立, 苦情, 救済 (0 hits): no equivalent right.
- Conflict: none. Renderings of Japan's Act are the drafter's; no official translation opened.
- Options: stand.

**C34 — "No voice I read blames people without the competence": the duty placed on citizens. [new]**
- Draft: L496 "No voice I read blames people without the competence for their condition."; [NEEDS] L496–497 (author's
  call 3).
- Cards: `japan2025act` art. 8 (citizens to deepen understanding and cooperate with state measures; drafter's
  rendering); `au2024continental` printed p. 47 ("People who are in the workplace will need to demonstrate that their
  skills are up to date"); `fmcide2025national` p. 29 (skills to "advocate for their rights").
- Conflict: L496 holds (duty and burden, not blame), but the new texts give a statutory and policy form of the burden
  that error 11's [NEEDS] asks about.
- Options: (a) use under author's call 3 if error 11 is redefined to include allocation; (b) leave out.

**C35 — Table 2 cells the new voices would add. [new]**
- Draft: L628 (error 4), L636 (error 12), L637 (error 13).
- Cards: `mcti2025ai` p. 26 (5.0% vs 59.9%), p. 32 ("to meet the growing market demand") for error 4; `fmcide2025national`
  p. 35 (70% target, unemployment down five points) for error 12; `fmcide2025national` p. 40 and `jcwyh2025tongshi`
  L127, L139 for error 13.
- Conflict: none with the draft as written; these cells exist only if the voices are admitted (C27).
- Options: follow the ruling on C27.

## Topic 6. Scholarship and novelty

**C36 — the critics paragraph. [new]**
- Draft: L87 "Others have set AI literacy beside literacy's history."
- Cards: `knaus2025why` p. 473 (AI-literacy concepts "reduce the subject to a mere (tool) user"), p. 483 (history read as
  success: "The school became the social venue for this literacy"); `balan2026skills` p. 9 (colonial-education
  analogy), p. 6, p. 8; `shapiro2026metacognitive` (abstract only).
- Conflict: two works the paragraph does not cite make the comparison; Knaus draws the opposite lesson.
- Options: (a) add Knaus and Balán to the paragraph; (b) add Knaus as the counter-reading; (c) Shapiro only after a full
  read.

**C37 — the novelty [NEEDS] note. [narrows]**
- Draft: L100 "no work found tests the comparison error by error"; L98–101 sources and dates.
- Cards: RS_NOVELTY_SEARCH.md verdict (C1, C2 survive narrowed; C3 fails); `knaus2025why`; `balan2026skills`;
  `dominguez2023responsible` p. 4 (affected persons; recourse principle), p. 11.
- Conflict: the claim survives only as the method (error-by-error against named voices) and the five-goods sort; the
  comparison and the turn to affected persons are prior. The dated source list must add 4 Dec 2026 (Consensus,
  Crossref, arXiv; OpenAlex and Semantic Scholar 429; Scholar Gateway denied); ACM DL, Google Scholar, Scopus, WoS,
  PhilPapers still unsearched.
- Options: the author writes the dated claim on the narrowed scope (author's call 9).

**C38 — the business-ethics [NEEDS] (Martin 2019). [new]**
- Draft: L102–103 [NEEDS] "one paragraph placing the paper in business ethics against Martin (2019)".
- Cards: `lazar2024automatic` pp. 13–16; `maas2022machine` pp. 1495–1499; `li2026accountability` pp. 1, 15–16 (*AI and
  Ethics*); `pi2026push` pp. 8–10 (FAccT). RS report §4.3: held card `martin2019ethical` partial; Martin pp. 837–843 unread
  closely; no BEQ or JBE paper found making the argument.
- Conflict: none; these are the nearest normative works for the paragraph, none in BEQ or JBE.
- Options: material for the author's paragraph; Martin to be read first (LIBRARY_LIST).

**C39 — Table 3 competence row: help built into the system. [narrows]**
- Draft: L822 "Help built into the system for the person it acts on".
- Cards: `ivic2026building` (abstract only: "health-literate AI", AI carries the interpretive burden); held card
  `nama2026from` (abstract only).
- Conflict: the duty's idea is prior in health communication and in Nama; it narrows novelty of the duty, not of the
  error test. Both abstract only.
- Options: (a) cite as precedent after a full read; (b) leave.

**C40 — Balán as independent support for errors 4, 8 and 13 on Microsoft. [supports]**
- Draft: L321 "Microsoft's skilling initiatives aim at twenty million" (error 4 [E5]); L415–418 (error 8 [E9], the firm
  teaches its own product); L548–549 (error 13 [E14], credential count).
- Cards: `balan2026skills` p. 6 §4.2 ("conceals a product-first strategy"), p. 7 Table 2, p. 8 §6.1 ("digital
  credentialism"). Card tags E5, E14 (and E7); the error-8 bearing is my mapping by content.
- Conflict: none; one-firm, one-coder discourse study.
- Options: (a) cite as independent corroboration; (b) leave.

## Topic 7. Normative theory

**C41 — "on Pettit's account". [narrows]**
- Draft: L217 "A person is dominated, on Pettit's account".
- Cards: RS report §4.2 on held card `gadeke2020mugger` p. 202, n. 13 (on Pettit's own view, as Gädeke reports it, the
  one-off mugger is domination); held card `lovett2026republicanism` §1.3 (source of the quotation). No Pettit text
  opened (Pettit 2012 BLOCKED).
- Conflict: the draft credits the definition to Pettit, quotes Lovett, and then adopts a restriction that Pettit's own
  view, as reported, does not share; the draft does not say it takes a side.
- Options: (a) attribute to Lovett's summary; (b) say the restriction departs from Pettit; (c) read Pettit 2012.

**C42 — the duration test credited to Gädeke. [contests]**
- Draft: L221 "a single refund decided by a single agent is an episode"; L222 "applies only where the relation lasts".
- Cards: held card `gadeke2020mugger` p. 214 (episodic power counts where "structurally enabled"), quoted in RS report
  §4.2; `maas2022machine` p. 1495 n. 2 (Gädeke for structure), pp. 1497–1498 (degree); `maas2025making` p. 32
  (structural); Hoeksema 2025 n. 19 (RS reading; not on the held card; UNVERIFIED).
- Conflict: Gädeke's test is structural enablement, not the length of the relation; a one-off refund by a firm's agent
  may count if the firm's power is structurally enabled (terms it writes, no forum). The L220–221 quotation itself is
  verbatim (RS §4.2).
- Options: (a) restate the restriction on structural enablement; (b) keep the restriction and give a source for
  duration; (c) use Lazar's procedural-legitimacy ground for the one-off case (C45). Author's call.

**C43 — objection 1: the power sits in the organization. [supports]**
- Draft: L764–765 "It locates it in the organization that sets the agent's limits".
- Cards: `maas2022machine` p. 1495 (the deploying "user" vs the "end-user"); `lazar2024automatic` p. 16 ("the ultimate
  decision … sits with the company deploying it"); `pi2026push` p. 8.
- Conflict: none.
- Options: stand.

**C44 — objection 2: exit. [contests]**
- Draft: L770 "Exit protects a person only if the alternatives differ".
- Cards: `maas2022machine` p. 1497 ("the degree of domination would increase if there is only one bank available").
  Partial support for the draft's reply: `google2026cloud`, `openai2026data`, `microsoft2026products` (same allocation
  across suppliers).
- Conflict: Maas treats a second provider as lowering domination by degree; the draft's reply rests on alternatives not
  differing, which the supplier cards support at the supplier level but no card shows across deployers.
- Options: (a) meet Maas's degree view in the objection; (b) cite the supplier terms as evidence that alternatives do
  not differ; (c) leave.

**C45 — the "owed" premise of §7. [supports]**
- Draft: L823 "a record and a reader owed to them"; L840.
- Cards: `lazar2024automatic` p. 14 (opportunity to understand; contestation and review), p. 16 (narrowed to high stakes
  and governance); `maas2022machine` pp. 1498–1499; `pi2026push` p. 10 ("affected parties need access to evidence").
- Conflict: none; a second ground (procedural legitimacy) beside non-domination, narrowed to governing power and high
  stakes. Lazar is the preprint.
- Options: (a) add the procedural ground; (b) leave.

**C46 — "A deployer can meet most of them in its own design". [narrows]**
- Draft: L839 "A deployer can meet most of them in its own design".
- Cards: `maas2025making` p. 33 (explainability "not sufficient"; guarantee from "regulation and legislation"); 
  `li2026accountability` p. 1 ("evidence without a court"), p. 15; `birkholz2026architecture` s. 9.3.
- Conflict: a record or explanation a deployer gives alone may not reach the person's interest without a forum or law;
  the draft's division (L839–846) already sends three parts to law, but not the forum for the record.
- Options: (a) keep; (b) add the forum to what needs law; (c) note as a limit.

**C47 — Bartha's two conditions. [supports]**
- Draft: L197 "no critical disanalogy"; L196–200.
- Cards: RS report §4.1 on held card `bartha2019analogy` (SEP §3.5.2, re-read this run; revision 25 Jan 2019).
- Conflict: none at L196–200; the caveat for the accommodated veto is C7.
- Options: stand.

## Topic 8. Historical primaries

**C48 — the 1919 decree: eight to fifty. [supports]**
- Draft: L736 "required everyone aged [C: eight] to fifty", with the bracket citing Gluschenko's "six to fifty".
- Cards: `snk1919dekret` para. 1, pp. 845–846 ("от 8 до 50 лет", page image and zoomed crop); `gluschenko2015sovetskiy`
  p. 250 ("от 6 до 50 лет", her words, citing a 1920 pamphlet not seen).
- Conflict: the official collection reads eight. The bracket presents Gluschenko's six as a variant; the official text
  does not bear it out, though a different 1920 text is not excluded.
- Options: (a) cite the decree (СУ 1919 № 67 ст. 592) for eight; (b) keep Gluschenko's six as her report only; (c) drop
  the variant.

**C49 — "up to criminal liability". [narrows]**
- Draft: L737 "up to criminal liability".
- Cards: `snk1919dekret` para. 8 (those who evade "the duties established by this decree" and who obstruct learners),
  para. 3 ("трудовой повинности" for the literate), para. 1 ("обязано обучаться"); `gluschenko2015sovetskiy` p. 250.
- Conflict: whether para. 8 reaches the learner is not settled by the text; the phrase is Gluschenko's reading, and the
  draft quotes it as hers.
- Options: (a) keep, attributed to Gluschenko; (b) cite para. 8 and say its object is unclear.

**C50 — Boutwell "asked of a literacy test in the South". [narrows]**
- Draft: L255 "Boutwell asked of a literacy test in the South"; L775 lists Boutwell among objectors.
- Cards: `congress1866globe` p. 310, col. 1, 18 Jan 1866 ("My chief objection to this proposed restriction"; South
  Carolina and Alabama as a prediction; Massachusetts examiners give "every doubt"); `branch2015mockery` p. 59.
- Conflict: the words, House, January 1866 and p. 310 hold; the question concerns a proposed restriction in the District
  and predicts administration in the South. Which motion is "this proposed restriction" is UNVERIFIED.
- Options: (a) narrow the description; (b) keep as Branch frames it.

**C51 — Scofield, January 1866. [supports]**
- Draft: L281–282 (Scofield, House, January 1866, via Branch p. 59).
- Cards: `congress1866globe` p. 180, col. 1, 10 Jan 1866 (verbatim; next sentence applies the loop to the District).
- Conflict: none.
- Options: (a) stand; (b) cite the Globe directly.

**C52 — "quoting Stevens". [narrows]**
- Draft: L251 "quoting Stevens".
- Cards: `branch2015mockery` p. 48 and works cited (Edward W. Stevens Jr., *Literacy, Law, and Social Order*, 1988, p. 85).
- Conflict: in a Reconstruction passage a reader may take Stevens for Thaddeus Stevens.
- Options: (a) identify him; (b) leave.

**C53 — Antonio "named the motive", "around 1648". [narrows]**
- Draft: L301–302 "Nicolás Antonio, writing [C: around 1648 (printed 1672)], named the motive".
- Cards: `antonio1672bibliotheca` p. 337 (complaint in oratio obliqua: "Queritur … alter sexus"; "Unde ergo sibi …"),
  p. 338 (his own voice: "At nec audebimus …"); `castillogomez2024writing` p. 25 ("written around 1648"), n. 4 (Latin
  differs from the print).
- Conflict: the words and p. 337 hold; the sentence is the women's complaint as Antonio reports and concedes it, not
  plainly his own claim. "Around 1648" is the article's dating of BNE Mss/7343, UNVERIFIED.
- Options: (a) attribute the motive to the complaint Antonio reports; (b) keep as the secondary source frames it;
  (c) date by the print only.

**C54 — Phule, p. 50. [narrows]**
- Draft: L296 "(Phule 1873/1991, p. 50)" and the [NEEDS] L297–298.
- Cards: `phule1991slavery` (words verbatim, subject "the Bhats", Part 7 "Brahma, Mahar, Kunbi (Tiller)"; "49"/"50" are a
  98-page transcription's footers, not the 144-page 1991 book's).
- Conflict: the page is not the 1991 edition's; the Part is a locator that holds.
- Options: (a) cite by Part until the page image is seen; (b) obtain the 1991 page (LIBRARY_LIST).

**C55 — *My Duties*: whose list, which edition, and the objector of the time. [narrows]**
- Draft: L339 "carried lessons on" the seven qualities (Kallaway 2022, p. 63).
- Cards: `kallaway2022knowledge` p. 62 (Murray saw it at Lovedale), p. 63 n. 60 (list quoted; Murray 1929 pp. 176–178; 1926
  Bowman revision); LIBRARY_L Addendum (Murray p. 177 on the page image: the list is Murray's words; "I found the
  book-shop at Lovedale well stocked"); LIBRARY_L §3 (p. 180, snippet reading: "It is by no means clear … why these
  business-like habits of the British are to be preferred"); `murdoch1912duties` p. 162 (civic lesson, OCR and image per
  R-3).
- Conflict: the list is Murray's description of the book's examples, not the book's words; the edition at Lovedale is
  not the 1912 text and probably not the Indian one (no Khama in the 1912 OCR). Murray's p. 180 is an objection of the
  time to the qualities taught, which error 5 does not cite. Murray has a comma before "and obedience"; Kallaway does not.
- Options: (a) cite Murray 1929 p. 177 or "quoted in Kallaway"; (b) add Murray p. 180 as the objector after a page-image
  check; (c) leave.

**C56 — Whitbread and error 9's objector; Whitbread and error 5. [narrows]**
- Draft: L433 "Davies Giddy opposed schooling the labouring poor" (error 9 [E10]); L775–776 objectors list; error 5
  [E6] at L335–342.
- Cards: `hansard1807poorlaws` c. 917 ("an enlightened peasantry, frugal, industrious, sober orderly, and contented"),
  c. 876; held card `hansard1807parochial` c. 802 (rejects Wharton's examination), c. 801 ("a lower order"), c. 803.
- Conflict: Whitbread objects to sorting readers by class but keeps the class order and argues from docility; he is a
  weak objector for error 9 and an instance for error 5 from a proponent of diffusion. The draft does not use him now.
- Options: (a) keep Thomas (Hunter para. 143) as error 9's objector; (b) use Whitbread under error 5; (c) leave.

**C57 — 1918 decree title; Castillo Gómez and Martínez pp. 23, 27. [supports]**
- Draft: L337–339 (1918 title, Gluschenko p. 250); L387–388 ("documentary elitism", p. 27; burning, p. 23).
- Cards: `gluschenko2015sovetskiy` p. 250, n. 6; `castillogomez2024writing` pp. 23, 27.
- Conflict: none.
- Options: stand.

## Topic 9. Feasibility of the duties

**C58 — "The technique already exists, pointed the other way." [narrows]**
- Draft: L862 "The technique already exists, pointed the other way."
- Cards: `visa2025introduces` para. 2 (merchant problems); `mastercard2025unveils` "Going deeper" (consumer control; a
  dispute process, announced); `south2025authenticated` p. 1 (users "delegate and restrict" agent scope). AP2's user
  constraints are already in the L866 C-edit.
- Conflict: true for Visa; for Mastercard, AP2 and South et al. the technique also serves the consumer who sends her
  own agent. None serves the third person a deployer's agent acts on, which is the paper's case.
- Options: (a) narrow "pointed the other way" to the third person; (b) keep, with the principal cases noted.

**C59 — the protocols' state of adoption. [narrows]**
- Draft: L863 "let a merchant verify that an agent is authorized".
- Cards: `visa2026expands` penultimate paragraph ("test and validate agent-initiated transactions"), para. 1 ("more than
  140 participants"), subhead (175+ issuers, 45 markets); live use only in partners' quotations. Visa's own figures.
- Conflict: the verb "let" reads as working capability; the release describes testing and readiness as of Nov 2026.
- Options: (a) date the protocols as in testing; (b) leave (the sentence describes design, not use).

**C60 — a signed receipt to the customer is feasible. [supports]**
- Draft: L867 "would give her a receipt of what the agent was authorized to do".
- Cards: `birkholz2026architecture` s. 1 (receipts), s. 4 ("universally verifiable without online access"); 
  `sporny2025verifiable` s. 1.2 ("Example holders include students, employees, and customers"), s. 2 (selective
  disclosure).
- Conflict: none; the technique is standardized (RFC 9943, June 2026; VC 2.0, May 2025). Neither names AI agents.
- Options: (a) cite the standards; (b) leave.

**C61 — what a receipt cannot prove. [narrows]**
- Draft: L866–869 (the receipt as "the start of a record of her own").
- Cards: `birkholz2026architecture` s. 9.2 ("only proves it was produced by an Issuer"), s. 9.3 ("selectively submit some
  but not all"); `sporny2025verifiable` s. 1.1; `li2026accountability` p. 1 ("accountability avoidance"; "evidence
  without a court").
- Conflict: a deployer-issued receipt proves who signed, not that the record is true or complete, and a firm can move
  contested cases off recorded workflows; the duty would need a completeness requirement and a forum.
- Options: (a) state the limit at the duty; (b) send completeness to law (L839–846); (c) leave.

**C62 — "names the affected person as one of its readers": the step is unclaimed. [supports]**
- Draft: L868–869 "names the affected person as one of its readers".
- Cards: `south2025authenticated` p. 10 (receipt between agents; principal and service provider); `mastercard2025unveils`
  (consumer as principal); `visa2025introduces` (merchant); RC report §3 (AP2, held cards).
- Conflict: none; no source read gives a receipt to a third person a deployer's agent acts on.
- Options: (a) stand; (b) use as the novelty of the duty in place of the technique.

**C63 — "The person chooses the reader". [supports]**
- Draft: L876 "The person chooses the reader".
- Cards: `sporny2025verifiable` s. 1.2 (holder presents to verifiers she picks), s. 2 (selective disclosure).
- Conflict: none; the holder–verifier model is the nearest technical support; nothing found on readers as such.
- Options: stand.

---

## The five that bear most on the central finding

The finding (L26–28, L76–81, L602–604, L650–657): the voices give tool and competence; control, record and recourse
stay with the deployer; the person acted on has an enforceable record or remedy only where law put it.

1. **C2 (narrows), L79–80.** The law half of the finding is true in law and often false in practice: a quarter of
   controllers silent, two thirds of answers insufficient, no exhaustive explanation from 26 insurers, copies routinely
   incomplete (`ausloos2018shattering` pp. 12–13; `dexe2022explaining` p. 693; `edpb2025implementation` pp. 12, 16).
2. **C3 (narrows), L604 with L27 and L80.** Art. 86 is the weakest of the three routes: no contest right, possibly
   displaced by the GDPR, no guidance (`beuc2026consumers` pp. 7, 11; LIBRARY_L §1).
3. **C7 (contests), L712 and L727–728.** Deployers do rely on the contract exception, and a regulator holds the 22(3)
   floor against it (`garante2024foodinho` §4.5.1, §4.5.4); the "critical disanalogy" depends on a prior association
   the draft does not state.
4. **C16 (narrows), L656–657, with C15.** The deployer does not hold every control: the supplier keeps a stop that harm
   to a third person can trigger (`openai2026services` s. 8.2, Definitions), and the allocation is common to all three
   suppliers (`google2026cloud` s. 9.2.1; `openai2026data` s. 2.4).
5. **C1 (supports), L27 and L79.** "Only law" holds: every remedy found came from law, a regulator or a court, none from
   a firm's terms (`garante2021foodinho`; `garante2024foodinho`; `cjeu2026brillen` ruling 2; LIBRARY_L §2).

Runner-up: **C20 (contests), L271–272**, if the approval channel can be customer-facing (held card, untested); and
**C28 (supports), L604**, the "no row" sentence surviving six new voices only on "enforce".
