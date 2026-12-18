# RUN_REPORT — cmr-lib-2026-12 (18 Dec 2026)

Library and gap search for Hunt & Berthon's CMR piece. Start with `GAP_REPORT.md`; this file
records what the run did, its counts, and its limits.

## 1. What was built

| Item | Count | File |
|---|---|---|
| Works cited by the sent proposal and the outline | 61 distinct; 45 already carded in the lab, 16 new | `CITED_WORKS.md` |
| Facets / claims | 14 facets (F1–F13, G) / 12 claims (c1–c12) | `FACETS.md` |
| Keyword search (`search.py`) | 3,690 hits over 123 queries | `search/F*.jsonl`, `search/G.jsonl`, `SEARCH_LOG.md` |
| Agent searches S2A, S2B (snowball, venue pages) | 5,588 + 4,484 hits (4,484 + 3,535 unique) | `search/S2A*`, `search/S2B*` |
| All search records | 13,966 lines | `search/` |
| Triage | 70 approved new works, 22 upgrades, 134 pointer keys, ~165 set aside with reasons | `triage/DECISIONS.md` |
| Gap reports | 20 kill rounds + 3 stakes checks | `gaps/`, `GAP_LEDGER.md` |
| Cards | 91 (80 new, 11 upgrades of earlier lab cards) | `cards/`, `INDEX.md`, `TRACKER.tsv` |
| Pointers to other lab cards | 184 rows | `POINTERS.md` |
| Bibliography | 91 entries | `references.bib`, `REFERENCES_APA.md` |

**Cards by read depth:** full text 40, partial 14, abstract 32, metadata 5.
**By role:** contrast 42, support 33, anchor 9, data 5, method 2. **By status:** 7 cited by the
proposal, 84 candidates.

**Verification:** every card was checked by a verifier that did not write it (V1–V8). 38 verified
unchanged, 52 corrected, 1 unverifiable (`choi2026burnout`, CMR Insights, robots.txt). No correction
reversed a gap verdict; several sharpened the ledger (Gong's quotation is two sentences; Fang's
"monitoring" means AI monitoring workers; Song's "coordination time" is pull-request elapsed time).

**Hand-check by the lead** (`HAND_CHECK.md`): okhuysen2009, grote2026taming, grisold2025guardrails
(gap D); gong2026cognitive, stoiacovici2026trusted, zhang2026when (gap A); farach2026scaffolding,
leon2026governing, pisano2026dual (gap D3a). Absence claims were re-counted on the text layers.

## 2. Checks run (final state)

```
$ python3 -I tools/build_index.py --check
91 cards; 0 malformed; 0 stale outputs
$ python3 -I tools/check_dois.py
Cards with a DOI: 76. ok: 75. year differs: 0; TITLE MISMATCH: 0; NOT FOUND: 0; ERROR: 0. Cards with no DOI: 15.
(the one not "ok" is woolley2026generative: "ok (year convention)", volume year 2026 vs registered 2025)
$ python3 -I tools/quote_check.py
Verdicts: found 369, found-nospace 11, found-partial 12, no-quotes 37, no-text 4, not-found 31.
```
Every not-found and partial (6 cards) was traced by hand against a fresh `pdftotext -raw` layer: all are
found except two strings that are locator labels, not quotations ("in the text layer are written out as",
"Page N of 21"). The misses come from two-column interleaving (Kim; Högemann; Woolley), a copyright footer
splitting a sentence (Mukhopadhyay), and a "Downloaded from" stamp on every page of the Grisold PDF (all 23
Grisold quotations found once it is stripped). An earlier run flagged one thin-card quotation (Coqueret,
an abstract card quoting his French column); it was moved from Loci to Caution.
The four no-text cards were read through Consensus text layers not saved to disk (baygi, srivastava,
kazienko) or the Consensus copy of Fan; their verifiers re-ran Consensus where possible.

## 3. Agents

About 48 subagents: S1 facets, S2A/S2B search, 20 gap killers, 3 stakes checkers, S3 triage, 8 card
writers (6 batches, the Grisold upgrade, the D6 neighbours), 8 verifiers. Fable ran S1–S3 and the first gap rounds; it hit
its usage limit during carding (resets 23 Dec 2026, 2 pm ET), and every later stage ran on Opus 5.5, as
the standing fallback rule says. The first Fable writers left 3 cards, which the Opus writers checked and
kept.

## 4. Limits

- **Rate limits.** Rechecked 10:48 EST 18 Dec: OpenAlex and Semantic Scholar still return 429. OpenAlex's daily budget ran out early (reset about 05:11 EST, 19 Dec); Semantic
  Scholar returned 429s; Scholar Gateway refused access all day. Of the 3,690 keyword hits, Crossref gave
  2,411, arXiv 834, Semantic Scholar 240, OpenAlex 205; `SEARCH_LOG.md` has 256 rate-limit rows. **The
  facet queries should be rerun on OpenAlex and Semantic Scholar after the reset.** Agents compensated
  with Consensus, Europe PMC and web search.
- **Unread bodies that could move a verdict** (on `BROWSER_LIST.md`, Tier 1): Lu & Yan 2026 (*AMR*), Gera
  2026 (*IJOA*), Zhou & Liu 2026 (*IJHCI*), Jackson et al. 2026; for gap A, Han (*CHB* 186) and Yang et al.
  (*IJIM* 87); Bedard et al. (HBR) for the proposal's own figures.
- **D6 neighbours** (Bienefeld 2025; Reif & Cummings 2026; Pompei & Nonino 2026; Asgari et al. 2026;
  Hansen & Kvalheim 2026) and two late-search leads (Kao 2026; Kelly 2025) were carded by W8 and verified
  by V8; none fills gap D.
- **robots.txt.** cmr.berkeley.edu disallows Anthropic clients. Early gap agents read CMR Insights pages
  through a model-mediated fetch before this was caught; those pages have metadata cards only, and every
  quotation from them sits under Caution marked "hand-read required". Other slips, each logged by the agent
  and with nothing kept: 10 MIT SMR pages curled before robots.txt was read (deleted); one ScienceDirect
  request (403); one disallowed path on crowston.syr.edu; two api.osf.io requests; one alexandria.unisg.ch
  page (allowed path, HTML returned, deleted). **Roger to rule** on whether any CMR Insights page may be
  quoted at all.
- **Agents' own corrections.** A shared scratchpad script was overwritten by another agent mid-run; the
  verifier moved its scripts and redid the checks. A failed fetch overwrote one shared scratch file
  (`scratchpad/dl/grisold.pdf`) with a Cloudflare page; the card's copy is the KUPS PDF (sha256 90162c31…).
- **Keys renamed by the lead** to the volume year or correct byline: krzywdzinski2026how,
  trimboli2026structured, lu2026syncing, baygi2026generative, woolley2026generative, gittell2020impact.
- **Git.** Nothing committed or pushed. The repo's CLAUDE.md asks every session to branch, push and open
  a draft PR; Roger's global rule ("Commit or push only when asked") and the approved plan say not to. The
  branch `research/cmr-gap-2026-12` exists locally, based on `origin/contrib`; `submissions/cmr_algorithmacy/`
  is untracked.

## 5. Local-only files

`~/iit-playground/cmr_algorithmacy_local/`: `registry.tsv` (6,368 rows, 28 libraries), `pdfs/<key>/`
(records, open copies, provenance), `gap_sources/` (d2b, d5, d6), `run/` (briefs, batches),
`scratch_mirror/` (copy of the session scratchpad).
