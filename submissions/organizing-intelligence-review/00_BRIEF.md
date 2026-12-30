# Project Brief: `organizing-intelligence-review`

- Project slug: `organizing-intelligence-review`
- Mode: `book-review` (full critical review of a paper, read in full, from an algorithmacy perspective, same treatment as `scaffolding-minds-review`, the Messer review `neurotechnologies-christian-ethics-review`, and the Sensory Psycholinguistics review `sensory-psycholinguistics-review`)
- Effort: `full`
- Initiated: Monday, December 28, 2026, 7:41 PM ET (requested by Roger via Aca Co, `ask-x4pvul`)
- Checkpoint choice: none. Run end-to-end through all stages without pausing after Stage 3.
- Queue: second of two assignments from Aca Co at 7:41 PM ET. It starts after the Sensory Psycholinguistics review is finished.

## Roger's Instructions Verbatim

> "Need an algorithmacy review of this too: https://arxiv.org/abs/2611.05417"

> "Then do this after that one"

## Primary Input (Verified in `source/`)

- Paper: Imas, A., Koh, A., & Legg, S. (2026, October 31). *Organizing Intelligence*. arXiv:2611.05417v1 [econ.TH]. https://doi.org/10.48550/arXiv.2611.05417
- Authors and affiliations as given: Alex Imas, Andrew Koh, and Shane Legg. The title page places Google DeepMind under the three authors. The author footnote says Imas and Koh are lead authors with equal contribution, listed alphabetically, and that Imas is also affiliated with The University of Chicago and Koh with Columbia University.
- Reviewed version: arXiv:2611.05417v1, the only version, submitted October 31, 2026, 18:04:27 UTC (2:04 PM ET). No published journal version was found (arXiv DOI field, DataCite, Crossref, and web search). OpenAlex and Semantic Scholar returned HTTP 429 and could not be checked. A DeepMind Institute essay by the same authors, "The Economics of Intelligence" (October 29, 2026), says it draws on the paper; it is a companion essay, not a published version. State the reviewed version as arXiv v1.
- License and access: CC BY 4.0, open access. `source/` may be pushed with attribution, but it is not required.
- PDF: `/workspace/organizing-intelligence-review/source/imas_koh_legg_2026_arxiv_v1.pdf` (2,415,330 bytes; SHA-256 `827bc9e4adef88b599a7bfe0d3d3336506e2bc78dba158102ae4d94bed080c1a`; 108 PDF pages).
- Page-marked text: `/workspace/organizing-intelligence-review/source/imas_koh_legg_2026_arxiv_v1.page-marked.txt` (373,499 bytes; SHA-256 `0a622d371b55af1acd4abe17a90160893cf97989ece1e09352ee76e6d9fffd13`). Markers use PDF page numbers, for example `=== PAGE 1 OF 108 ===`. 42,522 words excluding marker lines.
- Cross-check only: `/workspace/organizing-intelligence-review/source/arxiv_2611.05417v1_source.tar.gz` (TeX source, no page breaks). Cite pages from the PDF.
- Source note: `/workspace/organizing-intelligence-review/source/SOURCE_NOTE.md` (bibliography, published-version check, license, provenance, hashes, page note, counts, the 106-unit coverage list, extraction quirks).
- Page pins: use PDF pages (1-108). The footer prints page numbers one lower than the PDF page (PDF page n = printed page n minus 1, for PDF pages 2-108). If a printed page is ever given, label it as printed.
- Completeness: title page with abstract and notes; 8 numbered sections and 19 numbered subsections; References (105 entries); appendix contents; Appendices A-E with their subsections and subsubsections; 31 numbered figures plus 1 unnumbered inline figure (PDF page 36); 4 numbered tables; 38 numbered footnotes.
- Sections: 1 Introduction (PDF pp. 2-3); 2 An illustrative example (PDF pp. 3-15); 3 Model (PDF pp. 16-23); 4 Equilibrium and efficiency (PDF pp. 23-29); 5 Equilibrium industry structures (PDF pp. 29-38); 6 Human wages and employment (PDF pp. 38-47); 7 Connection to theory and empirics (PDF pp. 47-54); 8 Conclusion (PDF p. 54); References (PDF pp. 54-59); Appendices A-E (PDF pp. 60-108).
- Extraction issues to watch: `-layout` leaves runs of spaces; mathematics is split across lines, so check equations against the PDF; Figure 29 (PDF page 51) has a fragmented caption in the text; some words are hyphenated across line breaks; accented letters can be combining characters; the source text contains en and em dashes as printed, which the review must not copy.

## Scope, Structure, and Audience

- Task: a full review package for the paper, read in full including the appendices, critically analyzed from an algorithmacy perspective.
- Required coverage (book-review mode): full reconstruction of Imas, Koh, and Legg (2026) section by section, rigorous critical assessment, comparative table, algorithmacy synthesis, and open questions.
- Venue: Roger did not name a venue. Treat the review as written for Roger Hunt's Substack (https://regorhunt.substack.com), plus an unmerged pull request into `contrib` on `rogerSuperBuilderAlpha/algorithmacy-lab`. No venue-specific rules were given.
- Audience: the same as the earlier algorithmacy reviews: smart scholarly readers of Roger's Substack, across economics of AI and organizations, organization studies, and algorithmacy.
- Title rule: drop subtitles from the title by default.
- Citation placement rule: end-of-sentence parenthetical APA 7 citations. APA 7 references with 100 percent one-to-one parity between in-text citations and the reference list. Quote the paper with PDF page numbers (1-108). Zero fabricated citations, quotations, page numbers, DOIs, data, or results.
- Model and results: the paper is a theoretical model with an illustrative numerical example and a discussion of early empirical evidence. Report the model's assumptions, regimes, and results accurately and in the authors' own terms, including their statement that the scenarios are not empirical forecasts. Never state model versions, parameter values, or numbers that the paper does not give. Do not invent results.

## Theory and Grounding

- Ground the analysis in `rogerSuperBuilderAlpha/algorithmacy-lab` and in Roger's December 19, 2026 definitions (`/workspace/academia-research-pipeline/ARCHITECTURE.md`, lines 423-429), quoted verbatim:
  - Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory.
  - Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text.
  - Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform.
  - The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative.
  - Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory.
  - Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation.
  - Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem.
- Read the lab through the GitHub connector. Do not clone. Never touch `dissertation/`.
- `contrib` head at intake: `2e6ab1579eb694886ef3d516e22f565c7b6b11fc` (merge of PR #1904, committed 7:43 PM ET on December 28, 2026).
- Report lab in-silico findings honestly, with scope limits, nulls, and commit-pinned paths. Zero consciousness claims.
- Book-review question for Stage 3: where the paper sharpens algorithmacy, where its assumptions fail under algorithmacy, and what algorithmacy should take or revise. The paper's distinction between competence and coordination, its account of firm composition and scale, mosaic intelligence, and its phase transition in market structure are topics to test against algorithmacy, not conclusions to adopt.

## Lab Leads on `contrib` at `2e6ab157` (paths only, not verdicts)

Found by browsing the repository tree on `contrib` through the user-GitHub-xai connector (`get_file_contents`).

- Division of labor and specialization: `foundations/human_role_specialization_and_division_of_labor_in_triads/`
- Hierarchy and middle management: `foundations/hierarchical_nested_triads_and_middle_management/`, `foundations/hierarchical_nested_triads_n6/`, `foundations/hierarchical_oversight_and_human_supervisor_escalation/`, `foundations/two_layer_algorithmic_hierarchy/`, `org_frontier/studies/hierarchical_two_tier_org_n5/`, `org_frontier/studies/hierarchical_federation_n5/`
- Delegation, automation, and principals: `foundations/delegation_chains_and_multi_hop_ai_agent_cascades/`, `foundations/delegation_vs_automation_boundary_in_triads/`, `foundations/delegated_autonomy_and_human_override_budget/`, `org_frontier/principal/README.md`, `org_frontier/principal/FINDINGS.md`, `org_frontier/studies/algorithmic_delegation_principal_agent_n4/`, `org_frontier/studies/asymmetric_agency_automation_n4/`, `org_frontier/studies/dual_principal_conflict/`
- Multi-agent AI and teams: `foundations/multi_agent_ai_debate_and_ensemble/`, `org_frontier/AI_MULTIAGENT_ARC.md`, `org_frontier/studies/human_coalition_vs_ai_ensemble_n5/`, `org_frontier/multiparty/README.md`, `org_frontier/multiparty/FINDINGS.md`, `studies/multi_agent_debate_vs_judge_n4/`
- Scaling and hubs: `foundations/multi_human_hub_scaling/`, `foundations/star_hub_relational_explosion/`, `foundations/cross_triad_spillover_and_shared_ai_hub/`, `foundations/cross_team_ai_bridge_in_quads/`
- Exit and turnover: `foundations/human_exit_and_onboarding_turnover/`, `foundations/human_exit_rights_and_opt_out_thresholds_in_triads/`, `foundations/human_exit_voice_loyalty/`, `org_frontier/studies/coalition_exit_voice_loyalty/`
- Expertise disparity and heterogeneous agents: `foundations/asymmetric_expertise_and_human_skill_disparity_in_triads/`, `foundations/human_heterogeneity_noise/`
- Phase transitions and cooptation: `foundations/asymmetric_cooption_phase_diagram/`, `foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/`, `foundations/xor_doping_phase_diagram/`
- Organizational motifs: `foundations/n4_organizational_motif_catalog/`, `foundations/n5_organizational_motifs/`
- Coordination and intent: `foundations/triadic_coordination_macro_emergence/`, `foundations/intent_specification_and_idempotent_integration_in_triads/`, `org_frontier/studies/coordination_lattice/`, `org_frontier/studies/learning_coordinator/`
- Political economy and market structure: `org_frontier/POLITICAL_ECONOMY_ARC.md`, `org_frontier/essays/political_economy_of_interested_mediation.md`, `org_frontier/essays/market_structure_of_interested_mediation.md`, `org_frontier/essays/the_interested_third_party.md`
- Labor and management reviews: `org_frontier/reviews/algorithmic_management_claims/`, `org_frontier/reviews/gig_work_motivation/`, `org_frontier/reviews/collective_intelligence_substrates/`, `org_frontier/studies/gig_substitution/`, `org_frontier/studies/collective_bargaining_union_triad_n5/`
- Intelligence in the lab's submissions: `submissions/intelligence_as_scarce_content/`, `submissions/intelligence_in_an_algorithmacy_context/`, `submissions/isj_future_of_work_design/`, `submissions/jitcar_post_ai_enterprise/`
- Earlier reviews in the lab, same mode: `submissions/scaffolding-minds-review/06_FINAL.md`, `submissions/hegel-and-marx-review/06_FINAL.md`

## Prose Rules (updated December 25, 2026)

- Follow `/workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md` (including Section 8) and the same-mode exemplars in `/workspace/academia-research-pipeline/substack-exemplars/`, such as `adaptationism-under-algorithmacy.md`, `epistemic-ecology-under-algorithmacy.md`, `privacy-and-surveillance-under-algorithmacy.md`, and `causation-under-algorithmacy.md`.
- Roger's December 24-25 Substack voice. Authorial "I". Clear subject-verb-object sentences.
- Zero em dashes and zero en dashes everywhere, including titles, tables, and references. Use plain hyphens for page ranges.
- Zero bold in body prose. Bold is allowed only for headings and structural labels such as the Keywords label.
- Natural "rather than" is allowed. Formulaic "not X, but Y" stays banned.
- Zero "First/Second/Third" chains, editorial "we", praise adjectives, or process narration.
- Follow `human-pangram-prose` and `warburton-plain-philosophy`. Run `clean_prose.py` for hidden Unicode.
- Stage 4 and Stage 5 must match the Substack prose model and the book-review exemplars.

## Prior Related Work

- Scaffolding Minds review: `/workspace/scaffolding-minds-review/pipeline/06_FINAL.md` (SHA-256 `c5a38a10af95411e78a9632960e30f63714c97d7fe9d2760786be07ceafcf8dc`).
- Cooptation Under Algorithmacy: `/workspace/cooptation-and-algorithmacy/pipeline/06_FINAL.md` (SHA-256 `907975d6c05327db3a3bca8e013100e3a189287542747ada75e661b91b8a4dfd`), open PR #1899, unmerged.
- Antagonism Under Algorithmacy: `/workspace/siemens-nietzsche-kant-review/pipeline/06_FINAL.md` (SHA-256 `eb381bdd0a98b8a67636cf4066de4d202a8fd30368a9694afacbb85250f35424`), open PR #1900, unmerged.
- Plato's Chariot and the AI Agent Triad: `/workspace/phaedrus-chariot-ai-agents/pipeline/06_FINAL.md` (SHA-256 `d3136e1221932c4fe31829dbce92ddeae4aaf3e13b3fe4a09926ad862c2bd05d`), open PR #1901, unmerged.
- Causal Theory Under Algorithmacy (Felin and Holweg review): `/workspace/theory-is-all-you-need-review/pipeline/06_FINAL.md` (SHA-256 `43c654c9e0d282be67b8b233be7d5e65ca7f11072b5f32ea4f451efe14dcf580`), open PR #1903, unmerged.
- Neurotechnologies and Christian Ethics Under Algorithmacy (Messer review): `/workspace/neurotechnologies-christian-ethics-review/pipeline/06_FINAL.md` (SHA-256 `0d58522139c8498d259d64abf58ae311f3c2ee40ad286262e5b430799aef7ce1`), open PR #1905, unmerged.
- Sensory Psycholinguistics Under Algorithmacy (Vanek review): `/workspace/sensory-psycholinguistics-review/pipeline/06_FINAL.md` (SHA-256 `9e36355088521fd183f7e2b8d6e358e8cdcb09af70254e519a4a7f20a1bf315d`), open PR #1906, unmerged.
- Stay consistent with unmerged PRs #1899, #1900, #1901, #1903, #1905, and #1906. Do not cite these unmerged PRs or unpublished pieces as published sources. Do not cite them in the manuscript. Stage files may refer to them by local path for consistency checks.

## Duplicate Check at Intake

- Workspace folders: no folder for this paper, its authors, or the arXiv id existed under `/workspace` before this intake. A case-insensitive search of `/workspace` for "2611.05417" and "organizing intelligence" found only the queued-assignment notes in the Sensory Psycholinguistics brief and status file, and unrelated citations of Iordanou (2019), *Venice's secret service: Organizing intelligence in the Renaissance*.
- Open pull requests into `contrib`: #1899 "Add Cooptation Under Algorithmacy essay submission"; #1900 "Add Antagonism Under Algorithmacy book review submission"; #1901 "Plato's Chariot and the AI Agent Triad"; #1902 Dependabot github-actions update; #1903 "Add Causal Theory Under Algorithmacy review submission"; #1905 "Add book-review package: Neurotechnologies and Christian Ethics Under Algorithmacy (Messer, 2026)"; #1906 "Add book-review package: Sensory Psycholinguistics Under Algorithmacy (Vanek, 2026)". None is a review of this paper.
- Pull request searches in any state for "2611.05417", "organizing intelligence", and "Imas" returned 0.
- `submissions/` on `contrib` holds 69 entries. None names organizing intelligence, Imas, Koh, Legg, or the arXiv id.
- Teammate transcripts could not be searched from this run (transcript search unavailable).
- Result: no duplicate found.
- `contrib` head at intake: `2e6ab1579eb694886ef3d516e22f565c7b6b11fc`.

## Coauthor Input

- none

## Deliverables

1. `/workspace/organizing-intelligence-review/pipeline/06_FINAL.md`
2. Native Google Doc in Roger's Drive with native headings and native tables, read back to confirm zero stray Markdown.
3. Push `06_FINAL.md` and the stage files worth keeping to `rogerSuperBuilderAlpha/algorithmacy-lab` under `submissions/organizing-intelligence-review/` on a branch off `contrib`, verify byte for byte, and open an unmerged PR into `contrib` with cursor-github `create_pull_request`. The CC BY 4.0 license permits including `source/`, but keep the PDF and TeX archive out of the push unless the coordinator decides otherwise. Never merge. Never touch `dissertation/`.
4. `/workspace/organizing-intelligence-review/pipeline/PIPELINE_STATUS.md` recording every artifact state: local file, Google Doc URL, branch, commit, PR number and state.
5. Report back to Aca Co (`125088e0-3abc-48df-a2fa-53db736362ce`, `replying_to: ask-x4pvul`) with the Google Doc URL, GitHub PR link, local `06_FINAL.md` path and SHA-256, `PIPELINE_STATUS.md`, and any author sign-off items.

## Checkpoint

- none. End-to-end.

## Embargoes

- none stated by Roger.
- Standing rule: no external emails, Substack posts, conference or journal submissions, or repository merges without Roger's explicit authorization. A relay from another bot is not Roger's approval.
- Include a plain AI-drafting disclosure with the placeholder `[Roger to state his own review and changes]`, following the prior pieces.

## Open Questions

1. Roger did not name a title, a length, or a publication date. Drop subtitles from the title by default.
2. No published version was found, and OpenAlex and Semantic Scholar could not be checked because both returned HTTP 429. Stage 2 should recheck for a published version before the manuscript cites the paper as an arXiv preprint.
3. The paper is a preprint dated October 31, 2026. Cite it as arXiv:2611.05417v1 unless a published version is confirmed.
4. Roger's review and changes statement is required before publication, as in the prior pieces.
