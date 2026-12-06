---
citekey: microsoft2026request
title: Request information from human review in agent flows - Microsoft Copilot Studio
authors: Microsoft
year: 2026
doi: null
source_basis: full-text
pages_read: whole page: intro; "What is the request information action?"; "Common use cases"; "Add request information in your agent flow" with its "Important" box; "Run and test request information" with its "Note"; "More on inputs"; "Known issues". Locators name the section heading
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12r/RC/microsoft2026request/page.html
sha256: dbafba2c5148b0af40a5bc7119767dfabc4ac613c100b5aeb1403c0066cd04bf
verified: corrected
structure_sections: F3; E7; E9; E3
type: technical documentation
venue: Microsoft Learn (Microsoft Copilot Studio documentation); meta ms.date 2026-06-18, meta updated_at 2026-10-15T19:04; page footer "Last updated on 2026-06-30"
source_url: https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-request-for-information
record_check: publisher's own page, fetched 2026-12-04 (200); og:title "Request information from human review in agent flows - Microsoft Copilot Studio"; no DOI
facet: RC
supersedes: none
written: 2026-12-04
---

## Summary

Read in full. Microsoft's documentation for the "request information" (RFI) action in Copilot Studio agent flows, filed under "Human review". A maker inserts the action into a flow; at run time the flow pauses, e-mails named reviewers through Outlook, takes the first reviewer's answers to a set of typed inputs, and resumes, passing the answers to later steps (the worked example feeds them into an AI approval action). The reviewers are named by e-mail address by the maker. The page's use cases are all staff of the deploying organization (field adjusters, compliance officers, QA teams, legal counsel, security analysts). It states that requests cannot be sent outside the tenant, and in a later note that requests could go to users outside the environment in which the flow was built; the page does not define either term or reconcile the two (Microsoft's environments overview does: an environment sits under a tenant; see Critical notes). This is an information-gathering step, not an approve/deny gate on a tool call (that feature is microsoft2026enabling; staged approvals are microsoft2025multistage).

## Key facts it relies on

- Purpose: "The request information (RFI) action in agent flows provides a streamlined way to incorporate human oversight into automated processes." [quote] (intro)
- The action lets the maker "Collect input from designated human reviewers before proceeding with subsequent steps." [quote] ("What is the request information action?")
- Reviewers named by the maker: "Assigned to: The email addresses of individuals who receive the request." [quote]; only the first answer counts: "The response from the first person to respond is used in the flow. Subsequent responses aren't processed." [quote] ("Add request information in your agent flow", field list and "Important" box)
- Channel: "All requests are currently sent via Outlook only. More platforms might be added in the future." [quote] (same "Important" box)
- Tenant limit, first statement: "Requests can't be sent to users outside of your tenant." [quote] (same "Important" box)
- Environment, second statement: "Since requests are sent via Outlook, requests could be sent to users who are outside of the environment in which the agent flow was built." [quote] ("Run and test request information in your agent flow", "Note")
- Use cases name only the deployer's own staff, e.g. "the RFI action can request specific information from field adjusters" and "request more verification documents from compliance officers" [quote] ("Common use cases for request information")
- Downstream: "we use the parameters from the request for information action in a subsequent AI approval action" [quote] ("Use parameters from request information in other actions")

## Critical notes

Interested source; corroborate. Microsoft documenting its own product; no independent corroboration found of how the tenant limit works in practice. Documentation, not a contract.

The two statements agree: Microsoft's "Power Platform environments overview" (Learn, ms.date 2026-10-08, fetched by V-1, saved in `verify_V-1/microsoft_env/`, sha256 a1b1fb8f…, read by R-1) says "Each environment is created under a Microsoft Entra tenant, and its resources can only be accessed by users within that tenant", so a reviewer may be outside the flow's environment but not outside the tenant (the overview names "chatbots, and flows", not Copilot Studio agent flows by name). The human reviewer is a person inside the deployer's tenant, named by the maker; the page offers no route for a person outside the organization (a customer the agent acts on) to be the reviewer. The page dates conflict (meta updated_at 2026-10-15 vs footer "Last updated on 2026-06-30"); both are recorded above.

Limits: RFI collects information; it is not the tool-call approval gate that DRAFT_v6 L270-271 describes (microsoft2026enabling). It bears on L270-272 by analogy (a second human-in-the-loop feature in the same product, bounded the same way), not as the cited source.

R-1 read (4 Dec 2026): applied V-1's FIX; R-1 re-hashed and read the environments overview V-1 saved and confirmed both quoted sentences in it. The card's "On either reading" was not safe while the terms were undefined; it is replaced by the overview's definition. All 24 quotations exact under the section headings given; the L272 sentence stands at DRAFT_v6 L271-272.

Bearing: supports F3, E7 (the human-review step stays inside the deployer's tenant), narrows nothing; supports the claim at L272 that "The customer has no route past the agent and no say over who may halt it" for this feature, with the tenant sentence as the stronger of the two quotations. E3 and E9 by structure: oversight is accommodated within the deploying organization's own staff.
Draft lines: 268-273; 650-656.
