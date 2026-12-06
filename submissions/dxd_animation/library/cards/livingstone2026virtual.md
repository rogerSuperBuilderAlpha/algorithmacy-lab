---
key: livingstone2026virtual
apa: "Livingstone, T., & Ling, J. (2026). The virtual production of everyday life. *International Journal of Creative Media Research*, *14*. https://doi.org/10.24135/ijcmr.v14i2.173"
authors: "Livingstone, Tom; Ling, Jonah"
year: 2026
title: "The Virtual Production of Everyday Life"
venue: "International Journal of Creative Media Research"
volume: "14"
issue: ""
pages: ""
doi: "10.24135/ijcmr.v14i2.173"
url: "https://ijcmr.online/2/article/download/173/181"
type: article
facets: [F31, F32, F36]
claims: [q3, q4, q10, q11]
role: support
load: load-bearing
read_depth: full_text
object_read: "Open-access PDF (CC BY 4.0 per Crossref), 26 pages, no printed page numbers, from https://ijcmr.online/2/article/download/173/181 (FETCH_LOG.tsv, 2026-12-05); ~/iit-playground/dxd_animation_local/pdfs/livingstone2026virtual/livingstone2026virtual.pdf; sha256 bc35d6592e47254dbe9b05d6d0c1d7de8a81b54d81a3d6712fef8f4d85413a3f (recomputed 2026-12-05, matches sha256.txt); read in full 2026-12-05 from the single-column text layer livingstone2026virtual.txt split by form feed; Crossref record crossref.json, OpenAlex record openalex.json"
verified: corrected
verified_against: "livingstone2026virtual.pdf, sha256 bc35d6592e47254dbe9b05d6d0c1d7de8a81b54d81a3d6712fef8f4d85413a3f, via livingstone2026virtual.txt split by form feed (26 pages, matches pdfinfo), with crossref.json and openalex.json; S6, 2026-12-05"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12f
---

## What it argues

Tom Livingstone (University of the West of England) and Jonah Ling ("Spatial Computing & XR Experience Designer/Developer", who says he worked at Aardman, p. 22) argue that virtual production (VP) is "a significant inflection point" in the history of tangible user interfaces (TUI) (pp. 1–2). The paper has two parts:
- **A case study (§2, pp. 4–10)** of the UKRI-funded Virtual Production at Model Scale (VPaMS) project at Aardman Animations, launched in 2024.
- **A dialogue between the authors (§3, pp. 10–24)**, which ranges from game engines to data trees, skeuomorphs and Lefebvre's everyday life.

The case study is the part this library needs.

**The two tools.**
- **Puppet Sculpt Tool.** This tool was designed "to optimise the cycle of puppet design, review, iteration and sign-off" (p. 5). It places ZBrush sculpts of characters in mixed reality, inside "the physical spaces of production", beside puppets and sets that are already built. When a zoom-and-scale control was added, the creative stakeholders could "'find' appropriate scales without physical iterations". The tool thus moved "from being a pre-viz tool to active in the design process" (p. 6). Ling adds that users "could scale puppets and even change poses in VR" (p. 11).
- **Block Out Tool.** This tool was "initially scoped to speed up the translation of storyboards ... into animatics" (p. 7). It does so by scanning cardboard white-card set models, scaling them up and superimposing them on studio spaces. Staff could then "diverge from the storyboard shot list and find new ways of framing and staging action" (p. 8). With it, animators "pick up physical props to move virtual puppets" without having to "liaise with a pre-vis artist" (p. 13). Animators and directors of photography also used it to place virtual cameras and to judge whether a real camera would fit on the physical set (Video 2 caption, p. 12).

**What staff said.** The paper names one Aardman staff member and quotes one external interview:
- **Eve Bolotova, R&D Lead:** "we just blocked out a whole sequence with the set that was not there, with puppets which are not there… save money, save time, save space" (p. 8).
- **Nick Park,** quoted from a 2025 YouTube video (Corridor Crew): "You're in contact with the puppet every single frame" (p. 8).

Ling, as an author, reports an anecdote: one animator "kept ducking out the way after moving the puppet each frame", although the virtual camera could not see their hands (p. 13).

**Evidence base.** The method is stated in one sentence. The project assessed off-the-shelf VP toolkits, built experimental tools, and staged "a sequence of sandbox demos with stakeholders such as animators and directors, to refine and validate these tools" (p. 4). The paper gives no number of participants, no interview protocol, no measures and no analysis, and it refers to Livingstone (2025) in *Convergence* "for a deep dive". Ling concedes: "our conviction was that the VP workflow would produce more creative outcomes, but this is very difficult to objectively defend" (p. 20). Everything else is design narrative written by people who took part.

**What must stay physical.** Livingstone and Ling say this repeatedly:
- The animator's contact with the puppet "cannot be digitised" (pp. 8–9).
- The tools "make more time, space and money available for the non-digital practice of animation that can't be replicated" (p. 9).
- The tools were built "under the imperative to preserve the physical process of animation later in the workflow" (p. 23). They work around "the highest friction point of the process, the moment when the animator manipulates the clay" (p. 24).

All the tools act in **pre-production** (design sign-off, scale, blocking, animatics, camera placement). None changes what the animator sees while shooting frames.

**Direction of transfer.** The main direction is **HCI into stop-motion work**. The authors describe "experimental tools developed to integrate the affordances of virtual production workflows into the stop-frame animation powerhouse, Aardman Animations" (p. 3). A speculative return runs **from stop-motion craft into everyday interfaces**: "If the craft expertise of Aardman animators can be captured and translated into an efficiency in a hybrid Virtual Production stop-frame pipeline, what other forms of gesture and embodiment might be incorporated into the computational interfaces of the everyday" (p. 10). Ling adds that TUI presupposes that "those with learned craft-based skills can transfer these to a digital twin" (p. 22). In this return the craft carried over is bodily handling of props (gesture), not stop-motion's narrative or performance craft. None of it concerns AI or conversational agents.

## What the paper uses it for

- **q3 (why stop motion): mainly A; B only in pre-production.** Chain link: SM. For **A**, Aardman's aesthetic "depends on the tactility of the models on screen" and on materials "physically manipulated between every frame" (p. 4, citing Wells 1998). Park says the animator is "in contact with the puppet every single frame", and the authors call that contact impossible to digitise (pp. 8–9). For **rival B** (digital tools blur the line), the studio does run a "hybrid physical-digital workflow" (Abstract); the growing complexity of Aardman's minutes "depends on extensive post-production processes" (p. 5, citing Wood 2019), and *Chicken Run* (2000) used a digital intermediate (p. 4). The authors themselves reject erasure: the tools do not generate "a digitised version of stop-motion animation" (p. 9).
- **q4 (what the animator cannot see or undo): rival B for pre-production only; silent on shooting.** Chain link: SM. Against R34 (brief point 3), the tools let staff preview scale, staging and camera framing before anything is built, and "find" scales "without physical iterations" (p. 6). That is seeing and correcting in advance. The paper says nothing about frame grabbers or about the shoot itself. The pace contrast (VP refreshes "up to 60 times a second"; stop-frame proceeds "at less than a dozen frames a day", p. 4) is the only statement about the shooting stage. The ducking anecdote (p. 13) shows the animator's habit of keeping their hands out of the camera's view, which is a habit about what the audience must not see.
- **q10 (what has been carried from animation and puppetry to interfaces): an instance in the opposite direction, untested.** Chain link: SM (and HCI, not AI). The transfer runs from HCI/TUI and VP into a stop-motion studio. The only evaluation is the sandbox demos with unnamed numbers of stakeholders, which Ling admits are hard "to objectively defend" (p. 20). So the case fits rival B's "Much, and little tested" (RUN8_S0 §2), but in the opposite direction from the transfers q10 maps.
- **q11 (has anyone applied stop-motion craft to human–AI interaction): supports A (no such work found), as a near neighbour to be named.** Chain link: SM to HCI; not AI. This is an HCI paper that takes stop-motion craft as its case. Its forward direction (p. 10) speculates that animators' gesture expertise could inform everyday spatial interfaces. It does not apply stop-motion craft to human–AI interaction, conversational agents or LLMs. A gap sentence should name it as the nearest HCI work found, with its direction stated.
- **q5 (not tagged; for the lead).** The Puppet Sculpt Tool's "review, iteration and sign-off" cycle (p. 5) and the "stakeholders" who ratify puppet designs (p. 6) show the approval chain in a studio. That chain may bear on the co-optive question, which is not in this batch.

## Loci

The PDF prints no page numbers. Each locator is the PDF page, counted from the form feeds of the single-column text layer, plus the section. Quotations were matched against `livingstone2026virtual.txt` with line breaks collapsed to spaces. Curly apostrophes and single quotation marks are kept as printed. No inner double quotation marks occur in the passages quoted.

1. "These tools demonstrate how spatial interfaces can recontextualize embodied craft knowledge without displacing the material practices central to Aardman’s animation ethos." Abstract, PDF p. 1.
2. "We will do this, first, via a discussion of some experimental tools developed to integrate the affordances of virtual production workflows into the stop-frame animation powerhouse, Aardman Animations." §1, PDF p. 3.
3. "stage a sequence of sandbox demos with stakeholders such as animators and directors, to refine and validate these tools, and scope possible avenues of implementation" §2, PDF p. 4.
4. "stop-frame typically proceeds at less than a dozen frames a day" §2, PDF p. 4.
5. "Aardman’s iconic aesthetic depends on the tactility of the models on screen, the ineffable artefacts of a process in which materials are physically manipulated between every frame" §2, PDF p. 4.
6. "the Puppet Sculpt tool was designed to optimise the cycle of puppet design, review, iteration and sign-off" §2, PDF p. 5.
7. "thereby allowing them to ‘find’ appropriate scales without physical iterations. The application therefore went from being a pre-viz tool to active in the design process." §2, PDF p. 6.
8. "had the freedom to diverge from the storyboard shot list and find new ways of framing and staging action" §2, PDF p. 8.
9. "‘we just blocked out a whole sequence with the set that was not there, with puppets which are not there… save money, save time, save space.’" §2, PDF p. 8 (Eve Bolotova, R&D Lead).
10. "‘You’re in contact with the puppet every single frame.’ (Nick Park on Corridor Crew, 2025)" §2, PDF p. 8 (Park, quoted from a YouTube video).
11. "doesn’t generate a digitised version of stop-motion animation, but it does make more time, space and money available for the non-digital practice of animation that can’t be replicated." §2, PDF p. 9.
12. "If the craft expertise of Aardman animators can be captured and translated into an efficiency in a hybrid Virtual Production stop-frame pipeline, what other forms of gesture and embodiment might be incorporated into the computational interfaces of the everyday." §2, PDF p. 10.
13. "one of the animators kept ducking out the way after moving the puppet each frame because the experience was so similar to being on a physical set!" §3 Dialogue, PDF p. 13 (Jonah Ling).
14. "our conviction was that the VP workflow would produce more creative outcomes, but this is very difficult to objectively defend." §3 Dialogue, PDF p. 20 (Jonah Ling).
15. "TUI presupposes that we are competent at physical interactions, and that those with learned craft-based skills can transfer these to a digital twin." §3 Dialogue, PDF p. 22 (Jonah Ling).
16. "under the imperative to preserve the physical process of animation later in the workflow" §3 Dialogue, PDF p. 23 (Tom Livingstone).

## Caution

- **Interested authorship.** Both authors worked on the project they report. Ling says he worked at Aardman (p. 22), and the research was funded by UKRI's MyWorld programme (Acknowledgements, p. 24). The paper is a case narrative plus an authors' dialogue, not an evaluation. Treat staff statements as testimony collected by the developers.
- **Issue number unsettled.** The DOI contains "v14i2". Crossref gives volume 14 and no issue. OpenAlex gives volume 14, issue null and no pages. The PDF header reads "Vol.14, October 2026". The PDF's own DOI line reads "DOI: [10pt black]" (a template placeholder). The apa string omits the issue until the lead checks the journal page.
- **Pages.** There are no printed page numbers, and the record gives none. Cite by PDF page or section.
- **Pre-production only.** No tool changes the frame-by-frame shoot. Do not cite this paper for preview during animation (q4) beyond design and blocking.
- **Companion paper not read.** Livingstone (2025) in *Convergence* [R: 10.1177/13548565251394186] is the "deep dive" (p. 4) and may hold the method details this paper lacks.
- **Small errors in the source.** "Ishi and Ulmer, 1997" in the text, against "H. Ishii and B. Ullmer" in the references (p. 2). "Henry Lefebvre" (p. 3) against "Henri" (p. 23). "Kirstin Ross" (p. 3).
- **R34 cut-against list.** Loci 7 and 8 (staff preview and correct staging before building), and rival B context on p. 5 (extensive post-production).

## Verification

2026-12-05. S6 verifier, not the writer (Claude Opus 5.5). **Verdict: corrected** (one typographical fix; no substantive error found).

**Checked.**
- sha256 of the PDF recomputed: bc35d659…413a3f, matches `object_read` and sha256.txt. `pdfinfo` gives 26 pages; the text layer splits into the same 26 pages.
- All 16 loci found verbatim (whitespace collapsed), each on the PDF page the card gives. Speakers checked against the dialogue labels ("Tom Livingstone:"/"Jonah Ling:", later "TL:"/"JL:"): loci 13, 14 and 15 fall under JL, locus 16 under TL. Bolotova (locus 9) and Park (locus 10) are as attributed on p. 8.
- `apa`: authors, title, journal, volume 14 and DOI match `crossref.json`. Crossref and OpenAlex give no issue and no pages; the DOI string contains "v14i2"; the PDF header reads "Vol.14, October 2026" and its DOI line is the placeholder "[10pt black]". The card's handling (issue omitted, lead to check) is correct.
- Two tools: Puppet Sculpt Tool (pp. 5–6, 11) and Block Out Tool (pp. 7–8, 12–13, incl. Video 2 caption on p. 12) are described as the source describes them; both act before the shoot.
- Evidence base: the one-sentence method on p. 4 ("sandbox demos with stakeholders ... to refine and validate") and the pointer to Livingstone 2025 for "a deep dive" (p. 4); no participant numbers, protocol or measures anywhere in the text. Ling's "very difficult to objectively defend" is on p. 20. Confirmed.
- Direction of transfer: p. 3 states VP affordances integrated "into" Aardman (HCI into stop motion). The return direction is the single closing sentence of §2 on p. 10, phrased as a question without a question mark, immediately before "3: Dialogue". Confirmed as one-sentence speculation. No mention of AI, conversational agents or speech in the text.
- Other claims spot-checked: "inflection point" (p. 1), MyWorld funding and the 2024 launch (p. 4), *Chicken Run* digital intermediate and Wells 1998 (p. 4), Wood 2019 post-production (p. 5), "60 times a second" (p. 4), "cannot be digitised" (top of p. 9, the sentence starting on p. 8), "highest friction point" (p. 24, TL), Ling's Aardman remark (p. 22), "Ishi and Ulmer, 1997" (p. 2), "Henry Lefebvre" and "Kirstin Ross" (p. 3) against "Henri Lefebvre" (p. 23). All present.
- Claim bullets q3, q4, q10, q11: each stays within its loci and states its direction and limits. No overclaim found.

**Changed.**
1. q3 bullet: "(Abstract). the growing" → "(Abstract); the growing" (lower-case sentence start).

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: quote check 16 found; four passages read in context (p. 4, real-time rendering against "less than a dozen frames a day"; p. 9, the tools do not "generate a digitised version of stop-motion animation"; p. 9, "But it is also the case, inversely", and p. 10, the closing question of §2 (locus 12); p. 20, "very difficult to objectively defend"); frontmatter against the Crossref record; claim uses.
- Changed: nothing. Crossref gives volume 14 and no issue; the reference carries the volume and the DOI only.
- For the author: the nearest HCI work found that takes stop-motion craft as its case. The transfer runs from interface research into the studio: two prototype tools for planning puppets and sets before the shoot, shown to staff in demonstration sessions with no measure. The reverse direction, animators' embodied skill informing interfaces, is two forward-looking sentences (pp. 9–10), and they concern spatial interfaces, not AI. The gap sentence should name this paper with that direction stated.
