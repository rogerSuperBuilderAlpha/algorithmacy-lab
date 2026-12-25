# Stage 1 Deconstruction: PyPhi 2.0 and IIT 4.0 Issues 162 and 164

Project: `pyphi-162-164-invariance-review`. Mode: `paper`. Effort: `standard`. Stage: 1, Deep Reader.
Prepared Friday, December 25, 2026 (ET).

Reading rule for this file. SOURCE marks a paraphrase pinned to an item, comment, or file. QUOTE marks verbatim text. LAB marks an `algorithmacy-lab` path. INFERENCE marks a reading by Stage 1 that later stages must test. PROPOSAL marks a suggested next step. GitHub timestamps are given as GitHub returned them, in UTC with a Z suffix, followed by the ET conversion. This stage reconstructs the exchange. It does not judge it.

## 1. Bibliographic and source record

### 1.1 Primary GitHub items on `wmayner/pyphi`

| item | URL | title (verbatim) | author | state | created (UTC / ET) | updated (UTC / ET) | comments |
|---|---|---|---|---|---|---|---|
| Issue 162 | https://github.com/wmayner/pyphi/issues/162 | Renaming one unit's states can turn φ_s > 0 into a null SIA (`NONUNIQUE_SYSTEM_STATE`) | rogerSuperBuilderAlpha | open | 2026-12-24T01:36:26Z / Dec 23, 8:36 PM ET | 2026-12-25T03:29:51Z / Dec 24, 10:29 PM ET | 1 |
| Issue 164 | https://github.com/wmayner/pyphi/issues/164 | At φ_s = 0, structure Φ can depend on whether the true connectivity matrix is passed | rogerSuperBuilderAlpha | open | 2026-12-24T01:36:28Z / Dec 23, 8:36 PM ET | 2026-12-25T03:29:58Z / Dec 24, 10:29 PM ET | 1 |
| Issue 163 | https://github.com/wmayner/pyphi/issues/163 | At φ_s = 0, structure Φ can depend on the order in which units are listed | rogerSuperBuilderAlpha | closed, completed, 2026-12-25T04:43:19Z / Dec 24, 11:43 PM ET | 2026-12-24T01:36:27Z / Dec 23, 8:36 PM ET | 2026-12-25T04:43:37Z / Dec 24, 11:43 PM ET | 2 |
| PR 169 | https://github.com/wmayner/pyphi/pull/169 | Choose the reported state at φ_s = 0 independently of unit order | rogerSuperBuilderAlpha | closed, merged 2026-12-25T04:43:20Z / Dec 24, 11:43 PM ET; merge commit `f387bb9f2e6ac69aecbeb0c0ebf728470f28aef3` | 2026-12-24T17:39:24Z / Dec 24, 12:39 PM ET | 2026-12-25T04:43:36Z / Dec 24, 11:43 PM ET | 3 conversation comments, 0 reviews, 0 inline review comments |
| PR 171 | https://github.com/wmayner/pyphi/pull/171 | Stabilize diagnostic Φ across unit orders and architectures and speed up exact comparisons | wmayner | closed, merged 2026-12-25T04:43:18Z / Dec 24, 11:43 PM ET; merge commit `21b3f0d21e130517d3e14fa15d5b4ace2ac17ed6` | 2026-12-25T04:20:44Z / Dec 24, 11:20 PM ET | 2026-12-25T04:43:18Z / Dec 24, 11:43 PM ET | 1 conversation comment, 0 reviews, 0 inline review comments |

SOURCE. PR 169 head: fork `rogerSuperBuilderAlpha/pyphi`, branch `fix/zero-phi-state-unit-order`, head SHA `b3c288dcfda41573f7a987de103ab0e6b45f3a5c`; base `main` at `edbc1750c5015057af355294f7ba4c4d908611f6`; 4 commits, 12 changed files, 466 additions, 55 deletions.
SOURCE. PR 171 head: `wmayner/pyphi`, branch `fix/163-143-41`, head SHA `20671b09b66e53f930355ed422722de24cc3f3e6`; base `main` at `a553705bbcbb04ba310b384681c0425fb45954d4`; 8 commits, 27 changed files, 766 additions, 149 deletions.

### 1.2 Upstream commits

| short SHA | full SHA | author | date (UTC / ET) | subject (verbatim) |
|---|---|---|---|---|
| `07793e66` | `07793e66fbf3d200e4a05bd84daab8b7dc0250ca` | (parent of `d45af8cd`) | not separately fetched | the commit the three issues name as `main` |
| `d45af8cd` | `d45af8cdba87ae1fd3ebe722c3d57f110bd007f5` | rogerSuperBuilderAlpha | 2026-12-24T00:41:16Z / Dec 23, 7:41 PM ET | Choose the state at zero φ_s from the system's own dynamics |
| `94f7a3b4` | `94f7a3b408676a416309c1aa07dbc3cf1d5e8ce4` | rogerSuperBuilderAlpha | 2026-12-24T00:41:16Z / Dec 23, 7:41 PM ET | Update the iit3_2014_fig5b golden, which depended on unit order |
| `edbc1750` | `edbc1750c5015057af355294f7ba4c4d908611f6` | wmayner | 2026-12-25T02:40:43Z / Dec 24, 9:40 PM ET | Bound exact purview extensions without losing ties or runner-up margins |
| `56872f7b` | `56872f7ba340cbfe221b4e8e4cb3e78a5035d899` | cursoragent | 2026-12-25T03:50:42Z / Dec 24, 10:50 PM ET | Merge origin/main into fix/zero-phi-state-unit-order |
| `a553705b` | `a553705bbcbb04ba310b384681c0425fb45954d4` | wmayner | 2026-12-25T03:52:53Z / Dec 24, 10:52 PM ET | Report omitted grain candidates and verify the 2.0 branch on all platforms (#170) |
| `b3c288dc` | `b3c288dcfda41573f7a987de103ab0e6b45f3a5c` | cursoragent, coauthored by Roger Hunt | 2026-12-25T03:55:48Z / Dec 24, 10:55 PM ET | fix: share diagnostic state choice and flag unresolved relabeling fallbacks |
| `f387bb9f` | `f387bb9f2e6ac69aecbeb0c0ebf728470f28aef3` | wmayner | 2026-12-25T04:04:55Z / Dec 24, 11:04 PM ET | Merge #169 to make diagnostic state selection consistent under unit relabeling |
| `21b3f0d2` | `21b3f0d21e130517d3e14fa15d5b4ace2ac17ed6` | wmayner | 2026-12-25T04:43:17Z / Dec 24, 11:43 PM ET | Stabilize diagnostic Φ and big-endian transport, and accelerate exact comparisons (#171) |
| `ce6ca31e` | `ce6ca31e18e84a300244b95d2c496ab84f32ef03` | wmayner | 2026-12-25T07:10:45Z / Dec 25, 2:10 AM ET | Collect branch coverage with Python 3.14 and keep uv on the CI matrix interpreter (#174) |

SOURCE. `ce6ca31e` was the tip of `wmayner/pyphi` `main` when the 40 most recent commits were listed on December 25, 2026. The full SHA of `07793e66` is taken from the Codecov comment on PR 169, which links `07793e66fbf3d200e4a05bd84daab8b7dc0250ca`, and from the parent list of `d45af8cd`.

### 1.3 Referenced code and documentation on `wmayner/pyphi`

Read at `07793e66` (the issues' commit), `edbc1750` (Mayner's reproduction commit), and `ce6ca31e` (current `main` and the lab pin in PR 1893), unless noted.

| path | why it bears | refs read |
|---|---|---|
| `pyphi/models/explanation.py` | defines `NullResultReason.NONUNIQUE_SYSTEM_STATE` and its explanation text | 3 |
| `pyphi/formalism/iit4/__init__.py` | `_resolve_pair_sias`, `_escalate_state_tie_to_composition`, `pre_specificity_phi`, `diagnostic_system_state` | 3 |
| `pyphi/automorphism.py` | `are_structures_isomorphic`, `structure_signature`, `_distinction_record`, `canonical_state_pair` | 3 |
| `pyphi/campaign/collector.py` | `_assemble_without_sia` | 3 |
| `pyphi/core/repertoire_algebra.py` | `potential_purviews`, `reachable_units` | `ce6ca31e` |
| `pyphi/formalism/iit4/_dependence.py` | `candidate_purviews` | `ce6ca31e` |
| `pyphi/formalism/iit4/_effect_purviews.py`, `pyphi/formalism/iit4/_cause_purviews.py` | effect and cause repertoire helpers; no connectivity filter found in them | 3 |
| `pyphi/connectivity.py` | connectivity predicates | 3 |
| `pyphi/substrate.py` | `_build_cm`, the default when `cm` is omitted | `ce6ca31e` |
| `pyphi/system.py` | `proper_cm`, `proper_effect_marginal` | `ce6ca31e` |
| `pyphi/mcp/server.py` | connectivity statement in the MCP server | `ce6ca31e` |
| `docs/howto/tie-breaking.md` | postulate ladder, extrinsic tie, presentational choice | 3 |
| `docs/theory/macro-units.md` | complement mappings and swapped macro state labels | 3 |
| `docs/conventions.md` | connectivity conventions, unused connections | 3 |
| `docs/howto/build-substrate.md` | "always correct and only slower", and the later exception | 3 |
| `pyphi/mcp/content/gotchas.md` | "A matrix with extra connections is harmless." | 3 |
| `docs/theory/intrinsic-information.md` | structure at φ_s = 0 "remains available for analysis and comparison" | 3 |
| `CHANGELOG.md` | invariance statement for zero φ_s | 3 |

### 1.4 `algorithmacy-lab` corpus

See section 8 for every path and ref.

## 2. Coverage log

| source | parts | read | count |
|---|---|---|---|
| Issue 162 | body (Summary, Smallest case found, Script, Output, Why it happens, Question, How we found it, Provenance) and comment 8054707035 | all | 1 of 1 comments |
| Issue 164 | body (Summary, Example 1, Example 2, What the documentation says, How we found it, Provenance) and comment 8054709396 | all | 1 of 1 comments |
| Issue 163 | body (Summary, Case 1, Case 2, Case 3, What the documentation says, How we found it, Provenance) and comments 8054708187, 8056213955 | all | 2 of 2 comments |
| PR 169 | body, 3 conversation comments (8041582511 codecov, 8054710646 wmayner, 8056213676 wmayner), 4 commits, 12 changed files and their diffs | all | 3 of 3 comments, 4 of 4 commits, 12 of 12 files; 0 reviews and 0 inline review comments exist |
| PR 171 | body, 1 conversation comment (8055995371 codecov), 8 commits, 27 changed files and their diffs | all | 1 of 1 comments, 8 of 8 commits, 27 of 27 files; 0 reviews and 0 inline review comments exist |
| Five items | | all | 5 of 5 GitHub items read |
| Referenced upstream code and docs | 18 paths in section 1.3 | all | 18 paths |
| `algorithmacy-lab` | core entry docs, PR 1893, and related studies and reviews | see section 8 | 20 paths plus PR 1893 metadata, commits, and file list |

SOURCE. The golden fixture `test/data/phi_structure/iit3_2014_fig5b.json` is one long JSON line. Its diff was read for the changed fields described in commit `94f7a3b4`, not decoded field by field. The 15 PR 171 files that PR 169 does not touch were scanned in full for references to issues 162, 163, and 164, purview eligibility, `NONUNIQUE`, state alphabets, and connectivity; none of them mentions those topics except the `ROADMAP.md` note on issue 163.

Local inputs read: `/workspace/pyphi-162-164-invariance-review/pipeline/00_BRIEF.md`, `/workspace/pyphi-162-164-invariance-review/pipeline/PIPELINE_STATUS.md`, and `/workspace/academia-research-pipeline/ARCHITECTURE.md` sections 4 and 5.2. There is no `source/` folder and no page marked text, because the primary sources are GitHub items. Pins therefore use comment IDs, commit SHAs, and line numbers instead of pages.

## 3. Structural reading

### 3.1 Classification

SOURCE. The corpus is a technical exchange on the upstream PyPhi repository between one reporter, `rogerSuperBuilderAlpha`, and the repository owner, `wmayner` (Will Mayner). It has three issue reports filed within two seconds of each other on December 24, 2026 UTC, and two pull requests. Automated codecov comments appear on both pull requests. No other human participant commented.

### 3.2 What the exchange is about as a whole

INFERENCE. The exchange asks whether PyPhi 2.0 reports the same result for descriptions that represent the same system, and which changes of description count as the same system. Three changes of description are at issue. Issue 163 concerns the order in which units are listed. Issue 162 concerns swapping the two state names of one unit. Issue 164 concerns whether the true connectivity matrix is passed or omitted, and whether an unused connection is declared. The first was resolved by merged code. The second is open and referred to the IIT authors. The third is partly resolved and partly open.

### 3.3 Outline in order

Issue 162, body, by rogerSuperBuilderAlpha.
1. Summary. Swapping the names of one unit's two states describes the same system, yet `analyze(..., compute="sia")` can return positive φ_s under one naming and a null SIA with reason `NONUNIQUE_SYSTEM_STATE` under the other, on `main` at `07793e66`.
2. Smallest case found. Two units, each the XOR of both, in state (1, 1); the renamed system has state (0, 1). A table gives three preset and noise combinations.
3. Script and output, in collapsed blocks. Version printed: `2.0.0rc5.dev246+g07793e66`.
4. Why it happens, as far as use shows. Both versions have two tied cause states. In the original they are exchanged by swapping A with B; after renaming they are not exchanged by any reordering of units. The section cites `docs/howto/tie-breaking.md` and `docs/theory/macro-units.md`.
5. Question. It asks whether the S1 supplement's phrase "actually identical from the intrinsic perspective" should include structures that match after renaming states.
6. How we found it. A census of 16,384 noise free systems under `iit4_2023`.
7. Provenance. Found on 23 December 2026 in `pyphi2_four_party_census` in `rogerSuperBuilderAlpha/algorithmacy-lab`; code and results "not public yet".

Issue 162, comment 8054707035, by wmayner, 2026-12-25T03:29:51Z (Dec 24, 10:29 PM ET). Reports reproduction on `main` at `edbc1750`, adds a noise 1/16 variant, describes the present comparison as permitting a permutation of units, refers the question of allowed local state relabelings to the IIT authors, and leaves the issue open.

Issue 164, body, by rogerSuperBuilderAlpha.
1. Summary. `docs/howto/build-substrate.md` says omitting the connectivity matrix "is always correct and only slower"; passing the true matrix can change `big_phi` up or down, while φ_s was 0 in every case found.
2. Example 1, "a different tied state is used". Three units, A becomes B AND C, B becomes B OR C, C becomes A. Two states. A second system where the true matrix gives the higher value.
3. Example 2, "a tied purview is not listed". A becomes (NOT B) OR C, B becomes NOT A, C is always 0, state (0, 0, 0). Four matrix variants, including unused B→C and unused A→C.
4. What the documentation says. Cites `docs/conventions.md`, `pyphi/mcp/content/gotchas.md`, and `docs/howto/tie-breaking.md`, and suggests a documentation sentence if the presentational reading covers example 1.
5. How we found it. A separate NumPy implementation that uses no connectivity matrix.
6. Provenance. `pyphi2_ties_and_numbering`, not public yet.

Issue 164, comment 8054709396, by wmayner, 2026-12-25T03:29:58Z (Dec 24, 10:29 PM ET). Reports reproducing both mechanisms and checking them with PR 169 applied locally to `edbc1750`. Says the first example then selects the same cause state with and without `cm`. Says the second still changes with an extra A→C entry, needs a separate decision about purview eligibility, and keeps the issue open. Gives interim advice for comparisons.

Issue 163, body, by rogerSuperBuilderAlpha.
1. Summary. When two cause states tie and φ_s = 0, `analyze(...)` can report different `big_phi` depending on unit order, in three situations.
2. Case 1, null SIA. W copies S, S is W XOR C, C is always 0, state W = 0, S = 1, C = 0, true connectivity matrix. Also PyPhi's `iit3_2014_fig5b_system`.
3. Case 2, proper subset under default settings. XOR triad beside an unconnected unit D.
4. Case 3, whole strongly connected noisy system whose state breaks a symmetry of its dynamics.
5. What the documentation says. Quotes `docs/howto/tie-breaking.md`, `CHANGELOG.md`, and `docs/theory/intrinsic-information.md`.
6. How we found it, and provenance (`pyphi2_laws_on_2` and `pyphi2_structure_phi`).

Issue 163, comment 8054708187, by wmayner, 2026-12-25T03:29:55Z (Dec 24, 10:29 PM ET). Confirms on `edbc1750`, reports a local test of PR 169, and keeps the issue open until the representative is consistent across analysis paths.
Issue 163, comment 8056213955, by wmayner, 2026-12-25T04:43:37Z (Dec 24, 11:43 PM ET). Reports the fix on `main` in PR 171 incorporating PR 169, gives a table of rerun values, notes `StateTieFallbackWarning`, and points to issue 164 for the purview eligibility question.

PR 169, body, by rogerSuperBuilderAlpha. Opens "Fixes #163. Addresses part of #164 in code and documents the rest, so #164 can stay open if you want more." Then: The problem; What changed; Please check: two expected values change; Limits; Tests; and a generation note, "Generated with Claude Code".
PR 169, comment 8041582511, codecov, 2026-12-24T17:48:34Z (Dec 24, 12:48 PM ET). Patch coverage 93.47826%.
PR 169, comment 8054710646, wmayner, 2026-12-25T03:30:02Z (Dec 24, 10:30 PM ET). Reports 118 targeted tests passed after resolving an import conflict against `edbc1750`, and asks for two changes before merging: share the diagnostic state with the campaign collector, and signal when the fallback cannot distinguish candidates. Says the second example in issue 164 and the state alphabet question in issue 162 can proceed separately.
PR 169, comment 8056213676, wmayner, 2026-12-25T04:43:36Z (Dec 24, 11:43 PM ET). Says the commits through `b3c288dc` were incorporated in PR 171.

PR 171, body, by wmayner. "Fixes #163. Fixes #41 for 2.0. Continues #143." Sections: Diagnostic state selection; Big-endian support; Numerical performance; Verification.
PR 171, comment 8055995371, codecov, 2026-12-25T04:32:49Z (Dec 24, 11:32 PM ET). Patch coverage 96.90722%.

### 3.4 Problems each item raises or resolves

| item | problem raised | status as the participants leave it |
|---|---|---|
| 162 | Whether a local swap of one unit's state names can change whether a system qualifies as a complex, and whether "intrinsically identical" tied structures include structures that match after renaming states | Open. SOURCE: Mayner leaves it open and refers the question to the IIT authors. |
| 164, example 1 | Whether passing the true connectivity matrix may select a different tied state at φ_s = 0 and so change Φ | SOURCE: PR 169 body says it addresses part of issue 164 in code. Mayner reports the same cause state is selected with and without `cm` after PR 169. |
| 164, example 2 | Whether declaring connectivity may change which effect purviews are eligible to tie, and so change Φ at φ_s = 0 | Open. SOURCE: Mayner says it "needs a separate decision about purview eligibility". |
| 163 | Whether Φ at φ_s = 0 may depend on unit order | Closed as completed through PR 171 incorporating PR 169, with a documented bounded fallback that warns. |
| 169 | Proposed unit order invariant choice of the reported state at φ_s = 0 | Merged into PR 171's branch by `f387bb9f`, and PR 169 itself closed as merged at 04:43:20Z. |
| 171 | Integrates PR 169 and adds big endian and performance work | Merged to `main` as `21b3f0d2`. |

## 4. Interpretive reading: key terms

| term | definition in the participants' or codebase's own words | pin |
|---|---|---|
| `NONUNIQUE_SYSTEM_STATE` | QUOTE: "its tied specified states give different Φ-structures" | `pyphi/models/explanation.py` lines 78 to 79 at `ce6ca31e` (lines 77 to 78 at `07793e66`) |
| `pre_specificity_phi` | QUOTE: "Common φₛ of the tied specified states when state non-uniqueness nullifies the analysis (`NullResultReason.NONUNIQUE_SYSTEM_STATE`)." | `pyphi/formalism/iit4/__init__.py` lines 355 to 357 at `ce6ca31e` |
| extrinsic Φ tie | QUOTE: "A $\Phi$ tie is *extrinsic* when the tied readings' structures are intrinsically identical (isomorphic up to a relabeling of the units)" | `docs/howto/tie-breaking.md` lines 192 to 193 at `ce6ca31e` |
| structure isomorphism | QUOTE: "Whether two cause-effect structures are equal up to a bijection of their node indices." | `pyphi/automorphism.py` lines 995 to 997 at `ce6ca31e` |
| structure signature content | QUOTE: "Each distinction's mechanism, mechanism state, cause and effect purviews with their specified states, and φ values, plus each relation's relata mechanisms and φ." | `pyphi/automorphism.py` lines 726 to 728 at `ce6ca31e` |
| local state alphabet relabeling | QUOTE, issue 162: "Swapping the names of a unit's two states (0 for 1) describes the same system." | issue 162 body |
| unit permutation | QUOTE, Mayner: "The present comparison permits a permutation of units." | issue 162 comment 8054707035 |
| local relabeling combined with unit swap | QUOTE, Mayner: "Swapping two units after recoding just one of them can require swapping the local state labels as well." | issue 162 comment 8054707035 |
| macro state label swap | QUOTE: "A mapping and its complement describe the same unit with its two macro state labels swapped" | `docs/theory/macro-units.md` lines 50 to 51, all three refs |
| φ_s | SOURCE: system integrated information; the issues write it φ_s and the code stores it as `sia.phi` or `a.phi`. The tie breaking page says the specified states of a system "are selected by maximal intrinsic specification (Mayner et al. 2026, Eq. 12)". | `docs/howto/tie-breaking.md` lines 173 to 174 at `ce6ca31e` |
| structure Φ | SOURCE: structure integrated information, reported as `big_phi`. The Composition step compares readings on structure integrated information $\Phi$ (SOURCE, `docs/howto/tie-breaking.md` lines 183 to 185). | `docs/howto/tie-breaking.md` lines 183 to 185 at `ce6ca31e` |
| presentational choice at φ_s = 0 | QUOTE: "the reported state is a canonical representative whose choice is presentational." | `docs/howto/tie-breaking.md` lines 205 to 206 at `ce6ca31e` (at `07793e66` lines 203 to 204 read "a canonical, relabeling-invariant representative whose choice is presentational.") |
| connectivity matrix / `cm` | QUOTE: "`cm[i, j] = 1` when unit `i` is an input to unit `j`" | `docs/howto/build-substrate.md` line 55 |
| omitted `cm` | QUOTE: "if cm is None:" then "cm_array = self._factored_tpm.parents_cm()"; `parents_cm` says "For dense TPMs every entry is 1". | `pyphi/substrate.py` lines 537 to 538; `pyphi/core/tpm/factored.py` lines 1381 to 1382, `ce6ca31e` |
| unused connection | QUOTE: "declaring an unused connection is allowed." | `docs/conventions.md` line 199 |
| purview eligibility | QUOTE: "A purview is a candidate for the maximally irreducible cause (MIC) or effect (MIE) only if it is not trivially reducible. Purviews that are trivially reducible against the (possibly cut) connectivity matrix of this candidate system are filtered out." | `pyphi/core/repertoire_algebra.py` lines 3032 to 3035, `ce6ca31e` |
| reachable units | QUOTE: "Any other unit is isolated from the mechanism, so it cannot belong to an irreducible purview." | `pyphi/core/repertoire_algebra.py` lines 3003 to 3004, `ce6ca31e` |
| reducible system | SOURCE: issue 163 case 1 describes a system that "is not strongly connected" and whose SIA is null with `NO_STRONG_CONNECTIVITY`. Mayner, on issue 164, speaks of "any Φ reported for a reducible system". | issue 163 body; issue 164 comment 8054709396 |
| diagnostic state | QUOTE: "Return the congruence state used when a SIA has no `system_state`." | `pyphi/formalism/iit4/__init__.py` `diagnostic_system_state` docstring, added by PR 169 |
| `StateTieFallbackWarning` | QUOTE: "Tied specified states could not be distinguished after the relabeling cap." | `pyphi/warnings.py`, added by commit `b3c288dc` |
| 5,040 cap | QUOTE: "The most tied relabelings compared when choosing among tied states: every order of seven interchangeable units." | `pyphi/automorphism.py`, `_MAX_TIE_RELABELINGS = 5040`, added by PR 169 |

## 5. Leading propositions and reconstructed arguments

### 5.1 Issue 162, reporter

SOURCE. The reporter states that renaming is a change of description only, and reports that the computed outcome differs: positive φ_s against a null SIA. The explanation offered is conditional: "PyPhi seems to apply the rule as documented." The reporter notes that the documented isomorphism is over units, and that the macro units page treats a mapping and its complement as the same unit with swapped labels. The question is left open: "I can't tell which of the two results is the intended one, but both can't hold for one system." The census claim is that reordering units never changed a system's largest φ_s, while renaming states did for some systems, and that using `pre_specificity_phi` wherever the rule applied removed every difference.

### 5.2 Issue 162, Mayner

SOURCE. Mayner confirms the behavior on `edbc1750` and adds an exactly representable noise level, 1/16. He describes the comparison as one that permits unit permutations, and observes that a unit swap after recoding one unit can require swapping local state labels. He frames the open question as which local state relabelings should be allowed, assigns that question to the IIT authors, and leaves the issue open because the answer changes whether a system qualifies as a complex. He notes that `pre_specificity_phi` helps diagnose the disagreement, and that using it unconditionally "would also bypass the exclusion of genuinely different readings."

### 5.3 Issue 164, reporter

SOURCE. The reporter contrasts the documentation's statement that omitting the matrix is always correct with cases where passing the true matrix changes `big_phi`, only at φ_s = 0. Example 1 attributes the difference to which of two tied cause states is reported. Example 2 attributes it to whether a tied purview is listed: when A→C is declared, {B} and {B, C} tie at φ = 1 and the larger is taken; when it is not declared, {B, C} does not appear among the ties. The reporter notes that declaring an unused connection is allowed and called harmless, and that the tie breaking page calls the state choice at φ_s = 0 presentational. The reporter offers a conditional documentation remedy for example 1.

### 5.4 Issue 164, Mayner

SOURCE. Mayner separates the two mechanisms. After PR 169 applied locally, the first example selects the same cause state with and without `cm`, with Φ about 0.276692 and 1.799123 for the two starting states under both presets. The second example still changes with the extra A→C entry, from 2.330075 to 2.830075, with φ_s zero. He keeps the issue open for a separate decision on purview eligibility and advises using the same connectivity declaration throughout and recording it with any Φ reported for a reducible system.

### 5.5 Issue 163 and the two pull requests

SOURCE. The reporter of issue 163 states that the documentation describes the reported state at φ_s = 0 as a canonical, relabeling invariant representative, and reports three situations where Φ differed by unit order, with φ_s zero throughout. The reporter notes that in all three cases the state used is the first tied one in little endian index order, and that the choice matters when Φ is compared across systems at φ_s = 0.

SOURCE. PR 169 attributes the behavior to three causes: subsets and systems without strong connectivity kept the first tied state in index order; whole systems compared tied states without the current state; and whole systems used the declared connectivity matrix instead of the connections the TPM uses. It introduces `canonical_state_pair`, bounded at 5,040 tied relabelings, and documents that `cm=` can still change Φ at φ_s = 0 because the matrix rules out purviews that could otherwise tie.

SOURCE. Mayner asked for the diagnostic choice to be shared with `_assemble_without_sia` and for unresolved fallbacks to be detectable. Commit `b3c288dc` makes those changes. PR 171 incorporates PR 169 and reports that every order tested gives the same Φ, while leaving the purview eligibility question in issue 164 open.

### 5.6 Code path behind `NONUNIQUE_SYSTEM_STATE`

SOURCE. In `_resolve_pair_sias`, readings tied at φ_s escalate to Composition only when the tied φ_s is positive and both directions exist (`pyphi/formalism/iit4/__init__.py` lines 1838 to 1842 at `07793e66`). `_escalate_state_tie_to_composition` selects the Φ maximal readings and, if more than one remains, sets `extrinsic` by `automorphism.are_structures_isomorphic` (lines 2120 to 2130 at `07793e66`; lines 2233 to 2243 at `ce6ca31e`). A violation returns a null SIA with `NONUNIQUE_SYSTEM_STATE` and stores the tied φ_s in `pre_specificity_phi` (lines 1869 to 1879 at `07793e66`).
SOURCE. `are_structures_isomorphic` searches bijections of node indices, and `_distinction_record` stores the mechanism state and each purview's specified state as discrete content (`pyphi/automorphism.py` lines 675 to 699 and 829 to 894 at `07793e66`).
INFERENCE. Because the mapping acts on node indices and the recorded states keep their numeric values, the implemented comparison can treat two structures as nonisomorphic when they differ only by a swap of one unit's state names. This matches the reporter's conditional reading and Mayner's statement that the present comparison permits a permutation of units. Whether that is the intended reading of "intrinsically identical" is the open question both participants leave to the IIT authors and the S1 supplement.

### 5.7 Code path behind purview eligibility

SOURCE. `potential_purviews` filters purviews by connectivity against `cs.cm`, and `reachable_units` keeps only units connected to the mechanism in the given direction. `candidate_purviews` in `_dependence.py` starts from the same connectivity based reachable units.
INFERENCE. If a declared matrix omits A→C while an omitted matrix yields full connectivity for a dense TPM, the set of candidate effect purviews for A can differ, which is consistent with the reporter's observation that {B, C} appears among the ties only when A→C is declared or the matrix is omitted. Stage 2 should verify this by running the example, which Stage 1 did not do.

## 6. Claim table

Solved or unsolved records how the participants or the repository state leaves the claim, not a Stage 1 judgment.

| id | participant or source | claim | verbatim quotation | pin | evidence | warrant | qualifier | solved or unsolved |
|---|---|---|---|---|---|---|---|---|
| C1 | rogerSuperBuilderAlpha | Renaming one unit's states can turn positive φ_s into a null SIA | "`analyze(..., compute="sia")` can return a positive φ_s under one naming and a null SIA with reason" | issue 162 body | Table: `iit4_2023` noise 0, original 1.0, renamed 0 null; noise 0.05, 0.923441 against 0 null; `iit4_2026` noise 0.05, 0.148001 against 0 null | Renaming is a change of description of the same system | "under the default settings when the system is noisy, and under `iit4_2023` with or without noise" | Unsolved, issue open |
| C2 | rogerSuperBuilderAlpha | The tied cause states differ in whether a unit swap exchanges them | "After the renaming they are (0,0) and (1,1), which no reordering of units exchanges." | issue 162 body | Output lists tied cause states [(1, 0), (0, 1)] original and [(0, 0), (1, 1)] renamed | Isomorphism documented over units | "as far as use shows" | Unsolved |
| C3 | rogerSuperBuilderAlpha | PyPhi appears to apply the documented unit relabeling rule | "so PyPhi seems to apply the rule as documented. The rule does not consider the names of states." | issue 162 body | Citation of `docs/howto/tie-breaking.md` | Documentation describes the rule | "seems" | Unsolved |
| C4 | rogerSuperBuilderAlpha | The macro units documentation treats swapped state labels as the same unit | "describe the same unit with its two macro state labels swapped" | issue 162 body, quoting `docs/theory/macro-units.md` | Verified at `docs/theory/macro-units.md` lines 50 to 51 | Macro mapping enumeration counts up to complementation | Applies to macro mappings | Unsolved |
| C5 | rogerSuperBuilderAlpha | The intended reading of the S1 phrase is unclear | "I can't tell which of the two results is the intended one, but both can't hold for one system." | issue 162 body | None beyond the reproduction | One system cannot have two results | Question form | Unsolved |
| C6 | rogerSuperBuilderAlpha | In a census, reordering never changed largest φ_s but renaming did | "Reordering units never changed a system's largest φ_s. Renaming states did, for some systems." | issue 162 body | 16,384 noise free systems, `iit4_2023` | Exhaustive census of one family | Code "not public yet" | Unsolved; census not publicly checkable |
| C7 | rogerSuperBuilderAlpha | Using `pre_specificity_phi` removed the differences | "Using `pre_specificity_phi` wherever this rule applied removed every difference." | issue 162 body | Census | Diagnostic field preserves tied φ_s | "wherever this rule applied" | Unsolved |
| C8 | wmayner | The behavior reproduces on `edbc1750`, including at noise 1/16 | "I reproduced this on `main` at edbc1750." | issue 162 comment 8054707035, 2026-12-25T03:29:51Z | Original φₛ ≈ 0.186219; renamed `NONUNIQUE_SYSTEM_STATE` with `pre_specificity_phi` ≈ 0.186219 | Independent rerun | 2026 preset for the noise case | Unsolved |
| C9 | wmayner | The present comparison permits unit permutations | "The present comparison permits a permutation of units." | issue 162 comment 8054707035 | Code comparison over node index bijections | Implemented definition | None stated | Unsolved |
| C10 | wmayner | The allowed local state relabelings are a question for the IIT authors | "The question for the IIT authors is which local state relabelings should be allowed when deciding whether two tied structures are intrinsically identical." | issue 162 comment 8054707035 | None | Theory question | None stated | Unsolved |
| C11 | wmayner | Unconditional use of `pre_specificity_phi` would bypass genuine exclusions | "Using it unconditionally would also bypass the exclusion of genuinely different readings." | issue 162 comment 8054707035 | None | The null result excludes nonunique readings | "unconditionally" | Unsolved |
| C12 | rogerSuperBuilderAlpha | Passing the true connectivity matrix can change `big_phi` at φ_s = 0 | "passing the true matrix can change `big_phi`," | issue 164 body | Example 1: 0.276692 against 0.553383; 1.799123 against 2.306391; 4.181954 against 3.905262 | Documentation says omission is always correct | "up or down"; "no φ_s changed" | Partly addressed by PR 169 for example 1; issue open |
| C13 | rogerSuperBuilderAlpha | Example 1 is separate from unit order | "Each value is the same in all six unit orders, so this is separate from the unit-order issue." | issue 164 body | Six orders | Independence check | Example 1 | Addressed in code by PR 169 per its body |
| C14 | rogerSuperBuilderAlpha | Example 2 depends on whether a tied purview is listed | "When it is not declared, {B, C} does not appear among the ties." | issue 164 body | 2.330075 with true matrix; 2.830075 with none or with unused A→C; unused B→C gives 2.330075 | Purview eligibility depends on declared connectivity | "When A→C is declared, {B} and {B, C} tie at φ = 1 and PyPhi takes the larger one." | Unsolved |
| C15 | rogerSuperBuilderAlpha | Documentation permits and calls harmless extra connections | "A matrix with extra connections is harmless." | issue 164 body, quoting `pyphi/mcp/content/gotchas.md` | Verified at `gotchas.md` line 82 at `07793e66` and line 87 at `ce6ca31e` | Declared unused connections allowed | `ce6ca31e` adds an exception sentence for Φ at φ_s = 0 | Unsolved for example 2 |
| C16 | rogerSuperBuilderAlpha | A documentation sentence may suffice if the choice is presentational | "If that covers example 1, a sentence in `build-substrate.md` saying that Φ can differ at φ_s = 0 would be enough." | issue 164 body | `tie-breaking.md` calls the choice presentational | Presentational differences may be documented rather than removed | Conditional "If" | Example 1 later changed in code; documentation also changed |
| C17 | wmayner | After PR 169, example 1 selects the same cause state with and without `cm` | "In the first example the same cause state is then selected with and without `cm`." | issue 164 comment 8054709396, 2026-12-25T03:29:58Z | Φ ≈ 0.276692 and 1.799123 | Local application of PR 169 to `edbc1750` | Both IIT 4.0 presets | Reported resolved for example 1 |
| C18 | wmayner | Example 2 remains and needs a decision on purview eligibility | "This second case needs a separate decision about purview eligibility." | issue 164 comment 8054709396 | Φ from 2.330075 to 2.830075 | Eligibility of tied purviews | "even though φₛ stays zero" | Unsolved, kept open |
| C19 | wmayner | Interim comparisons should fix the connectivity declaration | "use the same connectivity declaration throughout and record it alongside any Φ reported for a reducible system." | issue 164 comment 8054709396 | None | Comparability | "For comparisons in the meantime" | Interim guidance |
| C20 | rogerSuperBuilderAlpha | Φ at φ_s = 0 can depend on unit order | "`analyze(...)` can report a different `big_phi` for the same system" | issue 163 body | WSC 0.75 against 0.5; subset 9.5 against 7.0; noisy 1.657225 against 0.390582; fig5b 0.276692 against 0.553383 | Documented representative is relabeling invariant | "φ_s is 0 throughout, so no complex is affected." | Solved by PR 171 incorporating PR 169, within the documented cap |
| C21 | rogerSuperBuilderAlpha | The state used is the first tied one in index order | "In all three cases the state used is the first tied one in little-endian index order." | issue 163 body | Reported cause states | Index order depends on listing | Three cases | Solved for these paths |
| C22 | wmayner | Confirmed on `edbc1750`; PR 169 tested locally | "Confirmed on edbc1750." | issue 163 comment 8054708187, 2026-12-25T03:29:55Z | WSC 0.75 or 0.5; triad subset 9.5 or 7.0; after PR 169 all six WSC orders 0.75, triad 7.0, fig5b 0.553383 | Rerun | Kept open until consistent across paths | Later closed |
| C23 | wmayner | Fixed on `main` in PR 171 incorporating PR 169 | "Fixed on `main` in #171, incorporating #169." | issue 163 comment 8056213955, 2026-12-25T04:43:37Z | Table: WSC 0.75 both paths; triad 7; noisy 0.390582; fig5b 0.553383 | Integrated rerun | Fallback can still matter and warns | Solved as stated, with fallback caveat |
| C24 | rogerSuperBuilderAlpha, PR 169 | The change leaves φ_s unchanged | "φ_s does not change, and nothing changes where φ_s > 0." | PR 169 body | 12,640 analyses of 640 random systems; no φ_s changed | Choice only among tied zero states | Local comparison | Reported by author |
| C25 | rogerSuperBuilderAlpha, PR 169 | Limits remain beyond the cap and, before revision, in other paths | "Beyond 5,040 tied relabelings, a partly symmetric system can still depend on unit order." | PR 169 body | Bound 7! = 5,040 | Computational bound | Partly symmetric systems | Fallback later warns |
| C26 | wmayner | Campaign path and direct path disagreed before revision | "For SCW, CWS and CSW the direct path gives Φ = 0.75 and `_assemble_without_sia(system, system.distinctions(), None)` gives 0.5." | PR 169 comment 8054710646, 2026-12-25T03:30:02Z | WSC example with patch | Paths should share the choice | Checked with the patch | Addressed by `b3c288dc` |
| C27 | wmayner | Issue 162 and issue 164 example 2 are independent of PR 169 | "The state-alphabet question in #162 can also proceed independently." | PR 169 comment 8054710646 | None | Different mechanism | None stated | Both remain open |
| C28 | wmayner, PR 171 | Relabeling units no longer changes Φ in the reported examples | "When φₛ is zero, relabeling the units no longer changes Φ in the reported examples." | PR 171 body | Listed example values | Integration of PR 169 | "in the reported examples" | Solved for reported examples |
| C29 | PR 169 and PR 171 docs | Passing a matrix can still change Φ at φ_s = 0 through purviews | "without the matrix PyPhi also considers purviews that the matrix rules out, and one of these can tie with the best purview and be reported." | `docs/howto/build-substrate.md` lines 58 to 60 at `ce6ca31e` | Example 2 | Connectivity filters candidate purviews | Only Φ when φ_s = 0 | Documents the open question |
| C30 | commit `d45af8cd` | Whole systems used the declared matrix rather than TPM connections | "whole systems used the declared connectivity matrix instead of the connections that the TPM uses, so passing `cm=` could change the choice." | PR 169 body; commit `d45af8cd` message states the same cause | Example 1 | Canonical choice should use effective connections | Before the fix | Addressed by PR 169 |

Note on C30. QUOTE from commit `d45af8cd` message: "whole systems compared states without the current state, which can break a symmetry of the substrate, and by the declared matrix rather than the connections the TPM uses". QUOTE from PR 169 body: "whole systems used the declared connectivity matrix instead of the connections that the TPM uses, so passing `cm=` could change the choice."

## 7. Numbers recorded verbatim

| item | numbers |
|---|---|
| 162 | 1.0; 0.923441; 0.148001; noise 0; noise 0.05; 16,384 systems; Mayner: noise 1/16, φₛ ≈ 0.186219 |
| 164 example 1 | 0.276692; 0.553383; 1.799123; 2.306391; 4.181954; 3.905262; distinction φ 0.276692 and 0.707519 |
| 164 example 2 | 2.330075; 2.830075; φ = 1; relations 2 |
| 163 | 0.75; 0.5; 0.276692; 0.553383; 7.0; 9.5; distinctions 4; relations 11 and 15; 1.657225; 0.390582; probability 0.75 |
| 169 | 5,040; about 0.2 s against 0.01 s; 10,607 passed, 6 skipped, 0 failed; 12,640 analyses; 640 systems; 19 systems before, none after |
| 171 | 155 targeted tests; 11,193 tests; 20,000 comparisons; 3,000 reductions; 1,061 directed cuts; 12 link cut; 6.66 to 4.85 ms; 105 to 76.2 μs; 1.41× and 2.20×; 1.5× threshold |

## 8. Lab context

All connections here are leads, not verdicts. The brief states that this paper is a neutral IIT 4.0 and PyPhi review, not an algorithmacy advocacy paper.

| path | ref | what was found |
|---|---|---|
| `MAP.md` | `contrib` `d2502814b284c91917827c0d5ecfccca35756116` | Names `foundations/` as instrument validation for exact IIT 4.0 Φ and `org_frontier/landscape/` as how the world uses PyPhi. No mention of issues 162 or 164. |
| `llms.txt` | `contrib` `d2502814` | LAB: "Borrowing is formal: Φ measures causal irreducibility". Relevant as a boundary for Stage 3. |
| `OVERVIEW.md` | `contrib` `d2502814` | Lines 72 to 73 say new studies use `wmayner/pyphi` `main` at `07793e66fbf3d200e4a05bd84daab8b7dc0250ca`. |
| `OVERVIEW.md` | PR 1893 head `ec852bfafad829dbc92d077fd1e2d1817687474f` | Pin references updated by PR 1893. |
| `CLAUDE.md` | `contrib` `d2502814` | House prose rules and the instruction not to demote IIT. |
| `NOW.md` | `contrib` `d2502814` | Last updated 2026-10-27; no PyPhi 2.0 item. |
| PR 1893 | open, head `cursor/pyphi2-pin-edbc1750-d7a9` at `ec852bfafad829dbc92d077fd1e2d1817687474f`, base `contrib` `d2502814`, 6 commits, 30 files, 0 comments | Title "Pin PyPhi 2.0 new studies to upstream ce6ca31e". Body says upstream `main` is 21 commits ahead of `edbc1750`, including PRs 167, 168, 169 through 171, 172, 173, and 174, and that all 28 control lines matched. |
| PR 1893 commits | `eca09a06`, `4355a188`, `c44d3df8`, `bdb6c268`, `080bd88e`, `ec852bfa` | Pin moved from `edbc1750` to `ce6ca31e`. |
| `requirements-pyphi2.txt` | `ec852bfa` | Installs `wmayner/pyphi` at `ce6ca31e18e84a300244b95d2c496ab84f32ef03`. |
| `org_frontier/pyphi2/controls.py` | `ec852bfa` | `PIN_COMMIT = "ce6ca31e18e84a300244b95d2c496ab84f32ef03"`; control table includes majority tie lines with `nties=4`. |
| `org_frontier/studies/pyphi2_controls/FINDINGS.md` | `ec852bfa` | Records that the 21 commits from `edbc1750` to `ce6ca31e` include "diagnostic state choice from the system's own dynamics" and did not move the control lines. |
| `org_frontier/studies/pyphi_4_0_invariant_audit/README.md` and `FINDINGS.md` | `contrib` `d2502814` | Legacy pin `b78d0e342` audit. H4a reports silent state tie Φ ambiguity: 16 of 72 forms with Φ spread, max 0.830075 bits. Lead only, different PyPhi line. |
| `org_frontier/tie_aware/README.md` | `contrib` `d2502814` | Tie aware classification reporting ranges over tie choices. Lead for how ties affect reported values. |
| `org_frontier/studies/four_party_tie_census/FINDINGS.md` | `contrib` `d2502814` | Four party tie census on the legacy pin. Possible relative of the unpublished `pyphi2_four_party_census`; relation UNVERIFIED. |
| `org_frontier/studies/numbering_anatomy/FINDINGS.md` | `contrib` `d2502814` | Studies renumbering and default tie picks on the legacy pin. Lead only. |
| `org_frontier/reviews/iit_beyond_consciousness/README.md` | `contrib` `d2502814` | Literature review of IIT beyond consciousness; no direct bearing found on invariance. |
| `org_frontier/reviews/phi_measure_fragmentation/README.md` | `contrib` `d2502814` | Review of integration measures; no direct bearing found on invariance. |
| `org_frontier/essays/literacy_or_algorithmacy.md`, `org_frontier/essays/studying_algorithmacy.md`, `org_frontier/essays/committed_determination_synthesis.md`, `org_frontier/STRUCTURAL_FINDINGS.md`, `org_frontier/essays/pyphi_org_theory_catalog.md` | `contrib` `d2502814` | Searched for PyPhi 2.0, invariance, relabeling, ties, and connectivity. No passage on issues 162, 163, or 164 found. |

SOURCE. The three issues name lab studies `pyphi2_four_party_census`, `pyphi2_ties_and_numbering`, `pyphi2_laws_on_2`, and `pyphi2_structure_phi`, and say the code and results are not public yet. Directory listings of `org_frontier/studies` on `contrib` `d2502814` and on PR 1893 head `ec852bfa` (808 entries each) contain no directory with those four names. LAB.

## 9. Paper mode additions

1. Prior draft structure. None. The project folder held only `00_BRIEF.md` and `PIPELINE_STATUS.md` at the start of Stage 1.
2. Coauthor and reviewer comments. None. SOURCE, brief: "coauthors and their input: None (solo author: Roger Hunt)".
3. Venue and formatting constraints from `00_BRIEF.md`. Neutral computational and theoretical philosophy of science and IIT 4.0 / PyPhi methodology review. APA 7th parenthetical citations at the end of the sentence. 100 percent one to one parity between in text citations and reference list. No subtitle. Exact verification of all equations, numbers, commits, and citations. Zero dashes and zero bold in body prose. `human-pangram-prose`, `warburton-plain-philosophy`, and `clean_prose.py`. No external submission, email, or merge without Roger's authorization. Never touch `dissertation/`.
4. Lab work bearing on the research question. PR 1893 pins new studies to `ce6ca31e`, which contains the PR 171 fix for issue 163 and the documentation of the remaining connectivity exception. The legacy invariant audit and tie aware package are background leads only.

## 10. Tensions, gaps, and passages to test

1. Issue 162 turns on the meaning of "actually identical from the intrinsic perspective" in Albantakis et al. (2023) S1. The phrase is quoted by the reporter and by the code docstring. The supplement itself was not read in Stage 1. Stage 2 should read `papers/2023__albantakis-et-al__iit-4.0__S1-resolving-ties.pdf` in the upstream repository.
2. The reporter's census of 16,384 systems and the separate NumPy implementation are not public. Their counts cannot be checked from the repository.
3. Issue 162 reports that the default `iit4_2026` preset shows the effect with noise 0.05, and describes the default setting as affected "when the system is noisy". Whether the deterministic default case differs is not stated in the table, which lists the deterministic case only under `iit4_2023`.
4. Mayner's noise 1/16 value, φₛ ≈ 0.186219, is a separate check and should not be conflated with the reporter's 0.148001 at noise 0.05.
5. Issue 164 example 1 was a tied state selection that depended on the declared matrix. After PR 169, Mayner reports the same cause state with and without `cm`. Whether issue 164 as a whole still contains any tied state dependence after `ce6ca31e` should be checked by rerunning example 1.
6. Issue 164 example 2 remains open. The documentation now states the exception, and Mayner asks for a separate decision on purview eligibility. Stage 2 should survey how IIT 4.0 sources treat connectivity in purview candidacy.
7. The merged fix is bounded. `tie-breaking.md` at `ce6ca31e` states that exact invariance holds while at most 5,040 relabelings are equivalent, and that an unresolved fallback can still change Φ. Issue 163 is closed, but the invariance claim is qualified.
8. PR 169 was merged, and its merge commit `f387bb9f` is on the branch that PR 171 merged. The closure times are within two seconds: PR 171 merged at 04:43:18Z, issue 163 closed at 04:43:19Z, PR 169 closed as merged at 04:43:20Z.
9. PR 171 also contains big endian and performance changes unrelated to the three issues. They should not be read as bearing on invariance, except that `automorphism.py` now compares canonical TPM bytes in a fixed byte order.
10. The output of issue 164 example 2 labels the true matrix run "Null" and the others "Syst". The reporter says φ_s was 0 and, for example 1, "no null SIA". Stage 2 should check what the "Null" label marks in example 2.
11. Stage 3 framing boundary. The brief says not to force an algorithmacy advocacy stance. Lab connections stay leads.

## 11. Quotation index

Every QUOTE above is copied from the fetched GitHub text. Quotations that contain source punctuation, including hyphens inside file names and identifiers, are reproduced as written.
