# Paper 2 literature review: search log

Started 3 Dec 2026. Question and facets in REVIEW_PLAN.md. Each facet's queries, sources, dates and
result counts are logged in notes/<facet>.md by the agent that ran them; consolidated here at the end.

## Consolidated summary (3 Dec 2026)

| Facet | Queries logged | Sources that answered | Sources that failed |
|---|---|---|---|
| A | 11 | Consensus, Crossref, Semantic Scholar (batch DOI lookup; 1 search) | OpenAlex (budget), Scholar Gateway (denied), Semantic Scholar search (429) |
| B | 12 + 8 parallel | Consensus, Crossref, Semantic Scholar graph (snowball) | OpenAlex, arXiv API, Semantic Scholar search (429), Scholar Gateway |
| C | 12 | Consensus, Crossref, Semantic Scholar (1 search; graph snowball), primary-text sites | OpenAlex, arXiv API, Scholar Gateway, EUR-Lex (bot challenge) |
| D | 55 | Consensus, Crossref, WebSearch, OpenCitations | OpenAlex, Semantic Scholar, arXiv API, PhilPapers (403), Scholar Gateway |

Full per-query tables: notes/A–D. Owed: rerun the Royce, "verificationist" and gatekeeper queries
on OpenAlex, Semantic Scholar, arXiv and PhilPapers.

## Run 2 (4 Dec 2026): reruns of the database searches

Gemini's report (gemini/GEMINI_REPORT_2026-12-04.md) says it searched OpenAlex, Semantic Scholar,
arXiv and PhilPapers. Its search log shows `site:` web queries, not database API calls, so I ran
the API searches myself. Raw JSON is in the session scratchpad (`run2db/`); counts below are the
totals each API reported. I screened the first 50 results of each query by title (30 for queries 8–10).

**OpenAlex `/works?search=` (answered):**

| # | Query | Total | Relevant after title screen |
|---|---|---|---|
| 1 | "epistemic gatekeeper" artificial intelligence | 82 | None that critiques a gatekeeper model of oversight. Elgin 2025, "Epistemic Gatekeepers" (MIT Press chapter), is about aesthetics in science. |
| 2 | verificationist human oversight AI | 16 | Grozdanovski (already a Gemini lead); arXiv 2605.21351, "The Human-AI Delegation-Verification Dilemma" (Gemini lead, agent F) |
| 3 | "human oversight" verification interpretation AI judgment | 17,503 | Too broad; not screened beyond 50; nothing new |
| 4 | "epistemic customs" | 15 | None |
| 5 | "oversight as verification" | 1,478 | Evgrafov 2026, "Human Presence Does Not Propagate" (Zenodo preprint, not peer-reviewed) |
| 6 | generate then verify human judgment AI | 173,080 | Too broad; not screened |
| 7 | "human as verifier" AI | 3,637 | None in first 50 |
| 8 | Peirce human oversight artificial intelligence interpretation | 663 | Omar & AlAhmad 2026 (held) |
| 9 | hermeneutic human oversight AI outputs | 1,941 | Razeghi 2026 (Gemini lead); "Hermeneutic Sovereignty under Generative AI" (DOI prefix 10.63108, IJLMH; Gemini lacked a DOI); Conti 2025, "Interpretation; or, AI's Missing Algorithm" (Australian Literary Studies) |
| 10 | Dewey pragmatism AI oversight judgment | 228 | Papyshev 2025 (Gemini lead); two Society-level pragmatism papers (AI & Society 2024 and 2025), not about oversight |

**OpenAlex forward citations (`filter=cites:` plus a keyword), 4 seed papers:** Fok & Weld 2024
(178 citing works), Langer et al. 2024/25 (128), Salloch & Eriksen 2024 (74) and Torrecilla-Pinero
2026 (7). Omar & AlAhmad 2026 and Pyae 2026 have 0 citing works in OpenAlex. Keyword filters:
interpretation, judgment, verification, and hermeneutic/pragmatism/Peirce/Dewey. That gave 222 unique
citing works, which I screened by title. New leads not in Gemini's report:

- Li & Ma 2026, "Algorithmic governance and individual justice: Navigating the tension with the
  'Judge-as-Verifier' model in Chinese criminal justice", *International Journal of Law, Crime and
  Justice* 86, 100879, doi:10.1016/j.ijlcj.2026.100879. **This names a verifier model.** Neither
  OpenAlex nor Crossref has an abstract; it needs reading before any novelty claim (Q1).
- Lehle & Kaesmayr 2026, "To boldly go where AI must not go alone: Designing for non-delegable
  human authority in AI-assisted expert work", AHFE International vol. 236,
  doi:10.54941/ahfe1008078. The Crossref abstract says "Conventional oversight is operationalised as
  post-hoc error detection" and proposes moving oversight into the design process (Q1, Q5).
- Baum, Kiener, Langer & Laux 2026, "Anticipatory Human Oversight of Agentic AI: A Philosophical
  Account", SSRN, doi:10.2139/ssrn.7497218. It argues that "reactive oversight must be complemented
  by an anticipatory mode" (Crossref abstract) (Argument III).
- Pozzi & Santoni de Sio 2026, "Epistemic Justice as a Condition for Meaningful Human Control Over
  Medical AI", *Minds and Machines*, doi:10.1007/s11023-026-09762-3.
- Laux & Ruschemeier 2025, "Automation Bias in the AI Act…", *European Journal of Risk
  Regulation*, doi:10.1017/err.2025.10033.
- Iqbal et al. 2026, "Does Human Oversight of AI-Assisted Decisions Work? A Systematic Review…",
  Research Square preprint, doi:10.21203/rs.3.rs-11445281/v1 (186 studies, per the abstract).
- Zheng, Jin, Hamarneh & Lee 2024, "From Human-in-the-Loop to Human-in-Power", *AJOB*,
  doi:10.1080/15265161.2024.2377139. This is one of several AJOB commentaries on Salloch & Eriksen 2024.
- Passi & Singh 2026, "The Oversight Fallacy" (report, doi:10.69985/vwck1626); Clark 2026, "The Veto
  Variable", arXiv 2609.00109.

All of these are **abstract or metadata only** so far.

**Semantic Scholar `/paper/search` (mostly failed):** 1 of 6 queries answered: "verificationist
model human judgment AI outputs" (12,218 results; first 40 screened). New: "The end of human judgment
in the kill chain? Relocating initiative and interpretation with agentic AI" (2026) and "Trusting
AI too much? Understanding judgment attenuation…" (2026), both title only. The other 5 queries
returned HTTP 429 (rate limit), even with retries. **Still owed.**

**arXiv API:** The first attempt failed (empty bodies over http, then HTTP 429 over https,
while the agents were using the API at the same time). A retry after the agents finished answered:
`abs:Royce` returned 9 results, none on Josiah Royce (they hit Royce's waterfall model);
`abs:"epistemic gatekeeper"` returned 1 (LLM refusals in history education; not relevant);
`abs:verificationist` returned 2 (physics and philosophy of language; not relevant);
`abs:"human oversight" AND abs:hermeneutic` returned 0;
`abs:"human oversight" AND abs:interpretation AND abs:verification` returned 7, none on
oversight as a model of judgment.

**PhilPapers:** not attempted by API (403 in run 1). Gemini's `site:philpapers.org` query is the
only PhilPapers coverage. **Still owed.**
