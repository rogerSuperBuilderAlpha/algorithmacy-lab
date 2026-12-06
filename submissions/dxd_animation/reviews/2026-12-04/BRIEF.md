# Review panel brief, 2026-12-04

You are one reviewer on a panel reviewing two versions of one argument by Roger B. Hunt III (doctoral
candidate, Bentley University):

- `COURSE_v2.md`, the final scholarly paper for PHD1750-3 / HF700-1 (Foundations in Human Factors), due 15 Dec 2026.
- `PAPER_v2.md`, the same argument as a theoretical article for *Theoretical Issues in Ergonomics Science* (TIES).

Both files are in `/Users/ludwitt/iit-playground/wt-dxd-model/submissions/dxd_animation/`. **Read both in full**
before writing anything. Also read `SKELETON_v2.md` (the evidence map: which source carries which claim) and
`CHANGES_v2.md` (every change from v1, with reasons). Do not review from summaries.

## Your job

Find **gaps in reasoning and gaps in research**: claims that do not follow, claims the cited evidence does not
carry, missing rival accounts, missing literatures, untested assumptions, weak constructs, design flaws in the
proposed study, and novelty claims that a search could falsify. Prose is secondary. The author wants to know
what a committee or a TIES referee would attack, and what is missing.

Write a COMPLETE, extensive, section-by-section review from your lens. Do not cap findings, and do not
compress it to bullets. Write it to `reviews/2026-12-04/<your-file>.md` (the name is given in your prompt), and
return the full text as your final message.

Use this structure:
1. Verdict line: accept / minor / major / reject, and the single most important fix.
2. Step 0: the register (below) and the bar you hold it to.
3. Part 1, theoretical rigor and argument structure, section by section, covering both versions. Say where they differ.
4. Part 2, research gaps: missing literatures and sources. For each, say what it would change in the argument.
5. Part 3, the prose (brief, and only where prose hides a reasoning problem), with exact replacement text.
6. Findings ranked most-damaging first, each with file, section and quoted text.
7. Closing: the biggest genuine strength, and the one thing only the author can supply.

## Register (Step 0)

- **COURSE_v2:** an APA 7 student paper in the course's required six sections, in a conceptual-synthesis /
  dissertation-framework register. The author writes "I" for his own acts. American spelling.
- **PAPER_v2:** a TIES theoretical article with a "Relevance to HF/E theory" statement and propositions.
- **House bar:** plain, claim-first prose (sciwrite passes: clutter, voice, architecture, terminology,
  numbers and citations). Make the piece better at being itself; do not convert it into generic journal prose.
  A rewrite more nominalized or more agentless than the original is worse.

**Off-limits for prose criticism** (but not for fact or logic criticism):
- Unmarked text is Roger's own (the introduction's raincoat case, "Three baseline conditions", the DXD definition). Do not
  propose rewording it. If it is wrong, say what is wrong and give the correct value and its source.
- Quotations from sources and from Roger's proposal.
- Edits marked `~~old~~ **[C: new]**`.

Text between `[DRAFTED]` and `[/DRAFTED]` is Claude's draft and may be criticised freely. `[NEEDS: …]` marks
sentences only the author can write, so do not fill them; say whether the gap they leave is load-bearing.

## Course requirements (COURSE_v2 only)

Integrate perception, action, cognition and human factors. Engage critically with theory. Build a coherent line
of reasoning. Connect to a problem. Situate the paper in the author's doctoral interests.

- **Required sections, in order:** Introduction; Relevant Theoretical Foundations; Analysis and Synthesis;
  Implications; Connection to Research Agenda; Conclusion.
- **Format:** APA; 10–15 pages of body text, excluding title page, references, tables, figures and appendices; headings;
  doctoral-level scholarly sources.
- **Acceptable types:** conceptual synthesis, dissertation framework paper, research agenda paper, proposal of a
  future empirical study.
- **Grading weights:** integration and synthesis 30%; analysis and critical thinking 25%; literature 20%;
  relevance and contribution 15%; organization, writing and APA 10%.

## TIES requirements (PAPER_v2 only; `venue/TIES.md`)

- At most 10,000 words, including references, tables and captions.
- A "Relevance to human factors / ergonomics theory" statement after the abstract.
- Double-anonymous review.
- British spelling at copyedit.

## Evidence base and guards (non-negotiable)

- The library of source notes ("cards") is `library/cards/<key>.md`; each has verbatim loci with page locators,
  a verifier's section and a lead's "Hand-check" section saying what the card may and may not be cited for.
  `library/INDEX.md` lists all 238. Source text layers (PDF text) are in
  `~/iit-playground/dxd_animation_local/pdfs/<key>/` (`<key>.txt`; `<key>.ro.txt` is reading order).
- **Nothing from model memory.** Any claim about what a source says must come from its card or its text layer,
  read in this task, with a locator. If you think a source is misused, check the card or text and quote it.
- **Missing literature:** you may name works you believe exist, but label each as *verified* only if you found
  a database record in this task (Consensus search tool, Scholar Gateway, web search, or Crossref via
  `curl https://api.crossref.org/works?query.bibliographic=...&rows=3`). Otherwise label it *unverified — check*.
  Never invent a citation, page or number.
- Label your own inferences "(my reading)".
- Edit nothing except your own review file. Do not commit. Do not contact anyone.

## Known open items (do not re-report as discoveries; do say if they are worse than the author thinks)

- `[NEEDS]` items: the thesis sentence; confirmation of the argument in §3.1/§3.3; DXD's place among the three
  dissertation papers.
- Owed sources: Rayner et al. 1998; Saenger 1997 (not held); Lachman 1997 (must be read before the novelty
  sentence stands).
- Stark & Vanden Broeck 2024 and Burrell 2016 are uncarded.
- `auditing-citations` has not been run.
