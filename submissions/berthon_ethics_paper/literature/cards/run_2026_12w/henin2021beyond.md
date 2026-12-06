---
citekey: henin2021beyond
title: Beyond explainability: justifiability and contestability of algorithmic decision systems
authors: Henin, Clément; Le Métayer, Daniel
year: 2021
doi: 10.1007/s00146-021-01251-8
source_basis: full-text
pages_read: HAL deposit pp. 1-17 (preprint pagination), §§1-4.2 and §6; §5 related work skimmed
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WE/henin2021beyond/hal.pdf
sha256: 850c659ac9ca3eaa07e194e9830a63cc5e9e3c51c02012f6637ab6713e33f208
verified: true
structure_sections: R3; R2; F8
type: article
venue: AI & Society 37(4), 1397-1410 (online 30 Jul 2021)
source_url: https://inria.hal.science/hal-03165232/document
record_check: crossref https://api.crossref.org/works/10.1007/s00146-021-01251-8 (title, AI & SOCIETY, 37(4), 1397-1410, 2021); HAL hal-03165232v1 record names the DOI
facet: WE
supersedes: none
written: 2026-12-05
---

## Summary

Read in full from the authors' HAL deposit (submitted 10 Mar 2021); the Springer version of record was behind a cookie
gate and was not compared, so locators are the deposit's own pages and sections, not pp. 1397-1410. The article argues
that explainability is useful but not sufficient for the legitimacy of high-stakes algorithmic decision systems, and that
the key requirements should be justifiability and contestability. It separates an explanation (understanding a
decision), a justification (arguing the decision is good) and a contestation (arguing it is bad). It holds that
contestability is needed for accountability and legitimacy, criticises GDPR's "solely automated" trigger as too narrow,
and proposes that a system be justifiable and contestable whenever it can affect any stakeholder. It sorts who
contests (impact-assessment stakeholders, experts, professionals, laypersons) and demonstrates a prototype, Algocate,
for professionals and affected laypersons. It treats technical means as support for a legal, political and
organisational framework, not a substitute.

## Key facts it relies on

- Thesis: "We argue that the key requirements for high stakes decision systems should be justifiability and contestability." (abstract, p. 1) [quote]
- Definitions: "the goal of a justification is to convince that a decision is good"; "the goal of a contestation is to convince that the decision is bad (or inadequate, inappropriate)" (§2, p. 2) [quote]
- Because a justification may be judged inadequate (Binns's term), "contestability is also a key requirement for accountability" (§2, p. 3) [quote for the quoted words]
- On the GDPR trigger: the conditions "are too restrictive for at least two reasons: they seem to exclude decisions taken on the basis of an ADS" when not based only on it, "and decisions that would not have a significant impact on individuals" (§3.6, p. 9) [quote for the quoted words]
- Proposed rule: "an ADS must be accountable, and therefore justifiable and contestable, as soon as it can have an impact on any stakeholder" (§3.6, p. 9) [quote]
- For everyday services, "justifications and possibilities of contestation should be provided to lay users in a very simple and accessible way" (§3.6, p. 10) [quote]
- Four situations of contestation, the fourth being "Laypersons affected by the outcomes of the ADS" (§4, p. 10) [quote]
- Quoting Kluttz et al.: "calls for explainability fall short and should be replaced by regulatory approaches that drive contestable design" (§3.5, p. 8) [quote; secondary for Kluttz, carded separately as kluttz2020shaping]
- Limit stated by the authors: "we do not want to suggest that justifiability and contestability could be reduced to technical issues" (§6, p. 17) [quote]

## Critical notes

Peer-reviewed journal article (AI & Society), read from the authors' deposit; the deposit may differ from the version
of record in wording and certainly differs in pagination, so a quotation must be re-checked against the Springer text
(a library user would find it under the DOI) before it enters the paper. The proposal is normative and the prototype is
illustrated with invented cases (a vaccine-allocation example, §4.2), not evaluated with users. Its contestation of last
resort is legal: when the system's justification prevails, "The contestation may still proceed but it should then take
the form of legal proceedings" (§4.2, p. 13) [quote], which fits the paper's claim that recourse comes from law. It
cites the EU's draft DSA (Recital 44) as the route by which contestation would become a legal requirement for platforms
(§6, p. 16). Lead 20 named Mulligan, Kluttz and Kohli, Almada 2019, Alfrink et al. and Hirsch; this card adds the
journal-article statement of contestability that the brief asks for first; Alfrink et al. 2023 (Minds and Machines) and
Hirsch et al. 2017 are already carded (alfrink2023contestable; hirsch2017).
Bearing: supports (R3: contestability is a requirement that the arrangement, not the person, must meet; F8: the GDPR's
"solely automated" trigger leaves gaps); narrows (R2: the authors want contestability for any stakeholder, wider than
the law the paper cites). Tags R3, R2, F8.
Draft lines: DRAFT_v10 L743-747 (R3 slot); L623 (EU law as source of the right to contest); L707 (Kellogg et al.'s
missing procedure to contest).
