# dxd_animation facets, run 7, part B (F26, F27, F28, F29)

> **[Drafted by Claude (Opus 5.5, research subagent), 2026-12-04, run `dxda-lib-2026-12e`, stage S1.]**
> Same format and marks as `FACETS_3_A.md`. S2 searches from this file
> (`python3 -I tools/search.py F26 --from FACETS_7_B.md`). **[R: id]** means a Crossref, arXiv, Open
> Library, eCFR or EUR-Lex record matched author, title and year today (2026-12-04); **[unconfirmed]**
> means no record matched. Every proposed key was grepped against `registry.tsv` today (registry rebuilt
> by the lead this morning, `RUN7_S0.md`). Nothing below comes from memory: where I remembered a work, I
> searched for it and list it only when a record came back. Works surfaced by Consensus were listed only
> after their DOI resolved at Crossref or their ID at the arXiv API. Claims are those of
> `tools/build_index.py`. My own inferences are marked "(my reading)".
>
> **Note for S2.** OpenAlex answered HTTP 429 from mid-session on, with `retry-after: 35904` and
> `x-ratelimit-remaining-usd: 0` (2026-12-04 14:01 GMT): the free daily budget is spent until about
> 2026-12-05 00:00 GMT. Crossref also gave intermittent 429s. Run the OpenAlex leg of `search.py` after
> the reset, or the OpenAlex hits will be empty without an error in `SEARCH_LOG.md`. The EU Publications
> Office SPARQL endpoint timed out (120 s); EUR-Lex pages answered HTTP 202 to curl (a bot challenge),
> so the legal texts were located through web-search results on `eur-lex.europa.eu`, not opened.

## Where the claims sit

| Facet | Claims | Paper sections | New (target) |
|---|---|---|---|
| F26 Primary craft and theory sources | c4–c8, m4, r23 | §1 (third paragraph), §2 (the stream as text), §3 (the craft), §4.4; Notes 3, 4, 9, 11 | up to 9, mostly upgrades |
| F27 Gaps in the model | c1, m2, m3, m6, p3, p6, p7 | §1, §5 (rows), §6 P3, P6, P7 | 6–8 |
| F28 Scope | c2, c4, r23 | §1 (scope), §2, §7 (limits) | 4–6 |
| F29 Novelty check 7 | c9, m7 | §1 (contribution), §6; Note 11 | search plan plus 0–3 cards |

## F26 Primary craft and theory sources: the works the paper cites secondhand or not at all (c4–c8, m4, r23)

**Establish.** PAPER_v3 leans on nine works that no library in the lab holds as a read copy with page
loci for the sentence the paper takes from them, or that are held in full elsewhere and only pointed to
here. Notes 3, 4, 9 and 11 list them as owed. The facet's job is not to search for new literature: it is
to find, for each work, (1) the database record that fixes author, title, year and edition; (2) what any
lab library already holds and at what depth; and (3) where a full copy can be had, so that S3 can read the
pages the paper needs. Two questions decide the paper's wording. First, which Silvio text carries the
definition of animation as "the projection of qualities perceived as human…": L. Stark (2024, p. 1664)
cites Silvio 2019, p. 52, and Maeda & L. Stark (2025, p. 1662) cite Silvio 2010 without a page
(`cards/stark2024animation.md`, Caution; `cards/maeda2025anthropomorphism.md`, lines 116–119). Only
Silvio's own pages can settle it. Second, whether Lachman (1997), an MIT thesis on mapping character
animation onto the interface, already does what §1 claims no prior work does (Note 11; POINTERS.md,
`lachman1997animist`). I did not fetch any text; the "where to get it" lines record what the records show.

**Queries:**
- `Silvio animation projection of qualities perceived as human`
- `Thomas Johnston illusion of life principles of animation`
- `Lachman animist interface character animation computer interface`
- `limited animation LaMarre anime machine`
- `Kaplin puppet theatre distance ratio`
- `unspaced text reading rate eye movements`

**Anchors.** Each was checked today; depth and copy route are given.
- Thomas & Johnston 1981, *Disney Animation: The Illusion of Life*, Abbeville Press [R: OL4266737M, edition record "Disney animation the illusion of life", Abbeville Press, 1981, 575 pp., by-statement "Frank Thomas and Ollie Johnston"; work OL2924612W]. This record settles the three items the dxda card leaves unchecked (year 1981, subtitle, Abbeville as the 1981 publisher); the card should be corrected from it. Held: `pointer: thomas1981illusion (dxdanimator, partial)`; the dxdanimator note is an abstract-and-catalogue card (18 lines): two sentences of summary ("twelve principles … make drawn characters feel alive"; "believability comes from the audience's emotional reading"), no page, no quotation, and its own Caution says "Summary not checked against the full text". So the "partial" depth adds nothing citable over this library's metadata card. Also `thomas1981illusion (ptanim, metadata)`. **Copy:** Internet Archive controlled-lending scans `bwb_S0-EDM-533` (1981) and `disneyanimationi0000fran` (1990), both flagged lendable/browsable in the archive.org search API today; two other archive.org uploads (`TheIllusionOfLifeDisneyAnimation`, `disney-animation-the-illusion-of-life`) carry no lending status and are of doubtful provenance (my reading): do not use. Bentley holding not checked (Primo needs a browser session); interlibrary loan otherwise. Pages the paper needs: the staging, anticipation and timing sections, and the demonstration Lasseter (1987, p. 37) quotes.
- Silvio 2019, *Puppets, Gods, and Brands: Theorizing the Age of Animation from Taiwan*, University of Hawaii Press [R: 10.1515/9780824880989; Crossref type "edited-book"]. Held: `silvio2019puppets (dxda, metadata)`, `silvio2019puppets (ptanim, metadata)`. **Copy:** OpenAlex marks it closed (is_oa false, checked before the quota ran out). The DOI resolves to a De Gruyter Brill e-book page whose table of contents is public; a web search today found no open edition. Whether Bentley's De Gruyter or Project MUSE packages include it is unchecked: S2 should look in Primo. Otherwise interlibrary loan. Page needed: p. 52 (the definition, per L. Stark 2024).
- Silvio 2010, "Animation: The new performance?", *Journal of Linguistic Anthropology* 20(2), 422–438 [R: 10.1111/j.1548-1395.2010.01078.x]. Held: `silvio2010animation (dxda, abstract)`. **Copy:** OpenAlex closed; Wiley. Bentley's Wiley Online Library subscription is the likely route (unchecked). Pages needed: p. 422 ("structuring trope") and p. 432 ("[hard] to separate"), which L. Stark quotes, and wherever the definition appears if it appears here (the Maeda & Stark attribution).
- Saenger 1997, *Space Between Words: The Origins of Silent Reading*, Stanford University Press [R: 10.1515/9781503619081]. Held: `saenger1997space (dxdfound, partial)`, whose note says "in this round I opened no text of the book"; its page loci (pp. x, 2, 85) are second-hand from facet notes built on an OCR copy "of doubtful provenance", and it asks for a print check of pp. x, 83, 85, 91, 100 and 176–177. Reviews held in full: `garrett1998saenger (dxdfound, full_text)`, `odonnell2000saenger (dxdfound, full_text)`. Also `saenger1997space (monograph, abstract)`, `saenger-1997-space-between-words (dial, verified)`. **Copy:** OpenAlex closed; POINTERS.md records that Bentley holds no e-book (Primo lists only reviews) and that archive.org `spacebetweenword0000saen` is restricted. Interlibrary loan of the print book is the remaining route. PAPER_v3 cites it for history only (Note 9), so one chapter (ch. 1, pp. 1–17, or ch. 4, pp. 83–99, per the Crossref chapter records cited in the dxdfound note) would do.
- Rayner, Fischer & Pollatsek 1998, "Unspaced text interferes with both word identification and eye movement control", *Vision Research* 38(8), 1129–1144 [R: 10.1016/s0042-6989(97)00274-5]. Held: `rayner1998unspaced (dxdfound, partial)`: PubMed abstract only, adversarially verified 2026-10-14; it quotes the abstract's "approx. 50%" and notes that the figure pools space-removed and x-filled conditions. Also `ozkan2026wordinitial (dxdfound, full_text)` (a later study, not this one). **Copy:** OpenAlex marks it bronze OA at ScienceDirect, but POINTERS.md records a Cloudflare CAPTCHA to the open route and a bot error through the Bentley proxy. Not to be bypassed. Route: Roger downloads from ScienceDirect in a browser, or interlibrary loan.
- Lachman 1997, *Animist interface: Experiments in mapping character animation to computer interface*, MIT thesis [R: OpenAlex W2229141576, type dissertation, author Richard Lachman, hdl 1721.1/61831; no Crossref record]. Not in the registry. POINTERS.md: the DSpace record page loads but the bitstream returns HTTP 429; not bypassed. **Copy:** OpenAlex lists the handle as the open-access URL, so the thesis is open; Roger downloads it from https://dspace.mit.edu/handle/1721.1/61831 in a browser. Read before the novelty sentence stands (F29).
- D. Stark & Vanden Broeck 2024, "Principles of algorithmic management", *Organization Theory* 5(2) [R: 10.1177/26317877241257213]. **Pointer.** Held full text in three libraries; the one with verbatim page loci is `pointer: stark2024principles (monograph, full_text)`: it quotes "on platforms they are co-opted" (pp. 1, 5), "The platform operator leverages rather than delegates" (p. 14), Table 1 (p. 14), the user "constructed by the algorithm" (p. 9). `stark2024 (research, full_text)` holds the typeset PDF and text (`pdfs/stark2024.txt`) with Table 1 at p. 14; `starkvandenbroeck2024 (lima, full_text)` quotes the abstract (p. 1) and records that "coordination gap" appears nowhere in the article. Lower: `stark2024principles (coordsov, abstract)`. **Copy:** OpenAlex: diamond OA at the DOI. Note 3's "activities" check can be done against the research library's text file.
- Burrell 2016, "How the machine 'thinks': Understanding opacity in machine learning algorithms", *Big Data & Society* 3(1) [R: 10.1177/2053951715622512]. **Pointer.** The note with verbatim loci and an S-stage verification is `pointer: burrell2016how (monograph, full_text)`: six quotations on printed pp. 1, 2, 3, 9 and 10, including the three forms of opacity with "(2) opacity as technical illiteracy" (p. 1, abstract), one locator corrected to p. 9; its copy is a third-party mirror of the SAGE typeset PDF, not compared with SAGE. `burrell2016 (designeth, full_text)` read the SAGE HTML and cites section headings, not pages. Others abstract only. **Copy:** OpenAlex: gold OA at SAGE.
- Kaplin 1999, "A puppet tree: A model for the field of puppet theatre", *TDR/The Drama Review* 43(3), 28–35 [R: 10.1162/105420499760347306]. Held: `pointer: kaplin1999puppet (ptanim, abstract)`: a one-sentence Crossref abstract ("distance is the degree of separation between performer and object, and ratio the number of objects compared to the number of performers"), no text, no loci. **Copy:** OpenAlex closed; MIT Press journal, also on JSTOR and Project MUSE (my reading from the publisher; Bentley access unchecked). Eight pages; interlibrary loan is cheap.
- LaMarre 2009, *The Anime Machine: A Media Theory of Animation*, University of Minnesota Press [R: OL24115832M, edition with subtitle "a media theory of animation", 2009; work OL17203968W]. This edition record supplies the subtitle the dxda card marks unchecked. Held: `lamarre2009anime (dxda, metadata)`; `pointer: lamarre2009anime (dxdanimator, partial)`, an abstract-and-catalogue card with no page or quotation. **Copy:** the Open Library edition carries `ocaid: animemachinemedi0000lama`, an Internet Archive lending scan (lending status not queried); Minnesota is also on JSTOR and Project MUSE (unchecked at Bentley). The paper needs the limited-animation chapters only.

**Target.** Up to 9, mostly depth upgrades. Priority: (1) Lachman 1997 (open; decides the c9/m7 novelty sentence); (2) Silvio 2019 p. 52 and Silvio 2010 pp. 422–438, together, to settle the attribution; (3) Thomas & Johnston 1981, the pages for staging, anticipation and timing; (4) Rayner et al. 1998 (the pooled 50%); (5) Kaplin 1999; (6) LaMarre 2009; (7) Saenger 1997, one chapter. D. Stark & Vanden Broeck and Burrell stay pointers: the lead checks any sentence against `stark2024principles` (monograph) and `burrell2016how` (monograph).

**Pointers.** dxda: `stark2024animation` (full_text; the Silvio loci through Stark), `maeda2025anthropomorphism` (full_text; the 2010 attribution), `lasseter1987principles` (full_text; also dxdanimator, partial; ptanim, abstract). monograph: `stark2024principles`, `burrell2016how`. research: `stark2024`. lima: `starkvandenbroeck2024`. dxdfound: `rayner1998unspaced`, `saenger1997space`, `garrett1998saenger`, `odonnell2000saenger`. ptanim: `kaplin1999puppet`. dxdanimator: `thomas1981illusion`, `lamarre2009anime`.

## F27 Gaps in the model: goals, the counterpart's inference, operator incentives, learning, designers, the triad in people, measuring algorithmacy (c1, m2, m3, m6, p3, p6, p7)

**Establish.** The model has seven gaps that a reviewer could name, and each needs at least one source
that states the problem, so that §7 can say the paper leaves it open rather than missing it. (1) **Goal
formation.** The paper's commuter forms a goal during the choice; Note 1 already reframes this with Lee &
Ariely (2006). The facet needs the constructed-preferences source that treats preference as built in the
act of choosing, and a definition of preference construction that says whether a goal, not only a
weight, can be built. (2) **The counterpart's inference.** In the triad the retailer's side can infer a
buyer's reservation price from what the buyer tells the agent. Economics has the seller conditioning
price on purchase history; 2024–2026 work has LLM negotiators modelling a counterparty's preferences.
(3) **Operator incentives and ranking rules.** The legal texts that require a platform to disclose the
main parameters of ranking and recommendation (P2B Regulation Art. 5; DSA Art. 27), to tell a person they
are dealing with an AI (AI Act Art. 50), and US endorsement rules (16 CFR Part 255). (4) **Learning an
AI's habits over time.** Mental models of an AI and how trust changes with use, beyond one session. (5)
**Designers.** Whether designers use human-AI guidelines and what the guidelines contain, against which
P7 is written. (6) **The triad in people.** Experiments in which an AI sits between two humans and shapes
or binds the outcome (P6's test bed). (7) **Measuring algorithmacy.** Scale-development procedure and the
existing algorithmic-literacy and awareness scales that a measure of algorithmacy would have to beat.

**Queries:**
- `constructed preferences goal formation during choice`
- `inferring reservation price from buyer messages negotiation agent`
- `personalized pricing conversational data price discrimination`
- `ranking transparency platform to business regulation main parameters`
- `longitudinal trust mental model AI system over time`
- `designers use of human-AI interaction guidelines practitioner study`
- `AI mediator between two human negotiators experiment`
- `algorithmic literacy scale development validation`

**Anchors.**
- Goal formation. Lichtenstein & Slovic (eds.) 2006, *The Construction of Preference*, Cambridge University Press [R: 10.1017/cbo9780511618031]; overview chapter [R: 10.1017/cbo9780511618031.002]. Warren, McGraw & Van Boven 2010, "Values and preferences: Defining preference construction", *WIREs Cognitive Science* [R: 10.1002/wcs.98] (I searched expecting 2011; Crossref gives 2010). Carded here, pointers only: `klein2007flexecution` (dxda), `kim2026discoverllm` (dxda), `lee2006shopping` (dxda), `bettman1998constructive` (dxda), `payne1992behavioral` (dxda), `simonson2008will` (dxda); `slovic1995construction` (dxda, metadata; dxdanimator, partial).
- Counterpart's inference. Acquisti & Varian 2005, "Conditioning prices on purchase history", *Marketing Science* [R: 10.1287/mksc.1040.0103]. Bar-Gill & Sunstein 2025, "Algorithmic price discrimination", chapter in *Algorithmic Harm*, Oxford University Press [R: 10.1093/oso/9780197778197.003.0002]. Cosentino, Shekkizhar, Earle et al. 2026, "Counterparty modeling is not strategy: The limits of LLM negotiators", arXiv [R: arXiv 2605.16575]: agents model the other side's preferences accurately but do not turn that into gains (from the abstract). Bergemann, Ghili, Hu et al. 2026, "Training language models for bilateral trade with private information", arXiv [R: arXiv 2604.16472]: effective LLM strategies "implement price discrimination through sequential offers" (abstract). A Shiller paper on first-degree price discrimination from browsing data [unconfirmed: two Crossref queries returned no match].
- Operator incentives and ranking rules. Regulation (EU) 2019/1150 (P2B), Art. 5 ranking [R: EUR-Lex ELI reg/2019/1150, page located by web search today; text not opened]. Regulation (EU) 2022/2065 (DSA), Art. 27 recommender-system transparency and Art. 38 non-profiling option [R: EUR-Lex CELEX 32022R2065, located; text not opened]. Regulation (EU) 2024/1689 (AI Act), Art. 50 transparency [R: EUR-Lex ELI reg/2024/1689, located; consolidated version 2026-07-27 also listed; text not opened]. 16 CFR Part 255, "Guides Concerning Use of Endorsements and Testimonials in Advertising", and Part 465, "Rule on the Use of Consumer Reviews and Testimonials" [R: eCFR title 16 structure API, current]. Article wording must be read from the official texts before any sentence cites them; the web-search summaries are not a source. Pointer: `abdollahpouri2020multistakeholder` (dxda).
- Learning over time. Holliday, Wilson & Stumpf 2016, "User trust in intelligent systems: A journey over time", IUI [R: 10.1145/2856767.2856811; Crossref title gives the main title only]. Bansal, Nushi, Kamar, Lasecki et al. 2019, "Beyond accuracy: The role of mental models in human-AI team performance", HCOMP [R: 10.1609/hcomp.v7i1.5285]; not in the registry (only `bansal2019updates` is, dxda full_text).
- Designers. Yang, Steinfeld, Rosé & Zimmerman 2020, "Re-examining whether, why, and how human-AI interaction is uniquely difficult to design", CHI [R: 10.1145/3313831.3376301]. Wright, Wang, Park, Guo et al. 2020, "A comparative analysis of industry human-AI interaction guidelines", arXiv [R: arXiv 2010.11761]. Weisz, He, Muller, Hoefer et al. 2024, "Design principles for generative AI applications", CHI [R: 10.1145/3613904.3642466]. None in the registry. Amershi et al. 2019 is already cited.
- The triad in people. Kobiella, Isroilov & Schmidt 2025, "When AI joins the negotiation table: Evaluating AI as a moderator", CUI [R: 10.1145/3719160.3736630] (n = 30, human–human negotiation with and without an AI moderator; abstract). Hale & Gratch 2026, "AI mediators regulate emotion and create value in disputes", ACII [R: 10.1109/acii71584.2026.11799230] (between-subjects: human, AI or no mediator). Tessler, Bakker, Jarrett, Sheahan et al. 2024, "AI can help humans find common ground in democratic deliberation", *Science* [R: 10.1126/science.adq2852]. Pointer: `hohenstein2020ai (monograph, full_text)`, `hohenstein2020 (lima, full_text)` (AI-mediated communication between two people; [R: 10.1016/j.chb.2019.106190]); `hancock2020ai (dxda, full_text)`. None of these has an intermediary with its own interest that binds both sides (my reading, from abstracts), which is the gap P6 names.
- Measuring algorithmacy. MacKenzie, Podsakoff & Podsakoff 2011, "Construct measurement and validation procedures in MIS and behavioral research", *MIS Quarterly* [R: 10.2307/23044045] — `pointer: mackenziepodsakoffpodsakoff2011 (research, abstract_only)`, so a card here is an upgrade. Hinkin 1998, *Organizational Research Methods* [R: 10.1177/109442819800100106] — `pointer: hinkin1998brief (monograph, full_text)`. Long & Magerko 2020, "What is AI literacy?", CHI [R: 10.1145/3313831.3376727] — `pointer: long2020 (lima, full_text)`. Carded here, pointers only: `dogruel2021development` (dxda, full_text), `zarouali2021recommended` (dxda), `cotter2022practical` (dxda); also `dogruel2022 (research)`, `dogruel2022ics (lima)`.

**Target.** 6–8 new. Priority: (1) one triad experiment (Hale & Gratch 2026 or Kobiella et al. 2025), read for whether the AI could bind or only advise; (2) Cosentino et al. 2026 for the counterpart's inference; (3) the P2B Art. 5 and DSA Art. 27 texts, read from EUR-Lex in a browser; (4) Yang et al. 2020 or Wright et al. 2020 for P7; (5) Holliday et al. 2016 for learning over time; (6) Warren et al. 2010 for the definition of preference construction; (7) MacKenzie et al. 2011 as an upgrade from abstract.

**Pointers.** dxda: `klein2007flexecution`, `kim2026discoverllm`, `lee2006shopping`, `bettman1998constructive`, `payne1992behavioral`, `simonson2008will`, `slovic1995construction`, `abdollahpouri2020multistakeholder`, `bansal2019updates`, `hancock2020ai`, `dogruel2021development`, `zarouali2021recommended`, `cotter2022practical`. monograph: `hohenstein2020ai`, `hinkin1998brief`. research: `mackenziepodsakoffpodsakoff2011`, `hinkin1998`, `bilgihan2026`. lima: `hohenstein2020`, `long2020`.

## F28 Scope: voice and screen readers, agent-to-agent exchange, culture (c2, c4, r23)

**Establish.** The paper's claim that on-screen text is an image (R23) and that display, order and
content are the animation assumes a sighted reader of a screen. Three boundaries need a source each so
that §7 can draw them. (1) **Voice and screen readers.** A voice agent presents options one at a time in
sound, and a screen-reader user hears streamed text through live regions that announce changes; both
remove the "frames" the model times. The facet needs the accessibility mechanism (WAI-ARIA live regions),
one study of blind users of generative AI, and the voice-shopping experiments on sequential presentation
and order. (2) **Agent-to-agent exchange.** When both buyer and seller delegate (B2A2C), no human
watches the stream; the model's viewer disappears. (3) **Culture.** Silvio's theory comes from Taiwan,
and anthropomorphism of chatbots varies across cultures; the facet needs cross-cultural evidence so the
paper does not generalise a US-sample result.

**Queries:**
- `screen reader users generative AI chatbot accessibility`
- `ARIA live regions screen reader dynamic content`
- `voice shopping sequential product presentation order`
- `voice assistant recommendations consumer choice experiment`
- `LLM agents negotiate with each other buyer seller`
- `cross-cultural anthropomorphism chatbot experiment`

**Anchors.**
- Adnin & Das 2024, "'I look at it as the king of knowledge': How blind people use and understand generative AI tools", ASSETS [R: 10.1145/3663548.3675631].
- Thiessen & Chen 2007, "Ajax live regions", W4A [R: 10.1145/1243441.1243448]; Thiessen 2011, "WAI-ARIA live regions and HTML5", W4A [R: 10.1145/1969289.1969324]. W3C, *Accessible Rich Internet Applications (WAI-ARIA) 1.2*, W3C Recommendation 6 June 2023 [R: w3.org/TR/wai-aria-1.2, title and status read today].
- Halbauer, Jacob & Klarmann 2022, "Brand presentation order in voice shopping: Understanding the effects of sequential product presentation", *Journal of Retailing* [R: 10.1016/j.jretai.2022.06.002]. Mari, Mandelli & Algesheimer 2026, "AI-assisted shopping on voice assistants: The efficiency–autonomy consumer decision trade-off", *Journal of Interactive Marketing* [R: 10.1177/10949968251400616]. Flavián, Akdim & Casaló 2022, "Effects of voice assistant recommendations on consumer behavior", *Psychology & Marketing* [R: 10.1002/mar.21765]. None in the registry.
- Bianchi, Chia, Yuksekgonul et al. 2024, "How well can LLMs negotiate? NegotiationArena platform and analysis", arXiv/ICML [R: arXiv 2402.05863]. Xia, He, Ren, Miao et al. 2024, "Measuring bargaining abilities of LLMs: A benchmark and a buyer-enhancement method", Findings of ACL [R: 10.18653/v1/2024.findings-acl.213]. Pointers: `pattabhiramaiah2026agentic` (dxda, full_text; B2A2C), `liu2026sovereignnegotiation` (dxdfound, full_text), `zhu2026choose` (dxdfound, partial).
- Folk, Wu & Heine 2025, "Cultural variation in attitudes toward social chatbots", *Journal of Cross-Cultural Psychology* [R: 10.1177/00220221251317950]. Liu, Li, Chen, Zhang et al. 2024, "Understanding public perceptions of AI conversational agents: A cross-cultural analysis", CHI [R: 10.1145/3613904.3642840]. Pointer: `schimmelpfennig2025humanlike` (dxda, full_text; ten-country experiment; its abstract names "conversation flow, response speed" as the cues users read, which bears on c4 (my reading)).

**Target.** 4–6 new. Priority: (1) Adnin & Das 2024; (2) Halbauer et al. 2022 (order in sequential presentation is the voice analogue of P0); (3) one live-regions source (the W3C spec for the mechanism); (4) Folk et al. 2025; (5) Bianchi et al. 2024 or Xia et al. 2024 for agent-to-agent, only if `pattabhiramaiah2026agentic` does not cover the scope sentence.

**Pointers.** dxda: `pattabhiramaiah2026agentic`, `schimmelpfennig2025humanlike`, `silvio2019puppets`, `stark2024animation`. dxdfound: `liu2026sovereignnegotiation`, `zhu2026choose`. research: `bilgihan2026` (extended_preview).

## F29 Novelty check 7: animation techniques selected by decision competencies (c9, m7)

**Establish.** §1 and §6 claim that no prior work selects animation techniques by the decision
competencies of the person deciding, or by what a decider needs, for AI or LLM interfaces. Run 7 must
document the gap search that licenses the sentence "I found no work that does X in [sources, dates]".
The nearest neighbours already carded here are: `cavez2026tellimation` (just-in-time animation of
narrative gaps for children), `pinhanez2017design` (design methods for personified interfaces),
`jiang2026design` (animated data-vis guidelines from perceptual capacity limits), `kurian2025once`
(Disney-inspired scaffolds for child–AI interaction), `zhang2026narrative` (narrative keyframing for
generative writing), `wu2026ainimation` (animated prompt-to-response transitions; four design goals:
locate, estimate changes, verify interpretation, keep engaged), `chevalier2016animations` (roles of
animation). Lachman 1997 (F26) must be read first. The search must cover each leg with exact strings so
that S2 logs date, leg, string and hit count, including zero.

**Queries:**
- `animation principles large language model interface decision making`
- `selecting animation techniques by user decision needs`
- `Disney principles of animation conversational agent interface`
- `animated transitions AI generated response user verification`
- `animation design guidelines human-AI interaction`
- `functional animation taxonomy user interface`
- `character animation mapped to computer interface`

**Legs.** For the legs `search.py` does not run, S2 logs each string, date and hit count by hand.
- *OpenAlex, Crossref, arXiv* (via `search.py` with the Queries above). OpenAlex only after the quota reset (see note at top). arXiv title/abstract strings in addition: `abs:"animation" AND abs:"large language model" AND abs:"decision"`; `abs:"animation principles" AND abs:"interface"`.
- *Consensus* (`mcp__claude_ai_Consensus__search`, page_size 50, no filters): `applying animation principles to large language model or chatbot interfaces to support user decisions`; `animation techniques chosen according to what users need to decide`; `principles of traditional animation applied to human-AI interaction design`. I ran the first today at page_size 10 as a probe (not the logged run): it returned `wu2026ainimation`, `stark2024animation`, a parasociality paper (Maeda & Quan-Haase 2024, not checked against a record here) and the three works below; nothing that selects techniques by decision competencies (my reading of ten abstracts).
- *Scholar Gateway* (`mcp__claude_ai_Scholar_Gateway__semanticSearch`): `animation as a design material for decision support in AI interfaces`; `selecting animation techniques by user competencies`.
- *ACM DL via web search* (WebSearch, `allowed_domains: ["dl.acm.org"]`): `"animation" "large language model" decision interface`; `"principles of animation" "user interface" AI`; `"animated transitions" "decision making"`.
- *Citation chase*: forward citations of Chang & Ungar 1993 [10.1145/168642.168647] and Thomas & Calder 2001 [10.1145/502907.502909] filtered by "language model" or "AI", through OpenCitations (`https://opencitations.net/index/coci/api/v1/citations/<doi>`) and Crossref `is-referenced-by` counts.
- *Thesis leg*: MIT DSpace and ProQuest for `animist interface` and `character animation interface` (Lachman 1997 and any thesis citing it).

**Anchors.** Candidate cards, 0–3.
- So, Cheng & Krishna Murthy 2026, "Beyond anthropomorphism: A spectrum of interface metaphors for LLMs", CHI EA [R: 10.1145/3772363.3798591]. Treats anthropomorphism as a design variable for LLM interfaces (abstract); a neighbour on the character side of m5, not a selection rule (my reading). Not in the registry.
- Ávila-Muñoz, Clemente-Mediavilla & Pérez-Luque 2021, "Communicative functions in human-computer interface design: A taxonomy of functional animation", *Review of Communication Research* [R: 10.12840/issn.2255-4165.030]. Classifies interface animations by function (identifying, structural, guide, feedback, didactic, esthetic, emotive; abstract); the nearest non-AI case of choosing animation by what it does for the user (my reading). Not in the registry.
- Almaral Martínez, Berná-Martínez, Maciá-Pérez & Lorenzo-Fonseca 2023, "Understanding the importance of animation in human-computer interfaces and its relation to user experience", IVSP [R: 10.1145/3591156.3591180]. Its abstract says animation is "incorporated ad-hoc" with no standardised method, a statement of the gap from the UI side. Not in the registry.

**Target.** The logged search plan, run on every leg with dates and counts; 0–3 cards from the three
above (priority Ávila-Muñoz et al. 2021, then So et al. 2026). The novelty sentence waits for Lachman 1997.

**Pointers.** dxda: `cavez2026tellimation`, `pinhanez2017design`, `jiang2026design`, `kurian2025once`, `zhang2026narrative`, `wu2026ainimation`, `chevalier2016animations`, `stark2024animation`, `maeda2025anthropomorphism`, `gonzalez1996does`, `dragicevic2011temporal`.

## Totals

F26: 10 works checked (the nine named plus Silvio's second text), all [R]; Lachman's record is OpenAlex
only (no Crossref). F27: 21 works or legal texts [R], 1 [unconfirmed] (the Shiller paper). F28: 13
[R]. F29: 3 [R] candidates and a six-leg plan. [unconfirmed] today: the Shiller price-discrimination
paper. Database limits today: OpenAlex quota spent (reset about 2026-12-05 00:00 GMT); EUR-Lex texts
located by search, not opened; Bentley holdings not checked for any F26 book.
