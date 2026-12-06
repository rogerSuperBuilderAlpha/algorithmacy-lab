# Adjudication of run 2026-12r (stage J)

*Agent-written by the adjudicator (Claude, Opus 5.5), 4 Dec 2026. None of it is the author's, and nothing here is
manuscript text: no sentence below is offered for the paper, and each ruling describes a change without wording it.
Inputs: `synthesis/CONFLICTS_FOR_LEAD.md` (C1–C63), `synthesis/DELTA.md`, the cards in `cards/`, `verify/LIBRARY_L.md`,
`manuscript/DRAFT_v6.md` (read only, cited by line), rows K1–K12 of `manuscript/reviews/2026-12-r/LEAD_CHECKS.md`
(nothing else in that folder was opened), and `run_2026_12g/synthesis/ADJUDICATION.md` (format; its rulings G16, G17
and G22 are cited where they bind).*

*"Reopened" means I opened the saved file at the card's `local_path` this session and found the quoted words at the
locator. For PDFs I searched a text extraction (`pdftotext -layout`) and give the PDF page where it differs from the
card's printed page; for HTML and XML I searched a tag-stripped copy. Three page images were read by eye: the 1919
decree (`su1919_pdfpage846.jpg`), and the top and middle of Antonio p. 337 (crops of `vol2_p337_n344.jpg`). "On the
card" means I rely on the card's reader without reopening. "LIBRARY_L" and "K" rows are the lead's readings, cited as
such. Scratch extractions sit in `/tmp/adjR/`; I edited no file but this one, fetched nothing and ran no git command.*

*Rulings. **UPHELD**: the draft line must change. **UPHELD IN PART**: the line survives in a narrower form, or one of
its parts must change. **DISMISSED**: the line stands; the reason is given. **AUTHOR'S CALL**: a choice of argument
or scope only the author can make; the options and what each costs are set out. A wrong fact is always "flag to the
author with the correct value and source", never a silent fix. "Supports" conflicts are ruled DISMISSED (the line
stands) unless a lead check or my own reading finds a fault the synthesis missed.*

**Totals: 63 conflicts. UPHELD 5; UPHELD IN PART 16; DISMISSED 36; AUTHOR'S CALL 6.**

## Findings beyond the synthesis

1. **Toeslagen p. 6 is about parliament and the courts, not the parents.** C11 cites `tk2020ongekend` p. 6 for
   information given "slechts gedeeltelijk, vertraagd of niet" as the deployer's treatment of the person. Reopened (PDF
   p. 6): the sentence concerns "de beantwoording van kamervragen, het opstellen van kamerbrieven, het reageren op
   wob-verzoeken en het samenstellen van dossiers voor rechtszaken". Only "dossiers voor rechtszaken" touches parents,
   and then through litigation. The parent-side evidence is p. 57 alone ("niet had aangeven welke bewijsstukken er
   ontbraken").
2. **Pi et al. p. 9 does not show a deployer foreclosing an affected person's contest.** Reopened (PDF p. 9): "Contestation
   can be preemptively limited through contractual design: in Project Nimbus (C40), Google's contract with the Israeli
   government prevents it from withdrawing services, rendering employee protests ineffective". The foreclosed contest
   is employees' protest against their own employer's contract. It is weak support for C6 ("The stronger party writes
   the contract", L716) and none for C7.
3. **The 2021 Garante order held only because Foodinho stopped litigating.** Reopened `garante2024foodinho` (the ne bis
   in idem passage, l. 4920 of the extraction): order n. 234 of 10 June 2021 was "annullato, in un primo tempo, dal
   giudice di merito (Trib. Milano ... 12/4/2022)", set aside by the Cassazione (ord. n. 27189, 22/9/2023), and "è
   divenuto inoppugnabile, a seguito della mancata riassunzione della causa, da parte della Società". This belongs
   with C2 and C10: the route worked, slowly, after a first-instance loss.
4. **The Garante accepted that the contract exception applied.** Reopened §4.5.4: the riders work under a contract "con
   conseguente applicazione dell'art. 22, par. 2, lett. a)"; §4.5.1: the authority did not contest "l'assenza di base
   giuridica ... bensì l'omessa adozione delle necessarie misure". The prohibition in principle did yield to the
   contract; only the art. 22(3) floor was enforced. This cuts both ways for C7 (below).
5. **C32's "control partial" for India contradicts G22.** G22 (12g) ruled that if the MeitY guidelines are admitted,
   India's control stays "no" and recourse becomes "partial (recommended, not in force)". The p. 12 sutra C32 relies on
   was already on the card G22 ruled on. No new evidence reopens it.
6. **Gluschenko reads the sanction as reaching the learner.** Reopened p. 250: "декрет предполагал санкции за попытку
   уклониться от учения, вплоть до уголовной ответственности". The draft's attribution to her (L736–737) is exact; the
   doubt in C49 is about the decree, not about her.
7. **Locator to check:** the FPF quotation "has been effectively applied" (C1) is on PDF p. 5 of the saved report; the
   card gives p. 3. Whether p. 3 is the printed folio is UNVERIFIED here.

## Summary table

| Conflict | Ruling | Consequence for DRAFT_v6 |
|---|---|---|
| C1 "only law" | UPHELD IN PART | Substance holds; L27 and L79 must say one consistent thing (K7) |
| C2 record/remedy in practice | UPHELD IN PART | L79–80 stands as entitlement; the practice gap must be conceded (§5 or §6) |
| C3 art. 86 | UPHELD IN PART | Drop art. 86 from L80's support for "obtain ... enforce"; L604 stands |
| C4 art. 15(3) copy | DISMISSED | Stands |
| C5 *Brillen* damages | DISMISSED | Stands; optional cite with the inference labelled |
| C6 22(3) floor; contract | DISMISSED | Stands; Pi p. 9 is weak support (finding 2) |
| C7 accommodated veto | UPHELD IN PART | L727–728 must state the prior association and meet the Foodinho invocation; reinstating the error is the author's |
| C8 *SCHUFA* | DISMISSED | Stands |
| C9 copy as §7 precedent | DISMISSED | No line claims a legal precedent; adding one is optional |
| C10 Robodebt, Toeslagen | DISMISSED | Neither tests the cited EU routes; usable under C2 |
| C11 state deployer | AUTHOR'S CALL | Admit as cases or not; p. 6 must not be used (finding 1) |
| C12 gate's second half | DISMISSED | Stands |
| C13 contest legitimates | AUTHOR'S CALL | Meet in §6 or leave |
| C14 record kept for deployer | DISMISSED | Stands; optional DPA cite |
| C15 Microsoft's terms | DISMISSED | True of Microsoft; the shared pattern is optional support for L677 |
| C16 "every control" | UPHELD IN PART | L656–657 narrows: the supplier keeps a stop power |
| C17 duty to the customer | DISMISSED | Stands |
| C18 DPA indemnity | DISMISSED | Not the terms cited |
| C19 no route past the agent | DISMISSED | Stands |
| C20 approval channel | UPHELD IN PART | L271–272 "no say over who may halt it" narrows (K2) |
| C21 no independent evaluation | DISMISSED | Scoped to the voices' programmes |
| C22 credential not measured | UPHELD | L513–514 is false as written; narrow or cite Stephany with limits |
| C23 voices hedge | DISMISSED | Stands |
| C24 screen not yet | UPHELD IN PART | L687 stands; L688 must narrow |
| C25 who pays | DISMISSED | Stands; optional datum |
| C26 evidence mixed | DISMISSED | Stands |
| C27 new voices | AUTHOR'S CALL | Admission; count of fifteen (K11) |
| C28 "No row gives" | DISMISSED | Holds on "enforce" |
| C29 China, error 5 | AUTHOR'S CALL | The 2025 guide itself qualifies the cell |
| C30 CSET translation | DISMISSED | Stands |
| C31 China errors 7, 9 | DISMISSED | Stands |
| C32 India row | AUTHOR'S CALL | Admission per G16; if admitted, G22 governs |
| C33 Korea unique | DISMISSED | Stands |
| C34 duty on citizens | DISMISSED | L496 holds; material for author's call 3 |
| C35 new Table 2 cells | AUTHOR'S CALL | Follows C27 |
| C36 critics paragraph | UPHELD | Knaus and Balán must enter L87–97 |
| C37 novelty note | UPHELD | The [NEEDS] at L97–102 must carry the narrowed scope and the 4 Dec sources |
| C38 business ethics | DISMISSED | Material for the author's [NEEDS]; Martin unread |
| C39 help built in | DISMISSED | Abstract only; may not be cited as precedent yet |
| C40 Balán on Microsoft | DISMISSED | Optional corroboration |
| C41 "on Pettit's account" | UPHELD IN PART | L217–222 must mark the restriction as a departure from Pettit |
| C42 duration test | UPHELD | L221–222's "therefore ... only where the relation lasts" misstates Gädeke |
| C43 power in the organization | DISMISSED | Stands |
| C44 exit | UPHELD IN PART | L770–771's support ("Table 1 shows") must change |
| C45 "owed" premise | DISMISSED | Optional second ground |
| C46 "meet most of them" | DISMISSED | Feasibility claim holds; the limit belongs at C61 |
| C47 Bartha | DISMISSED | Stands |
| C48 eight to fifty | UPHELD IN PART | Cite the decree; flag Gluschenko's six as differing from the official text |
| C49 criminal liability | DISMISSED | Attributed to Gluschenko, exactly |
| C50 Boutwell | UPHELD IN PART | Narrow the description of what he asked |
| C51 Scofield | DISMISSED | Stands |
| C52 "quoting Stevens" | UPHELD | Identify Edward W. Stevens Jr. |
| C53 Antonio | UPHELD IN PART | Attribute the motive to the complaint Antonio reports |
| C54 Phule p. 50 | UPHELD IN PART | Cite by Part 7 until the 1991 page is seen |
| C55 *My Duties* | UPHELD IN PART | The list is Murray's words (1929, p. 177) |
| C56 Whitbread | DISMISSED | Not in the draft |
| C57 1918 title; Castillo pp. 23, 27 | DISMISSED | Stands |
| C58 "pointed the other way" | DISMISSED | L865–867 already separate the principal from the person acted on |
| C59 protocols' adoption | UPHELD IN PART | Date the protocols as announced and in testing |
| C60 receipt feasible | DISMISSED | Stands; optional standards cite |
| C61 what a receipt proves | UPHELD IN PART | State the limit at the third duty |
| C62 affected person as reader | DISMISSED | Stands |
| C63 person chooses reader | DISMISSED | Stands; see K9 on L881 |

## Rulings in full

DRAFT_v6 is cited by line (L). Error numbers are DRAFT_v6's.

### Topic 1. Law in practice

**C1. "Only law" gives the enforceable record or remedy. UPHELD IN PART.**
Reopened: `garante2021foodinho` dispositive, "di pagare la somma di euro 2.600.000,00"; `garante2024foodinho`
dispositive, "euro 5.000.000 (cinque milioni)" and the injunction to adopt "almeno il diritto di ottenere l'intervento
umano ... di esprimere la propria opinione e di contestare la decisione" (l. 6085 of the extraction);
`cjeu2026brillen` para 55, art. 82(1) confers "a right to compensation for the damage resulting from an infringement
of the right of access". On LIBRARY_L §2: the Ola appeal orders access under penalty of "€ 3.000,00 voor iedere dag".
No card shows a firm's own terms giving the person a record or remedy; `openai2026services` s. 16.10 (reopened) denies
any "intended third-party beneficiaries". The substance stands. K7, however, finds that L27 ("only law") and L79
("Of the fifteen voices and programmes I examine, ... only European Union law gives") say different things: the EU's
row in Table 1 is Article 4 (L589), not the GDPR, and Korea's Act is both a voice and law.
*Draft must:* make L27 and L79–80 one consistent statement of where the enforceable record or remedy comes from (law,
and in the paper's material EU law) and of how that sits with the voice count. Kind: correct (consistency). Carried by
the Garante dispositives, `cjeu2026brillen` para 55, LIBRARY_L §2 and K7. Citing an enforcement case in the abstract
is optional.

**C2. "A record she can obtain or a remedy she can enforce". UPHELD IN PART.**
Reopened: `ausloos2018shattering` PDF p. 12, "26 per cent of them remained completely silent despite multiple
reminders" and "67 per cent of responses received were considered insufficient"; p. 13, answers "rated (very)
satisfactory in only 22 per cent of instances"; `dexe2022explaining` PDF p. 25 (printed p. 693), "not one seems to
contain an exhaustive explanation"; `edpb2025implementation` p. 12 (about 74% of controllers received 0–10 requests in
2023), p. 16, controllers "never include extracts of documents or even entire documents"; `cjeu2023ff` (card's
Critical notes: the authority sided with the controller and the copy came only through the courts). Finding 3 adds
that the 2021 Garante order was annulled at first instance and stood only after the Cassazione. Limits: Ausloos's
requests ran February–July 2017, under the Directive; the EDPB report is a questionnaire of controllers; the Ola court
and the Garante show the route can deliver.
L79–80 is true as a statement of entitlement and stands. What the evidence removes is any reading that she will
in practice obtain the record or enforce the remedy without starting, and often litigating, the route.
*Draft must:* concede the gap between entitlement and practice where the paper relies on law (Section 5 limits or the
§6 objections), with the field figures and their dates. Kind: concede. Narrowing "can obtain"/"can enforce" in L79–80
itself is a lighter alternative; choosing between them is the author's, and costs one clause (narrow) or two to three
sentences (concede). Carried by Ausloos pp. 12–13, Dexe p. 693, EDPB 2025 pp. 12, 16, `garante2024foodinho` (finding 3).

**C3. Art. 86 beside arts. 15(3) and 22(3). UPHELD IN PART.**
Reopened: `beuc2026consumers` PDF p. 7, "if the explanation under the GDPR applies, Art. 86 AI Act will not"; p. 11,
the right "risks becoming a purely formal obligation". K3 (lead, AI Act official text, reopened by me at art. 86(3)):
"This Article shall apply only to the extent that the right referred to in paragraph 1 is not otherwise provided for
under Union law." K4 (lead; reopened by me at art. 111(2)): high-risk systems placed on the market before 2 August 2026
are covered "only if, as from that date, those systems are subject to significant changes in their designs" (amended
date UNVERIFIED). LIBRARY_L §1 (Arnesen, lead's reading, uncarded): "There is no right to human intervention, and
affected parties have no explicit right to express their opinions and contest decisions." BEUC is an interested
source.
L604 ("for some high-risk systems, an explanation from the deployer") is already narrow and stands. L80 cites art. 86
as support for "a record she can obtain or a remedy she can enforce"; art. 86 gives an explanation, is displaced where
the GDPR applies, carries no contest right, and may not reach systems already in service.
*Draft must:* remove art. 86 from the L80 citation, or qualify it there as the weakest route; keep it at L604. Kind:
cite (narrow). Carried by AI Act art. 86(3) (K3), BEUC p. 7. Arnesen may not be cited until carded (LIBRARY_LIST).

**C4. "A copy of her personal data". DISMISSED.**
Reopened `cjeu2023ff`: "a faithful and intelligible reproduction of all those data" (ruling 1), creditworthiness
assessment as personal data (para 26), and the limit "the copyright protecting the software" (para 43);
`edpb2023guidelines` PDF p. 33, "algorithmic results". The right is wider than L604 says; the line is accurate. Whether
the scope (scores, documents, free first copy, `cjeu2023ft`) matters to the argument is optional detail.

**C5. Damages for refused access. DISMISSED.**
Reopened `cjeu2026brillen` (header "Provisional text"; 19 March 2026), para 55 as quoted under C1. Supports
"enforce" for the access right. If cited, the text must be marked provisional, the burden on her (paras 60, 62, on
the card) noted, and the reach to the art. 15(3) copy labelled as the card's inference from `cjeu2023ff` para 32.

**C6. Art. 22(3) under the contract exception; "The stronger party writes the contract." DISMISSED.**
Reopened `wp292018guidelines` PDF p. 21 ("cannot avoid the Article 22 provisions by fabricating human involvement"),
p. 27 ("must provide a simple way"); `garante2024foodinho` §4.5.1 and §4.5.4 (finding 4). L715–716 stand. Pi p. 9
(finding 2) is about employees and a state customer; it should not be used for L716.

**C7. The accommodated veto: "the yielding is the legislature's". UPHELD IN PART.**
Reopened: `garante2024foodinho` §4.5.1, the company argued that art. 22 "è espressamente esclusa nel caso in cui «la
decisione sia necessaria per la conclusione o l'esecuzione di un contratto»", and the Garante answered that it
contested not the legal basis "bensì l'omessa adozione delle necessarie misure"; §4.5.4, the exception applies (finding
4). Bartha (held card `bartha2019analogy`; reopened the saved SEP page): "there must be no critical disanalogy between
the domains. The first order of business is to make the prior association explicit." Pi p. 9 dismissed (finding 2).
Two things are established. First, a deployer does invoke the contract exception, and the prohibition in principle
did yield to its contract; only the 22(3) floor held, enforced by a regulator after inquiry. "No voice I read relies
on the contract exception" (L727) stays literally true of the fifteen. Second, L728 calls the disanalogy critical
without stating the prior association in the historical case (what feature of the 1858–1883 yielding carried the
fault), which Bartha makes the first requirement.
*Draft must:* (i) state the prior association before declaring the disanalogy critical (kind: narrow/argue, one to two
sentences); (ii) meet the deployer-side invocation in Foodinho at L726–728 rather than resting on "the yielding is the
legislature's" alone (kind: concede, with `garante2024foodinho` §§4.5.1, 4.5.4 as the cite). Whether the error then
returns to Section 3 with a deployer-side present form is AUTHOR'S CALL (listed at the end).

**C8. Art. 22(1) as a prohibition in principle. DISMISSED.**
Reopened `wp292018guidelines` PDF p. 23: "Article 22(1) sets out a general prohibition". The Table 3 cell (L821) stands
on *SCHUFA* as cited. The RL CELLAR search (no later art. 22 judgment except C-203/22) is the facet's, not checked here.

**C9. The GDPR copy as precedent for the third duty. DISMISSED.**
L868–869 and L823 propose a duty; neither claims a legal precedent for the copy. Citing art. 15(3) as the nearest
precedent is optional. If cited, the card's limit (an agent's action log "that is not her personal data") is the card's
inference, not a holding: `cjeu2023ff` para 26 reads "personal data" broadly, and whether a log of actions taken on her
case relates to her is UNVERIFIED either way.

### Topic 2. Affected persons

**C10. Law's route in practice: two official inquiries. DISMISSED.**
Reopened: `rcrobodebt2023report` PDF p. 33, "the debt notices gave no explanation"; PDF p. 34, review "virtually
impossible to ascertain on the DHS documents", DHS "otherwise ignoring the decisions"; PDF p. 11, the 2020 class-action
settlement; `tk2020ongekend` p. 57 (finding 1), p. 7, "nog niet rechtgezet"; `vaccaro2021contestability` PDF p. 1
(printed 318:1), change "by turning to the press" (a Facebook community, not a state). K7 (lead) already finds that
neither inquiry refutes L79, which is scoped to the voices. Neither tests the GDPR routes L80 and L604 cite. The lines
stand; the material is usable as support for the concession ruled under C2.

**C11. A state deployer as a present instance of errors 10 and 7. AUTHOR'S CALL.**
Reopened: Robodebt PDF p. 32, no telephone number "so as to force them to respond online"; PDF p. 33 as under C10;
Toeslagen p. 57. Toeslagen p. 6 does not bear on the person (finding 1) and may not be used for this. The cases fit
errors 10 and 7, but the paper's voices are distributors, and admitting cases is a scope choice. Options: (a) admit as
present instances (cases, not voices): costs two to four sentences in §3.3–3.4 and opens a "state as deployer" line the
tables do not carry; (b) leave out: costs nothing, leaves the present forms resting on firms.

**C12. The self-justifying gate's second half "is not shown". DISMISSED.**
The cards read show deployers acting on a failure to answer or prove, not faulting lack of understanding. L290–291
stands, on a search limited to these cards.

**C13. Contest routes can legitimate adverse outcomes. AUTHOR'S CALL.**
Reopened `yurrita2023disentangling` PDF p. 15: "participants were happy to endorse negative outcomes if explanations and
contestation mechanisms were in place"; PDF p. 9, human oversight "has no effect here (BF01 = 7.43)". No draft line is
wrong; the card raises an objection to the recourse duty (Table 1 recourse column; L871–881) that the paper does not
meet. It is a perception study with third-person vignettes. Options: (a) meet it in §6 (about 80–120 words, adds a
fifth objection); (b) note it as a limit of the recourse duty (one sentence); (c) leave out (no cost in words; a
referee from HCI may raise it).

### Topic 3. Supplier–deployer contracts

**C14. The record "is kept for the deployer". DISMISSED.**
Reopened `microsoft2026products` (the DPA): "Microsoft logs, or enables Customer to log, access and use"; `google2026cloud`
s. 9.2.1 (Google will "advise the data subject to submit their request to Customer"); `openai2026data` s. 2.4;
`li2026accountability` PDF p. 15, "The organization chooses which workflow receives integrated capture". L398 stands;
the DPA is optional contractual support. The DPA text has no AI or Copilot term (keyword search, reopened).

**C15. "Microsoft's products and terms answer it in the deployer's favour." DISMISSED.**
The line is about Microsoft and is true of it. That Google and OpenAI allocate the same way (Google s. 9.2.1; OpenAI
s. 2.4, s. 4.3 "solely responsible for all use of the Outputs", reopened) does not falsify it; it supports L677's
statement that the argument rests on allocation across voices. Citing the shared pattern there is optional.

**C16. The deployer "holds every control". UPHELD IN PART.**
Reopened `openai2026services` s. 8.1, "If Customer fails to promptly suspend or terminate the End User account, then
OpenAI may do so"; s. 8.2, OpenAI "may limit or suspend Customer's access" to prevent a "Security Emergency", defined as
use that "could reasonably result in a security risk, credible risk of harm, infringement of third-party rights".
The supplier keeps a stop power that harm to a third person can trigger and that the person cannot invoke. L656–657
concerns Microsoft's architecture; whether Microsoft's terms keep a like power is UNVERIFIED (no card read for it).
"Every control" is too wide by that power; the contrast with the person ("not the person on the other side") holds
and is strengthened.
*Draft must:* narrow "every control" at L656–657 to the controls in issue, or concede the supplier's retained stop as
part of the allocation. Kind: narrow. Carried by `openai2026services` ss. 8.1–8.2, Definitions.

**C17. "The duty runs to the customer"; no third-party right. DISMISSED.**
Reopened s. 16.10: "There are no intended third-party beneficiaries to this Agreement". L611 and L475 stand.

**C18. One direct right of the data subject in the DPA. DISMISSED.**
Reopened `microsoft2026products` Appendix C: "Microsoft shall indemnify a data subject" for damage caused by disclosure
"in response to an order from a non-EU/EEA government"; "The data subject bears the burden of proof". L611–612 cites
the Product Terms and L475 the Services Agreement; both stay true. Only a sentence generalizing over all Microsoft
terms would need this exception.

**C19. "The customer has no route past the agent". DISMISSED.**
Reopened `microsoft2026request`: "Requests can't be sent to users outside of your tenant." That is a different feature
(request for information, via Outlook) from the approval gate at L270–271 (K2 agrees). L271's first clause stands.

**C20. Approval "inline in the channel where the agent is deployed". UPHELD IN PART.**
Reopened the archived roadmap page (`ms_rm570434/page.txt`): "Approval requests appear inline in the channel where the
agent is deployed, including Microsoft Teams and Microsoft 365 Copilot"; status "In development", published 1 Sep 2026;
the page is an archive (mc.merill.net), not Microsoft's own site. K2 (lead) confirms and rules L272 narrowed: "the
deployer decides, and may put the gate in front of the customer". Whether a customer-facing channel can carry the
request is UNVERIFIED; the held card's "the approver is whoever is chatting" is an inference.
*Draft must:* narrow "no say over who may halt it" (L271–272) so that it says the deployer, by its choice of channel,
decides whether anyone outside its staff sees the gate; the customer has no say of her own. Kind: narrow. Carried by
`microsoft2026enabling` (held card) and K2. Checking the supported channel list before submission stays on
LIBRARY_LIST.

### Topic 4. Present counterparts

**C21. "I found no independent evaluation of any of the programmes". DISMISSED.**
Reopened `dsit2026evaluation` §1 (DSIT "commissioned Ipsos to undertake an independent evaluation" of the Flexible AI
Upskilling Fund); `brenoe2026using` (registry: trial began 26 Jan 2026, ends 31 Dec 2028, no results);
`roodman2026reviewing` (job training in general). None evaluates a programme of the fifteen voices. L233–234 is scoped
to "their own programmes" and stands. Noting that other AI-skilling programmes are being evaluated is optional.

**C22. "No evaluation I found has measured" what a credential does. UPHELD.**
Reopened `stephany2026ai` PDF p. 1: AI skills "increase interview invitation probabilities by approximately 8 to 15
percentage points", and credentials "only lead to a moderate increase ... compared with self-declaration"; p. 3, "up to
25 percentage points" for office assistants without tertiary education with university certificates; p. 6, one arm is
"an AI skill certificate from LinkedIn Learning"; p. 19, "our results rely on stated preferences in a hypothetical
hiring scenario"; p. 1, funded by "the Microsoft AI Economy Institute". An evaluation the author has now found measures
what AI credentials do for interview chances. L513–514 is false as written.
*Draft must:* change L513–514 so it is true: either narrow it to these pledges' credentials and observed outcomes, or
cite Stephany as the nearest measure with its limits (stated preference; Microsoft-funded). Kind: narrow or cite; the
choice between the two is the author's (narrow costs a clause; cite costs a sentence and brings the funder). C24 must
then agree with whichever is chosen. LinkedIn's ownership by Microsoft is UNVERIFIED on any saved file and may not be
asserted.

**C23. "Some voices hedge." DISMISSED.**
Reopened `roodman2026reviewing` PDF p. 3: "it seems doubtful that we currently have programs capable of meeting the
moment"; p. 2, employment "+1.7 percentage points", "$800 per year". L515 stands; a second Anthropic hedge is optional
(it concerns job training generally).

**C24. "No case of an AI-literacy credential used to screen people out"; "It is not one yet." UPHELD IN PART.**
Reopened: `stephany2026ai` PDF p. 9, "Even self-reported skills ... confer a statistically significant advantage";
`microsoft2024ai`, "66% of leaders say they wouldn't hire someone without AI skills" (interested; a survey of stated
intent); `galeano2025degrees` PDF p. 1, postings requiring "at least one AI skill" rose "to 1.7 percent in 2024".
L687 is scoped to a credential and to a case of screening out, and stands. L688 ("It is not one yet") reaches further:
in employers' stated choices AI skills already act as a screen, with a measured penalty for their absence, though not
yet shown for a credential or in observed hiring.
*Draft must:* narrow L688 to what is not yet shown (a required credential, observed), or hedge it. Kind: narrow.
Carried by Stephany pp. 1, 9, 19; Microsoft 2024 (stated, interested). Note the valence: Stephany's authors read
credentials as opening opportunity (PDF pp. 1–2, on the card), the reverse of Wilson's sense; a citation must not
present them as agreeing with the draft.

**C25. "Who pays, and who benefits". DISMISSED.**
Reopened `dsit2026evaluation`: the fund "reached a lot of firms who were already committed to investing in AI
upskilling"; `mcti2025ai` PDF p. 28 (printed 26), "Diffusion, Training, and Qualification in AI (5.0%)" against "AI for
Business Innovation (59.9%)". The datum answers "who benefits" in part; nothing shows the excluded paying through a
tax aimed at them, so L705–706 ("no present counterpart the sources establish") stands. Citing the datum under the
question is optional.

**C26. "The evidence is mixed". DISMISSED.**
Reopened `hyman2025how` PDF p. 2 ("around $1,470 per quarter"; "a 29 percent earnings return penalty");
`humlum2025unequal` ("Women are 16 percentage points less likely"). L788 stands; adding studies is optional.

### Topic 5. Voices beyond the US and EU

**C27. No African or Latin American voice. AUTHOR'S CALL.**
The six texts are carded (`au2024continental`, `kenya2025ai`, `fmcide2025national`, `mcti2025ai`, `chile2024aprueba`,
`japan2025act`); all are governments on their own policy. G16 left admission to the author. K11 (lead) adds that
"fifteen" counts to fifteen only with Hassabis, who has no Table 1 row: any admission must also settle the count.
Options: (a) admit some or all: costs new Table 1 rows and Table 2 cells (C35), and a recount at L563–566; it answers
the coverage gap; (b) keep fifteen and state the gap as a limit: one sentence in §4 or §5; (c) note only: costs a
footnote and leaves the tables US-, EU- and Asia-centred. Whichever is chosen, the K11 count must be repaired.

**C28. "No row gives a record or a remedy". DISMISSED.**
Reopened `au2024continental` PDF p. 37 (printed 34): member states to "provide access to redress and remedy where
violations occur" (a recommendation to states); `kenya2025ai` PDF p. 81, "7.1.4 Develop a complaints and redress
mechanism" (planned); `japan2025act`, no hit for 罰, 申立, 苦情 or 救済 (reopened). L604 holds because of "can
enforce". If C27 admits these texts, their cells are "partial, in form"; "nearly empty" (L602) still holds.

**C29. China, error 5, and the competence cell. AUTHOR'S CALL.**
Reopened `jcwyh2025shiyong` §四(四): pupils are to "学会批判性使用生成式人工智能"; the same text's values clauses (§二
principle 3, "确保生成式人工智能技术使用的方向正确、内容健康、导向积极", on the card); `jcwyh2025tongshi`, a companion
guide posted the same day (both pages dated 2025-05-12 on eol.cn, reopened), for "面向全体中小学生", with "基础质疑意识"
(primary) and "批判意识" (lower secondary). Provenance is an eol.cn reprint (UNVERIFIED as official). G17 kept China
"made" for this error because `moe2025guide` supported it "without qualifier". The 2025 guide itself now shows a
qualifier, so G17's premise no longer holds. Teaching critical use does not by itself undo values-shaping, which is
what the error charges. This also bears on the author's open [NEEDS] at L346. Options: (a) keep "made" on the values
clauses and note the critical-use clauses (one clause; exposed to a reader of the Chinese); (b) move China to "in part"
for error 5 (a cell change, and L344's "makes the error" narrows); (c) admit `jcwyh2025tongshi` as a text of an
existing voice and change the L592 competence cell to "yes, as a norm" (a cell change; no change to the count, per G16).

**C30. Reliance on CSET's translation. DISMISSED.**
On the card: every passage `moe2025guide` quotes was compared and no rendering changes a cell. The renderings are one
reader's and remain UNVERIFIED by a second translator.

**C31. China, errors 7 and 9. DISMISSED.**
On the card (§三(三) crisis reports and archive data; §三 graded use). L631 and L633 stand.

**C32. India row. AUTHOR'S CALL.**
On the held card `meity2025india` and reopened by me at PDF p. 35: "Mandate grievance redressal mechanisms with
adequate feedback loops". The row (L593) rests on `pib2025soar`; admitting MeitY is the author's (G16). If admitted,
G22 governs: recourse becomes "partial (recommended, not in force)", control stays "no" (finding 5). Options: (a)
rebuild the row on MeitY (one cell changes); (b) keep it and state the text it rests on (a note).

**C33. Korea's art. 3(2) right is unique. DISMISSED.**
Reopened `japan2025act`: art. 16 provides for state research, guidance and advice after cases of rights infringement,
not a right of the person; no remedy terms found. Art. 8 is hortatory ("協力するよう努めるものとする", shall endeavour to
cooperate). L605–608 stands.

**C34. The burden placed on citizens. DISMISSED.**
Reopened `au2024continental` PDF p. 50 (printed 47), "People who are in the workplace will need to demonstrate that
their skills are up to date"; `fmcide2025national` p. 29, skills to "advocate for their rights"; Japan art. 8 as above.
These allocate a duty or burden; none blames. L496 stands. The texts are material for author's call 3 (the [NEEDS] at
L496–497), usable only if error 11 is redefined to include allocation.

**C35. Table 2 cells the new voices would add. AUTHOR'S CALL (follows C27).**
Reopened `mcti2025ai` PDF p. 28 (5.0% against 59.9%) and PDF p. 34, training "to meet the growing market demand". The
cells exist only if C27 admits the voices. If a Nigeria cell is added under error 12, K12's tension (L510 "none has
yet failed" against Table 2's "makes") applies to it as well.

### Topic 6. Scholarship and novelty

**C36. The critics paragraph. UPHELD.**
Reopened `knaus2025why` PDF p. 1, AI-literacy concepts "often reduce the subject to a mere (tool) user"; PDF p. 11
(printed 483), "The school became the social venue for this literacy"; `balan2026skills` PDF p. 9, "This mirrors
colonial education's production of clerks and technicians for imperial administration"; PDF p. 6, Microsoft's
"'skills-first' rhetoric conceals a product-first strategy". Two works make the comparison L87 introduces and are not
cited; Knaus draws the opposite lesson. As with the MLA essay in G13, a prior-work paragraph that omits them is
exposed.
*Draft must:* add Knaus (as the counter-reading) and Balán to L87–97. Kind: cite. Shapiro may not enter (abstract only).

**C37. The novelty [NEEDS]. UPHELD.**
On `facets/RS_NOVELTY_SEARCH.md` (Verdict, l. 71–91): C1 and C2 survive narrowed, C3 fails; Scholar Gateway denied,
OpenAlex and Semantic Scholar returned 429; ACM DL, Google Scholar, Scopus, Web of Science and PhilPapers not searched.
Reopened `dominguez2023responsible` PDF p. 4 (a recourse principle for affected users). The comparison itself and the
turn to affected persons are prior (C36; Domínguez).
*Draft must:* the [NEEDS] at L97–102 must carry the narrowed scope (the error-by-error method against named voices and
the five-goods sort, not the comparison) and the 4 Dec searches with their failures. Kind: narrow (a note for the
author's call 9; the sentence is his).

**C38. The business-ethics [NEEDS]. DISMISSED.**
No draft line to change. Lazar, Maas (2022), Li and Pi are material for the author's paragraph; Martin pp. 837–843
must be read first (LIBRARY_LIST). None is in BEQ or JBE.

**C39. Table 3: help built into the system. DISMISSED.**
`ivic2026building` is a PubMed abstract (reopened): "AI designed to align information, guidance and responsibility with
users' abilities". Abstract only; under the run's rules it may not be cited as precedent until read in full. The
precedent column (L822) stands.

**C40. Balán as support for errors 4, 8 and 13. DISMISSED.**
Reopened as under C36, and PDF p. 8, "a form of digital credentialism". Optional independent corroboration; one firm,
one coder. The error-8 mapping is the synthesis's.

### Topic 7. Normative theory

**C41. "On Pettit's account". UPHELD IN PART.**
Reopened the held card's source `gadeke2020mugger.pdf`: PDF p. 5 (printed 202), "Pettit himself explicitly considers the
mugger to be an instance of domination"; and the Lovett SEP page, "The slave lacks freedom because he is vulnerable to
the arbitrary power of his master" (§1.3), so the L218–219 quotation is Lovett's, as the draft cites it. L217 credits
the definition to Pettit, and L220–222 then adopt a restriction Pettit's own view, as Gädeke reports it, does not
share. Pettit 2012 was not opened (BLOCKED).
*Draft must:* mark the restriction as a departure from Pettit (or attribute the definition to Lovett's summary). Kind:
narrow (attribution). Carried by Gädeke p. 202 and n. 13. Merge with the C42 change.

**C42. The duration test credited to Gädeke. UPHELD.**
Reopened Gädeke PDF p. 17 (printed 214): "episodic forms of power are only instances of domination when the relevant
power is itself structurally enabled"; PDF p. 11, Pettit's "at little cost" read as capturing "that dominating power is
structurally enabled". The L220–221 quotation from p. 200 is verbatim (on the card; RS §4.2). Gädeke's test is
structural enablement, not the length of the relation. "Therefore applies only where the relation lasts" (L222) does
not follow from her, and a one-off refund by a firm's agent may count if the firm's power is structurally enabled
(terms it writes, no forum). K8 confirms Hoeksema p. 31 is right, so the aggregation half of L222–224 stands.
*Draft must:* change L221–225 so that the restriction matches its source. The direction is the author's: (a) restate on
structural enablement, which may bring the one-off case under the republican standard and so changes L224–225 ("the
actor's own standard carries the verdict alone"); (b) keep duration and give a source for it (none is carded); (c)
ground the one-off case on Lazar's procedural legitimacy (`lazar2024automatic` p. 14, on the card; p. 16 reopened under C43). Kind: correct.

**C43. Objection 1: the power sits in the organization. DISMISSED.**
Reopened `lazar2024automatic` PDF p. 16: "the ultimate decision about how the system will operate sits with the company
deploying it". L764–765 stands.

**C44. Objection 2: exit. UPHELD IN PART.**
Reopened `maas2022machine` PDF p. 5 (printed 1497): "the degree of domination would increase if there is only one bank
available. If there are multiple options for the end-user to turn to, there is less dependence". L770–771 rests the
reply on "Table 1 shows that they do not differ where it matters"; Table 1's rows are voices (suppliers and states),
not deployers. The supplier terms (C14–C15: Google s. 9.2.1, OpenAI s. 2.4, the Microsoft DPA) show the same
allocation at the supplier level; no card shows it across deployers. K8 confirms the Hoeksema pages (130, 67).
*Draft must:* replace or qualify the "Table 1 shows" support with what is shown (the same default allocation in three
suppliers' terms) and concede that variation across deployers is not shown. Meeting Maas's degree view is optional (one
sentence). Kind: cite and narrow.

**C45. The "owed" premise of §7. DISMISSED.**
Reopened Lazar p. 16 (above); `pi2026push` PDF p. 10, "affected parties need access to evidence to substantiate
claims of harm". A second ground (procedural legitimacy) is optional; Lazar is the preprint.

**C46. "A deployer can meet most of them in its own design". DISMISSED.**
L839 is a claim about what a deployer can do alone, and it holds. Whether a record given alone reaches her interest
without a forum (`li2026accountability` PDF p. 1, "the record is evidence without a court"; `maas2025making`,
explainability "is not sufficient", reopened) is a limit on the duty's effect, ruled at C61.

**C47. Bartha's two conditions. DISMISSED.**
Reopened the SEP page as under C7. L196–200 states both conditions correctly; the failure to apply the first at L728 is
C7.

### Topic 8. Historical primaries

**C48. The 1919 decree: eight to fifty. UPHELD IN PART.**
Read on the page image `su1919_pdfpage846.jpg`: Собрание узаконений, 30 декабря 1919 г., № 67, ст. 592, para 1, "Все
население Республики в возрасте от 8 до 50 лет, не умеющее читать или писать, обязано обучаться грамоте". Reopened
Gluschenko p. 250, "от 6 до 50 лет", her n. 7 citing a 1920 Gosizdat pamphlet ("Ликвидация безграмотности. 1. Декрет.
2. Инструкция"), not seen. L736 already says eight (citing Bhola) and gives Gluschenko's six as a variant.
*Draft must:* cite the decree itself (СУ 1919, № 67, ст. 592, para 1) for eight; flag to the author that Gluschenko's
six differs from the official collection. Keeping her six as her report only, or dropping the variant, is the author's
(a pamphlet text differing is not excluded). Kind: cite and flag.

**C49. "Up to criminal liability". DISMISSED.**
The draft quotes the phrase as Gluschenko's (L736–737), and her p. 250 says the sanctions were for evading study
(finding 6). Para 8 of the decree ("Уклоняющиеся от установленных настоящим декретом повинностей ... привлекаются к
уголовной ответственности") is read on the Wikisource transcription only, not on the page image (UNVERIFIED on the
image); whether its "повинностей" reaches the learner is not settled by the text. Citing para 8 is optional.

**C50. Boutwell "asked of a literacy test in the South". UPHELD IN PART.**
Reopened the Globe OCR (p. 310, 18 January 1866): speaker "Mr. BOUTWELL" on "this bill"; "My chief objection to this
proposed restriction is ... If you put a limitation or qualification upon the exercise of the elective franchise, who
does not see that its enforcement is a question of administration? ... Every doubt is given to the applicant [in
Massachusetts]. In South Carolina and Alabama it is a question of administration; and do you suppose the men who will
preside and decide this question will come to the conclusion that a negro can read when the result is that he must
also vote?" The words, House, date and page hold. He objects to a qualification proposed for the District and predicts
how such a test would be administered in the South. Which motion is "this proposed restriction" is UNVERIFIED.
*Draft must:* narrow L255's description to an objection to a proposed qualification, with the South as his prediction
of its administration. Kind: narrow. Carried by `congress1866globe` p. 310, col. 1. The Massachusetts contrast is an
optional strengthening of the discretion point.

**C51. Scofield, January 1866. DISMISSED.**
Reopened the Globe OCR: "They debased him by law to fit him for slavery, and justified slavery because he was
debased", followed by "So in this District the withholding opportunities of improvement is justified on the ground
of his inferiority". Page 180 and the date of 10 January are on the card (not checked on the image by me). L281–282
stands; citing the Globe directly is optional.

**C52. "Quoting Stevens". UPHELD.**
Reopened `branch2015mockery`: the quotation "the absence of any well-founded measure of function and competence" is
Branch's citation of "Stevens, Jr., Edward W. *Literacy, Law, and Social Order*" (works cited; the passage cites p. 85).
In a Reconstruction passage "Stevens" will be read as Thaddeus Stevens.
*Draft must:* identify him at L251 (name or work). Kind: correct (attribution). Cost: three to six words.

**C53. Antonio "named the motive", "around 1648". UPHELD IN PART.**
Read on the page image (p. 337): "QVERITVR non obscurè nec infrequenter alter sexus, & accusare solet ..."; later
"Recordantur quippe se legisse ..." and "Vnde ergo sibi contigisse iniquiorem hanc imperitiæ sortem". The passage is
the women's complaint in reported speech. The card's p. 338 (on the card) gives Antonio's own reply conceding the plea.
Reopened `castillogomez2024writing` PDF p. 5: "written around 1648", and the authors' framing that he "denounced their
exclusion".
*Draft must:* attribute the motive at L301–302 to the complaint Antonio reports and concedes, not to him as his own
claim. Kind: narrow (attribution). "Around 1648" is Castillo Gómez and Martínez's dating, which the draft cites; it
stays UNVERIFIED on BNE Mss/7343 and may stand as theirs. Carried by `antonio1672bibliotheca` p. 337.

**C54. Phule, p. 50. UPHELD IN PART.**
Reopened `phule1991slavery` (`slavery_retype.txt`): "the Bhats ... forbade the Shudras any access to learning and
condemned them to the eternal perdition of ignorance" at l. 2117, between the footers "49" (l. 2092) and "50"
(l. 2141), in "Part 7: Brahma, Mahar, Kunbi (Tiller)" (l. 1998). The saved PDF has 98 pages (pdfinfo); the 1991 book's
length (144 pp.) is on the card, not checked. The words hold; the page is a transcription's folio, not shown to be the
1991 edition's. The subject in the source is "the Bhats"; the draft's "the Brahman priests" (L295) is a gloss.
*Draft must:* cite by Part 7 until the 1991 page image is seen, and resolve the [NEEDS] at L297–298 on that basis. Kind:
correct (locator). The gloss "Brahman priests" for "the Bhats" is the author's to keep or mark.

**C55. *My Duties*: whose list. UPHELD IN PART.**
Reopened `kallaway2022knowledge` PDF p. 20 (printed 63): "lessons on 'self-help, punctuality, industriousness,
benevolence, truthfulness, thrift and obedience', though he is sceptical"; K6 and the LIBRARY_L Addendum (lead, page
image): Murray 1929, p. 177, "There are many examples of self-help, punctuality, industriousness, benevolence,
truthfulness, thrift, and obedience" and "I found the book-shop at Lovedale well stocked with copies of *My Duties*".
Reopened `murdoch1912duties`: no "Khama" in the 1912 OCR, while Murray p. 180 (snippet only) says Khama has a chapter,
so the Lovedale copies were a different edition.
*Draft must:* at L339–340 cite the list as Murray's description (Murray 1929, p. 177, or "quoted in Kallaway 2022, p.
63"), with Murray's comma before "and obedience" if Murray is cited. Kind: cite. Adding Murray p. 180 as the objector
of the time is optional and needs a page-image check first.

**C56. Whitbread and errors 9 and 5. DISMISSED.**
Reopened `hansard1807poorlaws` c. 917: "an enlightened peasantry, frugal, industrious, sober orderly, and contented".
The draft does not use Whitbread; error 9's objector at L433 is Davies Giddy. Nothing to change. Using him under error 5
is optional.

**C57. 1918 title; Castillo Gómez and Martínez pp. 23, 27. DISMISSED.**
Reopened Gluschenko n. 6 ("О мобилизации грамотных и организации пропаганды советского строя"); Castillo Gómez PDF p.
3, "repeatedly ordered to burn all documentary records produced by the rebels", PDF p. 7, "documentary elitism". L337–339
and L387–388 stand.

### Topic 9. Feasibility of the duties

**C58. "The technique already exists, pointed the other way." DISMISSED.**
Reopened `south2025authenticated` PDF p. 1 (users "securely delegate and restrict the permissions and scope of agents");
`mastercard2025unveils` ("supporting consumer disputes"). These serve the principal who sends her own agent. L865–866
already concedes AP2's user constraints, and L866–867 locates the receipt with "the customer ... on her case", the person
a deployer's agent acts on. Read with its next two sentences, "the other way" is away from that person. The line
stands; a clarifying phrase is optional.

**C59. The protocols' state of adoption. UPHELD IN PART.**
Reopened `visa2026expands`: "175+ issuers across 45 markets participating as they prepare for agentic commerce"; the
program lets institutions "test and validate agent-initiated transactions"; "over 140 initial participants". Visa's own
figures. `visa2025introduces` is the October 2025 announcement ("today unveiled"). The L864 quotation ("bound to your
domain and the specific operation being performed") is not in this run's saved press release; I found it in the held
source of `literature/cards/run_2026_11/visa2025trusted` (the GitHub README, l. 28), so it stands.
*Draft must:* date the protocols at L862–863 as announced and in testing, so that "let a merchant verify" reads as
design, not settled use. Kind: narrow. Carried by `visa2026expands`.

**C60. A signed receipt to the customer is feasible. DISMISSED.**
Reopened `birkholz2026architecture` (RFC 9943, June 2026): a receipt "is universally verifiable without online access";
`sporny2025verifiable` s. 1.2: "Example holders include students, employees, and customers." L867 stands. Neither names
AI agents; citing the standards is optional.

**C61. What a receipt cannot prove. UPHELD IN PART.**
Reopened RFC 9943 s. 9.2: "registering a statement only proves it was produced by an Issuer"; s. 9.3: issuers can
"selectively submit some but not all the statements they issue"; `li2026accountability` PDF p. 1, "the record is
evidence without a court", and p. 15 (the organization chooses which workflow is captured). A deployer-signed receipt
proves who signed, not that the record is true or complete, and the deployer chooses what is recorded. L866–869 present
the receipt as "the start of a record of her own" without that limit.
*Draft must:* state the limit at the third duty, and either give the completeness requirement to law in the division at
L839–846 or concede it as open. Kind: concede (one to two sentences). Carried by RFC 9943 ss. 9.2–9.3 and Li pp. 1, 15.

**C62. "Names the affected person as one of its readers". DISMISSED.**
On the cards (South p. 10; Mastercard; Visa): receipts pass between agents, principals and service providers; none goes
to a third person a deployer's agent acts on. L868–869 stands. Moving the duty's novelty from the technique to the
holder is optional and fits C61.

**C63. "The person chooses the reader". DISMISSED.**
Reopened `sporny2025verifiable` s. 1.2 (holders "store their credentials" and present them). L876 stands. Related lead
check outside this conflict: K9 (lead, Thomson 1759, pp. 112–113) finds that Teedyuscung's clerk shows only the first
of the three conditions; L881 "met all three conditions" therefore needs narrowing by the lead's ruling, not by this
run's cards.

## The ten rulings that matter most to the central finding

The finding (L26–28, L76–81, L602–604, L650–657): the voices give tool and competence; control, record and recourse
stay with the deployer; the person acted on has an enforceable record or remedy only where law put it.

1. **C2, UPHELD IN PART (L79–80).** The law half holds as entitlement only; the practice gap must be conceded
   (Ausloos pp. 12–13; Dexe p. 693; EDPB 2025 p. 16; the 2021 Garante order surviving only on appeal).
2. **C1, UPHELD IN PART (L27, L79).** The two statements of "only law" must agree (K7); the substance holds on the
   Garante, *Brillen* and Ola.
3. **C3, UPHELD IN PART (L80).** Art. 86 cannot support "obtain ... enforce": displaced by art. 86(3), no contest right,
   transitional reach (K3, K4; BEUC p. 7).
4. **C7, UPHELD IN PART (L726–728).** The "critical disanalogy" needs its prior association stated, and the Foodinho
   deployer's reliance on 22(2)(a) must be met.
5. **C20, UPHELD IN PART (L271–272).** The deployer chooses the channel in which the brake is offered; "no say over who
   may halt it" narrows (K2).
6. **C16, UPHELD IN PART (L656–657).** The supplier keeps a stop power; "every control" narrows, and "not hers" grows
   stronger.
7. **C42, UPHELD (L221–225).** The republican standard's scope rests on a misreading of Gädeke; how the paper judges the
   one-off case changes.
8. **C22, UPHELD (L513–514).** A found evaluation measures what AI credentials do; the line is false as written.
9. **C24, UPHELD IN PART (L688).** AI skills already screen in stated choices; "It is not one yet" narrows.
10. **C44, UPHELD IN PART (L770–771).** The exit reply rests on a table of voices, not deployers; the supplier terms are
    the evidence that exists.

Runners-up: C61 (the receipt's limits at the third duty) and C36 (Knaus and Balán in the prior-work paragraph).

## AUTHOR'S CALLs

1. **C7 (follow-on).** Whether the accommodated veto returns to Section 3 with a deployer-side present form (Foodinho),
   or stays out once the prior association is stated.
2. **C11.** Admit Robodebt and Toeslagen p. 57 as present cases of errors 10 and 7 (state as deployer), or leave out.
3. **C13.** Meet Yurrita's legitimation risk in §6, note it at the recourse duty, or leave it.
4. **C27 (with C35).** Admit some or all of the six new texts as voices, state the gap as a limit, or note only; in
   every case repair the count of fifteen (K11).
5. **C29.** China and error 5: keep "made" with the critical-use clauses noted, move to "in part", or admit the companion
   guide and change the competence cell. G17's premise no longer holds.
6. **C32.** Rebuild the India row on MeitY (recourse "partial (recommended, not in force)", control "no", per G22) or
   keep it and name its text.
7. **Choices left inside UPHELD rulings** (not counted above): C2 concede or narrow; C22 narrow or cite; C42 direction
   (a), (b) or (c); C48 keep or drop Gluschenko's six; C54 keep or mark "Brahman priests".
