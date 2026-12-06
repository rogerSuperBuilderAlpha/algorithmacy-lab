---
citekey: cms2024medicare
title: Medicare and Medicaid Programs; Patient Protection and Affordable Care Act; Advancing Interoperability and Improving Prior Authorization Processes for Medicare Advantage Organizations, Medicaid Managed Care Plans, State Medicaid Agencies, Children's Health Insurance Program (CHIP) Agencies and CHIP Managed Care Entities, Issuers of Qualified Health Plans on the Federally-Facilitated Exchanges, Merit-Based Incentive Payment System (MIPS) Eligible Clinicians, and Eligible Hospitals and Critical Access Hospitals in the Medicare Promoting Interoperability Program (Final rule, CMS-0057-F)
authors: Centers for Medicare & Medicaid Services; Department of Health and Human Services
year: 2024
doi: null
source_basis: partial-text
pages_read: 89 FR 8758-8760 (preamble, dates, summary of major provisions); 8798 (response on AI-tool data); 8872-8874, 8878-8879, 8897 (prior authorization reasons and timeframes); 8976-8977, 8979, 8981-8982, 8984-8985, 8988 (regulatory text)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WL/cms2024advancing/2024-00895.txt
sha256: a67d49081395b026160b4514dd8fbb91aaa6d6eb4c246f913255a43b488b7f41
verified: true
structure_sections: law; R2; R3; F8
type: regulation
venue: Federal Register 89(27), 8758-8988, 8 February 2024, FR Doc. 2024-00895, RIN 0938-AU87
source_url: https://www.federalregister.gov/documents/full_text/xml/2024/02/08/2024-00895.xml
record_check: Federal Register API (federalregister.gov/api/v1/documents.json?conditions[term]=CMS-0057-F) returns doc 2024-00895, citation 89 FR 8758, type Rule, published 2024-02-08, effective_on 2024-04-08; the saved XML's DEPDOC reads "[CMS-0057-F]"
facet: WL
supersedes: none
written: 2026-12-05
---

## Summary

Read: the preamble, the summary of major provisions, the prior-authorization sections searched for decision times and
reasons, and the amended regulatory text for MA, Medicaid FFS, Medicaid managed care, CHIP and QHP issuers. The local
text is my extraction of the Federal Register XML with `[[PAGE n]]` markers taken from its print-page tags. The rule
requires "impacted payers" (MA organizations, state Medicaid and CHIP fee-for-service programs, Medicaid and CHIP managed
care, QHP issuers on the federal exchanges) to build several APIs, to give a specific reason when they deny a prior
authorization, to decide within set times (except QHP issuers), and to post prior-authorization metrics publicly. The
regulations took effect on 8 April 2024; the reason, timeframe and metrics duties apply from 2026, the APIs from 2027.
The reason for a denial is owed to the provider; notice of the decision goes to providers and patients. The rule says
nothing about how a decision is made: CMS declined a commenter's request that payers disclose the "software
tools/artificial intelligence (AI) tools used".

## Key facts it relies on

- "These regulations are effective on April 8, 2024." (p. 8758, DATES) [quote]
- Prior-authorization process duties (reason for denial, timeframes, public metrics) have compliance dates "by January 1, 2026, for MA organizations and state Medicaid and CHIP FFS programs" and by the 2026 rating period or plan year for managed care and QHP issuers (p. 8760) [paraphrase, date quoted]
- Timeframes apply to "impacted payers, except for QHP issuers on the FFEs" (pp. 8759-8760) [quote]
- MA: "Beginning January 1, 2026, if the MA organization denies a prior authorization request (excluding request for coverage of drugs as defined in § 422.119(b)(1)(v)), in accordance with the timeframes established in §§ 422.568(b)(1) and 422.572(a)(1), the response to the provider must include a specific reason for the denial" (42 CFR 422.122(a), p. 8976) [quote]; parallel text for state Medicaid (p. 8979), CHIP (p. 8984) and QHP issuers (p. 8988) [paraphrase]
- MA standard decisions: "Beginning on or after January 1, 2026, for a service or item subject to the prior authorization rules in § 422.122, 7 calendar days after receiving the request for the standard organization determination." (42 CFR 422.568(b)(1)(ii), p. 8976) [quote]; 14 calendar days remains the limit for items not subject to § 422.122 (422.568(b)(1)(i), p. 8976) [paraphrase]
- Expedited: notice "to providers and patients of prior authorization decisions as expeditiously as a patient's health condition requires, but no later than 72 hours for expedited requests" for MA and state Medicaid and CHIP FFS (p. 8897) [quote]; Medicaid managed care already had the 72-hour limit (42 CFR 438.210(d)(2)(i), p. 8981) [paraphrase]
- What a reason may contain: "reference to the specific plan provisions on which the denial is based; information about or a citation to coverage criteria" or "a narrative explanation of why the request was denied" (p. 8872) [quote]
- Public metrics for MA include "The percentage of standard prior authorization requests that were approved after appeal, aggregated for all items and services." (42 CFR 422.122(c)(4), p. 8976) [quote]
- A commenter asked for data on "how the decision was made; software tools/artificial intelligence (AI) tools used; and persons involved in making the prior authorization decision" (p. 8798) [quote]; CMS: "we do not believe that the value outweighs the additional effort impacted payers would need to expend" (p. 8798) [quote]

## Critical notes

Interested source; corroborate: an agency describing its own rule; the obligations are quoted from the regulatory text
itself, which is the authority. No independent card on compliance yet (WE's `biniek2026medicare`, if it carries KFF
denial and appeal data, is the nearest; not checked by me). The lead (16) is right on 72 hours expedited and seven days
standard, a specific reason for each denial, and effective dates, with three corrections: (a) the seven-day standard
and the 72-hour notice apply to MA, Medicaid and CHIP, not to QHP issuers, which owe a reason but no new timeframe;
(b) the specific reason goes "to the provider", while the patient gets notice of the decision, not the reason, under
this rule (existing Medicaid notice and fair-hearing rules apply separately, p. 8897); (c) "effective" is 8 April 2024,
the duties bite from 1 January 2026 (APIs 2027). The rule is not about algorithms: it fixes time, reason and aggregate
reporting whatever the decision method, and CMS refused to require disclosure of AI tools used (p. 8798). For the
central finding it is law, not a firm, putting a reason and a clock in place; but the record goes to the provider and
to the public in aggregate, not to the person, and nothing reaches the tool.

Bearing: supports (law; R2: the regulator sets what the decision process must deliver, not what the patient must know) | narrows (central finding: the reason is the provider's, not hers; F8: AI-tool disclosure refused) | correction (lead 16 on scope and recipient)
Draft lines: L606-620 (central finding: record or remedy put in place by law); §6 R2 slot (L735); R3 slot (L743, public approval-after-appeal metrics as a measure of the arrangement)
