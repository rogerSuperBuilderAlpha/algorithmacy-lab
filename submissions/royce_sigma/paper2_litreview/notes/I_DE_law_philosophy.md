# I_DE — Law and philosophy check of the outside review's claims

**Agent-written notes. Run 3, clusters D+E. 4 Dec 2026.** Reading and note-taking only; no paper prose.

Guards applied:
1. Nothing from model memory. Every fact, quote and number below comes from a source fetched and read in this task.
2. Every quotation carries a locator (article and paragraph, page, or section).
3. Anything not verified is labelled **UNVERIFIED**, with the reason.
4. Quotations are copied verbatim with their surrounding sentence, for later hand-checking. Hand-check everything before it enters a draft.

Downloads: `/private/tmp/claude-501/s/162770708013/scratchpad/src/runI_DE/` (scratchpad, may be cleared).

**Access log.** eur-lex.europa.eu returned HTTP 202 with an empty body, a bot challenge, for both CELEX numbers. I used the Publications Office Cellar instead, which is the official repository behind EUR-Lex: `http://publications.europa.eu/resource/celex/<CELEX>`. These copies were also blocked by bot challenges (HTTP 403, "Request Rejected" or Cloudflare): philpapers.org/philarchive.org (Freiman), oro.open.ac.uk (Dorst & Cross), philsci-archive.pitt.edu and tandfonline.com (Koskinen). tandfonline.com also blocked the browser with a Cloudflare check. I did not try to get past it. I read Koskinen's CC BY full text through the Consensus full-text service instead. OpenAlex and Semantic Scholar rate-limited some requests (HTTP 429). I retried the OpenAlex DOI lookups one at a time.

---

## 1. EU AI Act, Article 14 (human oversight)

**Reference.** Regulation (EU) 2024/1689 of the European Parliament and of the Council (Artificial Intelligence Act). OJ L, 2024/1689. CELEX 32024R1689. Text taken from the Cellar manifestation `cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1.0006.03/DOC_1` (EN XHTML, OJ file L_202401689EN.000101.fmx.xml).

**Read depth.** Article 14 read in full, plus the start of Article 15 for context.

**Claim:** Art. 14(4)(d) requires that overseers be enabled "to decide, in any particular situation, not to use the high-risk AI system". **CONFIRMED.** The quoted words are verbatim, but they are the first half of the point. Point (d) goes on: "or to otherwise disregard, override or reverse the output of the high-risk AI system". The duty is also qualified twice. It falls on the provider, who must supply the system "in such a way that" overseers "are enabled". And it applies only "as appropriate and proportionate".

Article 14(4) in full, verbatim (Art. 14(4), chapeau and points (a)–(e)):

> "4. For the purpose of implementing paragraphs 1, 2 and 3, the high-risk AI system shall be provided to the deployer in such a way that natural persons to whom human oversight is assigned are enabled, as appropriate and proportionate:
> (a) to properly understand the relevant capacities and limitations of the high-risk AI system and be able to duly monitor its operation, including in view of detecting and addressing anomalies, dysfunctions and unexpected performance;
> (b) to remain aware of the possible tendency of automatically relying or over-relying on the output produced by a high-risk AI system (automation bias), in particular for high-risk AI systems used to provide information or recommendations for decisions to be taken by natural persons;
> (c) to correctly interpret the high-risk AI system's output, taking into account, for example, the interpretation tools and methods available;
> (d) to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system;
> (e) to intervene in the operation of the high-risk AI system or interrupt the system through a 'stop' button or a similar procedure that allows the system to come to a halt in a safe state."

**14(4)(b), on automation bias, is present.** See the quotation above.

Other parts of Art. 14 worth having:
- Art. 14(1): "High-risk AI systems shall be designed and developed in such a way, including with appropriate human-machine interface tools, that they can be effectively overseen by natural persons during the period in which they are in use."
- Art. 14(2): "Human oversight shall aim to prevent or minimise the risks to health, safety or fundamental rights that may emerge when a high-risk AI system is used in accordance with its intended purpose or under conditions of reasonably foreseeable misuse, …"
- Art. 14(5), the only verification rule in the article, applies to Annex III point 1(a) systems only: "… no action or decision is taken by the deployer on the basis of the identification resulting from the system unless that identification has been separately verified and confirmed by at least two natural persons with the necessary competence, training and authority."

**Bearing on Paper 2.**
- **Supports** the "decision authority with AI output as advice" rival. Point (d) protects the overseer's power not to use the system at all, and to "disregard, override or reverse" its output. That is decision authority, not a duty to verify. Point (b) is written for systems that "provide information or recommendations for decisions to be taken by natural persons". So the Act itself casts the output as advice to a human decision.
- **Complicates** any reading of the Act as verificationist. The only verification duty is the two-person check in Art. 14(5), and it is confined to one Annex III category (point 1(a)). Elsewhere, 14(4)(a) and (c) ask for understanding and correct interpretation of "the output", not checking of it.
- **Supports §9's claim that the unit is the finished output.** Every point in 14(4)(a)–(d) is about "the output" or "operation". Nothing in Art. 14 addresses who frames the question or sets the options before the output exists. Sterz et al. (§3 below) make a narrower version of this point about the system's *input*.
- **Prior work naming verificationism.** Not applicable: this is a statute.

---

## 2. CJEU, Case C-634/21, *OQ v Land Hessen* (SCHUFA Holding, scoring)

**Reference.** Judgment of the Court (First Chamber), 7 December 2023, *OQ v Land Hessen*, intervener SCHUFA Holding AG, Case C-634/21, ECLI:EU:C:2023:957, CELEX 62021CJ0634. Preliminary reference from the Verwaltungsgericht Wiesbaden. Text taken from Cellar `cellar/acd82fb9-94e3-11ee-b164-01aa75ed71a1.0010.05/DOC_1` (EN). The text I received does not print the ECLI. The ECLI comes from the brief, so confirm it against CURIA.

**Read depth.** Paragraphs 40–75 and the operative part read in full. Paragraphs 1–39 (legal context, facts, referred questions) skimmed only.

**Claim:** "an automated credit score itself constitutes an automated individual decision under GDPR Art. 22(1) whenever downstream third parties draw strongly on it." **CONFIRMED in substance. DIFFERS in scope.**
- The ruling is conditional: "where a third party, to which that probability value is transmitted, draws strongly on that probability value to establish, implement or terminate a contractual relationship with that person." "Whenever" makes this sound like a general rule detached from that condition and from the contractual purpose.
- The reasoning is tied to "circumstances such as those at issue in the main proceedings" (paras 50, 61), where the score "plays a determining role".
- The "solely automated" condition was not decided on the merits. Para 47 treats it as "common ground".

Operative part, verbatim (after para 75):

> "On those grounds, the Court (First Chamber) hereby rules:
> Article 22(1) of Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data, and repealing Directive 95/46/EC (General Data Protection Regulation)
> must be interpreted as meaning that the automated establishment, by a credit information agency, of a probability value based on personal data relating to a person and concerning his or her ability to meet payment commitments in the future constitutes 'automated individual decision-making' within the meaning of that provision, where a third party, to which that probability value is transmitted, draws strongly on that probability value to establish, implement or terminate a contractual relationship with that person."

Para 73 gives the same answer in the same words.

Key reasoning, verbatim:
- Para 43: "The applicability of that provision is therefore subject to three cumulative conditions, namely, first, that there must be a 'decision', secondly, that that decision must be 'based solely on automated processing, including profiling', and, thirdly, that it must produce 'legal effects concerning [the interested party]' or 'similarly significantly [affect] him or her'."
- Para 46: "… that concept is broad enough to encompass the result of calculating a person's creditworthiness in the form of a probability value concerning that person's ability to meet payment commitments in the future."
- Para 47: "… it is common ground that an activity such as that of SCHUFA meets the definition of 'profiling' appearing in Article 4(4) of the GDPR and therefore that that condition is met in the present case, …"
- Para 48: "Thus, according to the factual findings of the referring court, in the event where a loan application is sent by a consumer to a bank, an insufficient probability value leads, in almost all cases, to the refusal of that bank to grant the loan applied for."
- Para 50: "It follows that, in circumstances such as those at issue in the main proceedings, in which the probability value established by a credit information agency and communicated to a bank plays a determining role in the granting of credit, the establishment of that value must be qualified in itself as a decision producing vis-à-vis a data subject 'legal effects concerning him or her or similarly significantly [affecting] him or her' within the meaning of Article 22(1) of the GDPR."
- Para 61: "On the other hand, in circumstances such as those at issue in the main proceedings, in which three stakeholders are involved, there would be a risk of circumventing Article 22 of the GDPR and, consequently, a lacuna in legal protection if a restrictive interpretation of that provision was retained, according to which the establishment of the probability value must only be considered as a preparatory act and only the act adopted by the third party can, where appropriate, be classified as a 'decision' within the meaning of Article 22(1) of that regulation."
- Para 66, on safeguards: "Those measures include, moreover, at least the right for the data subject to obtain human intervention on the part of the controller, to express his or her point of view and to challenge the decision taken in his or her regard."

**Bearing on Paper 2.**
- **Strongly supports §9 on origin.** The Court refused to treat the upstream score as a mere "preparatory act" (para 61). It located the decision where the options are effectively fixed, before the bank's human or institutional act. This is the closest legal analogue I found to "the choice of origin is made before the human arrives".
- **Complicates the P2.3b repair**, under which the decision-maker must exercise their own discretion and give reasons. The Court did not ask whether the bank exercised its own discretion. The test is factual dependence: "draws strongly", "in almost all cases", "plays a determining role". The repair asks about the downstream human's process. SCHUFA asks about the upstream output's causal weight. These are different rivals.
- **Weakens** any claim that human authority downstream survives as a rival without qualification. Where reliance is strong, the law moves the decision upstream to the score-maker, whatever authority the bank formally holds.
- **Prior work naming verificationism.** No: the judgment does not discuss verification by the human at all.

---

## 3. Sterz et al. 2024, FAccT

**Reference.** Sterz, S., Baum, K., Biewer, S., Hermanns, H., Lauber-Rönsberg, A., Meinel, P., & Langer, M. (2024). On the Quest for Effectiveness in Human Oversight: Interdisciplinary Perspectives. *Proceedings of ACM FAccT '24*, Rio de Janeiro, 3–6 June 2024. 13 pages. https://doi.org/10.1145/3630106.3659051. Read from arXiv:2404.04059v2 (7 May 2024). Page numbers below are arXiv PDF pages. ACM proceedings page numbers were not checked.

**Read depth.** Abstract, §1 contributions, §3.1–3.2 in full, §5–5.1 and the closing discussion read. §4 skimmed through its Table 1 terms.

**Claim:** they "formalize four necessary and sufficient conditions for effective oversight: causal power, epistemic access, self-control and fitting intentions." **CONFIRMED.**
- The four names match exactly, with defined terms in Definitions 3.1–3.4.
- They state the conditions as a biconditional ("if and only if", Definition 3.5). Logically that makes them jointly necessary and sufficient, but the paper does not use the phrase "necessary and sufficient".
- The paper's own word "sufficient" is used differently: "(a)–(c) are jointly sufficient for moral responsibility".
- "Formalize" overstates the method slightly. These are informal definitions, and the authors call the vagueness "intentional".

Verbatim:
- p. 2, §1: "Namely, we propose that an oversight person is effective if and only if they have (a) sufficient causal power with regards to the system and its effects, (b) suitable epistemic access to relevant aspects of the situation, (c) self-control over their own actions, and (d) fitting intentions for their role. We point out that (a)–(c) are jointly sufficient for moral responsibility. So, phrased boldly, we could say that Effectiveness = Moral Responsibility + Fitting Intentions."
- p. 4, §3.1: "We propose this is the case if the oversight person meets the following four key conditions: causal power, epistemic access, self-control, and fitting intentions."
- p. 4: "Definition 3.1 (Causal power). The agent has the power to establish a sufficient causal connection to the relevant aspect of the world."
- p. 4: "Definition 3.2 (Epistemic access). The agent has sufficient knowledge of their decision situation (also cf. [72])."
- p. 4: "Definition 3.3 (Self-control). The agent can decide for any path of action in their decision situation and, if they do so, follow through with it."
- p. 5: "Definition 3.4 (Fitting intentions). The agent has intentions that are fitting for their role (or some other relevant standard)."
- p. 5: "Definition 3.5 (Effectiveness). An oversight person is effective in their human oversight if and only if they have causal power, epistemic access, self-control, and fitting intentions in the above senses."
- p. 5: "This intentional vagueness is not a drawback but rather an essential feature."
- p. 6, §3.2.2: "An oversight person is effective if and only if they are morally responsible and have fitting intentions."
- p. 4, §3.1.1: "Also, it is not sufficient if the human only has 'pseudo-options', i.e., if they can only seemingly influence the system but not really make a relevant difference."
- p. 9, §5.1, on Art. 14(4)(d)–(e): "These requirements manifest the need for both causal power and self-control, ensuring that individuals can influence the decisions of the AI system, or decide not to use the system's output or to modify it."
- p. 10: "For instance, while understanding the system's output (c) can enhance epistemic access, understanding of the system's input can be equally crucial. Our conditions for effectiveness, when applied with expertise, make this need evident; whereas this need can be challenging to identify when relying solely on Article 14(4), which does not mention the system's input at all."

**Bearing on Paper 2.**
- **Supports human decision authority as a rival to verificationism.** Effectiveness is defined by power, knowledge, control and intention over a "decision situation", not by checking outputs. Verification is at most one means to epistemic access.
- **Complicates §9 on the unit.** The model is a decision situation with available paths. Fig. 1 on p. 5 shows the current position, the actions and their consequences. That is wider than "a finished candidate output Y". Still, the paper's practical anchor is overriding or disregarding "the output", so it largely takes the output as given.
- **Comes close on origin.** The p. 10 criticism that Art. 14(4) "does not mention the system's input at all" is the nearest any source here gets to contesting what reaches the human. It concerns inputs, though, not the choice of question or options.
- **Does not name a verificationist account.** The paper never frames a rival "verificationist" view.

---

## 4. Goldman 1999 and veritism

**Book.** Goldman, A. I. (1999). *Knowledge in a Social World*. Oxford University Press. doi:10.1093/0198238207.001.0001. The SEP bibliography gives this DOI, and OpenAlex returns the record for it.
- **Open access:** none. OpenAlex: `is_oa: False, oa_status: closed`.
- archive.org has `knowledgeinsocia0000gold`, a lending-library item that is access-restricted.
- archive.org also has an unrestricted user upload, `alvin-i.-goldman-knowledge-in-a-social-world`. It is not a publisher-authorised open copy, so I did **not** use it.
- **Status:** book not read. Needs library proxy.

**Substitute read.** O'Connor, C., Goldberg, S., & Goldman, A. "Social Epistemology", *Stanford Encyclopedia of Philosophy*. First published 26 Feb 2001, substantive revision 22 Mar 2024. https://plato.stanford.edu/entries/epistemology-social/. The authors are as listed under "Copyright © 2024", so it is no longer Goldman & O'Connor alone. Read depth: §2 and §3.1 (Testimony) in full, and a keyword search of the whole entry.

Also checked: Goldman (2001), "Experts: Which Ones Should You Trust?", *PPR* 63(1), doi:10.1111/j.1933-1592.2001.tb00093.x. OpenAlex marks it closed, so not read.

**Claim:** Goldman "carefully distinguishes veritism from semantic verificationism and rejects universal case-by-case checking of testimony." **UNVERIFIED.** The book is not accessible. The SEP entry contains no occurrence of "verificationism" or "verificationist", and "veritistic" occurs once. The entry does not attribute any position on case-by-case checking of testimony to Goldman.

What the SEP does say, verbatim:
- §2: "The seminal defense for this sort of approach to social epistemology is Alvin Goldman (1999). This book, whose influence on contemporary social epistemology is hard to overstate, developed Goldman's "veritistic" approach, which focuses on the reliability with which various social practices produce true beliefs (Goldman 1999: 5)."
- §3.1, on reductionism versus anti-reductionism about testimony: "Those who deny that testimony is a basic source of justification hold that testimony-based beliefs are justified only if the audience has adequate independent reasons to regard the speaker's testimony as trustworthy." It also says: "Coady (1990) argues that audiences typically lack the evidence needed to confirm the reliability of the speakers they encounter, so that denying anti-reductionism is a recipe for skepticism; …" Neither sentence is attributed to Goldman.
- §3.1, on AI testimony: "Some, thinking of testimony as a speech act for which a speaker bears responsibility, deny that AI-produced sentences constitute testimony (see e.g. Goldberg 2020 for a defense of this view regarding instrument-based belief); others embrace the idea of AI-testimony and argue that we ought to extend the epistemology of testimony accordingly (Freiman and Miller 2020, Freiman 2023)."
- §5.1: "… what Alvin Goldman (2010) labeled "systems-oriented" social epistemology. By a "system" he meant some entity with various working components and multiple goals. System-oriented social epistemology asks how best to design systems whose goals include epistemic goods such as the production or distribution of knowledge or true belief."

**Bearing on Paper 2.**
- Veritism, as the SEP states it, judges social practices by their reliability in producing true beliefs. That evaluation sits at the level of practices and systems, not at the level of single outputs. If Paper 2 cites it, it would **support** contesting the single-output unit. But the claim that Goldman rejects case-by-case checking must stay **UNVERIFIED** until the book (ch. 1, p. 5 onward) is read through a library proxy.
- The SEP's "systems-oriented" framing (Goldman 2010) is relevant to §9's question of origin: what to design upstream. It is not a statement about who sets the question.
- The SEP's testimony section shows the reductionism debate is the established home of the "must the hearer independently check?" question. Paper 2's verificationism looks like a variant of reductionism applied to AI output. This **complicates** §9's novelty claim, since the debate exists, though under a different name and a different unit.
- Do not repeat the review's "semantic verificationism" phrasing until it is found in Goldman's own text.

---

## 5. AI testimony and epistemic-technology papers (records found by author, year and topic)

### 5a. Freiman 2024
**Record (Crossref).** Freiman, O. (2024). AI-Testimony, Conversational AIs and Our Anthropocentric Theory of Testimony. *Social Epistemology*. doi:10.1080/02691728.2024.2316622. OpenAlex: green OA at philpapers.org/archive/FREACA-10.pdf. That copy was blocked (HTTP 403), as was the philarchive mirror.
**Read depth: abstract only**, from the Semantic Scholar record. The full text was not read.

Abstract, verbatim excerpts:
- "In section 3, I identify three assumptions underlying the view that rejects conversational AIs – AI-based technologies that converse, as testifiers: conversational AIs (1) lack intentions, (2) cannot be normatively assessed, and (3) cannot constitute an object in trust relations, while humans can."
- "In section 4, I propose the concept 'AI-testimony' for analyzing outputs of conversational AIs, suggesting three conditions for technologies to deliver AI-testimony: (1) content is propositional, (2) generated and delivered with no other human directly involved, (3) the output is perceived as phenomenologically similar to that of a human."

Related, not read: Freiman (2023), *Episteme*, doi:10.1017/epi.2023.12 (hybrid OA at Cambridge).

### 5b. Alvarado 2023
**Record (Crossref).** Alvarado, R. (2023). AI as an Epistemic Technology. *Science and Engineering Ethics*, 29(5), article 32. doi:10.1007/s11948-023-00451-3. OpenAlex: closed. **Not accessible: needs library proxy.**
**Read depth: abstract only**, from the Consensus record. Crossref and Semantic Scholar have no abstract.

Abstract, verbatim excerpts:
- "In this paper I argue that Artificial Intelligence and the many data science methods associated with it, such as machine learning and large language models, are first and foremost epistemic technologies."
- "… it is primarily designed, developed and deployed to be used in epistemic contexts such as inquiry, it is specifically designed, developed and deployed to manipulate epistemic content such as data, and it is designed, developed and deployed to do so particularly through epistemic operations such as prediction and analysis."

### 5c. Simion & Kelp 2023
**Record (Crossref).** Simion, M., & Kelp, C. (2023). Trustworthy artificial intelligence. *Asian Journal of Philosophy*, 2, article 8. doi:10.1007/s44204-023-00063-5. Open access; read from the Glasgow eprints copy (eprints.gla.ac.uk/294081), the publisher PDF, 12 pages. Companion piece: Kelp & Simion (2024), "Trustworthy AI: responses to commentators", doi:10.1007/s44204-024-00229-9 (OA, not read).
**Read depth:** abstract, §1, §3 and §4.2 read. Other sections skimmed.

**Thesis.** AI is trustworthy if it meets its function-based obligations. The paper is about trust**worthiness**, not about testimony.
- p. 1, Abstract: "Its central idea is that whether AIs are trustworthy is a matter of whether they live up to their function-based obligations."
- p. 9, §4.2: "On our account, trustworthy AI is AI that meets the norms associated with its proper functioning."
- p. 9: "AI maximal trustworthiness to Phi For all x where x is an AI, x is maximally trustworthy with regard to phi-ing if and only if x has a maximally strong disposition to meet its functional norms-sourced obligations to phi."
- p. 6, §3: "Maximal trustworthiness to Phi One is maximally trustworthy with regard to phi-ing if and only if one has a maximally strong disposition to fulfil one's obligations to phi."

### 5d. Koskinen 2023
**Record (Crossref).** Koskinen, I. (2023). We Have No Satisfactory Social Epistemology of AI-Based Science. *Social Epistemology*. doi:10.1080/02691728.2023.2286253. CC BY. Both the T&F and PhilSci-Archive copies were bot-blocked. I read the full text through the Consensus full-text service. That copy has no page numbers, so the locators below are section numbers. Re-check the wording against the T&F PDF.
**Read depth: full text.**

**Thesis.** The "necessary trust view" needs trustees who are responsible agents. Essentially opaque AI is not such an agent. So no current account fits AI-based science.
- §1: "I argue that we currently have no satisfactory way to reconcile the practices of AI-based science with the idea - supported by many in the field - that relationships of trust, not of mere reliance, are unavoidable and indispensable in contemporary science, where knowledge is largely produced collectively and scientists depend on each other."
- §2: "Briefly put, trust is necessary because collective knowledge production is characterised by relationships of epistemic dependence. Not everything scientists do can be double-checked; scientific collaborations are in practice possible only if its members accept each other's contributions without such checks."
- §6, on Durán & Formanek's computational reliabilism: "But their account is not compatible with the necessary trust view, as they fail to differentiate between trust and reliance and do not address the issue of agency or epistemic responsibility at all."
- §7.3: "Zerilli et al. (2019) have argued that demands of transparency in automated decision-making are excessively high, as human decision-makers cannot reach the level of transparency required of the AI applications. Can a similar argument be made in the context of AI-based science? I believe not, because in science, the opaque processes of human minds are not typically accepted as justifications for claims, whereas in the kind of decision-making Zerilli and his colleagues discuss, the opaque processes of human minds can be the basis for generally accepted decisions."
- Note 6: "… if the application is used in the context of discovery, in order to come up with interesting hypotheses, and justification happens separately, without the use of epistemically opaque AI applications, there is no reason to be worried about the opacity."
- §8: "In other words, we currently have no satisfactory social epistemology of AI-based science."

**Bearing on Paper 2 (5a–5d together).**
- **Koskinen comes closest to naming and contesting a verificationist answer.** She treats verification and validation (computational reliabilism) as a named rival and rejects it because it secures reliance but not trust (§6). She also says plainly that double-checking everything is impossible (§2). She does not call it "verificationism", and her unit is the claim or result in science. So she **complicates** §9's "no prior work" claim without defeating it.
- **Koskinen's §7.3 contrast supports the decision-authority rival.** In decision-making, unlike science, "the opaque processes of human minds can be the basis for generally accepted decisions". Her note 6 split between discovery and justification also gives §9 a nearby distinction, between where candidates come from and how they are justified. She does not develop it into an origin argument.
- **Freiman (abstract only)** frames AI output as testimony. The unit is a propositional output "generated and delivered with no other human directly involved". That **supports** §9's claim that the literature takes a finished output as what reaches the human. Confirm against the full text.
- **Simion & Kelp** and **Alvarado (abstract only)** move the question to the system: function-based obligations, or AI as an epistemic technology for inquiry. Neither treats judgment as checking a single output. They neither support nor weaken the verificationism framing directly. Alvarado's "epistemic contexts such as inquiry" links to Dewey (§6 below), but that link is the agent's inference, not Alvarado's claim.

---

## 6. Dewey 1938, *Logic: The Theory of Inquiry*

**Reference.** Dewey, J. (1938). *Logic: The Theory of Inquiry*. New York: Henry Holt and Company. The copy read has a title-page imprint of "COPYRIGHT, 1938, BY HENRY HOLT AND COMPANY, INC. / January, 1939". It is the archive.org item `in.ernet.dli.2015.202173` (Digital Library of India scan, unrestricted), file `2015.202173.Logic-The_djvu.txt`, which is **OCR text**. Check the page images before quoting: OCR has dropped the italics and introduced errors such as "Froblem" and "&course".
**Read depth:** ch. VI, "The Pattern of Inquiry", pp. 104–109.

**Definition of inquiry. FOUND**, pp. 104–105, ch. VI. In the original the definition is probably italicised; OCR does not show it.
> "We may now ask: What is the definition of Inquiry? That is, what is the most highly generalized conception of inquiry which can be justifiably formulated? The definition that will be expanded, directly in the present chapter and indirectly in the following chapters, is as follows: Inquiry is the controlled or directed transformation of an indeterminate situation into one that is so determinate in its constituent distinctions and relations as to convert the elements of the original situation into a unified whole." (pp. 104–105)

**Institution of a problem. FOUND**, ch. VI, §II, pp. 107–108:
> "II. Institution of a Problem. The unsettled or indeterminate situation might have been called a problematic situation. This name would have been, however, proleptic and anticipatory. The indeterminate situation becomes problematic in the very process of being subjected to inquiry." (p. 107)

> "The first result of evocation of inquiry is that the situation is taken, adjudged, to be problematic. To see that a situation requires inquiry is the initial step in inquiry." (p. 107)

> "A problem is not a task to be performed which a person puts upon himself or that is placed upon him by others — like a so-called arithmetical "problem" in school work. A problem represents the partial transformation by inquiry of a problematic situation into a determinate situation. It is a familiar and significant saying that a problem well put is half-solved." (p. 108)

> "To mistake the problem involved is to cause subsequent inquiry to be irrelevant or to go astray. Without a problem, there is blind groping in the dark. The way in which the problem is conceived decides what specific suggestions are entertained and which are dismissed; what data are selected and which rejected; it is the criterion for relevancy and irrelevancy of hypotheses and conceptual structures." (p. 108)

Also in §III, "The Determination of a Problem-Solution", p. 108: "Statement of a problematic situation in terms of a problem has no meaning save as the problem instituted has, in the very terms of its statement, reference to a possible solution."

**Bearing on Paper 2.**
- **Strongly supports §9 on origin.** For Dewey, instituting the problem is part of inquiry, not something before it. "The way in which the problem is conceived decides what specific suggestions are entertained and which are dismissed" (p. 108). A human who receives a finished Y has had that step done for them.
- **Weakens a verificationist unit.** The unit of inquiry is the transformation of a situation, not the assessment of a proposition handed over. A problem "placed upon him by others" is explicitly *not* a problem in Dewey's sense (p. 108).
- **Supports the problem–solution coupling** in Dorst & Cross (§8 below): the problem has "reference to a possible solution" in its very statement (p. 108).
- **Prior work naming verificationism.** Dewey is not prior work on AI judgment, and the comparison is the agent's.

---

## 7. Schön 1983, *The Reflective Practitioner*

**Reference.** Schön, D. A. (1983). *The Reflective Practitioner: How Professionals Think in Action*. archive.org has `reflectivepracti0000scho` (1983) and `reflectivepracti00scho` (1991). Both are access-restricted lending items with no open full text.
**Read depth: book not read.** The "problem setting" passage is **UNVERIFIED**: no open copy. Needs library proxy.

**Bearing on Paper 2.** None can be recorded until read.

---

## 8. Dorst & Cross 2001

**Reference.** Dorst, K., & Cross, N. (2001). Creativity in the design process: co-evolution of problem–solution. *Design Studies*, 22(5), 425–437. doi:10.1016/S0142-694X(01)00009-6 (Crossref).
- Green OA copy per OpenAlex: https://oro.open.ac.uk/3278/1/Creativity_-_coevolution.pdf. **Blocked** (HTTP 403 to curl and to the web fetch tool).
- Consensus lists the ORO copy, but returned the full text as blocked.

**Read depth: abstract only**, from the Consensus record of the ORO copy. Crossref has no abstract. Hand-check the full text through the ORO link in a browser or the library.

**Co-evolution claim. FOUND in the abstract only.** Verbatim:
> "From the protocol data we identify aspects of creativity in design related to the formulation of the design problem and to the concept of originality. We also apply our observations to a model of creative design as the co-evolution of problem/solution spaces, and confirm the general validity of the model. We propose refinements to the co-evolution model, and suggest relevant new concepts of 'default' and 'surprise' problem/solution spaces."

Evidence base, per the abstract: "a set of protocol studies of nine experienced industrial designers".

The body-text statement of co-evolution, with a page number, is **UNVERIFIED**.

**Bearing on Paper 2.**
- **Supports §9 on origin.** If problem and solution spaces co-evolve, then handing a person a finished solution Y also fixes much of the problem space. The person has not taken part in "the formulation of the design problem".
- **Complicates any clean "before / after the human arrives" split.** Co-evolution implies the problem keeps being re-set in response to candidate solutions. A human given Y could, in principle, re-open the problem. Whether they can depends on causal power in Sterz et al.'s sense.
- Crilly (2021), *She Ji*, doi:10.1016/j.sheji.2021.07.003, came up in the search. Its abstract says the co-evolution concept "has somehow escaped critical review" and is used for "a range of distinct concepts". This is a possible caution for citing co-evolution as a single model. Not read.

---

## Cross-cutting notes for §9's "no prior work" claim

- **Nearest to naming and contesting the verificationist account:** Koskinen 2023, §§2, 6. She names verification-and-validation reliabilism as a rival, rejects it, and says not everything "can be double-checked". She does not use the word "verificationism", and her unit is scientific claims, not decisions.
- **Nearest to contesting the unit or origin:** Sterz et al. 2024, p. 10, on the system's *input*, and CJEU C-634/21, para 61, which refuses to treat the upstream score as merely "preparatory".
- **Name-clash risk:** the review's phrase "semantic verificationism" (Goldman) could not be found. If Goldman does discuss verificationism in the 1999 book, it is likely the semantic or positivist doctrine, which is a different thing from Paper 2's "verificationist account of judgment". That is the agent's inference, so check it when the book is read.
