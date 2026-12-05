---
key: chen2026worth
apa: "Chen, Z., Zhu, D., & Zheng, L. N. (2026). *Worth the wait? How response time and streaming shape judgments of generative AI answers and chatbot engagement* (arXiv:2611.33050v1). arXiv. https://doi.org/10.48550/arxiv.2611.33050"
authors: "Chen, Zihan; Zhu, Di; Zheng, Lei Nico"
year: 2026
title: "Worth the Wait? How Response Time and Streaming Shape Judgments of Generative AI Answers and Chatbot Engagement"
venue: "arXiv"
volume: ""
issue: ""
pages: ""
doi: "10.48550/arxiv.2611.33050"
url: "https://arxiv.org/abs/2611.33050"
type: preprint
facets: [F23]
claims: [q0]
role: support
load: load-bearing
read_depth: full_text
object_read: "version: arXiv v1 PDF (25 pp.; p. 1 carries the stamp 'arXiv:2611.33050v1 [cs.CL] 24 Nov 2026'); main text pp. 1-19, references pp. 19-21, appendices A-D with Tables 11-16 pp. 22-25; place: ~/iit-playground/dxd_animation_local/pdfs/chen2026worth/ (PDF + .txt + csl.json; I added reading-order and layout layers chen2026worth.ro.txt and chen2026worth.layout.txt in the same folder); date: 2026-12-05; sha256: 4e6eed12245a3848ff7c8c1c5b8e80e4f25e1e64c37e0f2ba351720d1b0529a1 (recomputed with shasum -a 256; matches sha256.txt)"
verified: corrected
verified_against: "arXiv:2611.33050v1 PDF, 25 pp., ~/iit-playground/dxd_animation_local/pdfs/chen2026worth/chen2026worth.pdf, sha256 4e6eed12245a3848ff7c8c1c5b8e80e4f25e1e64c37e0f2ba351720d1b0529a1; csl.json; fresh pdftotext -raw and -layout layers; pp. 7, 9, 15 rendered and viewed; 2026-12-05"
prior_cards: []
status: candidate
added: 2026-12-05
run: dxda-lib-2026-12g
---

## What it argues

Zihan Chen, Di Zhu (Stevens Institute of Technology) and Lei Nico Zheng (University of Massachusetts Boston) ask
two questions about generative-AI chatbots: does the delivery of the same answer change the blind votes that rank
models, and does the time an answer takes change whether users keep asking (§1, p. 2). They set three accounts
against each other (§2, Table 1, p. 5). If votes judge only the text, delivery should not matter; if speed signals
fluency, as compar:IA's own designers expected, an answer shown at once should do at least as well (H1b); if
"progressive display" (text unfolding as it is written) is credited, through inferred effort or easier reading, an
answer shown at once should do worse (H1a). For time, they set deliberation (H2a, slower wins) against cost (H2b,
slower loses), and predict that a longer wait lowers continuation (H3). They state that their data "test whether
progressive display is credited, not which route carries the credit" (§2.3, p. 5). No preregistration, ethics
statement, data or code availability statement, or funding note appears in the PDF.

**Study 1, the replay lottery (compar:IA, 16 Mar to 18 May 2026).** compar:IA is the French Ministry of Culture's
public arena: a visitor puts one prompt to two anonymous models side by side, may react to each answer
(thumbs, optional qualifiers) and, if no message reaction was given, cast a final vote or declare a tie; identities are
revealed afterwards (§3.1, p. 6).
- *Source of variation and assignment.* From March 2026 the platform kept a cache of first answers keyed by model
  and opening prompt (up to five answers, expiring 48 hours after last use). For each answer "the platform drew a
  random number" (p. 2); with a fixed probability it looked up the key and, if found, replayed one stored answer
  chosen at random, otherwise it generated afresh (§4.1, p. 7; Table 15, p. 24). The code meant replays to mimic
  streaming, but a server fault cut the pauses short (locus 3; Appendix B, pp. 23–24), so the median replay took
  0.3 s against 4.3 s for fresh answers to the same prompts (locus 2). The authors read the code and commit
  history, not deployment logs; merge dates are "inferred deployment dates" (Appendix B, p. 23). The probability
  apparently shifted (replay share 42% to 5 April, 74% after, "consistent with" about 0.4 then 0.75, pp. 7, 23), so every comparison holds the week fixed (p. 7).
- *Why as good as random.* Three checks (locus 4, §4.2, p. 8): 93% of replays reproduce an earlier fresh answer word
  for word; replayed and fresh answers differ little in length (1.3% longer in characters, SE 0.7; 2.8% in tokens,
  1.0; 4.7% more reasoning text, 1.7); and within model–prompt cells pre-determined characteristics are balanced
  (Table 2, p. 8). Within week only, some differ (visitor chose the models +0.055, model size −0.147), which is why the
  main specification compares answers to the same prompt. Eligibility is reconstructed from the public release; 6%
  of replays (509 of 8,604) fall where no earlier fresh answer is visible and are dropped (pp. 8, 24).
- *Samples.* 11,699 eligible first answers in 2,460 model–prompt cells (1,077 prompts, 2,026 identified visitors),
  65% replayed; only 474 cells contain both forms, holding 9,339 answers (Appendix C, p. 24). Prompts are
  concentrated: the top prompt is 19% of eligible answers, the top ten 62% (p. 8). Main vote sample: 1,005 decisive
  votes, 862 visitor clusters; 474 of them between a replay and a fresh answer; 363 votes (300 clusters) where both
  sides were eligible (Table 3, p. 9). Tie-inclusive score: 2,180 voted answers; Lee bounds on 2,097 conversations
  with one eligible answer (Table 4, p. 11). Continuation and engagement: 6,898 conversations; tie row 1,574 votes
  (Table 11, p. 22).
- *Outcome and effects (point estimate, SE; 95% intervals are my arithmetic, ±1.96 SE, unless the authors give one).*
  Decisive vote: replay −25.8 points (4.4) [−34.4, −17.2], the main specification with prompt fixed effects; −26.2,
  −23.7 and −25.7 in other columns; −30.3 (5.6) when both sides were eligible (Table 3, p. 9). The replay won 22% of
  the 474 replay-versus-fresh votes (p. 9). Same stored text (265 texts, 310 fresh and 334 replayed appearances,
  445 visitors, 118 prompts): 57% versus 29%, difference −27.3 (3.7) [−34.6, −20.0]; text fixed effects −29.8 (2.8)
  (locus 5; Table 4c, p. 11). This comparison is not randomised (locus 6). Without conditioning on a vote: wins
  −1.5 (0.4) from 11.2%, losses +2.3 (0.4) from 11.0%, net preference −3.8 (0.6); 62.5% of conversations
  with neither answer replayed had no final vote (Table 4a, p. 11). Tie-inclusive score −15.9 (2.3). Lee bounds: [−39.6, −28.9], 95% interval
  [−52.4, −20.3] (Table 4b, p. 11). Qualifiers on the vote: complete −21.0 (5.2), superficial +12.7 (4.0), incorrect
  +8.0 (2.9); useful −6.3 (4.8), clear formatting −7.2 (4.0), instructions not followed +5.5 (3.1), creative +1.9
  (2.0) (Table 5, p. 12). Thumbs: up −1.36 (0.28) from 2.17%, down +1.14 (0.23) from 1.32% (Table 5).
  Continuation: a replay changed the chance of a second question by +0.8 (0.6), "95% interval −0.3 to +1.9", from
  8.8% (p. 11; Table 11, p. 22).
- *Robustness.* Table 6 (p. 12): without the top prompt −24.3 (5.0); without time-sensitive prompts −24.7 (5.8);
  prompts asked by three or more visitors −24.3 (4.5); without the cookie-less identifier −26.0 (4.8); word-for-word
  replays −27.9 (4.5); 24-hour eligibility −24.0 (4.6); store demonstrably in use −25.4 (10.1), n = 202; both periods
  −24.1 and −27.1. By length: short −19.1 (10.0), medium −33.8 (13.5), long −48.1 (6.4); reasoning model in pair
  −19.4 (11.5), none −28.8 (5.3). Two-way clustering by visitor and prompt changes the SEs little (Table 3).

**Study 2, congestion on compar:IA (Feb 2025 to May 2026).** 324,029 conversations with both first answers fresh
and timed, 134,071 visitors, 110 models; median answer 20 s (IQR 9.4 to 39 s) (pp. 11–12).
- *Source of variation.* "Slowness" is log generation time net of answer and reasoning length, per model and
  month (SD 0.65). The instrument is the same model's mean slowness for other visitors that day (leave-one-out),
  with calendar-day fixed effects; its SD after fixed effects is 0.10 log units (p. 13). The server fault that let one
  slow provider hold up every request is the authors' reason congestion is outside the visitor's control (§3.1, p. 6;
  quoted developer note).
- *As good as random.* Two stated assumptions: congestion is unrelated to who visited and what they asked, and it
  acts only through time (p. 13). First stage 0.94, F = 1,066. Balance: prompts, experience, topic, mode unchanged,
  but congested days carried less reasoning text (−0.091, 0.028; Table 12, p. 22).
- *Vote (80,205 decisive votes).* OLS +0.2 (0.4), IV −2.9 (2.5) per log unit; for a doubling of the wait the IV
  interval is −5.4 to +1.4 (locus 9; Table 7, p. 14). With an unordered model pair the estimates turn negative
  (OLS −1.0, 0.4; IV −6.6, 3.2), which the authors trace to which model sat on the left (p. 13). Answer-level thumbs
  (659,969 answers): a slower answer drew slightly more thumbs-down (+0.26, 0.05) (p. 13; Table 7, p. 14, prints
  OLS +0.20 (0.04), IV +0.61 (0.21) for this row). Topic estimates range
  −8.7 to +4.3 and are exploratory (Table 14, p. 23); in the same table, a slower answer was slightly more often
  tagged complete (+1.0, 0.4).
- *Continuation.* A second question: OLS −1.8 (0.2) per log unit from 23.1%, IV −2.0 (1.0); within visitor −1.5 (0.2)
  and −2.4 (1.1) (280,993 conversations) (Table 8, p. 15). My arithmetic puts the IV interval at about [−4.0, −0.04].
  Clustering by visitor and week gives IV SE 1.1 (p. 14). Over the instrument's actual range, one SD of congestion
  lengthens answers by about 10% and moves follow-up by −0.19 points (locus 10). The loss sits in the slowest fifth:
  slope +0.2 (0.3) below the 80th percentile, −5.1 (0.4) above (p. 14; Table 13, p. 23). Later turns (140,671): OLS
  −3.7 (0.3), IV −1.6 (1.5). No change in casting a final vote (IV 0.0, 0.8) or returning within seven days (IV −0.6,
  0.5; 319,912 conversations) (Table 8, p. 15).

**Study 3, congestion in WildChat (Apr 2023 to Jul 2025).** 4,378,514 replies, 2,694,924 conversations, 1,829,326
hashed IPs, OpenAI models from GPT-3.5 to o1; median reply 6 s; latency to the second, server-side (§6.1, p. 15;
Table 16, p. 25). WildChat has no ratings, so the outcome is only whether the user sent another message (39.2%).
- *Source of variation.* The same model's mean slowness for other users in the same clock hour, with a fixed
  effect for each of 19,077 clock hours; 59% of replies fall in hours with more than one model. Without clock-hour
  effects, congested hours carried shorter messages and fewer US users; with them, the length differences vanish and
  the US share shrinks from −0.051 to −0.023 (0.010) but remains (p. 16; Table 12, p. 22).
- *Effects (Table 9, p. 17).* OLS −1.3 (0.1), IV −1.8 (0.7) [my arithmetic: −3.2, −0.4]; within hashed IP −2.4 and
  −6.7 (1.2). The IV effect comes "mainly from later replies (−3.6, 0.9) and from GPT-3.5 models" (p. 16); for first
  replies, GPT-4-class models and US users the IV estimates are −1.2 (1.1), +1.3 (1.4) and +1.4 (1.8) (locus 11).
  Most of the fall is early: 1.4 points from the fastest to the second-fastest tenth (p. 16).

**Discussion and limits.** The authors conclude that delivery moved the vote and waiting moved behaviour
(§7, p. 16), and that the practical question is "when back-end decisions such as caching take it away" (§7.2,
p. 17). They list as limits (§7.5, p. 19): the replay changes speed, unfolding and time to read all at once, so the
route is not identified (locus 13); the qualifiers cannot show whether delivery changes beliefs about accuracy
(locus 14); eligibility is reconstructed, the release holds only completed answers, and durations are server-side;
the congestion estimates rest on an exclusion assumption that a blocked server may break (locus 15); continuation
is not satisfaction (locus 16); WildChat's IP identifiers and toxic-content exclusions; and the replay prompts are
short, repeated and often assigned, the audience largely French-speaking, with many students. They say a designed experiment
would "show whether a slower display of a stored answer helps users or only raises their opinion of it" (locus 12).

**Comprehension or memory.** Nothing in the paper measures comprehension, recall or memory of the answer, or
detection of an error in it. The outcomes are a blind preference vote, optional qualifier tags chosen with the
vote, thumbs reactions, ties, a second question or message, a final vote, return within seven days, and time to the
next request. The authors propose a test with "a specific, checkable claim" and "answers of known accuracy" as
future work (§7.5, p. 19).

## What the paper uses it for

- **q0 (supports answer A narrowly, on the AI link only; on pace it sides with B).** Answer A says order, pace and
  display change what readers detect and choose; B says they change ratings only, or nothing at normal reading
  rates. Study 1 shows that, with model and prompt (locus 1) or the words (locus 5) held fixed, an answer filling the screen in about 0.3 s lost about 26 points of its chance of winning a blind
  choice between two answers, relative to the same model's answer unfolding at model pace (loci 1,
  5), and that voters called it less complete, more superficial and more often incorrect. That is a choice, not a
  rating scale, so it goes further than the rating studies held in F23 (`zhou2025thoughtful`, `tan2026impact`). Three
  limits keep it from carrying A as stated.
  1. *Nothing measures detection or understanding* (see "Comprehension or memory" above). The vote is an
     evaluative choice between answers, and the authors say the qualifiers show how voters "justify their choice
     rather than what they believe about a particular claim" (locus 7; locus 14). Whether a preference vote counts
     as "choose" in A or as a rating in B is the lead's call.
  2. *It does not test pace at normal reading rates.* The contrast is unfolding versus near-instant, "far faster
     than a reader can follow" (p. 7). Among answers that unfolded, extra time bought no detectable net vote effect
     (locus 9). That matches B for pace. Ruling R28's limitation (display timing made no reliable difference to
     understanding at normal reading rates) is therefore untouched: this paper neither measures understanding nor
     varies pace against a stated reading rate (Study 2 varies how long unfolding answers take, but the paper does
     not relate that to reading speed). What it adds is a field case where removing the unfolding, an operator's
     back-end choice, changed a consequential judgement.
  3. *The size of the effect depends on what is counted.* Among decisive votes it is about 26 points; across all
     eligible answers, most of which drew no vote, net preference moved 3.8 points (Table 4a, p. 11). On single
     answers when both sides were replays, thumbs-up fell 1.4 points from a base of 5.6% (p. 10).
  Against the restart's wider claim (R34), the paper supports the view that the display is part of what the user
  judges ("the display is the answer itself", §1, p. 2), but it is a study of how users judge an answer, not of
  what they can see or correct. It does not touch PT or SM.

## Testing the outside report's claims (a)–(f)

- **(a) Supported, with two corrections.** Random draw, fresh streamed versus stored answer from the same model,
  medians 4.3 s and 0.3 s: loci 2, 3; §4.1, p. 7. Corrections: the replay was not designed to appear at once; the code
  meant it to mimic streaming and a server fault cut the pauses (locus 3; Table 15, p. 24). And a replay was possible only
  for answers whose model–prompt key was in the 48-hour store (the draw itself ran on every first-turn request,
  p. 7, Table 15, p. 24; p. 2 words it as drawn only when the model had already answered), with a probability that
  apparently changed in April (pp. 7, 23).
- **(b) Supported.** −25.8 points (SE 4.4) within prompt, and 57% versus 29%: loci 1, 5. The report omits that the
  57/29 comparison is not randomised (locus 6), that it weights 265 texts equally, and that the effect on all
  eligible answers, not conditioning on a vote, is −3.8 points of net preference (Table 4a, p. 11).
- **(c) Supported, with the authors' own caveat omitted.** Complete −21.0 (5.2), superficial +12.7 (4.0),
  incorrect +8.0 (2.9) (Table 5, p. 12). The authors add that the tags are optional and show justification, not
  belief (locus 7), and that this cannot be settled from their data (locus 14). "Useful" was not reliably lower
  (−6.3, 4.8), though it was for the same stored text (−9.1, 3.1; Table 5, p. 12).
- **(d) Supported in direction, overstated in form.** The counts 324,029 and 4,378,514 are right (pp. 2, 15). The
  report omits that in compar:IA the IV estimate is −2.0 (1.0), close to the edge of significance; that one SD of
  congestion moves follow-up by only −0.19 points (locus 10); that the loss is concentrated in the slowest fifth
  (p. 14); that in WildChat the outcome is "sends another message", not a follow-up question, and the IV effect
  is not distinguishable from zero for first replies, GPT-4-class models and US users, with positive point estimates
  for the last two (locus 11); and that slowness had no
  detectable effect on the vote (locus 9). Replays, which were much faster, did not change continuation (p. 11).
- **(e) Partly supported; the list is not the authors'.** The exclusion assumption is the third limitation (locus
  15). The "about 10%" figure is in the results, as the size of the variation the instrument provides (locus 10), not
  in the limitations. The authors do not list "two corpora" as a caution; they list each corpus's audience and data
  gaps. The report leaves out the two limits that matter most for q0: the route is not identified (locus 13), and the
  data cannot show whether delivery changes beliefs about accuracy (locus 14); also that continuation is not
  satisfaction (locus 16) and that replay prompts are short, repeated and often assigned (§7.5, p. 19).
- **(f) Supported as citations; the Tan report is incomplete.** Buell and Norton (2011) is cited for the labor
  illusion (locus 8; reference, Management Science 57(9), p. 20). Tan et al. (2026, CHI) is cited for 2 s versus 9 or
  20 s (§1, p. 2; §2.2, p. 4), and the paper itself adds what the report leaves out: "ratings after 9 and 20 seconds
  did not differ, and logged interaction behavior did not change with the delay" (§2.2, p. 4). The authors also say
  their congestion result and Tan's onset result "describe different timing changes" (§5.2, p. 13). I did not check Tan et al. against its own text;
  the library holds `tan2026impact`.

## Loci

The PDF prints page numbers 2–25 at the foot, equal to the PDF page numbers; p. 1 is unnumbered. I matched each
quotation against a reading-order layer I made with `pdftotext -raw` (`chen2026worth.ro.txt`, in the source folder)
and checked the page by splitting that layer at form feeds. Inner double quotation marks are changed to single.
Minus signs, en rules and curly apostrophes are the source's.

1. "Within the same prompt, a replay lowered an answer’s chance of winning a decisive blind vote by 25.8 percentage points." Abstract, p. 1.
2. "The median replay took 0.3 seconds, and three quarters took at most 1.1 seconds. The median fresh answer to the same set of prompts took 4.3 seconds (interquartile range 1.4 to 20.3 seconds)." §4.1, p. 7.
3. "the code breaks the stored text into about fifteen pieces and ‘yields with small delays to mimic real streaming behavior for consistent UX’ (compar:IA team, 2026). In practice the delays were cut short." §4.1, p. 7.
4. "Three checks support treating the draw as random within a model–prompt cell." §4.2, p. 8.
5. "Weighting each text equally, the same text won 57% of its decisive votes when it was shown fresh and 29% when it was replayed, a difference of 27.3 points (3.7)." §4.4, p. 10.
6. "This comparison holds the words fixed rather than drawing the delivery at random, so it complements the lottery" §4.4, p. 10.
7. "The qualifiers are optional and chosen with the vote, so they show how voters justify their choice rather than what they believe about a particular claim." §4.4, p. 10.
8. "Displays of work raise the value people place on a service even when the results are identical, an effect called the labor illusion (Buell and Norton, 2011)." §1, p. 2.
9. "Neither estimate is distinguishable from zero, and for a doubling of the wait the 95% interval of the IV estimate runs from −5.4 to +1.4 points, which excludes large gains." §5.2, p. 13.
10. "Over the variation the instrument actually provides, one standard deviation of congestion lengthens the time the answers take by about 10% and changes the chance of a follow-up question by −0.19 points." §5.3, p. 14.
11. "For first replies, GPT-4-class models and users in the United States, the clock-hour IV estimates are −1.2 (1.1), +1.3 (1.4) and +1.4 points (1.8)" §6.2, p. 16.
12. "show whether a slower display of a stored answer helps users or only raises their opinion of it." §7.3, p. 18.
13. "so the field data identify the effect of this delivery but not the psychological route behind it." §7.5, p. 19.
14. "would show whether delivery changes beliefs about accuracy or only the reasons voters give, which the optional qualifiers in our data cannot settle." §7.5, p. 19.
15. "Third, the congestion estimates rest on the assumption that a provider’s load affects visitors only through the time their answers take." §7.5, p. 19.
16. "Fourth, continuation is an action, not a measure of satisfaction or benefit: a user may stop because a question was answered." §7.5, p. 19.


## Caution

- **Preprint, version 1, dated 24 Nov 2026.** No sign of peer review in the PDF. No preregistration, ethics
  statement, data or code statement, or funding note appears. The authors' description of the cache and server is
  read from the platform's public code and commit history (footnote 1, p. 6; Appendix B), with deployment dates
  inferred from merge dates; I could not check the code (no network).
- **Not a designed experiment of display.** The replay contrast arose from a server fault; the "same text" result
  is observational (locus 6). The replay bundled onset speed, absence of unfolding, and reasoning text shown in one
  piece (p. 7), so which feature did the work is unknown (locus 13).
- **Selection in who votes.** About 62.5% of eligible conversations with neither answer replayed ended with no final vote (Table 4a, p. 11);
  the vote sample is 1,005 decisive votes. Replays did not change voting overall (−0.3, 0.6), but among one-eligible
  conversations a decisive vote followed 32.2% of replays and 29.0% of fresh answers (Table 4 notes, p. 11), and a
  replay made ties 9.8 points less likely (Table 11, p. 22). The Lee bounds assume monotone selection.
- **Contrast with a working neighbour.** Part of the penalty depends on the fresh answer being written beside the
  replay: interaction +2.56 (0.62) for thumbs-up (p. 10). The absolute penalty with two replays is small (−1.4
  points of thumbs-up).
- **Alternatives I see that the authors do not test (my reading).** A replay that finishes first is read while the
  other answer is still being written, which may give voters more time to find fault with it; a block appearing at
  once may look canned, which the authors mention only as a route ("looks like a stock answer", §2.3, p. 4); and
  compar:IA visitors know they are testing models (p. 14), many in schools with assigned prompts (pp. 6, 19), so the
  setting invites critical comparison more than ordinary use.
- **Small or null pieces the report leaves out.** Time had no detectable net vote effect (locus 9); replays did not
  change continuation (p. 11); the compar:IA congestion effect is −0.19 points per SD of the instrument (locus 10);
  the WildChat IV effect is absent for first replies and GPT-4-class models, though their OLS estimates are negative (locus 11; Table 9, p. 17); several qualifier effects
  are imprecise (Table 5).
- **Intervals.** The paper reports SEs and a few 95% intervals. Intervals marked "my arithmetic" are point ±1.96 SE
  and are not the authors'.
- **One unreconciled count for the verifier.** §4.4 reports 644 voted appearances (310 + 334) of the 265 texts
  (pp. 9–10); Table 5's notes give "1,336 decisive votes on stored texts that appear both fresh and replayed" (p. 12).
  The two may count different sets (all 1,948 texts in both forms?); the paper does not say.
- **What I read.** The whole PDF: main text, footnote 1, Tables 1–16 as rendered in the reading-order layer,
  appendices A–D, and the reference list. I did not view Figures 1–3 as images; the figure numbers I give come from
  the text. The csl.json record prints the DOI as 10.48550/ARXIV.2611.33050; DOIs are case-insensitive, and I
  followed the library's lower-case form. The stamp gives the primary category as cs.CL.
- **For the lead.** (1) Whether a blind preference vote counts as "choice" under q0's answer A or as a rating under
  B. (2) Whether this preprint changes R28: on my reading it does not, because it neither measures understanding nor
  varies pace against a stated reading rate, but it adds a field case where removing the unfolding changed a
  consequential judgement. (3) Role and load are set provisionally (`support`, `load-bearing`).

## Verification

- **Date and agent.** 2026-12-05, S6 verifier, not the writer. No network request, no git command, no library
  tool run.
- **Verdict: corrected.** Twelve targeted changes, listed below; no locus, page or number in the loci was wrong.
- **Object.** `shasum -a 256` of the PDF gives 4e6eed12…0529a1, equal to `object_read` and `sha256.txt`. `pdfinfo`:
  25 pages, title and authors as the card. The arXiv stamp on p. 1 reads "arXiv:2611.33050v1 [cs.CL] 24 Nov 2026".
- **Record.** `apa`, authors (Chen, Zihan; Zhu, Di; Zheng, Lei Nico), year 2026, title, DOI (csl.json prints it
  upper-case; DOIs are case-insensitive) and version "1" agree with csl.json and p. 1.
- **Loci.** I ran `pdftotext -raw` and `-layout` afresh into the scratch directory; both are byte-identical to the
  writer's `.ro.txt` and `.layout.txt`. All 16 loci match verbatim (whitespace collapsed; inner double quotes
  changed to single, as the card says) on exactly the page stated, checked by splitting at form feeds. Section
  numbers checked against the headings.
- **Numbers.** Every number in "What it argues", the q0 bullet and the (a)–(f) verdicts checked against the text
  and Tables 2–16; the arithmetic intervals (±1.96 SE) recomputed and correct. Findings beyond the changes:
  - *644 against 1,336.* Different quantities. 644 = 310 fresh + 334 replayed voted appearances of the 265 texts that
    drew decisive votes in both forms (§4.4, pp. 9–10; Table 4c, p. 11). 1,336 = "decisive votes on stored texts
    that appear both fresh and replayed" (Table 5 notes, p. 12), apparently drawn from the 1,948 texts seen in both
    forms without requiring votes in both. It exceeds the 1,005-vote main sample, so it includes votes outside
    conversations with an eligible answer (an earlier fresh appearance is itself usually not eligible). The paper
    never derives 1,336. Consequence: the same-text qualifier estimates (Table 5, last column) rest on a different,
    larger sample than the 57%/29% result.
  - *Paper inconsistency.* §5.2 (p. 13) gives slower answers' thumbs-down as +0.26 (0.05) and thumbs-up −0.26 (0.07)
    "holding the slowness of the answer beside it fixed"; Table 7 (p. 14) prints +0.20 (0.04) and −0.04 (0.06) OLS.
    Probably different specifications; not stated. Noted in the card.
  - Later-turn IV sample is 140,368, not 140,671 (OLS) (Table 8, p. 15). Not changed.
  - In WildChat the GPT-4-class and o1 subsample is 3,145,644 of 4,378,514 replies (72%), and its IV estimate is
    +1.3 (1.4) (Table 9, p. 17): the Study 3 IV effect rests on GPT-3.5 and later replies.
- **Figures (viewed as images at 80 dpi, pp. 7, 9, 15).** Fig. 1 (p. 7, not p. 6): replay durations cluster near
  0.2–0.3 s, with a smaller spike near 3 s, which fits the intended schedule of about fifteen 0.2-s pauses (Table 15,
  p. 24) running uncancelled for some replays; my reading of the image, not the authors'. Fig. 2 (p. 9) shows the
  Table 3/5 estimates with intervals and the length gradient. Fig. 3 (p. 15): compar:IA follow-up rate flat across
  the fastest eight tenths, then falling; WildChat falling mostly from the fastest to the second tenth. All match the
  text. `read_depth: full_text` is honest; the writer's note that the figures were not viewed is now superseded by
  this check.
- **Statements tested.** (1) Holds: no outcome measures comprehension, memory or error detection; the "incorrect"
  tag is the nearest, and the authors disclaim it (locus 7, locus 14). (2) Holds in substance: "A replay was meant
  to look similar" (p. 7); the pauses were cancelled whenever the other answer produced text (p. 7; Appendix B,
  pp. 23–24). "Server fault" is the card's word; the authors say replays "ran far faster than intended" (§7.3,
  p. 18). "Near-instant" fits the median (0.3 s) and three quarters (≤ 1.1 s), not every replay. (3) Imprecise: the
  draw ran on every first-turn request and a replay followed only if the key was stored (p. 7; Table 15, p. 24); p. 2
  words it as drawn only when the model had already answered. Corrected in (a). (4) Holds: §4.4 says the comparison
  "holds the words fixed rather than drawing the delivery at random" (locus 6); net preference −3.8 (0.6) over
  11,699 eligible answers (Table 4a, p. 11). (5) Holds for the main specification (OLS +0.2, 0.4; IV −2.9, 2.5;
  Table 7); the unordered-pair OLS is −1.0 (0.4), and single-answer thumbs-down rise slightly. (6) Holds as "null":
  −1.2 (1.1), +1.3 (1.4), +1.4 (1.8); OLS for first replies (−0.4, 0.1) and GPT-4-class (−0.3, 0.1) stay negative.
  The card's "vanishes or reverses" overstated this and is corrected.
- **Report claims (a)–(f).** The writer's verdicts stand, with (a), (c) and (d) corrected as below. (e): "about 10%"
  is in §5.3 results (locus 10), not the limitations; confirmed. (f): Tan et al. reference is CHI 2026, pp. 1–17
  (p. 21 of the PDF); Buell and Norton, Management Science 57(9) (p. 20); both confirmed as printed in this paper's
  reference list only.
- **Changes made.**
  1. `object_read`: appendices with Tables 11–16 are pp. 22–25, not 21–25 (references end p. 21).
  2. Study 1: "The probability shifted" → "apparently shifted … 'consistent with' about 0.4 then 0.75, pp. 7, 23"
     (the authors infer it from the replay share).
  3. Study 1 effects and 4. Caution "Selection in who votes": 62.5% is the no-vote share for conversations with
     neither answer replayed (the fresh mean in Table 4a), not for all eligible conversations.
  5. Study 2 thumbs: added Table 7's differing figures.
  6. Limits: "largely French-speaking students" → "largely French-speaking, with many students" (p. 19 says
     "largely French-speaking and includes many students").
  7. q0 bullet: the −26 points is a change in win probability relative to the same model's fresh answer to the same
     prompt, not a loss "against" that answer (the opponent is another model); and the lottery holds model and
     prompt fixed, while only locus 5 holds the words fixed.
  8. q0 limit 2 and 9. "For the lead" (2): "varies pace within the reading range" → "against a stated reading rate";
     Study 2 does vary how long unfolding answers take (median 20 s), but the paper never relates it to reading
     speed.
  10. (a): the draw ran on every first-turn request; a replay was possible only where the key was stored.
  11. (c): "useful" was reliably lower for the same stored text (−9.1, 3.1; Table 5).
  12. (d) and Caution: WildChat subgroup IV estimates are not distinguishable from zero, with positive points for two;
      OLS still negative for first replies and GPT-4-class models.
- **For the lead.** (i) Whether the 1,336-vote sample behind the same-text qualifiers is acceptable when its
  derivation is not stated. (ii) Whether the Fig. 1 spike near 3 s matters for "near-instant". (iii) The writer's
  R28 reading (unchanged) is interpretation, not a source fact. (iv) The repo CLAUDE.md asks for branch-and-push
  before edits; the S6 brief forbids git, so nothing was committed.

## Hand-check

- 2026-12-05, Fable (S7, lead). Verdict: **index**.
- Checked: I read in the reading-order layer the abstract (p. 1), §4.1 on the replay (p. 7), Table 3 and §4.4 (pp. 9–10), Table 4 with its notes (p. 11), §5.2 (p. 13), and §7.5 with the conclusion (p. 19). Loci 1, 2, 3, 5, 6, 7, 9 and 13–16 read in their passages; every figure the card takes from Tables 3 and 4 and from §4.4 re-read against the page (−25.8 (4.4) on 1,005 decisive votes; 22% of 474; 265 texts, 57% against 29%; wins −1.5 and losses +2.3 from 11.2% and 11.0%; net −3.8 (0.6); 62.5% with no final vote). The rest of the card rests on the S6 check, which found all 16 loci and viewed the three figures.
- Changed: nothing.
- Decided: (1) The review reports the outcome under its own name, a blind preference vote between two answers. It is a judgement of the answer and stronger than a rating scale; it is not detection, understanding or a decision the user acts on, so q0 stays "qualified". (2) R28 stands. The contrast is an answer that unfolds against one that fills the screen in a median of 0.3 s, "far faster than a reader can follow" (p. 7); nothing varies pace against a reading rate, and no outcome measures understanding. The authors name "whether showing stored answers at a readable pace removes the penalty" as a test still to run (§8, p. 19). (3) The review gives the replay's speed as a median of 0.3 s with three quarters at 1.1 s or less, and does not call every replay instant. (4) The 1,336-vote figure in the notes to Table 5 is not used; the same-text result is cited on the 265 texts. (5) `role` and `load` stay `support` and `load-bearing`: any use of the preprint depends on its figures.
- For the author: a preprint, eleven days old on the day of reading. In a French public arena, a stored answer shown at once lost about 26 points of its chance of winning a blind vote against a freshly written one, and the same stored words won 57% of decisive votes when written out and 29% when replayed. The replay was an accident of a server fault, and the 57 against 29 comparison is not randomised. Counting every eligible answer, most of which drew no vote, the net shift is 3.8 points. Among answers that were written out, taking longer earned no detectable credit. It shows that removing the unfolding changed how an answer was judged. It does not show that pace changes what a reader understands.
