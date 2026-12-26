# Stage 5 Audit and Red-Team: scaffolding-minds-review

Mode: book-review. Effort: full. Stage: 5, Manuscript Auditor. Written Friday, December 25, 2026 (ET).
File audited: 04_MANUSCRIPT.md, SHA-256 8d245f04814b19533020b88f4d673a8cc540b63f9c8cbcb527c16cbc0119aa77. Line numbers refer to that file.

## 1. Verdict

**REVISE.** 0 CRITICAL, 15 MAJOR, 30 MINOR (21 content, 9 style).

Citations and references match, every quotation of the article matches its page, and hygiene is clean. The problems lie in what surrounds the quotations. Several criticisms drop a hedge, a gloss, or an open statement in the article, and the main platform contrast is undercut by its own cited source. All fixes are local. None needs a new structure.

The most important fixes are M8 (drivers do compare), M2 and M3 (criterion 4), M4 (dropped "suggests"), M7 (convergence), M1 (misattached quotation), and M11 (uncited lab results).

## 2. MAJOR findings

### M1. Section 2.2, line 37

Original: Section 2 begins with niche construction in general, which occurs "when organism-mediated environmental modifications lead to persistent effects on selective pressures" (d'Errico et al., 2026, p. 2).

Problem: The article's sentence ends "evolution by niche construction occurs" (p. 2). The manuscript attaches the clause to niche construction itself. The error matters because section 3.1 rests on the difference between niche construction and evolution by niche construction (Matthews et al., 2014, p. 247). The quoted words match; the subject is WRONG.

Fix: Section 2 begins with niche construction in general and states that evolution by niche construction occurs "when organism-mediated environmental modifications lead to persistent effects on selective pressures" (d'Errico et al., 2026, p. 2).

### M2. Section 3.1, and Abstract line 7, line 103

Original: The article does not flag this change of meaning.

Problem: The article announces an expansion twice ("analyse and expand upon the ENC framework", p. 2; "Expanding on the three criteria for general niche construction mentioned above", p. 2) and then states the widening openly, naming four inheritance channels (p. 3). What it leaves unsaid is narrower: that Matthews et al. define an evolutionary response as genetic. Stage 2 also recorded, in fairness, that the article keeps the two-job structure of its source (target 1), and that note did not reach the manuscript. The abstract repeats the charge as "without flagging the change".

Fix: Line 103: "The article says that it expands the three criteria and names the wider channels of inheritance, but it does not tell readers that its source defines the response genetically (d'Errico et al., 2026, pp. 2-3)." Line 7: replace "while the article allows cultural inheritance without flagging the change" with "while the article allows cultural inheritance without telling readers that its source is narrower".

### M3. Section 3.1, line 107

Original: The discussion supports this reading, since it hedges the evidence with "possibly" for mate choice and formalized roles and calls lasting evolutionary consequences probable (d'Errico et al., 2026, p. 11).

Problem: This selects the hedged half of the paragraph. The same paragraph opens without a hedge: all three domains "affected cognitive and behavioural evolution" (p. 11). It also cites "preliminary evidence" on cognitive faculties and neural substrates (p. 11). The manuscript never reports either, nor the article's own test for criterion 4, "heritable changes in cognition, perception or behaviour" (p. 3). A reader cannot judge the lead criticism without them.

Fix: "The discussion opens by saying that all three domains affected cognitive and behavioural evolution, and it points to preliminary evidence on cognitive faculties and neural substrates. Its specific cases are hedged, with 'possibly' for mate choice and formalized roles, and it calls lasting evolutionary consequences probable (d'Errico et al., 2026, p. 11)." Also report the "heritable changes" test in line 45, pinned to p. 3.

### M4. Section 3.4, and 2.5 line 85, line 125

Original: The 2026 article says number symbols arose through cultural exaptations, which is firmer, and it cites no new test (d'Errico et al., 2026, p. 10).

Problem: The article's sentence begins "Recent archaeological research further suggests that" (p. 10). It then says the process "can be modelled as a five-stage scenario" and calls Les Pradelles "arguably the earliest evidence of numerical notation" (p. 10). The manuscript drops all three hedges and builds its criticism on the missing force. Line 85 drops "suggests" as well. With the hedges restored, "firmer" no longer follows. The comparison comes from Stage 2, target 8.

Fix: Line 125: "The 2026 article presents the scenario as something recent research suggests and as a process that can be modelled in five stages, and it cites no new test (d'Errico et al., 2026, p. 10)." This removes "which is firmer". Line 85: "The authors write that recent research suggests that numerical notations and number symbols "arose not from ..."".

### M5. Section 3.4, line 127

Original: while stating that their results cannot strictly prove that Aurignacian sign sequences encoded numerical information (Bentz & Dutkiewicz, 2026).

Problem: The source says the results cannot be taken to strictly prove that the sequences encoded "numero-ideographic information as in the case of protocuneiform" (abstract; checked in PMC12956821). The manuscript shortens this to "numerical information" and drops the protocuneiform comparison, which is a different and broader disclaimer. The wording is also close to the source without quotation marks, and "A recent analysis ... their" does not agree. SOFTENED is too mild here; the paraphrase changes scope.

Fix: "A recent analysis finds deliberate and conventional use of signs about 40,000 years ago, and its authors state that the results do not strictly prove the encoding of "numero-ideographic information as in the case of protocuneiform" (Bentz & Dutkiewicz, 2026)." Keep "number is unproven" as the reviewer's own conclusion.

### M6. Section 3.4, line 129

Original: The shell comes from the old Dubois collection, so about 540 ka is best read as an estimate with a wide range.

Problem: The manuscript omits how the shell was dated. Joordens et al. (2015, abstract) dated sediment contained in the shells and obtained a maximum age of 0.54 plus or minus 0.10 million years and a minimum of 0.43 plus or minus 0.05. That bears directly on the reworking point, and it means 540 ka is the maximum. The manuscript also hides that the "younger" channel has a maximum of 450 plus or minus 110 ka and an inferred minimum of 430 plus or minus 50 ka (Hilgen et al., 2023, abstract). An archaeologist will see this at once. Stage 2 had left the source unread.

Fix: "The shell comes from the old Dubois collection. Its date rests on sediment contained in the shells, which gave a maximum age of 0.54 plus or minus 0.10 million years and a minimum of 0.43 plus or minus 0.05 million years, so about 540 ka is the maximum of a range (Joordens et al., 2015)." Give the younger channel's range in the preceding sentence. Add the reference for https://doi.org/10.1038/nature13962 with the full author list from Crossref (the DOI and abstract were checked; the full author list was not).

### M7. Section 3.2, and line 111, line 113

Original: Convergence asks for more, such as evidence that the domains rose together at the same sites against a baseline.

Problem: This is the reviewer's standard, stated as if it were the meaning of the word. The article gives its own gloss: the converging trajectories "illustrate a broader evolutionary trend: the progressive dependence of cognitive functions on stable, interpretable and socially shared material structures" (p. 12). Lines 95 to 113 never quote or test that gloss. The authors can answer that they meant convergence in kind, which the manuscript already grants in the previous sentence. The criticism survives in a narrower form, aimed at "demonstrates".

Fix: Insert before the sentence: "The article glosses the convergence as "the progressive dependence of cognitive functions on stable, interpretable and socially shared material structures", which can be read as a shared direction of change (d'Errico et al., 2026, p. 12)." Then: "On the stronger reading, where the domains rose together, convergence would need evidence such as joint increases at the same sites against a baseline." End: "On that stronger reading, convergence is asserted rather than demonstrated."

### M8. Section 5.2, and Table 1 line 155, line 180

Original: A message built for one driver at one moment is not available to a generalized audience, and other drivers cannot compare it with their own.

Problem: The cited source reports the opposite practice. Rosenblat and Stark studied forums where drivers "compare and share practices and screenshots" (p. 3759), and say "Screenshots of surge rates and zones are often posted to forums" (p. 3766), one page before the pinned passage. Those screenshots concern surge maps rather than the log-off message, but they defeat a flat "cannot". Table 1 then cites the same source for "which removes mutual checking", which it does not say. This is the central contrast of the review.

Fix: Line 180: "A message built for one driver at one moment is not addressed to a generalized audience, and the platform gives other drivers no shared sign to check it against. Drivers do rebuild some of that check for themselves, since the same study reports that they compare practices and screenshots in online forums (Rosenblat & Stark, 2016, p. 3759)." Change the opening "while removing the second job" to "while weakening the second job", and line 155 to "Targeted address to one user at one moment (Rosenblat & Stark, 2016, p. 3767), which weakens mutual checking on this reading". Match line 182 ("without a shared, checkable sign") and line 230. The second clause of the first sentence is the reviewer's inference and should be labeled so.

### M9. Section 5.2, line 182

Original: Many bodily signals address known groups, and symbolic spaces in deep cave chambers were probably reached by few people (d'Errico et al., 2026, p. 4).

Problem: Page 4 says that symbolic spaces were often in deep cave chambers, "probably facilitating shared cognitive and emotional experiences". It says nothing about few people. The bodily claim has no support either, and p. 9 says such signalling addressed "a multitude of agents". Both are inferences presented under the article's citation.

Fix: "The article says that bodily signalling addressed a multitude of agents and that deep cave chambers probably supported shared experiences (d'Errico et al., 2026, pp. 4, 9). On my reading, many bodily signals still address known groups, and deep chambers may have been reached by few people."

### M10. Section 5.4, line 198

Original: The article itself lists digital devices among artificial memory systems and treats them as stores that people read, which leaves out the case in which a digital system selects, ranks, and commits (d'Errico et al., 2026, p. 9).

Problem: The same passage says these systems "condition the lives of virtually all human beings and actively contribute to shaping our cognition" (p. 9), and it speaks of digital technologies joining "intangible information networks" (p. 9). The manuscript reports neither, here or in line 81. "Treats them as stores that people read" is therefore too narrow, on the one passage where the article touches the review's subject.

Fix: "The article lists digital devices among artificial memory systems, says that these systems condition nearly everyone's life and help shape cognition, and describes them mainly as repositories. It does not discuss the case in which a digital system selects, ranks, and commits (d'Errico et al., 2026, p. 9)." Adjust line 220 to match ("Digital technologies are better divided ..." can stay).

### M11. Section 5.7, and 5.4 line 200, line 222

Original: since only 9.4 percent of strict mediated three-node forms in one lab study were irreducible.

Problem: Four lab results and one exact statistic appear with no citation, path, repository name, or commit, so a reader cannot check them. "The lab" is never identified, and the reader is not told that it is Roger's own repository. The figures themselves are accurate at cca0dd17 (section 6).

Fix: Name the source at first mention ("Models in my algorithmacy-lab repository ...") and cite four entries at sentence ends. Verified titles and commit-pinned URLs are in section 6.2. Roger should confirm the author form; the last commit on three of the files carries the name Roger Hunt and the essay's carries Ludwitt. Parity becomes 43 of 43, or 44 of 44 with Joordens et al. (2015).

### M12. Section 5.4, and 5.7 line 222, line 200

Original: They suggest that mutual checking among peers is a different mechanism from explanation, which connects back to the safeguard that a generalized audience provides.

Problem: The lab file reports a limit and a null that the manuscript drops. Its peer channel is asymmetric (transparency audit, L30: E relays W to C, while W reads C directly), so the model does not show mutual checking. No intervention produced a human-only complex (L28). In the disclosure study, the regime that raised the human share also took whole-triad integration to zero (L16, L18). In line 222, "A mediating record that both parties consult" is Stage 3's inference about a hybrid mediation path (L7, L22), not something the study modeled.

Fix: Line 200: "In these models a peer channel works differently from explanation. The channel was asymmetric, and no intervention produced a complex made up of the humans alone, so the link to mutual checking among peers is my inference." Line 222: "On a second path, where mediation was added without raising reliance on the system, the triad stayed integrated; reading that mediator as a record that both parties consult is my inference."

### M13. Section Table 1, and 5.3 line 188, line 161

Original: Coordinative cooptation, where actors and activities are drawn into an operator's arrangement (Stark & Vanden Broeck, 2024)

Problem: The compound "coordinative cooptation" appears nowhere in the source, according to the lab card Stage 3 used (submissions/lima_pdw/literature/cards/starkvandenbroeck2024.md, L14 and L18). Stage 3 recorded that caution and the manuscript lost it. The cell credits Roger's term to Stark and Vanden Broeck, and line 188 calls it "the basic coordinative operation" without saying whose claim that is.

Fix: Line 161: "What I call coordinative cooptation: actors are co-opted on platforms (Stark & Vanden Broeck, 2024, p. 1)". Line 188: "I call this coordinative cooptation and treat it as the basic coordinative operation of platform coordination."

### M14. Section 5.5, line 206

Original: The article strengthens "often" to "typically" and leaves out the second clause.

Problem: This breaks the S07 guardrail. "often" is a direct quotation from Sterelny (2004), whose page was never seen. The sentence before it reuses "less than optimal for any of their" users and "individualised at each use" nearly word for word without quotation marks. A search excerpt of the book confirms the wording, so the substance holds, but only at excerpt level.

Fix: "The cited source makes a weaker statement about how frequently shared artefacts fall short, and it adds that users have to adapt them each time they are used (Sterelny, 2004). The article's wording is stronger and leaves out the second point." The other route is to see the printed page and quote it with a pin.

### M15. Section 1, line 19

Original: in which a learned competence improves decisions beyond general ability (Peters et al., 2006; Reyna & Brainerd, 2023).

Problem: Peters et al. (2006, abstract) report that numeracy affected judgment and was not explained by general intelligence, and that the stronger affective meaning the highly numerate draw from numbers "may sometimes lead to worse decisions". "Improves decisions" is stronger than that source. Line 212 states the finding correctly ("affects judgment"), so the manuscript also disagrees with itself.

Fix: "in which a learned competence affects judgment in ways that general intelligence does not explain (Peters et al., 2006), and training in the gist of numbers can improve decisions (Reyna & Brainerd, 2023)." Split into two sentences if needed for end-of-sentence placement.

## 3. MINOR content findings

| id | line | original | problem and fix |
|---|---|---|---|
| m1 | 85 | they model five stages: butchery cut marks ... and number symbols proper | Six items are listed as five stages. p. 10 gives a foundation (cut marks) and five exaptations. Say "they start from butchery cut marks and model five stages:" and move the cut marks out of the list. |
| m2 | 91 | "in all three domains, material modifications persisted" | The quotation stops before "or were purposefully crafted to persist" (p. 10). Paraphrase the alternative after the quotation. |
| m3 | 93 | body culturalization possibly influenced mate choice, spatial structuring possibly promoted formalized roles | Add group cohesion, social learning, and the role of artificial memory systems in cultural transmission (p. 11). |
| m4 | 133 | (Bentz & Dutkiewicz, 2026; Paige & Perreault, 2024) | The citations support the previous sentence on technical complexity and sign use. They now sit on the reviewer's own conclusion. Move them up one sentence. |
| m5 | 135 | One commentator agrees that most work | Smaldino wrote the target article. Use "One theorist of group-level traits writes that most work". The source predates the article, so "agrees" should go. |
| m6 | 127 | (d'Errico et al., 2026, p. 10; Hayden, 2021) | Hayden accepts some marks as notations, so he is weak support for "the dispute". Overmann (2023) or Bentz and Dutkiewicz (2026) fits better. |
| m7 | 105 | Niche construction theory accepts ecological inheritance and a broader notion of evolution | This half comes from Scott-Phillips et al. (2014), checked in PMC4261998. Only Laland et al. (2000) is cited. Add the source. |
| m8 | 143 | about 1800 BCE fits Linear A on Crete rather than writing in Greek | The article says "Greece", a place (p. 9), and does not claim writing in Greek. Say "about 1800 BCE fits Linear A, which is attested mainly on Crete and does not write Greek", and drop the implied correction. Salgarella supports the scripts and places only at description level. |
| m9 | 143 | belong to a site later revised to about 200,000 years | In fairness, add that the revision was published on 9 May 2025, three days after the article was received, and before its acceptance. Hutson et al. date the Spear Horizon; whether the cited bone tools come from it was not checked. |
| m10 | 164 | Response to difficulty / More public, interpretable structures (d'Errico et al., 2026, p. 11) | Page 11 reports a trend, with no claim that it answers a difficulty. Rename the row "Direction of development", or mark the cell as the literate reading. |
| m11 | 162, 166 | Scaffolds support the people who use them ... (p. 8); Group performance mediated by an interested third ... (Galesic et al., 2023) | Page 8 supports only the inequality clause. Galesic et al. support collective myopia and harmful outcomes, with nothing on an interested third. Place each citation on its own clause. |
| m12 | 159 | Interpretive move / Governance tracking | The December 19 wording makes governance tracking the analytic stance. Label the row "Interpretive move or analytic stance". |
| m13 | 17 | The three modes run across three parallel conditions | The conditions are named and never used. Stage 3 section 3.3 has a three-sentence mapping that would fit in 5.1. |
| m14 | 162, 204 | ornaments as vectors of social inequality | The article writes "suggesting the emergence of" (p. 8), and C27 is an unchecked claim. Restore "suggests". |
| m15 | 19, 190 | participants and operators share one continuous surface; where that visible boundary ... is gone | The source describes platform organization as topologically without inside or outside. The surface wording and "is gone" are the reviewer's extension. Mark them as such ("as I read it"). |
| m16 | 49 to 75 | Coverage | Figure 3 is the only figure not mentioned. Also absent: Sima de los Huesos (p. 4), the two dimensions of body culturalization (p. 7), and the occasional 300 km transfers (p. 4). One clause each is enough. |
| m17 | 39 | "making cognitive tools and assembling other informational resources ..." | This is Sterelny's sentence (2010, abstract), quoted by the article. Cite "(Sterelny, 2010, as cited in d'Errico et al., 2026, p. 2)". |
| m18 | 248 to 252 | Reference order | APA ignores the apostrophe, so Dengsø (2025) precedes both d'Errico entries. |
| m19 | 246, 284 | Coulson et al. (2011); Ong (2012) | Coulson lacks a page range; Crossref has none either. The DOI record used for Ong is dated 2003, while the entry gives the 2012 edition. Confirm both at the publisher. |
| m20 | 5.3 | Selznick | Stage 3 recorded the Selznick lineage and its shift in meaning. The review never mentions it. One sentence would head off an organization theorist's objection, with a verified source. |
| m21 | 206 | individualised | US spelling is used elsewhere. M14's wording removes the word. |

## 4. Citation audit

### 4.1 Parity and placement

A script extracted 174 citation groups holding 187 citation instances and 39 unique works. The reference list has 39 entries. Cited without an entry: 0. Entries never cited: 0. Narrative citations: 0. Groups placed mid-sentence: 0. Alphabetical order inside parentheses: correct in every group. The list itself has one order error (m18).

### 4.2 DOI and URL resolution

All 38 DOIs resolve in the Crossref API. Titles, volumes, issues, pages or article numbers, and author names match, with these notes.

- d'Errico et al. (2026): volume 381, issue 1948, article 20240448, published 16 April 2026. Correct.
- Overmann (2023): the publisher's own page gives the book as *The Oxford Handbook of Cognitive Archaeology*. Crossref and Open Library omit "The". The manuscript's form, with "The", is correct and should stay. Crossref dates the chapter online 20 June 2023 with pages 411-432; Oxford dates the print volume 27 June 2024.
- Coulson et al. (2011): the Crossref record has no title, authors, or pages. The article PDF confirms title, authors, and abstract.
- Hilgen et al. (2023): Crossref lists 22 authors. The shortened APA form (19, ellipsis, last) is correct.
- Hinds and von Krogh (2024) and Stark and Vanden Broeck (2024): Crossref gives article numbers and no page ranges. The ranges 1-14 and 1-24 come from Stage 2.
- Ong (2012): the DOI record is dated 2003 (m19).
- Rosenblat and Stark (2016) has no DOI. The journal's PDF opened and matches volume 10, pages 3758-3784. The landing page URL itself was not opened.

### 4.3 Support checks

Access is what this audit read, not what Stage 2 read.

| source | result | access | lines |
|---|---|---|---|
| Aagaard (2021) | SUPPORTS | abstract | 204 |
| Bentz & Dutkiewicz (2026) | WEAK at 127 (M5), misplaced at 133 | full text | 127, 133 |
| Coulson et al. (2011) | SUPPORTS | full text | 141 |
| d'Errico et al. (2018) | SUPPORTS | full text | 85, 125 |
| d'Errico et al. (2026) | SUPPORTS except M1, M3, M4, M9, M10, m10 | full text | throughout |
| Dengsø (2025) | SUPPORTS | abstract | 204 |
| Galesic et al. (2023) | SUPPORTS at 135; WEAK at 166 | abstract | 135, 166 |
| Goren-Inbar et al. (2004) | SUPPORTS | abstract | 143 |
| Gupta et al. (2017) | NOT CHECKED here; Stage 2 read the preprint. A search excerpt of the authors' later reply confirms the word "overblown" | excerpt | 105 |
| Hayden (2021) | SUPPORTS at 226; WEAK at 127 | highlights | 127, 226 |
| Heyes (2018) | SUPPORTS as a general description | publisher description | 107, 123 |
| Hilgen et al. (2023) | SUPPORTS, with omission (M6) | abstract | 129 |
| Hinds & von Krogh (2024) | SUPPORTS for generative AI; the sentence generalizes to all such systems | abstract | 196 |
| Hutson et al. (2025) | SUPPORTS | full text | 143 |
| Jaubert et al. (2016) | NOT CHECKED here; Stage 2 read the summary | metadata | 119 |
| Kellogg et al. (2020) | SUPPORTS | abstract | 208 |
| Kelly (2020) | SUPPORTS | abstract | 119, 214 |
| Laland et al. (2000) | SUPPORTS second half only (m7) | abstract | 105 |
| Liu et al. (2021) | SUPPORTS | abstract | 143 |
| Matthews et al. (2014) | NOT CHECKED at p. 247; the publisher page did not load. An excerpt of a paper quoting it confirms "The first two criteria define the term niche construction" | excerpt | 37, 103, 117 |
| Muthukrishna & Henrich (2016) | SUPPORTS | abstract | 135 |
| Ong (2012) | SUPPORTS | publisher description | 214 |
| Overmann (2023) | SUPPORTS at excerpt level | excerpt | 125 |
| Paige & Perreault (2024) | SUPPORTS prior sentence; misplaced | abstract | 133 |
| Peters et al. (2006) | SUPPORTS at 212; WEAK at 19 (M15) | abstract | 19, 165, 212 |
| Reyna & Brainerd (2023) | SUPPORTS | full text | 19, 212 |
| Rosenblat & Stark (2016) | SUPPORTS the message; DOESN'T SUPPORT the comparison claim (M8) | full text | 155, 180 |
| Salagnon et al. (2024) | SUPPORTS | accepted manuscript on HAL | 123 |
| Salgarella (2020) | SUPPORTS places and scripts; date not seen | description | 143 |
| Scott-Phillips et al. (2014) | SUPPORTS | full text | 105 |
| Smaldino (2014) | SUPPORTS | abstract | 135 |
| Sosis et al. (2007) | SUPPORTS | abstract excerpt | 137 |
| Spengler (2021) | SUPPORTS | abstract and excerpt | 105 |
| Stark & Vanden Broeck (2024) | SUPPORTS at 188 and 190; DOESN'T SUPPORT the compound term at 161 (M13); extended at 19 | excerpt and lab card | 19, 160, 161, 188, 190 |
| Sterelny (2004) | SUPPORTS (M14 concerns form) | excerpt | 206 |
| Sterelny (2010) | SUPPORTS | full text | 178, 208 |
| Timms & Spurrett (2023) | SUPPORTS | abstract | 204 |
| Toups et al. (2011) | SUPPORTS | full text | 143 |
| Woolley et al. (2010) | SUPPORTS | abstract | 135 |

### 4.4 Uncited factual statements

Lab results at lines 200 and 222 (M11). The basis of the Trinil date at line 129 (M6). Ecological inheritance at line 105 (m7). The statements at lines 107 and 135 that the article does not cite Heyes or Muthukrishna and Henrich were checked by searching the full source text, and none of these names appears.

## 5. Quotations and page pins

47 quoted spans, counting single words and repeats. Every span from the article appears word for word on the pinned page. Lowercase openings in criteria 1 to 5 and at line 37 are permitted by APA. Commas inside closing quotation marks at lines 41, 69, 85, and 119 are the manuscript's punctuation, which US style allows. No ellipses or bracketed edits are used. "Bruniquel Cave. southwestern France" (line 57) reproduces a misprint; [sic] is optional.

| no. | line | span | page found | status | access |
|---|---|---|---|---|---|
| 1 | 27 | generally refers to the cognitive performance of a group of ag ... | 1 | VERIFIED | source text |
| 2 | 29 | In one sense, it is the consumers of information who form a co ... | 2 | VERIFIED | source text |
| 3 | 31 | each probably taking off at different temporal horizons | 2 | VERIFIED | source text |
| 4 | 33 | our focus on CI highlights phenomena that cannot be reduced to ... | 2 | VERIFIED | source text |
| 5 | 33 | with high-fidelity transmission building upon a pre-existing e ... | 2 | VERIFIED | source text |
| 6 | 37 | when organism-mediated environmental modifications lead to per ... | 2 | Words VERIFIED; use WRONG (M1) | source text |
| 7 | 39 | making cognitive tools and assembling other informational reso ... | 2 | VERIFIED | source text |
| 8 | 41 | an organism must significantly alter the informational profile ... | 2 | VERIFIED | source text |
| 9 | 41 | organism-mediated informational modifications must be sufficie ... | 3 | VERIFIED | source text |
| 10 | 41 | informational modifications must be usable and retrievable by  ... | 3 | VERIFIED | source text |
| 11 | 43 | informational modifications must generate evolutionary feedbac ... | 3 | VERIFIED | source text |
| 12 | 43 | informational modifications must support behavioural coordinat ... | 3 | VERIFIED | source text |
| 13 | 45 | Importantly, this does not necessarily presuppose genetic heri ... | 3 | VERIFIED | source text |
| 14 | 45 | epistemic tools for joint use are typically suboptimal for any ... | 3 | VERIFIED | source text |
| 15 | 47 | it is probable that epistemic functions were initially superim ... | 3 | VERIFIED | source text |
| 16 | 53 | distinguish inside from outside, private from public, domestic ... | 4 | VERIFIED | source text |
| 17 | 57 | subterranean seemingly symbolic spaces (such as Bruniquel Cave ... | 4 | VERIFIED | source text |
| 18 | 59 | Such ethnographic examples are, of course, not to be read as e ... | 4 | VERIFIED | source text |
| 19 | 63 | These practices meet criteria 1 to 3 for ENC, as they show inf ... | 5 | VERIFIED | source text |
| 20 | 67 | the processes by which individuals and societies imbue physica ... | 5 | VERIFIED | source text |
| 21 | 69 | these findings align with the hypothesis that the increasing c ... | 7 | VERIFIED | source text |
| 22 | 73 | suggesting the emergence of symbolic resources as vectors of s ... | 8 | VERIFIED | source text |
| 23 | 75 | Cultural body modification, considered in the four forms discu ... | 9 | VERIFIED | source text |
| 24 | 81 | AMSs are devices specifically conceived to record, store, tran ... | 9 | VERIFIED | source text |
| 25 | 83 | have been interpreted as early AMS instances | 10 | VERIFIED | source text |
| 26 | 85 | arose not from a linear evolutionary process but through a ser ... | 10 | VERIFIED; hedge outside the quotation dropped (M4) | source text |
| 27 | 87 | This development, though cognitively transformative, occurred  ... | 10 | VERIFIED | source text |
| 28 | 91 | in all three domains, material modifications persisted | 10 | VERIFIED, truncated (m2) | source text |
| 29 | 95 | are often not instantiated in view of a specific, designated i ... | 12 | VERIFIED | source text |
| 30 | 97 | Our framework demonstrates a progressive convergence of enviro ... | 12 | VERIFIED | source text |
| 31 | 103 | We consider an evolutionary response as a genetic change in a  ... | 247 (Stage 2) | NOT CHECKED against the page; matches Stage 2 QUOTE | publisher page did not load |
| 32 | 103 | Importantly, this does not necessarily presuppose genetic heri ... | 3 | VERIFIED | source text |
| 33 | 107 | possibly | 11 | VERIFIED | source text |
| 34 | 111 | each probably taking off at different temporal horizons | 2 | VERIFIED | source text |
| 35 | 119 | probably | several pages | VERIFIED | source text |
| 36 | 119 | possibly | several pages | VERIFIED | source text |
| 37 | 119 | seemingly | several pages | VERIFIED | source text |
| 38 | 125 | a testable five-stage scenario | abstract | VERIFIED | full text, PMC5784044 |
| 39 | 127 | have been interpreted as early AMS instances | 10 | VERIFIED | source text |
| 40 | 129 | evidence for reworking suggests that material found in the fos ... | abstract | VERIFIED to "suggests that"; remainder matches Stage 2 | abstract, OpenAlex |
| 41 | 141 | Rhino Cave (South Africa) | 4 | VERIFIED | source text |
| 42 | 141 | Rhino Cave, located at the World Heritage site of Tsodilo Hill ... | abstract | VERIFIED | full text PDF |
| 43 | 178 | informational resources in a shared space are sometimes reliab ... | 474 | VERIFIED | full text PDF; page number from Stage 2 |
| 44 | 180 | targeted | 1 | VERIFIED | source text |
| 45 | 190 | like the form of the Möbius strip, topologically without insid ... | 5 | VERIFIED | full text excerpt; page number from lab record |
| 46 | 206 | often | not seen | Guardrail breach (M14) | book excerpt |
| 47 | 206 | typically | 3 | VERIFIED | source text |

## 6. Coverage, fidelity, guardrails, theory, and lab

### 6.1 Coverage and upstream fidelity

All 15 units in Stage 1's coverage log are represented. Figures 1, 2, and 4 are discussed; Figure 3 is not (m16). 

- Dropped: Stage 2's fairness note on the two-job structure (M2); the caution about the compound term (M13); lab nulls and the asymmetry caveat (M12); the three-condition mapping (m13); Selznick (m20).
- Changed in strength: number symbols (M4), numeracy (M15), inequality (m14).
- Added without support: few people in deep chambers (M9), no comparison among drivers (M8).

### 6.2 Lab grounding

Four files and llms.txt were read through the GitHub connector at commit cca0dd17c0af2223d82441377d66121b31845113. No clone was made and nothing under dissertation/ was opened.

| claim in manuscript | file and lines | result |
|---|---|---|
| Disclosures that raised reliance lowered the human share; simplifying the system barely changed it (line 200) | explainability disclosures FINDINGS.md L12, L14 | ACCURATE: 65.4 to 53.1 percent; 65.4 to 66.7 percent |
| A faithful explainer did not reduce the stack; peer visibility raised the human share through a peer channel (line 200) | transparency audit FINDINGS.md L26, L28 | ACCURATE; caveat and null omitted (M12) |
| 9.4 percent of strict mediated three-node forms were irreducible (line 222) | mediated_or_irreducible.md L39 to L40 | ACCURATE |
| Mean integration fell; the endpoint depended on the gate (line 222) | phase transition FINDINGS.md L20, L24 | ACCURATE: 0.1414 to 0.0974 |
| A record both parties consult kept the triad integrated (line 222) | phase transition FINDINGS.md L22 | Result ACCURATE; interpretation presented as result (M12) |
| In silico scope and validation gap (lines 200, 222) | llms.txt, scope section | PRESENT |
| No consciousness claim | whole manuscript | PASS |

Verified entries for M11. Author form and format need Roger's confirmation. Dates are those of the last commit on each file.

1. Findings: Explainability Disclosures and the Legibility Illusion in Triads (W, S, C). December 22, 2026. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/cca0dd17c0af2223d82441377d66121b31845113/foundations/explainability_disclosures_and_legibility_illusion_in_triads/FINDINGS.md
2. Findings: Transparency / Legibility Audit (W, S, E, C). December 22, 2026. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/cca0dd17c0af2223d82441377d66121b31845113/foundations/transparency_legibility_audit/FINDINGS.md
3. Mediated, or Irreducible? When the Third Party Is Constitutive and When It Is a Conduit. June 22, 2026. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/cca0dd17c0af2223d82441377d66121b31845113/org_frontier/essays/mediated_or_irreducible.md
4. Findings: Oracy, Literacy, Algorithmacy Phase Transition in Triads (W, S, C). December 22, 2026. https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/cca0dd17c0af2223d82441377d66121b31845113/foundations/oracy_literacy_algorithmacy_phase_transition_in_triads/FINDINGS.md

### 6.3 Guardrails

| guardrail | result |
|---|---|
| Ten unchecked claims reported without judgment | PASS for C03 (33), C04 (29), C10 (47), C12 (49), C20 (67), C22 (67), C30 (79), C41 and C42 (97). C27 passes at line 73, but lines 162 and 204 drop "suggesting" (m14). None is called right or wrong. |
| S04 and S07 paraphrased only | S04 PASS. S07 FAIL: "often" is quoted and nearby wording is close to verbatim (M14). |
| S03, S24, S34 without preprint pins | PASS |
| December 19, 2026 definitions | PASS. All three environment phrases appear verbatim at line 17, with people as subjects as the prose model asks. |
| Functional co-option apart from Möbius and Selznick cooptation | PASS on separation (5.3). Attribution of the compound term fails (M13); Selznick is absent (m20). |
| Generalized audience against targeted address | PASS on the distinction and on the word "targeted" (180). The evidence is overstated (M8, M9). |
| Numeracy model rather than Ong | PASS on structure (19, 212, 214, 220). Strength issue at line 19 (M15). |
| Algorithmacy distinct from legibility | PASS (19, 164, 194, 200) |
| Möbius form | PASS with an attribution note (m15) |
| Lab scope, nulls, validation gap, no consciousness claim | PARTIAL. Scope, gap, and the 9.4 percent null are present. Two nulls and one caveat are missing (M12), and nothing is cited (M11). |

## 7. Adversarial review

Ranked by damage.

1. "Your own source shows drivers comparing notes." The contrast between a checkable public sign and an uncheckable private message is the review's main contribution, and Rosenblat and Stark built their study on forums where drivers compare. Answer: M8. A stronger version follows, since drivers have to build outside the platform the check that a public sign supplies for free.
2. "We did flag it." D'Errico et al. can point to p. 2 and p. 3. Answer: M2 and M3. The defensible point is that the source's genetic definition goes unmentioned.
3. "You removed our hedges and then called us overconfident." The number symbol passage says "suggests", "can be modelled", and "arguably". Answer: M4.
4. "You tested a convergence we did not claim." Answer: M7. Quote the gloss, separate shared direction from joint timing, and aim at "demonstrates".
5. "You faulted an archaeology article for ignoring platforms." The article includes digital devices but makes no platform claim. Stage 3 prepared the reply: the review tests the scope of the criteria. That reply is missing from the manuscript. Add one sentence at the start of section 5, for example: "The article does not set out to explain platforms, and I use them to test how far its criteria reach."
6. "The shell was dated directly." Answer: M6.
7. "The lab evidence is the author's own, uncited, and partial." Answer: M11 and M12.
8. "Criterion 5 without criterion 3 is no contradiction." The authors say criteria 1 to 3 establish the niche and criterion 5 captures its tie to collective intelligence (p. 3), so a platform that fails criterion 3 simply falls outside. Line 198 already offers this option. Say that it is the authors' likely answer, and that the cost is that digital coordination then needs another account.
9. "Early records also served interests." Hayden's tallies and debts, cited at line 226, show interests at work before platforms. The review implies at 5.5 that interest is what the article misses. Add that interest is old and that the mediated triad is what the review treats as new.

## 8. Hygiene

- clean_prose.py --inspect: 0 flags in 61,150 characters. Read-only run.
- Em dashes 0, en dashes 0, spaced hyphens 0, double hyphens 0 outside table separator rows. Page ranges use plain hyphens.
- Bold: the Keywords label only.
- Title: no subtitle and no colon.
- Banned words: none in body prose. "key feature" (95, 178) follows the article's own phrase. "robust signatures" (97) follows the article's "robust archaeological signatures".
- "Not X, but Y": one near case (s9). Seven uses of "rather than", all natural.
- Length: 9,047 words in the file and about 7,000 in the body. The brief sets no limit. The two review exemplars read run to about 6,900 and 8,400 words as saved files, so the length suits full effort.
- Line 238: the disclosure is honest and the bracketed placeholder is intentional. It must be filled before publication.

Hygiene result: PASS.

## 9. Substack style match

Compared with SUBSTACK_PROSE_MODEL.md and the openings, framework paragraphs, and lab references of the Elgin and Sorell exemplars.

MAJOR style triggers, all clear: ordinal chains 0; editorial "we" 0 (every "we" or "our" is inside a quotation); listed praise adjectives 0; imperative or staccato openings 0; denied claims nobody made 0; graded ending 0. The conclusion ends on scope, as the model asks.

Sentences average about 21 words with a median of 20, near the low end of the model's range. Body paragraphs average about 92 words, inside the 75 to 115 target. Definitions use people as subjects. The roadmap begins "Below, I". No sentence opens with "Because", and there are no questions.

| id | line | original | fix |
|---|---|---|---|
| s1 | 117 | The framework has real strengths. | Grades the source in a topic sentence. Cut it and open with "The five criteria are public and explicit". Rated MINOR because it carries no listed praise adjective and stands alone. |
| s2 | 147, 180, 208, 230 | this review's reading; On this review's reading | The model wants first person singular for the author's own moves. Use "my reading". |
| s3 | 21 | from its abstract to its back matter | A light form of "cover to cover". Use "Below, I reconstruct the article, then assess ...". |
| s4 | 123, 218 | Six and four consecutive sentences open with "The" | Vary the subject or join two sentences. |
| s5 | 27 to 97 | "The authors" opens about 20 sentences and "They" about 15 | Name the section, the practice, or the evidence as subject in some of them. |
| s6 | 107, 123, 143 | Paragraphs of 152, 149, and 129 words | Split at "If any lasting cultural change counts", "The study has no comparison", and "Among the writing dates". Six more paragraphs run 122 to 144 words. |
| s7 | 19, 194, 200 | Legibility is defined three times in nearly the same words | Keep the first and the application in 5.4; cut the restatement at line 200. |
| s8 | 119 | message sticks were indeed carried | Cut "indeed". |
| s9 | 105 | The dispute does not settle criterion 4, but it shows | Close to the banned contrast. Use "The dispute leaves criterion 4 open and shows". |

Content after restyling: citations and quotations survived. Concessions lost upstream are covered by M2, M4, M12, and objection 5.

Style result: acceptable match, with 9 MINOR items. The most audible gap from the exemplars is the run of "The authors" sentences in section 2.

## 10. Unverified items

1. Matthews et al. (2014), p. 247: the quoted definition and the page. The publisher page did not load. Stage 2 read the published PDF.
2. Stark and Vanden Broeck (2024): page numbers 1 and 5, and the absence of the compound term, rest on Stage 2 and the lab card. The p. 5 wording was confirmed in a text excerpt.
3. Sterelny (2004): wording seen in a search excerpt of the book; page not seen.
4. Spengler (2021), Gupta et al. (2017), Hayden (2021), Overmann (2023), Sosis et al. (2007): excerpt or abstract level only. Gupta's exact phrase was not seen here.
5. Jaubert et al. (2016): content not read here.
6. Salgarella (2020): the date for Linear A was not seen here.
7. Salagnon et al. (2024): the accepted manuscript was read in part; the journal typesetting was not.
8. Joordens et al. (2015): abstract only; full author list not checked.
9. Coulson et al. (2011) page range and the Ong (2012) edition year.
10. Whether the Schöningen bone tools cited by the article come from the redated horizon.
11. The ten unchecked claims remain unchecked by design.

04_MANUSCRIPT.md was not edited.
