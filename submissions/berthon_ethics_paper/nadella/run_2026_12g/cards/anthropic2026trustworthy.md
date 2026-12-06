---
citekey: anthropic2026trustworthy
title: Trustworthy agents in practice
authors: Anthropic
year: 2026
doi: null
source_basis: full-text
pages_read: whole post (intro, "How agents work", "Our principles in practice" with its three subsections, "What the broader ecosystem can do"); file lines 49-113 of page.txt
local_path: ~/iit-playground/berthon_ethics_local/run_2026_12g/GV/anthropic2026trustworthy/page.html
sha256: b3277fba14d548eeaeb8dbe02ffc33b5d2fad216cb7023af6587ea4cdd19c01b
verified: corrected
structure_sections: voice; F3; E7; E11; correction; counter
type: firm research post
venue: anthropic.com/research, published 9 Apr 2026, team "Frontier Red Team"
source_url: https://www.anthropic.com/research/trustworthy-agents
record_check: publisher's own page, fetched 2026-12-03 (200); page reads "Published Apr 9, 2026" and "Team Frontier Red Team"; no DOI
facet: GV
supersedes: none
written: 2026-12-03
---

## Summary

Read in full. Anthropic's post follows its August 2025 framework (carded as anthropic2025safeagents) and says how its five principles show up in products: three are walked through (human control, alignment with user expectations, security) and the other two, transparency and privacy, are said to "run through each" (line 75). It defines an agent as a model that directs its own process and tool use, and splits an agent into four components (model, harness, tools, environment), each a source of capability and a point of oversight. On human control it describes per-action permissions in Claude.ai and Claude Desktop, says that users tune out repeated prompts on long tasks, and presents Plan Mode in Claude Code as the remedy: the user approves a whole plan rather than each step. It reports that the model checks in more often on complex tasks, and says prompt-injection defences are not a guarantee, so customers should choose tools, permissions and environments with care. It asks standards bodies (NIST named) for shared benchmarks, asks firms to share evidence, and describes donating MCP to a Linux Foundation body. Besides industry, standards bodies, governments and policymakers (lines 103-113), every party the post addresses is a user, customer, developer or enterprise. A person on whom an agent acts, who is not its user, appears only as the object of an example ("before sending someone an invitation", line 79), with no role or channel.

## Key facts it relies on

- Four components: "An agent is built from four components, and each one is both a source of capability and a potential point of oversight" [quote] (section "How agents work", line 61); model, harness, tools, environment (lines 63-69). [paraphrase]
- "But agents’ behavior depends on all four layers working together." [quote] (section "How agents work", line 71)
- Control rests on the user's settings: "The most direct way that users stay in control of Claude is by deciding what Claude can and can't do." [quote] (section "Designing for human control", line 79)
- Prompts lose force on long tasks: "repeated prompts can become a source of friction, and users sometimes tune them out." [quote] (line 81)
- Plan Mode: "This shifts the user’s level of oversight from the individual step to the overall strategy" [quote] (line 81)
- On complex tasks users interrupt only slightly more than on simple ones, while the model's own rate of checking in "roughly doubles" [quote] (section "Helping agents understand their goals", line 91). No number or method given in the post.
- Burden on the customer: "we encourage our customers to think carefully about which tools and data they provide to an agent, which permissions they grant, and which environments they let the agents operate in." [quote] (section "Defending against attacks", line 99)
- "Companies do test their own systems, but each uses its own methods and none are independently verified." [quote] (section "What the broader ecosystem can do", line 105)
- The post points to the firm's submission to NIST's CAISI on agentic security for technical detail (line 111) [paraphrase]; that filing is carded as anthropic2026response.

## Critical notes

Anthropic-authored; corroborate. The "roughly doubles" finding (line 91) is the firm's own research, not given with numbers here; the NIST filing (anthropic2026response, p. 10) gives 16.4% on the most complex tasks, also Anthropic-authored: no independent corroboration found. Line 105 concedes that companies' own test methods differ and "none are independently verified"; this concerns the firms' own methods, since the firm's NIST letter (anthropic2026response, p. 17) reports CAISI pre-deployment evaluations of several Claude releases. The post is written for users and enterprise customers; it is a product account, not a policy commitment.

GEMINI checks (detail in facets/GV.md §5): "all four layers working together" holds (line 71, as "agents’ behavior depends on all four layers working together"). Gemini's "93% of permission prompts approved without reading" is not in this post (searched whole text for "93", "%", "approved"). The figure has an Anthropic primary in the library, anthropic2026how (dxd_foundation): "Claude Code users approve 93% of permission prompts" (opening of "How we built Claude Code auto mode", 25 Mar 2026); "without reading" is not in it.

Bearing: supports F3 and E7 (oversight is designed for the user and the deploying customer; the post names no channel for a person the agent acts upon). Supports E11 in its own admission: per-action prompts are tuned out on long tasks (line 81), the firm's own description of a notice the person stops answering. Correction: Plan Mode moves the check to a point the user can read (line 81), a design change that moves work onto the artifact, for the user only. Counter: the post asks for independent benchmarks and evidence sharing (lines 105-107), which would give outsiders a record of how agents perform.

Gives the person on the receiving end: tool no (the post addresses users and customers, not the person acted on); competence no; control no for the person acted on (control is the user's: permissions, line 79; Plan Mode, line 81); record no (none described for that person; shared benchmarks and evidence are proposed for policymakers, lines 105-107); recourse no (nothing stated).

Corrected by the read (R-1), 3 Dec 2026: (1) V-1's optional wording applied: the post walks through three of the five principles and says the other two run through each (line 75). (2) "Every party the post addresses" omitted the industry, standards bodies, governments and policymakers it addresses in "What the broader ecosystem can do" (lines 103-113); and the person acted on does appear, once, as the recipient in an example (line 79), so "does not appear" is now "appears only as the object of an example, with no role or channel". (3) The notes read line 105 as conceding that no tests, "the firm's included", are independently verified. The line is about each company's own methods; the firm's NIST letter (p. 17) reports government pre-deployment testing of Claude releases. Narrowed. (4) The 93% figure: pointer added to its Anthropic primary (anthropic2026how), wording checked in the saved page. Line locators all match page.txt (lines 49-113), and every quotation is exact in the hashed page.html.
