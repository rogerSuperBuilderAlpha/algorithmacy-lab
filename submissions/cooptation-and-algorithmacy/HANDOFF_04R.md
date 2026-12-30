# Handoff 04R: cooptation and algorithmacy

Stage 4R, revision round 2 by the Research Writer. Mode: essay. Effort: full. Written Saturday, December 26, 2026 (ET). I have not audited my own revision.

## Files and hashes

| File | SHA-256 |
|---|---|
| `04_MANUSCRIPT_REV2.md` | `6bc036e20b031b66059edf43dc27c3b1248841db102e11f0971c30d2789060cc` |
| `06_FINAL.md` (untouched) | `c921b138430044e8c79f1b2dda8e86db5dc86598055c520fe9c1665d9c42cf17` |
| `04_MANUSCRIPT_REV1.md` (untouched) | `c921b138430044e8c79f1b2dda8e86db5dc86598055c520fe9c1665d9c42cf17` |
| `04_MANUSCRIPT.md` (untouched) | `5f7d9d43007a4b5a06122774d131c751cabea6a6b5cd9e7ea648c8a3d6c47f36` |

## Checks on REV2

| Check | Result |
|---|---|
| Words | 11,515 in the file (06_FINAL: 9,520). 10,478 before the references heading; 990 in the reference entries. |
| Parity | 51 references, 51 cited, one to one. 115 citation parentheticals. Secondary citations (Nozick 1969, Pettit 1997) have no entry of their own. |
| Order and placement | References and multi-work parentheses in order. 0 narrative and 0 mid-sentence citations. |
| Lab entries | 2026a to 2026e in title order, all pinned to commit cca0dd17. |
| Quotations | 82 spans, 0 unmatched. 76 match saved source text or the film files. Six match only an earlier stage record: "just take the cash" (twice), Scanlon p. 17, Raz pp. 377-378, Selznick's definition on p. 13, and Holdo's "mutually assured autonomy". |
| clean_prose.py --inspect | 0 flags |
| Dashes, body bold, editorial "we" | 0 dashes; bold only on Keywords; "we" only inside quotations |
| Paragraphs | Mean 100 words. The lead (230 words) is unchanged. |

Script: `source-check/verify_rev2.py`. Quotation map: `source-check/quotes_rev2.json`.

## Disposition of every 03R revision

| 03R item | Status | What REV2 does |
|---|---|---|
| 5.1 L11, Selznick (1948) | APPLIED | Cited beside the 1949 book as the earlier statement. No content or page from 1948. |
| 5.1 L13, forward pointer | LEFT OUT (optional) | The single prior use note sits in Part III, as 03R allows. |
| 5.1 lead | KEPT | Unchanged. Thesis stands. |
| 5.2 L23 and L32, Bribery | APPLIED | Name kept. New short paragraph after Table 1 places offers, sales, wages, and bonuses in the same cell. |
| 5.2 L23, internal row clause | APPLIED (optional) | Standards already held versus a new horizon. |
| 5.2 L34, Aristotle | APPLIED | Rhetoric, Book I, ch. 2, 1356a. |
| 5.2 Grant | KEPT | Chapter pins only. |
| 5.3 L40, Raz | APPLIED | pp. 372-373 and pp. 377-378. Paragraph split. |
| 5.3 L40 and L48, classics | APPLIED | Gorgias 465a; Phaedrus 246d; Symposium 211c; Boethius I, Prose 1 and Prose 5; Beyond Good and Evil sec. 260; Genealogy I, sec. 2. |
| 5.3 L54, doubled No | APPLIED | "No. No, that's just data for you to... collate". |
| 5.4 L60, corrupt inducement clause | LEFT OUT (optional) | The new paragraph after Table 1 already says it. |
| 5.4 L62 and L72, Boethius | APPLIED | II, Prose 5 and I, Song 4. |
| 5.4 L66, Republic | APPLIED | 338c. |
| 5.4 L68, Ethics | APPLIED | III.1, 1110a. |
| 5.4 L70, Nozick (1969) | KEPT | Cited through S. Anderson (2023), sec. 2.3. |
| 5.5 L76, Ethics | APPLIED | III.1, 1110a. |
| 5.5 L80, Klenk and overt manipulation | APPLIED | New paragraph, hedged. Noggle is not named or quoted. |
| 5.5 L82, Steiner's conclusion | APPLIED | One sentence. Paragraph split. |
| 5.6 L92 | KEPT | No change required. |
| 5.7 L100 and L104, Selznick | APPLIED | 1948 named as the earlier statement at L104, on the strength of note 3 on p. 13 of the 1949 book. pp. 13-16 unchanged. |
| 5.8 L108 to L110 quotations | KEPT | Pins and spellings unchanged. |
| 5.8 L110, Vallas and Schor contrast | APPLIED | New paragraph, called a difference of emphasis, no page. |
| 5.8 L114, memos | APPLIED WITH A CHANGE | One memo stays, with its AI-drafted and awaiting-ruling disclosure. The labour process memo (old 2026b) is gone. See sign off item 5. |
| 5.9 L118, sale and bribery | APPLIED | Wording follows 03R. |
| 5.9 L120, Berman | APPLIED | Evidentiary theory, motive and evidence, Berman (1998). |
| 5.9 L122 and L124 | KEPT | Lindgren at abstract level; Nozick (1974, pp. 85-86). |
| 5.9 Wertheimer | LEFT OUT (optional) | The contrast stays in Nozick's terms. |
| 5.9 threatening buyer versus honest review | APPLIED | Placed in Braiding the Modes. No platform ban is stated. |
| 5.10 L145, n1 | APPLIED | "In Part I ... In this part I extend the term to arrangements". |
| 5.10 L145, Pettit bridge | APPLIED | Two new paragraphs with the limit stated. E. Anderson (2017) is a pointer only. |
| 5.10 Dubal | LEFT OUT (optional) | Not cited. |
| 5.10 L130 | KEPT | Three conditions unchanged. |
| 5.11 L149, downgrade anxiety | APPLIED, MOVED | Placed one paragraph on, with the other published evidence. Cited to p. 667 through Stark and Pais, p. 56, note 22. |
| 5.11 L153, Curchod | APPLIED | Corentin; 77 interviews, France and Belgium. |
| 5.11 L153, Rahman | APPLIED | p. 976 quotation; 98 interviews, 80 with freelancers. |
| 5.12 L157, n2 | NOT APPLIED | As 03R instructs. |
| 5.12 L161, Pettit clause | APPLIED (optional) | One clause. |
| 5.11 and 5.12 L163, Cameron | APPLIED | Engagement and deviance tactics. |
| 5.12 L167, Kellogg et al. | APPLIED (optional) | Title-level use of "contested terrain". The six Rs are not listed. |
| 5.12 L169 | KEPT | "basic operation", p. 5. The fourth logic question stays open. |
| 5.13 L173, n3 | APPLIED | Heading is "Oracy, Literacy, and Algorithmacy". |
| 5.13 L175, prior use note | APPLIED | Leese and Matzner (2016), conference presentation, no coinage claimed. |
| 5.13 L175, three definitions | KEPT | Word for word. |
| 5.13 L179, Zhu and Feldman | APPLIED | "largely reproduced", with the exception stated. |
| 5.13 L179, Ong | APPLIED | "drew on Walter Ong and Eric Havelock, among others". |
| 5.13 Dogruel et al. | APPLIED (optional) | Within the abstract. |
| 5.14 L185, Republic | APPLIED | 360b. |
| 5.14 L183, moving baseline and Pettit | APPLIED (optional) | Linked to retained terms. Paragraph split. |
| 5.14 L183, Becher and Benoliel | APPLIED | Quoted, located by Part I of the article. |
| 5.15 L195, careless influence clause | LEFT OUT (optional) | It would repeat the Klenk paragraph. |
| 5.16 L201, transparency | APPLIED | Ananny and Crawford; Burrell. Ends on the join staying in place. |
| 5.16 L203, Rahman for memo 2026b | APPLIED | p. 976. |
| 5.16 L203, Directive | APPLIED | Arts. 9(6), 10(5), 11, and 2(2). Labor platforms only; an analogy for sellers. Adoption dates and Art. 18 are left out for length. |
| 5.16 L219, Table 3 | APPLIED (optional) | Art. 9(6) added to the remedy row. |
| 5.17 L226, n4 | APPLIED | Results file after sentence two; synthesis after sentence three. |
| 5.17 40 percent flip rate and H11 | APPLIED | New paragraph. It says that the rate concerns the field protocol's mock cases and was not computed for the 50 cells. |
| 5.17 L232, cooption versus cooptation | APPLIED | Said once. |
| 5.17 figures | KEPT | summary.json figures and 11 of 32. |
| 5.18 L236, verdict identity | APPLIED | "in its models" added. |
| 5.18 L238, brief search | KEPT | Caution unchanged. |
| 5.18 L238, first open question | APPLIED (optional) | Becher and Benoliel. No Radin. Shipt Calculator left out. |
| 5.19 Conclusion | APPLIED | One sentence on the bridge, one on the scope gap. |
| 5.19 Note on Sources | APPLIED | Rahman and Cameron as full articles; new abstract-level works, unread pointers, and classical citation practice stated. |
| 5.19 References | APPLIED | 13 added, 1 removed, 9 classical entries re-dated. |
| 5.19 L250, review placeholder | KEPT | Still Roger's to fill. |

## DO NOT ADOPT guard

A string scan for the guard table's claims, pages, and names found no adopted claim. The three hits were harmless: Uber drivers in Stark and Pais (2020, p. 51), which was already in the final; the statement that the Boolean study makes no claim about consciousness; and "n.d." for the undated film transcript. I also read every changed paragraph against the table. None of the 14 REFUTED, 8 PAYWALL BLOCKED, or 15 UNRESOLVED claims is adopted. Of the METADATA ONLY works, Selznick (1948) is used for its publication record and E. Anderson (2017) as a pointer. No finding is attributed to either.

## Corrections to upstream wording

- Stage 2R and 03R speak of Pettit's "kind master". The Stanford entry's text says "generally well-meaning master", so REV2 says "well-meaning master".
- 03R's flip rate comes from the lab's field protocol and does not describe the phase diagram study. REV2 says so.

## Sign off items for Roger

1. Keep "Bribery" as the mode name, or relabel the cell "Inducements" (Default 1).
2. Keep or cut the Boolean section, now with its disclosures (Default 2).
3. Nozick (1969) stays cited through S. Anderson unless he reads the essay (Default 3).
4. Venue stays his Substack and PR #1899 (Default 4). Nothing was posted.
5. Memo "Co-optation as control" is no longer cited, because Rahman (2021, p. 976) now carries its point. 03R said not to delete the memo disclosure without him, so he should confirm. The "Governed without a seat" memo is still cited and awaits his ruling.
6. E. Anderson (2017) and Selznick (1948) are cited unread, and the Note says so. Drop the first if he prefers.
7. Confirm Raz pp. 372-373 and 377-378 on his own copy.
8. Classical works now use original and edition dates, such as (Plato, ca. 380 B.C.E./1999a, 465a). Edition years are those of the online texts. Ancient dates are approximate, and "ca. 525" for Boethius is my rounding of a disputed date.
9. Approve the wording of the prior use note on Leese and Matzner (2016).
10. The fourth logic question (H5) is still open.
11. The film was not viewed.
12. Title, and "Algorithmacy Lab" as author name for the lab files.
13. The AI statement still holds `[Roger to state his own review and changes]`.
