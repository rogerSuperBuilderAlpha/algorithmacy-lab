---
citekey: sweeney2026credential
title: Credential Delegation Protocol for AI Agents in Multi-System Environments (draft-sweeney-wimse-credential-delegation-02)
authors: Sweeney, K.
year: 2026
doi: null
source_basis: partial-text
pages_read: pp. 1-10 (abstract, status, §1 problem statement and related work, §2 terminology), §10.8 (p. 33)
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12w/WE/sweeney2026credential/draft02.txt
sha256: bea0e59cb82b84264deba2930fddf604d48a073b486c682a4f390afb1ed41c70
verified: corrected
structure_sections: R5; method
type: report
venue: IETF Internet-Draft (individual submission, WIMSE), intended status Standards Track, 30 Oct 2026, expires 3 May 2027
source_url: https://www.ietf.org/archive/id/draft-sweeney-wimse-credential-delegation-02.txt
record_check: IETF archive copy read (header "Internet-Draft 30 October 2026", "Intended status: Standards Track", "Expires: 3 May 2027"); datatracker page https://datatracker.ietf.org/doc/draft-sweeney-wimse-credential-delegation/ named in the draft, not opened
facet: WE
supersedes: none
written: 2026-12-05
---

## Summary

Read: the front matter, introduction and terminology, and the long-term evidence section. An individual IETF
Internet-Draft, discussed on the WIMSE working group list, that profiles existing OAuth 2.0 extensions (token exchange,
DPoP, rich authorization requests, CIBA) so a human user can delegate "scoped, attenuated credentials" to AI agents
across services. It names seven gaps in existing standards, among them no enforced narrowing of authority along a
delegation chain, no asynchronous consent, and no delegation audit chain. Its parties are the Subject (the human user
who authorizes), the Agent, and the Delegation Server that holds credentials; the person an agent acts upon is not a
party. It positions itself against a WIMSE working-group document (AIMS) and other individual drafts, including one on
"verifiable human mandates".

## Key facts it relies on

- Status: "Internet-Drafts are draft documents valid for a maximum of six months and may be updated, replaced, or obsoleted by other documents at any time." and "It is inappropriate to use Internet-Drafts as reference material or to cite them other than as" work in progress (Status of This Memo, p. 2) [quote for the quoted words]
- Aim: to enable "human users to delegate scoped, attenuated credentials to AI agents operating across heterogeneous service providers" (Abstract, p. 1) [quote]
- It "does not define new token formats, new OAuth grant types, or modifications to existing authorization server behavior" (Abstract, p. 1) [quote]
- Gap 2: "When Agent A sub-delegates to Agent B, existing standards do not enforce that authority can only narrow." (§1.1, p. 4) [quote]
- Gap 7: "No standard defines an immutable, portable audit trail for" a record of which agent used which user's credential for which operation, when and through which delegation chain (§1.1, p. 5) [quote for the quoted words; rest paraphrase]
- Landscape: "The OAuth Working Group was rechartered in June 2026 with agents acting on behalf of users explicitly in scope." (§1.2, p. 5) [quote]
- Mandates: it cites a problem statement "on verifiable human mandates: intent authorized at one time, executed autonomously later" (§1.2.4, p. 8) [quote]
- Terminology: "Subject: The human user who authorizes credential delegation." (§2, p. 10) [quote]
- Evidence: signed consent and audit records may be "retained as dispute evidence" and should be anchored to stay trustworthy (§10.8, p. 33) [paraphrase]

## Critical notes

Corrected by W-1 (5 Dec 2026): §10.8 locator `p. 32` → `p. 33` in pages_read and in Key facts (draft02.txt: §10.8 begins after the "[Page 32]" footer and ends before "[Page 33]"; the table of contents also gives 33).

A standards draft by one author, not adopted by the working group and not peer-reviewed; by its own terms it may be
cited only as "work in progress". The lead (24) asked for "an IETF draft on delegation of credentials (WIMSE)": this
draft exists and matches; it is an individual submission, not a WIMSE working-group document, a correction to any
reading of it as a WIMSE output. The working-group document it names (AIMS, draft-ietf-wimse-aims) and
draft-yossif-agent-mandate-problem were not opened. For R5, the draft supplies working terms (attenuation, consent
records, audit chain, revocation) for a declared mandate the person can set and withdraw; it binds the agent's authority
to the principal's grant but says nothing about who bears the consequences of an act outside it, or about a third party
acted upon. That is the half of R5 (the one-way rule binding the deployer) for which law, not this protocol, would have
to supply the rule.
Bearing: supports (R5: a declared, narrowing, revocable mandate is technically specifiable); narrows (no allocation of
liability and no place for the affected person). Tags R5, method.
Draft lines: DRAFT_v10 L757-760 (R5 slot).
