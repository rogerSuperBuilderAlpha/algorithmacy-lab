---
citekey: sporny2025verifiable
title: Verifiable Credentials Data Model v2.0
authors: Sporny, Manu; Thibodeau Jr, Ted; Herman, Ivan; Cohen, Gabe; Jones, Michael B.
year: 2025
doi: null
source_basis: partial-text
pages_read: front matter (status, editors); Abstract; s. 1.1-1.2 (incl. Ecosystem Overview); s. 2 Terminology. Keyword search of the whole text for holder, selective disclosure, tamper, privacy-respecting
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RC/sporny2025verifiable/page.html
sha256: a9196a3d0b6601356c4e127bad24f8c7f2c17f6ed22e41b35755a910104156f8
verified: corrected
structure_sections: correction; counter; method
type: standard (W3C Recommendation)
venue: World Wide Web Consortium, W3C Recommendation 15 May 2025 (https://www.w3.org/TR/2025/REC-vc-data-model-2.0-20250515/)
source_url: https://www.w3.org/TR/vc-data-model-2.0/
record_check: W3C TR page fetched 2026-12-04 (200): "W3C Recommendation 15 May 2025"; v2.0 editors Manu Sporny (Digital Bazaar), Ted Thibodeau Jr (OpenLink Software), Ivan Herman (W3C), Gabe Cohen (Block), Michael B. Jones (Invited Expert); no DOI
facet: RC
supersedes: none
written: 2026-12-04
---

## Summary

Read: abstract, introduction with the ecosystem overview, and terminology (partial-text; the data-model, securing and privacy sections were searched by keyword only). The Recommendation defines a data model for tamper-evident claims an issuer makes about a subject, held by a holder in a repository such as a wallet, and presented to verifiers. The holder is "often, but not always" the subject; example holders include "customers". The holder can disclose selectively. The document separates verification (the credential is authentic and current) from the truth of the claims, which verification does not establish. It is the standard on which a person could hold her own signed copy of a statement an organization makes about her.

## Key facts it relies on

- "A verifiable credential is a specific way to express a set of claims made by an issuer, such as a driver's license or an education certificate." [quote] (Abstract)
- Three-party model: "a three-party ecosystem for the exchange of these credentials that is composed of issuers, holders, and verifiers." [quote] (Abstract)
- Holder: "A holder is often, but not always, a subject of the verifiable credentials they are holding. Holders store their credentials in credential repositories." [quote]; "Example holders include students, employees, and customers." [quote] (s. 1.2 Ecosystem Overview)
- Issuers "include corporations, non-profit organizations, trade associations, governments, and individuals." [quote] (s. 1.2)
- "Verifiability of a credential does not imply the truth of claims encoded therein." [quote] (s. 1.1)
- Selective disclosure: "The ability of a holder to make fine-grained decisions about what information to share." [quote] (s. 2 Terminology)
- Tamper evidence: "A tamper-evident credential whose authorship can be cryptographically verified." [quote] (s. 2, "verifiable credential")

## Critical notes

A W3C consensus standard; editors from firms with commercial interests in credentials (Digital Bazaar, Block), but not a firm on its own programme. It says nothing about AI agents. AP2's mandates are described in the AP2 materials as verifiable credentials (scout note, from the AP2 spec; not re-read this run, UNVERIFIED here). The Recommendation's implementation report was not opened, so adoption of VC 2.0 is not shown by this card.

For the §7 duties: a deployer could issue a credential to the affected person recording an agent's action on her case, which she holds and can show to a reader of her choice (selective disclosure). The standard supplies the holder role the paper wants her to have. It also carries the same limit as SCITT: a valid credential proves who said it, not that it is true or complete.

R-1 read (4 Dec 2026): applied V-1's FIX: "copy of her part of the record" is FACETS.md's wording, not DRAFT_v6's; the Bearing now quotes the draft's "the part that concerns her" (L868-869; V-1 gave L870, but the sentence ends on L869) and "a reader she chooses" (L799). All 11 quotations exact (Abstract; s. 1.1; s. 1.2 Ecosystem Overview; s. 2 Terminology).

Bearing: correction; counter in part (the copy of "the part that concerns her" (DRAFT_v6 L868-869) and "a reader she chooses" (L799) are technically supported by a published standard in which the person is the holder; feasibility is not the obstacle); method. Narrows DRAFT_v6 L866-870 and L875-881 by showing the holder-controlled form already exists.
Draft lines: 862-870; 871-881.
