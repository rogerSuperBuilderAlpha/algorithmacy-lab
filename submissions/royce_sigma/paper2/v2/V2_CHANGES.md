# Paper 2, version 2: what changed and why (4 Dec 2026)

Roger asked: "based on the review, do a new version of the paper", and attached two reviews, the
long "Deep Review" and Grok's. That request replaces, for this paper, the CLAUDE.md rule against
AI-review → AI-rewrite loops. Version 1 (`../main.tex`) is unchanged. Every sentence in v2 is
Claude's.

Before rewriting, I checked the reviews' factual claims against the sources
(`../DRAFT_NOTES.md`, "Second outside review"). I acted only on the claims that held up. Four
more were checked for v2:
- **Vasconcelos et al.:** the cost–benefit framework, p. 129:3; Study 1, the easy task.
- **Khan et al.:**
  - 76% and 88% debate accuracy, with naive baselines of 48% and 60% (abstract);
  - a verified-quote tool;
  - "81% said that they mostly rely on quotes when making their decision" (App. B.7, p. 30);
  - information asymmetry is called important (App. C).
- **Salloch & Eriksen:** "mere recipients at a one-way conveyor belt" (T&F HTML full text via
  the Bentley proxy; the section is not recorded).
- **Crossref:** Binns is in issue 16(1), January 2022, pp. 197–211. Langer et al. was published
  online on 5 Nov 2024 in vol. 35, article 1. Crossref has no print date, so 2025 is unsupported.

## Structural changes

| # | Change | Source of the request | Basis |
|---|---|---|---|
| 1 | "Premise E is the common root of all three" narrowed. It is stated in I, assumed in II's debate branch and in III's efficiency case, and absent from the legal and accountability grounds. New subsection §4.1. | Both reviews | v1 §§6–7 never used E (checked) |
| 2 | P1.2* rebuilt: the naive conditional is shown false by the worked numbers; P1.2* now names "loss prevented … less false alarms" and is said to be nearly empty without P1.3 | Deep Review | Computed: checking costs 12 against 10 for not checking at detection 0.3 |
| 3 | P1.2 written with a deontic operator **O** | Deep Review | — |
| 4 | P1.5 pressed: checking the checker usually lies outside 𝒟. I* and Proposition 1(1) no longer contain "check the verifier" (the regress) | Both | — |
| 5 | P1.3: the two effects compound (fewer errors, fewer caught) | Deep Review | Zhu (already verified) |
| 6 | Vasconcelos added to §4 as a test of E | Deep Review | Checked |
| 7 | Khan's debate evidence scoped: the task had a fixed answer and verified quotes, so it supports P2.3a inside or near 𝒟 | Deep Review | Checked |
| 8 | **P2.3b treated as a rival account (L), not a repair.** This resolves v1 [NEEDS] #4. | Both reviews recommend it | Your decision, applied; reverse it if you disagree |
| 9 | **III* renamed A and owned as a rival.** Terminal ratification does not survive. | Both | Athey timing (p. 4) and Replacement AI (pp. 7–8) |
| 10 | §8 split: Proposition 1 (bounded verificationism: I*, II*) and Proposition 2 (human decision outside verificationism: L, A) | Deep Review | — |
| 11 | Paper 1's three objections glossed so the paper stands alone | Deep Review | — |
| 12 | Paper 1 corrections moved to a footnote. This resolves v1 [NEEDS] #5. | Both | Your decision, applied |
| 13 | Search narrative moved to Appendix A, with a three-sentence summary in §2. This resolves v1 [NEEDS] #2. | Both | Your decision, applied |
| 14 | §9 rewritten. It covers both propositions, adds a plain account of the O- and F-relations and Sheffer, adds "inspecting Y cannot recover that choice", and quotes Salloch's conveyor belt | Both | Royce p. 361; Scanlan pp. 178, 181; Salloch checked |
| 15 | Title metaphor: the customs officer at a border is named in the introduction | Deep Review | Paper 1's title |
| 16 | Table 2 updated (P1.5, P2.3, P3.2 rows) | — | — |
| 17 | Naor described as a learning-theory paper, not a study of human evaluators | Deep Review | Crossref record. The paper itself was not read. |
| 18 | Bib: Binns year 2020 → 2022 (Crossref issue date); Langer gets "Article 1" and keeps 2024 | Deep Review | Crossref |

## Not done, and why

- **New literature** (Dewey, Schön, Bainbridge, Vaccaro et al. 2024, Kirchner et al. 2024,
  Kenton et al. 2024, Sterz et al. 2024, the EU AI Act Art. 14(4)(d), SCHUFA, Goldman): none was
  read this session, so none is cited. A [NEEDS] in §9 asks for them before the novelty claim is kept.
- **The review's full SDT inequality** and its "four of five regimes" claim: I computed only my
  own counterexample, not theirs.
- **Henderson on post-hoc XAI:** still unverified, because the saved copy is HTML. Not used.
- **Chandna specifics** (482 tokens, 88.6%, 49%→72%): not checked. Not used.
- **Voice.** v2 is still Claude's prose. The reviews' "cut the smoothness" cannot be done by
  Claude.

## [NEEDS] left in v2 (4)

1. §1: the concession rationale, in your voice.
2. §4: a 𝒟-boundary case from your own work.
3. §9: the literatures to read before keeping the novelty claim, and how Royce differs from
   Dewey and Schön.
4. Conclusion: the last sentence.

## Checks run

- Braces balance at 373/373, and every environment opens and closes.
- Every cite key resolves, and no bib entry is unused. No `\ref` lacks a label.
- About 8,400 words of source.
- **Not compiled:** no LaTeX is installed.
