---
citekey: south2025authenticated
title: Authenticated Delegation and Authorized AI Agents
authors: South, Tobin; Marro, Samuele; Hardjono, Thomas; Mahari, Robert; Whitney, Cedric Deslandes; Greenwood, Dazza; Chan, Alan; Pentland, Alex
year: 2025
doi: null
source_basis: partial-text
pages_read: pp. 1-2 (Abstract, s. 1); p. 7 (s. 3.5 VCs, delegation token); pp. 9-10 (s. 4.4); p. 11 (s. 5.1); p. 12 (s. 5.4-5.5); pp. 21-22 (Appendix C, use cases). Keyword search of the whole text for audit, receipt, log, third part, affected, liab, accountab. PDF page numbers
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RC/south2025authenticated/paper.pdf
sha256: 182c26975546830e23072e075e0eb7c9861da6d4124b2c76b4ff65b7117c1e6e
verified: corrected
structure_sections: novelty; correction; counter
type: preprint (arXiv 2501.09674v1, cs.CY)
venue: arXiv, 16 Jan 2025, v1; no journal reference in the arXiv record
source_url: https://arxiv.org/pdf/2501.09674
record_check: arXiv API export.arxiv.org/api/query?id_list=2501.09674 fetched 2026-12-04: title, eight authors, published 2025-01-16, no journal_ref; arXiv DOI not resolved, so null
facet: RC
supersedes: none
written: 2026-12-04
---

## Summary

Read: abstract, introduction, the delegation-token and VC sections, the hybrid-implementation section, discussion of OIDC privacy risks and legal grounding, and the use-case appendix (partial-text, about 9 of 23 pp.). An unreviewed preprint by MIT and other authors proposing "authenticated, authorized, and auditable delegation" to AI agents: a user signs a delegation token (OAuth 2.0 / OpenID Connect extension, or a VC alternative) naming the agent and its scope; services verify it before acting; actions are logged against the agent's identity. A human reviews the machine-readable scope translated from natural language. Between agents, the receiving agent can "provide an auditable receipt of the actions taken and the resources accessed". The design's parties are the delegating user, the agent and the service provider; the user is the principal, and the person on the other side of a firm's agent (a customer the firm's agent acts on) is not a party it addresses. It cites the Air Canada chatbot case for firm liability for its agents.

## Key facts it relies on

- "We introduce a novel framework for authenticated, authorized, and auditable delegation of authority to AI agents, where human users can securely delegate and restrict the permissions and scope of agents while maintaining clear chains of accountability." [quote] (p. 1, Abstract)
- Auditability defined: "auditability allows all parties to inspect and verify that claims, credentials, and attributes remain unaltered" [quote] (p. 1, s. 1)
- The delegation token "should specify validity conditions, such as expiration time or revocation endpoints, and be digitally signed by the user to prevent forgeries and ensure that the user knowingly granted the AI agent the listed privileges." [quote] (p. 7, "Delegation Token" bullet)
- The token "may carry supplemental metadata—for example, logging or audit URLs—allowing service providers to record interactions, monitor delegated actions, and respond appropriately to anomalies." [quote] (p. 7)
- Receipt between agents: Bob can "provide an auditable receipt of the actions taken and the resources accessed." [quote] (p. 10, s. 4.4)
- Logs: "Logs tied to the agent’s unique identity record all transactions and actions, enabling post-interaction review and traceability." [quote] (p. 21, Appendix C.1)
- Privacy risk of central logs: OIDC providers "gain the ability to track and correlate individual AI agent interactions across various services" [quote] (p. 11, s. 5.1)
- Liability: "This case underscores that companies may be liable for the actions of their AI agents, a view also held by many scholars [3]." [quote] (p. 12, s. 5.5 "Legal grounding for authenticated delegation")

## Critical notes

Unreviewed preprint (v1 only, per the arXiv record). Not an interested firm source, though it proposes a design. It is the nearest prior technical proposal found this run for signed authority plus an action record for agents, and it uses the word "receipt" for an agent's account of actions taken.

Who gets the receipt and the log matters. In the paper's design the receipt passes between agents (p. 10) and the logs serve "service providers" and the delegating user (pp. 7, 21); the third person a deployer's agent acts on is not a recipient. So it narrows the novelty of DRAFT_v6's receipt duty as a technique, and leaves the paper's distinct step (the receipt owed to the affected person, not the principal) without a precedent in this source.

R-1 read (4 Dec 2026), not raised by V-1: the liability quotation is in s. 5.5, which begins on p. 12 below s. 5.4 ("How this interacts with robots.txt"); locator corrected. All 13 quotations exact (pp. 1, 7, 10 s. 4.4.1, 11 s. 5.1, 12, 21 C.1); MIT affiliation on p. 1. "pointed the other way" is DRAFT_v6 L862.

Bearing: novelty (prior proposal of signed delegation, scope and auditable receipts for agents, 2025); correction (verification moved onto signed artifacts); counter in part (L862 "pointed the other way" is too narrow: here the delegating user, not only the counterparty, signs and is protected). 
Draft lines: 862-870; 875-881.
