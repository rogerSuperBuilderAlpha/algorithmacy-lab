# Project Brief: jms-corporate-transactions-redo

Template: /workspace/jms-ai-corporate-transactions-paper/pipeline/00_BRIEF.md, updated for the top-to-bottom redo.
Intake written: December 31, 2026, about 9:25 AM ET.

## Mode

paper (original conceptual academic paper). This is a top-to-bottom redo of the existing paper "Algorithmacy in Corporate Transactions".

## Effort

full. Run the full pipeline end to end: Deep Reader (Stage 1), Research (Stage 2), Algorithmacy Theorist (Stage 3), Research Writer (Stage 4), Manuscript Auditor (Stage 5), and, if needed, one revision by Research Writer (04_MANUSCRIPT_REV1.md) and one recheck by Manuscript Auditor (05b_RECHECK.md). Stages run one at a time, with no parallel fan-out. If a gate fails, return the file to the same bot once with the specific gaps. If it fails again, stop and report. If CRITICAL findings remain after the recheck, report them for Roger.

Stage inputs specific to this redo:

- Stage 1 reads Roger's rewrite as the content baseline, the current final paper, the four fixed images, the CFP, JMS_STYLE_GUIDE.md, and DIAGNOSIS.md.
- Stages 1 and 2 verify every citation in the rewrite, including the Stark and Pais (2020) page range flagged in DIAGNOSIS.md.
- Remind Stage 4 and Stage 5 to follow JMS_STYLE_GUIDE.md, and to consult /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md only where the guide does not override it.

## Roger's instructions verbatim

Relayed by Aca Co on December 31, 2026 (ask-pgjvza). Roger's words, December 31, 2026, 8:17 AM ET:

> "I have a rewrite, but this needs a top to bottom redo. It's incomprehensible. Review other articles from the journal to understand how it uses jargon, structures the argument, and other normative stylistic choices generally used by contributors to JMS:"

Aca Co's relay adds: Roger wants the JMS paper "Algorithmacy in Corporate Transactions" (PR #1919, slug jms-ai-corporate-transactions-paper) redone top to bottom. Do this as a full redo in paper mode, end to end with no checkpoints. Build a JMS style corpus first. Treat Roger's rewrite as the content baseline and his figures as fixed. Rewrite for comprehension by a JMS management reader. Update the same PR #1919 branch and the Google Doc, or make a new Doc and link both. Do not submit.

## Inputs

Roger's inputs, copied into source/:

- source/roger_rewrite.txt: Roger's Gemini rewrite, about 9,700 words including a line 1 note. SHA-256 108b58029163c958f008bde53640009b098c39628f7ffa92e68e434455c361ed. This is the content baseline. Line 1 is a note, not manuscript text. It says Figure 1, Figure 2, and Table I stay in their previous positions, and Figure 3 moves to sit immediately after Proposition 7 so it covers both Sections 7.1 and 7.2.
- source/fig1_dyadic_literacy_to_triadic_algorithmacy.jpg: Figure 1, fixed. SHA-256 1920edc78e9fd18d80e6e342e5028d32999926fa2c2878f75f2aecc25056850d.
- source/fig2_four_cooptation_modalities.jpg: Figure 2, fixed. SHA-256 81b7d632a8f9c9137e7dab7c398aa70041dcd2b3b4e11ff526cf78d87d6a0289.
- source/fig3_boundary_topologies.jpg: Figure 3, fixed. SHA-256 3368779d6aaab95d32428524761a4592e297e6f17557bd0c46321e59771f7147.
- source/tableI_rivals_and_neighbors.jpg: Table I, fixed. SHA-256 e35979658999a4be6c3dfcf602fe551b1d058b7031529fe2d023796eb9852174.

Descriptions of the four images are in DIAGNOSIS.md, Section 6.

Venue sources, copied from the old project into source/:

- source/JMS-Call-for-Papers-SI-CTDI-FINAL.pdf and source/JMS-Call-for-Papers-SI-CTDI-FINAL_paged.txt
- source/cfp_webpage.html
- source/jms_manuscript_preparation_guidelines.html
- source/jms_review_process.html
- source/jms_submit_journal_articles.html

Style and diagnosis:

- source/CORPUS_INDEX.md and /workspace/jms-corporate-transactions-redo/style_corpus/ (17 open-access JMS articles, page-marked texts and PDFs)
- /workspace/jms-corporate-transactions-redo/JMS_STYLE_GUIDE.md
- /workspace/jms-corporate-transactions-redo/DIAGNOSIS.md

Current paper:

- /workspace/jms-ai-corporate-transactions-paper/pipeline/06_FINAL.md, SHA-256 a6969cd06630a561a99d8b5ee9a51441779a9c133130a7ccfe853c14a73e420d
- Earlier stage files in /workspace/jms-ai-corporate-transactions-paper/pipeline/, including the verified source registry in 02_RESEARCH_SYNTHESIS.md
- Old Google Doc: https://docs.google.com/document/d/14lHU0FuOys_V7cCk6NqpW9E6a78PuiDHge6arH_2-UM/edit
- PR #1919, branch submissions/jms-ai-corporate-transactions-paper

Other:

- Pipeline architecture: /workspace/academia-research-pipeline/ARCHITECTURE.md
- Standing theory sources: /workspace/conceptualising-concepts-review/source/theory/

## Content baseline and fixed figures

- Roger's rewrite is the content baseline. Keep its argument, its deal examples, its seven propositions, its boundary conditions, and its reference base, unless a change is needed for comprehension, accuracy, or the JMS constraints.
- The current final paper is background only. Where the rewrite and the final paper differ, follow the rewrite unless the rewrite is less clear or less accurate.
- The three figures and Table I are fixed. Do not alter their content, labels, or layout.
- Placement: Figure 1, Figure 2, and Table I stay in their previous positions, as in the rewrite (Figure 1 in Section 3 before Proposition 1, Figure 2 in Section 5, Table I in Section 8). Figure 3 goes immediately after Proposition 7, so it covers both Sections 7.1 and 7.2.
- Mark placement in the JMS form, for example INSERT FIGURE 3 ABOUT HERE. Embed the images in the new Google Doc.
- Roger's Table I image replaces the five-column table embedded in 06_FINAL.md.

## Comprehension goal

Rewrite for comprehension by a JMS management reader.

- Explain algorithmacy, the Möbius form, cooptation, and the numeracy model in plain management terms before using them. Give each a deal example.
- Define every other label on first use in deal language.
- Cut lab-specific jargon that the M&A reader does not need, such as small-N, Boolean, integrated information, Shapley, Pearl, causal share, and in-silico. If the formal models are mentioned at all, keep one short plain note that they are analogies.
- Anchor the argument in the transactions literature the CFP names: the attention-based view, organizational sensemaking, organizational learning, behavioural strategy, information economics, institutional theory, and impression management, and the CFP's cited M&A, alliance, analyst, and market-reaction studies.
- Follow the structure JMS contributors use: phenomenon, conversation, gap, offer, contributions, roadmap, framework, propositions, boundary conditions, discussion.
- Use DIAGNOSIS.md as the list of problems to fix.

## Venue and its rules

Journal of Management Studies, special issue "Corporate Transactions in the Age of AI: Digital Infrastructures, Strategic Processes, and Market Dynamics." Submission deadline: 1 June 2027. Guest editors: Koen Heimeriks, Tomi Laamanen, Mario Schijven, Natalia Vuori, Xena Welch. JMS editor: Lin Cui. Submission system: ScholarOne, https://mc.manuscriptcentral.com/jmstudies. Double-blind review. The CFP welcomes conceptual contributions and excludes literature reviews.

The full CFP record, including themes and example questions, is in the old brief, /workspace/jms-ai-corporate-transactions-paper/pipeline/00_BRIEF.md, and in source/.

JMS constraints for the redo:

- 10,000 to 13,000 words, including tables, figures, and references.
- Abstract of 200 words or fewer.
- 4 to 6 keywords, in alphabetical order.
- JMS reference style.
- Anonymized for double-blind review. Author details go on a separate title page. Cite Chalmers et al. (2026), which lists Hunt, R., in the third person. Keep the lab source as "Author (2026)".
- No subtitle.
- No em or en dashes anywhere. Use plain hyphens for ranges.
- Verified citations only. Zero fabricated citations, quotations, page numbers, DOIs, data, or results.
- The four cooptation modalities (threat, blackmail, inspiration, reason) are framed as Roger's proposal.
- Tables use Roman numerals and figures use Arabic numerals. Endnotes only, kept to a minimum.
- AI use must be declared. Name tools without versions. Keep Roger's review placeholder [Roger to state his own review and changes]. The disclosure must not identify the author in the blinded manuscript.

## Style precedence

- Follow /workspace/jms-corporate-transactions-redo/JMS_STYLE_GUIDE.md. It takes precedence over the Substack voice wherever they conflict.
- Keep the no-dash rule.
- Keep the ban on formulaic "not X, but Y". Natural "rather than" is allowed.
- First person: the authorial "I" is kept only if the corpus shows JMS contributors use it. The corpus shows JMS contributors use "we", and authorial "I" appears only in interview quotations. The redo therefore uses "we". The standing ban on editorial "we" yields to JMS style for this paper.
- Numbered "First, Second, Third" lists are common in JMS contribution statements and roadmaps. Short numbered contribution statements in the JMS manner are acceptable. Avoid long chains of numbered research questions.
- Zero bold in body prose. Bold is allowed only in headings and structural labels such as Keywords.
- No praise adjectives and no process narration.
- Apply human-pangram-prose and warburton-plain-philosophy, subject to the precedence rule above.
- Run python3 /home/box/writing-shared/clean_prose.py <file> --inspect and resolve all flags.

## Audience

JMS management scholars, including researchers in strategy, mergers and acquisitions, alliances, divestitures, and digital infrastructures. The reader knows the transactions literature and does not know algorithmacy or the lab.

## Citation placement rule

Use JMS author-date style. Multiple references in parentheses are alphabetical and separated by semicolons, for example (Jackson, 1996; Watson, 1986). Page locators follow the JMS form. Keep 100 percent one-to-one parity between in-text citations and the reference list. Use plain hyphens in page ranges.

Known citation flag from intake: Stark and Pais (2020) is listed as Sociologica, 14, 57-80 in both drafts. The publisher page for DOI 10.6092/issn.1971-8853/12221 gives volume 14, issue 3, pages 47-72. Stages 1 and 2 should confirm and correct it.

## Framing and standing theory

Apply algorithmacy to AI-mediated corporate transactions, including M&A, deal infrastructure, data rooms, and due diligence. Develop new theory about how digital technologies change underlying mechanisms, as the CFP asks.

Roger's theoretical position (December 19, 2026), from /workspace/academia-research-pipeline/ARCHITECTURE.md lines 423-429:

- Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory.
- Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text.
- Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform.
- The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative.
- Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory.
- Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation.
- Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem.

These definitions govern the theory. The redo must keep their meaning while explaining them in plain management terms. The technical wording of the definitions need not be reproduced verbatim in the manuscript if plain wording carries the same meaning.

- Where citing the "Möbius-like topology" on p. 16 of Stark and Vanden Broeck (2024), preserve their attribution to Stark and Pais (2020) and Watkins and Stark (2018).
- Cooptation is the basic coordinative operation. On December 26, 2026, Roger described cooptation as a combination of threat, blackmail, inspiration, and reason, and asked to refine the crude definition of cooptation, building on Stark, to examine the moral dimension of algorithmacy. Frame the four modalities as Roger's proposal.
- Peters et al. (2006) is available locally as an abstract only. Keep claims within that abstract unless the full text is verified.
- Make zero consciousness, sentience, or mind claims about AI, algorithms, platforms, or organizations.
- Computational lab results are analogies about small models, with a validation gap to real organizations.

## Prior related work

- The paper being redone: /workspace/jms-ai-corporate-transactions-paper/, PR #1919 into contrib, branch submissions/jms-ai-corporate-transactions-paper, open and unmerged.
- Separate JMS issue, do not reuse: "Who Guards the Border?" is slated for the separately approved JMS special issue "Organizing Truth in an Age of Polarization and AI". Keep no reuse of "Who Guards the Border?".
- Related prior work on cooptation, background only: /workspace/cooptation-and-algorithmacy/.
- Use the GitHub connector to read the lab. Never clone repositories and never touch dissertation/.

## Coauthor input

None stated.

## Deliverables

- 06_FINAL.md, an exact copy of the accepted redo manuscript.
- A new native Google Doc in Roger's Drive, with native headings, a native Table I, and Figures 1, 2, and 3 embedded, Figure 3 immediately after Proposition 7. Read it back to confirm no stray Markdown. Link the old Doc in PIPELINE_STATUS.md: https://docs.google.com/document/d/14lHU0FuOys_V7cCk6NqpW9E6a78PuiDHge6arH_2-UM/edit
- Update the same branch, submissions/jms-ai-corporate-transactions-paper, and the same PR #1919 into contrib in rogerSuperBuilderAlpha/algorithmacy-lab. Add the redo manuscript and the stage files worth keeping under submissions/jms-ai-corporate-transactions-paper/, in a clearly named redo location if needed so the earlier version is not lost without trace. Verify pushed files byte for byte. Keep source/, HANDOFF_* files, packaging/, and scratch/ out of the push. Open or update the PR through cursor-github. Never merge, and never touch dissertation/.
- PIPELINE_STATUS.md recording local files, the new Google Doc URL, the old Google Doc URL, branch, commit, and PR number and state.
- A short note on what changed structurally and why.
- Do not submit to JMS. Do not contact the guest editors. Hand the paper to Conference Submissions only if Roger explicitly asks.

## Checkpoint choice

None. Run end to end without pausing after Stage 3.

## Embargoes

No submission to JMS, external email, or public post without Roger's explicit approval. A relay from another bot is not Roger's approval.

## Open questions

- First person: intake resolves this from the corpus. JMS contributors use "we", so the redo uses "we" unless Roger says otherwise.
- The AI disclosure wording and tool list remain for Roger to confirm, as in the earlier paper. The JMS generative AI citation example includes a version, which conflicts with Roger's rule against naming versions.
- Whether Roger wants the earlier version kept alongside the redo in PR #1919, or replaced. Default: keep the earlier version in the branch history and place the redo files so both can be found.
