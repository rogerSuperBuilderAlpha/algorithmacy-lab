---
citekey: fpf2022automated
title: Automated Decision-Making Under the GDPR: Practical Cases from Courts and Data Protection Authorities
authors: Barros Vale, Sebastião; Zanfir-Fortuna, Gabriela
year: 2022
doi: null
source_basis: partial-text
pages_read: printed pp. 1-4 (contents, background and overview), 12-13 (s. 1.5, art. 22(3) safeguards, Cases 3 and 6), 22-23 (Cases 17-18, Uber), 24 (Case 19, Ola), 48-49 (Conclusion); PDF pages run two ahead of the printed numbers (printed p. 2 = PDF p. 4); the rest not read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RL/fpf2022automated/report.pdf
sha256: 071d8e70f813a1877062e9ae4bd19b65fb1ae50b7fb3962666372a3f1e4afcb7
verified: corrected
structure_sections: law; F1; F3; counter
type: report (non-profit)
venue: Future of Privacy Forum, May 2022
source_url: https://fpf.org/wp-content/uploads/2022/05/FPF-ADM-Report-R2-singles.pdf
record_check: FPF record page (scout: title, 17 May 2022); PDF cover read this run: "MAY 2022", "AUTHORED BY Sebastião Barros Vale and Gabriela Zanfir-Fortuna for the Future of Privacy Forum" (settles the authors the scout left UNVERIFIED)
facet: RL
supersedes: none
written: 2026-12-04
---

## Summary

Read in part: overview, the art. 22(3) section, the Uber and Ola cases, and the conclusion. The report surveys more than 70 cases to April 2022 (19 court rulings and over 50 DPA decisions, opinions or guidance) from 18 EEA states, the UK and the EDPS (p. 2). Its main conclusion is that the GDPR as a whole "has been effectively applied" to protect individuals in automated decision-making cases, including where art. 22's threshold is not met (pp. 3, 48). It reports that in virtually all cases where a process was found unlawful, DPAs also ordered specific measures beyond fines (p. 4). It summarises the Italian decisions against Deliveroo and Foodinho for missing art. 22(3) safeguards (p. 13). It also shows the limits of the access route in court: in the 2021 Amsterdam first-instance Uber cases, the court, as FPF reports it, held the deactivations not solely automated, so art. 15(1)(h) did not apply, ordered access for two drivers only, and rejected other requests as too general or not shown to serve verification; in the Ola case it ordered access to the data behind a fraud-probability score (pp. 22-24).

## Key facts it relies on

- Scope: "more than 70 cases — 19 court rulings and more than 50 enforcement decisions, individual opinions or general guidance issued by DPAs, — from a span of 18 EEA Member-States, the UK and the European Data Protection Supervisor (EDPS)." p. 2 [quote]
- Before the GDPR, art. 22's predecessor "has only scarcely been enforced under previous law." p. 2 [quote]
- Main claim: the GDPR "has been effectively applied to protect the rights of individuals in such cases, even in those situations where the ADM at issue does not meet the high threshold established by Article 22 GDPR" p. 3 [quote]
- Orders, not only fines: "in virtually all cases where an ADM process was found to be unlawful, DPAs went beyond issuing administrative fines by also ordering specific measures" p. 4 [quote]
- Foodinho (2021): the Garante found the company "did not implement procedures (like setting up a dedicated communication channel) allowing its riders to exercise the rights listed under Article 22(3) GDPR." p. 13, Cases 3 and 6 [quote]
- Uber, first instance (Case 17): art. 15(1)(h) not applicable "because Uber did not make fully automated decisions"; access ordered for two drivers only; the court rejected Uber's argument that access would reveal fraud-detection parameters as not substantiated. p. 22 [quote and paraphrase]
- Uber, first instance (Case 18): a request for "all personal data relating to them that it processes" was rejected as too general; access to anonymised ratings only. p. 23 [quote and paraphrase]
- Divergence: "a point of divergence is emerging in practice", with some DPAs pushing for information about the logic involved in any profiling, not only qualifying ADM. p. 49 [quote and paraphrase]

## Critical notes

- Interested source; corroborate. FPF describes itself as a non-profit that "serves as a catalyst for privacy leadership and scholarship" (inside cover); its funding was not checked (UNVERIFIED); its "effectively applied" is a judgment on case outcomes, not a measure of how many affected people obtained a record or remedy. The Foodinho summary is corroborated by `garante2021foodinho` (§3.3.6). The Uber and Ola summaries are of first-instance judgments (2021), and the holdings on this card are FPF's summaries (the Amsterdam judgments were not opened); FPF does not mention an appeal. The scout's `amsterdam2023uber` ECLI (ECLI:NL:GHAMS:2023:804, Gerechtshof Amsterdam, 4 April 2023, case 200.295.806/01), BLOCKED to the drafter, is the **Ola** appeal, not Uber. The lead read it in a browser (`verify/LIBRARY_L.md` §2; the lead's reading, not re-read by R-1): the court set aside the first-instance refusal and ordered Ola to grant access and the art. 15(1)(h) information on the fraud probability score, the earning profile and ride allocation "binnen twee maanden", under a penalty of EUR 3,000 a day (Beslissing); rov. 3.48 holds that pointing to the privacy policy did not comply. Whether the Uber cases were appealed, and with what outcome, is UNVERIFIED (reported as appealed only in the RL log; the Uber appeal was not read).
- Cut-off April 2022: before *SCHUFA* (2023), *F.F.* (2023), *Dun & Bradstreet* (2025) and the 2024 Foodinho decision.
- R-1 read (4 Dec 2026): applied V-1's three FIXes (Ola is Case 19, printed p. 24 = PDF p. 26; "that were appealed" came from the RL log, not FPF, which never mentions an appeal; the court holdings are FPF's summaries) and replaced the BLOCKED line with the lead's reading of ECLI:NL:GHAMS:2023:804 from LIBRARY_L §2, which is the Ola appeal. That appeal went further than the first instance FPF reports (art. 15(1)(h) information ordered under penalty), which strengthens the card's counter reading for Ola only. All 11 quotations exact (printed pp. 2-4, 13, 22-23, 49 = PDF + 2). Note: in Case 17 the other drivers' requests failed because they had already had sufficient information (p. 22); "too general" is Case 18 (p. 23); the Summary's combined wording covers both.
- Bearing: counter (law; F1; F3): the report's conclusion contests any reading of the GDPR routes as paper only, since courts and DPAs applied them in dozens of cases with fines and orders. Narrows at the same time: the Uber cases show how a "human in the loop" claim took decisions outside art. 15(1)(h) at first instance and how access requests failed for generality. Supports L27 and L79-80 ("only law gives"): every remedy in the survey comes from law, none from a firm's own terms.
- Draft lines: L27, L79-80, L604, L712-715.
