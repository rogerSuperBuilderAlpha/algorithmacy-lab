# WE facet report (run_2026_12w): engineering, contestability, measurement (R1, R3, R5)

Agent-drafted. The author has not reviewed it and none of the text is his.

## 1. Counts

| Read status | Cards |
|---|---|
| full-text | 7 (henin2021beyond, kluttz2020shaping, biniek2026medicare, chen2026inappropriate, lokken2025estate, lokken2026estate, booth2026accelerating) |
| partial-text | 3 (fda2016applying, psi2024refusal, sweeney2026credential) |
| abstract / secondary | 0 |
| Peer-reviewed journal articles | 2 (henin2021beyond, AI & Society; chen2026inappropriate, JAMA Health Forum) |

Precheck (`--no-net`): all 10 cards ok on fields and sha256; quotations located except five explained in the cards
(margin line numbers in the NCCoE PDF; a line-end hyphen in Doc. 162).

## 2. Leads

| Lead | Outcome | Card / reason |
|---|---|---|
| 19 FDA HF guidance; ISO 14971 hierarchy | CORRECTED | fda2016applying. Ranking found (2016, §7, p. 19): inherent safety by design, then protective measures, then information for safety (warnings, training). The live FDA URL now serves a 3 Aug 2026 revision; substance unchanged. FDA also requires labeling and training where design cannot remove the error. ISO 14971 itself BLOCKED (paywalled). |
| 20 Contestability by design | FOUND in part | henin2021beyond (journal); kluttz2020shaping (= "Mulligan, Kluttz and Kohli", a book chapter, 2020, SSRN 2019). Alfrink et al. and Hirsch et al. CARDED already. Almada 2019 BLOCKED (ACM DL). |
| 21 KFF Jan 2026 | FOUND | biniek2026medicare: 4.1 million, 7.7%, 11.5%, 80.7% exact; published 28 Jan 2026. Peer-reviewed: chen2026inappropriate (on CMS sanctions, not appeal rates). Vabson et al. 2025 (Health Affairs, claims, 57% of denials overturned) logged, not carded. |
| 22 Senate PSI Oct 2024 | FOUND | psi2024refusal: 8.7% (2019) -> 22.7% (2022), p. 21, exact. |
| 23 Lokken v. UnitedHealth | FOUND, CORRECTED | lokken2025estate (13 Feb 2025: contract and good-faith claims proceed; exhaustion waived; five counts preempted); lokken2026estate (9 Mar 2026: discovery compelled into nH Predict's development and use, but not its data, rules, source code or medical guidelines). |
| 24 NIST agent identity; IETF WIMSE draft | FOUND (labelled drafts) | booth2026accelerating (NCCoE concept paper, draft, Feb 2026: questions, enterprise scope only); sweeney2026credential (individual Internet-Draft -02, 30 Oct 2026, "work in progress"). |

## 3. Entries

| Citekey | Record verified by | Read | Bearing (tags) |
|---|---|---|---|
| fda2016applying | FDA's own URL (2026 rev.) + IA capture of FDA URL (2016) | partial | supports and narrows R1; correction (edition) |
| henin2021beyond | Crossref; HAL record | full (deposit) | supports R3, F8; narrows R2 |
| kluttz2020shaping | Crossref (SSRN, reprint); Cambridge Core title page | full | supports R3/R1; narrows (professional, not affected person) |
| biniek2026medicare | KFF page; cited by chen2026inappropriate | full | supports R3, central finding; counter (insurer reverses 80.7% once invoked) |
| psi2024refusal | committee site; cited by court in lokken2026estate | partial | supports F8, central finding; R3, R5; narrows (causation alleged) |
| chen2026inappropriate | Europe PMC (DOI, PMCID) | full | supports R3, law; counter (state sanctions exist) |
| lokken2025estate | court header and signature on filing | full (core sections) | supports central finding (law); narrows (preemption; remedy limited to deployer's terms); R5 |
| lokken2026estate | court header and signature on filing | full | supports central finding; narrows R2 (model withheld); correction |
| booth2026accelerating | NIST server, cover page | full | supports R5 as problem; narrows (enterprise, principal only) |
| sweeney2026credential | IETF archive header | partial | supports R5 (mandate specifiable); narrows (no liability, no affected person) |

## 4. What each DRAFT_v10 line in scope can rest on

| DRAFT_v10 line | Verdict | Cards (read depth) |
|---|---|---|
| L728-733, R1 (move the work into the system) | supports, narrowed | fda2016applying (partial): design first, training last, with reasons (memory, access, decay); "additional training" refused without data. Narrows: residual labeling and training still required; medical-device scope; ISO 14971 unread. kluttz2020shaping (full): contestability built in "from the outset". No peer-reviewed article on the hierarchy carded. |
| L735-741, R2 (regulate the design) | narrows | lokken2026estate (full): litigation compelled records about the system but not its model; henin2021beyond (full) wants contestability wider than GDPR's trigger. |
| L743-747, R3 (measure what people can do where the system acts on them) | supports | biniek2026medicare (full): 11.5% of denials appealed, 80.7% overturned, by insurer; psi2024refusal (partial): under 10% sought reconsideration in 2022, and an insurer studied which cases would be appealed; chen2026inappropriate (full): enforcement measures procedure, not merits; henin2021beyond and kluttz2020shaping (full): contestability as a property of the system. |
| L757-760, R5 (moment of delegation; mandate binds deployer) | supports the first half, nothing found for the second | booth2026accelerating (full) and sweeney2026credential (partial): declared, narrowing, revocable delegation and audit chains are live standards work; neither allocates the consequences of acts outside the mandate or provides for a third party acted on. lokken2025estate: the surviving claim runs on the deployer's own contract terms. |
| L623, central finding (record or remedy put there by law) | supports | lokken2025estate, lokken2026estate (full): the remedy and the record came from a court; biniek2026medicare, psi2024refusal: the appeal route is Medicare's. Counter to note: insurers reverse most appealed denials themselves (biniek2026medicare), but inside a process the law requires. |
| L707, Kellogg et al. (no procedure to contest) | supports (other domain) | psi2024refusal; kluttz2020shaping ("out-of-band" appeals). |

## 5. Claims in DRAFT_v10 or the leads that the sources contradict

- Lead 19: "FDA ... (2016)" as the current text. FDA's live document is the 3 Aug 2026 revision; cite the edition used. The guidance does not rank training out: it requires it as a residual layer.
- Lead 20: "Mulligan, Kluttz and Kohli" is a book chapter (Kluttz, Kohli and Mulligan, alphabetical), not a journal article; "Alfrink et al. 2022" is Minds and Machines 33 (2023), online 2022.
- Lead 23: "discovery into nH Predict" omits that the court refused the model's data, rules and source code (Doc. 162, p. 8). The Feb 2025 order also dismissed five of seven counts as preempted.
- Lead 24: the NIST item is a draft concept paper asking questions; the IETF item is an individual draft, not a WIMSE working-group document.
- Doc. 162 n. 1 dates the Senate report "Oct. 17, 2022"; the report is of 17 Oct 2024.
- No contradiction found to DRAFT_v10's text in the lines named.

## 6. Gaps and blocks

| Item | Status | Where a library user would find it |
|---|---|---|
| ISO 14971 (2007; 2019) | BLOCKED, paywalled standard | ISO or national standards body; standards databases |
| Almada 2019, ICAIL | BLOCKED, ACM 403 | ACM Digital Library, doi 10.1145/3322640.3326699 |
| Henin and Le Métayer 2021, version of record | BLOCKED, Springer cookie gate (deposit read instead) | Springer, doi 10.1007/s00146-021-01251-8 |
| Lokken docket (later orders, objections) | BLOCKED, PACER; CourtListener API needs credentials | PACER, D. Minn. 0:23-cv-03514 |
| Vabson, Hicks, Chernew 2025 | not carded (cap); abstract seen | Health Affairs, doi 10.1377/hlthaff.2024.01485 |
| OIG reports of 11 June 2026 (SNF and LTCH/IRF denials) | not opened (cap) | oig.hhs.gov, cited in chen2026inappropriate refs 4-5 |
| draft-ietf-wimse-aims-00; NCCoE comment summary | not opened (cap) | datatracker.ietf.org; pages.nist.gov/nccoe-ai-identity |
| Peer-reviewed source for the hierarchy of controls applied beyond devices | not found in this facet | open search for the next run |
