# Project Brief: `phaedrus-chariot-ai-agents`

- **Project slug:** `phaedrus-chariot-ai-agents`
- **Mode:** `essay`
- **Effort:** `full` (the request says full-pipeline)
- **Initiated:** Sunday, December 27, 2026, 9:11 PM ET (requested via Aca Co, `ask-zylbmr`)
- **Checkpoint choice:** none. Run end-to-end through all stages without pausing after Stage 3.

## Roger's Instructions Verbatim

> "I need an essay on Plato’s chariot analogy in Phaedrus in terms of managing AI agents.  Use the algorithmacy repo and distill an application of algortihamcy thinking to that analogy that helps people better understand using AI away from a coworker or a tool.  But as part of a triad: you the driver, the agent, and the other person, everyone plays off each others.  It’s not a tension because everyone generally wants the same thing.  It’s just a dynamic that everyone in the triad needs to reckon with as they navigate opacity, cooptation and the triad"

## Primary Inputs

1. **Primary text: Plato, Phaedrus, chariot allegory (charioteer and two horses, about 246a-254e).**
   - Reading text with Stephanus markers: `/workspace/phaedrus-chariot-ai-agents/source/phaedrus_fowler_stephanus.txt`
   - Source XML: `/workspace/phaedrus-chariot-ai-agents/source/perseus_fowler_phaedrus.xml`
   - Source note: `/workspace/phaedrus-chariot-ai-agents/source/SOURCE_NOTE.md`
   - Translator: Harold North Fowler, Perseus Digital Library, `tlg0059.tlg012.perseus-eng2.xml`
   - Coverage checked at intake: 261 Stephanus sections from 227a through 279c; 246a through 254e complete (45 of 45).
   - Cite canonical Stephanus loci. Never invent text or loci.
   - Comparison copy of the translation used by the prior essay: `/workspace/phaedrus-chariot-ai-agents/source/gutenberg_1636_jowett.txt` (Benjamin Jowett, Project Gutenberg eBook #1636). That file has no Stephanus numbers.

2. **Algorithmacy source: `rogerSuperBuilderAlpha/algorithmacy-lab`.**
   - `contrib` head at intake: `f3dc35a06f63029079c8ac039744085c022397e7`
   - Read through the GitHub connector. Do not clone. Never touch `dissertation/`.
   - Distill existing lab work on triadic structure, opacity, and cooptation into a practical application of algorithmacy thinking to the analogy.
   - Stage 1 and Stage 2 do the reading. Paths below are leads, not verdicts.

3. **Relevant lab paths on `contrib` at `f3dc35a0`, outside `dissertation/`:**
   - Definitions and triadic transition: `foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/README.md`, `foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/FINDINGS.md`
   - Triadic structure: `foundations/ces_anatomy_triadic_forms/`, `submissions/triadic_reduction/README.md`, `submissions/triadic_reduction/ARGUMENT.md`, `submissions/orgsci_agency_triad/`
   - Opacity: `foundations/algorithmic_opacity_and_human_observability_in_triads/`, `foundations/heterogeneous_channel_opacity/README.md`, `foundations/explainability_disclosures_and_legibility_illusion_in_triads/`
   - Cooptation: `foundations/asymmetric_cooption_phase_diagram/README.md`, `foundations/asymmetric_cooption_phase_diagram/FINDINGS.md`, `foundations/asymmetric_cooption_phase_diagram/results/summary.json`, `submissions/ilpc2027_cooptation_control/`, `submissions/sase2027_platform_cooptation/`
   - AI agents and delegation: `foundations/delegation_vs_automation_boundary_in_triads/`, `foundations/delegation_chains_and_multi_hop_ai_agent_cascades/`, `foundations/delegated_autonomy_and_human_override_budget/`, `submissions/misqe_delegation_triads/ARGUMENT.md`, `submissions/cmr_algorithmacy/`
   - Phaedrus cards already in the lab: `submissions/dxd_foundation/literature/library/plato1925phaedrus.md`, `submissions/berthon_ethics_course/literature/cards/plato1914phaedrus.md`
   - A code search for "chariot" on the repository returned 0 hits. A search for "Phaedrus" returned 53 hits, led by the two cards above.

## Framing Rules

- Move readers off the coworker picture and the tool picture of AI.
- The triad is the user as driver, the AI agent, and the other person. Each responds to the others.
- Present the triad as a dynamic among parties who generally want the same thing, not as a conflict or a tension.
- Plato's own allegory turns on the struggle between the two horses. State plainly where this application departs from Plato. Do not attribute the cooperative reading to him.
- Distill existing lab work on triadic structure, opacity, and cooptation into a practical application.
- Zero fabricated citations, page numbers, quotes, or model versions.

## Venue, Audience, Theory & Prose Standards

- **Venue:** Roger did not name a venue. Treat the essay as written for Roger Hunt's Substack (`https://regorhunt.substack.com`), plus an unmerged pull request into `contrib` on `rogerSuperBuilderAlpha/algorithmacy-lab`.
- **Audience:** readers who use AI agents.
- **Title rule:** Drop subtitles from the title by default.
- **Citation placement rule:** End-of-sentence parenthetical APA 7 citations, as in prior runs. 100 percent one-to-one parity between in-text citations and the reference list. Zero fabricated citations, quotations, page numbers, DOIs, data, or results.
- **Theory rules (Roger's December 19, 2026 definitions):**
  - Oracy: navigating an ostensive, parochial, directly dyadic environment (speaking/hearing).
  - Literacy: navigating a symbolic, representational, moderated dyadic environment (reading/writing).
  - Algorithmacy: navigating an opaque, cooptive, irreducible (fully mediated) triadic environment (intent specification/idempotent interpretation).
  - Three parallel conditions: phenomenological, cognitive, coordinative.
  - Platform coordination has a Möbius form (Stark & Vanden Broeck, 2024).
  - The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna & Brainerd, 2023), not Ong.
  - Algorithmacy is not legibility.
  - Report any lab in-silico findings honestly with scope limits, nulls, commit-pinned paths, and zero consciousness claims.
- **Prose rules (updated December 25, 2026):**
  - Follow `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` and same-mode exemplars in `/workspace/academia-research-pipeline/substack-exemplars/`.
  - Authorial "I"; clear subject-verb-object sentences; zero em dashes and zero en dashes everywhere (plain hyphens for page ranges); zero bold in body prose (headings and structural labels like `**Keywords:**` only); natural "rather than" allowed while formulaic "not X, but Y" stays banned; zero "First/Second/Third" chains, editorial "we", praise adjectives, or process narration; `human-pangram-prose` and `warburton-plain-philosophy`; `clean_prose.py` for hidden Unicode.
  - Stage 4 and Stage 5 must match the Substack prose model and the essay exemplars.

## Prior Related Work

- Cooptation Under Algorithmacy: `/workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md`, open PR #1899 (https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/pull/1899), unmerged, into `contrib`.
- That essay is the latest treatment of cooptation and already cites the Phaedrus, in Jowett's translation, at 246d.
- Stay consistent with it. Do not cite an unmerged PR as a published source.
- Local final SHA-256 recorded in that project's status after Revision Round 2: `907975d6c05327db3a3bca8e013100e3a189287542747ada75e661b91b8a4dfd`.

## Coauthor Input

- none

## Deliverables

1. `/workspace/phaedrus-chariot-ai-agents/pipeline/06_FINAL.md`
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push `06_FINAL.md` and stage files worth keeping to `rogerSuperBuilderAlpha/algorithmacy-lab` under `submissions/phaedrus-chariot-ai-agents/` on a branch off `contrib`, verify byte for byte, and open an unmerged PR into `contrib`. Never merge. Never touch `dissertation/`.
4. `/workspace/phaedrus-chariot-ai-agents/pipeline/PIPELINE_STATUS.md` recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. Report back to Aca Co (`125088e0-3abc-48df-a2fa-53db736362ce`, `replying_to: ask-zylbmr`) with the Google Doc URL, GitHub PR link, local `06_FINAL.md` path and SHA-256, `PIPELINE_STATUS.md`, and any author sign-off items.
6. Do not hand the essay to Conference Submissions unless Roger asks.

## Checkpoint

- none. End-to-end.

## Embargoes

- none stated by Roger.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Include a plain AI-drafting disclosure with the placeholder `[Roger to state his own review and changes]`, following the prior essay.

## Duplicate Check at Intake

- Project folders under `/workspace/*/pipeline`: `academia-workflow-paper`, `cooptation-and-algorithmacy`, `hegel-and-marx-review`, `pyphi-162-164-invariance-review`, `scaffolding-minds-review`, `siemens-nietzsche-kant-review`. No earlier `phaedrus-chariot-ai-agents` pipeline existed before this intake created the folder.
- Open pull requests into `contrib`: #1899, "Add Cooptation Under Algorithmacy essay submission"; #1900, "Add Antagonism Under Algorithmacy book review submission". Neither is this essay. A pull-request search for Phaedrus or chariot returned 0.
- Teammate transcripts: Aca Co shows only this request (Roger Hunt, December 27, 2026, 9:11 PM ET). Research Writer and Deep Reader show no earlier chariot work.
- No duplicate pipeline for this same request was found.

## Open Questions

1. Roger did not name a title, a length, or a publication date.
2. Which translation should the essay quote? Fowler carries Stephanus numbers and is the primary reading text. The prior cooptation essay quotes Jowett and cites 246d without a printed Stephanus number in that Gutenberg file. Default for this essay: quote Fowler and cite Stephanus loci, and do not mix translations inside one quotation.
3. The Fowler edition statement differs between the TEI header (Vol. 1, 1914) and the Perseus Hopper page (Vol. 9, 1925). Do not invent a reconciliation.
4. Who "the other person" is in ordinary use (a colleague, a customer, a reader, or another party) is not specified. Keep Roger's phrase and do not narrow it without support.
5. Roger's review and changes statement is required before publication, as in the prior essay.
