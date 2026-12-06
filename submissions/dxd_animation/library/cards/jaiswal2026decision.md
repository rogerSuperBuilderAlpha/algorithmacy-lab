---
key: jaiswal2026decision
apa: "Jaiswal, M. (2026). *From charts to choices: A decision-aligned framework for selecting and governing data visualisation techniques in managerial analytics* [Preprint]. Cambridge Open Engage. https://doi.org/10.33774/coe-2026-ql8hr"
authors: "Jaiswal, Mamta"
year: 2026
title: "From charts to choices: A decision-aligned framework for selecting and governing data visualisation techniques in managerial analytics"
venue: "Cambridge Open Engage (preprint; Crossref group 'Management')"
volume: ""
issue: ""
pages: "1–12"
doi: "10.33774/coe-2026-ql8hr"
url: "https://doi.org/10.33774/coe-2026-ql8hr"
type: preprint
facets: [F29]
claims: [m7, p1]
role: contrast
load: exists
read_depth: full_text
object_read: "version: Cambridge Open Engage preprint PDF, 12 pages (A4), Producer 'ReportLab PDF Library', CreationDate 26 Nov 2026 (pdfinfo today); every page carries the footer 'https://doi.org/10.33774/coe-2026-ql8hr ORCID: https://orcid.org/0009-0002-1468-2404 Content not peer-reviewed by Cambridge University Press. License: All Rights Reserved'; p. 1 reads 'From Charts to Choices: A Decision-Aligned Framework for Selecting and Governing Data Visualisation Techniques in Managerial Analytics' and 'Author - Mamta Jaiswal'; crossref.json gives the title without 'From Charts to Choices:', author given 'Mamta' family 'Jaiswal' with the same ORCID, type posted-content/preprint, posted 2026-11-28, publisher Cambridge University Press; printed page numbers equal PDF pages; fetched from the Cambridge Engage asset URL (FETCH_LOG.tsv, route openalex_location_pdf); read in full from jaiswal2026decision.txt (pdftotext layout layer) with Figure 1 (p. 6) viewed on a page image at 80 dpi; place: ~/iit-playground/dxd_animation_local/pdfs/jaiswal2026decision/; date: 2026-12-04; sha256 of the PDF: 8238e118996f8e5ae7985b7955f9a9e24a53282854b660d1bbe76f4a3b1b3a8a (recomputed with shasum -a 256; matches sha256.txt); sha256 of the text layer: 93020f5c0d85924f198512ea162efc95fcaf933cb9d48f037c826f324f4e8d05 (recomputed; not listed in sha256.txt); card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "Cambridge Open Engage preprint PDF (sha256 8238e118…, recomputed, matches sha256.txt), read in full in jaiswal2026decision.txt (sha256 93020f5c…, recomputed) and checked page by page with pdftotext -layout per page; page images of pp. 1 and 6 at 80 dpi; crossref.json and openalex.json; ../PAPER_v3.md lines 97, 113, 115, 117, 133, 205; ../COURSE_v3.md line 172; triage/RUN7_G.md (Jaiswal rows, P8 row); 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Mamta Jaiswal argues that managers choose charts "by habit, software default or aesthetic preference rather than by the decision it is meant to support" (locus 1, p. 1), and proposes DAVS, "a decision-aligned framework ... for selecting and governing visualisation techniques" (locus 2, p. 1; ellipsis mine). DAVS stands for Decision context, Analytical task, Visual encoding and Stewardship. These are four layers worked in order, with feedback from later layers to earlier ones (p. 6; Figure 1, viewed on the page image).

**Selection by decision: yes, explicitly.** "The first layer asks what decision the display is meant to support" (locus 10, p. 6). The decision is described by type, "the decision-maker and the time available", frequency, the consequences of error and whether a group decides (locus 11, p. 6). The decision is translated into Amar et al.'s low-level tasks and Vessey's cognitive fit (p. 7, locus 12). Encodings are then ranked by "the importance and precision of the comparisons to be made" (p. 7). The guiding principles are "fit before form: the technique should be chosen only after the decision and the task have been stated" (locus 13, p. 7) and a "hierarchy of precision: the comparisons that matter most to the decision should receive the most accurate encodings and the most prominent positions" (locus 14, p. 7). The paper claims to extend cognitive fit by judging fit "against the decision and not only against an abstract task" (locus 20, p. 9). In a hypothetical retailer, "the same family of datasets yields four quite different displays" for four decisions (locus 15, p. 8).

**Static charts, not animation.** The techniques are bar, line, distribution, scatter, composition, flow, map, uncertainty and table displays (Table 1, pp. 4–5), plus interaction (filtering, drill-down, brushing, linked views; locus 25, p. 6). The word "animation" and the stem "anim" do not occur in the text layer (grep today). No animator's or filmmaker's craft is used.

**A framework, not empirical.** "This is a conceptual paper based on an integrative literature review" (locus 6, p. 4). "No primary data were collected, no human participants were involved, and no statistical testing was undertaken" (locus 7, p. 4). Sources were chosen "purposively rather than through an exhaustive database search" (locus 8, p. 4). The retail scenario is hypothetical (locus 9, p. 4). Five propositions "are not tested in this paper" (locus 17, p. 9). P1 holds that decision quality and speed are higher when technique fits task (locus 18), and P2 that fit matters more "for non-expert users and for decisions made under time pressure" (locus 19, p. 9). The limitations state that the framework "has not been tested with managers or against decision outcomes" (locus 21, p. 10).

**AI and the person.** AI appears as a source of displays to be governed. Tools "recommend charts, generate summaries and, increasingly, act on insights without human intervention" (locus 23, p. 3), and automatically generated displays need documentation "and a route for human review" (locus 24, p. 9). AI is not an intermediary that decides for a person or serves another party. The decision-maker is the manager, with no counterpart. The decider's skill enters in ~~three~~ **[S6: more]** places: as an attribute of the decision, as a moderator (P2, locus 19), and as training in the Stewardship layer: "users are trained to read the displays" (locus 22, p. 7). **[S6: Also: Table 2 lists "user skills" among the Stewardship layer's key inputs, with "review and train" as the implication (p. 7); §4 notes that multivariate displays "demand more skill from the reader" and that interaction "demands time and skill" (locus 30, p. 6); §8.2 says "Reading a chart is a learned skill" and asks for data-literacy training (locus 31, p. 10); and the Conclusion makes the reader a criterion of fit: a chart "is good or bad for a particular decision, task and reader" (locus 32, p. 10). Layer D asks the decision "by whom" (Table 2, p. 7; Figure 1).]** It is not the basis on which techniques are selected (my reading). **[S6: Confirmed in the sense that no layer's procedure selects a technique from the reader's skill, though the Conclusion names the reader as a criterion.]**

## What the paper uses it for

Directions are my reading of the text against the sentences in `../PAPER_v3.md` and `../COURSE_v3.md`.

- **PAPER line 205 (P8) and COURSE line 172 (C3), "I found none that selects techniques by the competencies a person needs to decide ...": the clause survives as worded; Jaiswal kills any looser form.** The clause says "techniques", not "animation techniques". Jaiswal does select display techniques by the decision they support (loci 10, 13, 14, 16). So a reader can raise this paper against the clause if "competencies" is read loosely as "what the decision requires". It does not meet the clause as written. Selection runs from the decision and the analytical task (loci 11, 12), not from competencies the person needs. The decider's skill is a moderator and a training target (loci 19, 22). **[S6: The Conclusion also names the "reader" as a criterion of fit (locus 32), so a referee could say Jaiswal selects by decision, task and reader. It does not work that out into a selection rule or into competencies needed to decide.]** The decision is the manager's own, with no intermediary and no counterpart. In P8 the earlier list names "animation techniques", but the final clause does not; the clause is safe only while "competencies" and "an interested intermediary" stay in it. The triage's advice to keep "animation" in the clause is a further safeguard that the text supports.
- **PAPER line 133 (P7), "What the model adds is a selection made through the competencies of a person who decides with a counterpart ...": survives.** Jaiswal makes a selection by decision without competencies and without a counterpart.
- **PAPER line 97, line 113, line 115, line 117: no bearing.** No animation, transitions, labels of provenance between parties (its "provenance" is data lineage, p. 7), keys or rule changes. A partial parallel to line 117: the Stewardship layer asks for named owners and a route for review of automated displays (locus 24), but not for bounding or timing changes.
- **Claim p1 (P1 selection): context only.** Proposition 1 (locus 18) is the chart-domain analogue of P1, a fitted selection beating an unfitted one, and it is untested.

**Against the triage (`triage/RUN7_G.md`, Jaiswal rows, read from the Crossref abstract).**
1. *Given name.* The triage writes "[given name not in record]". crossref.json has given name "Mamta", and the PDF reads "Author - Mamta Jaiswal" (locus 29, p. 1).
2. *Title.* The PDF's title begins "From Charts to Choices:", which the Crossref title omits.
3. *Licence.* The triage records "Green OA, CC BY-NC-ND, via SSRN 10.2139/ssrn.7741098 (Unpaywall)". The Engage PDF held here says "License: All Rights Reserved" on every page (locus 27). The SSRN copy was not seen [unverified]. **[S6: crossref.json's licence field points to the Engage terms of use (cambridge.org/engage/coe/legal-information?show=terms-of-use), not to a CC licence. openalex.json gives "cc-by-nc-nd" for the SSRN location only, and no licence for the Engage location, so the triage's CC BY-NC-ND has a record behind it but covers the SSRN copy. OpenAlex's primary DOI for this work is the SSRN one.]**
4. *"Not animation, not AI."* "Not animation" holds. "Not AI" overstates: AI-generated charts and summaries, agentic automation and conversational analytics are discussed (loci 23, 24; §2.6, §8.2), as displays to govern, not as an intermediary.
5. *"Narrows the loose form of m7 on the 'decision' term".* The text confirms it, with loci 13, 14 and 20 as the decisive ones.

## Loci

Printed page numbers, which equal PDF pages. Quotations are verbatim from the pdftotext layer and were checked with `grep -F` logic (whitespace collapsed, lines joined) against a per-page `pdftotext -layout` extraction of the PDF, on the page named: see Caution for the result. Typographic dashes as in the source.

1. "Yet the choice of chart, dashboard or interactive display is still often made by habit, software default or aesthetic preference rather than by the decision it is meant to support." Abstract, p. 1.
2. "to develop a decision-aligned framework, termed DAVS (Decision, Analytical task, Visual encoding, Stewardship), for selecting and governing visualisation techniques" Abstract, p. 1.
3. "the paper argues that a technique is effective only when it fits the decision context, the analytical task, the perceptual properties of the encoding and the organisational safeguards around its use." Abstract, p. 1.
4. "This conceptual paper has three objectives" Abstract, p. 1.
5. "The managerial question of how to move from a decision to a governed visual solution remains thinly theorised" §2.7, p. 4.
6. "This is a conceptual paper based on an integrative literature review." §3.1, p. 4.
7. "No primary data were collected, no human participants were involved, and no statistical testing was undertaken." §3.1, p. 4.
8. "Sources were selected purposively rather than through an exhaustive database search." §3.2, p. 4.
9. "The illustrative scenario is hypothetical: it does not report real company data, and nothing in it should be read as an empirical finding." §3.4, p. 4.
10. "The first layer asks what decision the display is meant to support." §5.2, p. 6.
11. "Relevant attributes include the type of decision (operational, tactical or strategic), the decision-maker and the time available, the frequency with which the decision recurs, the consequences of error, and whether the decision is made individually or by a group." §5.2, p. 6.
12. "the task and the data structure, not the personal preference of the designer, decide whether a graphic or a table is more appropriate" §5.3, p. 7.
13. "The first is fit before form: the technique should be chosen only after the decision and the task have been stated, so that no chart is built for its own sake." §5.6, p. 7.
14. "The second is a hierarchy of precision: the comparisons that matter most to the decision should receive the most accurate encodings and the most prominent positions." §5.6, p. 7.
15. "Across the four decisions, the same family of datasets yields four quite different displays." §6.6, p. 8.
16. "the technique follows from the decision and the task" §6.6, p. 8.
17. "They are stated at a conceptual level and are not tested in this paper." §7, p. 9.
18. "Proposition 1. Decision quality and decision speed are higher when the visualisation technique fits the analytical task than when it does not." §7, p. 9.
19. "Proposition 2. The benefit of task–technique fit is stronger for non-expert users and for decisions made under time pressure." §7, p. 9.
20. "It embeds task–technique fit within a wider decision context, so that fit is judged against the decision and not only against an abstract task." §8.1, p. 9.
21. "It is conceptual, and the framework has not been tested with managers or against decision outcomes." §9, p. 10.
22. "Learning means that users are trained to read the displays and that the effectiveness of the displays is reviewed." §5.5, p. 7.
23. "The first is automation: tools now recommend charts, generate summaries and, increasingly, act on insights without human intervention." §2.6, p. 3.
24. "Where displays are generated or summarised automatically, the same documentation and a route for human review should apply." §8.2, p. 9.
25. "Filtering, drilling down, brushing and linked views allow one display to serve several questions" §4, p. 6.
26. "RQ2: How can these dimensions be combined into a framework that helps managers choose among visualisation techniques for a given decision?" §1, p. 2.
27. "Content not peer-reviewed by Cambridge University Press. License: All Rights Reserved" footer, p. 1 (and every page).
28. "[Verify: Publication year 2027 is later than the current date; confirm the year.]" References, p. 11.
29. "Author - Mamta Jaiswal" p. 1.
30. "Parallel coordinates, scatter-plot matrices and heat maps help analysts compare many attributes at once, although they demand more skill from the reader." §4, p. 6. [added by S6]
31. "Reading a chart is a learned skill." §8.2, p. 10. [added by S6]
32. "A chart is not good or bad in itself; it is good or bad for a particular decision, task and reader, and only as trustworthy as the practices that stand behind it." §10, p. 10. [added by S6]

## Caution

- **Preprint, not peer reviewed** (locus 27). No venue other than Cambridge Open Engage.
- **Conceptual only.** No data, participants or tests (loci 7, 21); the scenario is invented (locus 9); the propositions are untested (locus 17). It shows that selection by decision has been proposed for charts, not that it works.
- **Reference-list residue.** Several references keep bracketed editor notes such as "[Verify: Publication year 2027 is later than the current date; confirm the year.]" (locus 28, p. 11), and one DOI is flagged as malformed (p. 11). Many recent references share authors (Siddiqui, Kamal). The reference list was read but not checked entry by entry.
- **Figure 1** is an image (p. 6); I read it on a page image at 80 dpi. Its ~~caption line~~ **[S6: title line, inside the image,]** reads "Technique selection moves from the decision to the display, and back through review" (image only; not in the text layer, so not quote-checked) [unverified by grep]. **[S6: confirmed on the p. 6 image. The caption, which is in the text layer, is "Figure 1. The DAVS framework for selecting and governing data visualisation techniques". The D box reads "What decision, by whom, how often, and at what stakes?"]**
- **Quote check.** 29 of 29 loci found on the page named (scratch script, python3 -I, outside the repo, run 2026-12-04). [S6: rerun by the verifier on per-page pdftotext layers: 32 of 32, including the three added loci.]

## Verification notes (S6)

- **Metadata.** The title, author (Mamta Jaiswal, ORCID 0009-0002-1468-2404), DOI 10.33774/coe-2026-ql8hr, type posted-content/preprint, posted 2026-11-28, publisher Cambridge University Press and group "Management" all match crossref.json. Crossref's title lacks "From Charts to Choices:" and ends with a full stop; the PDF p. 1 image prints the subtitle form with the prefix, as the card says. pdfinfo: 12 pages, A4, ReportLab, 26 Nov 2026. Hashes recomputed; the PDF matches sha256.txt. Printed page numbers equal PDF pages (pp. 1 and 6 images).
- **Licence.** "License: All Rights Reserved" appears in the footer of all 12 pages (count from pdftotext) and on the p. 1 and p. 6 images. Crossref licence = Engage terms of use; OpenAlex gives CC BY-NC-ND for the SSRN location only (triage note 3 extended).
- **Quotations.** 32 of 32 loci match the per-page pdftotext layer on the page named. Loci 30–32 were added by S6.
- **Never mentions animation: confirmed.** "anim" has 0 hits in the text layer, and the only figure (Figure 1, p. 6 image) has none.
- **A framework with no data: confirmed.** See loci 6, 7, 9, 17 and 21. The scenario is invented, and Propositions 1–5 are untested. Future research proposes experiments for P1–P4 (§9, p. 10).
- **Competencies only as a moderator: corrected.** The reader's skill appears as the P2 moderator, as a Stewardship input ("user skills", Table 2), as a training target (§5.5, §8.2), as a cost of some techniques (§4) and as a criterion of fit in the Conclusion ("decision, task and reader"). None of these is a selection procedure from what the person must be able to do. The P8/C3 clause survives as worded, but less comfortably than the card said: the Conclusion's "reader" is the opening a referee would use.
- **Other characterisations.** The AI reading holds. Automation and conversational analytics are governed, not interested intermediaries (§2.6, §8.2). §8.2 does ask that organisations decide "how the underlying query or logic is shown to the user, and who is accountable for the answer", a loose parallel to PAPER line 113's label. It says nothing of whose interest. The "no bearing" verdict on lines 97, 115 and 117 holds. The Figure 1 line is the title inside the image, not the caption (corrected).
