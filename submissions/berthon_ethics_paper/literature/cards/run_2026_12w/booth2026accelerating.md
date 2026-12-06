---
citekey: booth2026accelerating
title: Accelerating the Adoption of Software and AI Agent Identity and Authorization (Concept Paper, Draft)
authors: Booth, Harold; Fisher, Bill; Galluzzo, Ryan; Roberts, Joshua
year: 2026
doi: null
source_basis: full-text
pages_read: pp. 1-10 (whole concept paper, cover to Appendix A)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WE/booth2026accelerating/cp.pdf
sha256: b303f7fba8c916f440a9435fa48d0e4465553f6b974d3157a1494747589e0b71
verified: corrected
structure_sections: R5; F8; voice
type: report
venue: NIST National Cybersecurity Center of Excellence (NCCoE), concept paper, draft, February 2026; public comment 5 Feb-2 Apr 2026
source_url: https://www.nccoe.nist.gov/sites/default/files/2026-02/accelerating-the-adoption-of-software-and-ai-agent-identity-and-authorization-concept-paper.pdf
record_check: NIST's own server (nccoe.nist.gov); cover page names the four authors, "National Institute of Standards and Technology", "DRAFT", "February 2026"; CSRC lists it as an initial public draft dated 5 Feb 2026 (search result only, page not opened)
facet: WE
supersedes: none
written: 2026-12-05
---

## Summary

Read in full. A draft concept paper from NIST's NCCoE seeking comment on a proposed project to show how existing
identity and authorization standards (OAuth 2.0 and extensions, OpenID Connect, SPIFFE, NGAC and NIST's own SP 800-207,
SP 800-63-4, NISTIR 8587) can be applied to software and AI agents. It poses questions, not answers, under
identification, authentication, authorization, auditing and non-repudiation, and prompt injection. Its areas of interest
include access delegation that links user identities to agents to "maintain accountability", and logging that links
agents' actions to their identity. It limits the first project to enterprise use cases and defers agents acting for the
public or for individuals. The planned deliverable is a practice guide. It sets no requirement.

## Key facts it relies on

- Among its questions: "How do we handle delegation of authority for" on-behalf-of scenarios, and "How do we bind agent identity with human identity to support" human-in-the-loop authorizations (Questions, 4. Authorization, p. 4) [quote for the quoted words]
- "How do we ensure non-repudiation for agent actions and binding back to human authorization?" (Questions, 5. Auditing and non-repudiation, p. 4) [quote]
- Area of interest: "Access Delegation. Link specific user identities to AI agents or software systems to support effective delegation controls and maintain accountability for the actions of automated systems." (§2, lines 95-97, p. 6) [quote]
- Scope: "The focus of the project will be on enterprise use-cases where greater control and visibility can be maintained over agents and the systems they access." (§3, lines 150-151, p. 7) [quote]; external agents and "use-cases focused on public facing or individual agents could be addressed in future iterations" (§3, lines 151-154, p. 7) [quote]
- Deliverable: "the ultimate deliverable will be a practice guide detailing example implementation details built in the NCCoE laboratories using commercially available technologies" (§4, lines 176-179, p. 8) [quote]

## Critical notes

Interested source; corroborate. Locator note: the PDF prints running line numbers (1-200+) in the margin, so the
quotations from §§2-4 are interrupted by those numbers in the extracted text and a mechanical search will not find them;
the line numbers given are the paper's own. A government agency's draft for comment, not a standard and not peer-reviewed; NIST
writes it with industry and says identification of products implies no endorsement. Corroboration: sweeney2026credential
(an IETF individual draft) addresses the same delegation problem; no peer-reviewed source carded. Lead 24 said "NIST work
on AI agent identity and authorization (2025-26)": the document exists, dated February 2026, and is a concept paper
asking questions, so it must not be cited as NIST guidance or a NIST requirement. Later steps (a comment summary at
pages.nist.gov/nccoe-ai-identity, said in search results to report over 600 responses) were not opened. For R5: the
accountability it seeks runs from the agent back to the enterprise and the authorizing user; the person the agent acts
on, and agents serving members of the public, are out of scope for now (p. 7).
Gives the person on the receiving end: tool no (p. 6-7, enterprise scope); competence no; control no (control is the
enterprise's, p. 7); record partial (logs bind actions to identities, p. 6, for the operator's use); recourse no.
Bearing: supports (R5: a declared, bound delegation is a live standards problem); narrows (the binding sought is to the
principal and the enterprise, not one that binds the deployer toward an affected person). Tags R5, F8, voice.
Draft lines: DRAFT_v10 L757-760 (R5 slot).
Corrected by W-2: the source reads "to support effective delegation controls and maintain accountability" (§2, ll. 95-97, p. 6); the Summary's quoted "to maintain accountability" is not in the text, so "to" moved outside the quotation marks.
