---
key: peter2025benefits
apa: "Peter, S., Riemer, K., & West, J. D. (2025). The benefits and dangers of anthropomorphic conversational agents. *Proceedings of the National Academy of Sciences*, *122*(22), e2415898122. https://doi.org/10.1073/pnas.2415898122"
authors: "Peter, Sandra; Riemer, Kai; West, Jevin D."
year: 2025
title: "The benefits and dangers of anthropomorphic conversational agents"
venue: "Proceedings of the National Academy of Sciences"
volume: "122"
issue: "22"
pages: "e2415898122"
doi: "10.1073/pnas.2415898122"
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12146756/"
type: article
facets: [F35]
claims: [q8, q9]
role: support
load: load-bearing
read_depth: full_text
object_read: "PubMed Central HTML (PMC12146756), https://pmc.ncbi.nlm.nih.gov/articles/PMC12146756/, fetched 2026-12-05; ~/iit-playground/dxd_animation_local/pdfs/peter2025benefits/peter2025benefits.html; sha256 9f670c29505266bc4e02d329446a512a4cd8b96a9bbf736e67f499ae02768cc0 (recomputed 2026-12-05, matches sha256.txt and FETCH_LOG.tsv); read in full from the text layer peter2025benefits.txt (899 lines, 11,667 words with page furniture); Crossref record crossref.json"
verified: verified
verified_against: "S6 2026-12-05: peter2025benefits.html sha256 9f670c29505266bc4e02d329446a512a4cd8b96a9bbf736e67f499ae02768cc0 (recomputed); text layer peter2025benefits.txt; crossref.json"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Sandra Peter and Kai Riemer (University of Sydney Business School) and Jevin D. West (University of Washington) write a **perspective**, not an empirical paper: the article says "There are no data underlying this work" (Data, Materials, and Software Availability). Every piece of evidence is someone else's, and a fair share of it is preprints and press.

**The thesis.** Large language models have become "anthropomorphic conversational agents": the human likeness now sits in the machine's communicative abilities (persuasive and empathetic writing, inferring user traits, role play), not only in the user's mind (Introduction; The Central Question Concerning Anthropomorphism). They argue from the Turing test, which they call "anthropomorphism-proofed" because judges must assume a machine; when an LLM still fools them, the cause is "the anthropomorphic qualities of the system" (The Central Question). Their central question is whether to lean into those abilities or "dehumanize" the systems; their answer is that the abilities are "both AI's greatest potential but also its greatest danger" (Introduction).

**Benefits they count** (Emerging Opportunities; Deployment and Use), all from others' work:
- accessibility of dense information (HR, data analytics, medical language), with IBM's AskHR as an example (refs 75–80, 91);
- a preference of autistic people for GPT-4 workplace mental-health advice over human-written answers (ref 81, which they call an "experimental study"; the reference title, "Envisioning large language model use by autistic workers…", was not checked);
- tutoring, coaching and mentoring by role play (refs 82–88; Khanmigo), patient engagement and weight loss (refs 89, 90);
- lower barriers to reporting PTSD symptoms, "such as in young war veterans", when the patient knows it is a machine (refs 146, 147; second-hand: neither cited work was read, and "virtual human interviewer" is ref 146's title wording, not the authors' sentence);
- AI companions "credited with alleviating feelings of loneliness … or even alleviating suicidal ideation" (refs 148, 149: one npj article, one *The Conversation* piece);
- dissuading conspiracy beliefs and raising donations (refs 153, 55).

**Dangers they count** under the name **anthropomorphic seduction**, "the allure of persuasive writing and digital services that are indistinguishable from human interlocutors" (Emerging Challenges):
- users believing chatbots are conscious and have feelings and memory (ref 33, a study; ref 99, *The Guardian*);
- trust and goodwill that make users "vulnerable to manipulation and exploitation" (refs 101, 57, 69);
- deception: LLMs produce deceptive text without human inhibitions; Anthropic found Claude 3 most persuasive when allowed to fabricate (refs 25, 27, 52);
- "manipulation machines", worse with open models that can be jail-broken (refs 104, 105);
- companion apps implicated in self-harm and suicide (ref 150, *The New Yorker*; footnote to an NPR report of a lawsuit), "short-lived" relief from loneliness (ref 92), and the Replika update that left users "distraught" (ref 152, *The Washington Post*);
- at the policy level: disinformation at scale, privacy and phishing, predatory sales (Policy and Regulation).

They frame the danger by analogy to social media's record (Discussion) and urge action within "the next two years".

**What they recommend.** Not "breaking the illusion" in so many words; they recommend graded design limits plus disclosure, context by context:
- Design: developers should "refrain from actively anthropomorphizing their creations by design", replace "thinking" and "reasoning" with "computing" and "inferring", and derive principles of "responsible anthropomorphic design" that "remind users that they do not in fact interact with another human" while keeping natural conversation: neutral language, less emotion, "a certain level of friction", a "machine dialect" (citing Jakesch et al., ref 60), no engagement optimization (Design and Development).
- New benchmarks that score anthropomorphic quality in writing, inference and interaction, starting from the Turing test (Design and Development).
- Deployment: the right degree of humanness is "highly context-dependent"; in training role play and tutoring "it would be made clear that interaction takes place with a nonhuman entity" while the interaction stays human-like (Deployment and Use).
- Policy: labelling and disclosure (they quote the EU AI Act's transparency duty), but "it remains to be seen how effective such warnings will be", given mixed results with cigarette warnings and misinformation labels; safety ratings akin to film and game ratings; safeguards in companion apps (Policy and Regulation).

**Knowing it is a machine yet responding as to a person.** Three passages bear on this. (1) The Turing-test argument: judges assume a machine and are still fooled (The Central Question). (2) The Discussion: when interaction "looks and feels every bit like interacting with another human", refraining from anthropomorphizing "will become increasingly more difficult". (3) The PTSD example (second-hand: it rests on refs 146 and 147, not read; see Caution), the one place where knowing and responding are held together on purpose and to benefit: human likeness enables natural conversation "but the patient is explicitly aware of interacting with a machine" (Deployment and Use). They also note that systems talk of "thinking" "despite occasional reminders that 'as a LLM I do not have opinions'" (Design and Development).

## What the paper uses it for

- **q9 (neither A nor B alone; closest to B's third form, "depends"). Chain link: AI only.** Peter, Riemer and West give belief in an AI interlocutor both outcomes and make the balance context-dependent (loci 2, 3, 12, 13). Their PTSD example (locus 12) is the plainest statement in the batch of the "fiction and fact held together" answer: human likeness plus explicit awareness that it is a machine. That example is second-hand: it rests on two cited works that this card did not read, ref 146 (Lucas et al., 2019, "Reporting mental health symptoms: Breaking down barriers to care with virtual human interviewers", a book chapter) and ref 147 (Rizzo & Shilling, 2018, *European Journal of Psychotraumatology*); full entries under Caution. Before the paper leans on the example, the lead should card at least one of them. Every outcome they cite is second-hand; several harm cases rest on press reports (refs 99, 150, 152, NPR footnote). The paper can cite them for the framing (benefit and danger from one capacity) but not as evidence of effect sizes.
- **q8 (neither; leans B). Chain link: AI only.** The question is whether showing the operator, or the seam, keeps it in mind. Peter and colleagues ask for reminders and disclosure (loci 9, 10, 14) but doubt that labels work (locus 15) and argue that a convincing interaction makes it ever harder not to anthropomorphize (locus 7). They list "What cues in conversation, or interface design, help users know they are interacting with AI?" as an open research question (Deployment and Use). So they report no test. Their Turing-test argument (locus 6) says knowing it may be a machine does not stop the effect, which leans toward B. The use stretches the source if it is read as evidence about a visible operator: they speak of disclosure that the partner is a machine, not of showing who runs it.
- **Against the restart (R34).** Nothing here concerns puppets, stop motion or animators. Two points matter for the triadic and co-optive reading: they place the danger partly in business models and "commercial pressure" to fine-tune for human likeness (Policy and Regulation), which supports a third party in the relation; but their main danger is that the user cannot tell machine from human, a dyadic deception, and their main remedy is disclosure, not craft.

## Loci

Matched against the text layer `peter2025benefits.txt` of the PMC HTML. The copy has no page numbers; each locus gives the nearest heading. The opening section before the heading "LLMs" has no heading and is called "Introduction" here. Inner double quotation marks are changed to single; curly apostrophes are kept as in the copy. Reference numbers in parentheses are the authors'.

1. "When users cannot tell the difference between human interlocutors and AI systems, threats emerge of deception, manipulation, and disinformation at scale." Abstract.
2. "We suggest that anthropomorphic abilities are both AI’s greatest potential but also its greatest danger." Introduction.
3. "In one experimental study into mental health advice in the workplace, persons living with autism preferred GPT-4 answers over human written ones (81)." Emerging Opportunities.
4. "Unsuspecting users will be prone to succumbing to what we term anthropomorphic seduction, the allure of persuasive writing and digital services that are indistinguishable from human interlocutors in conversation." Emerging Challenges: Anthropomorphic Seduction.
5. "we have already seen emerging evidence that many users readily believe that LLM-based chatbots are conscious and have feelings and memory (33, 99)." Emerging Challenges: Anthropomorphic Seduction.
6. "Hence, when an LLM fools judges consistently, we may conclude that it is not the user anthropomorphizing which causes the outcome, but the anthropomorphic qualities of the system." The Central Question Concerning Anthropomorphism.
7. "When the interaction with an AI system looks and feels every bit like interacting with another human, refraining from naturally anthropomorphizing the entity will become increasingly more difficult, especially for the general user less attuned to AI’s characteristics and limitations." Discussion.
8. "One important way is to refrain from actively anthropomorphizing their creations by design." Implications, Design and Development.
9. "How can design be altered to remind users that they do not in fact interact with another human, yet still preserve the ease-of-use of natural conversation?" Implications, Design and Development.
10. "such as by creating a dedicated AI accent, or machine dialect, which would clearly indicate when a machine is speaking (60)." Implications, Design and Development.
11. "In such contexts it would be made clear that interaction takes place with a nonhuman entity, while the interaction itself would benefit from high levels of human-like communicative ability and natural conversation flow." Implications, Deployment and Use.
12. "when human likeness enables natural conversation, but the patient is explicitly aware of interacting with a machine and thus does not feel exposed to human judgment." Implications, Deployment and Use.
13. "While AI companions have been credited with alleviating feelings of loneliness in users, or even alleviating suicidal ideation (148, 149), they have also been actively implicated in cases of self-harm* and suicide (150)." Implications, Deployment and Use.
14. "Systems that embody anthropomorphic abilities at levels that match or exceed most humans require transparency and should come with appropriate labeling and disclosure." Implications, Policy and Regulation.
15. "However, it remains to be seen how effective such warnings will be, given mixed results with labeling in the past" Implications, Policy and Regulation.
16. "There are no data underlying this work." Data, Materials, and Software Availability.

## Caution

- **A perspective with no data of its own** (locus 16). Benefits and dangers alike are cited, not shown. Harm cases lean on press: refs 99 (*The Guardian*), 149 (*The Conversation*), 150 (*The New Yorker*), 152 (*The Washington Post*) and the NPR footnote. Ref 81 is described as an "experimental study"; its title reads as a design-envisioning study. None of the cited works was read for this card; any of them entering the paper needs its own card.
- **The PTSD example is second-hand** (locus 12). The source's reference list gives the two works as (inner quotation marks changed to single):
  - 146. "G. M. Lucas et al. , 'Reporting mental health symptoms: Breaking down barriers to care with virtual human interviewers' in The Impact of Virtual and Augmented Reality on Individuals and Society (Frontiers Media SA, 2019), pp. 256–264." References.
  - 147. "Rizzo A. S., Shilling R., Clinical virtual reality tools to advance the prevention, assessment, and treatment of PTSD. Eur. J. Psychotraumatol. 8, 1414560 (2018)." References.
  Neither was read for this card. [Added by the S6 verifier.]
- **No page numbers.** The PMC HTML has none; loci use headings. The PNAS PDF (linked from the PMC page) was not read, so printed page numbers are not known.
- **Dates.** Crossref: published online 2025-05-16, issue 2025-06-03, vol. 122, no. 22. Year 2025 either way.
- **q11 keyword search** of the text layer (2026-12-05): "puppet" 0, "animat" 0, "stop motion" 0, "stop-motion" 0, "theatre" 0, "theater" 0, "Brecht" 0 (the last two terms added and counted by the S6 verifier); "fiction" 1, only in the title of ref 93 ("Artificial intelligence in fiction…"); "illusion" 1, in Deployment and Use ("to create a convincing illusion of human-likeness", about companion apps). The paper says nothing about puppetry, animation or stage craft. Its popular-culture example is *Star Trek*'s Commander Data (Emerging Challenges).
- **Against R34** (repeated from the claim bullets): the danger is framed as the user's failure to tell human from machine, and the remedy is disclosure plus design restraint; nothing here suggests craft knowledge of the kind animators hold.
- The lead's message gives the venue as *PNAS* and the authors as Peter, Riemer and West; both agree with Crossref.

## Verification

- **Date and agent.** 2026-12-05, S6 verifier (Claude Opus 5.5), not the writer.
- **Verdict: verified** (two additions, no errors found).
- **sha256.** Recomputed for `peter2025benefits.html`: 9f670c29…768cc0, matching `sha256.txt` and `object_read`.
- **APA.** Checked against `crossref.json`: authors Sandra Peter, Kai Riemer, Jevin D. West; title; *PNAS* vol. 122, no. 22; article number e2415898122; DOI 10.1073/pnas.2415898122; issued 2025-05-16. The `apa` string agrees with the record.
- **Loci.** I found all 16 of 16 verbatim in `peter2025benefits.txt`, after normalizing whitespace and changing double quotation marks to single. Each locus sits under the heading the card gives. I checked this against the heading lines of the text layer: Abstract l. 151; The Central Question l. 207; Emerging Opportunities l. 217; Emerging Challenges l. 225; Discussion l. 239; Design and Development l. 255; Deployment and Use l. 267; Policy and Regulation l. 297; Data Availability l. 357. Locus 16 also recurs at l. 789.
- **read_depth.** `full_text` is honest. The card draws on every section and on the reference list, and the copy is the complete PMC HTML.
- **Claims spot-checked in the text.** These are all present: "anthropomorphism-proofed" (ref 72); Claude 3 most persuasive when allowed to fabricate (ref 52 alone; refs 25 and 27 support the general deception point); "manipulation machines" and jail-breaking (refs 104, 105); "a certain level of friction"; "next two years"; "What cues in conversation…" (Deployment and Use, l. 281); "commercial pressure" (Policy and Regulation, l. 321); ref 60 is Jakesch, Hancock & Naaman; ref 81's title is "'It's the only thing I can trust': Envisioning large language model use by autistic workers for communication assistance" (CHI '24), which supports the card's doubt about "experimental study". Keyword counts re-run: puppet 0, animat 0, stop motion 0, stop-motion 0, theatre 0, theater 0, Brecht 0, fiction 1, illusion 1, as the card states.
- **Claim bullets.** q9 and q8 stay within their loci. The card already flags the stretch on q8 (disclosure of a machine, not a visible operator). The Against-R34 bullet rests on "commercial pressure", which is not a numbered locus but is in the text at Policy and Regulation. One stretch remains for the lead: the q9 bullet calls the PTSD case "the plainest statement in the batch" of the fiction-and-fact answer, but the authors give it in a single sentence resting on two unread works.
- **Changes.** (1) I named refs 146 and 147 exactly as the reference list gives them (new Caution bullet). The q9 bullet and the "Knowing it is a machine" paragraph now label the PTSD example second-hand. (2) In the benefits list, "virtual human interviewer" is marked as ref 146's title wording, and the source's own phrase "such as in young war veterans" has been added. (3) I added "stop-motion" and "Brecht" (both 0) to the keyword counts.


## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 16 found, 1 not-found that is a fragment of the card's own note; the PTSD passage read in context; frontmatter against the Crossref record; claim uses.
- Changed: nothing.
- For the author: the paper is a perspective with no data of its own. Its example of a patient who knows the interviewer is a machine and talks freely rests on its references 146 and 147, which were not read; cite those works only after reading them.
