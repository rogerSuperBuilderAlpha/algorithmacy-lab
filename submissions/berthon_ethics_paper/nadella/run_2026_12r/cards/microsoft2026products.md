---
citekey: microsoft2026products
title: Microsoft Products and Services Data Protection Addendum (DPA)
authors: Microsoft
year: 2026
doi: null
source_basis: partial-text
pages_read: table of contents; Introduction (definitions, applicability); Data Protection Terms; "Processing of Personal Data; GDPR" incl. "Processor and Controller Roles and Responsibilities", "Data Subjects", "Data Subject Rights; Assistance with Requests"; "Auditing Compliance"; Appendix A "Event Logging"; Appendix B; Appendix C (Additional Safeguards Addendum) ss. 1-5; Attachment 1 (GDPR Terms) opening paragraphs. Keyword search of the whole text for AI, generative, Copilot, agent, Bing (0 hits). Locators name the section heading
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RC/microsoft2026products/dpa_nov2026.docx
sha256: f324f04afcb9763324411da705e6df6d79b704c74dab04f0a6e62bc2404425aa
verified: corrected
structure_sections: F3; E7; E8; law
type: firm terms (data protection addendum)
venue: Microsoft Licensing, English (WW) version "Last updated November 1, 2026"; binding on Microsoft "as of November 1, 2026"
source_url: https://www.microsoft.com/licensing/docs/documents/download/MicrosoftProductandServicesDPA(WW)(English)(November_2026)(CR).docx
record_check: publisher's licensing page https://www.microsoft.com/licensing/docs/view/Microsoft-Products-and-Services-Data-Protection-Addendum-DPA fetched 2026-12-04 (200), which lists English downloads Feb2025, April2025, September2025, May2026 and November_2026; the November 2026 file opened; no DOI
facet: RC
supersedes: none
written: 2026-12-04
---

## Summary

Read: the role, data-subject, audit and logging clauses, plus the Additional Safeguards Addendum (partial-text: the security appendix and transfer clauses were skimmed by heading only). The DPA is the Microsoft document that fixes data-protection roles for its business products. It makes the customer the controller and Microsoft the processor of personal data, except where the customer is itself a processor or product-specific terms say otherwise, and makes the customer's agreement, documentation and configuration Microsoft's complete instructions. Microsoft is an independent controller only for its own "business operations". If a data subject asks Microsoft to exercise a GDPR right, Microsoft redirects her to the customer, and the customer answers. The data subjects named include the customer's "customers". Audits are of Microsoft's security, by auditors Microsoft selects, with reports given to the customer as Microsoft's confidential information. The one route a data subject has against Microsoft directly is the Additional Safeguards Addendum, limited to damage from Microsoft's disclosure of her data to a non-EU/EEA government. The DPA nowhere mentions AI, Copilot or agents (keyword search, 0 hits).

## Key facts it relies on

- Roles: "Customer and Microsoft agree that Customer is the controller of Personal Data and Microsoft is the processor of such data, except (a) when Customer acts as a processor of Personal Data, in which case Microsoft is a subprocessor; or (b) as stated otherwise in the Product-specific terms or this DPA." [quote] ("Processor and Controller Roles and Responsibilities")
- Instructions are the customer's configuration: "Customer’s use and configuration of features in the Products, are Customer’s complete documented instructions to Microsoft for the processing of Personal Data" [quote] (same section)
- Microsoft as independent controller only for "business operations incident to providing the Products and Services to Customer" [quote] (same section, second paragraph)
- Who the data subjects are: "The categories of data subjects are Customer’s representatives and end users, such as employees, contractors, collaborators, and customers" [quote] ("Data Subjects"); Appendix B adds "individuals attempting to communicate or transfer personal information to users of the services provided by Microsoft" [quote]
- Who answers her: "Microsoft will redirect the data subject to make its request directly to Customer. Customer will be responsible for responding to any such request including, where necessary, by using the functionality of the Products and Services." [quote] ("Data Subject Rights; Assistance with Requests")
- The record: "Event Logging. Microsoft logs, or enables Customer to log, access and use of information systems containing Customer Data or Professional Services Data, registering the access ID, time, authorization granted or denied, and relevant activity." [quote] (Appendix A, Security Measures)
- Audit: "Each audit will be performed by qualified, independent, third party security auditors at Microsoft’s selection and expense." [quote]; the audit report "will be Microsoft’s Confidential Information" [quote] ("Auditing Compliance")
- Direct right of the data subject, narrow: "Microsoft shall indemnify a data subject for any material or non-material damage to the data subject caused by Microsoft’s disclosure of personal data of the data subject that has been transferred in response to an order from a non-EU/EEA government body" [quote] (Appendix C, s. 2 "Indemnification of Data Subjects"); "The data subject bears the burden of proof" [quote] (Appendix C, s. 3 "Conditions of Indemnification"); "The data subject may only bring a claim under this Addendum on an individual basis, and not part of a class, collective, group or representative action." [quote] (Appendix C, s. 5 "Exercise of Rights")

## Critical notes

Interested source; corroborate. Microsoft's own contract terms. The same allocation appears in Google's (google2026cloud) and OpenAI's (openai2026data) addenda, which are also firm documents, not independent corroboration. No independent study of how this allocation works for Copilot deployments was found this run.

The DPA's allocation is the GDPR's default controller-processor split; it does not by itself deny the affected person a record, since the controller (the deployer) owes her GDPR access (see RL facet cards). What the DPA fixes is that the duty and the means to answer her sit with the deployer, and that Microsoft will not answer her. The exception "(b) as stated otherwise in the Product-specific terms" was not followed into the Product Terms this run; whether Copilot or agent products carry different roles is UNVERIFIED (microsoft2026product is the existing card on the Product Terms). The security appendix was read only for event logging; "enables Customer to log" places agent-level audit logging with the customer, consistent with microsoft2026audit ("if your organization enables auditing").

R-1 read (4 Dec 2026): pages_read said Appendix C ss. 1-4, but Key facts quote s. 5 "Exercise of Rights"; now ss. 1-5. Numbering confirmed from the Addendum's own cross-references ("Subject to Sections 3 and 4", "Indemnification under Section 2"). V-1: VERIFIED. All 23 quotations exact in document.xml (unzipped by R-1); whole-word counts for AI, generative, Copilot, agent(s), Bing: 0. The DRAFT_v6 phrases stand at L395-396, L398 and L654.

Bearing: supports F3, E7, E8 (controller, record and the answer to a data subject sit with the deployer; Microsoft redirects her); law (the allocation is the GDPR's, so the person's route is the statute, not the contract). Narrows nothing in DRAFT_v6; it gives the contractual basis that L396-399 ("kept for the deployer") and L650-656 ("in the deployer's favour") now lack, and it shows that Microsoft's terms, like the Services Agreement, give the third person a right only in one narrow case (government disclosure).
Draft lines: 396-399; 609-613; 650-656.
