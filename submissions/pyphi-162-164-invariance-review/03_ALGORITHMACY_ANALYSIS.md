# Stage 3 Algorithmacy Analysis: PyPhi 2.0 and IIT 4.0 Issues 162 and 164

SOURCE, brief. Project: `pyphi-162-164-invariance-review`. Mode: `paper`. Effort: `standard`. Stage: 3, Algorithmacy Theorist.
Prepared Friday, December 25, 2026 (ET).

Labels. QUOTE is verbatim text with a pin. SOURCE is a paraphrase pinned to a stage file, an upstream file, or a GitHub item. LAB is an `algorithmacy-lab` path with its ref. INFERENCE is a Stage 3 reading. PROPOSAL is a suggested next step for later stages or for the lab. UNVERIFIED marks anything that could not be checked. EXECUTED marks a number that Stage 2 produced by running PyPhi and that Stage 3 reread in the saved output.

Neutrality. SOURCE, brief: the paper is a strictly neutral review of IIT 4.0 and PyPhi methodology, and it must not argue for or against the proposed changes in issue 162 or issue 164. This file follows that instruction. It states each competing reading with what favors it and what counts against it. It does not recommend an outcome for either issue. Algorithmacy appears only as a bounded statement of scope and of methodological dependence. Nothing here asks the manuscript to adopt an algorithmacy stance.

## 1. Definitions used and scope delineation

### 1.1 Roger's definitions of December 19, 2026

QUOTE, Roger Hunt, December 19, 2026 formulation, as recorded in the Stage 3 profile: "Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory."

QUOTE: "Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text."

QUOTE: "Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform."

QUOTE: "The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative."

QUOTE: "Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory."

QUOTE: "Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation."

QUOTE: "Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem."

### 1.2 Why the core manuscript stays a neutral technical review

SOURCE, brief: Roger asked for a strict, neutral, academic review that surveys how the PyPhi and IIT 4.0 literature approaches representation invariance, local state alphabet symmetries, and connectivity based purview eligibility, and that examines whether and why the observed behavior is consistent with the PyPhi project and IIT 4.0 principles.

INFERENCE. The research question concerns a formal instrument. It asks which changes of description leave a computed result unchanged, and which rule decides when two tied structures count as identical. That question is settled, if it is settled, by the IIT 4.0 postulates, the S1 supplement, and the design of PyPhi. It does not depend on any claim about coordination, mediation, or competence.

INFERENCE. The definitions above describe environments of coordination and the competencies for navigating them. Neither issue concerns a coordination environment. Applying them to the issues would add a frame that the sources do not use and that the brief excludes.

INFERENCE. The sentence "Algorithmacy is not legibility" does not bear on this paper. A reviewer could misread a call for representation invariance as a call for transparency. The two are different. Invariance asks whether two descriptions of one system give one result. Legibility asks whether a system can be made clear to those who use it. The manuscript can discuss invariance without touching legibility, and it should not borrow the legibility sentence.

PROPOSAL. The manuscript should not mention algorithmacy, oracy, literacy, the Möbius form, or the numeracy model. If Roger wants a link to the lab, it belongs in a repository note or a methods disclosure, not in the argument.

### 1.3 Bounded methodological relevance

LAB, `llms.txt` lines 51 to 55 on `contrib` `d2502814b284c91917827c0d5ecfccca35756116`: the lab states that its results are in silico, exact Φ on small Boolean models, that a validation gap separates the models from real organizations, that Φ is borrowed for causal irreducibility, and that it makes no claim that platforms are conscious.

INFERENCE. The relevance of this review to the lab is limited to the instrument. The lab computes exact IIT 4.0 Φ with PyPhi on small Boolean transition probability matrices. If a reported Φ, a tie verdict, or a complex membership depends on a choice of state names or on a declared connectivity matrix, then a lab comparison that changes that choice could change its number. Whether that happens in any lab study is not shown by any file read here.

INFERENCE. Nothing in either issue supports a claim that any platform, organization, or model is conscious. The lab borrows Φ for causal irreducibility only. This file makes no consciousness claim.

## 2. Bounded lab grounding

LAB. All lab files were read through the GitHub connector. The repository was not cloned. Refs: `contrib` at `d2502814b284c91917827c0d5ecfccca35756116`, and the head of open PR 1893 at `ec852bfafad829dbc92d077fd1e2d1817687474f`.

| path | ref | what was verified | bearing and limit |
|---|---|---|---|
| `CLAUDE.md` | `contrib` `d2502814` | Lines 51 to 72 set the dissertation spine. Paper 2 argues that Φ is a tool for exploring the mediated triad. The file says not to demote IIT, and to be modest about what is proven. | Sets how this review may relate to the spine: as a check on the instrument, not as a thesis about algorithmacy. |
| `llms.txt` | `contrib` `d2502814` | Lines 51 to 55 state the in silico scope, the validation gap, and the formal borrowing of Φ. Lines 75 to 82 repeat the scope rule, the borrowing rule, and the rule to report nulls. | Scope boundary for every lab statement in this file. |
| `OVERVIEW.md` | `contrib` `d2502814` | Lines 53 to 54 say the validation gap is open. Lines 68 to 73 say archived reproduction stays on `b78d0e342` and new studies use `07793e66`. | The merged branch still names the older 2.0 pin. |
| `OVERVIEW.md` | PR 1893 head `ec852bfa` | Line 73 names `ce6ca31e` as the pin for new studies. | PR 1893 is open and unmerged, so this pin is proposed, not yet on `contrib`. |
| `requirements-pyphi2.txt` | `ec852bfa` | Line 15 installs `wmayner/pyphi` at `ce6ca31e18e84a300244b95d2c496ab84f32ef03`. Lines 10 to 12 keep archived reproduction on `b78d0e342`. | Two PyPhi lines coexist in the lab. |
| `org_frontier/pyphi2/controls.py` | `ec852bfa` | Line 30 sets `PIN_COMMIT` to `ce6ca31e`. Lines 109 to 122 build a connectivity matrix from the rules, setting an entry when flipping an input changes the output. Lines 180 to 184 and 226 to 227 pass that matrix as `cm`. Lines 53 to 55 record majority tie lines with `nties=4`. | The control path declares an effective connectivity matrix. It does not test omitted or unused declarations. |
| `org_frontier/studies/pyphi2_controls/FINDINGS.md` | `ec852bfa` | Line 3 records that the control figures match across pins through `ce6ca31e`. Line 27 says the 21 commits from `edbc1750` to `ce6ca31e` include diagnostic state choice and did not move the control lines. | A null result for the controls only. It does not test state renaming or connectivity declarations. |
| `org_frontier/probes/probe_individuation.py` | `contrib` `d2502814` | Lines 3 to 7 apply all node permutations and all per node state flips to eight 3 node forms. Lines 53 to 54 read the verdict as invariant under relabeling. The file does not name its PyPhi pin. | Tests the classifier verdict under transformations of the system. It does not test the identity test between tied structures in issue 162. Pin UNVERIFIED. |
| `org_frontier/tie_aware/numbering.py` | `contrib` `d2502814` | Lines 1 to 18 model how the default pick among tied cause states changes under node renumbering and under swapping every node's 0 and 1. Line 27 imports `pyphi.new_big_phi`. | Legacy API. Node renumbering and a global flip, not a local renaming of one unit. Background only. |
| `org_frontier/studies/numbering_anatomy/FINDINGS.md` | `contrib` `d2502814` | Line 3 names pin `b78d0e342`. It studies renumbering and default tie picks for four party classes. | Legacy pin. Lead only. |
| `org_frontier/studies/pyphi_4_0_invariant_audit/FINDINGS.md` | `contrib` `d2502814` | Line 1 names `b78d0e342`. Line 21, H4a, reports silent state tie Φ ambiguity in 16 of 72 forms, with a maximum spread of 0.830075 bits. | Legacy pin and a different mechanism. Not evidence about PyPhi 2.0. |
| `org_frontier/tie_aware/README.md` | `contrib` `d2502814` | Lines 3 to 6 and 26 say to report ranges over tie choices for forms with interchangeable parties. | Legacy tie handling. Lead only. |
| `org_frontier/studies/four_party_tie_census/FINDINGS.md` | `contrib` `d2502814` | Line 3 names pin `b78d0e342`. | Legacy pin. Its relation to the unpublished `pyphi2_four_party_census` is UNVERIFIED. |

LAB. A search of the `contrib` tree at `d2502814` found no path containing `pyphi2_four_party_census`, `pyphi2_ties_and_numbering`, `pyphi2_laws_on_2`, or `pyphi2_structure_phi`. A GitHub code search for `pyphi2_four_party_census` and for `NONUNIQUE_SYSTEM_STATE` in the repository returned no results. The four studies named in the issues remain UNVERIFIED.

INFERENCE. The lab evidence that bears on this review is narrow. The 2.0 controls show that a fixed set of control figures did not move up to `ce6ca31e`. They pass an effective connectivity matrix and do not vary state names. The older invariance and tie studies ran on `b78d0e342` or on the legacy API, and they test node renumbering, global flips, or default tie picks. None of the lab files read here tests whether a local renaming of one unit's states changes a tie verdict on PyPhi 2.0.

## 3. Neutral paper mode analysis

### 3.1 Issue 162: unit permutation and local state alphabet symmetry

SOURCE, Stage 2 section 3.1, quoting S02 p. 3: S1 excuses a tie in Φ only when the structures are "actually identical from the intrinsic perspective". SOURCE, Stage 2 section 3.1: S1 gives no test for identity and does not mention permuting units or renaming states.

SOURCE, Stage 1 section 4, `docs/howto/tie-breaking.md` lines 192 to 193 at `ce6ca31e`: PyPhi reads an extrinsic tie as one whose structures are "isomorphic up to a relabeling of the units". SOURCE, upstream `pyphi/automorphism.py` lines 995 to 997 at `ce6ca31e`, reread by Stage 3: `are_structures_isomorphic` asks whether two structures are "equal up to a bijection of their node indices". SOURCE, upstream `pyphi/automorphism.py` lines 841 to 864: the distinction record keeps the mechanism state and each specified state as discrete content, and the mapping moves unit indices only.

SOURCE, Stage 1 section 5.1: the reporter says that swapping the names of a unit's two states describes the same system, reports that the result changes from positive φ_s to a null SIA, and asks whether the S1 phrase should include structures that match after renaming states. The reporter writes that both results cannot hold for one system.

SOURCE, Stage 1 section 5.2, issue 162 comment 8054707035: Mayner reproduced the behavior on `edbc1750`, wrote that the present comparison permits a permutation of units, noted that swapping two units after recoding one of them can require swapping local state labels, referred the question of allowed local state relabelings to the IIT authors, and left the issue open. He also wrote that using `pre_specificity_phi` unconditionally would bypass the exclusion of genuinely different readings.

SOURCE, Stage 2 section 2.1, EXECUTED: on `ce6ca31e`, the issue 162 example gives φ_s 1.0 in the original naming and a null SIA after renaming under `iit4_2023` at noise 0. The behavior persists at noise 1/16.

INFERENCE. The competing readings, stated without preference:

| reading | what favors it | what counts against it |
|---|---|---|
| Unit permutation only, as implemented | SOURCE: it is documented and implemented, and it keeps recorded state labels. SOURCE: S1 requires actual identity. | SOURCE, EXECUTED: the verdict depends on the naming of states. INFERENCE, Stage 2 section 3.6: no source read explains why unit names are extrinsic and state names are not. |
| Local state alphabet symmetry also counts | SOURCE, Stage 2 section 3.2: S06 says one state of a micro unit is simply the complement of the other. SOURCE: S10 treats switched state labels as giving an equivalent model. SOURCE: PyPhi's macro units page treats a mapping and its complement as one unit with swapped labels. | SOURCE: S1 does not say so. SOURCE: the S06 and S10 passages concern other questions. INFERENCE: the rule for combining flips with permutations would still need a choice, as section 3.3 below shows. |
| No renaming counts | INFERENCE: S1 can be read strictly. SOURCE: Moon (S14) argued in an IIT 3.0 setting that none of several tied maxima can be selected. | INFERENCE: it would disqualify symmetric systems that now qualify. SOURCE: S15 reports that Moon's rule removes integration from systems that are clearly integrated. |
| The case is an artifact of idealized models | SOURCE: S1 expects such ties to be unlikely in realistic systems. | SOURCE, EXECUTED: the example persists at every positive noise level tested. |

INFERENCE. These readings differ on what "intrinsic" ranges over. They do not differ on the computed numbers, which Stage 2 reproduced. The question is interpretive, and Mayner assigns it to the IIT authors.

### 3.2 Issue 164: connectivity matrix filtering and TPM only functional connectivity

SOURCE, Stage 2 section 4.1: IIT 4.0 defines a mechanism's effect purview over all possible purviews within the system (S01 p. 24, Eq. 45), and no connectivity matrix appears in that definition. SOURCE, quoting S04 p. 4: the PyPhi paper says that providing a connectivity matrix is not necessary because the TPM completely specifies the system.

SOURCE, Stage 2 section 4.2: the 2018 filter rested on factorization under IIT 3.0 partitions. INFERENCE, Stage 2 section 4.2: under IIT 4.0 disintegrating partitions, the factorization that separates an unlinked purview unit from the whole mechanism is no longer a permitted partition.

SOURCE, upstream `pyphi/core/repertoire_algebra.py` lines 3003 to 3004 at `ce6ca31e`, reread by Stage 3: "Any other unit is isolated from the mechanism, so it cannot belong to an irreducible purview." SOURCE, upstream `pyphi/formalism/iit4/_dependence.py` lines 24 to 26: "A purview unit without a link is different. No disintegrating partition keeps the whole mechanism in one part with a proper subset of the purview, so severing that unit also severs links, and φ can be positive."

SOURCE, Stage 1 section 5.4, issue 164 comment 8054709396: Mayner reported that example 1 selects the same cause state with and without `cm` after PR 169, that example 2 still changes with an extra A to C entry, from 2.330075 to 2.830075, that the second mechanism needs a separate decision about purview eligibility, and that comparisons in the meantime should use the same connectivity declaration.

SOURCE, Stage 2 section 2.1, EXECUTED: on `ce6ca31e`, example 1 gives the same Φ with and without the matrix, and example 2 still gives 2.330075 against 2.830075 with φ_s = 0.

INFERENCE. The competing readings, stated without preference:

| reading | what favors it | what counts against it |
|---|---|---|
| Every purview within the system is eligible, whatever matrix is passed | SOURCE: Eq. 45 ranges over all purviews. SOURCE: the upstream dependence note says φ can be positive for a purview with an unlinked unit. | SOURCE, Stage 2 section 4.7: a unit that nothing in the system affects may not meet the requirement to take a difference. |
| Purview units need an effective connection from the mechanism | SOURCE: S08 requires the measure to be zero when there is no causal connection. | SOURCE: S08 states a property of the measure, not a rule for each purview unit. Eq. 45 states no such restriction. |
| The declared matrix is part of the model, as documented now | SOURCE: it is documented, and users can hold it fixed. | SOURCE: S04 says the TPM completely specifies the system. |
| The difference needs no resolution | SOURCE, EXECUTED: φ_s did not change in the cases seen. SOURCE: PyPhi says the structure at φ_s = 0 remains available for analysis and comparison. | SOURCE: the library reports the number, so comparisons can be affected. |

INFERENCE, Stage 2 section 4.7: the first two readings would both make Φ independent of unused declarations, in opposite directions, 2.830075 and 2.330075 for example 2. Independence from the declaration therefore does not choose between them.

### 3.3 Check of the group argument, Stage 2 section 3.4

INFERENCE. Stage 3 checked the argument against the saved output `runs/ce6ca31e/group_check.txt`, the script `runs/group_check.py`, and the upstream code at `ce6ca31e`.

Point 1, normality. INFERENCE. Let G be the group of unit permutations combined with independent flips of unit state labels, acting on the recorded content of a structure. Let H be the set of maps that the identity test allows. If a change of description g turns structures S and T into gS and gT, then a map h takes S to T exactly when the conjugate g h g inverse takes gS to gT. So the test "some allowed map relates the two structures" gives the same verdict under every change of description, for every pair of structures, exactly when g H g inverse equals H for every g in G. If H is a subgroup, this is normality. The statement holds.

INFERENCE, assumptions. The argument assumes that a change of description acts on structures by the same group that supplies the candidate maps, that the allowed set H does not itself depend on the description, and that the verdict depends only on whether some allowed map relates the structures. Under those assumptions the criterion is exact.

INFERENCE, the present rule. The present test allows unit permutations and no flips. For two or more units, conjugating a unit swap by a flip of one unit gives the swap combined with flips. So the permutations alone are not normal, and the verdict can depend on the naming. This matches the executed behavior.

Point 2, the map in the example. SOURCE, `runs/ce6ca31e/group_check.txt`: for the namings with no flip or both units flipped, the only map found is the swap with no flips. For the two namings with one unit flipped, the only map found is the swap with both units flipped. INFERENCE. Stage 3 checked that the swap with both flips keeps the current state fixed in each renamed case. Point 2 holds, and it matches Mayner's remark.

INFERENCE, limit of the check. The script compares distinction records only: mechanism, mechanism state, cause and effect purviews with their states, and φ. The upstream signature also includes relations. Each printed case has one distinction, so relations between distinct distinctions cannot arise, but self relations were not printed. The positive claim that the signed map works is therefore checked at the distinction level only.

Point 3, alternative groups. INFERENCE. The identity alone is normal. The whole group is normal. The maps with an even number of flips form the kernel of the homomorphism that counts flips modulo 2, which is well defined because a permutation does not change the number of flips. A kernel is normal. So at least three subgroups give a verdict independent of naming, and point 3 holds as a statement that more than one choice exists. It does not list all normal subgroups, and it does not need to.

INFERENCE, further alternative. A naming independent rule need not be a subgroup at all. The test could ask whether the two structures agree after mapping each specified state to "same as" or "different from" the current state, as point 6 suggests, or it could compare structures by some other invariant. The subgroup framing covers the rules that excuse a tie by an allowed symmetry. It does not exhaust the possible rules.

Point 4. INFERENCE. This follows from points 1 and 3. Independence of naming rules out the present set of allowed maps and leaves more than one alternative.

Point 5. INFERENCE. If H is contained in H prime, every tie excused by H is excused by H prime. So enlarging the allowed set can only excuse more ties. The strict choice, the identity alone, would make both namings of the example null only if the two tied structures are not literally equal. The saved output lists no identity map among the maps found, which supports that premise for this example. The permissive choice would let the renamed example qualify, because the swap with both flips lies in the full group.

Point 6. INFERENCE. For binary units, recording each state as same or different from the current state removes the state names, provided the current state is transformed along with the description. For units with three or more states, the states other than the current one remain distinct from each other, so the recoding does not remove all label dependence. Point 6 holds with that condition.

Conclusion on section 3.4. INFERENCE. The argument is logically valid under its stated assumptions, and the executed output supports its example. It shows that the present rule is not independent of state naming. It does not show which rule IIT 4.0 intends. It should appear in the manuscript, if at all, as a clarification about invariance, not as a reason to change the rule. Open items: whether relations affect the example, how the rule treats units with more than two states, and whether the identity test should be restricted to maps that fix the current state.

### 3.4 Check of the constant unit argument, Stage 2 section 4.4

SOURCE, upstream `pyphi/formalism/iit4/_purview_extensions.py` lines 1 to 20 at `ce6ca31e`, reread by Stage 3: extending a purview by units without links to the mechanism scales the minimum raw loss by p, where p is the unconstrained probability of the added effect state or the uniform probability of the added cause state.

INFERENCE, effect side. If p equals 1 for an added effect state, the unconstrained probability of that state is 1. Under a uniform mixture over previous states, every previous state gives that next state with probability 1. The unit is then constant, and no input changes it, so it has no effective input. This step holds if "unconstrained" means a mixture that gives every previous state positive weight, which is the standard reading. Stage 3 did not check the code's definition of the unconstrained probability.

INFERENCE, strong connectivity. A unit with no effective input cannot be reached from any other unit. A directed graph with two or more units in which one unit has no incoming edge is not strongly connected. If φ_s is 0 whenever the effective graph is not strongly connected, then φ_s is 0. The step assumes that the strong connectivity test for φ_s follows effective connections. Stage 2 section 4.5 reports that the true matrix in example 2 is not strongly connected, which fits this, but the general claim rests on the definition.

INFERENCE, cause side. For a binary unit the uniform probability of a cause state is 1/2. For a unit with k states it is 1/k. In either case p is below 1 when the unit has more than one state, so an added cause unit does not produce a tie by this scaling.

INFERENCE, scope of the mechanism. The argument addresses ties created when an unlinked unit extends a purview. It does not by itself exclude every other way in which a declared matrix could change a purview search, for example through cuts, through the margin logic, or through macro units. Stage 2 describes its samples as consistent with the argument, not as a proof.

SOURCE, `runs/ce6ca31e/cm_census.txt` and `runs/ce6ca31e/cm_strong4.txt`, reread by Stage 3. In the three unit census, deterministic systems with a constant unit show Φ differing in 88 cases and the same in 211, and constant systems show Φ differing in 125 and the same in 413, under each preset. The four unit sample shows 58 differing and 45 the same among deterministic constant unit cases. Noisy constant unit cases in the four unit sample show Φ the same in 13 of 13. No case without a constant unit shows a difference, and no φ_s differs.

INFERENCE. Stage 2 section 4.4 reports "404 of 1,573" for three unit systems with a deterministic constant unit. Stage 3 reconstructed this from the saved output by pooling, for one preset, the rows `det`, `const`, and `constnoisy` whose last field, the deterministic constant unit flag, is true: 88 + 211 + 125 + 413 + 191 + 545 = 1,573, of which 88 + 125 + 191 = 404 differ. The two presets give identical counts. The figure matches.

INFERENCE, noisy systems. SOURCE, `runs/cm_census.py`: the `constnoisy` kind fixes one unit to a constant 0 or 1 while the other units are noisy, and the flag marks a unit with no effective input whose value is 0 or 1. So a deterministic constant unit can sit inside a noisy system, and the pooled count includes those cases. SOURCE, `runs/ce6ca31e/cm_strong4.txt`: in the four unit sample, the noisy rows marked `constunit` show Φ the same in 13 of 13 under each preset. The saved output does not say whether those units are deterministic constants.

Conclusion on section 4.4. INFERENCE. The argument is plausible and consistent with the saved samples. It explains why the documented exception is confined to φ_s = 0 if its assumptions hold. It is not a proof for all finite systems, and it leaves multi valued units beyond the binary cause bound, macro units, and other purview mechanisms open. It says nothing about which eligibility rule is intended.

### 3.5 Relation to neighbor constructs

SOURCE, Stage 2 section 6: neighbor constructs include NPN equivalence of Boolean functions, exact transformations of causal models, automaton isomorphism, the structure theory of IIT, and multi valued units.

INFERENCE. These constructs supply vocabulary for changes of description. NPN equivalence treats input negation, input permutation, and output negation together. That is a wider group than unit permutation alone, but it serves circuit matching, not the IIT tie rule. Automaton isomorphism treats whole system states and is wider than a local relabeling. The manuscript can use these as comparisons of scope. It should not treat any of them as a rule of IIT 4.0.

INFERENCE. Algorithmacy is not a neighbor construct for this paper. It concerns competencies for navigating mediated coordination. The review concerns the invariance properties of a measure. The two meet only in the lab's use of that measure.

### 3.6 Relation to the dissertation spine

LAB, `CLAUDE.md` lines 55 to 72 on `contrib` `d2502814`: Paper 2 argues that integrated information is a tool for exploring the mediated triad, the spine says not to demote IIT, and it asks for modesty about what is proven.

INFERENCE. This review serves the spine only as a bounded methodological dependency. If the lab reports Φ, tie verdicts, or complex membership from PyPhi, then the conditions under which those outputs depend on state names or connectivity declarations are part of the instrument's documentation. A neutral account of those conditions helps later lab work state its comparison choices. It does not argue for algorithmacy, and it does not weaken the case for Φ as a tool.

INFERENCE. The open issues concern tie verdicts and Φ at φ_s = 0. The lab's classifier verdict separates dyadic from triadic forms by whether Φ over the minimum information partition is positive. SOURCE, Stage 2 section 4.4, EXECUTED: no φ_s changed in the connectivity samples. SOURCE, Stage 1: Mayner noted that issue 162 changes whether a system qualifies as a complex. INFERENCE. Whether issue 162 can change a lab classifier verdict is not established by any file read here. It should not be asserted either way.

### 3.7 Fit with the target venue

SOURCE, brief: the target is a neutral, rigorous computational and theoretical philosophy of science and IIT 4.0 and PyPhi methodology review, in APA 7th, with no subtitle and no submission portal named.

INFERENCE. A neutral review fits that venue when it separates documented behavior, participants' positions, and interpretive options, and when it marks its own derivations as unchecked until reviewed. The comparative table in section 5 is drafted for that purpose. SOURCE, Stage 2 section 13: the manuscript should disclose that Roger opened the issues and wrote PR 169.

## 4. What the lab should integrate, revise, or reject

PROPOSAL. This section concerns only how `algorithmacy-lab` handles PyPhi invariance assumptions and scope boundaries. It does not propose any change to PyPhi, and it does not enter the manuscript.

PROPOSAL, integrate. Lab studies that report Φ at φ_s = 0, or that compare structures across systems, could record the PyPhi commit, the preset, the connectivity declaration, and the state naming used. SOURCE, Stage 1 section 5.4: this matches Mayner's interim advice to use the same connectivity declaration throughout and record it. LAB, `org_frontier/pyphi2/controls.py` lines 109 to 122 and 180 to 184 at `ec852bfa`: the controls already build and pass an effective matrix, so the declaration is fixed there.

PROPOSAL, integrate. Any lab statement about the pin for new studies should say whether PR 1893 has merged. LAB: `contrib` `OVERVIEW.md` line 73 names `07793e66`, and the PR 1893 head names `ce6ca31e`.

PROPOSAL, revise. Lab prose that calls the verdict invariant under relabeling should name the transformations tested. LAB, `org_frontier/probes/probe_individuation.py` lines 3 to 7 and 53 to 54: the probe applies node permutations and per node state flips to whole systems and reads the classifier verdict. INFERENCE. That result does not cover the identity test between tied structures, which is the point at issue in issue 162. The probe's pin is UNVERIFIED.

PROPOSAL, revise. Legacy tie and numbering studies should not be cited as evidence about PyPhi 2.0. LAB: `org_frontier/tie_aware/numbering.py` imports the legacy `new_big_phi`, and `org_frontier/studies/numbering_anatomy/FINDINGS.md` and `org_frontier/studies/pyphi_4_0_invariant_audit/FINDINGS.md` name `b78d0e342`.

PROPOSAL, reject. The lab should reject any reading of this review as evidence for or against algorithmacy, and any claim that a PyPhi result shows a platform or organization to be conscious. LAB, `llms.txt` lines 54 to 55 and 78 to 80.

PROPOSAL, reject. The four studies named in the issues should not be cited until they are public and checked. They are absent from the `contrib` tree read here.

## 5. Neutral comparative table draft for the manuscript

PROPOSAL. The table compares readings. It does not rank them.

| issue | reading | IIT 4.0 postulates and sources | PyPhi implementation at `ce6ca31e` | symmetry or invariance criterion |
|---|---|---|---|---|
| 162 | Unit permutation only | SOURCE: S1 requires structures actually identical from the intrinsic perspective and gives no test (S02 p. 3). | SOURCE: `are_structures_isomorphic` searches bijections of node indices, and state labels are discrete content. | INFERENCE: independent of unit order. Not independent of local state renaming, as the example shows. |
| 162 | Local state alphabet symmetry also counts | SOURCE: S06 on complementary micro states, and S10 on switched labels, concern other questions. S1 is silent. | SOURCE: not implemented in the identity test. The macro units page treats complement mappings as swapped labels. | INFERENCE: can be made independent of naming by a normal subgroup that includes flips, but more than one such choice exists. |
| 162 | No renaming counts | INFERENCE: a strict reading of actual identity. | SOURCE: not implemented. | INFERENCE: independent of naming. Would disqualify some systems that now qualify. |
| 164 | All purviews within the system eligible | SOURCE: Eq. 45 ranges over all purviews (S01 p. 24). | SOURCE: without a matrix, the purview search can include purviews that a declared matrix filters out. | INFERENCE: independent of the declared matrix. Gives 2.830075 in example 2. |
| 164 | Purview units need an effective connection | SOURCE: S08 requires zero measure without causal connection, as a property of the measure. | SOURCE: the filter removes purviews with units unreachable from the mechanism against the matrix. | INFERENCE: independent of unused declarations if effective connections are used. Gives 2.330075 in example 2. |
| 164 | Declared matrix is part of the model | SOURCE: no IIT 4.0 source read says so. S04 says the TPM completely specifies the system. | SOURCE: documented, with an exception noted for Φ at φ_s = 0. | INFERENCE: depends on the declaration. Comparable when the declaration is held fixed and recorded. |

## 6. Open formal and theoretical questions

INFERENCE. These are questions, not propositions for or against either change.

1. INFERENCE. What does "actually identical from the intrinsic perspective" range over: literal equality, equality up to unit permutation, or equality up to unit permutation and local state relabeling? SOURCE, Stage 2: only the IIT authors can say what was intended.
2. INFERENCE. If local relabelings count, which combinations of permutations and flips are allowed, and must an allowed map fix the current state?
3. INFERENCE. How would any rule for state relabeling extend to units with three or more states, where a flip is not the only local renaming?
4. UNVERIFIED. Do relation records change the maps found in `runs/ce6ca31e/group_check.txt`? The script compares distinctions only.
5. INFERENCE. Does Eq. 45 allow a declared graph to restrict eligible purviews, and how should the two statements in `pyphi/core/repertoire_algebra.py` and `pyphi/formalism/iit4/_dependence.py` be reconciled?
6. INFERENCE. Can the constant unit argument be proved for all finite systems, including multi valued and macro units, and are there other mechanisms by which a declared matrix could change a purview search?
7. INFERENCE. Stage 2 could state the grouping behind "404 of 1,573" in the manuscript, since the figure pools three kinds of system for one preset.
8. INFERENCE. What interpretation, if any, does Φ at φ_s = 0 carry in IIT 4.0, given that the primary sources read assign the Φ structure to a complex?
9. UNVERIFIED. Do the unpublished census and the four lab studies named in the issues reproduce?
10. INFERENCE. Could a local state renaming change a lab classifier verdict, as distinct from a tie verdict or a complex membership? No file read here answers this.

## 7. Theoretical risks and likely objections

1. Advocacy bias. INFERENCE. Roger opened issues 162 and 164 and wrote PR 169. A reader may expect the paper to defend the reports. The manuscript should disclose this and state each reading with its support and its difficulties.
2. Conflating software conventions with IIT 4.0 axioms. INFERENCE. PyPhi's identity up to unit relabeling, and its connectivity filter, are implementation choices documented in the repository. S1 does not state the first, and Eq. 45 does not state the second. The manuscript should describe them as PyPhi's readings, not as axioms.
3. Overclaiming relevance to algorithmacy. INFERENCE. The review does not test algorithmacy. A link to the lab belongs outside the argument, with the in silico scope and the validation gap stated.
4. Treating invariance as decisive. INFERENCE. In both issues, a demand for invariance rules out a dependence and leaves more than one invariant rule. A manuscript that presents invariance as settling either issue would overreach.
5. Citing global isomorphism results for local relabeling. SOURCE, Stage 2 section 3.2: S16 concerns isomorphisms that include global recodings. A local relabeling does not mix units.
6. Using unchecked derivations. INFERENCE. Sections 3.4 and 4.4 of Stage 2 hold under stated assumptions, with the limits recorded in sections 3.3 and 3.4 above. The count 404 of 1,573 matches the saved output once its grouping is stated.
7. Mixing commits. SOURCE, Stage 2: example 1 of issue 164 and `pre_specificity_phi` changed between commits. Every number needs its commit.
8. Calling either behavior a bug. SOURCE, Stage 2 section 13: both behaviors follow the documented rule. The manuscript should not call them errors in its own voice.
9. Consciousness claims. INFERENCE. IIT is a theory of consciousness, and the review discusses IIT. Discussing the theory does not license any claim that a modeled system, platform, or organization is conscious. The lab borrows Φ for causal irreducibility only.
10. Collapsing invariance into legibility. INFERENCE. More documentation can tell users which declaration to record. It does not decide which rule is intended. The manuscript should keep the interpretive question separate from guidance for users.

## 8. Stage 2 leads addressed

| lead | outcome |
|---|---|
| Keep algorithmacy to an optional bounded note | Done. Sections 1.2, 1.3, and 3.6. The manuscript is advised not to mention algorithmacy. |
| Sharpen the senses of sameness | Done in part. Section 3.1 separates unit permutation, local state alphabet symmetry, and no renaming. Section 3.5 separates neighbor constructs by scope. |
| Check section 3.4 and present it as a clarification | Done. Section 3.3. Valid under stated assumptions. Relations unchecked. |
| Do not turn interpretation tables into recommendations | Done. Sections 3.1, 3.2, and 5. |
| Do not cite legacy lab studies as evidence on 2.0 | Done. Section 2 and section 4. |
