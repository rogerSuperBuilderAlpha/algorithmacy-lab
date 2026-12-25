# Representation Invariance in PyPhi and IIT 4.0

Roger Hunt

## Abstract

PyPhi computes integrated information for discrete systems under integrated information theory (IIT) 4.0, and two open issues on its repository ask whether its results stay the same when a description of a system changes. In issue 162, swapping the names of one unit's two states turns a positive system integrated information into a null result, because the tied cause-effect structures no longer match under a permutation of units. In issue 164, structure integrated information at zero system integrated information still depends on whether a declared connectivity matrix includes an unused connection, because the matrix decides which effect purviews can tie. This review surveys how the IIT 4.0 and PyPhi literature treats representation invariance, local state alphabet symmetries, and connectivity based purview eligibility, and it reports reruns of both examples on three commits. The S1 supplement excuses a tie in structure integrated information only when the structures are actually identical from the intrinsic perspective, and it does not define that phrase or mention state labels. The definition of the effect purview ranges over all purviews within the system, while two comments in PyPhi's source disagree about whether a purview unit without a link can belong to an irreducible purview. The review states the competing readings of each issue with what favors each one and what counts against it. It settles neither issue, and the intended readings can come only from the IIT authors.

**Keywords:** integrated information theory, PyPhi, representation invariance, tie resolution, state relabeling, purview eligibility

## 1. Introduction

On December 23, 2026, three issues were opened on the repository of PyPhi, the reference software for computing integrated information (Mayner et al., 2018, 2026; rogerSuperBuilderAlpha, 2026a, 2026b, 2026d). Each issue asks whether PyPhi reports the same result for descriptions that appear to represent the same system. Issue 163 concerned the order in which units are listed, and it was closed after pull requests 169 and 171 were merged (rogerSuperBuilderAlpha, 2026a, 2026c). Issues 162 and 164 remain open. Issue 162 concerns swapping the two state names of one unit, and issue 164 concerns whether the connectivity matrix passed to PyPhi changes structure integrated information when system integrated information is zero.

The two open issues share a question about representation. A computed quantity is invariant under a change of description when every description of the same system gives the same value. To decide whether a quantity is invariant, one must first decide which changes of description leave the system the same. The literature on integrated information discusses ties, global isomorphisms, and whether integrated information is well defined, mostly for IIT 3.0 (Barrett & Mediano, 2019; Hanson & Walker, 2019, 2023; Krohn & Ostwald, 2017; Moon, 2019). In the sources surveyed for this review, I found no work that separates unit permutation, local state relabeling, and global recoding within the IIT 4.0 tie rule, or that examines whether connectivity based purview filtering stays lossless under the partitions of IIT 4.0. That search covered the papers held in the PyPhi repository, a limited set of web searches, and targeted reading, so the gap is bounded by it.

Two questions organize the review. The first asks how the IIT 4.0 and PyPhi literature treats representation invariance and local state alphabet symmetries, and which readings of issue 162 that literature leaves open. The second asks how the same literature treats connectivity based purview eligibility, and which readings of issue 164 it leaves open. The review does not recommend an outcome for either issue. Below, I describe the materials and method, set out the relevant parts of IIT 4.0 and PyPhi, examine each issue with its competing readings, compare those readings in a table, and close with the limits of the evidence and the questions that remain open.

## 2. Materials and Method

The primary record is the exchange on the PyPhi repository between the reporter, who opened the three issues and wrote pull request 169, and the repository owner, Will Mayner (Mayner, 2026a, 2026b; rogerSuperBuilderAlpha, 2026a, 2026b, 2026c, 2026d). The issues name `main` at commit `07793e66`. Mayner reproduced the reported behaviors on `main` at `edbc1750` (Mayner, 2026a, 2026b). The current `main` at the time of the survey was `ce6ca31e`, which contains the merged changes from pull requests 169 and 171. The survey also read the PyPhi source and documentation at these commits, the IIT 4.0 paper and its supplements, the PyPhi paper, and later work on ties, isomorphism, and causal models (Albantakis et al., 2023; Mayner et al., 2018, 2026).

The issue scripts were rerun unchanged on the three commits, with Python 3.13 and NumPy 2.5.5. These reruns check the reported numbers and show which behaviors persist. They do not decide which reading of either issue is intended. Some material named in the issues is not public, including a census of 16,384 systems, a separate NumPy implementation, and four lab studies, so this review does not use that material as evidence. Test counts and timings reported by the authors of the pull requests were not repeated and are not used here.

## 3. Background: Ties, Identity, and Connectivity in IIT 4.0 and PyPhi

IIT 4.0 identifies a complex as a substrate that satisfies its postulates, and it assigns to a complex a cause-effect structure whose integrated information is written Φ (Albantakis et al., 2023, p. 29). System integrated information, written φ_s, measures how much the system as a whole constrains its past and future. When several specified states of a system tie, PyPhi follows a ladder of postulates drawn from the S1 supplement (Albantakis et al., 2023, S1 Text; Mayner et al., 2026). Readings tied at a positive φ_s are compared on Φ. If they still tie, the system qualifies only when the tied structures count as identical, and otherwise PyPhi returns a null result with the reason `NONUNIQUE_SYSTEM_STATE`.

The S1 supplement states the identity condition in one clause: the system does not qualify as a complex "(unless the cause-effect structures are actually identical from the intrinsic perspective, in which case the tie would be extrinsic and not a violation of the information postulate)" (Albantakis et al., 2023, S1 Text, p. 3). The supplement gives no test for this identity, and it does not mention permuting units or renaming states. It attributes ties to symmetries in the substrate and expects them to be unlikely in realistic systems (Albantakis et al., 2023, S1 Text, p. 2). The main paper lists tie resolution among algorithmic choices that remain open to further evaluation (Albantakis et al., 2023, p. 40).

PyPhi reads an extrinsic tie as one whose tied structures are "intrinsically identical (isomorphic up to a relabeling of the units)" (Mayner et al., 2026, `docs/howto/tie-breaking.md`, lines 192 to 193). Its comparison function asks whether two structures are "equal up to a bijection of their node indices" (Mayner et al., 2026, `pyphi/automorphism.py`, lines 995 to 997). The recorded content of a structure includes the mechanism state and each purview's specified state, and the mapping moves unit indices only. This reading is documented and implemented in PyPhi. The S1 text does not state it.

Connectivity enters PyPhi through an optional matrix. PyPhi's documentation says that without a matrix it "assumes every unit may influence every other, which is always correct and only slower" (Mayner et al., 2026, `docs/howto/build-substrate.md`, lines 56 to 57). It also says that "declaring an unused connection is allowed" (Mayner et al., 2026, `docs/conventions.md`, line 199). The current documentation adds one exception: "The one exception is Φ when φ_s = 0: without the matrix PyPhi also considers purviews that the matrix rules out, and one of these can tie with the best purview and be reported" (Mayner et al., 2026, `docs/howto/build-substrate.md`, lines 57 to 60).

The status of Φ when φ_s = 0 matters for issue 164. IIT 4.0 assigns the cause-effect structure to a complex, which "does not exist as such" but exists unfolded into its structure (Albantakis et al., 2023, p. 29). PyPhi's documentation says that the structure of a system with φ_s = 0 "remains available for analysis and comparison" (Mayner et al., 2026, `docs/theory/intrinsic-information.md`, lines 174 to 176). The two statements concern different uses, since one assigns a structure to an existing complex and the other keeps a computed structure available for comparison.

## 4. Issue 162: Renaming One Unit's States

### 4.1 The Reported Behavior

Issue 162 uses two units, A and B, each of which takes the exclusive or of both, in state (1, 1). The renamed system swaps the names of A's two states, so its state is (0, 1). The reporter writes that "Swapping the names of a unit's two states (0 for 1) describes the same system" (rogerSuperBuilderAlpha, 2026d). On `07793e66`, the original naming gives φ_s of 1.0 under `iit4_2023` without noise, 0.923441 under `iit4_2023` with noise 0.05, and 0.148001 under `iit4_2026` with noise 0.05. The renamed system returns a null result with the reason `NONUNIQUE_SYSTEM_STATE` in all three settings (rogerSuperBuilderAlpha, 2026d). The reruns reproduced these values on `07793e66`, `edbc1750`, and `ce6ca31e`.

Mayner reproduced the behavior on `edbc1750` and added a noise level of 1/16, at which both probabilities and their complements are exactly representable in binary. Under the 2026 preset, the original system then has φ_s of about 0.186219, and the renamed system returns the null result (Mayner, 2026a). He wrote that "The present comparison permits a permutation of units" and that "Swapping two units after recoding just one of them can require swapping the local state labels as well" (Mayner, 2026a). He referred the question of which local state relabelings should be allowed to the IIT authors and left the issue open, because the answer changes whether a system qualifies as a complex.

The reporter explains the difference through the tied cause states. In the original naming they are (1, 0) and (0, 1), which swapping A with B exchanges. "After the renaming they are (0,0) and (1,1), which no reordering of units exchanges" (rogerSuperBuilderAlpha, 2026d). A check on `ce6ca31e` found one map between the renamed tied structures, the swap of A and B combined with a flip of both units, which is the operation Mayner describes. The reporter adds that PyPhi "seems to apply the rule as documented" (rogerSuperBuilderAlpha, 2026d). The reruns also covered the deterministic case under `iit4_2026`, which the issue table does not list, and there φ_s is 0 under every naming, with no null reason.

### 4.2 Three Kinds of Renaming

The literature uses relabeling for different operations, and the review keeps three of them apart. A unit permutation changes the order or names of units. PyPhi treats structures that match after a unit permutation as identical, and in causal modeling, permuting variable labels counts as an exact transformation (Mayner et al., 2026; Rubenstein et al., 2017, p. 4). A local state relabeling changes the names of one unit's states while keeping the units and their wiring. A global state recoding is a one-to-one map on whole system states, which may mix units.

The three operations differ in what they preserve. IIT 4.0 does not treat systems related by a global recoding as equal, since its Figure 8 shows systems that share global dynamics and differ in φ_s and Φ (Albantakis et al., 2023, pp. 36-37). Hanson and Walker argue that a theory of consciousness should be invariant under isomorphisms of the state transition diagram, and their isomorphisms include global recodings (Hanson & Walker, 2019, p. 1). Portillo and Soler-Toscano show that such recodings preserve the probabilities and the specified cause and effect, and they add that "They can differ only in the quantities that involve partitions" (Portillo & Soler-Toscano, 2026, p. 8). A local relabeling does not mix units, so every partition keeps its meaning. It is therefore a weaker demand than invariance under global recoding, and results about global isomorphisms do not transfer to issue 162 without this distinction.

### 4.3 What the Sources Say About State Names

Several passages bear on state names, and they concern questions other than ties. The IIT group's paper on intrinsic units says of a micro unit's two states that "One state is simply the complement of the other, whichever state is picked, with no further qualification" (Marshall et al., 2026). An IIT paper on actual causation calls a model "equivalent to an OR-gate, as can be seen by switching the state labels of A" (Albantakis et al., 2019, p. 17). PyPhi's documentation on macro units says that "A mapping and its complement describe the same unit with its two macro state labels swapped" (Mayner et al., 2026, `docs/theory/macro-units.md`, lines 50 to 51).

Other features of the theory point the other way. IIT requires that every property of an experience be accounted for by a property of the cause-effect structure, and the structure records specified states (Albantakis et al., 2023, pp. 5-6, 30). One can therefore ask whether a specified state that matches a unit's current state differs intrinsically from one that does not. The first group of passages suggests that a state's name carries no content of its own. Neither group settles whether two tied structures that match after renaming states are identical from the intrinsic perspective.

### 4.4 The Diagnostic Value Across Commits

When PyPhi returns a null result for `NONUNIQUE_SYSTEM_STATE`, it stores the tied φ_s in `pre_specificity_phi`. The issue 162 table reports that this diagnostic equals the original φ_s in each listed setting on `07793e66` (rogerSuperBuilderAlpha, 2026d). On `edbc1750` and `ce6ca31e`, the diagnostic differs from the original φ_s at several decimal noise levels. Under `iit4_2023` with noise 0.05, for example, the original φ_s is 0.923441 and the diagnostic for the renamed system is 0.461721. At 1/32, 1/16, 1/8, and 1/4 the values agree under both presets.

A bisection traced the change to commit `36aa2b27`, whose decision note says that close comparisons use stored probabilities as rational numbers. One proposed explanation is that decimal noise and its complement are not exactly complementary in binary floating point, so the stored values break a tie between cuts and the selected cut has half the raw loss. This explanation was inferred from the documentation and the pattern of noise levels, and the selected cut was not traced. The difference bears on the diagnostic only. It does not bear on which result in issue 162 is intended, and it does not question the values reported for `07793e66`.

Mayner wrote that the diagnostic "helps diagnose the disagreement" and that "Using it unconditionally would also bypass the exclusion of genuinely different readings" (Mayner, 2026a). The S1 supplement disqualifies a system whose tied structures are not identical, so replacing every such null result with the diagnostic would remove that test (Albantakis et al., 2023, S1 Text, p. 3). The reporter's statement that the diagnostic removed every difference in a census cannot be checked, because the census is not public.

### 4.5 A Clarification About Naming Independence

A short formal argument, derived during the survey and checked once afterward, clarifies what independence from state naming requires. Let G be the group of unit permutations combined with flips of unit state labels, and let H be the set of maps that the identity test allows. If a change of description g turns structures S and T into gS and gT, then a map h takes S to T exactly when the conjugate of h by g takes gS to gT. A test that asks whether some allowed map relates the two structures therefore gives the same verdict under every change of description exactly when conjugating H by every element of G returns H. When H is a subgroup, this condition is normality.

The argument rests on three assumptions. A change of description must act on structures through the same group that supplies the candidate maps, the allowed set must not itself depend on the description, and the verdict must depend only on whether some allowed map relates the structures. Under these assumptions, the present rule allows unit permutations and no flips, and for two or more units that set is not normal in G. This is why the verdict can change with the naming.

Several limits apply. The executed check compares distinction records only, which hold the mechanism, its state, the cause and effect purviews with their states, and φ. The upstream signature also includes relations, and relations were not checked, although each printed case has one distinction. At least three subgroups give a verdict independent of naming: the identity alone, the maps with an even number of flips, and all permutations and flips. A naming independent rule need not form a subgroup at all, since the test could instead record each specified state as the same as, or different from, the unit's current state. For binary units this removes the state names, while for units with three or more states the other states remain distinct from each other.

The clarification shows that the present rule is not independent of state naming. It does not show which rule IIT 4.0 intends. Enlarging the allowed set can only excuse more ties. Under the strict choice, in which only the identity counts, both namings of the example would be null if the two tied structures are not literally equal, and the saved output lists no identity map among the maps found. Under the permissive choice, the renamed example would qualify.

### 4.6 Competing Readings

Four readings of issue 162 appear in the sources and the survey, and Table 1 compares three of them. The first keeps the present rule, under which only unit permutations count. It is documented and implemented, it limits the exception to matches that keep recorded states, and S1 requires actual identity (Albantakis et al., 2023, S1 Text, p. 3; Mayner et al., 2026). Against it, the verdict depends on the naming of states, and no source read explains why unit names are extrinsic while state names are not.

The second reading counts local state alphabet symmetries as well. It draws on the statement that one state of a micro unit is the complement of the other, on the switched labels in the actual causation paper, and on PyPhi's treatment of complement mappings for macro units (Albantakis et al., 2019, p. 17; Marshall et al., 2026; Mayner et al., 2026). Against it, S1 does not say that local relabelings count, and the passages cited concern other questions. A rule that combines flips with permutations would also need a choice among several naming independent options, as section 4.5 shows.

The third reading counts no renaming at all. S1's wording can be read strictly, and Moon argued, in an IIT 3.0 setting, that none of several tied maxima can be the genuine one (Moon, 2019, p. 10). Against it, this reading would disqualify symmetric systems that now qualify, including the original naming of the example. Hanson and Walker report that Moon's rule removes integration from systems that are clearly integrated (Hanson & Walker, 2023).

The fourth reading treats the case as an artifact of idealized models, since S1 expects such ties to be unlikely in realistic systems (Albantakis et al., 2023, S1 Text, p. 2). Against it, small models serve for testing and teaching, and the example persists at every positive noise level tested, so indeterminism alone does not remove it. Earlier arguments that ties leave integrated information underdetermined target IIT 3.0 or earlier versions, while S1 was written to address ties in IIT 4.0 (Hanson & Walker, 2023; Krohn & Ostwald, 2017; Moon, 2019). The reporter poses the question without asking for a named fix, and writes "I can't tell which of the two results is the intended one, but both can't hold for one system" (rogerSuperBuilderAlpha, 2026d). That second clause depends on the premise that renaming is only a change of description, which S1 does not state. Mayner assigns the question to the IIT authors (Mayner, 2026a).

## 5. Issue 164: Connectivity Declarations at φ_s = 0

### 5.1 The Reported Behavior and What Changed

Issue 164 reports that passing the true connectivity matrix can change `big_phi`, the structure integrated information, up or down, while φ_s was 0 in every case found (rogerSuperBuilderAlpha, 2026b). Example 1 has three units, where A becomes B AND C, B becomes B OR C, and C becomes A. On `07793e66`, state (0, 1, 0) gave Φ of 0.276692 with the true matrix and 0.553383 without it, and state (0, 1, 1) gave 1.799123 and 2.306391. The reporter attributed this difference to which of two tied cause states was reported, and noted that each value was the same in all six unit orders (rogerSuperBuilderAlpha, 2026b).

Pull request 169 addressed this mechanism by choosing the reported state at φ_s = 0 from the system's own dynamics, and pull request 171 incorporated it (rogerSuperBuilderAlpha, 2026a, 2026c). Mayner reported that after pull request 169 the same cause state is selected with and without `cm`, with Φ of about 0.276692 and 1.799123 for the two starting states (Mayner, 2026b). On `ce6ca31e`, example 1 gives the same Φ with and without the matrix in both states, and a third example from the issue, which gave 4.181954 with the true matrix and 3.905262 without it on `07793e66`, gives 4.181954 either way. Issue 163, which concerned unit order, was closed after pull request 171, with a documented bound: exact invariance under unit order holds while at most 5,040 relabelings of the units are equivalent, and an unresolved fallback can still change Φ (Mayner et al., 2026, `docs/howto/tie-breaking.md`, lines 206 to 217).

Example 2 remains open. It has three units, where A becomes (NOT B) OR C, B becomes NOT A, and C is always 0, in state (0, 0, 0). Φ is 2.330075 with the true matrix and 2.830075 with no matrix or with an unused A→C connection, while an unused B→C connection leaves Φ at 2.330075 (rogerSuperBuilderAlpha, 2026b). The reporter writes that "When A→C is declared, {B} and {B, C} tie at φ = 1 and PyPhi takes the larger one. When it is not declared, {B, C} does not appear among the ties" (rogerSuperBuilderAlpha, 2026b). These values reproduce on all three commits. Mayner wrote that "This second case needs a separate decision about purview eligibility" and advised that comparisons in the meantime "use the same connectivity declaration throughout and record it alongside any Φ reported for a reducible system" (Mayner, 2026b).

The output of example 2 labels the true matrix run "Null" and the other runs "Syst". The label is the first four letters of the result's class name. "Null" marks a null system irreducibility analysis with the reason `NO_STRONG_CONNECTIVITY`, and "Syst" marks an ordinary analysis with φ_s = 0. The label and the change in Φ are separate effects, since the unused B→C connection changes the label and leaves Φ at 2.330075.

### 5.2 Purview Eligibility in the Theory and the Code

IIT 4.0 defines a mechanism's effect purview as the one with the maximum integrated information "across all possible purviews" within the system (Albantakis et al., 2023, p. 24, Eq. 45). The definition uses transition probabilities, and no separate connectivity matrix appears in it. The PyPhi paper says that "Because the TPM completely specifies the system, providing a CM is not necessary" (Mayner et al., 2018, p. 4). When purviews tie, the S1 supplement selects the purview that maximizes the structure's Φ (Albantakis et al., 2023, S1 Text, p. 3).

The connectivity filter in PyPhi was justified in 2018 by factorization. If a mechanism and a purview can be split into two groups with no edges between them, the repertoire factorizes and φ = 0, so the purview can be skipped (Mayner et al., 2018, p. 18). The same paper says that assuming full connectivity "guarantees correct results" (Mayner et al., 2018, p. 5). That justification describes IIT 3.0.

IIT 4.0 uses disintegrating partitions, in which a part that contains the whole mechanism must have an empty purview part (Albantakis et al., 2023, p. 23, Eq. 38). The set of partitions was updated so that partitions always disintegrate the mechanism (Albantakis et al., 2023, S2 Text, p. 5; Barbosa et al., 2021, p. 6). For a mechanism with one unit, the only partition severs every connection to the purview. The factorization that separates an unlinked purview unit from the whole mechanism is therefore no longer a permitted partition, although the 2018 argument still holds when each group contains part of the mechanism.

Two comments in the current PyPhi source describe unlinked purview units differently. One says that "Any other unit is isolated from the mechanism, so it cannot belong to an irreducible purview" (Mayner et al., 2026, `pyphi/core/repertoire_algebra.py`, lines 3003 to 3004). The other says that "A purview unit without a link is different. No disintegrating partition keeps the whole mechanism in one part with a proper subset of the purview, so severing that unit also severs links, and φ can be positive" (Mayner et al., 2026, `pyphi/formalism/iit4/_dependence.py`, lines 24 to 26). The first statement fits IIT 3.0 partitions and is stronger than the second allows for IIT 4.0 partitions. Neither issue cites these passages, and no source found says whether a declared graph may limit the purviews in Eq. 45.

The code also bounds the effect of adding unlinked units. Extending a purview by units without links to the mechanism scales its minimum raw loss by p, the unconstrained probability of the added effect state or the uniform probability of the added cause state (Mayner et al., 2026, `pyphi/formalism/iit4/_purview_extensions.py`, lines 1 to 20). When p is below 1, the extended purview loses, so filtering it out leaves the winner unchanged. When p equals 1, the extended purview ties, and removing it can change the structure. In example 2, evaluating mechanism A over {B, C} directly gives φ = 1.0 under every declared matrix, while the purview search returns {B, C} only when A→C is declared or no matrix is given.

### 5.3 Why the Effect Appears Only at φ_s = 0

A second argument, also derived during the survey, explains why the documented exception is confined to φ_s = 0. An added effect state has p = 1 only if the unit takes that state with certainty whatever the rest of the system does. Such a unit has no effective input from the system. A system of two or more units that contains such a unit is not strongly connected in effect, so φ_s is 0. An added cause state has p of at most 1/2 for a binary unit, so it does not produce a tie by this scaling.

Two seeded samples of small binary systems on `ce6ca31e` are consistent with this argument. Among three unit systems with a deterministic constant unit, Φ differed between the matrix of effective connections and no matrix in 404 of 1,573 cases. That count pools deterministic systems, constant systems, and noisy systems that contain a deterministic constant unit, for one preset, and the two presets give identical counts. In the four unit sample, Φ differed in 58 of 116 cases flagged as having a deterministic constant unit, a count that includes 13 noisy cases in which Φ stayed the same. No system without a constant unit showed a difference, and no φ_s changed in either sample.

The argument matches these samples and is not a general proof for all finite systems. Its steps assume that the unconstrained probability is a mixture giving every previous state positive weight, and that the strong connectivity test for φ_s follows effective connections. It addresses ties created when an unlinked unit extends a purview, and it does not exclude other ways in which a declared matrix might change a purview search. Multi valued units, macro units, and other purview mechanisms remain open. The argument says nothing about which eligibility rule is intended.

### 5.4 What Φ Means When φ_s = 0

For its one reducible example, the IIT 4.0 paper reports that the system splits into three smaller complexes and discusses their structures, and it gives no Φ for the reducible whole (Albantakis et al., 2023, p. 37). In IIT 3.0, a pair of photodiodes that is not a complex "generates no quale" (Oizumi et al., 2014, p. 19). In the primary sources read, Φ for a reducible candidate has no stated interpretation as a quantity of consciousness. The number can still be computed from the same equations, and it is well formed as a calculation once the candidate purviews and tie rules are fixed. Mayner's advice to record the connectivity declaration treats it in this way (Mayner, 2026b).

### 5.5 Competing Readings

Four readings of example 2 appear in the survey, and Table 1 compares three of them. The first holds that every purview within the system is eligible, whatever matrix is passed. Eq. 45 ranges over all purviews, the S1 supplement prefers the purview that gives more Φ, and the dependence note in PyPhi's source says that φ can be positive for a purview with an unlinked unit (Albantakis et al., 2023, p. 24, S1 Text, p. 3; Mayner et al., 2026). Against it, a unit that nothing in the system affects may not meet the requirement that a unit take a difference, and counting it as part of an effect credits the mechanism with a unit it does not influence (Albantakis et al., 2023, p. 4).

The second reading holds that a purview unit needs an effective connection from the mechanism. A measure of intrinsic information is required to be zero when there is no causal connection (Barbosa et al., 2020, p. 3). Against it, that requirement is a property of the measure rather than a rule for each unit in a purview, and Eq. 45 states no such restriction. This reading would also change results when no matrix is passed.

The third reading treats the declared matrix as part of the model, as the documentation now describes. It is documented, and users can hold it fixed (Mayner et al., 2026). Against it, the PyPhi paper says that the transition probabilities completely specify the system (Mayner et al., 2018, p. 4). The fourth reading holds that the difference needs no resolution, since φ_s and complex membership are unaffected in all cases seen, and no existing whole specifies the structure at φ_s = 0. Against it, the library reports the number and the documentation supports comparing it.

The first two readings would both make Φ independent of unused declarations, in opposite directions: 2.830075 under the first and 2.330075 under the second for example 2. Independence from the declaration therefore does not choose between them, just as naming independence does not choose between the options in section 4.5.

## 6. Comparing the Readings

Table 1 compares the readings of both issues against the IIT 4.0 sources, the PyPhi implementation at `ce6ca31e`, and an invariance criterion. It does not rank them.

Table 1

*Competing Readings of Issues 162 and 164*

| Issue | Reading | IIT 4.0 sources | PyPhi at `ce6ca31e` | Invariance criterion |
|---|---|---|---|---|
| 162 | Unit permutation only | S1 requires structures actually identical from the intrinsic perspective and gives no test (Albantakis et al., 2023, S1 Text, p. 3) | The comparison searches bijections of node indices, and state labels are discrete content | Independent of unit order; not independent of local state renaming, as the example shows |
| 162 | Local state alphabet symmetry also counts | Passages on complementary micro states and switched labels concern other questions; S1 is silent (Albantakis et al., 2019; Marshall et al., 2026) | Not implemented in the identity test; the macro units page treats complement mappings as swapped labels | Can be independent of naming, but more than one such rule exists |
| 162 | No renaming counts | A strict reading of actual identity | Not implemented | Independent of naming; would disqualify some systems that now qualify |
| 164 | All purviews within the system eligible | Eq. 45 ranges over all purviews (Albantakis et al., 2023, p. 24) | Without a matrix, the search can include purviews that a declared matrix filters out | Independent of the declared matrix; gives 2.830075 in example 2 |
| 164 | Purview units need an effective connection | Zero measure without causal connection, stated as a property of the measure (Barbosa et al., 2020, p. 3) | The filter removes purviews with units unreachable from the mechanism against the matrix | Independent of unused declarations if effective connections are used; gives 2.330075 in example 2 |
| 164 | Declared matrix is part of the model | No IIT 4.0 source read says so; the PyPhi paper says the TPM completely specifies the system (Mayner et al., 2018, p. 4) | Documented, with an exception noted for Φ at φ_s = 0 | Depends on the declaration; comparable when the declaration is held fixed and recorded |

The two issues share a form. In each, a requirement of invariance rules out the present dependence and leaves at least two invariant rules standing, so the choice among them rests on the theory. They differ in consequence. Issue 162 changes whether a system qualifies as a complex, while issue 164 changes a reported number for a system that does not qualify. The sources also use several senses of sameness, including the same transition diagram, the same units and probabilities up to local names, and the same unfolded structure (Albantakis et al., 2023, S1 Text; Hanson & Walker, 2019). Much of the disagreement can be stated as which sense is meant.

Neighboring constructs offer vocabulary for changes of description without supplying a rule for IIT 4.0. Exact transformations of causal models treat permuting variable labels as preserving interventions (Rubenstein et al., 2017). Replacing multi valued units with binary ones can alter causal structure, so any rule for state relabeling would also need to cover units with more than two states (Gomez et al., 2021). PyPhi's roadmap records that a cause-effect structure does not determine its substrate up to isomorphism, even for complexes, and leaves a general solver for equivalence of structures to work after version 2.0 (Mayner et al., 2026, `ROADMAP.md`).

## 7. Limitations and Open Questions

The evidence has several limits. The reruns cover the examples in the issues and small seeded samples, and they do not estimate how often either behavior occurs. The census of 16,384 systems, the separate NumPy implementation, and the four lab studies named in the issues are not public, so their reports remain unchecked. The group argument compares distinction records only, and the constant unit argument is consistent with samples rather than proved. Page pins for several critical sources refer to arXiv versions, and the intrinsic units paper was read in published text without page numbers. The search was not systematic.

Several questions remain open. The first asks what "actually identical from the intrinsic perspective" requires: literal equality, equality up to unit permutation, or equality up to unit permutation and local state relabeling. A second asks whether an allowed map must fix the current state and act together on the mechanism, cause, and effect states. A third asks how any rule for state relabeling would extend to units with three or more states. A fourth asks whether relation records change the maps found in the issue 162 example. A fifth asks whether Eq. 45 allows a declared graph to restrict eligible purviews, and how the two source comments on unlinked purview units should be reconciled. A sixth asks whether the constant unit argument can be proved for all finite systems. Only the IIT authors can say what the S1 phrase was intended to cover.

## 8. Conclusion

This review sets out what the IIT 4.0 and PyPhi sources say about two open questions of representation. On `ce6ca31e`, renaming one unit's states can still turn a positive φ_s into a null result, and Φ at φ_s = 0 can still depend on an unused declared connection. Both behaviors follow documented rules in PyPhi. The S1 supplement does not define the identity it requires, and the two source comments on unlinked purview units disagree. The review maps the readings that remain open and the evidence each one draws on. Its boundary lies at the intended meaning of the theory, which the sources surveyed here do not settle and which the IIT authors would need to state.

## Disclosures

Roger Hunt (GitHub account `rogerSuperBuilderAlpha`) opened issues 162, 163, and 164 on the PyPhi repository and authored pull request 169. This review was drafted with AI assistance. [Roger to state his own review and changes]

## References

Albantakis, L., Barbosa, L., Findlay, G., Grasso, M., Haun, A. M., Marshall, W., Mayner, W. G. P., Zaeemzadeh, A., Boly, M., Juel, B. E., Sasai, S., Fujii, K., David, I., Hendren, J., Lang, J. P., & Tononi, G. (2023). Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms. *PLOS Computational Biology*, *19*(10), Article e1011465. https://doi.org/10.1371/journal.pcbi.1011465

Albantakis, L., Marshall, W., Hoel, E., & Tononi, G. (2019). What caused what? A quantitative account of actual causation using dynamical causal networks. *Entropy*, *21*(5), Article 459. https://doi.org/10.3390/e21050459

Barbosa, L. S., Marshall, W., Albantakis, L., & Tononi, G. (2021). Mechanism integrated information. *Entropy*, *23*(3), Article 362. https://doi.org/10.3390/e23030362

Barbosa, L. S., Marshall, W., Streipert, S., Albantakis, L., & Tononi, G. (2020). A measure for intrinsic information. *Scientific Reports*, *10*(1), Article 18803. https://doi.org/10.1038/s41598-020-75943-4

Barrett, A. B., & Mediano, P. A. M. (2019). The Phi measure of integrated information is not well-defined for general physical systems. *Journal of Consciousness Studies*, *26*(1-2), 11-20. https://doi.org/10.48550/arXiv.1902.04321

Gomez, J. D., Mayner, W. G. P., Beheler-Amass, M., Tononi, G., & Albantakis, L. (2021). Computing integrated information (Φ) in discrete dynamical systems with multi-valued elements. *Entropy*, *23*(1), Article 6. https://doi.org/10.3390/e23010006

Hanson, J. R., & Walker, S. I. (2019). Integrated information theory and isomorphic feed-forward philosophical zombies. *Entropy*, *21*(11), Article 1073. https://doi.org/10.3390/e21111073

Hanson, J. R., & Walker, S. I. (2023). On the non-uniqueness problem in integrated information theory. *Neuroscience of Consciousness*, *2023*(1), Article niad014. https://doi.org/10.1093/nc/niad014

Krohn, S., & Ostwald, D. (2017). Computing integrated information. *Neuroscience of Consciousness*, *2017*(1), Article nix017. https://doi.org/10.1093/nc/nix017

Marshall, W., Findlay, G., Albantakis, L., & Tononi, G. (2026). Intrinsic units: Identifying a system's causal grain. *Neuroscience of Consciousness*, *2026*(1), Article niag013. https://doi.org/10.1093/nc/niag013

Mayner, W. [wmayner]. (2026a). Re: *Renaming one unit's states can turn φ_s > 0 into a null SIA (`NONUNIQUE_SYSTEM_STATE`)* [Comment on issue 162]. GitHub. https://github.com/wmayner/pyphi/issues/162

Mayner, W. [wmayner]. (2026b). Re: *At φ_s = 0, structure Φ can depend on whether the true connectivity matrix is passed* [Comment on issue 164]. GitHub. https://github.com/wmayner/pyphi/issues/164

Mayner, W. G. P., Marshall, W., Albantakis, L., Findlay, G., Marchman, R., & Tononi, G. (2018). PyPhi: A toolbox for integrated information theory. *PLOS Computational Biology*, *14*(7), Article e1006343. https://doi.org/10.1371/journal.pcbi.1006343

Mayner, W. G. P., Marshall, W., Albantakis, L., Findlay, G., Marchman, R., & Tononi, G. (2026). *PyPhi* (Version 2.0.0, commit ce6ca31e) [Computer software]. GitHub. https://github.com/wmayner/pyphi

Moon, K. (2019). Exclusion and underdetermined qualia. *Entropy*, *21*(4), Article 405. https://doi.org/10.3390/e21040405

Oizumi, M., Albantakis, L., & Tononi, G. (2014). From the phenomenology to the mechanisms of consciousness: Integrated information theory 3.0. *PLOS Computational Biology*, *10*(5), Article e1003588. https://doi.org/10.1371/journal.pcbi.1003588

Portillo, J. R., & Soler-Toscano, F. (2026). *When does an integrated system have a feedforward twin? Noise, size and the location of integration in integrated information theory* (arXiv:2612.26452). arXiv. https://doi.org/10.48550/arXiv.2612.26452

rogerSuperBuilderAlpha. (2026a). *At φ_s = 0, structure Φ can depend on the order in which units are listed* (Issue No. 163) [Issue]. GitHub. https://github.com/wmayner/pyphi/issues/163

rogerSuperBuilderAlpha. (2026b). *At φ_s = 0, structure Φ can depend on whether the true connectivity matrix is passed* (Issue No. 164) [Issue]. GitHub. https://github.com/wmayner/pyphi/issues/164

rogerSuperBuilderAlpha. (2026c). *Choose the reported state at φ_s = 0 independently of unit order* (Pull Request No. 169) [Pull request]. GitHub. https://github.com/wmayner/pyphi/pull/169

rogerSuperBuilderAlpha. (2026d). *Renaming one unit's states can turn φ_s > 0 into a null SIA (`NONUNIQUE_SYSTEM_STATE`)* (Issue No. 162) [Issue]. GitHub. https://github.com/wmayner/pyphi/issues/162

Rubenstein, P. K., Weichwald, S., Bongers, S., Mooij, J. M., Janzing, D., Grosse-Wentrup, M., & Schölkopf, B. (2017). Causal consistency of structural equation models. In *Proceedings of the 33rd Conference on Uncertainty in Artificial Intelligence*. https://doi.org/10.48550/arXiv.1707.00819
