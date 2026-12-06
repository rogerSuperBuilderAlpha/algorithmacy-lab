# RC facet report: supplier–deployer contracts and the feasibility of the §7 duties

Agent-drafted. The author has not reviewed it and none of the text is his.

Drafter: Opus 5.5, 4 Dec 2026. Log: `RC.log.md`. Cards: `RUN/cards/` (12, all `verified: pending`). Downloads:
`~/iit-playground/berthon_ethics_local/run_2026_12r/RC/`. No sentence here is written for the paper.

## 1. Counts

| Read status | n | Cards |
|---|---|---|
| full-text | 5 | microsoft2026request, openai2026data, visa2025introduces, visa2026expands, mastercard2025unveils |
| partial-text | 7 | microsoft2026products, openai2026services, google2026cloud, birkholz2026architecture, sporny2025verifiable, south2025authenticated, li2026accountability |
| abstract / secondary | 0 | |

Total 12, the cap.

Already carded and used without a new card: microsoft2026responsible (Transparency Report p. 19 gap), parikh2025powering,
google2026agentic, visa2025trusted, microsoft2026enabling, microsoft2025multistage, microsoft2026audit, microsoft2026product,
microsoft2026data. Precheck functions run on the 12 cards: 0 field issues, 12/12 hashes match, every quotation found.

## 2. Entries

| citekey | Record verified by | Read | Bearing (tags) |
|---|---|---|---|
| microsoft2026request | Learn page meta (ms.date 2026-06-18; updated_at 2026-10-15; footer 2026-06-30) | full | supports F3, E7, E3, E9 |
| microsoft2026products | licensing page lists Nov 2026 English DPA; file "Last updated November 1, 2026" | partial | supports F3, E7, E8; law |
| openai2026data | page ("Updated Dec 1, 2025; Effective Jan 1, 2026") | full | supports F3, E7, E8; law |
| openai2026services | page (same dates) | partial | supports F3, F4, E7, E10; law |
| google2026cloud | page ("Last modified October 30, 2026") | partial | supports F3, E7, E8; law |
| birkholz2026architecture | RFC Editor header, RFC 9943, June 2026 | partial | correction; counter (narrows novelty); method |
| sporny2025verifiable | W3C TR page, Recommendation 15 May 2025 | partial | correction; counter (narrows); method |
| south2025authenticated | arXiv API, v1, 16 Jan 2025, unreviewed | partial | novelty; correction; counter |
| visa2025introduces | Internet Archive capture (live page bot-walled) | full | supports L864-866; diffusion; E7 |
| visa2026expands | Internet Archive capture (live page bot-walled) | full | diffusion; E7, E9 |
| mastercard2025unveils | Mastercard newsroom page | full | counter; correction; diffusion |
| li2026accountability | Crossref DOI; read as author's R1 manuscript (Zenodo, CC BY) | partial | supports F3, E8; counter; novelty |

## 3. The facet's question, answered card by card

**Controller and processor.** All three suppliers' business terms make the deploying customer the controller and the
supplier the processor: Microsoft DPA "Processor and Controller Roles and Responsibilities" (microsoft2026products), OpenAI
DPA s. 1.1 (openai2026data), Google Cloud DPA s. 4.1 (google2026cloud). Microsoft is an independent controller only for its
own "business operations". Exceptions in product-specific terms (Microsoft's "(b)") were not followed: UNVERIFIED for
Copilot and agents.

**Who holds the record.** Microsoft "logs, or enables Customer to log" access and use (DPA Appendix A, Event Logging);
agent-level audit is the customer's to enable (microsoft2026audit, already carded). The customer's instructions are its
"use and configuration of features" (DPA). None of the three addenda mentions AI, agents or action logs (keyword search, 0
hits in Microsoft's and Google's; OpenAI's read in full).

**Who answers a data subject.** In all three the supplier redirects her to the customer and will not answer her itself
(Microsoft DPA "Data Subject Rights"; OpenAI s. 2.4; Google s. 9.2.1). Each lists the customer's own customers among the
data subjects. Her only contract right against Microsoft directly is the Additional Safeguards Addendum (government
disclosure, burden of proof on her, individual claims only). OpenAI's Services Agreement disclaims third-party
beneficiaries (s. 16.10), like Microsoft's §16 (cited at L475).

**Who can approve or stop an agent.** Copilot Studio's human-review step goes to reviewers the maker names by e-mail;
"Requests can't be sent to users outside of your tenant" ("Important" box), while a later note says requests "could be
sent to users who are outside of the environment in which the agent flow was built" ("Run and test ..." Note). Both
quoted exactly in microsoft2026request; the page does not define tenant or environment, so whether they conflict is
UNVERIFIED. Under OpenAI's terms the customer suspends its End Users, and OpenAI may if the customer does not (s. 8.1).
The affected person has no stop power in any document read.

**Feasibility of the §7 duties (technical).**
- Signed receipt: standardized now. RFC 9943 (June 2026) defines signed statements, an append-only log and
  offline-verifiable receipts (birkholz2026architecture). AP2's spec already pairs mandates with receipts as dispute
  evidence (google2026agentic, carded). South et al. 2025 propose an agent's "auditable receipt of the actions taken".
- Her copy of the record: VC 2.0 (W3C Recommendation, May 2025) makes the person a holder of signed claims an
  organization issues, with selective disclosure (sporny2025verifiable).
- A reader she chooses: VC 2.0's holder-to-verifier presentation lets her show her credential to any verifier she picks
  (s. 1.2); nothing found on readers as such.
- Limits the standards state: a receipt proves who signed, not truth (RFC 9943 s. 9.2; VC 2.0 s. 1.1); issuers can
  register "some but not all" statements (RFC 9943 s. 9.3); firms may move contested cases off recorded workflows
  (li2026accountability, "accountability avoidance").
- Adoption: Visa's Agentic Ready reports 140+ acceptance participants and 175+ issuers in 45 markets, described as
  testing (visa2026expands, Visa's own figures, uncorroborated). TAP is named as a signal being tested by J.P. Morgan
  Payments and Airwallex. AP2: "more than 60 organizations" collaborating (parikh2025powering, Google's figure). No
  independent adoption count found.

**AP2's "non-repudiable audit trail" and the novelty of the receipt duty (scout's question).** Tested on the saved blog
and spec. The blog says the intent-cart-payment sequence "creates a non-repudiable audit trail" (How it works); the spec
says mandates and receipts "provide a non-repudiable picture of the transaction" in a dispute, and leaves "retention,
and retrieval requirements" out of scope (Dispute Evidence). So a signed, user-authorized audit trail for agent actions
exists in a published protocol, and the user who delegates is one of its parties. That narrows the novelty of a "signed
receipt" as a technique. It does not supply the paper's step: in AP2, TAP, Agent Pay and South et al. the protected
person is the principal who sends her own agent, or the merchant; none gives a receipt to a third person whom a
deployer's agent acts on.

**Transparency Report p. 19.** Located in the saved copy already carded (microsoft2026responsible; PDF p. 19, printed
p. 37; sha256 matches): external researchers found Copilot file access not "being recorded in Unified Audit Logs";
Microsoft's internal "enhanced logging" captured it; "The underlying logging issue was remediated". Re-checked this run.

## 4. DRAFT_v6 lines in scope

| Lines | Claim | Verdict | Cards |
|---|---|---|---|
| 268-273 | approvals go to the deployer's channels; "The customer has no route past the agent and no say over who may halt it" | supports (for the RFI feature: tenant-bound reviewers named by the maker). The roadmap quote itself rests on microsoft2026enabling | microsoft2026request; microsoft2026enabling, microsoft2025multistage (carded) |
| 393-401 | the record is "kept for the deployer"; Purview "if your organization enables auditing" | supports, with contract basis: customer is controller; Microsoft "enables Customer to log"; data subjects redirected to the customer. Counter-evidence for completeness: p. 19 audit gap (carded) | microsoft2026products, openai2026data, google2026cloud, li2026accountability; microsoft2026responsible |
| 468-477 | Services Agreement (consumer terms): third person has no right | nothing new for Microsoft's consumer terms; OpenAI's business terms have the same third-party disclaimer (s. 16.10) | openai2026services |
| 609-613 | Product Terms: duty runs to the customer | supports as a cross-supplier pattern (OpenAI s. 4.3 "solely responsible", s. 13.2 indemnity) | openai2026services, microsoft2026products |
| 650-656 | Microsoft's products and terms answer open questions "in the deployer's favour" | supports, and narrows the framing: Google's and OpenAI's business terms allocate the same way, so the pattern is not Microsoft's alone | openai2026data, google2026cloud, openai2026services |
| 862-866 | "The technique already exists, pointed the other way"; Visa protects the merchant; AP2 user approves constraints | supports for Visa (every problem in the TAP release is the merchant's). Narrows "pointed the other way": AP2 gives the delegating user a signed audit trail, Mastercard announces consumer control and a dispute process, South et al. give the delegating user signed scope. Adoption should be dated as testing, per Visa's own words | visa2025introduces, visa2026expands, mastercard2025unveils, south2025authenticated; parikh2025powering, google2026agentic (carded) |
| 866-870 | a signed receipt to the customer is feasible; names her as reader | supports feasibility (RFC 9943; VC 2.0). Narrows novelty of the technique; the step owed to the third person found nowhere. Counter: receipts prove signer, not truth or completeness; selective non-recording | birkholz2026architecture, sporny2025verifiable, south2025authenticated, li2026accountability |
| 875-881 | reader conditions (she chooses; deployer gives readable form; deployer bears misreading risk) | nothing found on readers directly; VC 2.0 holder/verifier model is the nearest technical support for "she chooses" | sporny2025verifiable |

## 5. Claims the sources contradict

- None contradicted outright. Two framings are narrowed: L654 attributes to Microsoft an allocation the other two
  suppliers share; L862 "pointed the other way" is too broad for AP2 and Mastercard, which name the delegating user.
- Possible tension to check at L271: the draft quotes the roadmap's "inline in the channel where the agent is deployed".
  If an agent is deployed on a public channel (e.g. a customer-facing website), the person chatting may be the
  customer; microsoft2026enabling's Summary says "the approver is whoever is chatting with the agent". That would put an
  approval in front of the customer, not past her. Not tested this run; flagged for the lead.

## 6. Gaps and blocks

- investor.visa.com: Cloudflare challenge (403) to plain requests, not circumvented; both releases read from public
  Internet Archive captures. A reader finds them on Visa's Investor Relations news page or Business Wire.
- li2026accountability: version of record (AI and Ethics 6(5), art. 515) not read; read the author's CC BY R1 manuscript.
  A library user finds the version of record under DOI 10.1007/s43681-026-01369-9.
- Not opened: Microsoft Product Terms' product-specific exceptions for Copilot/agents; Google Service Specific Terms for
  Gemini; Microsoft's definition of "environment" vs "tenant"; VC 2.0 implementation report; any SCITT deployment for
  agent actions; mastercard2026australia (403 to scout); RESERVE rows enkhzorigt2026required, garzon2026ai (cap).
- No independent (non-firm) evidence of how controllers answer data subjects for agent actions was found in this facet
  (RL's remit).
