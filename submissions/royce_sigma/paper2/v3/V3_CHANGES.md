# Paper 2, v3: changes from v2 (4 Dec 2026)

v3 starts from `v2/main.tex`, which is left untouched. Every change maps to a row in `REVIEW_LEDGER.md`. The verdict for each row is in `EVALUATION.md`, and every new quotation has a row in `paper2_litreview/AUDIT.md`, "Run 3". The prose is Claude's, written by hand, and Roger has not reviewed it.

## Changes

| § | Change | Ledger | Source and locator |
|---|---|---|---|
| Abstract | Skill decay; Appendix B result in one sentence | L1, L6 | Bainbridge pp. 775–776; App. B |
| §3 Table 1 | Zhu, Lu et al. 2026 added as a proponent of Argument I; Passi & Vorvoreanu cited directly | Lit6, F6 | *AI & Ethics* §3, Introduction; MSR-TR-2022-12 cover |
| §4.2 | Naor's actual result stated; the alignment use borrows the title, not the result | F9 | STOC '96, introduction |
| §4.2 | Amplification and weak-to-strong as programmes that replace Premise E | Lit4 | Christiano p. 7; Burns p. 3 |
| §4.3 | Debate takes the analogy beyond NP, but only with an error-free judge or competing provers | L7 | Irving §2.2, p. 5, p. 22; Brown-Cohen pp. 2, 10 |
| §4.4 | Kirchner's legibility tax; the method needs ground truth | F23 | Kirchner pp. 2–3 |
| §4.4 | Chandna: what the bug was, its single setting, and the certificate reading | F21, S10 | ICLR blogpost |
| §4.6 (new) | "Premise E over time": skill decay, a time index on Premise E, labelled as my inference | F24, L6 | Bainbridge pp. 775–776; Passi p. 13 |
| §5 P1.2* | Pointer to Appendix B | L1, L3 | — |
| §5 P1.3 | Base-rate trap with computed numbers; Buçinca and Vaccaro on sensitivity; de Véricourt on learning one's own sensitivity; Sterz's four conditions | L4, F22, F29, F27, S9 | App. B; 188:10–11; pp. 2295, 2297; WP p. 4; p. 2495 |
| §5 P1.5 | Bainbridge's "impossible task" for checking the checker | F24 | p. 776 |
| §5 I* | Adds condition (B1) and the condition that checkers keep competence | L3, L6 | — |
| §6 P2.1 | 40 contractors, 72.6% agreement | F34 | Ouyang pp. 2, 8 |
| §6 P2.3a | Khan "lie more easily" without quotes; App. C.2 symmetric debate; Kenton's result scoped to information asymmetry | F19, F20, S6 | Khan pp. 17, 31; Kenton p. 1 |
| §7 P3.3 | AI Act Art. 14(4)(b), (d) as enabling conditions, with "as appropriate and proportionate" | F25, Lit5 | Art. 14(4) |
| §8 | Prop. 1(1) cites (B1) and competence over time; Table 2 rows for P1.3, E, C2 | L3, L6 | — |
| §9 | Proponents claim corrected: Zhu, Lu et al. argue for the unit | Lit6 | §5 |
| §9 | Evidence base built on the same unit (Vaccaro); Wagner's quasi-automation | Lit3 | p. 2297; abstract |
| §9 | SCHUFA (conditional) and Sterz's "input" remark | F26, F27 | paras. 40, 61; p. 2504 |
| §9 | Designs that change what reaches the human: Haselager, Schemmer, Buçinca "update", Horvitz | Lit3, Lit6 | abstract; p. 6; 188:7; p. 160 |
| §9 | Nearest work: Rothstein Cohen, Baum et al., Koskinen. Novelty claim narrowed to the unit of a single judgment, with sources and dates | Lit6, Lit1 | abstracts; Koskinen §§2, 6 |
| §9 | Dewey p. 108 and Dorst & Cross; Royce-vs-Dewey left as [NEEDS] | Lit2, Lit7 | Dewey p. 108 |
| §10 | Conclusion: anchoring now "a verified quotation or an asymmetry of information"; adds the cost condition | F20, L1 | — |
| App. A | Fifth pass described: agents, books not read, PhilPapers queries, OpenAlex failure | Lit6 | — |
| App. B (new) | Expected-cost model; conditions (B1) and (B2), derived by hand and checked on 200,000 random draws; base-rate table | L1, L4 | `scratchpad/formal/sdt_check_output.txt` |
| bib | 21 new records from Crossref, the arXiv API, Curia and the publisher page; no Crossref update notices | — | `references.bib` |

## Not done

- **Rejected** (EVALUATION.md): F5, F8, F17 (Henderson's XAI claim unreadable), F30, F32, F33, F36.
- **Books not accessible:** Schön 1983, Suchman 1987 and Goldman 1999. Nothing in v3 rests on them.
- **Read in abstract only:** Rothstein Cohen 2026, Baum et al. 2026 and Dorst & Cross 2001. Rothstein Cohen should be read in full before submission, because it is the closest challenge to the novelty claim.
- **Partly read:** Zhu, Lu et al. 2026 (57% of the text); Collins et al. (§§1–3; cited nowhere).
- **Searches:** OpenAlex and Semantic Scholar returned rate-limit errors, so the novelty search covers PhilPapers and Consensus only.
- **Not checked:** the Wagner section-heading locator came from the agent.
- **Not compiled:** per Roger's ruling, v3 has had source checks only.

## For Roger: [NEEDS] in v3 (5)

1. §1: the reason for the concession (D1).
2. §4.5: a case from your own work for the 𝒟 boundary (D3).
3. §9: how the unit-of-judgment claim differs from Rothstein Cohen and Baum et al. (D8, new).
4. §9: what Royce's formal point adds to Dewey (Lit7).
5. §10: the last sentence (D6).

The title (D7) and the prose register (P1) remain yours.

## Checks run on v3

- Braces 539/539; environments balanced; no missing or unused cite keys; no broken `\ref` or `\eqref`; no duplicate bib keys.
- 60 quotation strings are new in v3. 37 match the local source copies by script. 7 are search queries. The other 16 were checked by hand against browser or Consensus texts (AUDIT "Run 3", marked †).
- Every row of REVIEW_LEDGER has a verdict in EVALUATION, and none is pending.
- About 11,700 words including appendices (v2: about 8,400).
