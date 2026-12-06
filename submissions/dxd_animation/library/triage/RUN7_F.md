# Triage, run 7, part F: F28

> **[Drafted by Claude (Opus 5.5 subagent), 2026-12-04; run `dxda-lib-2026-12e`, stage S3 triage, facet F28 only.]**
> This note ranks candidates for cards. It holds no card prose and no manuscript prose. Every work below came back
> today as a record: a line of `search/F28.jsonl`, an `[R: id]` anchor in `FACETS_7_B.md`, F28, a Consensus row in
> `SEARCH_LOG.md` ("Run 7, Consensus legs F27–F29", F28 row), or a lookup I ran today (Crossref, OpenAlex single-work
> records, Unpaywall, the arXiv API, the W3C TR page, two Consensus searches). I list nothing from memory. Works that
> Consensus surfaced are listed only after their DOI or arXiv id came back from Crossref or arXiv today. "Abstract"
> means I read the abstract in the named record and nothing else; where no record carries an abstract I say "record
> only". Words in quotation marks are the record's, and the record is named beside them. Every for/against reading is
> mine, from an abstract, and stays **unconfirmed** until the text is read. I downloaded no PDF and opened no full
> text. I read held cards in `cards/` (named below) for the pointer descriptions. I checked each proposed key and each
> DOI or arXiv id against `~/iit-playground/dxd_animation_local/registry.tsv` and against `cards/`; no proposed key or
> DOI is in either. A work held at full_text depth in any lab library is a pointer.

Run `dxda-lib-2026-12e` · date 2026-12-04 · stage S3 triage · drafted by Claude.

**Counts.** `search/F28.jsonl` holds 195 lines (Crossref 120, arXiv 55, Semantic Scholar 20; no OpenAlex lines) from
the six **Queries:** bullets in `FACETS_7_B.md`, F28. Two lines carry an `in_registry` key (`kellij2025judging`,
`zhang2026ai`, both dxda, full_text). By title, about 30 of the 195 are on topic. The rest are noise: EUbOPEN cell
screens and film-studies chapters for the ARIA query, Jordan algebras and singing synthesis for the voice-shopping
query, and 1917–2010 buyer–seller relationship books for the agent query. The agent-to-agent query found no human
study, and the culture query found mostly single-country anthropomorphism studies. Lookups today: 27 Crossref DOI
records, 27 OpenAlex single-work records (22 with an abstract), 27 Unpaywall records, 1 arXiv id batch (3 ids), the W3C
WAI-ARIA 1.2 page, 2 Consensus searches (15 hits each). The ranked table has **2** rows (2 cards). The reserve table
has 10 rows. The pointer list names 29 full-text registry keys. The tally in `DECISIONS.md` (F27 entry) leaves F28–F29 at most
5 slots; I propose **2**.

**Failures.**

- OpenAlex returned HTTP 429 on all six F28 queries in S2, and Semantic Scholar on five of six (`SEARCH_LOG.md`, "F28 —
  API searches, 2026-12-04"). I ran no OpenAlex search. Its single-work endpoint answered 200 today.
- No record carries an abstract for Halbauer et al. (2022) at Crossref or OpenAlex. The abstract quoted in row 2 is the
  one Consensus returned today (its Semantic Scholar source). No record carries an abstract for Choi & Fischer (2026)
  at Crossref or OpenAlex. The abstract quoted in row 1 is the one Consensus returned today.
- Brown, Jay & Harper: Crossref issues 10.1016/j.ijhcs.2011.11.001 in 2012 (vol. 70, issue 3); Consensus dates it
  2011-11-21. The year is unsettled until the text is read [unverified which year a card would use].
- Rhee & Choi (2020), Brown et al. (2012) and Halbauer et al. (2022) are closed (Unpaywall). Every ACM live-region
  paper by Thiessen is closed.
- I did not run `tools/fetch.py --records-only`: it writes into `pdfs/` and `FETCH_LOG.tsv`, and the brief allows this
  note only. Today's records sit in the session scratchpad
  (`/private/tmp/claude-501/s/308960743813/scratchpad/f28/` and `.../f28b/`), not in the library.
- My first arXiv API call (http) returned an empty body; the https retry succeeded.
- I read no full text.

## F28 Scope (c2, c4, r23)

**What the papers claim, and where.** Three scope claims bear on F28.
1. **Visual display.** R23's definition sits in PAPER_v3 §1 ("Animation means pixelated images telling a story. The way
   the user … engages is through an image, even when it's an image of text") and COURSE_v3 Introduction, line 43. The
   Abstract restates it as "on a screen, text is an image of text, and how it is displayed, in what order and with what
   content is animation" (PAPER_v3, Abstract). The perception move keeps "earlier determinations … on screen"
   (COURSE_v3, Analysis and Synthesis, line 95). Neither paper says what happens when the stream is spoken or read
   aloud by a screen reader. The one non-visual source either paper cites is Riggs & Sarter (2016) on tactile change
   detection (PAPER_v3 §5.2, P4 support; COURSE_v3 line 95).
2. **One human user.** Both papers set "the user is a human being" and "bracket" "machine-to-machine agent experience"
   (PAPER_v3 §1, third baseline condition; COURSE_v3 line 37). PAPER_v3 §7.5 repeats that "The paper brackets agent
   experience". PAPER_v3 §2 cites Pattabhiramaiah et al. (2026) for "a triadic exchange structure" (p. 1), and that
   structure, by its own card, has an agent on each side (`pattabhiramaiah2026agentic`, "What it argues", ¶1).
3. **One culture.** Neither paper claims a culture or a sample. Both cite Silvio (2019), whose title places the theory
   "from Taiwan" (references list). No limits paragraph mentions culture or sample origin (PAPER_v3 §7.5; COURSE_v3
   Implications, "The model has limits").

**What changed today.** The voice and screen-reader boundary has direct evidence. The agent-to-agent boundary is
already covered by held full texts. On voice: one LLM-specific study of visually impaired ChatGPT users reports that
"system output, screen-reader speech, and talk compete for the auditory channel" (Choi & Fischer, 2026, abstract via
Consensus). One voice-shopping series reports that presentation order shapes choice when there is no display, and that
the choice distribution "differs markedly" from simultaneous visual presentation (Halbauer et al., 2022, abstract via
Consensus). On the reading I take from the abstracts, order and content carry over to sound, but the display term and
"keep earlier ones on screen" do not (my reading, unconfirmed). The W3C mechanism through which a screen reader hears a
stream reorders it: "Politeness levels are essentially an ordering mechanism for updates" (WAI-ARIA 1.2, §6.7,
`aria-live` property definition, read today). On agents: `zhu2025automated` (dxda, full_text) simulates "fully
autonomous, end-to-end transactions between AI agents" (card locus 4, §1, p. 1) in which "No person takes part" (card,
"What it argues"). With both sides delegated there is no viewer, which is the case the papers bracket. It needs a
pointer, not a card. On culture: `schimmelpfennig2025humanlike` (dxda, full_text) finds that more human-likeness "did
not universally increase trust or engagement" across countries (card locus 1, Abstract, p. 1). Folk et al. (2025)
report East Asian versus US differences in attitudes to chatbots "mediated by differences in anthropomorphism" (Crossref
abstract). The culture boundary has one held full text and one strong new record.

### Ranked: new cards

| rank | proposed key | full citation, as the record gives it | DOI / id | boundary; claim | what the record says | does for / against (unconfirmed) | OA status and copy route | rec |
|---|---|---|---|---|---|---|---|---|
| 1 | `choi2026im` | Choi, S., & Fischer, J. E. (2026). "I'm blind, ChatGPT": Interactional breakdown and repair in LLM-based conversational AI for visually impaired users. In *Proceedings of the 8th ACM Conference on Conversational User Interfaces* (pp. 1–14). ACM. | 10.1145/3816046.3816209 [R: Crossref] | (1) voice and screen readers; **R23**, c4; §7.5 | Abstract (Consensus record; Crossref and OpenAlex W7169843551 carry none): "a survey (n=50) with semi-structured interviews and demonstrations (n=13)", "analysed using conversation analysis"; interaction "becomes fragile when system output, screen-reader speech, and talk compete for the auditory channel"; "voice mode's always-available 'incipient' state blurs turn boundaries"; "system silence, delays, and generic responses precede trouble"; "difficulties from reliance on audio only". | **Narrows R23** (my reading): for these users the stream arrives as speech, not as images of text, and its boundaries and timing still decide what can be followed. The boundary-and-timing half of the model survives; the "image" premise does not. It is a qualitative study, not a test of a proposition. Using an LLM in voice mode and through a screen reader, it covers both halves of the facet's first boundary. [unconfirmed] | Hybrid OA, CC BY (Unpaywall: ACM). | card |
| 2 | `halbauer2022brand` | Halbauer, I., Jacob, S., & Klarmann, M. (2022). Brand presentation order in voice shopping: Understanding the effects of sequential product presentation. *Journal of Retailing, 98*(4), 759–778. | 10.1016/j.jretai.2022.06.002 [R: Crossref] | (1) voice; **R23**, **P0** (order) | Abstract (Consensus record; Crossref and OpenAlex W4284961836 carry none): "Voice shopping product presentation is inherently sequential due to the audio delivery of information"; it tests "product presentation format (simultaneous vs. sequential, audio vs. visual)"; "six experiments with more than 1,000 participants"; "If high-equity brands are presented first, the choice distribution in voice shopping is unimodal"; choice "differs markedly from choice distribution when products are presented simultaneously and visually". | **For order, against display as the carrier** (my reading): order changes choice with no screen at all, so one of R23's three terms holds in sound. The audio-versus-visual contrast shows that the modality changes the effect, so the display term is not modality-free. It is the nearest voice analogue of P0, and it has an interested party (the retailer sets the order). [unconfirmed] | Closed (Unpaywall). Elsevier through the Bentley proxy (Roger's browser). | card |

Key notes: keys take the literal first word of the title, the library's pattern. For row 1 that is "I'M", lowercased and
stripped of its apostrophe: `choi2026im`. The Crossref title prints "I'M BLIND, ChatGPT" in capitals; the citation above
uses sentence case [unverified against the PDF's own casing].

**Why these two and not Adnin & Das (2024).** FACETS_7_B ranked Adnin & Das first. Its abstract (OpenAlex W4403576852)
covers "accessibility issues, inaccuracies, hallucinations" and blind users' "(often flawed) mental models". Choi &
Fischer's abstract names the auditory channel, turn boundaries and timing, which are the terms R23 and the staging move
depend on. Adnin & Das goes to reserve R1.

### Reserve (ranked; card only if F29 leaves slots)

| rank | proposed key | citation, as the record gives it | DOI / id | boundary | what the record says | for / against (unconfirmed) | OA | rec |
|---|---|---|---|---|---|---|---|---|
| R1 | `adnin2024i` | Adnin, R., & Das, M. (2024). "I look at it as the king of knowledge": How blind people use and understand generative AI tools. In *ASSETS '24* (pp. 1–14). ACM. | 10.1145/3663548.3675631 [R] | (1) | Abstract (OpenAlex): "interviews with 19 blind individuals"; they "navigate accessibility issues, inaccuracies, hallucinations" and "develop interesting (but often flawed) mental models". | Background for (1) and for idempotent interpretation without a screen (my reading). Not about timing. | Hybrid OA, CC BY | card if room |
| R2 | `folk2025cultural` | Folk, D., Wu, C., & Heine, S. (2025). Cultural variation in attitudes toward social chatbots. *Journal of Cross-Cultural Psychology, 56*(3), 219–239. | 10.1177/00220221251317950 [R] | (3) culture; c4 | Crossref abstract: "Total N = 1,659"; Study 2 "preregistered; N = 984"; Chinese and Japanese adults in East Asia against US adults; differences "explained by East Asian participants increased propensity to anthropomorphize technology". | **Narrows c4's reach** (my reading): how readily people take a chatbot as a character varies with culture, so an animation account built on a Taiwanese theory and tested on one sample should say so. It concerns attitudes, not decisions. | Hybrid OA, CC BY-NC | card if room; best for (3) |
| R3 | `w3c2023accessible` | W3C. (2023). *Accessible Rich Internet Applications (WAI-ARIA) 1.2* (W3C Recommendation, 6 June 2023). | w3.org/TR/wai-aria-1.2 [R: title and "W3C Recommendation 06 June 2023" read today] | (1) mechanism | §6.7, `aria-live`: polite updates are announced but "generally do not interrupt the current task"; assertive updates "could potentially clear the speech queue of previous updates"; "Politeness levels are essentially an ordering mechanism for updates". | **Mechanism for (1)** (my reading): when a stream reaches a screen-reader user, the assistive technology, not the operator, sets the order and the interruption. That adds a fourth hand to the frames in §3.1. A specification, not evidence about people. | Open (W3C) | cite from the page; card only if a sentence quotes it |
| R4 | `sollfrank2026brand` | Sollfrank, L., Feldner, S., & Kim, J. (2026). Brand and product presentation in voice shopping: Investigating the effects of message-design adaptations. *Journal of Interactive Marketing, 61*(4), 401–412. | 10.1177/10949968251410949 [R] | (1) | Crossref abstract: "with the absence of visual stimuli, consumers face difficulties in processing brand and product information"; "high-imagery descriptions increase brand stimulation", which "improves brand attitude, purchase intention, and actual product purchase". | **For content in sound** (my reading): what is said, with no display, changes purchase. It is an OA alternative to row 2 if Bentley fails, but it tests content, not order. | Hybrid OA, CC BY | reserve; swap for row 2 if Elsevier unreachable |
| R5 | `mari2026ai` | Mari, A., Mandelli, A., & Algesheimer, R. (2026). AI-assisted shopping on voice assistants: The efficiency–autonomy consumer decision trade-off. *Journal of Interactive Marketing, 61*(3), 327–344. | 10.1177/10949968251400616 [R] | (1); P3 | Crossref abstract: "n = 484", "custom Alexa shopping app"; "evaluating fewer alternatives … is associated with higher decision satisfaction and a greater intention to cede decision autonomy to the VA". | **Cuts against the action move in voice** (my reading): in voice, people liked seeing fewer options and handing over the choice. | Green (figshare, CC BY) | reserve |
| R6 | `brown2012tailored` | Brown, A., Jay, C., & Harper, S. (2012). Tailored presentation of dynamic web content for audio browsers. *International Journal of Human-Computer Studies, 70*(3), 179–196. | 10.1016/j.ijhcs.2011.11.001 [R; year see Failures] | (1) | Abstract (Consensus record; OpenAlex none): "how should users be notified of page changes?"; "rules for presenting such updates, derived from studies of how sighted users interact with them"; blind users "found updates easier to deal with" than under current screen readers. | **For the perception move in sound** (my reading): change notification can be designed for listeners, and the rules came from sighted viewing. | Closed | reserve |
| R7 | `kanchi2026coral` | Kanchi, R., So, J., & Gajos, K. Z. (2026). Coral: Contextual gists for blind and low vision screen reader users' understanding of dynamic user interfaces. arXiv:2609.22799. | arXiv:2609.22799 [R] | (1) | arXiv abstract: "interviewed eleven BLV screen reader users"; gists that "notify users of interface states and changes relevant to their likely goals"; "comparative evaluation with eight". | A goal-relative change notice for listeners, the nearest non-visual case of staging (my reading). Preprint, n = 8. | arXiv | reserve |
| R8 | `xia2024measuring` | Xia, T., He, Z., Ren, T., Miao, Y., Zhang, Z., Yang, Y., & Wang, R. (2024). Measuring bargaining abilities of LLMs: A benchmark and a buyer-enhancement method. In *Findings of ACL 2024* (pp. 3579–3602). | 10.18653/v1/2024.findings-acl.213 [R] | (2) agents | OpenAlex abstract: "playing a Buyer is much harder than a Seller"; an "OG-Narrator" "improves the buyer's deal rates from 26.67% to 88.88%". | Agent-to-agent; the buyer's agent is the weaker side (my reading). Adds nothing that `zhu2025automated` lacks for the scope sentence. | Hybrid OA, CC BY | reserve |
| R9 | `liu2024understanding` | Liu, Z., Li, H., Chen, A., Zhang, R., & Lee, Y.-C. (2024). Understanding public perceptions of AI conversational agents: A cross-cultural analysis. In *CHI '24* (pp. 1–17). ACM. | 10.1145/3613904.3642840 [R] | (3) | OpenAlex abstract: "about one million social media discussions"; US and China; Chinese participants "perceived voice-based and physically embodied CAs as warmer and more competent". | Joins culture and voice (my reading). Social-media text, not an experiment. | Hybrid OA, CC BY | reserve |
| R10 | `xu2026identity` | Xu, Y., Dai, H., & Yan, W. (2026). Identity disclosure and anthropomorphism in voice chatbot design: A field experiment. *Management Science, 72*(1), 223–241. | 10.1287/mnsc.2022.03833 [R] | (1); P5, perception move | Crossref abstract: "11,000 truck drivers"; disclosing the chatbot's identity gave "around 11% reduction in the response probability"; "interjections and filler words" raised acceptance; drivers "more likely to disclose information" to humanized chatbots. | **Against P5a in voice, and bears on P3b** (my reading): manner in a voice agent moved behaviour, not only ratings, and raised disclosure of private information. | Green (UNC repository) | reserve; the review should see it |

**Further records, not ranked.** Voice: Flavián, Akdim & Casaló (2022), *Psychology & Marketing 40*(2), 10.1002/mar.21765
(CC BY-NC-ND): "voice-based recommendations are more effective than online consumer reviews in altering consumer
behaviors" (Crossref abstract). Rzepka, Berger & Hess (2021), *ISF 24*(3), 10.1007/s10796-021-10226-5 (CC BY): N = 116,
speech had "lower cognitive effort" than text chat, depending on "the task's goal-directedness" (Crossref abstract).
Rohden, Espartel & Lopes (2025), *IJCS 49*(6), 10.1111/ijcs.70128 (CC BY-NC): n = 614; human salespeople's
recommendations "more strongly influence" intention than a voice assistant's (Crossref abstract). Rhee & Choi (2020),
*CHB 109*, 106359, 10.1016/j.chb.2020.106359, record only (closed). Screen readers and generative AI: Perera et al.
(2025), CHI, 10.1145/3706598.3713634 (CC BY-NC-SA; survey of 99 SR users); Leporini, Buzzi & Della Penna (2025),
PETRA, 10.1145/3733155.3737910 (expert inspection of four AI tools; difficulties in "clarity of feedback"); Chang et
al. (2025), ASSETS, 10.1145/3663547.3746319 (CC BY; n = 8 with ChatGPT voice and video; "perceived as human-like due to
high-quality voice interactions"); Phutane et al. (2023), ASSETS, 10.1145/3597638.3608404 (bronze; audio fictions of
screen-reader assistants with roles). Live regions: Thiessen & Chen (2007), 10.1145/1243441.1243448; Thiessen & Hockema
(2010), 10.1145/1805986.1806030; Thiessen (2011), 10.1145/1969289.1969324; Thiessen & Chen (2009), 10.1080/15367960802301077;
Melnyk (2014), 10.1145/2661334.2661415 (18 blind users; "Screen readers generally do not recognize widgets that
dynamically appear", OpenAlex abstract). All closed; the W3C page (R3) carries the mechanism. Agents: Bianchi et al.
(2024), arXiv:2402.05863 [R: arXiv], "how well LLMs can negotiate with each other" (arXiv abstract); Liang & Xu (2026),
SSRN 10.2139/ssrn.7199381 [R], "9,840 LLM-to-LLM negotiations" (Crossref abstract), green copy at arXiv:2608.07538 per
Unpaywall [unverified: arXiv record not fetched]; Lei (2026), arXiv:2605.22855 [R], PrefBench. Culture: Shin, Al-Imamy &
Hwang (2022), *CCSM 29*(3), 10.1108/ccsm-06-2020-0125 (closed): "US users appear more likely to anthropomorphize …
than Japanese users" (Crossref abstract), which runs the other way from Folk et al. (R2) on direction [unverified as a
contradiction: different measures and samples]. Gupta & Chauhan (2026), *BIT*, 10.1080/0144929x.2026.2682279 (closed):
a meta-analysis of 40 publications; "anthropomorphism has a greater influence on trust in Eastern cultures" (OpenAlex
abstract).

### Pointers (held at full_text; neither paper cites them unless marked)

Voice and the animation frame (boundary 1): `jones2026animating` (dxda) applies Silvio's animation to *voice* user
interfaces. They are "technologies of 'animation,' which make machines seem human … by sounding like particular kinds
of people" (card locus 9, Conclusion, p. 52). This cuts against tying animation to "pixelated images" (my reading,
from the card): the papers' own source line (Silvio → Stark) already reaches sound. Also `roethlingshoefer2026whats`
(dxda; voice output and confirmation bias, n = 81, card "What it argues"), `parmar2022designing` (dxda; animation and
voice rendering in persuasive agents, title per registry), `laubrock2015eyevoice` (dxdfound; reading aloud, title per
registry). `riggs2016development` (dxda) is already cited.

Agent-to-agent (boundary 2): `zhu2025automated` (dxda; both sides delegate, no person; agents "reveal their budget
easily", card locus 11, §4.1, p. 7), `pattabhiramaiah2026agentic` (dxda; cited; B2A2C with an agent on each side),
`liu2026sovereignnegotiation` (dxdfound), `alavi2026when` (monograph and dxdfound), `hua2026passive` (dxdfound),
`allouah2026what` (dxdfound full_text; monograph partial), `terrucha2025humans` (dxdfound), `hamman2010self` (dxda),
`wheeler2026what` (dxda), `balaskas2026when` (dxda). `zhu2026choose` (dxdfound) is partial, not full text, and stays
as RUN7_E left it.

Culture and anthropomorphism (boundary 3): `schimmelpfennig2025humanlike` (dxda; ten countries; country results
"diverge", exploratory, card "What it argues", ¶4), `maeda2025anthropomorphism` (dxda; cited), `stark2024animation`
(dxda; cited), `kramer2025my` (dxda; cited), `cohn2024believing`, `abercrombie2023mirages`, `mao2026how`, `zhang2026ai`,
`kellij2025judging`, `yan2026anthropomorphic`, `ma2025effect`, `olszewski2024designing`, `kulms2019more` (all dxda),
`howdle2026anthropomorphising` (ptanim). Held below full text and not ranked: `silvio2019puppets` (dxda, ptanim,
metadata; upgrade owed under F26 U1), `epley2007seeing` (dxda abstract; dxdanimator partial).

**What the search says.** All three boundaries now have a source. Voice and screen readers have the most direct new
evidence. On the abstracts, order and content carry into sound and still change choices. The "image" and "on screen"
terms do not carry. The mechanism that brings a stream to a screen-reader user reorders and interrupts it on its own
terms. The agent-to-agent case is already held in full: when both sides delegate, no human views the stream, and the
held simulations show the buyer's agent leaking the budget. That is the bracketed case, and it has consequences for
P3b (see RUN7_E). Culture has one held ten-country experiment and one strong new two-study paper. Both show that
human-likeness is read differently across countries. Every judgement here rests on abstracts or held cards.

## Open items for the lead

1. **R23 and sound.** Rows 1–2 and `jones2026animating` bear on whether "pixelated images" is the right genus. This is
   for Roger: R23 is his ruling, and the papers carry his sentence verbatim (Note 5 already flags "pixelated"). Either
   §7.5 gains a scope limit, or the definition covers sound. I have not edited either paper.
2. **"Bracket" and P3b.** The bracketed case (both sides delegate) is where the held evidence against P3b sits
   (`zhu2025automated` locus 11; `alavi2026when`; `liu2026sovereignnegotiation`). If the papers bracket agent-to-agent
   exchange, they should say that P3b's fail condition has been observed there. The wording is Roger's.
3. **Culture limit.** No limits paragraph names sample or culture. R2 (Folk et al.) plus `schimmelpfennig2025humanlike`
   would support one sentence. Its wording is a `[NEEDS]` for Roger.
4. **Row 2 access.** Halbauer et al. is closed. Bentley needs Roger's browser. If unreachable, R4 (Sollfrank et al.,
   CC BY) is the OA swap, but it tests content, not order.
5. **Slot count.** F27's tally leaves 5 for F28–F29, and F29's anchors propose 0–3, so 2 here fits. R1 or R2 can take
   a slot only if F29 uses fewer than 3.
6. **Consensus provenance.** Two Consensus searches today ("screen reader users' experience of streaming or
   dynamically updating chatbot responses, live region announcements"; "order effects and serial position of options
   presented sequentially by voice assistant on consumer choice"), 15 hits each. Rows 1, 2 and R6, and Hur et al. 2026,
   came from them. `hur2026converting` is already approved under F23 (RUN7_A rank 12), so it is not proposed here.
   The lead may want both searches logged in `SEARCH_LOG.md`; I wrote nothing there.
7. **OpenAlex and Semantic Scholar rerun.** The rerun queued for 00:15 GMT 5 Dec should cover F28's six queries. Its
   hits are screened as a supplement.
8. **Git.** Nothing committed. D2 (commit locally per stage, never push) is the lead's to apply.
9. **Not done.** No full text read; no card written; Bentley holdings not checked; `fetch.py` not run; Liang & Xu's
   arXiv copy not fetched; Halbauer's abstract not seen in a publisher record.
