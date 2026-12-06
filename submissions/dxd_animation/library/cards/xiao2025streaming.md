---
key: xiao2025streaming
apa: "Xiao, C., & Yang, Z. (2025). Streaming, fast and slow: Cognitive load-aware streaming for efficient LLM serving. In *Proceedings of the 38th Annual ACM Symposium on User Interface Software and Technology* (pp. 1–13). ACM. https://doi.org/10.1145/3746059.3747721"
authors: "Xiao, Chang; Yang, Zixiaofan"
year: 2025
title: "Streaming, Fast and Slow: Cognitive Load-Aware Streaming for Efficient LLM Serving"
venue: "UIST '25: The 38th Annual ACM Symposium on User Interface Software and Technology"
volume: ""
issue: ""
pages: "1–13"
doi: "10.1145/3746059.3747721"
url: "https://arxiv.org/abs/2504.17999"
type: proceedings
facets: [F23]
claims: [r23, c4]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: arXiv preprint v2, not the ACM version of record (page 1 margin stamp 'arXiv:2504.17999v2 [cs.HC] 23 Jul 2025'; 13 pages by form-feed count; printed byline 'Chang Xiao' and 'Brenda Z. Yang'; two-column ACM layout); the APA and metadata are from the Crossref record for the UIST '25 paper (crossref.json); place: ~/iit-playground/dxd_animation_local/pdfs/xiao2025streaming/ (xiao2025streaming.pdf + xiao2025streaming.txt + crossref.json + sha256.txt); date: 2026-12-04; sha256: aa4e954db0bdd2d809dd9a838d892744be833da522a228e50a221f729edaf408 (recomputed with shasum -a 256; matches sha256.txt); card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: verified
verified_against: "arXiv v2 PDF (sha256 aa4e954d…, recomputed, matches sha256.txt) with the held layout layer (sha256 48544298…, recomputed) and a fresh reading-order pdftotext layer split by page; crossref.json (UIST '25 record); ../PAPER_v3.md §3, §6 and README.md claim tags; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: [xiaoyang2025 (spaces)]
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Chang Xiao (Boston University) and his co-author (Columbia University; see Caution on the name) propose that an LLM service should vary the speed at which it streams a reply according to how hard the text is to read, so as to save computing resources. Their starting point is that chat interfaces stream "at a rate determined by computational budget, often neglecting actual human reading speeds" (locus 1), and that streaming "transforms text from a static payload into a dynamic, time-based medium" (locus 3). They do not set out to improve comprehension or decisions. Their stated objective is "aggregated user experience under a given computational budget" (locus 9), and their framing figure labels the user of the adapted stream "(Unaware of Change)" (locus 19; Figure 1, p. 1).

The argument rests on one assumption about readers. Streaming faster than a person reads "does not enhance the experience" because users read at their own pace whatever arrives (locus 5, citing Acklin & Papesh 2017 [1]), so excess speed is wasted (locus 6). The design goal is a stream at least as fast as "a user’s natural reading speed" (locus 7). The share of users whose reading speed is at or below the stream's speed is the "Streaming-Reading Alignment Rate" (SRAR; locus 8).

The paper has three parts.

1. **A statistical model and a pilot (pp. 4–7).** Reading speed in each content group is modelled as log-normal (p. 4). A Prolific pilot (100 recruited, 21 excluded; locus 11) used an adaptive staircase (PEST): participants watched a passage stream and said whether they preferred it faster or slower (locus 10), and the final speed was "recorded as the participant’s comfortable reading speed" (locus 12). Comfortable speed was lower for a college-level economics passage than for a bedtime story, t(78) = 11.81 (locus 13). Taking GPT-4o's API speed as about 45 words per second (p. 7), streaming at each passage's 99th-percentile speed (21.20 and 11.97 WPS; locus 14) would save 63.14% of compute at 99% SRAR (locus 15).
2. **A system (pp. 7–8).** Load is estimated by the Gunning-Fog index or by the LLM itself, which appends a hidden score "without displaying it to the user" (locus 18). Speed is allocated across concurrent requests by a weighted rule (Equation 2), under a linear-allocation assumption the authors adopt "for tractability" (locus 22).
3. **A second crowdsourced study and a simulation (pp. 8–10).** 200 Prolific participants (locus 23) each set comfortable speeds for 6 of 10 GPT-4o passages; a two-choice comprehension question served as a quality check, and all checks had to pass for a data point to count (loci 16, 17). Each passage kept 80–100 valid data points (locus 24). The LLM's load score correlated with median comfortable speed at r = 0.955 and Gunning-Fog at r = 0.828 (locus 25). In simulation at 95% SRAR, adaptive allocation needed 10.33% (Gunning-Fog) and 16.79% (LLM) less compute than uniform streaming (locus 26; Table 1, p. 10). Below about 6 WPS the methods hardly differed (locus 27).

In their limitations the authors say SRAR comes from "statistical modeling and simulations" and that broader measures such as comfort, engagement and workload "could offer richer insights" (locus 20); that their aim is a technical framework, not "a comprehensive study of human reading behavior" (locus 21); and that how different streaming strategies "affect user experience" is future work (locus 28). For code and other intermediate output, users want maximum speed and the method is "less relevant" (locus 29). The conclusion nonetheless says their "crowdsourced user study demonstrates" a rise in the share of aligned users (locus 30); that rise is computed in simulation from the preference data (pp. 9–10), not observed in a stream people read.

## What the paper uses it for

- **r23 (display, order and content are the animation).** Supports a premise, not the thesis. The paper documents, from the operator's side, that the speed at which a reply is drawn is a parameter set by the service: by computational budget now (locus 1), by an estimate of content load in the authors' design (loci 2, 18). Its authors call the streamed reply "a dynamic, time-based medium" (locus 3). That is the claim that display rate is a designed property of the text on screen, which R23 needs. It is evidence of the premise only. The paper measures no effect of pace on understanding, detection or choice; its human data are speed preferences, and the comprehension question is a filter (locus 17), not an outcome.
  - **Where it cuts against R23.** The authors' working assumption is that pace above a reader's speed makes no difference to the reader (loci 5, 6), and their design aim is that users not notice the modulation (locus 19). If that assumption holds, the frame rate of a stream is not an animation the viewer experiences once it exceeds reading speed; it matters only when it falls below it. The paper does not test the assumption; it cites one study for it. R23 needs either evidence that pace above reading speed changes what people see or do, or a narrower statement (my reading).
  - **The triad, in passing.** The paper is a plain case of an operator changing the frames for its own reasons: the stream is slowed to free compute "for other users" (Abstract, p. 1) while the user is "(Unaware of Change)" (locus 19). That matches the paper's account of algorithmacy's third party setting the frames (PAPER_v3 §3.1, §3.4). The authors present the change as benign and as matched to comprehension (locus 2). It is not a study of people; cite it as an existing design that does this, not as evidence of any effect on the person (my reading).
- **c4 (an LLM interface is an animation).** Supports, weakly and descriptively. Streamed output is a time-based display whose rate the system sets segment by segment (loci 3, 18), the condition the paper's §3.1 definition of animation describes. The authors do not use the word animation; the link is mine.
- **Not for p0 or p5.** No measure of detection, choice, ratings, trust or comprehension as an outcome. The t-test and correlations concern preferred speed. Do not cite it as showing that slowing complex text improves understanding: the Figure 1 caption says slowing is "to support user comprehension" (locus 2), but no comprehension outcome is reported.

## Loci

The held `.txt` is a layout-mode layer of a two-column page, and its columns interleave line by line, so most sentences cannot be matched in it. I read the `.txt` in full, then made a reading-order layer from the same PDF (`pdftotext` without `-layout`, sha256 of the PDF as above) in the session scratchpad, outside the repository, and matched quotations against it by a script that collapses whitespace and rejoins line-end hyphenation (2026-12-04): all 31 loci found, with the phrase "Normal User" in locus 19 and the quoted words in the sections above ("for other users", "statistical modeling and simulations", "(𝑁 = 300)"). Run against the held `.txt`, only loci 2, 4, 13, 19 and 31 match, because the rest cross the interleaved columns. Page numbers are PDF pages counted by form feeds; the arXiv copy prints no page numbers. In locus 25 the layer reads "LLMbased"/"LLM-" at a line break, so the quotation starts after that word. Mathematical italic letters (𝑡, 𝑝, 𝑠, 𝛼, 𝑟) are as in the layer.

1. "Generative conversational interfaces powered by large language models (LLMs) typically stream output token-by-token at a rate determined by computational budget, often neglecting actual human reading speeds and the cognitive load associated with the content." Abstract, p. 1.
2. "Complex content is slowed down to support user comprehension and optimize resource usage, while simpler content is streamed more quickly to better align with the user’s natural reading speed." Figure 1 caption, p. 1.
3. "Crucially, this shift transforms text from a static payload into a dynamic, time-based medium." §1, p. 2.
4. "their responses are typically streamed to users at a rate determined by the available computational resources and model complexity." §1, p. 2.
5. "Moreover, streaming content faster than a user’s reading speed does not enhance the experience either [1], since users will naturally read at their own pace regardless of how quickly the text becomes available." §3.1, p. 4.
6. "This means any excess delivery speed is effectively unused and instead leads to inefficient use of system resources." §3.1, p. 4.
7. "Our core assumption is that the streaming speed should be at least equal to a user’s natural reading speed to prevent noticeable delays in content delivery." §3.1, p. 4.
8. "This defines the Streaming-Reading Alignment Rate (SRAR), denoted as 𝛼, which represents the fraction of users whose natural reading speed is less than or equal to the chosen streaming speed 𝑠." §3.1, p. 4.
9. "Our objective is to optimize the aggregated user experience under a given computational budget, rather than tailoring the streaming speed to specific users." §3, p. 4.
10. "Read the text as it streams and try to understand it. When it pauses, tell us how the speed felt to you." §3.2, Study Protocol (participant instruction), p. 6.
11. "In total, 21 out of 100 participants failed at least one of these control checks and were excluded from the analysis" §3.2, p. 6.
12. "The final selected speed was recorded as the participant’s comfortable reading speed for the corresponding passage." §3.2, p. 6.
13. "revealed a statistically significant result: 𝑡 (78) = 11.81, 𝑝 < 0.001." §3.2, Results, p. 7.
14. "The 99th percentile of the log-normal distribution is 21.20 WPS for the simpler passages and 11.97 WPS for the more complex one." §3.2, Results, p. 7.
15. "we can achieve a 63.14% reduction in computing resource usage while maintaining a 99% SRAR." §3.2, Results, p. 7.
16. "asked a two-choice comprehension question, generated by the LLM, to verify whether participants understood the content." §5.1, p. 9.
17. "All control checks needed to be satisfied for a data point to be considered valid." §5.1, p. 9.
18. "During streaming, the system detects the tag symbol and extracts the inferred cognitive load score without displaying it to the user." §4.1, p. 7.
19. "(Unaware of Change)" Figure 1, panel (b), label under "Normal User", p. 1.
20. "However, broader measures of user experience, such as perceived comfort, engagement, subjective workload ratings, and qualitative feedback, could offer richer insights." §6, Diversifying User Experience Metrics, p. 11.
21. "In this paper, our goal is to provide a technical framework for implementing such a system, along with an example approach for evaluating its effectiveness, rather than offering a comprehensive study of human reading behavior." §6, Distribution of Readers, p. 11.
22. "For tractability, we adopt the simplified linear allocation assumption throughout all our analyses and simulations" §4.3, p. 8.
23. "We recruited 200 native English speakers through the Prolific platform." §5.1, p. 9.
24. "we ensured that each passage received between 80 and 100 valid data points representing individual users’ comfortable streaming speeds." §5.1, p. 9.
25. "cognitive load estimation achieved a correlation of ( r = 0.955, p < 0.001 ), whereas the Gunning-Fog Index yielded a correlation of ( r = 0.828, p = 0.003 )." §5.2, p. 9.
26. "at a high SRAR target of 95%, the Gunning-Fog-based method achieves a 10.33% reduction in computing resources relative to the baseline, while the LLM-based adaptive modulation attains an even more substantial reduction of 16.79%." §5.2, p. 9.
27. "We also observe that when the streaming speed is lower than 6 WPS, there is little difference between uniform streaming and adaptive streaming." §5.2, p. 10.
28. "Investigating how different streaming strategies affect user experience represents a compelling direction for future research." §6, Exploring Different Speed Adjusting Mechanism, p. 11.
29. "In these contexts, users prefer the model to stream tokens at the maximum available speed, making cognitive-aware streaming less relevant." §6, Application Scenario, p. 10.
30. "Our crowdsourced user study demonstrates that this method increases the proportion of users whose streaming experience aligns with their content-dependent reading pace." §7, p. 11.
31. "arXiv:2504.17999v2 [cs.HC] 23 Jul 2025" Margin stamp, p. 1.

## Caution

- **Author name.** Crossref gives the second author as "Yang, Zixiaofan" (given name Zixiaofan; ORCID 0000-0003-3224-2154; Columbia University). The arXiv v2 PDF byline reads "Brenda Z. Yang" (p. 1; running head "Chang Xiao and Brenda Z. Yang"), with the address zy2231@columbia.edu. The brief's "Brenda Yang" omits the middle initial the PDF shows. The APA here follows Crossref ("Yang, Z."). The Spaces note writes "Yang, B. Z." Whether the two names are one person is likely (same institution, initials) but [unverified]; the APA question is for the lead.
- **Version read is the preprint.** The ACM version of record (UIST '25; Crossref: pp. 1–13, published online 27 Sep 2025) was not read. Locators are to arXiv v2 pages; the ACM pagination may differ [unverified]. Crossref and the preprint agree on title and on 13 pages.
- **"Reading speed" is a preference.** The paper calls the measured quantity "natural reading speed" (loci 7, 8) and models it as reading time on a fully presented passage (p. 4), but what was recorded is the speed a participant chose as comfortable in a staircase (loci 10, 12). No reading time, eye movement or comprehension score was measured as an outcome. The exclusion rule removed anyone who preferred a faster speed for the harder passage (p. 6), which builds part of the t-test's direction into the sample (my reading).
- **Sample count.** The introduction says "(𝑁 = 300)" (p. 2), the sum of the pilot (100) and the second study (200). After exclusions the pilot had 79 pairs (p. 7); the second study reports per-passage counts (locus 24), not a total.
- **Savings are simulated.** Every compute figure (loci 15, 26; Table 1) comes from simulation under the linear-allocation assumption (locus 22), with GPT-4o's speed taken from a community forum post ([29], p. 12). No deployed system was measured.
- **The key assumption is cited, not tested.** That pace above reading speed does not change the experience rests on one reference, Acklin & Papesh (2017), on speed-reading apps (locus 5; reference [1], p. 11). I did not read that paper.
- **Triage.** `triage/RUN7_A.md` row U4 reads this as "For R23 as a premise only", from the abstract and the Spaces note. The full text agrees, and adds two things: the authors' own assumption (loci 5, 6) cuts against a strong R23, and the design hides the change from the user (locus 19), which bears on the triad. The Spaces note's "full text body §1–§6 (arXiv v2)" is consistent with what I read; its numbers (t(78) = 11.81, 21.20/11.97 WPS, 63.14%, r = 0.955 and 0.828, 10.33% and 16.79%) all match the text.
- **What I read.** The whole arXiv v2 text, pp. 1–13, including the references. Figures 1–6 through the text layer only; I did not view page images. Table 1 values were read from the text layer.

## Verification notes (S6)

No changes.
- Metadata matches crossref.json (title, Xiao, C. and Yang, Zixiaofan with ORCID 0000-0003-3224-2154 and Columbia affiliation, UIST '25 proceedings, pp. 1–13, published 27 Sep 2025, DOI). The PDF is arXiv v2 (margin stamp p. 1), byline "Brenda Z. Yang", zy2231@columbia.edu, as stated. The identity of "Zixiaofan Yang" and "Brenda Z. Yang" stays [unverified].
- All 31 quotations found in a reading-order layer, each on the page given (Figure 1 label "Normal User (Unaware of Change)" on p. 1).
- Numbers checked: 100 recruited, 21 excluded, 79 pairs, t(78) = 11.81; ≈ 45 WPS from a community forum post (ref. [29]); 21.20 / 11.97 WPS; 63.14%; N = 300 (p. 2); 200 participants, 6 passages each, 80–100 valid points; r = 0.955 and 0.828; 10.33% and 16.79% (Table 1, p. 10); < 6 WPS. The exclusion rule (b) is as the card describes (p. 6).
- The r23 support-as-premise, the "cuts against" reading of the authors' assumption, and the c4 link are labelled as the writer's and are fair.

