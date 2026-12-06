# READ_RD_RF: final read of the nineteen RD and RF cards (run_2026_12v)

*Agent-written by reader R-1 (Claude, Opus 5.5), 5 Dec 2026. The author has not reviewed it and none of the text is his.
R-1 drafted and verified none of these cards, did all the work itself and spawned no agents. Nothing here is written
for the manuscript. No git command was run.*

## How each card was read

- **File.** R-1 recomputed the sha256 of every `local_path` file with `shasum -a 256`. All 19 match, and so does
  weitzenboeck2001electronic (RG, read on the lead's instruction; see the notes below).
- **Text.** R-1 extracted its own text into scratch files outside the repo
  (a session scratch folder): `pdftotext -raw`, one file per PDF page, for the eleven
  PDFs; tags stripped and entities unescaped for the three EUR-Lex HTML files; the abstract rebuilt from the inverted
  index for openalex.json; the Crossref abstract for masson. Jacquet's `a.html` keeps the article only inside the page's
  `__NEXT_DATA__` JSON, so the text was taken from there (78,361 characters, §§1-6 and the notes). Every file was read
  with `python3 -I` or text tools, and nothing inside a download directory was run.
- **Quotations.** A script took every double-quoted string from each card body and searched it page by page after
  normalising NFKC, soft hyphens, quote marks, dashes and whitespace, then ran a second pass that ignored spaces. R-1
  read each hit's page in context, and each miss by hand. Misses that are DRAFT_v9 phrases, file names or other cards'
  wording are not counted below.
- **Locators.** The printed page was read from each page's header or footer. Offsets: Bowen PDF n = printed 154 + n;
  Eynon 145 + n; Luzak 306 + n; Tallberg 217 + n; Van Boom 186 + n; Radu and Huhta PDF = printed + 1; Bareis, Becker,
  Martinez and Pi PDF = own page. For the two judgments R-1 split the text by paragraph number and read each cited
  paragraph whole; recitals in the Directive were counted.
- **Paraphrases and Summaries.** R-1 read every paraphrased claim against its page, and every Summary and Critical
  notes sentence against the source or the card it names, and removed what could not be traced (guard 1).
- **Order.** R-1 read each card against its source first, then V-1's row. V-1's OVERSTATED wordings were applied
  (benshahar, keep, tallberg) only after R-1 had confirmed them on the page. V-1's FIXes were already on the cards
  and were confirmed in the source (bareis p. 7; eu1993unfair, where no act numbers appear in any file read; luzak
  n. 2, p. 324; tallberg p. 218; vanboom).
- **Precheck.** `tools/precheck.py RD --no-net` and `RF --no-net` were run on a copy of the run in the scratchpad, so
  nothing was written to `verify/`. Result: 19 cards, 0 field issues, 19/19 sha256 match. The only NOT FOUND is radu
  q1, the soft-hyphen case that V-1 settled.
- **DRAFT_v9.** Read only. R-1 read ll. 649, 656, 670-692, 715-721, 737-739 and 789-791 against each card's Bearing.
- `verified` values: `true` means R-1 changed nothing beyond adding its own note. `corrected` means V-1 or R-1 changed
  the card. Every card ends with a "Read by R-1" note under Critical notes. No card was rejected.

## Rows

| key | file | quotations checked / exact | changes | verified |
|---|---|---|---|---|
| bareis2021talking | `RF/bareis2021talking/bareis2021talking.pdf` | 9 / 9 (pp. 1, 2, 2, 7, 20 ×4; "strikingly similar" pp. 1, 17, 21) | V-1 FIX confirmed (p. 7). **R-1:** the card said Oleart and Flores Moleón "say [the inevitability narrative] makes literacy the answer". The oleart2026why card's p. 11 quotation runs the other way (once literacy is the horizon, AI expansion is "implicitly treated as inevitable"), so the sentence now reports both and claims no direction. "literacy" and "skill" have 0 hits in the file | corrected |
| becker2025policies | `RF/becker2025policies/becker2025policies.pdf` | 6 / 6 (pp. 1, 11, 15, 16 ×3) | **R-1:** the manuscript has 23 pages, not 25. "lack ... any role for the people affected (audiences)" narrowed to p. 16 (no audience feedback or engagement on AI use). P. 11 shows 15 guidelines addressed to external audiences | corrected |
| benshahar2016simplification | `RD/benshahar2016simplification/openalex.json` | 0 / 0 (abstract only; the 3 paraphrases match) | V-1's OVERSTATED wording applied after R-1 checked the benshahar2011failure card (its pp. 742-743 sentence) and Luzak p. 322. R-1 also dropped "contests ... the reader-side remedy" and "leaving product regulation open", which neither source states | corrected |
| bowen1986analyzing | `RD/bowen1986analyzing/a.pdf` | 7 / 7 (pp. 158 ×3, 159, 161 ×2, 162) | **R-1:** states "declined to require" user testing → "were reluctant to require" (p. 158). The note now records that the peer-review self-description comes from the drafter's log, and that the saved OJS page shows only a "Peer-review Process" link | corrected |
| cjeu2014kasler | `RD/cjeu2014kasler/judgment.html` | 9 / 9 (paras. 40, 68, 69, 71-74) | None. Paras. 67-69 and 71-75 read whole. "burden" has 0 hits in the whole judgment, recorded in the note | true |
| cjeu2015vanhove | `RD/cjeu2015vanhove/judgment.html` | 11 / 11 (paras. 31, 43, 45, 47, 48, 50; facts) | **R-1:** the Summary said "the word 'activity'" was extremely broad and vague. Para. 45 says this of the expression "activity, paid or otherwise". R-1 also added the Court's own hedge on para. 48 ("could be also relevant") | corrected |
| eu1993unfair | `RD/eu1993unfair/dir93_13.html` | 8 / 8 (Arts. 4(2), 5 ×2, 7(1), 7(2), Annex 1(i); recital 20, counted) | V-1 FIX confirmed. **R-1:** the Annex 1(i) paraphrase now carries "irrevocably" and "becoming acquainted" in place of "read" | corrected |
| eynon2020becoming | `RF/eynon2020becoming/eynon2020becoming.pdf` | 11 / 11 (pp. 146, 147 ×2, 148 ×2, 149, 150, 156, 158 ×2, 159) | None. Thirty interviews (p. 146), the DCMS and BIS priorities (p. 150), IT-sector partners (p. 149) and the 2017 training right (p. 148) all check | true |
| huhta2026constituting | `RF/huhta2026constituting/huhta2026constituting.pdf` | 8 / 8 (pp. 1, 3, 9 ×2, 14, 15 ×3) | **R-1:** the four legitimation declarations are not in the abstract. They are in Table 1 (p. 7), and the locator now says so. 27% (p. 15) and "employer branding" (p. 16) check. No inter-coder figure | corrected |
| jacquet2026plain | `RD/jacquet2026plain/a.html` (text from `__NEXT_DATA__`) | 8 / 8 (abstract; §§1, 4.2.2, 5, 5.1 ×3) | **R-1:** (1) the NZ repeal bill rests on two grounds, not one (n. 89). (2) "argue ... not an autonomous right" → "not recognized as an autonomous (human) right", with an argument that it helps make existing rights effective (abstract; §6 dropped as a locator). (3) The comparison that makes Directive 93/13 the "stronger case" is labelled as the drafter's | corrected |
| keep2010moving | `RF/keep2010moving/abstract_openalex.txt` | 0 / 0 (abstract only) | V-1's OVERSTATED wording applied. **R-1, per the lead (abstract wording only):** the Summary now follows the abstract ("frequently incommensurate with the scale ...", "particularly in England ... seeks to close off"). "In its classic form" and "not because they misunderstand competence" are dropped. The prediction and its AI extension are labelled as the drafter's, and the Bearing is marked abstract-only | corrected |
| luzak2023abc | `RD/luzak2023abc/a.pdf` | 8 / 8 (pp. 309, 320, 321, 322, 324, 326 ×2, plus a repeated phrase) | V-1 FIX (n. 2 on p. 324) confirmed on PDF p. 18. No further change. N = 835, B1, 41-162%, 14-21%, 74% and the drinking glasses all check | corrected |
| martinez2024so | `RD/martinez2024so/preprint.pdf` | 3 / 3 (pp. 1 ×2, 5) | **R-1:** the every-year comparison with the four genres is the descriptive result on p. 5, shown in Figure 1 (p. 2), not Table 2. 68,031,729 + 157,867,450 = 225,899,179 (computed; matches) | corrected |
| masson1994comprehension | `RD/masson1994comprehension/crossref.json` | 0 / 0 (abstract only; the 4 paraphrases match) | **R-1:** "the classic rival" → "a rival". The step to regulating the product's substance is labelled as the drafter's inference | corrected |
| pi2026push | `RF/pi2026push/pi2026push.pdf` (arXiv v1) | 8 / 8 (pp. 2, 3 ×2, 8, 10, 11 ×3) | **R-1:** (1) the Summary listed four of the six response strategies (§§4.2.1-4.2.6) and now lists all six. (2) "These are people who understood the system ... competence was present" and "not on the contesters' skill" are not in the paper, which does not measure competence and reports intentional opacity used against contesters (p. 10). These are replaced by the contester categories (pp. 6-7) and the authors' outcome factors (pp. 3, 10-11). The Slot 5.3 support is marked weak | corrected |
| radu2021steering | `RF/radu2021steering/radu2021steering.pdf` | 10 / 10 (pp. 178 ×2, 186 ×3, 190 ×4, 191) | **R-1:** (1) the word "generally" is restored to the one-third claim (p. 186). (2) "Before generative AI and before the AI Act" is not from the source. It is replaced by the article's cut-off, strategies "released by February 2019" in English or official English translation (p. 184) | corrected |
| tallberg2024ai | `RF/tallberg2024ai/tallberg2024ai.pdf` | 6 / 6 (pp. 218 ×2, 224, 225, 226, 229) | V-1 FIX confirmed. V-1's OVERSTATED wording applied with an added locator: the index is "the unweighted mean" of F39-44 (p. 227). **R-1, per the lead:** the stringency finding is stated as a composite-index result, and the card says no item-level result for record (F40), control (F43) or recourse (F44) was read. The Summary had listed four of six items and now lists all six. The key-fact quotation is extended to begin at F39 (exact). The interest prediction is labelled as the drafter's. The F3/F5 support is narrowed to business respondents on the composite | corrected |
| vanboom2016if | `RD/vanboom2016if/a.pdf` | 8 / 8 (pp. 191, 192 ×3, 193, 195 ×2, 196) | V-1 FIX confirmed. **R-1:** "1,542 Dutch drivers" → "Dutch citizens, all holding a driving licence" (p. 191). Self-report comprehension (α = .91, p. 193) and no direct effect on conflict behaviour (p. 195) check | corrected |
| wheelahan2022challenging | `RF/wheelahan2022challenging/abstract_openalex.txt` | 1 / 1 (abstract) | None | true |
| *weitzenboeck2001electronic (RG; outside the 19)* | `RG/weitzenboeck2001electronic/abstract_openalex.txt` | 0 source quotations | Read after R-2 had finished it (R-2 had already removed the binding claim). **R-1, per the lead:** "limited legal personality" → the abstract's "some degree of legal personality". "Peer-reviewed law journal; old (2001) and pre-LLM" → "Published 2001". Bearing "possible counter, unverified" → "none established on DRAFT_v9 ll. 789-791", because the abstract says nothing about an agent's act outside the user's settings | corrected (R-2's value kept) |

## Tally

| verified | Count | Cards |
|---|---|---|
| true | 3 | cjeu2014kasler; eynon2020becoming; wheelahan2022challenging |
| corrected | 16 | bareis2021talking; becker2025policies; benshahar2016simplification; bowen1986analyzing; cjeu2015vanhove; eu1993unfair; huhta2026constituting; jacquet2026plain; keep2010moving; luzak2023abc; martinez2024so; masson1994comprehension; pi2026push; radu2021steering; tallberg2024ai; vanboom2016if |
| rejected | 0 | none |

Outside the 19: weitzenboeck2001electronic is `corrected` (R-2 and R-1).

## Bearing changes

- **No RD or RF card changed direction.** Four keep their direction with narrower grounds. keep2010moving still
  contests, now on abstract wording only. tallberg2024ai still contests (why), and its F3/F5 support is weak and
  rests on the composite index. pi2026push still supports Slot 5.3, weakly, since competence is not measured.
  benshahar2016simplification still contests R2, on simplification only.
- **weitzenboeck2001electronic changed direction:** counter (drafter) → possible counter, unverified (R-2) → none
  established on DRAFT_v9 ll. 789-791 (R-1).

## Notes for the lead

- **Overlap with R-2.** weitzenboeck2001electronic is `facet: RG`, which STATUS.md assigns to R-2. Your brief named it
  for R-1. R-2 was editing it while R-1 read: the file changed size mid-read. R-1 waited until R-2's "Read by R-2" note
  and `verified: corrected` were on the card before making the three edits above, and left R-2's Busch and Riedl
  sentence as R-2 wrote it. R-2's note still records its own "possible counter" Bearing. R-1's note below it supersedes
  that.
- **Cross-card claims rest on other cards.** These were read on the other card, not in its source: bareis (oleart2026why
  p. 11), benshahar (benshahar2011failure pp. 742-743). The oleart link runs both ways on that card, so the "rival
  versus cause" question in Slot 5.4 is not settled by Bareis.
- **Drafters' predictions.** Every RF card's "distinguishing prediction" is the drafter's. They are now labelled where
  they could be read as the source's (keep, tallberg, masson, jacquet). bareis, becker, huhta, radu and wheelahan
  frame theirs under "What it gives RF", which marks them as analysis.
- **Still UNVERIFIED after this read.** All quotations on becker (manuscript), martinez (preprint) and pi (arXiv v1)
  against the versions of record. Everything beyond the abstract for benshahar, keep, masson, wheelahan and
  weitzenboeck. Tallberg's item-level results (online appendix). Duffy and Kabance 1982 (secondary, via Bowen). The
  NZ and US statutes cited through Jacquet. Visible Language's peer-review statement (about page not saved).
- **Conflict with the repo CLAUDE.md.** It asks every session to branch, commit and push. The brief and Roger's global
  rule say no git. R-1 followed the brief and ran no git command.
