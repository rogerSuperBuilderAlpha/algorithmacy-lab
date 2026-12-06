---
citekey: microsoft2026data
title: Data, Privacy, and Security for Microsoft Copilot
authors: Microsoft
year: 2026
doi: null
source_basis: full-text
pages_read: whole page: intro and "Important" box; "How does Microsoft Copilot use your proprietary organizational data?"; "Data stored about user interactions"; "Deleting the history of user interactions"; EU Data Boundary; data residency; "Extensibility of Microsoft Copilot"; "How does Microsoft Copilot protect organizational data?"; regulatory compliance; privacy controls for connected experiences; "About the content that Microsoft Copilot creates"; harmful content; protected material; prompt injections; foundation model changes; responsible AI. Locators name the section heading
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GV/microsoft2026data/page.html
sha256: aa45b368f2594399b3d54dc8c1eb8661684aabb5ce5bb650b828c2a8a483eed5
verified: corrected
structure_sections: F3; E7; E8; E10; correction
type: technical documentation
venue: Microsoft Learn (Microsoft 365 Copilot documentation), ms.date 2026-07-09, page metadata updated_at 2026-11-04
source_url: https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy
record_check: publisher's own page, fetched 2026-12-03 (200); title "Data, Privacy, and Security for Microsoft Copilot"; meta ms.date 2026-07-09T00:00:00Z; updated_at 2026-11-04T21:31:00Z; the URL still carries "microsoft-365-copilot-privacy" (the product is now named Microsoft Copilot on the page); no DOI
facet: GV
supersedes: none
written: 2026-12-03
---

## Summary

Read in full. Microsoft's documentation for organisations that license Microsoft Copilot in Microsoft 365. It says prompts, responses and Graph data are not used to train foundation models; that Copilot shows a user only data that user may already access; that each interaction (prompt, response, citations) is stored as the user's Copilot activity history, which admins can search and set retention for, and which users can delete from their own account portal. Agents extend Copilot: admins see each agent's permissions, terms and privacy statement and choose which agents the organisation allows, and a user can reach only agents the admin allows and the user has installed or been assigned. The page adds that certain Copilot scenarios provide filters against "workplace harms" (inferences about an employee from workplace communication), a copyright commitment that defends commercial customers who use the built-in guardrails, and a note that outputs are not guaranteed factual. The parties are the organisation, its admins and its users; a person outside the organisation whom Copilot's output or an agent affects is not addressed.

## Key facts it relies on

- No training on organisational data: "Prompts, responses, and data accessed through Microsoft Graph aren't used to train foundation LLMs, including those used by Microsoft Copilot." [quote] ("Important" box)
- The stored record: "The stored data includes the user's prompt and Copilot's response, including citations to any information used to ground Copilot's response." [quote]; the page calls the record of these interactions the user's Copilot activity history [paraphrase] ("Data stored about user interactions with Microsoft Copilot")
- Admins hold the record's tools: "To view and manage this stored data, admins can use Content search or Microsoft Purview." [quote] (same section)
- The user may delete: "Your users can delete their Copilot activity history, which includes their prompts and the responses Copilot returns, by going to the My Account portal." [quote] ("Deleting the history of user interactions with Microsoft Copilot")
- "Admins have full control to select which agents are allowed in their organization." [quote] ("Extensibility of Microsoft Copilot")
- "A user can only access the agents that their admin allows and that the user installed or is assigned." [quote] (same section)
- Agents query on the user's behalf from "the user's prompt, Copilot activity history, and data the user has access to in Microsoft 365." [quote] (same section)
- Workplace-harms filter: inferences, judgments or evaluations about "an employee's performance, attitude, internal or emotional state, or personal characteristics" [quote]; "We restrict the use of generative AI or models from being used for these purposes." [quote] ("How does Copilot block harmful content?")
- Accuracy: "The responses that generative AI produces aren't guaranteed to be 100% factual." [quote] ("About the content that Microsoft Copilot creates")
- Copyright defence for the commercial customer, "as long as the customer used the guardrails and content filters we have built into our products" [quote] (same section)

## Critical notes

Interested source; corroborate. Microsoft describing its own product's terms. The no-training commitment is repeated in Microsoft's own Product Terms (microsoft2026product, "Use of Content for Training"), which is the same firm, not independent: no independent corroboration found. Documentation, not a contract: the binding text is the Product Terms and the DPA. The page states its subject as "your proprietary organizational data"; nothing on it covers consumer Copilot (carded as microsoft2026copilot).

GEMINI check: "Admins have full control to select which agents are allowed in their organization." holds verbatim ("Extensibility of Microsoft Copilot"). Gemini's framing that the page places agent governance "exclusively" with administrators goes beyond the text: the same paragraph says Copilot "only uses agents that are turned on by the user", and users may delete their own history.

Bearing: supports F3 and E7 (the medium and the interaction record are held by the organisation's admins: Content search, Purview, retention policies, agent allow-lists). Supports E10 by structure: the protections described belong to licensed organisations and their users. Narrows E8: the user can delete their own record ("Deleting the history ..."). Correction: in certain Copilot scenarios, filters restrict use of the model for inferences, judgments or evaluations about an employee from workplace communication ("How does Copilot block harmful content?"), a protection built into the artifact for a person acted on.

Gives the person on the receiving end: tool partial (an employee user receives Copilot and only admin-allowed agents, "Extensibility"); competence no (none named beyond a prompt to review outputs, "Committed to responsible AI"); control partial (the user may turn agents on and delete history; admins hold full control of agents and retention); record partial (an activity history exists and the user may delete it, but the page gives admins, not users, the tools to view and manage it); recourse partial (copyright defence for the commercial customer only; nothing for the employee or a third party).

Corrected by the read (R-1), 3 Dec 2026: V-1's OVERSTATED confirmed and its wording applied. The page says "certain Microsoft Copilot scenarios provide other mitigations, such as filters to help prevent workplace harms" and "We restrict the use of generative AI or models from being used for these purposes" ("How does Copilot block harmful content?"): a restriction in certain scenarios, not a ban. The bearing now uses V-1's wording, and the Summary carries "certain Copilot scenarios". All quotations exact in the hashed page; nothing else changed.
