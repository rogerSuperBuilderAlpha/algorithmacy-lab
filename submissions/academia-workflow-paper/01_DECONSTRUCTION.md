# Stage 1 Deconstruction: academia-workflow-paper

Mode: paper. Effort: short. Stage: 1, Deep Reader. Written Friday, December 25, 2026 (ET).

Label key: QUOTE is verbatim text with a pin. SOURCE is a paraphrase with a pin. LAB is a repository path with a ref. INFERENCE is this stage's reading. PROPOSAL is a suggestion for later stages.

Pin key: ARCHITECTURE.md and 00_BRIEF.md pins are physical line numbers, written L. Profile pins are lines of the parsed description field, written d. The profile files are stored as JSON, so description text sits on few physical lines; d numbers count lines after JSON decoding. Lab pins are line numbers at the stated ref.

Page note: none of the inputs is paginated, and /workspace/academia-workflow-paper/source/ is empty. Every quotation is pinned by line instead of page. SOURCE.

## 1. Bibliographic and source record

| input | path | size | lines | modified (ET) | DOI or stable URL |
|---|---|---|---|---|---|
| Brief | /workspace/academia-workflow-paper/pipeline/00_BRIEF.md | 3,436 bytes | 39 | 2026-12-25 07:05 | local file, none |
| Architecture blueprint | /workspace/academia-research-pipeline/ARCHITECTURE.md | 54,504 bytes | 523 | 2026-12-25 07:01 | local file, none |
| Status (context only) | /workspace/academia-workflow-paper/pipeline/PIPELINE_STATUS.md | 1,468 bytes | 26 | 2026-12-25 07:05 | local file, none |
| Academia Pipeline Coordinator profile | /home/box/agent-data/agents/e80d15d5-43d5-4f44-99b8-68636717439a/profile.json | 4,972 bytes | 9 physical, 40 description | 2026-12-25 07:00 | local file, none |
| Deep Reader profile | /home/box/agent-data/agents/9e37fbc9-1ab0-4835-8041-4a0873e40f76/profile.json | 3,608 bytes | 9 physical, 24 description | 2026-12-25 07:00 | local file, none |
| Research profile | /home/box/agent-data/agents/acdf73d2-6f4f-4c66-ad11-69057de54282/profile.json | 2,724 bytes | 10 physical, 3 description | 2026-12-25 07:00 | local file, none |
| Algorithmacy Theorist profile | /home/box/agent-data/agents/837aa812-f0b5-4d42-a87c-ccbc90adf37e/profile.json | 3,846 bytes | 9 physical, 24 description | 2026-12-25 07:00 | local file, none |
| Research Writer profile | /home/box/agent-data/agents/9c00b1ed-82e3-430f-9628-6e8e54e94698/profile.json | 6,402 bytes | 9 physical, 19 description | 2026-12-25 07:01 | local file, none |
| Manuscript Auditor profile | /home/box/agent-data/agents/73d8c848-709b-4a9a-8dc6-bc0a1a8e7693/profile.json | 2,971 bytes | 9 physical, 22 description | 2026-12-25 07:00 | local file, none |
| Academic Coordinator profile | /home/box/agent-data/agents/125088e0-3abc-48df-a2fa-53db736362ce/profile.json | 4,239 bytes | 9 physical, 20 description | 2026-12-25 07:01 | local file, none |
| Lab corpus | rogerSuperBuilderAlpha/algorithmacy-lab | see section 7 | see section 7 | read 2026-12-25 | https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab |

Authorship: ARCHITECTURE.md names its preparer as "Academic Coordinator's audit" (L4). The brief names the author of the paper as Roger Hunt, solo (00_BRIEF.md L25). SOURCE.

Lab ref: default branch main, HEAD 7d7da268598adb8436b8e66bdd5323cee0a20361. Branch contrib HEAD d2502814b284c91917827c0d5ecfccca35756116. Both branch commits point to the same root tree, f18dd5f0f849ca190e73555fbb0ad92768785888. Lab files were read at ref contrib. LAB.

## 2. Coverage log

ARCHITECTURE.md: 32 of 32 headings read, covering lines 1 to 523. The 32 headings are the title, 7 numbered sections, and 24 subsections. The brief template inside section 4.1 carries a level 1 heading at L237 and is counted as part of 4.1, not as a separate section.

| heading | lines | read |
|---|---|---|
| Title and scope update, with mode table | 1 to 15 | yes |
| 1. Baseline findings (heading) | 17 | yes |
| 1.1 Existing Academia bots | 19 to 31 | yes |
| 1.2 How the recent reviews were made | 33 to 54 | yes |
| 1.3 How the debate series was made | 56 to 67 | yes |
| 1.4 How papers, responses, and essays were made | 69 to 74 | yes |
| 1.5 algorithmacy-lab as the reference corpus | 76 to 100 | yes |
| 1.6 Writing resources on the box | 102 to 107 | yes |
| 2. External best practices | 111 to 126 | yes |
| 3. Recommended roster and pipeline flow (heading) | 130 | yes |
| 3.1 Roster | 132 to 164 | yes |
| 3.2 Flow | 166 to 179 | yes |
| 3.3 Mode routing | 181 to 199 | yes |
| 4. File-backed handoff contract | 203 to 232 | yes |
| 4.1 00_BRIEF.md | 234 to 255 | yes |
| 4.2 01_DECONSTRUCTION.md | 257 to 270 | yes |
| 4.3 02_RESEARCH_SYNTHESIS.md | 272 to 282 | yes |
| 4.4 03_ALGORITHMACY_ANALYSIS.md | 284 to 294 | yes |
| 4.5 03b_OUTLINE.md and 04_MANUSCRIPT.md | 296 to 300 | yes |
| 4.6 05_AUDIT_AND_REDTEAM.md | 302 to 315 | yes |
| 4.7 Revision loop | 317 to 319 | yes |
| 4.8 PIPELINE_STATUS.md | 321 to 323 | yes |
| 5. Ready-to-deploy profiles (heading) | 327 to 329 | yes |
| 5.1 Academia Pipeline Coordinator | 331 to 378 | yes |
| 5.2 Deep Reader | 380 to 411 | yes |
| 5.3 Algorithmacy Theorist | 413 to 444 | yes |
| 5.4 Manuscript Auditor | 446 to 475 | yes |
| 5.5 Research | 477 to 484 | yes |
| 5.6 Research Writer | 486 to 493 | yes |
| 5.7 Academic Coordinator | 495 to 502 | yes |
| 6. Design choices to flag to Roger | 506 to 515 | yes |
| 7. Sources consulted | 517 to 523 | yes |

Live profiles: 7 of 7 read in full, every field and every description line.

| profile | fields | description lines | read |
|---|---|---|---|
| Academia Pipeline Coordinator | name, description, title, avatarShape, avatarColor, serverId, harness | d1 to d40 | yes |
| Deep Reader | same 7 fields | d1 to d24 | yes |
| Research | same, plus namedBy (user) | d1 to d3 | yes |
| Algorithmacy Theorist | same 7 fields | d1 to d24 | yes |
| Research Writer | same 7 fields | d1 to d19 | yes |
| Manuscript Auditor | same 7 fields | d1 to d22 | yes |
| Academic Coordinator | same 7 fields | d1 to d20 | yes |

Brief: 39 of 39 lines read. Status file: 26 of 26 lines read as context.

Lab: 14 of 14 consulted paths read in full, listed in section 7.

## 3. Structural reading

### 3.1 Classification

SOURCE: ARCHITECTURE.md calls itself an "Architecture blueprint and ready-to-deploy bot profiles for Roger Hunt's multi-bot Academia pipeline." (L3). It is a design document with an audit baseline, a literature scan, a roster, file contracts, profile texts, and open design choices. It is not a manuscript and not a prior draft of the paper.

SOURCE: The brief records Roger's request: "Can you write up a short paper on our academic workflow just created" (00_BRIEF.md L7). The object of the paper is the workflow, and the blueprint plus the live profiles are its primary sources.

### 3.2 What the work is about as a whole

INFERENCE: ARCHITECTURE.md proposes and specifies a sequential, file-backed, multi-bot pipeline that turns a write-up request from Roger into a checked manuscript in one of four modes (paper, book-review, debate, essay). It grounds the design in an audit of how earlier reviews, debates, papers, and essays were made, in the algorithmacy-lab corpus and protocols, and in external work on reading, note taking, argument structure, and multi-agent systems. The seven live profiles show the design as deployed on December 25, 2026.

### 3.3 Parts in order, ARCHITECTURE.md

1. Opening, L1 to L15. Title, purpose, and the scope update that the pipeline serves four modes. SOURCE L4: "Nothing in this file has been deployed. No bot has been created or edited, and nothing has been pushed." SOURCE L6: "the pipeline must serve every write-up type, not only book reviews."
2. Section 1, Baseline findings, L17 to L107. 1.1 lists nine existing bots and their pipeline roles. 1.2 records what the recent reviews did well and six places a pipeline can improve. 1.3 describes the staged debate series. 1.4 covers papers, responses, essays, and peer review. 1.5 names algorithmacy-lab as the reference corpus. 1.6 lists writing resources on the box.
3. Section 2, External best practices, L111 to L126. A table of twelve sources, each with a finding and a design consequence.
4. Section 3, Roster and flow, L130 to L199. 3.1 names three new bots, three reused bots, one more recommended new bot, bots deliberately not added, and a fallback. 3.2 gives the flow and deliverables. 3.3 gives the mode routing table, the citation placement rule, and three effort levels.
5. Section 4, File-backed handoff contract, L203 to L323. Folder layout, six rules for every stage, and contracts 4.1 to 4.8, each with required parts and, where stated, a gate.
6. Section 5, Ready-to-deploy profiles, L327 to L502. Full texts for four new bots and appended texts for three existing bots.
7. Section 6, Design choices to flag to Roger, L506 to L515. Eight numbered choices.
8. Section 7, Sources consulted, L517 to L523. Local, GitHub, and web sources.

### 3.4 Parts in order, the seven live profiles

1. Academia Pipeline Coordinator (e80d15d5). d1 role; d3 modes; d5 to d12 bots in order with ids; d14 to d18 intake; d20 to d25 running stages; d27 to d31 packaging; d33 to d40 standing rules.
2. Deep Reader (9e37fbc9). d1 role as Stage 1; d3 context corpus; d5 to d9 method; d11 to d16 output and mode additions; d18 to d24 rules.
3. Research (acdf73d2). d1 preexisting mission with three jobs; d3 appended pipeline role as Stage 2.
4. Algorithmacy Theorist (837aa812). d1 role as Stage 3; d3 to d10 Roger's theoretical position; d12 grounding; d14 to d19 output and mode analysis; d21 to d24 rules.
5. Research Writer (9c00b1ed). d1 to d17 preexisting mission, APA default, anti-slop discipline, self-update routine; d19 appended pipeline role as Stage 4.
6. Manuscript Auditor (73d8c848). d1 role as Stage 5; d3 independence; d5 to d14 nine checks; d16 output; d18 to d22 rules.
7. Academic Coordinator (125088e0). d1 to d12 coordination list; d14 to d18 responsibilities; d20 appended pipeline routing paragraph.

### 3.5 Problems the work tries to solve

SOURCE, from the six improvement points in 1.2:
1. Lab grounding. L49: "None of the five finished pieces mentions `algorithmacy-lab` or a repository path".
2. Verbatim quotation. L50: "The four reviews contain zero curly-quoted passages."
3. Separation of roles. L51: "Reading, research, theory, writing, and checking ran in one pass, so the checker shared the writer's blind spots."
4. Repeated structure. L52: "Three of the four reviews share the same top-level arc".
5. Engagement with Roger's prior work. L53: "The reviews cite Hunt only in the byline."
6. Citation placement. L54: "Citation placement varies."

SOURCE, from 1.3 L67: "record how each source was accessed, keep a verification log separate from the manuscript, list unverified items explicitly, and keep proposals separate from Roger's documented positions."

SOURCE, from 1.4 L71: "Papers therefore need venue constraints, coauthor input, and reviewer comments as first-class inputs".

INFERENCE: The design answers these problems with staged roles, file handoffs, gates checked by opening files, an independent auditor, a bounded revision loop, and a required lab context record.

## 4. Interpretive reading

### 4.1 Key terms in the source's own definitions

| term | definition in the source | pin |
|---|---|---|
| mode | four write-up types: paper, book-review, debate, essay | ARCHITECTURE L6 to L13 |
| effort short | "an essay or response under about 3,000 words, or a single article. Stage 1 and Stage 2 stay compact. Stage 5 still runs." | ARCHITECTURE L197 |
| effort full | "a paper for a conference or journal, or a long monograph." | ARCHITECTURE L199 |
| gate | checked by the coordinator: "Check each gate by opening the stage file and counting coverage, quotations with pages, and verification statuses. A bot's claim of completion is not evidence." | ARCHITECTURE L359 |
| Stage 1 gate | "coverage count matches the source's section list; every quotation has a page; at least the core lab entry documents and the relevant thinkers or essays were consulted and listed." | ARCHITECTURE L270 |
| labels | "QUOTE (verbatim, with page), SOURCE (paraphrase, with page or DOI), LAB (repo path), INFERENCE, or PROPOSAL." | ARCHITECTURE L229 |
| structural reading | "classify the book, state what it is about, outline its parts, define its problems" | ARCHITECTURE L115 |
| interpretive reading | "come to terms with key words, grasp propositions, reconstruct arguments, decide which problems were solved" | ARCHITECTURE L115 |
| claim table | "a claim, evidence, warrant, qualifier, and page table" | ARCHITECTURE L117 |
| artifact state | "distinguish chat-only notes, local drafts, pushed branches, open PRs, merged main commits, and submitted packages." | Academic Coordinator profile d17 |
| algorithmacy (lab essay) | "Algorithmacy is the integrated competence through which a worker coordinates with another human through an algorithmic third party that interprets both sides and commits determinations neither side controls." | LAB org_frontier/essays/literacy_or_algorithmacy.md L162 to L164, ref contrib |
| algorithmacy (Roger, December 19, 2026) | "algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment." | ARCHITECTURE L371; Deep Reader profile d23 |
| literacy (Roger, December 19, 2026) | "literacy is navigating a symbolic, representational, moderated dyadic environment" | ARCHITECTURE L371 |
| oracy (Roger, December 19, 2026) | "oracy is navigating an ostensive, parochial, directly dyadic environment" | ARCHITECTURE L371 |

INFERENCE: The lab essay defines algorithmacy as a competence of a worker, while Roger's December 19 formulation defines it as navigating an environment. Both are recorded as the sources state them. Stage 3 decides how they relate.

### 4.2 Leading propositions

1. QUOTE, ARCHITECTURE L179: "Stages run one at a time. No parallel fan-out."
2. QUOTE, ARCHITECTURE L227: "Read `00_BRIEF.md` and every earlier numbered file before starting. Do not rely on the chat message for content."
3. QUOTE, ARCHITECTURE L115: "The Reading stage does structural and interpretive reading and stops before critique."
4. QUOTE, ARCHITECTURE L121: "The auditor must be a different bot from the writer, and it checks against sources, not against the writer's own summary."
5. QUOTE, ARCHITECTURE L319: "One revision by Research Writer produces `04_MANUSCRIPT_REV1.md`, with a change log."
6. QUOTE, ARCHITECTURE L323: "Never mark a stage done unless its file exists and passes its gate."
7. QUOTE, ARCHITECTURE L508: "Mode is a field in `00_BRIEF.md`, and each stage contract carries mode rules."
8. QUOTE, Deep Reader profile d3: "Use the lab as a jumping-off point for deconstruction, and record connections as leads, not verdicts."

### 4.3 Reconstructed arguments

Argument A, independence. Premise: earlier pieces had one agent do every stage (L51). Premise: intrinsic self-correction often fails without external feedback, and LLM judges show self-preference (L51, L121, L122). Conclusion: the auditor is a different bot from the writer (L121), and the writer does not audit its own revision (Research Writer profile d19). SOURCE.

Argument B, file handoffs. Premise: multi-turn settings lowered performance, and subagents passing text back risk a "game of telephone" (L118, L124). Premise: the lab protocols tie each stage to an artifact and a gate, and completion is checked by reading the artifact (L93, L94, L126). Conclusion: each stage writes a file, and the coordinator confirms completion by opening it (L231). SOURCE.

Argument C, reading before judgment. Premise: analytical reading separates structural, interpretive, and critical stages, and criticism waits until outline and interpretation are complete (L115). Premise: literature notes record a source in its own terms, and synthesis notes come later (L116). Conclusion: Stage 1 deconstructs and stops before criticism, and Research and the Algorithmacy stage judge (L115). SOURCE.

Argument D, lab grounding. Premise: none of the five finished pieces mentions the lab (L49). Premise: Roger asked the reading bot to use the lab as context (L49). Conclusion: Stage 1 records lab paths with refs, as leads (Deep Reader profile d3). SOURCE.

Argument E, bounded cost. Premise: multi-agent runs used about 15 times the tokens of chat (L118). Conclusion: sequential stages, one revision loop, effort levels, and no unnecessary fan-outs (L179, L195 to L199, L377, L511). SOURCE.

## 5. Claim table

Solved or unsolved records whether the source treats the problem behind the claim as settled. It is not an evaluation.

| id | claim | verbatim quotation | location | evidence | warrant | qualifier | solved or unsolved |
|---|---|---|---|---|---|---|---|
| C01 | The blueprint was written before deployment. | "Nothing in this file has been deployed. No bot has been created or edited, and nothing has been pushed." | ARCHITECTURE L4 | The seven live profiles exist, with file times 07:00 to 07:01 ET on December 25, 2026. | A design file can predate the deployment it specifies. | Stated at preparation time. | Unsolved in the file; deployment happened later (INFERENCE). |
| C02 | The pipeline serves four write-up types. | "The four modes are:" | ARCHITECTURE L6 | Mode table L8 to L13. | Roger's scope update. | None stated. | Solved by design. |
| C03 | Earlier reviews lacked lab grounding. | "None of the five finished pieces mentions `algorithmacy-lab` or a repository path, and none uses Φ." | ARCHITECTURE L49 | Inspection of five folders named at L35. | Roger asked the reading bot to use the lab. | "this is the largest gap" (L49). | Unsolved in prior practice; addressed by design. |
| C04 | Earlier reviews lacked verbatim quotation. | "The four reviews contain zero curly-quoted passages." | ARCHITECTURE L50 | Count of curly quotes. | Lab standards require quoting with a page. | None stated. | Addressed by Stage 1 quotation capture. |
| C05 | One agent checking its own work shares blind spots. | "Reading, research, theory, writing, and checking ran in one pass, so the checker shared the writer's blind spots." | ARCHITECTURE L51 | Huang et al., 2023; self-preference work. | External feedback improves correction. | "often fails" (L51). | Addressed by a separate auditor. |
| C06 | Reviews repeated one structure. | "Three of the four reviews share the same top-level arc" | ARCHITECTURE L52 | Comparison of reviews. | Symmetrical anatomy is a structural AI tell. | Three of four. | Open for Stage 4 to vary. |
| C07 | Debate verification caught errors. | "The verification log caught real errors, including misquotations and page pins that previews had hidden." | ARCHITECTURE L67 | Debate series logs. | Separate verification finds errors. | None stated. | Treated as a lesson carried forward. |
| C08 | Lab trees matched on December 25. | "`main` (tree `7d7da268`) and `contrib` (tree `d2502814`) hold identical trees of 23,433 entries." | ARCHITECTURE L78 | Both commits share root tree f18dd5f0; recursive listing shows 23,433 entries. | Same tree means same content. | Dated December 25, 2026. | Solved as of that date. See T04 on the word tree. |
| C09 | Reading stops before critique. | "Critical judgment belongs to Research and the Algorithmacy stage." | ARCHITECTURE L115 | Adler and Van Doren, 1972, as cited. | Rule 9 of analytical reading. | None stated. | Solved by stage contract. |
| C10 | Stages run sequentially. | "Stages run one at a time. No parallel fan-out." | ARCHITECTURE L179 | Flow L170. | Usage control and ordered gates. | None stated. | Solved by design. |
| C11 | Every quotation needs a page. | "every quotation has a page" | ARCHITECTURE L270 | Stage 1 gate. | Page pins allow checking. | Written for paginated sources. | Unsolved for unpaginated inputs. See T06. |
| C12 | Short effort keeps early stages compact. | "Stage 1 and Stage 2 stay compact. Stage 5 still runs." | ARCHITECTURE L197 | Effort list L195 to L199. | Scale effort to complexity (L118). | "under about 3,000 words" (L197). | Solved by brief setting effort short. |
| C13 | The revision loop is bounded. | "No further loops without Roger." | ARCHITECTURE L319 | Section 4.7. | Bounds usage. | One revision, one recheck. | Solved by design. |
| C14 | Runs proceed without a checkpoint by default. | "Run all modes end-to-end by default without pausing after Stage 3, unless Roger explicitly asks for a checkpoint in 00_BRIEF.md." | Coordinator profile d24; ARCHITECTURE L361 | Brief L31: "no (run end-to-end by default)". | Roger's preference recorded in deployment. | Unless Roger asks. | Solved for this project. |
| C15 | Stage 1 writes HANDOFF_1.md. | "Write only your own stage file and HANDOFF_1.md." | Deep Reader profile d22; ARCHITECTURE L408 | Section 4 layout says "HANDOFF_<stage>.md" (L222). | Handoff notes record completion. | Naming differs across sources. See T03. | Unsolved naming. |
| C16 | Research keeps its prior jobs. | "Your existing literature review, prose guard, and peer review jobs remain unchanged." | Research profile d3; ARCHITECTURE L483 | Appended paragraph matches exactly. | Reuse with narrow addition (L146). | None stated. | Solved. |
| C17 | Academic Coordinator routes write-ups to the pipeline. | "route it to the Academia Pipeline Coordinator (id: e80d15d5-43d5-4f44-99b8-68636717439a)" | Academic Coordinator profile d20; ARCHITECTURE L501 | Live text adds an end-to-end clause. | Entry point named in L31. | Live text differs from blueprint. See T02. | Solved in substance. |
| C18 | Manuscript Auditor checks independently. | "You did not write the manuscript or the upstream stages." | Auditor profile d3; ARCHITECTURE L455 | Nine checks d5 to d14. | Independence avoids self-preference. | None stated. | Solved by design. |
| C19 | Theory follows Roger's December 19 definitions. | "Algorithmacy is not legibility." | ARCHITECTURE L371; Deep Reader profile d23; brief L34 | Repeated in three inputs. | Standing rule. | None stated. | Governs Stage 3. |
| C20 | Algorithmacy Theorist states scope limits. | "computational results are in-silico evidence about small Boolean models, with a validation gap to real organizations." | Theorist profile d12; ARCHITECTURE L431 | llms.txt L51 to L53 states the same scope. | Honest scope. | None stated. | Standing rule. |
| C21 | The paper is solo authored and short. | "None (solo author: Roger Hunt)" | 00_BRIEF.md L25 | Brief L5 effort short; L18 target under about 3,000 words. | Brief governs. | None stated. | Settled by brief. |
| C22 | Prior reviews sit on an open PR. | "They sit on open PR #1892." | ARCHITECTURE L515 | PR #1892 open, head 1f6a7074, 12 files, base contrib. | Unmerged work is not on contrib. | As of this reading. | Open PR. |

## 6. Paper mode additions

### 6.1 Prior draft structure

SOURCE: No prior draft of the paper exists in the project folder. The folder holds 00_BRIEF.md and PIPELINE_STATUS.md only, and source/ is empty. ARCHITECTURE.md is the design source, not a draft. Its structure is given in section 3.3.

### 6.2 Coauthor and reviewer comments

SOURCE: 00_BRIEF.md L25: "coauthors and their input: None (solo author: Roger Hunt)". No reviewer comments exist. Count: 0 coauthor comments, 0 reviewer comments.

### 6.3 Venue constraints found in the inputs

1. SOURCE, brief L18: "Scholarly methodology short paper (target under ~3,000 words per `short` effort; APA 7th, no subtitle, no external submission portal specified yet)".
2. SOURCE, brief L19: audience academic.
3. SOURCE, brief L20: "repo `CLAUDE.md` (APA 7th, 100 percent one-to-one parity between in-text citations and reference list)".
4. SOURCE, brief L36 and L37: drop subtitles; "clear subject-verb-object sentences, zero dashes, zero bold in body prose, `human-pangram-prose` and `warburton-plain-philosophy`, `clean_prose.py` for hidden Unicode."
5. SOURCE, brief L26 to L30: deliverables are a native Google Doc, an unmerged PR to contrib under submissions/academia-workflow-paper/, and PIPELINE_STATUS.md to Academic Coordinator; no Conference Submissions handoff.
6. SOURCE, brief L33: "Grounded in both the baseline audit and external literature in `ARCHITECTURE.md` and Roger's algorithmacy lens."
7. SOURCE, ARCHITECTURE L190: paper mode audit "Adds venue compliance (length, anonymization, reference style)". No anonymization rule is stated in the brief.

### 6.4 Lab work that bears on the research question

Leads only, detailed in section 7. The lab's own staged protocols (RESEARCH_PROTOCOL.md, sentence-by-sentence/STAGES.md, RESEARCH_PLAYBOOK.md) are prior staged processes inside the lab. PR #1892 holds the December 24 reviews and articles that section 1.2 audits. PR #1893 changes a PyPhi pin and touches OVERVIEW.md; it bears on computational reproducibility, not directly on the writing workflow (INFERENCE).

## 7. Lab context

All read through the GitHub connector, without cloning. Ref for file reads: contrib at d2502814b284c91917827c0d5ecfccca35756116. LAB.

| path | ref or SHA | note, as a lead |
|---|---|---|
| MAP.md | contrib d2502814 | Index of entry documents (L7 to L25) and counts, including 22 essays (L110) and 10 literature reviews (L112). Lead: the lab already separates index, manual, and style. |
| llms.txt | contrib d2502814 | Scope rules: "results are in-silico" (L51), honest borrowing of Φ (L54 to L55), "Report the nulls." (L81). Lead: the pipeline's rules on honest reporting echo these. |
| OVERVIEW.md | contrib d2502814 | "Most individual "laws" are rediscoveries." (L37). "The validation gap is open." (L53). Identical on PR #1892 head. |
| CLAUDE.md | contrib d2502814 | Six writing passes (L22 to L41); "Never change the strength of a claim or invent a number or citation" (L43); dissertation spine (L51 to L73); push rules (L77 to L118). No line mentions APA. Identical on PR #1892 head. |
| NOW.md | contrib d2502814 | "Last updated 2026-10-27." (L4). Deadlines table. Low bearing on the workflow. |
| org_frontier/reviews/RESEARCH_PLAYBOOK.md | contrib d2502814 | "Fix the hypotheses before computing." (L13); "at least three independent coders" (L60). Lead: independence of coders parallels the independent auditor. |
| org_frontier/protocol/RESEARCH_PROTOCOL.md | contrib d2502814 | "A stage may not start until the previous stage's gate passes." (L22 to L23). Six stages, each with artifact and gate. Lead: direct ancestor of the pipeline's gate design (ARCHITECTURE L93). |
| sentence-by-sentence/STAGES.md | contrib d2502814 | "done means the page shows it, not that the session says so." (L4 to L5). L185 to L186 ask for counts rather than summary adjectives. ARCHITECTURE L94 paraphrases this as "Report counts, not adjectives." |
| org_frontier/essays/literacy_or_algorithmacy.md | contrib d2502814 | Defines algorithmacy as a competence (L162 to L164); "The surface lies." (L182). Lead for Stage 3 only. |
| org_frontier/essays/studying_algorithmacy.md | contrib d2502814 | Method essay: controls before comparison (L70 to L75), hypotheses fixed first (L77), nulls (L79 to L80). Lead: discipline shared with pipeline gates. |
| org_frontier/essays/committed_determination_synthesis.md | contrib d2502814 | Revised after a four-member committee review (L8 to L10). Lead: adversarial review inside the lab. |
| org_frontier/STRUCTURAL_FINDINGS.md | contrib d2502814 | Eight findings and the law (L63 to L70). Low direct bearing on a workflow paper. |
| submissions/debate_series/TEMPLATE.md | contrib d2502814 | L46: house style in CLAUDE.md "says to keep citations off the ends of sentences (end-focus) and to put the scholar in subject position." Lead for citation placement. |
| CONTRIBUTING.md | contrib d2502814 | Checked for an APA rule; L142 says "Citations resolve to real sources." No APA statement found. |
| PR #1892 | head 1f6a7074200f5d65a68a029285cdc22717a5f560, base contrib | Open, unmerged, 12 added files under submissions/, the December 24 reviews and articles. |
| PR #1893 | head ec852bfafad829dbc92d077fd1e2d1817687474f, base contrib | Open, unmerged, 30 modified files pinning PyPhi 2.0 studies. |

Not consulted: org_frontier/thinkers/ exegesis and paper files, and submissions/ manuscripts other than the debate template. INFERENCE: no thinker is named in the workflow inputs, so the essays and protocols were treated as the relevant lab material. Stage 2 or Stage 3 may add thinker files if the paper engages the triad literature.

## 8. Tensions, gaps, and passages to test

Recorded without judgment.

1. T01, deployment status. ARCHITECTURE L4 says nothing was deployed. The seven profiles exist with times 07:00 to 07:01 ET, and PIPELINE_STATUS.md records intake PASS at 07:06 AM ET. Test: the paper should describe the workflow as built, and date the blueprint.
2. T02, Academic Coordinator drift. ARCHITECTURE L501 lacks a clause that the live profile d20 contains: "(running all modes end-to-end by default unless Roger asks to pause)". The other six profiles match section 5: coordinator, Deep Reader, Theorist, and Auditor match exactly; Research and Research Writer contain the appended line verbatim after their prior text.
3. T03, handoff naming. Section 4 uses "HANDOFF_<stage>.md" (L222, L228). The Deep Reader profile says "HANDOFF_1.md" (d22). The Stage 1 dispatch asked for HANDOFF_01.md. This stage wrote HANDOFF_01.md as dispatched.
4. T04, tree labels. ARCHITECTURE L78 calls 7d7da268 and d2502814 trees. They are commit SHAs. Both commits share root tree f18dd5f0f849ca190e73555fbb0ad92768785888. The content claim of identical trees holds.
5. T05, citation rule source. The brief L20 attributes APA 7th and parity to repo CLAUDE.md. CLAUDE.md at contrib has no APA statement. TEMPLATE.md L46 attributes an end-focus citation rule to CLAUDE.md, which is not in the current CLAUDE.md text either. Test in Stage 2: find where the APA and parity rule is written.
6. T06, page pins. The Stage 1 gate requires that "every quotation has a page" (L270), and rule L229 says "with page". The inputs are unpaginated and source/ is empty. This stage pins lines.
7. T07, effort and checkpoint. Effort short is defined for "an essay or response" or "a single article" (L197), while full is for "a paper for a conference or journal" (L199). The brief sets mode paper with effort short. The checkpoint line L199 ties the optional checkpoint to full effort, while L361 runs all modes end to end by default.
8. T08, stage count. Academic Coordinator profile d4 says the coordinator "orchestrates the 5-stage research and writing pipeline". The flow at ARCHITECTURE L170 lists five stages plus a revision and recheck.
9. T09, definition wording. The lab essay defines algorithmacy as a worker competence (L162 to L164). Roger's December 19 formulation defines it as navigating an environment (L371). Stage 3 decides the relation. Algorithmacy is not legibility.
10. T10, self reference. The paper describes the pipeline that produces it. The auditor independence rule still applies, but the auditor checks a manuscript about its own process. Lead for Stage 5.
11. T11, Research Writer prose. The preexisting Research Writer text contains em dashes and en dashes (d3, d10, d12, d13), while its pipeline addition requires zero dashes in body prose. Not a conflict of rules, but a passage to note if the paper quotes profiles.
12. T12, NOW.md age. NOW.md says "Last updated 2026-10-27." (L4), so it does not reflect December work.

Passages to test in Stage 2: L49 to L54 (baseline gaps), L113 to L126 (external sources and their metadata), L51 citation to Huang et al., 2023, and the APA rule location (T05). Passages to test in Stage 3: L371 definitions, the lab essay definition, and whether staged, file-backed coordination among bots bears on algorithmacy at all, which is a question, not a lead confirmed here.
