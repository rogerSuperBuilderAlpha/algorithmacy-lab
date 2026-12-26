# Adaptationism Under Algorithmacy

Roger B. Hunt III

## Abstract

Evolutionary biology has spent more than a century arguing over how much of organic form natural selection explains on its own. That argument has grown sharper as biology shifted from field morphology and abstract population genetics to genome-wide sequencing, horizontal gene transfer, and epigenetic inheritance. In Adaptationism: Past, Present, and Future, Steven Hecht Orzack (2026) reconstructs the history of adaptationism, separates its empirical, explanatory, and methodological forms, defends an empirical ensemble test grounded in optimality models and individual-level variation, and challenges philosophers of biology to catch up with contemporary molecular practice. Yet scholars of digital platforms and human-AI interaction routinely borrow evolutionary language about users "adapting" to algorithms without adopting any of the evidential discipline Orzack demands. Here I show that Orzack's framework simultaneously sharpens and exposes the limits of evolutionary reasoning when applied to algorithmacy, the lived competency of coordinating with another human counterpart through an opaque, adaptive algorithmic intermediary. Orzack's four-proposition ladder, his requirement to measure among-individual heterogeneity of fit, and his analysis of dynamical systems that erase their own history give algorithmacy a rigorous diagnostic toolkit. At the same time, his assumptions of a slowly changing environment, a separable organism and environment, and individual-level fitness maximization fail inside a cooptive intermediary with a Mobius topology (Stark & Vanden Broeck, 2024). Assessing Orzack's Element from an algorithmacy standpoint clarifies which evolutionary methods transfer to platform-mediated coordination and which require a triadic reformulation.

Keywords: adaptationism, algorithmacy, optimality models, cooptive intermediaries, molecular evolution, pluralism

## Introduction

A rideshare driver sits in a parking lot near an airport at midnight and watches the dispatch screen pulse with surge pricing. Three miles away, a traveler refreshes the same app and waits for a fare to drop. Neither person speaks to the other. Both send signals into an automated dispatch system that reads their inputs, weighs regional demand, adjusts prices and queue positions, and assigns a match that neither party controls. When observers describe how the driver learns to park two blocks outside the geofence or how the traveler learns to toggle destinations, they almost always reach for the same biological verb. They say the users have "adapted" to the algorithm.

That casual borrowing hides a serious conceptual problem. Calling platform behavior "adaptation" implies that the algorithm sits still like a climate or a soil type, that the human user adjusts traits to fit it, and that the resulting match maximizes the user's own payoff. Every one of those assumptions deserves scrutiny, and evolutionary biology itself has spent over 150 years fighting over what it takes to prove that a trait is an adaptation at all. Steven Hecht Orzack's Cambridge Element, Adaptationism: Past, Present, and Future (2026), lays out the history, formal structure, empirical standards, and molecular-era transformation of that fight with uncommon clarity and force.

I read Orzack's book from the perspective of algorithmacy. To see what that perspective brings to a work in the philosophy of biology, it helps to place algorithmacy beside the two earlier modes of human coordination it refactors. Oracy is the practice of navigating an ostensive, parochial, directly dyadic environment. People speak and hear in shared physical space, build meaning through immediate sensemaking, and store the record of thought in human memory. Literacy is the practice of navigating a symbolic, representational, moderated dyadic environment. People read and write across distance and time, examine claims through textual deconstruction, and store the record of thought in text. Algorithmacy is the practice and lived competency of navigating an opaque, cooptive, irreducible triadic environment. In an algorithmacy setting, two human counterparts coordinate through an opaque, adaptive algorithmic intermediary that interprets inputs from both sides and commits joint outcomes neither human controls. The core practices shift to intent specification, idempotent interpretation, and governance tracking, and the record of thought lives in the platform itself.

Three commitments govern how I use this framework to evaluate Orzack. First, earlier modes refactor when a new mode arrives. Literacy did not sit politely on top of oracy, and algorithmacy does not sit politely on top of literacy; each new coordinative condition alters how people speak, read, and write across phenomenological, cognitive, and coordinative dimensions. Second, platform coordination takes a Mobius form, folding inside and outside together as the intermediary pulls in assets, attention, and behavioral signals from both counterparts without formal alliance (Stark & Vanden Broeck, 2024). Third, algorithmacy is not legibility. Handing a user a transparency dashboard or a model explanation does not restore dyadic control over an adaptive system. In this respect, the transition from literacy to algorithmacy follows the numeracy model studied by Peters et al. (2006) and Reyna and Brainerd (2023), where practical competency depends on extracting qualitative gist and calibrating action under quantitative uncertainty, leaving behind media-deterministic stories that treat a single communication medium as a total cognitive switch.

Reading Orzack (2026) through this lens produces a split verdict that I want to state plainly at the outset. Orzack gives algorithmacy theory a sharper empirical methodology than most platform scholarship currently possesses. His formal ladder of propositions about selection, his insistence on checking individual-level heterogeneity behind population averages, his treatment of horizontal gene transfer and epigenesis, and his account of how dynamical systems erase their own selective history all expose sloppy causal claims in digital-platform research. Yet when we test the core assumptions of Orzack's adaptationist project against an opaque, cooptive, irreducibly triadic environment, those assumptions break down in specific, instructive ways. In what follows, I first reconstruct Orzack's argument across all eight sections of the Element on his own terms. I then examine where his adaptationist rigor strengthens algorithmacy, where his biological assumptions fail under triadic cooptation, and what a constructive synthesis between the two frameworks looks like.

## Reconstructing Orzack's Argument

Orzack organizes his Element around three temporal anchors: the past of the adaptationism debate, its present philosophical and empirical structure, and its molecular future (Orzack, 2026, p. 1). Throughout the 47 pages of main text, he writes as an active evolutionary biologist who respects conceptual analysis when it serves empirical work and has little patience for philosophy that floats free of contemporary biological data.

### History Without Erasure

Orzack opens Section 1 by correcting a common historical myth. Many recent commentators treat Stephen Jay Gould and Richard Lewontin's 1979 paper, "The Spandrels of San Marco and the Panglossian Paradigm," as the starting gun of the adaptationism debate, or dismiss it as a narrow political attack on sociobiology (Orzack, 2026, pp. 1, 4). Orzack rejects both claims as historical erasure. Gould and Lewontin themselves pointed back to Darwin (1872, 1880), who explicitly denied that evolution operates through natural selection alone and emphasized in 1859 that mammalian limb bones reflect both present selection and inheritance from an ancient common ancestor, a dual influence modern comparative biologists quantify as phylogenetic inertia (Orzack, 2026, p. 2).

The terms of the dispute were already in circulation decades before 1979. Nineteenth-century thinkers including Henry Bates, William Bateson, Francis Galton, Ernst Haeckel, George Romanes, Herbert Spencer, Alfred Russel Wallace, and August Weismann staked out recognizable adaptationist and pluralist claims (Orzack, 2026, p. 2). Lang used the word "adaptationist" in 1928 to describe the view that every distinguishing character of a species exists because of natural selection, and Bateson invoked Voltaire's Dr. Pangloss in 1909 and 1914 to mock teleological storytelling about mammalian origins (Orzack, 2026, pp. 2, 3). By the 1930s, the debate took its modern mathematical shape in the contrast between Ronald Fisher (1930), who treated natural selection as the sole important driver of trait evolution, and Sewall Wright (1931, 1977), who argued that genetic drift also shapes evolutionary trajectories. Both contributed to the Modern Synthesis of the 1940s and 1950s, even as their disagreement over selection's sufficiency persisted (Orzack, 2026, p. 3).

From the 1960s onward, scientific practice diverged along methodological lines. Adaptationists leaned heavily on optimality models that predict the single trait value maximizing individual fitness, while pluralists developed the neutral theory of molecular evolution and phylogenetic comparative methods (Orzack, 2026, pp. 3, 4). Orzack closes Section 1 with a sharp empirical challenge to conventional wisdom: although many authors credit Gould and Lewontin (1979) with improving scientific practice and curbing naive adaptive storytelling, that claim remains unproven. Better testing after 1980 coincided with neutral theory, improved quantitative selection measurements, developmental biology, desktop computing, statistical software, better graduate training, and cladistics. High citation counts alone prove nothing about causal influence on research quality (Orzack, 2026, pp. 4, 5).

### Three Flavors of Adaptationism and Their Critics

In Section 2, Orzack unpacks the three-way taxonomy developed by Elliott Sober, Peter Godfrey-Smith, and himself (Orzack & Sober, 1994a; Sober, 1993, 2000; Godfrey-Smith, 2001). Empirical adaptationism is the claim about nature that natural selection within populations provides a sufficient explanation for the evolution of most traits, making those traits locally optimal compared with plausible alternatives (Orzack, 2026, p. 5). Orzack notes that Alan Grafen's (2014) attempt to prove empirical adaptationism theoretically has been refuted, leaving the claim strictly dependent on empirical evidence (Orzack, 2026, p. 6). Importantly, empirical adaptationism carries a stubborn methodological habit: when data disagree with a predicted optimum, the empirical adaptationist assumes the model is incomplete and revises its assumptions until fit improves, appealing to our imperfect knowledge of nature (Orzack, 2026, p. 6).

Explanatory adaptationism is a different kind of stance. It holds that explaining adaptations is the most important goal of evolutionary biology even if true adaptations are rare (Orzack, 2026, p. 6). Methodological adaptationism is a research strategy: it holds that the best way to uncover a trait's true evolutionary explanation is to begin by building a model in which natural selection is sufficient, while remaining willing to accept that a mismatch between prediction and data may mean the trait is not optimal (Orzack, 2026, p. 6).

Orzack stresses that these three stances are logically independent. Explanatory adaptationism is a value judgment about scientific priorities, neither true nor false. Empirical and methodological adaptationism are separate empirical claims; one can be false while the other holds (Orzack, 2026, p. 7). This independence fuels Orzack's pointed rebuttal of Rose Novick (2026), who argues that every form of adaptationism rests justificatorily on explanatory adaptationism, eliminates empirical and methodological adaptationism by stipulating that any claim acceptable to a structuralist is not adaptationism, and concludes that all adaptationism should be abolished and "replaced with nothing" (Orzack, 2026, pp. 7, 8). Orzack dismantles Novick's universal claim with a single counterexample: his own empirical work on parasitic wasp sex ratios (Orzack et al., 1991) consciously adopts methodological adaptationism while rejecting both explanatory and empirical adaptationism. Calling to abolish a 150-year research program confounds an opinion about scientific goals with a testable empirical hypothesis (Orzack, 2026, pp. 7, 8).

In Section 2.5, Orzack surveys counterclaims to each flavor and applies the same evidential standard to both sides. Critics of empirical adaptationism point to constraints and to environments changing faster than optimal traits can evolve. Critics of explanatory adaptationism prioritize historical description or spontaneous self-organization, such as Stuart Kauffman's "order for free" in mollusk shell pigmentation (Orzack, 2026, p. 8). Critics of methodological adaptationism warn against adaptive storytelling, yet Orzack notes that "methodological anti-adaptationism" commits the exact mirror error when it treats constraints or ancestry as true by default in the absence of evidence, as when Lewin (1980) asserted that land vertebrates have four legs simply because their ancestors did (Orzack, 2026, pp. 8, 9). Better practice is to accept neither an adaptive nor a nonadaptive explanation without evidence. Orzack also evaluates Green et al.'s (2015) proposal for "design thinking," which investigates present-day causal structure without committing to natural selection; he notes the irony that adaptationists also focus on the current environment, though historical knowledge remains indispensable for many traits (Orzack, 2026, p. 9).

### The Multisided Pluralist Debate

Section 3 demonstrates that the old Fisher-versus-Wright binary no longer describes evolutionary biology. Orzack catalogs six distinct pluralisms that differ as sharply from one another as they do from empirical adaptationism (Orzack, 2026, p. 9).

First, paleobiological pluralism argues that macroevolution over deep time is driven by species selection and rare catastrophic events such as meteor impacts, operating independently of or even against within-species natural selection (Orzack, 2026, pp. 9, 10). Second, evolutionary developmental biology, or evo-devo, emphasizes physical and developmental constraints that shape organismal form outside microevolutionary selection (Orzack, 2026, p. 10). Third, Michael Lynch's population-genetic pluralism contends that complex features of metabolic and developmental networks, including modularity and redundancy, can arise through microevolutionary population genetics without natural selection (Orzack, 2026, pp. 10, 11).

Fourth, niche construction rejects George Williams's (1992, p. 484) asymmetrical dictum that "organisms adapt to their environment, never vice versa." Proponents such as Odling-Smee et al. (2003) and Laland et al. (2016) argue that organisms actively alter their environments and thereby modify the selection pressures acting back on them, as beavers do by building dams or humans do through gene-culture coevolution (Orzack, 2026, p. 11). Orzack makes an astute observation here: unlike the first three pluralisms, niche construction focuses exclusively on natural selection and ignores nonadaptive forces, so optimality remains a live possibility under a modified organism-environment nexus (Orzack, 2026, p. 12). He also notes ongoing disputes over what counts as genuine reciprocal causation and observes that most evolutionary biologists have barely altered their daily work in response to niche construction, whereas ecologists have more readily adopted "ecosystem engineering" (Orzack, 2026, p. 12).

Fifth, multilevel selection holds that natural selection operates across levels from selfish intragenomic elements such as B chromosomes up to groups, populations, and ecosystems (Orzack, 2026, pp. 12, 13). Orzack highlights the absence of an agreed conceptual framework for comparing explanations across levels and warns against confusing statistical equivalence with causal equivalence when giving individual-level or kin-selection accounts automatic priority over group selection (Orzack, 2026, p. 13). Sixth, calls for an Extended Evolutionary Synthesis (EES) seek to broaden the Modern Synthesis beyond population genetics to incorporate paleobiology, evo-devo, and niche construction, though EES advocates themselves split along neontological and paleontological lines and Modern Synthesis defenders deny that they are reductionists (Orzack, 2026, pp. 13, 14).

### Testing Adaptationism and Answering Seven Critics

Section 4 forms the methodological heart of the Element. Orzack and Sober (1994a, 1994b, 1996) proposed the "Adaptationism Project" to turn empirical adaptationism from an a priori creed into a testable scientific claim using an ensemble of optimality analyses (Orzack, 2026, p. 14).

In Section 4.1, Orzack distinguishes two classes of optimality models: physical-need models built on aerodynamics or hydrodynamics (such as sponge excurrent pores or bird flight speeds) and frequency-dependent game-theoretic models that solve for an evolutionarily stable strategy (ESS), a trait form that outperforms any rare mutant entering a population where it is common (Maynard Smith, 1982; Orzack, 2026, p. 15). Every optimality model relies on local anchoring assumptions, such as constant bacterial host density when predicting optimal phage lysis time (Orzack, 2026, p. 15). Turning to constraints, Orzack reports an important empirical shift: "hard" constraints that make certain phenotypes impossible (such as mammalian dependence on sexual reproduction) are rarer than early pluralists expected. Most limits are "soft" constraints, now studied as developmental bias and evolvability, where many phenotypes are possible with unequal probabilities (Orzack, 2026, p. 16). Orzack also separates present from past selection: past natural selection can generate a developmental constraint that impedes present natural selection, and local optimality claims always pertain strictly to the current environment (Orzack, 2026, p. 16). Grafen's (1984) "phenotypic gambit," which ignores genetic details on the grounds that mutation will eventually supply optimal variation, remains an open empirical bet about mutation timing and environmental stability, and some ESS equilibria require demographic stochasticity alongside selection to be reached (Orzack, 2026, p. 17).

In Section 4.2, Orzack lays out the formal test structure for any trait T through three propositions (Orzack, 2026, p. 18):

(U) Natural selection played some role in the evolution of T.
(I) Natural selection was an important cause of the evolution of T.
(O) Natural selection is a sufficient explanation of the evolution of T, and T is locally optimal.

Empirical adaptationism generalizes (O) to most nonmolecular traits, say 90 percent of those examined. Propositions (U) and (I) are compatible with pluralism; only (O) discriminates empirical adaptationism from its rivals (Orzack, 2026, p. 18). To test (O) for a specific trait, an investigator compares a plausible "censored" model (invoking only natural selection) against a plausible "uncensored" model (adding drift, constraints, or other forces). Confirming (O) requires three things: quantitative accuracy of the censored model, empirical measurement of individual fitness, and no significant among-individual heterogeneity of fit to the predicted optimum (Orzack, 2026, p. 18).

Orzack illustrates this third requirement with a clean example. Suppose an optimality model predicts an offspring sex ratio of 0.5. If every mother produces five sons and five daughters, the data fit local optimality. If half the mothers produce one son and nine daughters while the other half produce nine sons and one daughter, the population average is still 0.5, yet local optimality fails (Orzack, 2026, pp. 18, 19). That bimodal population supports proposition (I), not proposition (O). Remarkably few published studies actually perform this individual-level heterogeneity check; Orzack and Sober found only Brockmann and Dawkins (1979) and Brockmann et al. (1979) confirming local optimality in digger wasps and Orzack and Parker (1990) and Orzack et al. (1991) disconfirming local optimality while confirming (I) in parasitic wasps, joined recently by Schiessl et al. (2019) on bacterial pyoverdine production without a formal statistical heterogeneity test (Orzack, 2026, p. 19). Typological habits in behavioral ecology and functional anatomy still hide individual variation, even though ensemble biological projects like the Human Genome Project and Genome 10K prove that large-scale collaborative tests are feasible (Orzack, 2026, pp. 19, 20).

In Section 4.3, Orzack answers seven philosophical critics in turn. Against Brandon and Rausher's (1996) charge that centering optimality models biases the test toward adaptationism like "theft," Orzack replies that confirming local optimality in the current environment depends on quantitative outcome and individual uniformity, because genetic drift is vanishingly unlikely to land precisely on the predicted optimum (Orzack, 2026, p. 21). Against Godfrey-Smith (2001) and Godfrey-Smith and Wilkins (2008), who note that more complex uncensored models automatically fit data better, Orzack agrees that information criteria (Burnham & Anderson, 2002) control for complexity and endorses their pragmatic proposal to start with "fine-grained" tests across closely related species before attempting coarse-grained comparisons across invertebrates and vertebrates (Orzack, 2026, pp. 21, 22). Against Sansom's (2003) argument that selection always depends on background constraints and that the debate is mostly rhetorical, Orzack replies that local optimality holds background constraints fixed while testing selection among plausible alternatives, and that Fisher and Wright genuinely do different biology (Orzack, 2026, pp. 22, 23).

Orzack corrects Potochnik's (2009) claim that Orzack and Sober tie the fate of optimality modeling to the truth of adaptationism, pointing out that failed optimality models still reveal impediments to selection (Orzack, 2026, p. 23). Against Rice (2012), who portrays the test as a single-trait enterprise and asks whether optimality models have a "permanent" explanatory role, Orzack notes that the test requires many traits and investigators, that optimality models are anchored in biology, and that dynamical models often converge on static optimality equilibria (Orzack, 2026, pp. 23, 24). Against Elliott Sober's (2020) later argument that token-individual fitnesses are "almost always unknowable" so biology rightly averages over trait types, Orzack cites extensive empirical studies measuring individual fitness and shows that trait averaging obscures stabilizing selection and invents nonexistent meristic values like fractional butterfly wing spots (Orzack, 2026, pp. 24 to 26). He adds a sharp critique of life-history models claiming age-specific death probabilities between 0 and 1 are optimal for an individual who dies only once, insisting that predictions and data must live at the same level, the individual (Orzack, 2026, p. 26).

Orzack reserves his most detailed rebuttal for Mingrong Zhang (2022), who calls empirical adaptationism virtually impossible to test. Orzack answers four objections: pleiotropy is not generically anti-optimal, as Barbitoff et al. (2025) showed across 151,636 gene-to-trait relationships and CRISPR-Cas9 knockouts now allow direct tests; Wright's shifting balance theory is unproven at best; an ensemble test does not require a perfectly representative sample before beginning, any more than geographic speciation or genetic code universality did; and Zhang's worry about aggregating disparate "backward time scales" (200 million years for coelacanth vision versus 20 years for Escherichia coli metabolism) misses that optimality models test natural selection now, assuming the environment changes slowly enough for selection to act (Orzack, 2026, pp. 26 to 29). Orzack closes Section 4 by diagnosing why papers like Zhang (2022) and Novick (2026) keep appearing: citing DiFrisco and Orzack (2026), he blames philosophy of biology's reliance on pure conceptual analysis, "domesticated" textbook concepts, and timeless truths detached from contingent data, urging that philosophers attain at least a senior undergraduate biology major's metacognitive awareness of current research (Orzack, 2026, pp. 29, 30).

### The Molecular Revolution, Sarkar's Challenge, and Scientific Inference

Sections 5 through 8 pivot to the future of the debate. Evolutionary biology has "gone molecular," moving from early typological protein comparisons through 1960s and 1970s gel electrophoresis, which uncovered massive intra-specific enzyme variation, to whole-genome sequencing of tens of thousands of individuals (Orzack, 2026, pp. 30 to 32). Motoo Kimura's (1968, 1983) neutral theory and Tomoko Ohta's (1973) nearly neutral theory upended the older balance-versus-classical dichotomy, turning the absence of natural selection into an informal null hypothesis in population genetics and widening the rift between population geneticists and behavioral ecologists (Orzack, 2026, pp. 31, 32). Yet philosophy of biology, despite its heavy investment in evolutionary topics, has barely engaged this molecular revolution (Orzack, 2026, p. 33).

In Section 6, Orzack maps four molecular developments that reshape adaptationism. First, in Section 6.1, he adds a fourth proposition to the test ladder:

(N) Natural selection played no role in the evolution of T.

Careful definition of molecular traits matters because the first two positions of a DNA codon typically cause amino acid changes (nonsynonymous) while the third often does not (synonymous), altering how selection sees each site (Orzack, 2026, p. 34). Typological claims of enzyme perfection, such as Albery and Knowles's (1976) claim that triosephosphate isomerase is catalytically optimal, collapse when DNA sequence variation is checked (Orzack, 2026, p. 34). The McDonald-Kreitman (1991) test compares within-species polymorphism ratios to between-species fixed divergence ratios, refuting (N) and confirming (U) across many protein-coding loci, while genome-wide scans let investigators measure false-positive adaptive storytelling against false-negative gene-ontology narrowness (Orzack, 2026, p. 35). Direct manipulative experiments using CRISPR-Cas9 outperform indirect frequency inferences because adaptive and neutral models can produce identical allele-frequency distributions (Gillespie, 1977; Orzack, 2026, p. 36).

Second, in Section 6.2, horizontal gene transfer (HGT) replaces clean branching trees with reticulated phylogenies, especially in bacteria where three strains of E. coli share only 39.2 percent of their expressed proteins (Welch et al., 2002; Orzack, 2026, p. 37). HGT pulls adaptationism in two opposite directions: laterally transferred DNA mimics independent convergent evolution, inflating evidence for selection, yet high transfer rates also make beneficial sequences continuously available, overcoming vertical-transfer drift limits and potentially vindicating the phenotypic gambit (Bouchard, 2010; Orzack, 2026, pp. 37, 38).

Third, in Section 6.3, non-classical inheritance mechanisms including epigenesis (heritable gene-expression changes without nucleotide mutation; Bonduriansky, 2012) and CRISPR/VIPR adaptive immunity systems in bacteria and archaea bypass the constraints of vertical gene transfer (Orzack, 2026, pp. 38 to 40). Epigenesis cuts both ways: it may help traits reach optima faster, or impede adaptation when an epigenetic mark lingers after the environment changes, reinforcing that optimality must be tested empirically (Orzack, 2026, p. 39).

Fourth, in Section 6.4, Orzack highlights two deeper lessons about evolutionary hypotheses. Evidence for one explanation does not always exclude its rival: in Hartl et al.'s (1985) enzyme-flux model, diminishing returns on enzyme activity mean natural selection drives flux upward until marginal gains fall below the drift threshold, so natural selection itself causes the evolution of selective neutrality. Dynamical systems can erase their own past, producing "selection of" neutral variants without "selection for" them (Sober, 1984; Orzack, 2026, p. 40). Explanatory pairings also shift over time. Widespread positive correlations between nucleotide diversity and recombination rate contradict neutral theory and have pushed population genetics toward a purifying-selection versus background-selection dichotomy (Comeron, 2014) and a proposed "selection theory of molecular evolution" (Kern & Hahn, 2018), bolstered by evidence that current selection-detection methods are statistically underpowered (Orzack, 2026, p. 41).

Section 7 delivers a rigorous six-part critique of Sahotra Sarkar's (2015) attempt to refute empirical adaptationism at the molecular level using Lynch and Conery's (2003) negative correlation between eukaryotic genome size and effective population size. Orzack shows that Sarkar improperly aggregates heterogeneous genomic elements into one trait ("genome size"), relies on a tiny mixed dataset containing seven irrelevant prokaryotes and only 25 eukaryotes out of millions of species (a pattern contradicted by Lewin & Eyre-Walker's 2026 larger study and confounded by vertebrate flight), attempts to refute empirical adaptationism from a single trait, treats one static population-genetic model as universally binding even though some models show stronger selection in small populations, overstates "dominance" of nonadaptive processes when his own model implies selection dominates in large populations, and dismisses Whitney and Garland's (2010) phylogenetic correction even though it removes the negative association (Orzack, 2026, pp. 42 to 45). At best, genome size offers circumstantial evidence for (U), leaves (I) unresolved, and fails (O).

In Section 8, Orzack concludes that biologists still neglect basic testing lessons from the adaptationism debate and largely ignore philosophical writing as "just words" (Orzack, 2026, pp. 45, 46). Philosophers can earn normative relevance only by joining biologists in lab meetings, conferences, and biological journals. Evaluating Olson and Arroyo-Santos's (2015) "five myths of hypothetico-deductive evolutionary biology," Orzack corrects their conflation of Peircean abduction, which governs hypothesis pursuit, with inference to the best explanation (IBE), which governs hypothesis justification (Orzack, 2026, p. 47). Both adaptationists and pluralists rely on IBE; recognizing that shared inferential ground could curb dueling claims of methodological superiority, provided philosophers ground their work in the molecular discipline evolutionary biology has become.

## Where Adaptationist Rigor Sharpens Algorithmacy

A temptation when reading a philosophy of biology monograph from a human-computer interaction or organization-theory desk is to treat biological concepts as loose metaphors and move straight to critique. That move would waste the best parts of Orzack's book. Four methodological tools in Adaptationism directly sharpen how researchers should study algorithmacy.

### Evidential Discipline Against Platform Storytelling

Platform scholarship suffers from the exact same polarized storytelling Orzack diagnoses in Section 2.5. On one side sit platform adaptationists: product designers, behavioral economists, and engagement researchers who observe any recurring user habit (a creator inserting a hook in the first three seconds of a video, a job applicant stuffing a resume with keywords, a driver rejecting short fares) and declare it an optimal response to algorithmic incentives. On the other side sit methodological anti-adaptationists: critics who attribute every recurring user behavior by default to architectural lock-in, interface constraints, or institutional inertia without checking whether user choices track actual platform payoffs.

Orzack's symmetric rule applies cleanly to both camps: accept neither an adaptive explanation nor a constraint-based explanation without evidence (Orzack, 2026, p. 9). More concretely, his four-proposition ladder gives algorithmacy research an explicit empirical filter. For any observed user practice T inside an algorithmic platform, we can ask which claim the evidence actually supports:

(N) Algorithmic selection played no role in shaping T.
(U) Algorithmic selection played some role in shaping T.
(I) Algorithmic selection was an important cause of T.
(O) Algorithmic selection is a sufficient explanation of T, and T is locally optimal for the user.

Most observational studies of platform behavior establish (U) or (I) while writing as if they had proved (O). Orzack's censored-versus-uncensored model protocol forces a researcher to state a plausible selection-only model of user intent specification and test its quantitative predictions against an uncensored model that incorporates literacy habits, social norms, time pressure, and platform friction (Orzack, 2026, p. 18). Calling a creator's thumbnail style "algorithmically optimal" without specifying the censored prediction, the uncensored rival, and the rejection criterion is the exact bad practice Orzack flags in behavioral ecology (Orzack, 2026, pp. 45, 46).

### Individual Heterogeneity Behind Platform Averages

Orzack's sharpest statistical lesson for algorithmacy sits in his 0.5 sex-ratio example (Orzack, 2026, pp. 18, 19) and his rebuttal of Sober (2020) on trait averaging (Orzack, 2026, pp. 24 to 26). A population mean can hit an optimality prediction dead center while individual organisms scatter across extremes that fail local optimality. Averaging over trait types hides stabilizing selection and invents statistical phantoms like fractional butterfly wing spots that no living individual exhibits.

Platform telemetry commits this typological error on an industrial scale. A gig-work platform reports an average hourly wage or an average dispatch wait time that matches its modeled equilibrium. A generative writing platform reports average task-completion gains across a workforce. Behind that tidy mean, half the counterparts may achieve smooth intent specification while the other half experience repeated misinterpretation, account penalties, or silent suppression. In algorithmacy terms, the phenomenological and coordinative conditions of platform work are lived by individual human counterparts, one transaction at a time. Just as Orzack insists that predictions and data must meet at the level of the individual organism (Orzack, 2026, p. 26), evaluating algorithmic competency requires measuring among-individual heterogeneity of fit. A platform average that matches a game-theoretic equilibrium tells us at most that algorithmic pressure is important, proposition (I). It never establishes that individual users have reached a stable, locally optimal coordinative practice.

### Dynamical Erasure of Past Selection

Hartl et al.'s (1985) enzyme-flux mechanism, which Orzack highlights in Section 6.4, illuminates an underappreciated trap in auditing algorithmic systems. When enzyme activity is low, small increases produce large flux gains, so natural selection pushes activity upward. Once flux reaches the flat upper region of the curve, further changes in enzyme activity yield negligible fitness differences, and genetic drift takes over. Natural selection itself produces selective neutrality, erasing its own causal footprint (Orzack, 2026, p. 40).

An analogous dynamical erasure occurs inside mature algorithmic platforms. During the early rollout of a ranking or moderation intermediary, harsh visibility penalties select intensely on how users phrase posts, price listings, or structure prompts. Over months or years, surviving users converge onto a high-flux plateau of platform-compliant templates. Once nearly everyone operates on that plateau, an empirical researcher inspecting current variation sees users tweaking wording or timing with little measurable difference in reach or conversion. A naive audit concludes that the platform's intermediary is currently neutral toward those behaviors, supporting (N). Orzack's reading of Hartl et al. warns against that inference: present-day neutrality among variants on a converged plateau can be the direct product of intense past algorithmic selection, a case of selection of neutral behavioral variants without current selection for them (Sober, 1984; Orzack, 2026, p. 40). Distinguishing genuine neutrality from canalized compliance requires longitudinal or manipulative evidence, and static snapshots of mature platforms will routinely miss it.

### Lateral Transfer, Epigenetic Lag, and Hypothesis Pursuit

Three final insights from Orzack's molecular chapters map directly onto algorithmacy. First, horizontal gene transfer (Orzack, 2026, pp. 36 to 38) mirrors how prompt templates, routing hacks, and governance workarounds spread across unrelated user communities via forums, Discord servers, and social feeds. When hundreds of independent teams adopt the exact same prompt structure, an observer who assumes a branching tree of independent discovery mistakes lateral copying for convergent adaptation to the model's preferences. At the same time, following Bouchard (2010), rapid lateral sharing supplies ready-made behavioral variants on demand, allowing users to respond to an intermediary shift without waiting for slow trial-and-error learning (Orzack, 2026, p. 38).

Second, epigenesis (Orzack, 2026, pp. 38, 39) captures the persistence of organizational routines and user habits after an intermediary silently updates its weights. Like an epigenetic mark that outlives the environmental trigger that induced it, a team's learned intent-specification playbook can linger after a platform changes its ranking objective, turning yesterday's adaptive heuristic into today's coordinative drag.

Third, Orzack's closing distinction between Peircean abduction (hypothesis pursuit) and inference to the best explanation (hypothesis justification) (Orzack, 2026, p. 47) describes what competent practitioners actually do under algorithmic opacity. When a user notices that phrasing a query one way reliably produces a usable joint outcome, forming a folk theory about the intermediary is abduction: it nominates a working specification worth testing further. Treating that folk theory as confirmed knowledge of the intermediary's internal causal structure slides illegitimately into inference to the best explanation. Keeping pursuit separate from justification prevents both practitioners and scholars from mistaking a working coordinative rule for mechanistic legibility.

## Where Adaptationist Assumptions Break Down Under Algorithmacy

Recognizing what Orzack's rigor gives us makes it easier to pinpoint where adaptationist theory stops working. Evolutionary optimality models were built for biological organisms evolving inside physical and ecological environments, and they carry assumptions shaped by a literacy-era view of scientific representation where an observer models a stable system from outside. Inside an opaque, cooptive, irreducibly triadic environment, four foundational pillars of Orzack's framework break down.

### The Failure of the Static "Now"

Orzack defends optimality modeling against Zhang's (2022) time-scale objection with a candid statement of the framework's temporal premise: "optimality models are about natural selection now," and this focus rests on "the notion that an organism could be optimal in its current environment because the environment changes slowly enough that natural selection has time to act" (Orzack, 2026, p. 29). Even in fast-evolving bacteria, a laboratory chemostat or a host tissue changes on a timescale that allows selection to track a defined target.

In an algorithmacy environment, that timescale separation collapses. The algorithmic intermediary is an adaptive learning system that updates its parameters, thresholds, and routing policies continuously in response to the aggregate inputs submitted by both human counterparts. When rideshare drivers collectively learn to log off near an airport to trigger surge pricing, the dispatch intermediary detects the pattern and alters surge computation within hours or days. When job applicants adopt a shared resume phrasing to clear an automated screener, the screener's calibration shifts or the employer updates its scoring rubric. There is no slowly changing "now" against which a human behavioral trait can equilibrate into a local optimum. Even game-theoretic ESS models (Maynard Smith, 1982; Orzack, 2026, p. 15) assume a fixed payoff matrix defining how strategies perform against one another; under algorithmacy, the third party rewrites the payoff matrix while the game is in play.

### From Reciprocal Dyads to the Cooptive Mobius Triad

A defender of evolutionary theory might object immediately: biology already knows that environments respond to organisms! Section 3 of Orzack's book explicitly covers niche construction and reciprocal causation, where organisms modify their own selection pressures (Odling-Smee et al., 2003; Laland et al., 2016; Orzack, 2026, pp. 11, 12). Why does niche construction fail to capture algorithmacy?

The answer lies in the difference between a reciprocal dyad and a cooptive triad. When a beaver builds a dam (Orzack, 2026, p. 11), the stream is a passive physical medium. The stream has no independent objective function, no proprietary governance rules, and no capacity to read a second beaver's private inputs and commit a binding joint allocation between them. The adaptive nexus remains a two-part loop between organism and modified physical niche.

Platform coordination has a fundamentally different topology. Stark and Vanden Broeck (2024) characterize algorithmic management through the Mobius organizational form, a structure without a clean boundary between inside and outside. The algorithmic intermediary actively coopts inputs, assets, and behavioral traces from both human counterparts, folds them into its own scoring and matching machinery, and commits a joint outcome that neither human authored alone. Consider a buyer and a seller on an algorithmic marketplace, or a patient and a clinician mediated by an automated triage and prior-authorization model. Each human counterpart must specify intent to an opaque third party that simultaneously interprets the other human's signals and optimizes its own platform-level objective (such as retention, margin, or throughput). Williams's (1992, p. 484) asymmetrical claim that organisms adapt to environments and never vice versa fails in biology under niche construction, yet niche construction's symmetrical reciprocal loop also fails under algorithmacy because the intermediary is an active, asymmetric coopter sitting between two human minds.

### Identifiability Without Knockouts and the Limits of Legibility

Orzack is keenly aware of the identifiability problem in evolutionary inference. Citing Gillespie (1977), he notes that adaptive and neutral models can produce identical allele-frequency distributions from observational data alone (Orzack, 2026, p. 36). His biological remedy is direct experimental manipulation: CRISPR-Cas9 gene editing allows investigators to knock out almost any locus in the genome and measure the resulting change in organismal performance (Orzack, 2026, pp. 27, 36).

In an algorithmacy setting, human counterparts and external researchers almost never possess CRISPR-style knockout access to the intermediary. Proprietary ranking models, reinforcement-learning policies, and dynamic pricing engines sit behind opaque APIs and changing feature pipelines. An objection arises here from explainable-AI advocates: if regulators or platform owners simply mandated transparency, opening up feature weights or providing human-readable explanations for every decision, would that restore Orzack's censored-versus-uncensored testability?

Algorithmacy theory answers no, because algorithmacy is not legibility. Even if a platform published its entire model architecture and weight tensor on Monday morning, two problems would persist. First, the model's live behavior depends on real-time joint inputs from millions of counterparts whose interactions shift continuously; reading static weights does not let two human counterparts predict or control the joint outcome committed on Tuesday afternoon. Second, transparency documents operate in the register of literacy: they hand a human reader a symbolic text to deconstruct. Navigating an opaque, cooptive intermediary requires lived coordinative competency, specifically intent specification, idempotent interpretation (ensuring repeated or slightly rephrased inputs do not trigger erratic platform state changes), and governance tracking across shifting rules. More explanation can aid regulatory oversight, yet it cannot collapse an irreducible triad back into a moderated dyad.

### Individual Fitness Versus Committed Joint Outcomes

Orzack's insistence that optimality predictions and empirical data must live on the same level, the individual organism (Orzack, 2026, pp. 18, 26), exposes a fourth breakdown. In Darwinian selection, an individual's trait directly influences that individual's survival and reproductive output. Even in frequency-dependent sex-allocation games, each mother produces her own clutch and reaps her own fitness consequence.

Under algorithmacy, the intermediary commits a joint outcome that belongs to neither human counterpart alone. A rideshare match pairs a specific driver's route acceptance with a specific rider's wait tolerance and fare cap. A hiring platform pairs an applicant's structured profile with a recruiter's filtered shortlist. A content feed pairs a writer's post with a reader's attention slot. Whose "fitness" is being maximized? The platform optimizes an intermediary objective function that frequently diverges from the payoffs of both human counterparts. Calling the resulting joint outcome "locally optimal" for either human confuses platform-level optimization with individual user welfare. An individual user's best feasible move inside a cooptive triad is often a defensive satisficing maneuver or a governance-tracking hedge designed to avoid catastrophic misinterpretation, worlds away from Fisherian perfection on a stable fitness surface.

### Refactoring Through the Numeracy Model

Finally, adaptationism in both its Modern Synthesis and molecular forms models traits as evolving through genetic, epigenetic, or lateral modifications on an organismal substrate. When scholars import evolutionary metaphors into human-technology studies, they often slide into a linear stacking story: oral humans evolved into literate humans, who now evolve into algorithmic humans, with each new medium overwriting the last.

Algorithmacy rejects that media-deterministic narrative and models the transition from literacy to algorithmacy on numeracy (Peters et al., 2006; Reyna & Brainerd, 2023). Numeracy research demonstrates that practical decision competence does not come from memorizing verbatim numbers or replacing reading with mechanical calculation. Peters et al. (2006) showed that highly numerate decision makers extract sharper affective and comparative meaning from probabilities, resisting framing traps that mislead literal readers. Reyna and Brainerd (2023) extended this finding through fuzzy-trace theory, demonstrating that mature numeracy relies on extracting qualitative gist alongside verbatim quantities. In the same way, algorithmacy does not replace oracy or literacy. It refactors both across phenomenological, cognitive, and coordinative conditions. A worker still speaks in meetings (oracy) and writes memos (literacy), yet those spoken and written acts now take place inside a platform record of thought where an adaptive intermediary may transcribe, summarize, rank, and route them to another counterpart. Evolutionary adaptationism has no native category for a coordinative mode that refactors prior communicative practices while simultaneously co-opting their outputs into an opaque third party.

Table 1 summarizes how core constructs from Orzack (2026) shift when moved from an evolutionary and literacy-era framing into an algorithmacy framing.

| Construct | Evolutionary and Literacy-Era Framing (Orzack, 2026) | Algorithmacy Framing (Opaque, Cooptive, Irreducibly Triadic) |
| --- | --- | --- |
| Core coordinative unit | Individual organism facing an ecological environment, or dyadic niche-construction loop (pp. 11, 18) | Irreducible triad: two human counterparts mediated by an opaque, adaptive algorithmic intermediary |
| Selection medium and topology | Physical or ecological niche; separable organism and environment, even under reciprocal causation (pp. 11, 15) | Cooptive platform with a Mobius topology folding inside and outside together (Stark & Vanden Broeck, 2024) |
| Time scale of fit | Natural selection "now" against an environment changing slowly enough for traits to equilibrate (p. 29) | Continuous real-time parameter updates by the intermediary in response to both counterparts' live inputs |
| Empirical test and identifiability | Censored (selection-only) vs. uncensored model comparison; CRISPR-Cas9 knockouts resolve observational ties (pp. 18, 36) | No knockout access to proprietary objective functions; legibility dashboards do not restore dyadic control |
| Individual variation and heterogeneity | Among-individual heterogeneity of fit distinguishes proposition (I) from local optimality (O) (pp. 18, 19, 26) | Individual coordinative heterogeneity exposes asymmetric harm and misinterpretation hidden behind platform averages |
| Lateral transfer and non-classical inheritance | Horizontal gene transfer creates reticulated trees; epigenesis persists across generations (pp. 36 to 39) | Prompt templates and workarounds spread laterally across user groups; organizational routines lag behind silent model updates |
| Dynamical erasure of history | Natural selection drives enzyme flux to a plateau where drift governs, erasing past selection (Hartl et al., 1985; p. 40) | Past algorithmic penalties push users onto compliant templates that look neutral in static cross-sectional audits |
| Inferential stance | Abduction guides hypothesis pursuit; inference to the best explanation governs justification (p. 47) | Practitioners use abduction for intent specification and governance tracking without mistaking working fit for legibility |

## Constructive Theoretical Synthesis

A productive book review should leave both fields with concrete work to do. Bringing Orzack's Adaptationism into sustained contact with algorithmacy theory yields three clear lessons: what algorithmacy should adopt directly, what it must revise or discard, and which formal and empirical questions remain open.

### What Algorithmacy Should Integrate

Algorithmacy theory should adopt four methodological commitments straight from Orzack (2026). First, adopt the four-proposition discipline, (N), (U), (I), and (O), whenever researchers make causal claims about algorithmic influence on human behavior. Requiring authors to distinguish whether an intermediary played some role, an important role, or a sufficient optimizing role would immediately eliminate half the vague claims in platform studies.

Second, enforce Orzack's individual-heterogeneity standard in empirical evaluations of human-AI and platform coordination. Any study reporting average task speed, mean earnings, or aggregate user satisfaction should be treated as incomplete until it reports among-individual heterogeneity of fit across both human counterparts in the triad.

Third, incorporate dynamical erasure (Hartl et al., 1985) and lateral transfer (Welch et al., 2002; Bouchard, 2010) into longitudinal platform auditing. Researchers studying user behavior on mature platforms must check whether apparent behavioral neutrality reflects prior canalization and whether apparent convergent adaptation across user groups actually stems from horizontal copying of prompt templates or routing scripts.

Fourth, heed Orzack and DiFrisco's metaphilosophical warning (DiFrisco & Orzack, 2026; Orzack, 2026, pp. 29, 30, 46). Just as philosophers of biology lose normative value when they rely on "domesticated" textbook concepts detached from molecular lab practice, theorists of algorithmacy will lose practical relevance if they rely on abstract critiques of "the algorithm" detached from how contemporary ranking systems, agentic workflows, and platform governance pipelines actually operate. Conceptual work earns its keep by engaging directly with empirical practitioners in their venues and helping them structure sharper tests.

### What Algorithmacy Must Revise or Reject

Three core adaptationist commitments cannot survive the move to algorithmacy without fundamental revision. First, reject the static "now" assumption of local optimality. Because the algorithmic intermediary adapts continuously to both counterparts' inputs, algorithmacy must replace static optimality targets with dynamic concepts of idempotent interpretation and reliable intent specification under moving objective functions.

Second, reject dyadic organism-environment separation, including its reciprocal niche-construction variant. Platform coordination is irreducibly triadic and cooptive. Modeling a user as an organism optimizing a trait against a passive or merely reactive niche erases the second human counterpart and mischaracterizes the Mobius intermediary that binds them.

Third, reject individual-level fitness maximization as the sole analytical target. Under algorithmacy, the committed outcome is a joint state produced by an intermediary whose objective function often conflicts with both human counterparts. Analytical models must therefore track three distinct quantities simultaneously: Counterpart A's intended outcome, Counterpart B's intended outcome, and the intermediary's cooptive objective.

### Open Formal and Empirical Questions

This synthesis points to three open research problems that neither evolutionary biology nor platform theory has solved yet.

First, can we build a fine-grained ensemble test of cooptive coordination across related platforms? Godfrey-Smith and Wilkins (2008) persuaded Orzack that fine-grained optimality tests across closely related wasp species are the fastest pragmatic route toward an ensemble test (Orzack, 2026, pp. 21, 22). An algorithmacy equivalent would compare closely related triadic platforms (for instance, three competing rideshare dispatch systems or three competing automated hiring screeners) using matched intent-specification tasks, measuring individual heterogeneity of fit and governance drift across all three while holding task domain constant.

Second, how can empirical audits separate genuine user preference from Hartl-style canalized neutrality without knockout access to platform weights? When users on a mature platform exhibit low sensitivity to phrasing changes, observational logs alone suffer from Gillespie's (1977) equifinality problem. Developing non-invasive perturbation protocols (controlled longitudinal probes submitted by consenting counterparts across time) could provide a partial substitute for biological knockouts, though establishing the statistical power of such probes remains an open methodological challenge, echoing Tanaka et al.'s (2023) warning about underpowered molecular selection tests (Orzack, 2026, p. 41).

Third, how does horizontal transfer of algorithmic scripts interact with numeracy-style gist extraction? Following Peters et al. (2006) and Reyna and Brainerd (2023), competent practitioners under algorithmacy rely on qualitative gist about how an intermediary behaves across changing contexts. When novice users copy verbatim prompt templates laterally (the behavioral equivalent of horizontal gene transfer), they may achieve short-term surface gains while remaining brittle when the intermediary updates, mirroring epigenetic lag (Orzack, 2026, p. 39). Measuring whether lateral script adoption helps or hinders long-term governance tracking across phenomenological, cognitive, and coordinative conditions is a direct empirical test waiting to be run.

Orzack (2026) set out to clarify a 150-year debate in evolutionary biology and push philosophers of biology into serious engagement with the molecular revolution. He succeeded on both counts. For researchers working on algorithmacy, the book delivers an unexpected double gift: it supplies a disciplined empirical grammar for testing claims about selection, heterogeneity, and historical erasure, and it states the assumptions of biological adaptationism so plainly that we can see the exact seams where triadic, cooptive platforms break them apart.

## References

Albery, W. J., & Knowles, J. R. (1976). Evolution of enzyme function and the development of catalytic efficiency. Biochemistry, 15(25), 5631-5640.

Barbitoff, Y. A., Bogaichuk, P. M., Pavlova, N. S., Malysheva, P. V., & Predeus, A. V. (2025). Functional determinants and evolutionary consequences of pleiotropy in complex and mendelian traits. Molecular Biology and Evolution, 42, msaf232.

Bonduriansky, R. (2012). Rethinking heredity, again. Trends in Ecology & Evolution, 27(6), 330-336.

Bouchard, F. (2010). Symbiosis, lateral function transfer and the (many) saplings of life. Biology & Philosophy, 25(4), 623-641.

Brandon, R. N., & Rausher, M. D. (1996). Testing adaptationism: A comment on Orzack and Sober. The American Naturalist, 148(1), 189-201.

Brockmann, H. J., & Dawkins, R. (1979). Joint nesting in a digger wasp as an evolutionarily stable preadaptation to social life. Behaviour, 71(3-4), 203-244.

Brockmann, H. J., Grafen, A., & Dawkins, R. (1979). Evolutionarily stable nesting strategy in a digger wasp. Journal of Theoretical Biology, 77(4), 473-496.

Burnham, K. P., & Anderson, D. R. (2002). Model selection and multimodel inference: A practical information-theoretic approach. Springer.

Comeron, J. M. (2014). Background selection as baseline for nucleotide variation across the Drosophila genome. PLoS Genetics, 10(6), e1004434.

Darwin, C. (1859). On the origin of species by means of natural selection. John Murray.

Darwin, C. (1872). The origin of species by means of natural selection (6th ed.). John Murray.

Darwin, C. (1880). Sir Wyville Thomson and natural selection. Nature, 23, 32.

DiFrisco, J., & Orzack, S. H. (2026). Biology needs philosophy, but what philosophy? BioScience, 76, 417-428.

Fisher, R. A. (1930). The genetical theory of natural selection. Clarendon Press.

Gillespie, J. H. (1977). Sampling theory for alleles in a random environment. Nature, 266, 443-445.

Godfrey-Smith, P. (2001). Three kinds of adaptationism. In S. H. Orzack & E. Sober (Eds.), Adaptationism and optimality (pp. 335-357). Cambridge University Press.

Godfrey-Smith, P., & Wilkins, J. F. (2008). Adaptationism. In S. Sarkar & A. Plutynski (Eds.), A companion to the philosophy of biology (pp. 186-201). Blackwell Publishing.

Gould, S. J., & Lewontin, R. C. (1979). The spandrels of San Marco and the Panglossian paradigm: A critique of the adaptationist programme. Proceedings of the Royal Society of London. Series B, Biological Sciences, 205(1161), 581-598.

Grafen, A. (1984). Natural selection, kin selection and group selection. In J. R. Krebs & N. B. Davies (Eds.), Behavioural ecology: An evolutionary approach (pp. 62-84). Blackwell Scientific.

Grafen, A. (2014). The formal Darwinism project in outline. Biology & Philosophy, 29(2), 155-174.

Green, S., Levy, A., & Bechtel, W. (2015). Design sans adaptation. European Journal for Philosophy of Science, 5(1), 15-29.

Hartl, D. L., Dykhuizen, D. E., & Dean, A. M. (1985). Limits of adaptation: The evolution of selective neutrality. Genetics, 111(3), 655-674.

Kern, A. D., & Hahn, M. W. (2018). The neutral theory in light of natural selection. Molecular Biology and Evolution, 35(6), 1366-1371.

Kimura, M. (1968). Evolutionary rate at the molecular level. Nature, 217, 624-626.

Kimura, M. (1983). The neutral theory of molecular evolution. Cambridge University Press.

Laland, K. N., Matthews, B., & Feldman, M. W. (2016). An introduction to niche construction theory. Evolutionary Ecology, 30(2), 191-202.

Lewin, L., & Eyre-Walker, A. (2026). A comparative analysis of longterm effective population sizes across eukaryotes. Molecular Ecology, 35, e70265.

Lewin, R. (1980). Evolutionary theory under fire. Science, 210(4472), 883-887.

Lynch, M., & Conery, J. S. (2003). The origins of genome complexity. Science, 302(5649), 1401-1404.

Maynard Smith, J. (1982). Evolution and the theory of games. Cambridge University Press.

McDonald, J. H., & Kreitman, M. E. (1991). Adaptive protein evolution at the Adh locus in Drosophila. Nature, 351, 652-654.

Novick, R. (2026). One kind of adaptationism. Biology & Philosophy, 41, 11.

Odling-Smee, F. J., Laland, K. N., & Feldman, M. W. (2003). Niche construction: The neglected process in evolution. Princeton University Press.

Ohta, T. (1973). Slightly deleterious mutant substitutions in evolution. Nature, 246, 96-98.

Olson, M. E., & Arroyo-Santos, A. (2015). How to study adaptation (and why to do it that way). The Quarterly Review of Biology, 90(2), 167-191.

Orzack, S. H. (2026). Adaptationism: Past, present, and future. Elements in the Philosophy of Biology. Cambridge University Press. https://doi.org/10.1017/9781009086486

Orzack, S. H., & Parker, E. D., Jr. (1990). Genetic variation for sex ratio traits within a natural population of a parasitic wasp, Nasonia vitripennis. Genetics, 124(2), 373-384.

Orzack, S. H., Parker, E. D., Jr., & Gladstone, J. (1991). The comparative biology of genetic variation for conditional sex ratio behavior in a parasitic wasp, Nasonia vitripennis. Genetics, 127(3), 583-599.

Orzack, S. H., & Sober, E. (1994a). Optimality models and the test of adaptationism. The American Naturalist, 143(3), 361-380.

Orzack, S. H., & Sober, E. (1994b). How (not) to test an optimality model. Trends in Ecology & Evolution, 9(7), 265-267.

Orzack, S. H., & Sober, E. (1996). How to formulate and test adaptationism. The American Naturalist, 148(1), 202-210.

Peters, E., Västfjäll, D., Slovic, P., Mertz, C. K., Mazzocco, K., & Dickert, S. (2006). Numeracy and decision making. Psychological Science, 17(5), 407-413. https://doi.org/10.1111/j.1467-9280.2006.01720.x

Potochnik, A. (2009). Optimality modeling in a suboptimal world. Biology & Philosophy, 24(2), 183-197.

Reyna, V. F., & Brainerd, C. J. (2023). Numeracy, gist, literal thinking and the value of nothing in decision making. Nature Reviews Psychology, 2(7), 421-439. https://doi.org/10.1038/s44159-023-00188-7

Rice, C. C. (2012). Optimality explanations: A plea for an alternative approach. Biology & Philosophy, 27(5), 685-703.

Sansom, R. (2003). Constraining the adaptationism debate. Biology & Philosophy, 18(4), 493-512.

Sarkar, S. (2015). The genomic challenge to adaptationism. The British Journal for the Philosophy of Science, 66(3), 505-536.

Schiessl, K. T., Ross-Gillespie, A., Cornforth, D. M., Weigert, M., Bigosch, C., Brown, S. P., Ackermann, M., & Küemmerli, R. (2019). Individual- versus group-optimality in the production of secreted bacterial compounds. Evolution, 73, 675-688.

Sober, E. (1984). The nature of selection. MIT Press.

Sober, E. (1993). Philosophy of biology. Westview Press.

Sober, E. (2000). Philosophy of biology (2nd ed.). Westview Press.

Sober, E. (2020). Fitness and the twins. Philosophy, Theory, and Practice in Biology, 12, 1.

Stark, D., & Vanden Broeck, P. (2024). Principles of algorithmic management. Organization Theory, 5(2). https://doi.org/10.1177/26317877241257213

Tanaka, T., Hayakawa, T., & Teshima, K. M. (2023). Power of neutrality tests for detecting natural selection. G3 Genes|Genomes|Genetics, 13, jkad161.

Welch, R. A., Burland, V., Plunkett, G., Redford, P., Roesch, P., Rasko, D., Buckles, E. L., Liou, S.-R., Boutin, A., & Hackett, J. (2002). Extensive mosaic structure revealed by the complete genome sequence of uropathogenic Escherichia coli. Proceedings of the National Academy of Sciences, 99, 17020-17024.

Whitney, K. D., & Garland, T., Jr. (2010). Did genetic drift drive increases in genome complexity? PLoS Genetics, 6(8), e1001080.

Williams, G. C. (1992). Gaia, nature worship and biocentric fallacies. The Quarterly Review of Biology, 67(4), 479-486.

Wright, S. (1931). Evolution in Mendelian populations. Genetics, 16(2), 97-159.

Wright, S. (1977). Evolution and the genetics of populations: Vol. 3. Experimental results and evolutionary deductions. University of Chicago Press.

Zhang, M. (2022). Empirical adaptationism revisited: Is it testable and is it worth testing? Biology & Philosophy, 37, 1-23.
