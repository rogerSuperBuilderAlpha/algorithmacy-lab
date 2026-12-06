---
key: so2026beyond
apa: "So, J., Cheng, C., & Krishna Murthy, S. (2026). Beyond anthropomorphism: A spectrum of interface metaphors for LLMs. In *Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems* (CHI EA '26) (pp. 1–7). ACM. https://doi.org/10.1145/3772363.3798591"
authors: "So, Jianna; Cheng, Connie; Krishna Murthy, Sonia"
year: 2026
title: "Beyond Anthropomorphism: a Spectrum of Interface Metaphors for LLMs"
venue: "CHI EA '26"
volume: ""
issue: ""
pages: "1–7"
doi: "10.1145/3772363.3798591"
url: "https://arxiv.org/abs/2603.04613"
type: proceedings
facets: [F35, F36]
claims: [q9, q10, q11]
role: contrast
load: load-bearing
read_depth: full_text
object_read: "arXiv v1 PDF (arXiv:2603.04613v1, 4 Mar 2026, set in the CHI EA '26 template with the ACM DOI), https://arxiv.org/pdf/2603.04613, fetched 2026-12-05 (FETCH_LOG.tsv); ~/iit-playground/dxd_animation_local/pdfs/so2026beyond/so2026beyond.pdf; 7 pages (pdfinfo); sha256 057227c964b4cbcfe95f43867beba8f08a59c9f6743df6cd1eea6bcabfedde1e (recomputed 2026-12-05, matches sha256.txt); read in full from the reading-order layer so2026beyond.ro.txt made today with pdftotext -raw; Figures 1 and 3 viewed as page images (pdftoppm, 80 dpi, scratch folder outside the repo); Crossref record crossref.json"
verified: corrected
verified_against: "S6 2026-12-05: so2026beyond.pdf (arXiv:2603.04613v1) sha256 057227c964b4cbcfe95f43867beba8f08a59c9f6743df6cd1eea6bcabfedde1e (recomputed); per-page pdftotext -raw and so2026beyond.ro.txt; pages 1 and 3 viewed as images; crossref.json"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Jianna So, Connie Cheng and Sonia Krishna Murthy (Harvard) write a "design provocation" (§1, §6) for CHI Extended Abstracts. They argue that LLM chat interfaces overly reinforce the anthropomorphic metaphor and that the remedy is a spectrum of alternative metaphors that make the differences between LLMs and humans visible.

**The problem.** Metaphors are partial, but the anthropomorphic one "hides crucial differences" (§1), so it "is often taken literally; users treat LLMs as if they are truly human" (abstract). Beyond language, the chat interface itself carries the metaphor: turn-taking, messaging-app layout, streaming text "suggesting speech", "blinking dots and spinners that frame computation as reflection" (§4), and greetings such as ChatGPT's "Where should we begin?" (§3). Differences appear only in small-font disclaimers; their Figure 2 shows Claude's disclaimer "in the smallest font of the interface" (p. 3). The harms they name (infidelity, psychosis, suicide, LLMs taken as God) are cited from press reports (refs [45] *WIRED*, [53] *New York Times*, [31] BBC, [1] BBC) (§§1–2).

**Desiderata** for a useful metaphor (§4): mediate mismatched conceptual systems and signal uncertainty; support understanding of constituent functions (generating, revising, reasoning); highlight differences as well as similarities; promote user agency; intervene at several levels of the interface (interaction paradigm, components, "motion and animations", iconography and typography). Examples of form changing the mental model: *Be the Beat* (an LLM in a boombox) and the *Stochastic Parrot* (a feathered AI on the user's shoulder).

**The spectrum** (§5; Figure 1). They "aggregated existing work from researchers and artists" and sorted it in an affinity diagram along anthropomorphism, system transparency and user awareness (p. 5). Figure 1 plots examples on two axes, low to high to hyper-anthropomorphism and low to high user awareness, with current LLMs (ChatGPT, Claude, Gemini, Deepseek, Perplexity, Replika) clustered at low awareness (page image). The organizing idea is **materiality**: make legible training data, annotation labour, energy and water costs (p. 5).
- **Anti-anthropomorphism** (§5.1): the LLM as a "Fire or energy generator" (energy and emissions, e.g. CodeCarbon) or as a "Datacenter" (e.g. TalkTuner, which exposes the LLM's model of the user).
- **Hyper-anthropomorphism** (§5.2): push human cues to excess to estrange. They ground it in **Brecht's Verfremdungseffekt**, "a concept from German theater", and give two routes: uncanniness (Marc Teyssier's *Eyecam*, a webcam in silicone flesh that blinks) and behavioural hollowness (a speculative interface as a company employee that "claps loudly after each user input").

They do not want to remove anthropomorphic cues, but to "de-emphasize or overly reinforce" them (p. 4). They also offer "initial examples of animations during natural loading pauses" that explain LLM processes (Figure 3, p. 5; panels labelled, as read from the page image, Chain-of-Thought, Diffusion Denoising, Autoregressive Decoding).

**Evidence.** No user study. The paper is speculative and critical design: theory, a curated set of existing artefacts, and design sketches. §6 lists what a test would need (workshops, prototypes, usability tests, behavioural studies; outcome measures "users' over-reliance or sense of awareness"). The one empirical claim in their favour is cited: "past work shows" that added friction such as multiple responses (ref [35]) "can encourage critical engagement and reduce over-reliance" (p. 5).

## What the paper uses it for

- **q9 (B: harms). Chain link: AI only.** So, Cheng and Krishna Murthy hold that literal belief in the anthropomorphic metaphor harms (loci 1, 3). Their harm evidence is press reports, not studies (Caution). They allow benefits ("maintain the benefits of LLM interactions while reducing the harms", p. 5) but name none.
- **q10 (B: much carried over, little tested). Chain link: theatre to AI; not puppetry, not stop motion.** The paper carries one stage concept into LLM interfaces, Brecht's alienation effect (locus 13), and says testing it is "underexplored" (locus 14). Its "animations" are explanatory interface motion during loading (loci 8, 9), not character animation and not an animator's craft. It does say that "motion and animations" are one level at which the anthropomorphic metaphor is built (§4). The use stretches the source if it is counted as an animation-to-agents transfer: no animation principle, practice or practitioner is named.
- **q11 (A: no prior work found in this source). Chain link: none.** The text mentions no puppetry and no stop motion (Caution, keyword search). Of the paper's terms, "theater" occurs once (Brecht) and "animat-" five times: four for interface motion and loading animations, and one in "inanimate" (§3, p. 3, on what triggers anthropomorphism) [S6: was "four times, all for interface loading animations"; the fifth is split "inani-/mate" across a line in the text layer]. This is the nearest LLM-metaphor work the H4 search found, and it does not apply stop-motion craft. It is the near neighbour the gap sentence should name.
- **Against the restart (R34).** The Brechtian move is the opposite of the animator's: it aims to prevent "emotional identification" and to make the audience "an observer external to a system" (locus 13), that is, an audience that never forgets the figure is made. If the paper argues that the animator's craft sustains a co-optive illusion, So and colleagues are the rival design stance from theatre: break immersion, not manage it. Their materiality spectrum also makes the hidden third parties (annotators, energy, data) visible, which supports a triadic reading but proposes exposure, not craft.

## Loci

Matched against the reading-order layer `so2026beyond.ro.txt`. Locators are page numbers of the copy, pp. 1–7, which match Crossref's page range 1–7; the copy prints no page numbers in its headers. Line-end hyphens are rejoined ("anthropomor-/phic" → "anthropomorphic"); where the PDF text layer runs words together, quotations restore the spaces. Inner double quotation marks are changed to single; curly apostrophes are kept as in the copy. Locus 2 spans a column break interrupted by the licence block.

1. "As a result, the metaphor is often taken literally; users treat LLMs as if they are truly human." Abstract, p. 1.
2. "We introduce a spectrum of metaphors from transparency-driven 'anti-anthropomorphism' to uncanny 'hyper-anthropomorphism'." Abstract, p. 1.
3. "In extreme cases, this delusion pushes users to harm, such as documented cases of infidelity [45], psychosis [53], and suicide [31] related to LLM use." §1, p. 2.
4. "In this design provocation, we explore how the anthropomorphic metaphor is overly reinforced in LLMs through interface design." §1, p. 2.
5. "In Claude, a disclaimer that the LLM is AI and can make mistakes is shown below the text box, in the smallest font of the interface." Figure 2 caption, p. 3.
6. "Differences are only addressed through disclaimers in small font, or are discovered by chance during conversation." §3, p. 3.
7. "a streaming text response suggesting speech, blinking dots and spinners that frame computation as reflection." §4, p. 4.
8. "We provide initial examples of animations during natural loading pauses that serve this purpose (Figure 3)." §4, p. 4.
9. "Animations designed to build user understanding of LLM processes during natural loading pause." Figure 3 caption, p. 5.
10. "We do not seek to eliminate anthropomorphic cues from LLM interfaces; instead, we seek to de-emphasize or overly reinforce anthropomorphic cues to distance the system from conventional human likeness and increase users’ critical engagement." §5, p. 4.
11. "We sorted these examples in an affinity diagram based on interface design along spectrums of anthropomorphism, system transparency, and user awareness." §5, p. 5.
12. "However, past work shows that increasing friction to LLM interactions, such as through providing multiple responses [35], can encourage critical engagement and reduce over-reliance on AI." §5, p. 5.
13. "This approach builds on Brechtian Verfremdungseffekt, or the alienation effect, a concept from German theater about preventing emotional identification by an audience and repositioning the user as an observer external to a system, making the familiar strange to provoke reflection rather than immersion." §5.2, p. 6.
14. "empirically characterizing how hyper-anthropomorphic interfaces could cultivate critical awareness of LLM systems represents a promising and underexplored research direction." §5.2, p. 6.
15. "Future work can include participatory design workshops to create more metaphors, prototypes of alternative interfaces, qualitative usability testing, and larger-scale behavioral studies that assess impact of interventions." §6, p. 6.

## Caution

- **Copy read is arXiv v1, not the ACM Digital Library version.** It carries the CHI EA '26 template, the ACM DOI and "7 pages"; whether the published version differs was not checked. All page locators on this card are the arXiv copy's PDF pages 1–7 (the copy prints no page numbers; its running heads carry only the short title and "CHI EA '26"). They agree with Crossref's range 1–7 but have not been checked against the ACM copy. [S6: locator sentence added.]
- **Third author's name.** The PDF and Crossref give "Sonia Krishna Murthy" (Crossref: given "Sonia", family "Krishna Murthy"). The lead's message gave "Sonia K. Murthy". The `apa` follows Crossref; the lead should confirm before citing.
- **No user study; no data.** Every claim of harm rests on cited press reports (refs [1], [31], [45], [53]) or on cited studies not read here; the design proposals are untested by the authors' own statement (loci 14, 15).
- **Reference-list oddities.** Refs [29] and [30] are the same Khadpe et al. (2020) paper; [29] is cited for the Stereotype Content Model applied to AI chatbots (§2), which its title does not suggest. Ref [4], Hume's *Natural History of Religion*, lists "Jonathan Bennett" as author. Check at source before relying on any.
- **Figure contents** were read from page images at 80 dpi; panel labels in Figure 3 and the placement of examples in Figure 1 are as legible at that resolution, not from a text layer.
- **q11 keyword search** of the text layer (2026-12-05): "puppet" 0; "stop motion" 0; "theatre" 0; "theater" 1 (§5.2, Brecht, locus 13); "stop-motion" 0; "Brecht" 1 (locus 13); "animat" 5 with line-end hyphens rejoined: four for interface motion and loading animations (§4, p. 4, twice; Figure 3 caption, p. 5, twice) and one in "anthropomorphize the inanimate and not-human [22, 27, 40, 54]" (§3, p. 3) [S6 correction: was 4; "stop-motion" and "Brecht" added]; "fiction" 1, only in the title of ref [20] (Dunne and Raby, *Speculative Everything: Design, Fiction, and Social Dreaming*); "illusion" 1, only in the title of ref [17] (Cuadra et al., "The Illusion of Empathy?"). Also present: "uncanny" (abstract, §5.2) and ELIZA, Nass's computers as social actors and Heider and Simmel 1944 as triggers of anthropomorphism (§1, §3).
- **Against R34** (repeated): the Brechtian stance keeps the audience aware the figure is made and treats that awareness as the goal, a theatrical rival to an animator's illusion-sustaining craft.

## Verification

- **Date and agent.** 2026-12-05, S6 verifier (Claude Opus 5.5), not the writer.
- **Verdict: corrected** (one keyword count; locator note added).
- **sha256.** Recomputed for `so2026beyond.pdf`: 057227c9…edde1e, matching `sha256.txt` and `object_read`. pdfinfo shows 7 pages, creator "arXiv GenPDF". The left margin of p. 1 is stamped "arXiv:2603.04613v1 [cs.HC] 4 Mar 2026" (seen in the page image and in the text layer).
- **(a) Third author.** The PDF byline (p. 1, page image and text layer) and its ACM Reference Format both read "Sonia Krishna Murthy". `crossref.json` gives given "Sonia", family "Krishna Murthy". The `authors` and `apa` fields already follow the record and the PDF ("Krishna Murthy, S."). "Sonia K. Murthy" does not occur in the copy. I made no change.
- **(b) Version.** `object_read` and Caution already say arXiv v1, not the ACM Digital Library version. I added a sentence to Caution: page locators are the arXiv copy's PDF pages, and that copy prints none.
- **APA.** Checked against `crossref.json`. Authors, title, DOI 10.1145/3772363.3798591, pages 1–7, publisher ACM and year 2026 (issued 2026-04-13) all agree. One difference for the lead, not changed: Crossref's container title is "Proceedings of the Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems". The `apa` uses "Extended Abstracts of the 2026 CHI Conference…", which is the PDF's own ACM Reference Format wording (p. 1).
- **Loci.** I found all 15 of 15 verbatim, after removing whitespace and rejoining hyphens. Each was matched against the single-page `pdftotext -raw` output of the page the card names. Loci 1, 3–15 are on the stated pages (1; 2; 2; 3; 3; 4; 4; 5; 4; 5; 5; 6; 6; 6). Locus 2 is on p. 1, split by the licence block as the card says; both halves were found. Section numbers agree with the headings in the text layer (§1 l. 58, §2 l. 145, §3 l. 193, §4 l. 247, §5 l. 332, §5.1 l. 432, §5.2 l. 447, §6 l. 477).
- **(c) q11 keyword check, re-run on the text layer.** I counted twice: on the raw layer, and with line-end hyphens rejoined. puppet 0; stop motion 0; stop-motion 0; theatre 0; theater 1 (Brecht, §5.2, p. 6); Brecht 1 (same sentence); fiction 1 (title of ref [20], Dunne & Raby); illusion 1 (title of ref [17], Cuadra et al.). "animat": 4 on the raw layer, as the card said, but **5** once line-end hyphens are rejoined. The fifth is "inanimate" ("anthropomorphize the inani-/mate and not-human [22, 27, 40, 54]", §3, p. 3), and the card's own loci policy rejoins hyphens. I corrected the q11 bullet and Caution. The four interface uses sit as the card says: p. 4 twice, p. 5 twice. A raw "theat" search also hits "theatlantic.com" in ref [7], which is irrelevant. The card's statement that the paper mentions no puppetry or stop motion holds.
- **Other claims checked.** Figure 1 (page image, 110 dpi) shows Replika AI, Deepseek, Perplexity, chatGPT, Claude and Google Gemini clustered at low awareness, and Code Carbon, TalkTuner, Be the Beat, Stochastic Parrot and Eyecam above the axis. Figure 2 (p. 3) shows "Where should we begin?"; in the text layer this greeting is run together ("Whereshouldwebegin?"). Present in the text: Fire or energy generator, Datacenter, TalkTuner, Eyecam (Teyssier), "claps loudly", "maintain the benefits", "users' over-reliance or sense of awareness". Refs [1] BBC (God), [31] BBC, [45] WIRED and [53] New York Times are as stated, and [29] and [30] are identical Khadpe et al. 2020 entries. Ref [4] reads "Jonathan Bennett. 1757. Natural History of Religion. David Hume (1757)." Heider and Simmel [27] is cited once, in §3 (p. 3), and ELIZA and Nass appear in §1.
- **Claim bullets.** q9, q10 and q11 stay within their loci, and the card already flags the q10 stretch. One addition for the lead: §2 (p. 3) has a second harm sentence beside locus 3, "these delusions have pushed people to harm, such as infidelity [45], psychosis [53], and suicide [31]" (read from the page image). It cites the same press reports, so it adds no evidence. The Against-R34 bullet's "makes the hidden third parties (annotators, energy, data) visible" is a fair gloss of the materiality section ("exposing LLMs as sociotechnical systems shaped by human labor, infrastructure, and data", abstract, p. 1; "the labor embedded in annotation", §5, p. 5).
- **Changes.** (1) "animat" count corrected from 4 to 5 in the q11 bullet and Caution, with the "inanimate" context. (2) "stop-motion" 0 and "Brecht" 1 added to the Caution keyword list. (3) Caution now states that all locators are arXiv-copy PDF pages.


## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 10 found, 4 found with spaces lost, 1 partial (the PDF text layer runs words together); the Brecht passage read in context (§5.2, arXiv p. 6); frontmatter against the Crossref record; claim uses.
- Changed: nothing. The `apa` keeps the PDF's "Extended Abstracts of…"; Crossref's container title begins "Proceedings of the Extended Abstracts of…".
- For the author: the copy is arXiv version 1, not the ACM version. Its one stage concept, Brecht's alienation effect, aims to stop the user identifying with the system, which is the opposite of helping an audience believe. It mentions no puppetry and no stop motion.
