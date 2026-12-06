---
key: tack2026llms
apa: "Tack, J., Laban, P., & Neville, J. (2026). *LLMs get lost in evolving user intent* (arXiv:2607.20734v1). arXiv. https://doi.org/10.48550/arXiv.2607.20734"
authors: "Tack, Jihoon; Laban, Philippe; Neville, Jennifer"
year: 2026
title: "LLMs Get Lost in Evolving User Intent"
venue: "arXiv (cs.LG)"
volume: ""
issue: ""
pages: ""
doi: "10.48550/arXiv.2607.20734"
url: "https://arxiv.org/abs/2607.20734"
type: preprint
facets: [F14]
claims: [c1, m2]
role: support
load: exists
read_depth: full_text
object_read: "version: arXiv:2607.20734v1 [cs.LG], stamped 22 Jul 2026, 20 PDF pages with printed page numbers 1–20 (main text pp. 1–9, references pp. 9–11, appendices A–F pp. 11–20); place: ~/iit-playground/dxd_animation_local/pdfs/tack2026llms/ (PDF + layout .txt + csl.json + sha256.txt), fetched from https://arxiv.org/pdf/2607.20734; date: 2026-12-02; sha256: c92672cf834d6c156ca5976833a20c5786af4a401d1c2f52bda6da4c5dd2d9fe"
verified: corrected
verified_against: "arXiv:2607.20734v1 PDF (sha256 c92672cf…, recomputed) via a reading-order text layer made this session and the layout .txt for Tables 1–6; csl.json (DataCite); 2026-12-02, S6 verifier V-W1"
prior_cards: []
status: candidate
added: 2026-12-02
run: dxda-lib-2026-12
---

## What it argues

Jihoon Tack, Philippe Laban and Jennifer Neville (Microsoft Research) ask how well language-model agents follow a user whose intent changes during a conversation. They start from a claim about users: people "rarely specify their intent upfront, instead disclosing, revising, and reshaping it as the conversation unfolds" (locus 1). The claim is asserted with citations (locus 2; "task pivoting (Baumann et al., 2026)", §3, p. 3). The paper measures no users. It is a benchmark study, and its appendix says the artifacts are not used for "human-subject data collection" (locus 14).

The method turns single-turn benchmark problems into scripted conversations of up to seven turns. A user's intent at a turn is a structure: a function the user wants done, its arguments, the subset of arguments revealed so far, and the answer (§3, p. 3). Three transitions change it. In an *argument reveal* the user discloses a missing detail and "The underlying intent is fixed" (locus 5). In an *argument revision* the user changes a stated value (New York to Brooklyn) and the agent "must update its belief rather than anchor to the previous value" (locus 6). In a *function switch* the user "pivots the task" (§3, p. 3), as in find a restaurant, then book it; "The underlying task itself changes, while shared arguments carry their values across tasks" (locus 7). The conversation is built backwards. The benchmark's original problem is fixed as the user's intent at the last turn, and an LLM (GPT 5.1; §5, p. 5) invents the earlier, different values and tasks that lead to it (locus 3). The original answer key can therefore grade the last turn. A rule forbids a switch until the current task is fully stated (locus 8), and each user turn carries one transition (locus 13).

The authors apply this to 200 GSM8K problems (math), 100 BIRD-SQL, 100 BrowseComp+ (search) and 50 SWE-Bench Verified (coding) (Appendix B.2, p. 12) and test nine models. The main condition applies each transition type twice: six transitions, seven turns (Table 1, p. 6).

Results, as accuracy in per cent with the relative change printed in the table (Table 1, p. 6): GPT 5.5 falls from 99.0 to 80.5 on GSM8K (−18.7; locus 4), from 80.0 to 71.0 on BIRD-SQL (−11.3), from 65.0 to 57.0 on BrowseComp+ (−12.3) and from 86.0 to 80.0 on SWE-Bench (−7.0). Every model loses between 16.2 and 23.0 per cent of its accuracy on GSM8K. Elsewhere the spread is wide: DeepSeek V3.2 goes from 36.0 to 15.0 on BrowseComp+ (−58.3) and is unchanged on SWE-Bench (76.0 to 76.0); GPT 5.1, Grok 4.20 and Mistral Large 3 score 0.0 on SWE-Bench, which the authors trace to agents that "easily exhaust the 100 tool-call budget" (§5.1, p. 6).

Three analyses bear on why. First, the function switch does the most damage. For GPT 5.1 on GSM8K, accuracy is 98.0 single-turn, 97.0 with reveals only, 96.5 with revisions only, 87.0 with switches only and 82.0 with all three (Table 2, p. 7). Asked at each turn to state the user's current intent, GPT 5.1 is right 99.0% and 98.0% of the time after one and two reveals, 98.0% and 96.0% after revisions, and 89.0% and 82.0% after switches (Table 3, p. 8; locus 10). Second, length alone is not the cause. A four-turn conversation scores 87.0; padding it to seven turns with repeats that change nothing scores 87.5; seven turns with more transitions scores 82.0 (Table 5, p. 20; locus 12). Third, restating the user's current intent helps but does not close the gap. An "oracle recap" that "re-states the full oracle intent revealed up to that point" at every turn lifts GPT 5.5 on BIRD-SQL "from 65% to 75% under function switch", yet all scenarios stay below the single-turn 80% (§5.3, p. 8; locus 11). Agents also do worse when more reveals or revisions follow a switch than when they are tested right after it (locus 15). Reasoning effort does not help (Table 4, p. 19), and a short reinforcement-learning run on the transformed GSM8K raises a small model, Qwen3-4B, from 64.0 to 76.0 (Table 6, p. 20).

## What the paper uses it for

- **c1 (supports the premise as others hold it; shows nothing about people).** The paper may cite Tack et al. for two things. One is that evaluators of agents now take a moving intent as the normal case and name a pivot of task as one of its forms (loci 1, 2, 7). The other is a machine-side result: when the scripted user changes the task, agents lose accuracy, and more from a change of task than from a revised detail (Tables 1–3). The paper may not cite the study as evidence that people's goals move. The moving goal is the independent variable, written by an LLM under rules, and the final goal is fixed before the conversation starts (locus 3). The pivot is also narrower than the commuter's. A function switch moves to "a related task after completing the current one" (§1, p. 2), such as booking the restaurant just found. The user never abandons a goal for a different one (my reading of locus 8 and the reveal-before-switch rule). Raincoat to umbrella is closer to an argument revision followed by a switch (my reading). The benchmark scripts that composition ("Revise + Switch", Table 2, p. 7), but its user changes on a schedule fixed before the conversation (§4.3, p. 5), not because of anything the agent said.
- **c1, the direction of tracking (my reading).** The paper asks what the person must track as the operator's rule moves (Row 3). Tack et al. ask the reverse: what the agent must track as the person moves. If the paper says a moving goal breaks conversion-era design, this source adds that it also breaks the agent that replaced the funnel, even on verifiable tasks. That is a second half of the problem, and the paper's model does not address it.
- **m2 (indirect support; my reading).** The oracle recap keeps the person's current commitments in front of the agent at each turn, and accuracy rises (locus 11). That is the nearest result here to Row 2's claim that the person's keys should hold while output between them is generated. It is weak support: the recap is written by the benchmark, not by a person; no output is marked provisional; and the gain leaves a gap. The authors draw a system-side lesson, "to develop systems that actively recap what the user currently wants" (§5.3, p. 8). Cite it as a machine-side analogue of holding keys, not as a test of key poses.
- **No bearing on c3, m6 or p6.** One user, one agent, no third party and no determination that binds anyone.

## Loci

The PDF prints page numbers 1–20 and they equal the PDF page index, so locators are printed pages. The main text is in two columns; I matched each quotation against a reading-order text layer made this session with `pdftotext` (no `-layout`), and used the library's layout `.txt` for Tables 1–6. Section 5.3 is "Additional Analysis and Discussion"; the limitations paragraph has its own unnumbered heading on p. 9.

1. "Yet genuine interaction is inherently dynamic: users rarely specify their intent upfront, instead disclosing, revising, and reshaping it as the conversation unfolds." Abstract, p. 1.
2. "it must track and act on user intent as it is disclosed, revised, and reshaped throughout the conversation (Oddy et al., 1982; Laban et al., 2026a), rather than fully specified upfront." §1, p. 1.
3. "Our key idea is to anchor the user’s intent extracted from source single-turn data at the final turn, and retrospectively construct plausible preceding situations that lead to this anchor." §1, p. 2.
4. "drops from 99.0% to 80.5% on math domain after just 6 intent transitions." §1, p. 2.
5. "The underlying intent is fixed; only the agent’s observation grows, and the agent must gather the missing information" §3, p. 3.
6. "the agent must update its belief rather than anchor to the previous value." §3, p. 3.
7. "The underlying task itself changes, while shared arguments carry their values across tasks" §3, p. 3.
8. "the user does not pivot to a new task before the current one is coherent." §4.3, p. 5.
9. "relative drops reaching up to roughly 30%" §5.1, p. 6.
10. "intent tracking remains nearly perfect for argument reveals and changes, but degrades substantially for function switches, particularly when multiple switches occur." §5.3, p. 9.
11. "Yet, even with oracle recap, all scenarios still fall short of the single-turn accuracy of 80%." §5.3, p. 8.
12. "These results indicate that the performance degradation is driven primarily by changes in user intent, rather than by the number of turns alone." Appendix F.4, p. 20.
13. "We also assume that each user turn contains a single intent transition, which keeps the dynamics controllable and the final verifier well defined." Limitations and Future Directions, p. 9.
14. "we do not use these artifacts for commercial deployment or human-subject data collection." Appendix B.2, p. 12.
15. "agents can often recover the switched intent immediately after the switch, but struggle to jointly integrate the context before the switch with the updates introduced afterwards." §5.3, p. 8.

## Caution

- **"Intent" is a data structure here.** It is a function, its arguments, the revealed subset and an answer (§3, p. 3). It is not the paper's intent specification, and "tracking" is the agent's, not the person's governance tracking. "Evolving" covers three different things, and only two of them change what the user wants; in a reveal the intent "is fixed" (locus 5). A citation should say which transition it means.
- **Simulated users, written backwards.** Earlier turns are generated by GPT 5.1 and filtered by verification steps (§5, p. 5; Appendix D, pp. 14–15). User turns are rendered by rule from the change in intent (Appendix C.2, p. 13), and the authors grant that they "may be more stylistically uniform" than real users' (Limitations, p. 9). Whether real pivots look like these is not tested.
- **Only the last turn is graded exactly.** The authors say the verifier "is exact only at the final turn" (Limitations, p. 9). Intermediate behaviour is assessed by an LLM judge (Table 3).
- **The text understates Table 1.** Section 5.1 says relative drops reach "up to roughly 30%" and gives DeepSeek V3.2 on BIRD-SQL as the example (locus 9; that cell is −30.3). The same table prints −58.3, −70.6 and three cells of −100. The SWE-Bench zeros reflect a tool-call budget running out, by the authors' account (§5.1, p. 6), so they measure a scaffold limit as much as intent tracking.
- **Two small inconsistencies.** The caption of Table 3 says the judge "outputs score between 0 and 1" (p. 8); the text says it uses "a binary correctness score" (§5.3, p. 9). And §3 says the three transition types "are not mutually exclusive and may co-occur within the same turn" (p. 3), while the limitations paragraph assumes "a single intent transition" per user turn (locus 13).
- **Sample sizes are small for some cells.** SWE-Bench Verified uses 50 problems and the other sets 100 or 200 (Appendix B.2, p. 12). No confidence intervals or tests accompany Tables 1–3 and 5. The 87.0 against 87.5 against 82.0 comparison in Table 5 is on 200 GSM8K problems with one model.
- **Domain.** Math word problems, SQL, web search and code repair. No shopping and no purchase.
- **What I read.** The whole paper, pp. 1–20: main text, Tables 1–6, figure captions and Appendices A–F. I did not read the reference list beyond the entries cited above, and I did not open Oddy et al. (1982), Laban et al. (2026a) or Baumann et al. (2026), which carry the claim about real users.

## Verification

2026-12-02 · S6 verifier V-W1 (Fable 5.2; not the writer) · verdict: corrected · checked: sha256 recomputed (c92672cf…), matches sha256.txt and object_read; pdfinfo gives 20 pages, title and three authors as on the card; the p. 1 margin stamp reads "arXiv:2607.20734v1 [cs.LG] 22 Jul 2026", and no venue is named in the PDF, so "preprint" is honest; frontmatter vs csl.json (DataCite: Tack, Laban, Neville; 2026; arXiv; DOI 10.48550/arXiv.2607.20734; version 1); 15/15 loci found verbatim in the reading-order layer on the stated pages; 17 body quotations found; numbers against the layout layer: Table 1, all nine rows (GPT 5.5: 99.0 → 80.5, −18.7; 80.0 → 71.0, −11.3; 65.0 → 57.0, −12.3; 86.0 → 80.0, −7.0; GSM8K losses from −16.2 to −23.0; DeepSeek V3.2 36.0 → 15.0, −58.3, and 76.0 → 76.0; BIRD-SQL −30.3; Mistral Large 3 −70.6; three SWE-Bench cells of 0.0); Table 2, GPT 5.1 on GSM8K (98.0, 97.0, 96.5, 87.0, 82.0, 82.0); Table 3 (99.0/98.0, 98.0/96.0, 89.0/82.0); Table 4; Table 5 (98.0, 87.0, 87.5, 82.0); Table 6 (64.0 → 76.0); sample sizes 200/100/100/50 (§5, p. 5; Appendix B.2, p. 12); GPT 5.1 as the generator (§5, p. 5); the 65% → 75% recap example and the 80% ceiling (§5.3, p. 8); section and appendix page map; claim uses · changed: (1) What it argues, ¶1: "task pivoting (Baumann et al., 2026)" is in §3 (p. 3), not §2; (2) locus 8: the reveal-before-switch rule is in §4.3, Situated Simulation (p. 5), not §4.2; (3) c1 bullet: "closer to an argument revision followed by a switch than to anything the benchmark scripts" was wrong on the last clause. Table 2 has a "Revise + Switch" scenario. I replaced the clause with the difference the source does support: the transitions are scheduled before the conversation and the user turns are scripted (§4.3 and §5, p. 5); (4) Caution: added a second inconsistency in the source, co-occurring transitions allowed in §3 (p. 3) against one transition per turn in the limitations (p. 9) · for the lead: (1) On c1, this source measures no person. Its moving goal is an independent variable written backwards from a fixed final answer by GPT 5.1, and it moves on a schedule, whatever the agent says. It supports "agents lose accuracy when a scripted user changes the task"; it cannot support "people's goals move". The claim about real users rests on Oddy et al. (1982), Laban et al. (2026a) and Baumann et al. (2026), none of them read in this run. (2) The mapping of raincoat → umbrella onto the benchmark's transitions is the writer's reading, and a plain argument revision (one task, a changed value) fits at least as well. On revisions alone the agents lose little (GPT 5.1 on GSM8K: 98.0 → 96.5; Table 2). If the paper uses this source for the commuter, it should say which transition it means. (3) One user and one agent: nothing here bears on P6.

## Hand-check

- 2026-12-02, Claude (Opus 5.5, lead; S7). Verdict: **index**. Writer: Fable subagent W1; check: S6 verifier V-W1 (corrected). Checked: the scripted intent dynamics ("progressive revelation, revision, and task switching") re-found. Changed: nothing. For the author: goal switches are scripted on a schedule; machine-side evidence only.
