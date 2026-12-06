---
citekey: birkholz2026architecture
title: An Architecture for Trustworthy and Transparent Digital Supply Chains
authors: Birkholz, Henk; Delignat-Lavaud, Antoine; Fournet, Cédric; Deshpande, Yogesh; Lasker, Steve
year: 2026
doi: null
source_basis: partial-text
pages_read: Abstract; Status; s. 1 Introduction; s. 3 Terminology; s. 4 Definition of Transparency; s. 8 Privacy Considerations; s. 9 Security Considerations through 9.3. Sections 2, 5-7 and 9.4-11 read by heading only
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RC/birkholz2026architecture/rfc9943.txt
sha256: 204aea020731e1306e8ffe0aaae5c9559a7a8edf24bd089ae79d6a6d6c7676f1
verified: corrected
structure_sections: correction; counter; method
type: standard (IETF RFC 9943, Standards Track)
venue: Internet Engineering Task Force, RFC 9943, June 2026 (SCITT working group); ISSN 2070-1721
source_url: https://www.rfc-editor.org/rfc/rfc9943.txt
record_check: RFC Editor text header fetched 2026-12-04 (200): "Request for Comments: 9943", "Category: Standards Track", authors' surnames and affiliations (Fraunhofer SIT; Microsoft x2; ARM; Lasker unaffiliated in header), "June 2026"; scout confirmed the datatracker record. Given names (H., A., C., Y., S. in the header) confirmed in the RFC's "Authors' Addresses": Henk Birkholz (Fraunhofer SIT), Antoine Delignat-Lavaud (Microsoft), Cédric Fournet (Microsoft), Yogesh Deshpande (ARM), Steve Lasker. No DOI recorded (RFCs carry 10.17487/RFC9943 by RFC Editor convention; not resolved this run, so null)
facet: RC
supersedes: none
written: 2026-12-04
---

## Summary

Read: introduction, terminology, the definition of transparency, privacy and the first security considerations (partial-text). RFC 9943 is a Standards Track architecture (SCITT; "Category: Standards Track", "This is an Internet Standards Track document", header and Status) for making signed statements transparent. An Issuer signs a Statement; a Transparency Service checks a registration policy, appends it to an append-only verifiable data structure, and issues a Receipt, a signed proof of inclusion that anyone can verify offline. The scope is software supply chains, but the design is "content-agnostic" and the RFC says it "potentially allows future usage with other supply chains" (s. 1). Two limits matter for a receipt duty: registering a statement proves only that the issuer made it, not that it is true; and issuers can register some statements and withhold others. Privacy is left to issuers, who must weigh putting personal data into statements against the service's posture.

## Key facts it relies on

- Receipts: "Once the signed statement is registered, the TS issues a receipt." [quote] (s. 1)
- Purpose: "this specification supports relying parties obtaining proof that signed statements were recorded and checked for their validity at the time they were registered." [quote] (s. 1)
- A Receipt "is universally verifiable without online access to the TS." [quote] (s. 4)
- "Transparency does not prevent dishonest or compromised Issuers, but it holds them accountable." [quote] (s. 4)
- "Transparency is implemented by providing a consistent, append-only, cryptographically verifiable, publicly available record of entries." [quote] (s. 4)
- Scope: "For simplicity, the scope of this document is limited to use cases originating from the software supply chain domain." [quote] (s. 1)
- Truth not proven: "Issuers can make false Statements either intentionally or unintentionally; registering a Statement only proves it was produced by an Issuer." [quote] (s. 9.2)
- Completeness not guaranteed: "Issuers can refuse to register their Statements with a TS or selectively submit some but not all the Statements they issue." [quote] (s. 9.3)
- Personal data: "Issuers must carefully review the inclusion of private, confidential, or Personally Identifiable Information (PII) in their Statements against the TS's privacy posture." [quote] (s. 8)

## Critical notes

Not an interested source in the firm sense, though two of five authors are listed with Microsoft affiliations (header). An IETF consensus document. It says nothing about AI agents; applying it to agent actions is an inference, labelled as such. No deployment of SCITT for agent actions was found this run (none searched beyond the scout's Crossref queries).

For the §7 receipt duty: the standard shows the cryptographic parts (signed statement, independent log, offline-verifiable receipt) are standardized now. It also shows what a receipt does not give: it does not prove the statement true (s. 9.2), and it does not force the issuer to log everything (s. 9.3). A receipt issued by the deployer on its own agent's actions would inherit both limits unless something outside the protocol requires complete registration.

R-1 read (4 Dec 2026): applied V-1's OVERSTATED (small) and fixes, all confirmed in rfc9943.txt: given names no longer UNVERIFIED (Authors' Addresses, l. 1742-1772; "Cédric" with accent); "Proposed Standard" is not in the file, which says "Standards Track"; the other-supply-chains claim now quotes s. 1 ("potentially allows"). All 10 quotations exact (s. 1 l. 118, 130, 150; s. 4 l. 583-595; s. 8 l. 1267; s. 9.2 l. 1314; s. 9.3 l. 1325). "The technique already exists" is DRAFT_v6 L862.

Bearing: correction (an existing standard that moves verification onto an artifact any relying party can check); counter in part (feasibility of signed receipts is not in doubt, so the novelty of the duty lies in naming the affected person as holder, not in the technique); method. Narrows DRAFT_v6 L862-870: "The technique already exists" holds and is broader than payments, but a receipt proves who signed, not that the record is complete or true.
Draft lines: 862-870; 393-399.
