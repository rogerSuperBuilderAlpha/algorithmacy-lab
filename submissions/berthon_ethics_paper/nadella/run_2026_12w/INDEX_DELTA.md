# run_2026_12w index delta (lead, 5 Dec 2026)

- Promoted: all 52 cards after VERIFY_W-1 and VERIFY_W-2 (34 `true`, 18 `corrected`, 0 rejected), copied with `cp -p` into `literature/cards/run_2026_12w/`; 52 of 52 copies match the originals' sha256. Pre-copy check: no filename, citekey or DOI collision with any existing card.
- Scripts (`python3 -I literature/<script>`, from `berthon_ethics_paper/`):

| script | before | after | exit |
|---|---|---|---|
| build_cards_index | 1027 | 1079 | 0 |
| dedup_report | 50 clusters | 51 clusters | 0 |
| no_card_report | cited 134 carded 58 no-card 76 copied 41 | unchanged | 0 |
| merge_bibs --check | stale (exit 1) | stale (exit 1), pre-existing; not run in write mode | 1 |

- New duplicate cluster #1 (title+year): `run_2026_12/aft2026ai` (Academy–Microsoft agreement) and `run_2026_12w/aft2026anthropic` (Academy–Anthropic agreement). Different documents with the same standard title; a false match. Kept both.
- Note on aft2026anthropic: the AFT file is named `Final_Signed_Anthropic_Agreeemnt_102226.pdf`, but its signature page shows Anthropic's block blank and the DocuSign certificate reads "Status: Sent", "Signatures: 1" (VERIFY_W-1). The AFT release reports that Anthropic "has adopted" the standards (Sparks, VERIFY_W-2). v11 says only what the page shows: the posted copy carries the academy's signature alone.
- sha256: CARD_INDEX 56efc129… → 75c1ee82…; DUPLICATES a0b0a96f… → 724f47da…; NO_CARD and references.bib unchanged.
- Not done: no BibTeX block appended for the 12w cards.
