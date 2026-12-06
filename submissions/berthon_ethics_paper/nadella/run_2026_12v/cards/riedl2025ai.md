---
citekey: riedl2025ai
title: AI Agents and the Law
authors: Riedl, Mark O.; Desai, Deven R.
year: 2025
doi: 10.1609/aies.v8i3.36705
source_basis: partial-text
pages_read: pp. 2189-2193 (abstract, introduction, legal treatment of authority, AI agents and value alignment, the loyalty section, opening of third parties and trust); pp. 2194-2198 not read
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12v/RG/riedl2025ai/paper.pdf
sha256: 4b3840c3be6410e6f95e26bfe3a028c51b4f0fc1e2e47d3d289f3ad6e771c37a
verified: corrected
structure_sections: R5; F6; law
type: conference paper (peer-reviewed proceedings)
venue: Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society (AIES 2025) 8(3), 2189-2198
source_url: https://ojs.aaai.org/index.php/AIES/article/download/36705/38843
record_check: openalex https://api.openalex.org/works/doi:10.1609/aies.v8i3.36705 (title, authors Riedl and Desai, AIES 8(3) 2189-2198, 2025); PDF header "Proceedings of the Eighth AAAI/ACM Conference on AI, Ethics, and Society (AIES 2025)"
facet: RG
supersedes: none
written: 2026-12-05
---

## Summary

Read: pp. 2189-2193 (partial-text). The paper compares the computer-science notion of an agent with the US law of agency. Actual authority corresponds to the principal's specification; implied authority, what the agent "reasonably understands" it may do, is the law's answer to under-specification, which AI calls an incomplete objective. A human agent who acts beyond actual and implied authority becomes liable for the excess; a software agent cannot be. The paper names an "agentic loyalty problem": an AI agent may serve the company or platform that deploys it rather than the user, for instance by following a system prompt that favours certain sellers, which a human agent's duty of loyalty would forbid. It also names a disclosure problem toward third parties. It proposes that value alignment for e-commerce agents incorporate loyalty and disclosure.

## Key facts it relies on

- Implied authority is the authority to act as the agent "reasonably understands" is needed for the task [quote] (p. 2191); the law addresses under-specification "via rules about what is reasonably implied authority and potential penalties for misbehavior." [quote] (p. 2190)
- "When an agent acts beyond their authority, actual and implied, the agent becomes liable for the acts beyond their authority." [quote] (p. 2191, the $100/$150 example)
- "Actual authority is an agent's authority to act based on what the principal indicates is the action to be taken by the agent. In that sense, actual authority is analogous to specification in computer science." [quote] (p. 2191)
- "This problem poses that an AI agent could be loyal to the company or platform that deploys the agent instead of to the user's goals." [quote] (p. 2190)
- The deployer is "in a position to influence the agent to the deployer's benefit over the user's benefit." [quote] (p. 2190)
- Under OpenAI's Model Specification "chain of command", models obey the deploying platform's instructions first and user instructions after; a seller-preference system prompt would leave a shopping agent "working for the the deploying entity, and not entirely for the user" [quote; "the the" as in source] (p. 2193)

## Critical notes

Peer-reviewed conference paper (AIES), not a journal article; US agency law (Restatement), read through the authors. Busch 2025 (lead, German Law Journal) cites a related Desai and Riedl SSRN paper (Busch n. 5) among work that analyses AI agents "through the lens of agency law", but says his article "chooses a different perspective" (EU consumer law; busch2025consumer_refs/paper.txt, introduction), so it does not carry the agency framing; a further journal article on attribution to principals, Gervais and Nay 2026 (*Laws*), was reachable only as an abstract (see gervais2026phantom). Riedl is at Georgia Tech's College of Computing and Desai at its Scheller College of Business (p. 2189); neither is an interested firm. The OpenAI Model Specification is described by the authors, not read here.

For R5 and F6: the paper places the person's decision where the draft places it, in the specification she gives (actual authority), and says that in a non-trivially complex environment "it may be impossible to provide a precise definition of an objective" (p. 2191), so the agent may act partly on implied authority she did not state. That narrows "teach at the moment of delegation": skill at that moment may not close the gap, and the law handles the gap through liability and loyalty rules, not through the principal's competence. It supports F6 directly: the deployer can instruct the agent against the user through the system prompt. It also shows the limit of the agency analogy the held v8 text relies on: the liability that disciplines a human agent who exceeds authority has no software counterpart (p. 2190), so someone else must carry it; that the someone is the deployer is the drafter's inference, not the paper's statement in the pages read.

Bearing: supports F6 (deployer influence over the agent against the user); narrows R5 (a complete specification at delegation may be impossible; law fills the gap by authority, loyalty and liability rules); law (actual and implied authority; liability for acts beyond authority).
Draft lines: 737-739 (R5 slot); 782-791 (declared envelope; "an action outside the declared envelope does not bind her"); 452-466 (F6).

Read by R-2 (5 Dec 2026): paper.pdf re-hashed (match); pp. 2189-2193 extracted and read; all 7 source quotations exact. R-2 found: (1) Busch 2025 does not carry the agency-law framing; it cites Desai and Riedl at n. 5 among work using "the lens of agency law" and then says "This Article chooses a different perspective" (busch2025consumer_refs/paper.txt, introduction); corrected. (2) "Riedl is a computer scientist and Desai a law scholar" is not on the page; p. 2189 gives Georgia Tech's College of Computing and Scheller College of Business; corrected. (3) "a specification can never be complete" overstated p. 2191 ("it may be impossible to provide a precise definition of an objective" in a non-trivially complex environment); the R5 paragraph and Bearing now use "may". (4) That the deployer must carry the liability is labelled the drafter's inference. Bearing direction unchanged.
