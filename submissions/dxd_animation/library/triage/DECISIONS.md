# Fable's decisions on the triage files — run dxda-lib-2026-11

> **[Written by Claude (Fable), 2026-11-05.]** The approved list per facet, with the reasons where I
> departed from a triage file. S4 fetches from this file; S5 writes from it. Ceiling for the run: **60 new
> cards**, with the 17 upgrades outside it (Checkpoint A, ruling 3). The author holds no books (ruling 4), so
> every book anchor is a metadata card and a `BROWSER_LIST.md` row. Every identifier below is copied from a
> triage file, which recorded a Crossref, OpenAlex or Open Library record opened on 2026-11-05; nothing comes
> from memory. Where a triage file gave two routes, the one named first is the one S4 tries first.

## The count

The six triage files propose 62 new cards. Two works sit in two files: `shanahan2023role` (F3 #3 and G #2)
and `maeda2025anthropomorphism` (F1 #8 and G #1). Each is carded once with both facet tags, which gives 60.
`stark2024animation` is a cited work (CITED_WORKS row 23: no card, no registry row), the library's own anchor,
and its PDF and text layer are already in `~/iit-playground/dxd_animation_local/pdfs/stark2024animation/`. No
triage file lists it because FACETS treats it as "this library's own first card". It is a new card and it
counts, which makes 61. To hold the line at 60 I move **`miller1968response`** (F4 #7, the stretch slot its
own triage file named first to cut) to reserve: Shneiderman (1984) reviews the response-time line Miller
opened, and nothing in the outline rests on Miller. If the author rules at Checkpoint B that
`stark2024animation` sits outside the ceiling as a pre-existing anchor, Miller returns.

| Facet | Approved new | Listed under | Upgrades | Writer: opus / sonnet (new) |
|---|---|---|---|---|
| F1 | 9 | F1 (incl. `maeda2025anthropomorphism` [F1, G] and `stark2024animation` [F1, F3, G]) | 5 | 8 / 1 |
| F2 | 7 | F2 | 3 | 2 / 5 |
| F3 | 6 | F3 (incl. `shanahan2023role` [F3, G]) | 3 | 0 / 6 |
| F4 | 6 | F4 | 0 | 0 / 6 |
| F5 | 8 | F5 | 3 | 3 / 5 |
| F6 | 5 | F6 | 1 | 0 / 5 |
| F7 | 4 | F7 | 0 | 1 / 3 |
| F8 | 5 | F8 | 1 | 2 / 3 |
| F9 | 6 | F9 | 1 | 0 / 6 |
| F10 | 2 | F10 | 0 | 0 / 2 |
| G | 2 | G (the other two G cards are counted under F1 and F3) | 0 | 0 / 2 |
| **Total** | **60** | | **17** | **16 / 44** |

Upgrades: 6 opus, 11 sonnet. Run-wide: 77 cards, 22 opus, 55 sonnet.

**Writer rule (S5).** `opus` writes books, book chapters, dense theory, non-English text and the cards the
thesis rests on (Silvio, Ngai, Bukatman, Furniss, both Wertheimers, L. Stark 2024 and his 2025 sequel, Ananny
& Crawford, Payne/Bettman/Johnson and Bettman/Luce/Payne, Cholodenko, Hoerl, Norman 1986, Sheridan, Chiou &
Lee, Epley et al.). `sonnet` writes full-text open journal and proceedings articles. A metadata card is short
whichever model writes it; the model is set by the work, so that the same writer takes the card up to full
text when a browser copy arrives.

## Swaps proposed by the triage agents

| Facet | Proposal | Ruling | Reason |
|---|---|---|---|
| F5 | Lichtenstein & Slovic 2006, Klein 1993, Klein 1998 → reserve; add `chen2026do`, `subramonyam2024bridging`, `simonson2008will` | **Approved** | The author holds no books, so all three would be metadata cards saying only that the work exists. Bettman et al. 1998 is reprinted as ch. 17 of Lichtenstein & Slovic (10.1017/cbo9780511618031.018), so the collection's claim is carded through the article. Lipshitz et al. 2001 (open) carries recognition-primed decision, and `kahneman2009conditions` (dxdfound, full) carries Klein's own words. The three additions give F5 what it lacked: a chatbot measured at goal formation (Chen), Norman's gulfs carried into LLM prompting (Subramonyam), and the contrast that preferences may be inherent (Simonson). All three Klein/Lichtenstein records stay confirmed in reserve. |
| F3 | Holtgraves et al. 2007 and Turkle 1984 → reserve | **Approved** | Holtgraves has no abstract on any service and is closed, so it could only be a metadata card; Appel et al. 2012 (open) tests the same cue-versus-agency question. Turkle is a book. Natale 2019, Shanahan 2023, Gambino 2020 and Abercrombie 2023 fill the ELIZA, persona and contrast slots with open text. |
| F7–F8 | Hollnagel & Woods 2005 → reserve | **Approved** | FACETS's "still two parties" is unread, and a metadata card cannot test it. `klein2004ten`, `klein2005common` and `christoffersenwoods2002` (full-text pointers) carry joint activity. Endsley 2017 (held PDF) takes the slot and states the dyad from inside HF. |
| F2 | Cutting 2005 → reserve; `magliano2011impact` takes the slot | **Approved** | The chapter has no record (S3 rule 2), and Magliano & Zacks 2011 (open, PMC) joins §4.2's (a) continuity editing and (b) event segmentation in one paper. Cutting stays in reserve on the volume record (OL18489457W). |
| F1 | Sifianos 1995 stays in reserve | **Approved, with a probe** | No record on Crossref, OpenAlex or Open Library, so it cannot be carded (S3 rule 2). The McLaren line in §4.1 now has no confirmed source except Furniss 2008 (closed). S4 fetches the open reserve `century2022norman` (10.7551/mitpress/10818.003.0005, CC BY-NC-ND) and reports whether its text quotes "movements that are drawn" with a source; promotion is the author's call at Checkpoint B (finding e). |
| F4 | `miller1968response` → reserve (my cut, see above) | **Decided here** | Holds the ceiling at 60 with `stark2024animation` counted. |
| F7 | `ananny2018seeing` takes one of F7's three slots as a new full-read card | **Approved** | FACETS planned a pointer, but all seven lab cards are abstract or metadata and OUTLINE §3.2 and §5 lean on it. The key already exists in four libraries; the new card declares them under `prior_cards` (README, "Keys"). |
| G | 4 new (one past FACETS's stretch) | **Approved at 2 listed + 2 shared** | Maeda & L. Stark and Shanahan are counted under F1 and F3; Jones 2026 and Siskind et al. 2024 are G's own. The run stays at 60. |

Keys as the triage files set them (`natale2019if`, `appel2012does`, `schwan2000do`, `chen2026do`,
`maier2022no`, `gonzalez1996does`, `jachimowicz2019when`, `schneider2018digital`): approved. README's key
rule skips articles only; S5 does not rename.

## F1 — approved (9), from `triage/F1-F2.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `stark2024animation` | full_text, held: `dxd_animation_local/pdfs/stark2024animation/` (PDF + text layer, provenance.txt); 10.1145/3630106.3658995 | **in**, anchor, c4, c6, c7; `facets: [F1, F3, G]`. The library's first card; the loci CHECK already names (pp. 1663, 1664, 1667, 1668) are re-read from the held copy, not copied from CHECK. | opus |
| `silvio2010animation` | abstract (Crossref carries one); 10.1111/j.1548-1395.2010.01078.x → BROWSER_LIST (Wiley) | **in**, anchor, c4, c7. The projection/introjection contrast and "hard to separate" (CHECK F4). Full text when the browser copy arrives. | opus |
| `silvio2019puppets` | metadata; 10.1515/9780824880989, OL21338441W → BROWSER_LIST (p. 52) | **in**, anchor, c4, c7. The definition Stark quotes (CHECK F3). The card records that the paper's quotation comes through Stark 2024 p. 1664 until p. 52 is seen; checks the second-author question on the title page. | opus |
| `ngai2004animatedness` | metadata; 10.4159/9780674041523-003 → BROWSER_LIST (pp. 89–125) | **in**, support, c7, `load: exists` until read. The author approved it as an F1 anchor; the card keeps the citation honest by saying no text was read. | opus |
| `bukatman2012poetics` | metadata; 10.1525/9780520951501, OL21528072W → BROWSER_LIST | **in**, support, c7, `load: exists` until read. Same rule as Ngai. | opus |
| `furniss2008art` | metadata; OL25196771W (2008), OL767180W (1998) → BROWSER_LIST (the McLaren page) | **in**, support, c5. The only recorded route to McLaren's definition (CHECK F1). Key becomes `furniss1998art` if the 1998 edition is the one seen. | opus |
| `cholodenko2014first` | full_text, open (bronze): Duke chapter PDF; 10.1215/9780822376811-007; fallback De Gruyter 10.1515/9781478091950-008 | **in**, support, c5, c7. F1's open text of animation theory; claims follow the read. | opus |
| `ruddell2008from` | full_text, open (Brunel repository, version to be recorded); 10.1177/1746847708091890 | **in**, support, c5, c8. Gives limited animation an open text while Lamarre stays closed. | sonnet |
| `maeda2025anthropomorphism` | full_text, open (AAAI OJS); 10.1609/aies.v8i2.36664 | **in**, contrast, c4, c6, c7, c9; `facets: [F1, G]`. The closest prior (G verdict) and the plural-animator challenge to §4.3. Caution separates it from `stark2024animation` and from D. Stark (CHECK F8). | opus |

Reserve: `sifianos1995definition` (library request only; no record), `century2022norman` (open; S4 probes it
for McLaren's wording), `cholodenko1991illusion`, `starosielski2011movements`, `gunning2007moving`,
`hosseinishakib2019puppet`. Left out as the triage file lists.

## F2 — approved (7), from `triage/F1-F2.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `wertheimer2012experimental` | metadata; 10.7551/mitpress/9222.003.0003 (book 10.7551/mitpress/9222.001.0001) → BROWSER_LIST | **in**, anchor, c6. The English text to gloss the German against (README rule 7); the same writer takes the 1912 upgrade. Editor confirmed from the title page. | opus |
| `smith2012attentional` | abstract; 10.3167/proj.2012.060102 → BROWSER_LIST (Berghahn). Smith's 2006 Birkbeck thesis is background only, never quoted as the article | **in**, anchor, c6 | sonnet |
| `smith2008edit` | full_text, open (gold, CC BY); 10.16910/jemr.2.2.6 | **in**, support, c6 | sonnet |
| `schwan2000do` | full_text, held: `S/notebook_sources/C_experiment/Schwan et al 2000 …pdf` (copy with provenance.txt); 10.3758/bf03213801; fallback Springer PDF | **in**, support, c6 | sonnet |
| `magliano2011impact` | full_text, open (PMC 3208769); 10.1111/j.1551-6709.2011.01202.x | **in**, support, c6 (replaces Cutting 2005) | sonnet |
| `hoerl2015seeing` | full_text, open (Wiley bronze); 10.1111/j.1468-0378.2012.00565.x; `registered_year: 2012` | **in**, contrast, c6. Finding (b). | opus |
| `steinman2000phi` | full_text, open (ScienceDirect bronze; BROWSER_LIST if walled); 10.1016/s0042-6989(00)00086-9 | **in**, contrast, c6. Finding (b). | sonnet |

Reserve: `hochberg1992film`, `cutting2005perceiving` (volume record only), `berliner2011illusion`,
`zacks2010brains` (open), `langkjaer2023matching`, `galifret2006visual`, `sekuler1996motion` (the DOI the old
Wertheimer card mistook; the browser session for the MIT volume can take its chapter too),
`anderson1996reality`.

## F3 — approved (6), from `triage/F3-F4.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `weizenbaum1966eliza` | full_text, open (ACM bronze; BROWSER_LIST if refused); 10.1145/365153.365168 | **in**, anchor, c4, c6. The card names which object it read (1966 or the 1983 reprint 10.1145/357980.357991). | sonnet |
| `natale2019if` | full_text, open (author draft, Turin IRIS; version of record closed); 10.1177/1461444818804980; `registered_year: 2018` | **in**, support, c4, c6 | sonnet |
| `shanahan2023role` | full_text, open (Nature bronze); 10.1038/s41586-023-06647-8 | **in**, contrast, c4, c7, c9; `facets: [F3, G]`. The rival role-play frame. | sonnet |
| `appel2012does` | full_text, open (gold, CC BY); 10.1155/2012/324694 | **in**, support, c6 (replaces Holtgraves) | sonnet |
| `gambino2020building` | full_text, open (diamond); 10.30658/hmc.1.5 | **in**, contrast, c6 | sonnet |
| `abercrombie2023mirages` | full_text, open (ACL, CC BY); 10.18653/v1/2023.emnlp-main.290 | **in**, contrast, c4, c8. Kept: F3's stretch slot is cheaper than Miller's and §5 needs the "damp the character" position stated. | sonnet |

Reserve: `holtgraves2007perceiving`, `turkle1984second`, `ciston2026inventing` (open), `placani2024anthropomorphism`
(open), `peter2025benefits` (open), `maeda2024when` (open; also G R2), `riehm2026interpersonal` (open),
`lombard2021social` (open), `johnson2004experience`.

## F4 — approved (6), from `triage/F3-F4.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `gnewuch2022opposing` | full_text, held: `S/notebook_sources/A1_review_agents_streams/Gnewuch et al 2022 …pdf` (EconStor published version, sha256 f7fea1e4…); 10.1007/s12599-022-00755-x | **in**, anchor, c5. Caution: OUTLINE §4.1 and CITED_WORKS row 31 call it "Typing delays in chatbots", the file's name, not the title. | sonnet |
| `tan2026impact` | full_text, held text (arXiv 2604.06183v1, sha256 98931690…); 10.1145/3772318.3790716; S4 tries the ACM CC BY version | **in**, contrast, c5, c6 | sonnet |
| `anderl2024conversational` | full_text, held text (PMC11272919, sha256 63705927…); 10.1038/s41598-024-67829-6 | **in**, support, c5, c6. Card says the dynamic condition was recorded screencasts. | sonnet |
| `bhat2025dynamic` | full_text, held PDF (sha256 714377dc…); 10.1145/3708359.3712131 | **in**, support, c4, c5 | sonnet |
| `gnewuch2018faster` | full_text if AIS opens (aisel.aisnet.org/ecis2018_rp/113; Newcastle handle 1959.13/1404369), else metadata; OpenAlex W2906833531, no DOI | **in**, contrast, c5, c6. FACETS decision 7's condition is met. Venue cited as ECIS 2018 from the object. | sonnet |
| `shneiderman1984response` | full_text, open (ACM bronze; BROWSER_LIST if refused); 10.1145/2514.2517 | **in**, anchor, c5. The HF baseline. | sonnet |

Reserve: `miller1968response` (10.1145/1476589.1476628; returns if the ceiling allows), `mackenzie1993lag`,
`gnewuch2018chatbot` (open; swap for Miller if §4.1 discusses the indicator itself), `kim2026seconds`,
`zhang2024explaining`, `zhou2025thoughtful`, `abbas2021making`, `wang2026more`, `lew2018interactivity`,
`mitsuno2026non`. Xie et al. 2024 (WaitGPT) is handed to F8 as a lead, not carded.

## F5 — approved (8), from `triage/F5-F6.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `payne1992behavioral` | metadata (no abstract on OpenAlex); 10.1146/annurev.ps.43.020192.000511 → BROWSER_LIST | **in**, anchor, c1. Annual Reviews sits behind nearly every university login, so the browser copy is likely. | opus |
| `bettman1998constructive` | abstract; 10.1086/209535 → BROWSER_LIST | **in**, anchor, c1, c2. Caution names the 2006 reprint chapter. | opus |
| `lipshitz2001taking` | full_text, open (green, UCF STARS record 8094; S4 confirms a PDF is attached; CiteSeerX second); 10.1002/bdm.381 | **in**, support, c1, c2. Carries RPD for the reserve Klein works. | sonnet |
| `norman1986cognitive` | abstract; 10.1201/9780367807320-3 → BROWSER_LIST (ch. 3, pp. 31–62) | **in**, anchor, c1 | opus |
| `chen2026do` | abstract; 10.1002/mar.70189 → BROWSER_LIST | **in**, anchor, c1 | sonnet |
| `subramonyam2024bridging` | full_text, open (arXiv 2309.14459); 10.1145/3613904.3642754 | **in**, support, c1, c2 | sonnet |
| `saracay2026beyond` | full_text, open (arXiv 2606.30863); 10.48550/arxiv.2606.30863, W7166830829, `type: preprint` | **in**, support, c1. Kept over Miller: "agents assume an expert user with well-formed preferences" is c1's claim in agent terms and no other card carries it. | sonnet |
| `simonson2008will` | full_text, open (SSRN; BROWSER_LIST if blocked); 10.1016/j.jcps.2008.04.002 | **in**, contrast, c1 | sonnet |

Reserve: `klein1998sources`, `klein2010rapid`, `klein1993recognition` (W1623168575), `lichtenstein2006construction`
(the overview chapter 10.1017/cbo9780511618031.002 if a slot opens), `warren2011values` (open). Pointers:
`haublmurray2003` (research, abstract only; an upgrade for that library, not a card here),
`kahneman2009conditions`.

## F6 — approved (5), from `triage/F5-F6.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `weinmann2016digital` | full_text, open (Springer hybrid; BROWSER_LIST if walled again); 10.1007/s12599-016-0453-1 | **in**, anchor, c1. CHECK F6. | sonnet |
| `schneider2018digital` | full_text, open (ACM hybrid; BROWSER_LIST if 403 again); 10.1145/3213765 | **in**, anchor, c1. Key avoids the registry homonym `schneider2018`. | sonnet |
| `jachimowicz2019when` | full_text, open (Cambridge Core hybrid); 10.1017/bpp.2018.43 | **in**, anchor, c1. CHECK F5's evidence; the *d* = 0.68 and 58 studies are re-read from the card's own copy. | sonnet |
| `shi2026siren` | full_text, open (ACM hybrid); 10.1145/3772318.3791149 | **in**, support, c1 | sonnet |
| `maier2022no` | full_text, open (PNAS hybrid; UvA-DARE CC BY copy as fallback); 10.1073/pnas.2200300119 | **in**, contrast, c1. Pairs with the pointer `mertens2022effectiveness` (dxdfound, full; cite the 2022 correction's figures). | sonnet |

Reserve: `szaszi2022no` (open), `dellavigna2022rcts`, `ersoy2026investigating` (open), `ilyankou2026scenic`
(open), `caraban2019ways`, `jesse2021digital` (open). Pointer added for POINTERS.md: `mertens2022effectiveness`.

## F7 — approved (4), from `triage/F7-F8.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `ananny2018seeing` | full_text only via the browser (SAGE; no OA copy on OpenAlex or Unpaywall), else abstract; 10.1177/1461444816676645; `registered_year: 2016`; `prior_cards` lists the seven lab cards the triage file names | **in**, anchor, c3, c8. Finding (d). | opus |
| `flyverbom2016transparency` | full_text, open (IJoC diamond); OpenAlex W2908084374, no DOI | **in**, support, c3, c8. Not `flyverbometal2016` (research). | sonnet |
| `siles2019mutual` | full_text, open (OUP bronze; UCR handle 10669/79031 as fallback); 10.1093/ccc/tcz025 | **in**, contrast, c3, c6 | sonnet |
| `hollanek2023ai` | full_text, open (Springer CC BY; Cambridge Apollo fallback); 10.1007/s00146-020-01110-y; `registered_year: 2020` | **in**, support, c8, c3 | sonnet |

Reserve: `felzmann2019transparency` (open), `nguyen2022transparency` (open), `devrio2022toward` (open),
`gillespie2010politics` (an upgrade only if §3.2 defines "platform"; open green copy). Pointers for
POINTERS.md as the triage file lists (seamful design, folk theories, Pasquale as exists-only).

## F8 — approved (5), from `triage/F7-F8.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `sheridan2002humans` | metadata; OL4274945W (editions OL7613807M Wiley, OL9392247M HFES) → BROWSER_LIST | **in**, contrast, c3, `load: exists`. With §3.2 softened, the dyad is cited from `parasuraman2000types` (full) and Endsley 2017 (held); Sheridan stands as the standard reference only until read. | opus |
| `cameron2024social` | full_text, open (Springer CC BY; PMC11842407); 10.1007/s12369-023-01048-3; `registered_year: 2023` | **in**, contrast, c3, c7, c9. Finding (a). Not Lindsey D. Cameron. | sonnet |
| `stanton2006distributed` | full_text, open (Brunel submitted version; journal pagination noted where shown); 10.1080/00140130600612762 | **in**, contrast, c3, c7. Finding (a). | sonnet |
| `chiou2023trusting` | full_text only via the browser (SAGE), else abstract; 10.1177/00187208211009995; `registered_year: 2021` | **in**, contrast, c3, c7. Finding (a). | opus |
| `endsley2017from` | full_text, held: `S/notebook_sources/B_theory/Endsley 2017 - From here to autonomy.pdf` (copy with provenance.txt; S4 checks it is the version of record); 10.1177/0018720816681350; `registered_year: 2016` | **in**, support, c3 (replaces Hollnagel & Woods). Subtitle from the title page only. | sonnet |

Reserve: `hollnagel2005joint`, `afgiansyah2026ai` (open), `natale2021communicating` (open), `johnson2014coactive`
(open), `janssen2019history` (open), `mcneese2018teaming`, `miller2007designing`. Pointer to add to
POINTERS.md: `hohenstein2020ai` (monograph, full; FACETS omits it).

## F9 — approved (6), from `triage/F9-F10.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `chevalier2016animations` | full_text, open (HAL hal-01322962); 10.1145/2909132.2909255 | **in**, anchor, c8. CHECK F11: interface roles, not the animator's craft. | sonnet |
| `heer2007animated` | abstract; 10.1109/tvcg.2007.70539 → BROWSER_LIST | **in**, support, c8 | sonnet |
| `dragicevic2011temporal` | full_text, open (HAL inria-00556177); 10.1145/1978942.1979233 | **in**, support, c8, c5. Caution: FACETS lists "Chevalier" where the record has Elmqvist. | sonnet |
| `may2003using` | full_text, open (White Rose eprint 470); 10.1207/s15327051hci1804_1 | **in**, support, c8, c5 | sonnet |
| `gonzalez1996does` | abstract; 10.1145/238386.238396 → BROWSER_LIST | **in**, support, c8, c9 (replaces Baecker & Small, which has no chapter record). The card keeps "animation" (moving imagery in a DSS) apart from the character sense. | sonnet |
| `ash2018digital` | full_text, open (Durham accepted manuscript); 10.1177/0263775818767426 | **in**, contrast, c8, c1 | sonnet |

Reserve: `baecker1990animation` (volume OL25220275W; metadata card possible if the author wants the origin
cited directly), `huhtala2010animated`, `thomas2001applying`, `gonzalez1997animation`, `avilamunoz2021communicative`
(open), `dehn2000impact`, `lewis2026invisible` (open).

## F10 — approved (2), from `triage/F9-F10.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `guttman1998agent` | abstract; 10.1017/s0269888998002082 → BROWSER_LIST | **in**, contrast, c1. The card tests whether the CBB model lets the buyer return to need identification; if the text leaves it open, `he2003agent` (reserve) is read next. | sonnet |
| `wadi2026shopping` | full_text, open (arXiv 2609.28372); 10.48550/arxiv.2609.28372, W7214217042, `type: preprint` | **in**, support, c1, c3 | sonnet |

Reserve: `he2003agent`, `tafesse2026comparison` (held PDF), `kim2023decisions` (open), `debellis2020autonomous`
(open), `moukas2000agent`, `luo2026ai`. Pointer: `alavi2026when`, not `alavinozari2026`.

## G — approved (2 listed here; 4 carded), from `triage/G.md`

| key | read as (depth + identifier / OA route) | decision | writer |
|---|---|---|---|
| `maeda2025anthropomorphism` | see F1 | counted under F1; `facets: [F1, G]` | opus |
| `shanahan2023role` | see F3 | counted under F3; `facets: [F3, G]` | sonnet |
| `jones2026animating` | full_text, open (Cambridge Core hybrid via the OpenAlex oa_url); 10.1017/s0267190526100312 | **in**, support, c4, c6, c9 | sonnet |
| `siskind2024would` | full_text, open (Frontiers gold); 10.3389/frobt.2024.1256937 | **in**, contrast, c8, c9. The structural twin of c8 with the opposite aim; §5's foil. | sonnet |

Reserve: `so2026beyond` (open; promote over Siskind if §5 wants an LLM-specific contrast), `maeda2024when`,
`hau2026prosopopoeia`, `bernini2025ai`, `keane2026talking`. S9 opens the abstract of Maeda & Buening 2026
(10.1145/3805689.3812282) before `GAP_CHECK.md` closes. The G verdict (finding c) is logged there with the
Semantic Scholar leg marked as failed (429).

## The 17 upgrades (outside the ceiling)

Each is a new card here with `prior_cards: [<dxd_animator key>]`; the dxd_animator file is left alone
(Checkpoint A, ruling 2 and 5). All 17 keys exist in `../../dxd_animator/literature/library/cards/` (checked
today).

| key | facets | read as (depth + identifier / OA route) | writer |
|---|---|---|---|
| `thomas1981illusion` | F1 | metadata; OL2924612W (author field garbled; the card takes the title page) → BROWSER_LIST | opus |
| `lamarre2009anime` | F1 | metadata; OL17203968W → BROWSER_LIST | opus |
| `wells1998understanding` | F1 | metadata; OL2708440W (Crossref 10.4324/9781315004044 is the 2013 e-edition) → BROWSER_LIST | opus |
| `lasseter1987principles` | F1, F9 | full_text, open (ACM bronze): **10.1145/37401.37407**, the SIGGRAPH '87 proceedings record (W2121378366). The old card and the registry give **10.1145/37402.37407**, the *ACM SIGGRAPH Computer Graphics* 21(4) record (W2999276620), which is closed. Both are Crossref records of the same paper, pp. 35–44. The card's `doi` is the one read (37401); Caution records the 37402 record as the journal-issue DOI the prior card used. | sonnet |
| `mccloud1993understanding` | F1 | metadata; OL276032W → BROWSER_LIST | opus |
| `wertheimer1912experimentelle` | F2 | full_text, German first (README rule 7): **OpenAlex W3088045382** (Wertheimer, 1912, vol. 61 issue 3, pp. 161–265; no DOI). Route: the record's URN https://nbn-resolving.org/urn:nbn:de:kobv:11-717944 (digi-hub.de viewer, BV049313576); the old card's gestalttheory.net scan is the second route. Caution records that the dxd_animator card's DOI 10.1068/p251243 resolves to Sekuler 1996 (ruling 5). | opus |
| `anderson1993myth` | F2 | metadata until the browser copy; OpenAlex W165434426, ERIC EJ477391, no DOI → BROWSER_LIST | sonnet |
| `heider1944experimental` | F2, F3 | metadata until the browser copy; 10.2307/1416950 → BROWSER_LIST | sonnet |
| `epley2007seeing` | F3 | abstract; 10.1037/0033-295x.114.4.864; OA route not recorded in triage, S4 checks; BROWSER_LIST if closed | opus |
| `mori2012uncanny` | F3 | abstract; 10.1109/mra.2012.2192811; S4 checks the route; BROWSER_LIST if closed | sonnet |
| `luger2016like` | F3 | abstract; 10.1145/2858036.2858288; S4 tries ACM; BROWSER_LIST if refused | sonnet |
| `slovic1995construction` | F5 | abstract until the browser copy; 10.1037/0003-066x.50.5.364 (closed) → BROWSER_LIST | sonnet |
| `klein2006making` | F5 | abstract until the browser copy; 10.1109/mis.2006.75 (closed) → BROWSER_LIST | sonnet |
| `simon1955behavioral` | F5 | metadata or abstract until the browser copy; 10.2307/1884852 (closed; Crossref gives first page 99 only) → BROWSER_LIST | sonnet |
| `johnson2012beyond` | F6 | full_text if the UNBC OJS copy (article 1264/1080) or the EUR record is this paper and an authorised republication (S4 confirms), else abstract (OpenAlex now carries the authors' abstract); 10.1007/s11002-012-9186-1 → BROWSER_LIST otherwise | sonnet |
| `horvitz1999principles` | F8 | abstract until the browser copy; 10.1145/302979.303030 (closed on OpenAlex and Unpaywall) → BROWSER_LIST | sonnet |
| `chang1993animation` | F9 | abstract until the browser copy; 10.1145/168642.168647 (closed) → BROWSER_LIST | sonnet |

## Metadata-only cards (author holds no books)

A metadata card says only that the work exists (`## Loci` = None, `load: exists` unless the paper's claim
rests on it, in which case Caution says the claim is unread). Each of these is still worth carding, for the
reason given; the card is what carries the BROWSER_LIST request and turns into a read card when the copy
arrives.

| key | why it is still worth a card |
|---|---|
| `silvio2019puppets` | The paper quotes p. 52 through Stark; the card records that chain and asks for the page. Top of the browser list. |
| `ngai2004animatedness` | Author-approved F1 anchor for c7. The card keeps the citation at `exists` until the chapter is read. |
| `bukatman2012poetics` | Same as Ngai. |
| `furniss2008art` | The only recorded route to McLaren's definition; the card holds the request for the page. |
| `wertheimer2012experimental` | The gloss text for the German; MIT Press ebook through the library. |
| `payne1992behavioral` | First statement of constructive processing; Annual Reviews is behind most logins. |
| `sheridan2002humans` | Standard reference for the dyad; `exists` only, since the softened §3.2 no longer rests on it. |
| `thomas1981illusion` (upgrade) | §5 cites the principles (CHECK F11); load-bearing once read. |
| `lamarre2009anime` (upgrade) | Limited animation as style; Ruddell supplies the open text meanwhile. |
| `wells1998understanding` (upgrade) | Reference for terms; weak, but outside the ceiling and already a dxd_animator card. |
| `mccloud1993understanding` (upgrade) | Closure between panels (c6); same standing as Wells. |
| `anderson1993myth` (upgrade) | CHECK F12 names it; JSTOR or ERIC through the library. |
| `heider1944experimental` (upgrade) | The co-optive mechanism before any character is drawn; JSTOR through the library. |
| `simon1955behavioral` (upgrade) | If no abstract reaches the record; JSTOR through the library. |

Thirteen metadata cards (7 new, 6 upgrades), fourteen if Simon 1955 yields no abstract. The abstract-depth
closed works (Silvio 2010, Smith 2012, Bettman 1998, Norman 1986, Chen 2026, Heer & Robertson, González 1996,
Guttman et al., and Ananny & Crawford and Chiou & Lee if the browser fails) are on the same list but carry
their abstracts.

## BROWSER_LIST seed

Works whose OA route is closed or likely bot-walled. The author downloads these by hand; S4 copies
`FETCH_LOG.tsv` outcomes into `BROWSER_LIST.md` and keeps this order. "Page" is what the paper needs first.

**Closed outright — new cards (17)**

| # | key | identifier | page or part the paper needs |
|---|---|---|---|
| 1 | `silvio2019puppets` | 10.1515/9780824880989; OL21338441W | p. 52 (the definition Stark quotes), and the chapter around it |
| 2 | `silvio2010animation` | 10.1111/j.1548-1395.2010.01078.x | whole article, pp. 422–438; p. 422 ("structuring trope"), p. 428 ("illusion of life"), p. 432 ("hard to separate") |
| 3 | `furniss2008art` | OL25196771W (2008 rev. ed.); OL767180W (1998) | the page reprinting McLaren's three-part definition (page unknown; CHECK F1) |
| 4 | `ngai2004animatedness` | 10.4159/9780674041523-003 | ch. "Animatedness", pp. 89–125 |
| 5 | `bukatman2012poetics` | 10.1525/9780520951501; OL21528072W | the passage on animated spirits and the animating spirit (not yet located; start with the introduction) |
| 6 | `wertheimer2012experimental` | 10.7551/mitpress/9222.003.0003 (book 10.7551/mitpress/9222.001.0001) | the whole chapter; Sekuler's chapter 10.7551/mitpress/9222.003.0005 in the same session |
| 7 | `smith2012attentional` | 10.3167/proj.2012.060102 | whole article, pp. 1–27 |
| 8 | `ananny2018seeing` | 10.1177/1461444816676645 | whole, pp. 973–989; the ten limitations and the "across, not inside" passage |
| 9 | `chiou2023trusting` | 10.1177/00187208211009995 | whole, pp. 137–165; the relational framing and "co-operators of automation" |
| 10 | `payne1992behavioral` | 10.1146/annurev.ps.43.020192.000511 | whole, pp. 87–131; the constructive-processing statement |
| 11 | `bettman1998constructive` | 10.1086/209535 | whole, pp. 187–217; "inherently constructive" |
| 12 | `norman1986cognitive` | 10.1201/9780367807320-3 | ch. 3, pp. 31–62; where goal formation precedes the gulfs |
| 13 | `chen2026do` | 10.1002/mar.70189 | whole, pp. 2623–2636; the goal-formation versus goal-fulfilment results |
| 14 | `sheridan2002humans` | OL4274945W; ISBN 9780471234289 | the chapter stating the human–automation model (unlocated) |
| 15 | `heer2007animated` | 10.1109/tvcg.2007.70539 | whole, pp. 1240–1247 |
| 16 | `gonzalez1996does` | 10.1145/238386.238396 | whole, pp. 27–34; the smooth-versus-abrupt result |
| 17 | `guttman1998agent` | 10.1017/s0269888998002082 | whole, pp. 147–159; the CBB model and its stages |

**Likely bot-walled — new cards; only if S4 is refused (7)**

| # | key | identifier | page or part |
|---|---|---|---|
| 18 | `weizenbaum1966eliza` | 10.1145/365153.365168 | whole, pp. 36–45; the psychological-issues discussion |
| 19 | `shneiderman1984response` | 10.1145/2514.2517 | whole, pp. 265–285; display rate |
| 20 | `gnewuch2018faster` | OpenAlex W2906833531; aisel.aisnet.org/ecis2018_rp/113 | whole |
| 21 | `steinman2000phi` | 10.1016/s0042-6989(00)00086-9 | whole, pp. 2257–2264; the phi/beta distinction |
| 22 | `simonson2008will` | 10.1016/j.jcps.2008.04.002 | whole, pp. 155–169 |
| 23 | `weinmann2016digital` | 10.1007/s12599-016-0453-1 | whole, pp. 433–436; the definition |
| 24 | `schneider2018digital` | 10.1145/3213765 | whole, pp. 67–73; "no neutral way to present choices" |

**Closed outright — upgrades (11)**

| # | key | identifier | page or part |
|---|---|---|---|
| 25 | `thomas1981illusion` | OL2924612W | the chapter stating the principles (timing, anticipation, staging, slow-in/slow-out) |
| 26 | `lamarre2009anime` | OL17203968W | the chapter(s) on limited animation |
| 27 | `wells1998understanding` | OL2708440W | the definitions of terms §4–§5 use |
| 28 | `mccloud1993understanding` | OL276032W | the chapter on closure between panels |
| 29 | `anderson1993myth` | OpenAlex W165434426; ERIC EJ477391 | whole, pp. 3–12 |
| 30 | `heider1944experimental` | 10.2307/1416950 | whole, from p. 243 |
| 31 | `slovic1995construction` | 10.1037/0003-066x.50.5.364 | whole, pp. 364–371 |
| 32 | `klein2006making` | 10.1109/mis.2006.75 | whole, pp. 70–73 |
| 33 | `simon1955behavioral` | 10.2307/1884852 | whole, from p. 99 (end page to be confirmed) |
| 34 | `horvitz1999principles` | 10.1145/302979.303030 | whole, pp. 159–166 |
| 35 | `chang1993animation` | 10.1145/168642.168647 | whole, pp. 45–55 |

**Conditional or unrecorded route — upgrades (4)**

| # | key | identifier | condition |
|---|---|---|---|
| 36 | `johnson2012beyond` | 10.1007/s11002-012-9186-1 | if the UNBC OJS or EUR copy is not this paper or not authorised |
| 37 | `epley2007seeing` | 10.1037/0033-295x.114.4.864 | route not recorded in triage; S4 checks |
| 38 | `mori2012uncanny` | 10.1109/mra.2012.2192811 | same |
| 39 | `luger2016like` | 10.1145/2858036.2858288 | if ACM refuses |

**Library request (1)**

| # | key | identifier | note |
|---|---|---|---|
| 40 | `sifianos1995definition` | none confirmed; *Animation Journal* 3(2), 1995 | reserve; promote only if the author sees the page |

Forty rows: 28 certain (17 new, 11 upgrades), 11 conditional, 1 library request.

## Findings for the author (Checkpoint B)

These are not decisions I can make. Each triage file left the outline, CHECK and FACETS untouched (README
rule 3); the flags sit here and in `../OUTLINE.md` §3.2.

**(a) HF already has multi-party and triadic models; does c9 survive?** `oneill2022human` (dxdfound, full)
counts 22 of 76 human–autonomy-teaming studies with two or more humans; `parasuraman2000types` records
"two-node loop" as a draft's phrase, not the source's; Stanton et al. (2006) give agents "different purposes";
Cameron et al. (2024) propose a Social Triad of User, Robot and Deployer because "the dyadic model of HRI
misses a key complexity"; Chiou & Lee (2023), in *Human Factors*, make operators "co-operators of automation".
OUTLINE §3.2 is flagged. The triage agent's softened wording (HF's canonical models take one operator and one
aid; where HF admits more parties they share a goal; an interested third party enters only recently, and the
paper builds on that move) is Claude's, for the author to accept, rewrite or reject. c9 can survive only in a
narrower form: the triad is new to DXD and to animation-as-interface, not to HF or HRI. Cameron et al. must be
cited as prior work on a triad either way.

**(b) CHECK F12's fix is itself disputed.** CHECK tells the author to call the lock-in "apparent motion", after
Wertheimer (1912). Hoerl (2015) argues against the claim "that apparent motion is the psychological phenomenon
that underlies motion experience in the cinema" (abstract), and Steinman, Pizlo & Pizlo (2000) title their paper
"Phi is not beta": if film shows beta motion, "apparent motion, after Wertheimer" names the wrong phenomenon.
Both are carded as contrast, open, and read before §4.2 is drafted. The safe wording may be "apparent (beta)
motion" or a hedge; the two reads decide. Nothing in CHECK.md was changed.

**(c) The G verdict.** The closest prior is Maeda & L. Stark (2025): a distributed network of human agents
collectively animates the chatbot, and the response is distributed governance. Jones (2026) applies Silvio's
animation to voice interfaces independently of Stark. Siskind et al. (2024) make c8's structural move with
another craft (magic) and the opposite aim (steering decisions). González (1996) ties interface animation to
decision quality before LLMs. No single work joins the two halves, in OpenAlex, Crossref, arXiv, Consensus and
two snowballs; the Semantic Scholar leg failed (429), so the verdict holds for those sources only. The paper
must state in §6 how its move differs from Maeda & Stark's governance move.

**(d) Ananny & Crawford (2018) has no full read anywhere.** Seven lab cards, all abstract or metadata; no OA
copy on OpenAlex or Unpaywall; the local folder `monograph_library_local/pdfs/ananny2018seeing/` is empty. CHECK
F10's "supported in substance" rests on an abstract. OUTLINE §3.2 and §5 lean on it twice. It is the first
journal article on the browser list; until it arrives the card is abstract-depth and the paper's use of it
must be marked as resting on the abstract.

**(e) Sifianos (1995) is unconfirmed, and the McLaren line has no confirmed source.** No record on Crossref,
OpenAlex or Open Library; an OpenAlex search returned 19 hits, none this article. The only recorded route to
McLaren's definition is Furniss 2008 (closed book; page unknown). S4 probes the open reserve `century2022norman`
for the wording. The author chooses at Checkpoint B: request *Animation Journal* 3(2) through the library,
cite Furniss once the page is seen, or promote Century 2022 if it quotes McLaren with a source. Until one of
these lands, §4.1's "McLaren (1968)" has no citable source, and CHECK F1 stays open.

## Smaller corrections the cards record under Caution (files left alone)

- OUTLINE §3.2 "Burrell (2016) *abs*" and "To fetch" 5 are stale: `burrell2016how` (monograph) is full text
  and quotes the three forms at p. 1 (lead correction in FACETS).
- OUTLINE §4.1 and CITED_WORKS row 31 call Gnewuch et al. 2022 "Typing delays in chatbots"; that is the file
  name. CITED_WORKS row 3 says `johnson2012beyond` is not in the registry; it is (dxdanimator, "partial").
- FACETS F9 lists "Chevalier" among Dragicevic et al. 2011's authors; the record gives Elmqvist. FACETS F4's
  pointer `cho2021giving` is about users' typing, not stream timing. FACETS F8 omits `hohenstein2020ai`.
- The research card `ananny2016` dates a 2018 volume 2016; `natale2019if`, `hollanek2023ai`, `cameron2024social`,
  `chiou2023trusting`, `endsley2017from`, `warren2011values` and `hoerl2015seeing` take the volume year with
  `registered_year` set (README rule 4).

## Checkpoint B — the author's rulings (2026-11-05)

1. Shortlist approved as written: 60 new + 17 upgrades (Stark in; Miller 1968 in reserve).
2. Closed works: "Do what you can leave a list for me for later." S4 fetches every open copy; every closed
   or blocked work is carded now at the depth reached (abstract or metadata) and listed in
   `BROWSER_LIST.md` for the author to supply later. No wait at Checkpoint C.
3. S5–S6 run as a Workflow (author opted in).
4. On the HF-triad finding (Cameron et al. 2024 and the multi-party HF models), the author's words:
   "Their triad isn't a real triad and certainly isn't as well examined". Cards for
   `cameron2024social`, `stanton2006distributed`, `chiou2023trusting` and the pointer `oneill2022human`
   must therefore record precisely, with loci, what each source counts as its third party: whether the
   third party (e.g. Cameron's Deployer) has interests of its own, acts *through* the artefact on the
   user, and is modelled in the analysis or only named. The cards report what the source says; the
   author's ruling is not written into "What it argues". The §3.2 flag in `../OUTLINE.md` stays until
   the author rules at Checkpoint D with these reads in hand.

---

# Run 2 (`dxda-lib-2026-11b`) — the model paper

> **[Written by Claude (Fable), 2026-11-11.]** On 11 Nov 2026 Roger redirected the paper
> (`../../SOURCE.md`, Pass 3): it must build a model for Decision Experience Design from professional
> animation technique and from algorithmacy's three competencies. This section logs his rulings of
> that day, the defaults I take where he has not ruled, and the reading list for run 2. The option
> wording in the rulings table is mine; the choice in each row is his.

## The author's rulings (2026-11-11)

| # | Question I put | His choice | What it fixes |
|---|---|---|---|
| R1 | What "idempotent interpretation" means, given three senses of "idempotent" in his texts and the computing sense | "Many causes, one stable reading" | The problem stays as he worded it on 10 Oct: an output looks the same whatever produced it (`L/submissions/algorithmacy_ot/manuscript/sbs_schoeneborn2026/ASSEMBLED_2026-10-10.md:17`). The competency is reaching a reading that a second look, or a regenerated reply, does not change. "Idempotent" is used in the computing sense: applying an operation twice gives the same result as applying it once. |
| R2 | How to obtain the animation craft texts, none of which is read in any lab library | "Drive my Chrome" | I use his browser session to open pages he already has access to and save copies to `~/iit-playground/dxd_animation_local/`. This lifts Checkpoint B ruling 2's wait on his browser for the works run 2 lists. Rule 8 stands: no paywall, bot wall or captcha is bypassed, and I enter no credentials. |
| R3 | What the first full version is built to | "Journal article first" | A full model article of about 9–12k words aimed at *Theoretical Issues in Ergonomics Science*, with *Interacting with Computers* as fallback. The course paper is cut from it later, once he supplies length, due date and rubric. |
| R4 | How far this pass goes | "Dossier, outline and full draft" | I write `../../MODEL.md`, `../../OUTLINE_v2.md` and `../../DRAFT_v1.md` by hand. He accepted that prose is drafted before he has ruled on the model. Every paragraph of mine is marked. |

He also asked that the work use Fable 5.2. For run 2 every agent therefore runs on Fable 5.2, which
replaces the model-per-task table of run 1. **Later the same day he switched the session to Opus 5.5
(`/model`) and said "continue"; I read that as replacing the Fable rule, so from that point the lead
and every subagent run on Opus 5.5.** The writer of a card and its verifier are still different
agents, and I still read every card against its source before it is indexed.

## Defaults I take until he rules (each is flagged [DECISION] in `../../MODEL.md`)

- **D-a Rows of the model.** The rows are the animation paper's three properties (opaque, co-optive,
  triadic), each glossed by the property that generates a competency in the Lima derivation
  (`L/submissions/lima_pdw/manuscript/PAPER.md:161`): opacity, bindingness, adaptivity. His 10 Oct
  wording ties co-optation to bindingness: "co-opt …, i.e., evaluate and bind"
  (`ASSEMBLED_2026-10-10.md:15`). Adaptivity has no property of its own in Pass 2, so the third row
  carries it. The alternative, rows on the generating triple with "co-optive" as the form of
  enrolment, is recorded in `MODEL.md`.
- **D-b Anchor case.** As Pass 2 words it, the commuter "land[s] on a retail site", and the critic
  reads that as a dyad plus an owner (`../CRITIC.md`, cut 6). The case is a triad only if the agent
  selects among merchants on her behalf. I leave his sentences as they are and add one marked sentence.
- **D-c "Animator"** names a seat that many parties fill, following L. Stark (2024, p. 1666).
- **D-d Whose competencies.** The three competencies are what the designer must know about the
  person's work, per his 30 Sep thesis and ruling (`L/submissions/decision_experience_design/README.md:20-22, 39-44`).
- **D-e Lock-in mechanism.** The model does not rest on apparent motion. It uses Hoerl (2015) and the
  perceptual-animacy work, both read in full in the sibling library.
- **D-f "Intuitive".** Grounded in his "sensing them as dynamic flows". Kahneman and Klein (2009) is
  checked as a candidate source before any use.
- **D-g CHECK flags F1–F13.** Each is closed by a read source in run 2 or carried into the draft.

## Run 2 reading list

Three tiers. A work enters a model cell only at full-text or partial depth with a locus.

**Tier 1 — the model cannot be stated without these. I card them myself from the full text.**

| key | work | state before run 2 | why |
|---|---|---|---|
| `lasseter1987principles` | Lasseter 1987, SIGGRAPH '87 | abstract | the principles as a peer-reviewed list |
| `thomas1981illusion` | Thomas & Johnston 1981, the principles chapter | metadata | the primary source of the principles |
| `williams2001animators` (or a timing source) | Williams 2001; *Timing for Animation* if reachable (authors and edition to be taken from a record, not from memory) | publisher blurb (sibling library) | keys, in-betweens, timing charts, holds |
| (to be keyed) | one production source on model sheets and the division of labour | none | "on model" across many hands |
| `chang1993animation` | Chang & Ungar 1993 | metadata | the HCI precedent for cartoon principles at the interface |
| `hoerl2015seeing` | Hoerl 2015 | abstract (copy held) | re-card from the held copy |
| `may2003using` | May, Dean & Barnard 2003 | partial | read §§3–5, the account itself |

**Tier 2 — neighbours a reviewer will raise.** Govind Reddy 2026; Kurian 2025; Takayama et al. 2011;
Ribeiro & Paiva 2012; Schulz et al. 2019 (the run-1 triage and my first list said 2018; Crossref and
the article give 2019); Lewis et al. 2026; Thomas & Calder 2001; Baecker & Small 1990.

**Tier 3 — flags carried from run 1.** Silvio 2019 (p. 52) and Silvio 2010; McLaren through Sifianos
1995 or Furniss 2008; Ananny & Crawford 2018; Chiou et al. 2023; Chen 2026; Kahneman & Klein 2009.

Run 1 left the *Timing for Animation* chapter records out as "applications or manuals" (`F1-F2.md`,
"Left out"). Run 2 admits one timing source, because the model's second and third rows turn on timing
charts and holds, which no carded work covers.

## What the browser reached (2026-11-11)

- **Obtained through his Chrome session (ACM Digital Library):** Lasseter 1987, Chang & Ungar 1993,
  Thomas & Calder 2001, González 1996, Takayama et al. 2011, Ribeiro & Paiva 2012, Schulz et al. 2019.
  The first came by a scripted fetch inside the ACM page; Chrome then blocked further automatic
  downloads from the site, and the rest were opened in Chrome's PDF viewer and saved with its download
  button. I did not change Chrome's site settings.
- **Obtained openly (arXiv, by curl):** Kurian 2025 (submitted version), Lewis et al. 2026.
- **Not obtained — the three craft books.** The Internet Archive's legitimate copies of Thomas &
  Johnston (*The Illusion of Life*), Williams (*The Animator's Survival Kit*) and Whitaker & Halas
  (*Timing for Animation*) are lending copies ("access-restricted"), so each needs a loan on his
  account; under R2's terms a loan stops the source. The same catalogue lists unrestricted user uploads
  of these in-copyright books; they look unauthorized and I did not open them. The books go to
  `BROWSER_LIST.md` for him to borrow.
- **Closed, not attempted further:** Silvio 2010 and 2019, Ananny & Crawford 2018, Chiou & Lee 2023,
  Chen 2026, Kahneman & Klein 2009 (OpenAlex lists no open copy for any of them).
- **Consequence for the model.** The craft column rests on Lasseter (1987), read in full, which states
  the principles and quotes Thomas and Johnston at length; and on Chang & Ungar (1993) and Thomas &
  Calder (2001), read in full, which carry them into interfaces. Thomas and Johnston are cited "as
  cited in Lasseter (1987)" until the book is read. No production source on model sheets has been
  read, so the "on model" cell of the opaque row is struck unless one is found.

## The author's rulings (2026-11-12)

Asked through four multiple-choice questions whose options I worded; the choices are his.

| # | Question | His choice |
|---|---|---|
| R5 (D-a) | Rows of the model | "Keep opaque/co-optive/triadic" — the brief's triple as rows, glossed by the Lima generating properties; adaptivity rides on "triadic" |
| R6 (D-b) | The added raincoat sentence (the agent shops and places the order) | "Keep the added sentence" |
| R7 (D-l, D-m) | The labels "intent specification" and "idempotent interpretation" | "Keep both, contrast once" |
| R8 | The HF700/PHD1750 course version | "Dec 15, ~5–6k words" — cut from the journal draft under the four course headings, Pass 2 kept as the introduction. The Dec 15 date came from a Drive note that looks AI-generated; he did not correct it. |

The other defaults in `../../MODEL.md` §8 (D-c, D-d, D-e, D-f, D-g, D-h, D-i, D-j, D-k) still stand as defaults.

## Complete versions (2026-11-12)

On 12 Nov Roger asked to "complete the paper and create it in google docs and push all to the repo to
main". `PAPER.md` and `COURSE_PAPER.md` are the complete versions: built from `DRAFT_v1.md` and
`COURSE_v1.md` by moving every flag, open check and decision marker into a closing "Notes for the
author" section (his sentences untouched, checked line by line), adopting the remaining MODEL §8
defaults (D-c, D-d, D-e, D-f, D-h, D-i, D-j, D-k), and adding a drafted AI-use declaration whose last
sentence is true only after his revision. Both were uploaded to his Google Drive as Google Docs, with
his text in black and Claude's in blue. The Drive links are not recorded here because this repository
is public.

## Run 3 (`dxda-lib-2026-12`, from 2026-12-02)

On 2 Dec 2026 Roger asked: "use fable to do a full deep research overhaul of our paper and thesis,
expanding the research base", then "use plan mode". Asked through four multiple-choice questions whose
options I worded; the choices are his.

| # | Question | His choice |
|---|---|---|
| R9 | How far may the overhaul go? | "Full rewrite" — as with Berthon v3: his introduction, thesis and model may change where the evidence calls for it; everything is marked. For this paper this replaces the standing rule "keep his wording; targeted edits only". |
| R10 | Where does Fable work? | "Switch session" — Fable 5.2 subagents search, fetch, read and write cards under the 27 Oct guards; he switches the session to Fable before drafting, so the hand-written draft is Fable's. "Writing by hand" stays intact. |
| R11 | Orchestration | "Agent waves" — about 12–14 Fable subagents, not a Workflow; writer ≠ verifier; lead hand-checks every card. |
| R12 | Versions | "Both together" — PAPER_v2.md and COURSE_v2.md in the same pass; PAPER.md and COURSE_PAPER.md stay untouched for comparison. |

Run 3 facets F14–F21 and G3, and claims p1–p7 (the propositions), are in `tools/build_index.py`. The
registry now also reads the sibling P&T library (`wt-pt-animation`, 79 cards) and this worktree's cards.

### Run 3, S3: the approved list (lead, 2026-12-02)

Inputs: `RUN3_A.md`, `RUN3_B.md`, `RUN3_C.md` (Fable subagents; abstracts and records only). Ceiling 70
new cards; approved **65**. Each cut names its reason. Pointers (registry hits) are not re-carded.

| Facet | Approved for a card | Cut, and why |
|---|---|---|
| F14 (c1) | klein2007flexecution, kim2026discoverllm, lee2006shopping, vonhippel2016identifying, tack2026llms, bartosiak2026toward, bates1989design | lawson1997consumer, carlson2013goal (older consumer-goal work; Klein and Lee & Ariely carry the point); the three subagent skips |
| F16 (c3, m6, p6) | pattabhiramaiah2026agentic, balaskas2026when, wu2026ads, lange2026unilateral, manzini2024should, abdollahpouri2020multistakeholder, wadi2026whom, hermann2026uncertainty, farmer2026artificial | chang2024dynamic, balaskas2026from (second paper from the same group; the first carries it) |
| F20 (m4, p7) | may2014collocating, gamble2016transitions, beaudouinlafon2021generative, poornikoo2023model, stanton2002developing, hook2012strong, gentner1983structure, dewinter2024ergonomics, mckendree1991film | kruse2022how (overlaps Höök & Löwgren); subagent skips |
| F15 (m3, p4) | perry2020investigating, perry2022impact, riggs2016development, bowden2021detecting, solomon2025assessing, ma2020take, balebako2015impact, powers2021examining, vallieres2016supporting, wang2023watch | kiesel2010control (task-switching review; one step removed from the proposition) |
| F17 (m1, p2) | rauchfleisch2026toward, tang2025ads (also F16), lima2023blaming, lee2024one, gallegos2026labeling, eisend2020meta, carro2026human, ostinelli2024unintended | zelch2024user (overlaps Tang et al.), schreiner2026made (marketing disclosure; Gallegos and Eisend carry it) |
| F18 (m2, p3) | kazemitabaar2024improving, wu2022ai, feng2026cocoa, ma2026zoro, yang2026what | yang2026task, oota2026do (agent-engineering, no user outcome), kim2026exploring (extended abstract), gang2026evaluating (low priority, author record unclear) |
| F19 (m5, p5) | mizrak2026social, cheng2026sycophantic, batista2026rational, fernandes2026explaining, yazan2026decision, parmar2022designing, kramer2025tricking, cohn2024believing, bucinca2020proxy, colombatto2025influence, schimmelpfennig2025humanlike, kulms2019more (late find; both measures in one sample) | tang2026how, spillner2026linguistic (late finds; reserve) |
| F21 (c4–c8) | joubertlaurencin2014andre (McLaren 1957, Note 10), century2022norman, frank2019frame, tschang2010outsourcing | matsunaga2020cooperation (Japanese full text; no reader); dobson2017norman → pointer unless the definition's history is in it |
| G3 (m7) | cavez2026tellimation | — |

**Pointers (registry hits, no new card):** mohanty2025what, salvi2026, kim2025, kasibatla2026, chen2026comparing,
he2025plan, ibrahim2026training, and the pointer lists in RUN3_A/B/C.

**Browser list (Roger's Chrome session or a loan; R2):** Thomas & Johnston 1981 (Internet Archive loan);
anon1959film (*Film. Book 1*), anon1962craft (*Film Quarterly* McLaren lecture), thesen2020reviewing,
lamarre2002animation, pinhanez2019personality; Kurian 2025 version of record (ScienceDirect CAPTCHA).
Library copy only: Williams, Whitaker & Halas, Lamarre 2009, Wells, Furniss. Closed, no author copy:
Silvio 2010 (*Journal of Linguistic Anthropology* 20(2), not the venue PAPER.md gives) and Silvio 2019.

**Reruns owed:** OpenAlex legs for F20 q3–10 and 14 G3/F19/F21 legs (budget resets 00:00 UTC);
Semantic Scholar 429s; Scholar Gateway ACCESS_DENIED on every call (3 runs running: a connector access
problem, for Roger).

**For the rewrite (wrong facts in PAPER.md, flagged not fixed):** §4.4 "never on an interface" (May &
Gamble ran five interface experiments, RUN3_A); the McLaren sentence is a paraphrase of a January 1957
text (Joubert-Laurencin 2014), not a 1968 source; Silvio 2010's venue.

### Run 3, R13: pause for Fable (2026-12-02, evening)

All three batch-2 Fable writers stopped on "You've hit your Fable limit · resets Dec 9 at 2pm
(America/New_York)" (HTTP 429). Asked whether to continue on Opus, Roger chose **"Wait for Fable"**:
run 3 pauses until 9 Dec, 2 pm, then resumes on Fable. R10 stands unchanged. Research and both drafts
must fit 9–15 Dec (COURSE_v2 due 15 Dec).

### Run 3, resumed 2026-12-03 (lead)

- **Fable available again** (a probe answered at 08:00 ET, 3 Dec), so R13's wait ended early; S5 batch 2 resumed
  with Fable writers W5–W9 (27 cards: 15 unwritten from batch 2 plus the 12 fetched through Bentley) and verifier V-B
  for the 6 cards written before the pause.
- **S2 reruns, 3 Dec:** the 6 arXiv legs that failed with HTTP 429 reran over https (60 hits, 24 new). OpenAlex still
  answers 429 (daily budget; `retry-after` about 11 h) and Semantic Scholar's unauthenticated pool answers 429; their
  123 failed legs stay owed.
- **Triage of the 24 new arXiv hits (titles and abstracts only):**
  - **ai2026llmadbench** (arXiv 2609.32533) → **card** (#66 of the 70 ceiling), F16/F17: 18,000+ human pairwise
    judgments of ad placement in LLM answers, under two disclosure conditions; serves c3 and p2.
  - yang2026realworldshop (arXiv 2609.38974) → pointer only: its "users" are a simulator built to reveal and revise
    constraints, so it assumes c1's moving goal rather than measuring it. Useful only as evidence that benchmark
    designers build that assumption in.
  - landerberg2026trust (arXiv 2604.22417) → pointer, F19 reserve: qualitative, N = 27, Snapchat My AI.
  - The other 21 are off topic (physics, MPI, character pose transfer, general advertising CTR).
- **Ostinelli 2024** is not held by Bentley (Wiley showed abstract only; no Primo record): interlibrary loan or an author
  copy. Its card waits.

**Correction (lead, 2026-12-03, from CRITIC_3 §3):** the run-3 S3 entries above that list "Silvio 2010's venue" as a
wrong fact in PAPER.md ("not the venue PAPER.md gives") are wrong. PAPER.md prints no venue for Silvio 2010; its
reference list has only Silvio (2019), and Note 9 mentions 2010 without a venue. If the rewrite cites the article,
the cards give *Journal of Linguistic Anthropology*, 20(2), 422–438 (`silvio2010animation`). The entries are left as
written above.

### Run 3, S9 gap check → carding decisions (lead, 2026-12-03)

From `GAP_CHECK_3.md`, "Hits the lead may want carded" (records and abstracts as the gap checker read them):

| key | DOI | decision | why |
|---|---|---|---|
| jiang2026design | 10.1186/s41235-026-00724-y | **card** (open access) | nearest prior on m7's selection move: viewer task → capacity limit → technique, offered as hypotheses; a reviewer will set it beside P1–P7 |
| novick2011communicative | 10.1145/2038476.2038478 | **card** (ACM; browser) | first function-by-animation-type matrix for interfaces; falsifies any loose wording of m7 |
| zachary1986cognitively | 10.1207/s15327051hci0201_2 | **card** (T&F; Bentley) | needs → technique in decision support; the HF precedent for the competency-selects-technique logic |
| garciagarcia2018seeing | 10.1080/07370024.2018.1453815 | **card** (T&F; Bentley) | eight experiments in which motion raised the attributed performance of an automatic system, even when performance fell: direct evidence for P5's first half |
| grella2026signal | arXiv 2608.10689 | pointer | contrast case for c9 (motion grammar for agent state, against character); sole-author preprint, no user study |
| avilamunoz2021communicative | 10.12840/issn.2255-4165.030 | stays reserve R5 | secondary account of Novick; read Novick itself |

With these four, run 3 holds 69 of its 70-card ceiling. They are owed before drafting (S5–S7 for four cards).

### Run 3, S10 thesis-brief rulings (Roger, 2026-12-03)

Roger's answers to RUN_REPORT.md, "S10 — thesis brief", §10:

- **R14, propositions.** Split P2–P5 into about eleven propositions, each with its own evidence status, within the 10,000-word limit.
- **R15, P7.** Keep P7 with a new outcome that does not presume P1–P4 (for example, designers' agreement on technique selection, or the legibility of their designs). Cite `may2014collocating` (designers did not adopt the published account).
- **R16, opening.** Keep the raincoat-to-umbrella opening, reframed as goal formation during the search, with the c1 sources behind it (`lee2006shopping`, `bates1989design`).
- **R17, "intuitive".** Row 3 keeps "intuitive governance tracking" as Roger's coined term; the text says it is a name, not an empirical claim about intuition.

**Fetch, 3 Dec (S4 for the four owed cards):** jiang2026design (open access, publisher); novick2011communicative (ACM DL, version of record); zachary1986cognitively (EBSCOhost via Bentley; a scan, OCR layer added); garciagarcia2018seeing (EBSCOhost via Bentley; T&F not licensed, UCL copy down). Provenance in each `pdfs/<key>/provenance.txt`.

### Run 4, Gemini intake: ruling R18 and the card list (2026-12-03)

**R18 (Roger, 3 Dec).** On the Gemini report (`triage/GEMINI_TRIAGE.md`), asked how many leads to card against
run 3's one remaining slot: "run them all and treat the same way as everything else." Read as follows. Every new
main-table lead is carded in a new run, **dxda-lib-2026-12b** (run 4), and goes through S4 fetch, S5 writer, S6 verifier
(not the writer) and S7 hand-check before indexing, as in run 3. Run 3's ceiling of 70 is unchanged. Run 4's
ceiling is the list below. Nearest misses and quarantined works are resolved and logged as pointers, unless a
card makes one load-bearing. This supersedes the triage tiers in `GEMINI_TRIAGE.md`, which stay as a reading of
priority. Q10 books (Thomas & Johnston, Williams) still need a library copy; no card is written from Gemini's
locators, which came from unauthorised copies.

Records resolved by the lead on Crossref, arXiv and the PMC id converter (2026-12-03). The records correct
Gemini in places: Schilke & Reimann is *OBHDP* 2025, not an NSF manuscript; Purcell et al. is *iScience* 2025;
Shah et al. is *ACM TWeb* 2025; Kosch et al. is *TOCHI* 2022. Gemini's unnamed items resolve to Holland & Neyedli
2025, Yan 2026, Ma et al. 2025, Wen et al. 2026, Kaur Nagpal & Cotte 2026, Popowski et al. 2026, Navajas Fernández et al.
2026 and Dissanayake et al. 2026.

| # | key | record | Q | note |
|---|---|---|---|---|
| 1 | zhu2025automated | arXiv 2506.00073 (v4) | Q1 | simulation only |
| 2 | hamman2010self | 10.1257/aer.100.4.1826 | Q1 | |
| 3 | wheeler2026what | arXiv 2611.09730 | Q1 | stated preferences |
| 4 | schelble2026human | 10.1177/15553434261434613 | Q1 | |
| 5 | baker2013data | FAA report GMU-TR-2012-06 rev. 2; rosap.ntl.bts.gov/view/dot/62280 | Q1 | no DOI |
| 6 | lee2018understanding | 10.1177/2053951718756684 | Q1 | |
| 7 | kellij2025judging | 10.31234/osf.io/dyxam_v1 | Q2 | preprint |
| 8 | roethlingshoefer2026whats | arXiv 2611.21379 | Q2 | |
| 9 | olszewski2024designing | arXiv 2404.00634 (v2) | Q2 | |
| 10 | mao2026how | arXiv 2609.09713 | Q2 | |
| 11 | kosch2022placebo | 10.1145/3529225 (arXiv 2204.04935) | Q2 | |
| 12 | ma2025effect | 10.3389/fcomp.2025.1531976 | Q2 | |
| 13 | yan2026anthropomorphic | 10.3389/fpsyg.2026.1896807 (PMC13574978) | Q2 | |
| 14 | gielniak2011generating | 10.1109/roman.2011.6005255 | Q3 | IEEE; Bentley |
| 15 | dragan2015effects | 10.1145/2696454.2696473 | Q3 | |
| 16 | mumaw2001analysis | ISAP 2001 proceedings; no DOI | Q3 | journal version 10.1518/001872007x196685 is a pointer |
| 17 | bjorklund2006mode | 10.1207/s15327108ijap1603_2 | Q3 | |
| 18 | bartlett2018no | 10.1177/0018720818802961 | Q3 | |
| 19 | bogunovich2011effects | 10.1145/1978942.1979404 | Q3 | |
| 20 | iqbal2008effects | 10.1145/1357054.1357070 | Q3 | |
| 21 | bansal2019updates | 10.1609/aaai.v33i01.33012429 | Q3 | |
| 22 | holland2025influence | 10.1177/10711813251367370 (PMC12646391) | Q3 | |
| 23 | ostinelli2024unintended | 10.1002/jcpy.1416 | Q4 | already owed; ILL |
| 24 | luo2019frontiers | 10.1287/mksc.2019.1192 | Q4 | |
| 25 | schilke2025transparency | 10.1016/j.obhdp.2025.104405 | Q4 | |
| 26 | anonymous2026evaluating | openreview.net/pdf/59ee8682ffec7bd24e746e79a784d70d605298c7.pdf | Q4 | anonymous submission; no DOI |
| 27 | vasconcelos2023explanations | 10.1145/3579605 | Q4 | |
| 28 | liu2023evaluating | 10.18653/v1/2023.findings-emnlp.467 | Q4 | |
| 29 | jakesch2023cowriting | 10.1145/3544548.3581196 | Q4 | |
| 30 | kaurnagpal2026human | 10.1002/mar.70174 | Q4 | |
| 31 | he2025plan | 10.1145/3706598.3713218 | Q5 | |
| 32 | hancock2020ai | 10.1093/jcmc/zmz022 | Q5 | |
| 33 | jakesch2019ai | 10.1145/3290605.3300469 | Q5 | |
| 34 | jakesch2023human | 10.1073/pnas.2208839120 | Q5 | |
| 35 | mieczkowski2021ai | 10.1145/3449091 | Q5 | |
| 36 | liu2022will | 10.1145/3491102.3517731 | Q5 | |
| 37 | purcell2025writing | 10.1016/j.isci.2025.114092 (PMC12765382) | Q5 | |
| 38 | navajasfernandez2026through | arXiv 2603.18868 | Q5 | |
| 39 | dissanayake2026looks | arXiv 2610.27801 | Q5 | |
| 40 | amershi2019guidelines | 10.1145/3290605.3300233 | Q6 | |
| 41 | colusso2017translational | 10.1145/3064663.3064667 | Q6 | |
| 42 | colusso2019translational | 10.1145/3290605.3300231 | Q6 | |
| 43 | gray2023scaffolding | 10.1145/3563657.3596111 | Q6 | |
| 44 | avilamunoz2023principles | *New Design Ideas* 7(2); sciencevalue.udit.es article 1061 | Q6 | no DOI found |
| 45 | chilana2015user | 10.1145/2702123.2702412 | Q6 | |
| 46 | grella2026signal | arXiv 2608.10689 | Q7 | was pointer; carded under R18 |
| 47 | avilamunoz2021communicative | 10.12840/issn.2255-4165.030 | Q7 | was reserve R5; carded under R18 |
| 48 | bates1994role | 10.1145/176789.176803 | Q7 | |
| 49 | harrison2011kineticons | 10.1145/1978942.1979232 | Q7 | |
| 50 | kahneman2009conditions | 10.1037/a0016755 | Q8 | |
| 51 | hogarth2015two | 10.1177/0963721415591878 | Q8 | |
| 52 | hogarth2003deciding | 10.2139/ssrn.394920 | Q8 | open working-paper version of Gemini's "Hogarth 2005" chapter; the chapter is a pointer until a record is found |
| 53 | devito2021adaptive | 10.1145/3476080 | Q8 | |
| 54 | cotter2022practical | 10.1177/14614448221081802 | Q8 | |
| 55 | sharma2023it | 10.1145/3544548.3580709 | Q8 | |
| 56 | dogruel2021development | 10.1080/19312458.2021.1968361 | Q8 | |
| 57 | zarouali2021recommended | 10.1016/j.tele.2021.101607 | Q8 | |
| 58 | sotero2026development | 10.1016/j.techsoc.2026.103237 | Q8 | |
| 59 | harteis2013intuitive | 10.1016/j.edurev.2013.02.001 | Q8 | |
| 60 | popowski2026people | arXiv 2601.18966 | Q8 | |
| 61 | trippas2024re | 10.1145/3627673.3679588 | Q9 | |
| 62 | shen2016asymmetric | 10.1017/s1930297500003065 | Q9 | |
| 63 | shah2025using | 10.1145/3732294 | Q9 | |
| 64 | yang2026realworldshop | 10.18653/2026.findings-emnlp.740 | Q9 | was pointer; carded under R18 |
| 65 | guo2025vogue | arXiv 2510.21151 | Q9 | |
| 66 | wen2026made | 10.1080/10447318.2026.2719171 | Q9 | |

Q10: no new card. Silvio 2010 and 2019 are held; Thomas & Johnston and Williams need library copies.

**R19 (Roger, 3 Dec, evening).** "use opus 5.5 if you hit fable limits." Amends R10 for subagents: a search, fetch,
writer or verifier step that hits a Fable usage limit is rerun on Opus 5.5, and the card's Verification section names
the model. The writer and verifier of one card stay different agents. Drafting by hand in the main session is not
covered by this ruling.

## Delegated decisions, 4 Dec 2026 (lead, Claude Opus 5.5)

Roger, 4 Dec, on the open list in the lead's report of 3 Dec night: "do research and make the best decision". Each
decision below is the lead's under that delegation. Roger can reverse any of them; a reversal is recorded as a new ruling.

**D1. Drafting model: draft on Opus 5.5, starting now.** Replaces R10's clause that Roger switches the session to Fable
before drafting. Reasons: the course is due 15 Dec and Fable is limited until 9 Dec 2pm ET, which would leave about five
days for two full rewrites and Roger's read-aloud, the last gate. Waiting buys a different drafting model, not a check:
the 29 Sep Pangram test scored Claude's prose as machine-made whatever the model, so the protection is the marked
`[NEEDS: …]` places and Roger's read-aloud, and both need time. Everything else in R9–R17 stands: the draft is written
by hand in the main session; no subagent writes prose.

**D2. Commit locally, at the end of each stage; never push.** Settles the conflict between the repo CLAUDE.md (commit
after every step) and the global rule (commit only when asked) for this branch. A local commit is reversible and
protects about 220 cards of uncommitted work in a worktree whose stash stack is shared with other sessions. Pushing,
merging and any PR stay Roger's call. Before each commit the staged diff is scanned for secrets, and no PDF enters the repo.

**D3. P5's line: García García (2018) and Bhat (2025) go together, under the system's manner, not under character.**
Both vary only how unchanged output arrives (one word or one step at a time against all at once), and neither interface
has a persona. García García's authors rejected a human-likeness account on one study of 16 (`garciagarcia2018seeing`,
locus 10). Filing Bhat under character and García García elsewhere would split two like cases. So P5(a) is stated over
*manner* (the S10 brief's word: persona, apparent thought, a process shown working), and character is one kind of
manner. Consequence for row 1: a visible passage between states can raise a rating without informing (García García, m1
use), so P2 is tested on attribution accuracy against a known source, with ratings reported beside it.

**D4. The six uncarded run-4 leads.** Card two; leave four as pointers.
- Card `kahneman2009conditions` (Bentley, through Roger's Chrome): R17 names "intuitive governance tracking" as a coined
  term, and the standard account of when intuition can be trusted is the work the naming sentence must stand beside.
- Card `gielniak2011generating` if an author copy or a Bentley route is found: it is the robot work that generates
  anticipation, the technique row 3 adapts. If neither is found, it stays a pointer.
- Pointers only: `hogarth2003deciding` (Hogarth's own later statement, `hogarth2015two`, is carded); `avilamunoz2021communicative`
  (a secondary account of Novick et al. 2011, which is carded); `anonymous2026evaluating` (an anonymous submission under
  review, which a submitted paper should not rest on); `ostinelli2024unintended` (an interlibrary loan would not arrive
  in time for 15 Dec, and the request is Roger's to make).

**D5. Q10 books: no library copies needed.** Silvio (2019) and Silvio (2010) are held and carded. Thomas and Johnston
(1981) stays cited only as Lasseter (1987) and Chang and Ungar (1993) quote it, as `../COURSE_PAPER.md` already says;
no page of it is cited. Williams is not cited. Gemini's Q10 page numbers are never used.

**D6. Run 5 (`dxda-lib-2026-12c`), ceiling 15.** The OpenAlex screen found evidence against P2, P4 and P5 as drafted;
a draft that does not meet it would overstate. Carded through S4–S8 like every other run, on Opus 5.5 (R19):
- Against or testing a proposition: Pak 2024 (P5), Zhang & Abdullah 2026 (P5), Krämer 2025 IVA (P5), Knor 2026 (P2, P4),
  Bo 2025 (P4, P5), Zindulka 2026 (P2), Konopka 2026 (P5), Gómez 2024 (P5).
- Needed for a claim of novelty or a comparison condition: Lachman 1997 (m7, c9; checked before any gap sentence),
  Kruse 2022 (P7), Wallat 2025 (row 1, label faithfulness), Sharma et al. 2022 "Romancing the Algorithm" (Q8).
- From D4: Kahneman & Klein 2009, Gielniak & Thomaz 2011.
- One slot is spare. The other shortlist entries and the near misses stay in `triage/SCREEN_openalex_rerun.md`.

**D7. PAPER.md line 235 (§6), flagged for v2; not a wrong fact, an overreach.** "P4 bets on an explicit cue about the
rule doing what motion cues did not" overstates. Its first clause is right: neither read test found an anticipatory cue
that raised accuracy (Szafir et al., 2014; Takayama et al., 2011). But motion shaped for the watcher's inference has
sped correct inference: legible against predictable motion cut coordination time by 33%, with 17 of 18 participants
faster (Dragan, Bauman, Forlizzi & Srinivasa, 2015, §5.1, p. 6; `dragan2015effects`, loci 12 and 17). That study
measured speed to a correct inference, not accuracy, and changed no rule. v2 narrows the clause to accuracy and cites
Dragan et al. (2015) as a contrast. This entry goes into `CHANGES_v2.md`.

**D8. Semantic Scholar legs.** The API still returned 429 at 05:40 ET on 4 Dec. A background loop retries every
20 minutes and runs the 54 owed legs when the API answers. The draft does not wait for them; any hit that bears on a
claim is screened and, if it matters, reported to Roger before the draft is final.

## R20–R22 (Roger, 4 Dec 2026, on the paper plan)

Plan: ~/.claude/plans/agile-prancing-flamingo-of-d2b974b1-0aac-4a41-abdb-b727e474cfbb.md (approved).
- **R20.** Write COURSE_v2 and PAPER_v2 together (R12 stands). The course paper follows the PHD1750/HF700 Final
  Scholarly Paper requirements: six sections (Introduction; Relevant Theoretical Foundations; Analysis and
  Synthesis; Implications; Connection to Research Agenda; Conclusion), APA, 10–15 pages of body text.
- **R21.** "Algorithmacy is the foundational framework for DXD." The paper argues that deciding through the
  intermediary is predominantly an animation problem rather than a text problem, then shows how that takes up the
  course's topics.
- **R22.** The research-agenda section is written into the paper and connects to both the Algorithmacy dissertation
  and the Spaces in the Stream programme; Roger's PHD1750 proposal v2 ("Spaces in the Stream: How People See AI",
  ~/Downloads/PHD1750 Paper Proposal v2.pdf) goes into it, reframed from text to animation.
- Run 6 (`dxda-lib-2026-12d`, ceiling 9) cards the proposal's sources the paper will cite.

## R23 (Roger, 4 Dec 2026, on the review package's D2)

Verbatim: "animation means pixelated images telling a story.  the way the user enages is through an image, even when its an image of text.  how that text is displayed, in what order, with what content is animation.  write up both papers. the ournal article AND the paper that confroms to teh course requiremetns"

Applied: the thesis defines animation as a sequence of rendered images that tells a story; text on a screen is an image of text; display, order and content are together the animation. The "no seat for the pacer" argument is withdrawn (SYNTHESIS B1). Both papers rewritten as v3. Open decisions D1, D3, D4, D5 proceed on SYNTHESIS's recommended options and are flagged in the drafts: D1 [NEEDS]; D3 option (c), bounded compatible update with the cue as auxiliary, the "passes Hunt 2026b's test" claim dropped; D4 the R17 names kept, Paper 2's divergence flagged; D5 [NEEDS], study described as a course-scale test, not the triad test.

## R24 (Roger, 4 Dec 2026, on D1, D4, D5)

Verbatim: "the one i attacehd is the approved one.  algorithmacy is navigating opaque, cooptive, irreducibly triadic environments.  DXD is a concept for this paper, not the dissertation and its derivatvie of algorithmacy."

Applied: D1 — the attached PHD1750 Paper Proposal v2 (Spaces in the Stream) is the approved proposal; Note 11 withdrawn. D4 — algorithmacy defined as navigating opaque, co-optive, irreducibly triadic environments, in both papers; the Paper 2 divergence flag withdrawn. D5 — DXD is this paper's concept, derived from algorithmacy, not a dissertation paper; the "design arm of my dissertation" sentence and its [NEEDS] withdrawn.

## Run 7 (`dxda-lib-2026-12e`), S3 approvals (lead, 4 Dec 2026)

### F23 (`triage/RUN7_A.md`)

- **Approved as new cards (15):** ranks 1–15. Pre-approved targets: Rayner 2016, Epstein & Robertson 2015, Ursu 2018, Harvey & Walker 2018, Kang & Muter 1989, Berney & Bétrancourt 2016, Spanjers 2012, Huff et al. 2012, Zhou et al. 2025, Tversky et al. 2002, Guo et al. 2023, Hur et al. 2026, Ploetzner et al. 2021, Simons & Rensink 2005, Masson 1983. Order of carding follows rank. Rows that cut against P0/P4b/P5b (Ursu, Huff, Tversky) are carded *because* they cut against; the cards must state the direction from the text, not from the triage guess.
- **Skipped:** rank 16 `lee2006using` (manner/emotion, not comprehension or choice).
- **Upgrades (4):** U1 `zacks2009segmentation` (local text ~/phd1750-litreview/texts/zacks2009.txt); U2 `zhu2026just` (local text ~/phd1750-litreview/texts/zhu2026.txt); U3 `sun2026when`, one card naming both the CHI EA record 10.1145/3772363.3798613 and arXiv:2606.25489, loci from the arXiv text, with the card saying which version each locus comes from; U4 `xiao2025streaming` from arXiv:2504.17999 (the Spaces note's full-text claim is not backed by a held text, so it is carded here).
- **Pointers:** steyvers2025large, fernandes2026explaining, salvi2026, tan2026impact, gonzalez1996does.
- **Open item 1** (OpenAlex/S2 rerun) is queued for 00:15 GMT 5 Dec (task bpr6nxk3o); hits are screened as a supplement, not a re-triage.
- **Git (open item 5):** standing ruling D2 (local commits, never push) governs this run over the repo CLAUDE.md push rule.

### F24 (`triage/RUN7_B.md`)

- **Approved as new cards (8):** ranks 1–8: cain2005dirt, loewenstein2011limits, sah2019understanding, inderst2012competition, benshahar2014more (ch. 4), qin2026when, inderst2012how, cain2011when. These are the conflicted-advice and disclosure rivals the papers do not yet name.
- **Held in reserve (ceiling):** ranks 9–12 (peer2021improving, lacko2010failure, hong2026user, park2026awareness) — carded only if the run ends under its ceiling of 50; ranks 13–14 skipped.
- **Upgrades (2):** U1 bernheim1986common (the research note is "reconstructed from working knowledge"; it must not be cited until this upgrade is read); U2 luguri2021shining (OA). U3 hargittai2020black is held at full text in monograph → pointer, not upgrade.
- **Pointers that bear on P2a and must reach the review:** salvi2026, wadi2026whom, tang2025ads, wu2026ads, loewenstein2014disclosure, plus the 46 keys in RUN7_B's pointer list.
- Running tally against the run ceiling of 50: F23 15 + 4, F24 8 + 2 = 29.

### F25 (`triage/RUN7_C.md`)

- **Approved as new cards (9):** ranks 1–8 (sorkin1985systems, berger2026beyond, stanislaw1999calculation, sarter1995how, endsley1995out, marusich2026human, benk2026same, endsley1995toward) and rank 12 peters2025interacting (it cuts against vigilance notices, which the review must weigh against vicente2026warning-type evidence).
- **Reserve:** ranks 9–10 (Wickens et al. 2003 SEEV; Wickens 2002). **Skip:** rank 11 Green & Swets 1966 (book; Stanislaw & Todorov 1999 carries the computations the study needs).
- **Upgrades:** none this run. U1 norman1986cognitive needs the CRC e-book chapter (Bentley coverage unchecked) → owed in POINTERS; U2 mosier1998automation skipped.
- Tally: F23 15+4, F24 8+2, F25 9 = 38 of the ceiling of 50; F26–F29 get at most 12.

### F26 (`triage/RUN7_D.md`)

- **Cards approved (3):** lachman1997animist (novelty check, F29's anchor; MIT DSpace needs Roger's browser), rayner1998unspaced (spaces removed → rate fell; ScienceDirect CAPTCHA → Roger or ILL, never attempted), kaplin1999puppet (card if a copy can be had; else pointer).
- **Upgrades:** U1 silvio2019puppets (ch. 1 with notes) and U2 silvio2010animation approved, owed to the browser list: they settle where the definition the papers attribute to Silvio actually appears (p. 52 is the last page of ch. 1; neither record contains the words). Until read, the papers should cite the definition "as quoted in Stark, 2024".
- **U3 thomas1981illusion: D5 governs** (cited only through Lasseter 1987 and Chang & Ungar 1993; no copy). The brief's "prefer upgrades" yields to D5. U4 lamarre2009anime skipped (not cited).
- **Correction to D5's wording:** D5 says Silvio 2019 and 2010 are "held and carded"; they are carded at metadata and abstract depth only, not held in full. D5's conclusion for Thomas & Johnston stands; for Silvio it is superseded by U1–U2 above.
- **Pointers:** saenger1997space (history only), stark2024principles and burrell2016how (both full_text in the monograph library). Those two cards confirm PAPER_v3/COURSE_v3 §1 Note 3: the sources say "activities" (Stark & Vanden Broeck, abstract) and "technical illiteracy" (Burrell, abstract), not "behaviors" and "technical specialization". Already flagged in Note 3 (F7–F10); the review restates it as a confirmed wrong fact.
- **Metadata fixes owed (no copy needed, S8):** thomas1981illusion subtitle and publisher (Abbeville, OL4266737M); lamarre2009anime subtitle (OL24115832M).
- **Git:** RUN7_B/C paraphrase D2 as "commit nothing"; D2 is "commit locally per stage, never push". Lead commits at stage end.
- Tally: 38 + 3 = 41 of 50; F27–F29 get at most 9.

### F27 (`triage/RUN7_E.md`)

- **Cards approved (4):** hale2026ai (P6, AI mediator), erlei2022for (P6/P3b, counterparts refuse or tax an AI delegate), yildirim2023investigating (P7, guideline use), biswas2026belief (P4c and §7.5, belief updating at about half the Bayesian rate).
- **Reserve:** nolteernsting2025european (ranking-transparency rules), li2026learning, kobiella2025when (counter to hale).
- **Pointers that the review must use:** alavi2026when (monograph and dxdfound, full_text: seller-side inference recovers willingness to pay "nearly one-for-one", slope 1.00; leakage "cannot be mitigated at the prompt level", p. 1) and liu2026sovereignnegotiation (dxdfound, full_text v2: agents disclose the principal's reservation value). These are direct evidence against P3b's "untested" status; P3b wording is Roger's call. zhu2026choose stays a pointer (main text read).
- Tally: 41 + 4 = 45 of 50; F28–F29 get at most 5.

### F28 (`triage/RUN7_F.md`)

- **Cards approved (2):** choi2026im (CC BY; screen-reader and voice users of ChatGPT; bears on R23's "image" wording) and halbauer2022brand (closed; voice-shopping order effects; browser list; swap to reserve R4 sollfrank2026 if Bentley fails).
- **Pointers the review uses:** zhu2025automated (agent-to-agent sales; buyer agents reveal budgets; P3b), schimmelpfennig2025humanlike (culture), jones2026animating (Silvio's animation applied to voice). 
- Owed to the SEARCH_LOG: Consensus legs from RUN7_E and RUN7_F (lead logs at S10).
- Tally: 45 + 2 = 47 of 50; F29 gets at most 3.

### F29 (`triage/RUN7_G.md`, novelty check)

- **Lachman 1997 obtained** (MIT Media Lab IC group's open copy; DSpace refused with 429, not bypassed). Stored as `lachman1997animist` with sha256 0a43e880…; text layer decoded (29-code-point shift). Lead hand-checked the two decisive p. 36 passages ("negotiates with the site-based agent", "how much it wanted to reveal about its user") and the citation of Gonzalez 1996 in the decoded layer: all present. Card approved in F26; to be written now.
- **Cards approved (3):** gonzalez1997animation (Wiley; browser list), jaiswal2026decision (open preprint), henzluehrmann1989pilot (SAGE; browser list), in place of dessart2011showing (title only), because "the one test" sentence should die on a text read in full, not an abstract. Dessart → reserve.
- **Verdicts adopted for the review (to be re-checked when the cards are read):** PAPER l. 97 "the one test against decisions" dies as worded; l. 113 and 115 narrow (Lachman's user agent negotiates with a site agent and chooses how much to reveal); l. 133 and 205 / COURSE l. 172 precedent lists narrow (add Lachman, González & Kasper); the final "I found none" clause survives with all three terms.
- Tally: 47 + 3 = 50 of 50. Ceiling reached; further items go to POINTERS (owed).

## Roger's rulings, 5 Dec 2026 (SYNTHESIS Part A and REVIEW_RUN7 §7)

- **R25 (D3):** option (c) stands as applied in v3. The bounded, backward-compatible update is the cognition move; the cue is auxiliary.
- **R26 (D4):** keep the R17 competency names in both DXD papers, with a note that Paper 2 words them differently. Change the Conclusion's "opaque, binding, adaptive" (the Lima triple) to R24's "opaque, co-optive, irreducibly triadic".
- **R27 (sound):** scope limit. One sentence: the model covers visual streams; voice is left for later work (Jones 2026 as the pointer).
- **R28 (display):** display stays an equal third term. REVIEW_RUN7 fix P2's narrowing is declined. The display nulls (Sun 2026; Kang & Muter 1989; Rayner 2016) are answered in §7.1 / "What Cuts Against the Model" as a limitation.
- **R29 (P3b):** restate the proposition so that it can still fail in people, given that it already fails for agents (Alavi & Nozari 2026; Liu 2026; Zhu et al. 2025). Wording is Roger's; Claude offers candidates marked [C:].
- **R30 (H5):** drop H5; keep reader pacing as a manipulation check (Berney & Bétrancourt 2016 favours system pacing). Frees words for fix P5.
- **R31 (rivals):** name all three in PAPER: SEME (Epstein & Robertson 2015), common agency (Inderst & Ottaviani 2012), RSVP (Rayner et al. 2016). Each needs an equal cut (PAPER at 9,997/10,000).
- **R32 (browser list):** fetch all 28 approved works in Roger's Chrome via the Bentley proxy; file the three interlibrary loans.
- **D5:** treated as answered by R24 (DXD is this paper's concept, not a dissertation paper). The [NEEDS] item becomes a sentence saying so; the study is not "the model's first test" (SYNTHESIS D5, last bullet).
- **R33 (5 Dec, outline):** review and refine the course-paper (HF700) outline into OUTLINE_v3, with better language for the issues and built to stand in any doctoral course. Written by hand in a session Roger switches to Fable (`/model`), not by a subagent; the by-hand rule holds (as R10). Today's browser fetches are in `library/triage/FETCH_2026-12-05.tsv`; the browser work is paused.
- **R33, done (5 Dec):** `OUTLINE_v3.md` written by hand on Fable 5.2 in the main session. It reviews COURSE_v3's structure (ten findings), states the thesis as four claims with fail conditions, fixes one definition per term, lists wording changes (Roger's sentences flagged only), outlines the six sections with a word budget, and specifies the study. New findings for Roger: the approved proposal's Gibson (1979), O'Regan (2011) and Wolfe (2021) are absent from v3; P0 holds "information" constant while varying content selection; H3 predicts a null and needs an equivalence bound; with two primary contrasts the sample is 41 (dz 0.5) to 109 (dz 0.3), not 34 to 90; PAPER_v3 l. 195 mislabels its figures "normal approximation". Open items are in the outline's §9.

## Roger's ruling, 5 Dec 2026 (afternoon): start from scratch

- **R34 (restart).** Roger, verbatim: "we need to start from scratch. teh observation is that AI interaction is more about animation rather than text. AI is opaque, cooptive, and fundamentally triadic. Animators are experts at naviagting those environments when they use stop motion animation. what strategies do they use to get their story and help the audeience suspend belief, and how can we apply those saem techiqnues to Human AI interactions".
  - **Kept:** the observation (R21's thesis wording) and R24's sentence on algorithmacy.
  - **Set aside until Roger says otherwise:** the selection rule, the placement rule, the three moves, P0–P7, the study design, and OUTLINE_v3 as the plan for the rewrite. COURSE_v3, PAPER_v3 and OUTLINE_v3 stay on `main` as the record. R23's definition of animation is neither kept nor withdrawn; stop motion is now the case.
  - **Not ruled:** whether the restart covers the course paper (due 15 Dec, tied to the approved proposal), the TIES paper, or both.
  - **First search, same day** (`library/SEARCH_LOG.md`, section H). The library held no card on stop motion. Sources found and their reading status are in the log. Three findings for Roger: (1) puppet scholarship describes the audience's state as "double vision" (Tillis, 1992, as reported by Grant, 2020; Tillis not read), not as disbelief suspended; (2) in the puppet triangle the animator stands behind the puppet (Flabat, 2022; Stark, 2024, p. 1668), which is the operator's seat in algorithmacy and not the navigator's; (3) I found no work that applies stop-motion craft to human–AI interaction in Consensus (29 records) or OpenAlex (seven phrase pairs) on 5 Dec, while puppetry and animation in general are already applied to chatbots and robots (Bates, 1994; Ribeiro & Paiva, 2012; Pinhanez, 2017; Lewis et al., 2026, all held).

## Run 8 (`dxda-lib-2026-12f`), 5 Dec 2026: deep research for R34

Roger asked for a plan of deep research "to track down all these issues" and approved it the same day
(`~/.claude/plans/purrfect-prancing-torvalds-…md`). His four answers, verbatim where quoted:

- **R35 (size):** "45 cards, 1 day". Target 45 counting depth upgrades; ceiling 50. Cards the lead has not
  hand-checked by the end of the day stay unindexed and are listed in the run report.
- **R36 (seeds):** "Laika (wildwood), The Proud Family, Chris Lavis". Read first in F30 and F31. Flag for
  Roger: *The Proud Family* appears to be drawn animation, not stop motion (`RUN8_S0.md` §4); the run uses it
  as the drawn-animation contrast unless he meant something else.
- **R37 (trade sources):** trade press and published interviews are admitted, labelled as testimony
  (`type: web`, URL and page date), and kept apart from scholarship in every verdict.
- **R38 (paywalled copies):** Roger allows automatic downloads for the Bentley proxy in Chrome himself; the
  lead saves copies to the local folder. Until the setting changes: read in the page, one PDF a site.

Issues q0–q12 and their rival answers are fixed in `RUN8_S0.md` §2, written before run 8's searches.
Four rows (q3, q5, q6, and belief against double vision in q7 and q9) are modelling choices that reading
cannot settle; the review will report the evidence under each answer and leave the ruling to Roger.

### Run 8, S3–S4: what was carded and why (lead, 5 Dec 2026)

**Selection followed access, not triage.** The database search (S2) was slow: Semantic Scholar returned
HTTP 429 on most requests and each facet took about ten minutes. To hold the one-day limit (R35) I chose
works to card from three lists that existed before the search finished: the decisive list in `RUN8_S0.md`
§6, the anchors the facet writers confirmed by record in `FACETS_8_A.md` and `FACETS_8_B.md`, and Roger's
seeds (R36). A work was carded if a full or partial copy could be had on 5 Dec through an open copy,
Project MUSE, SAGE, ProQuest or the ACM full-text page. Triage of the search hits (`triage/RUN8_A.md`,
`RUN8_B.md`, `RUN8_C.md`) is therefore a check for misses made after carding, and its ranked misses are
reserves, not approvals.

**Carded: 45 of a target of 45; ceiling 50.** By facet of first listing:

| Facet | Cards | Keys |
|---|---|---|
| F30 craft in practitioners' words | 12 | purves2012stop, gasek2013frame, shaw2017stop, lepot2023understanding, coyle2026fall, pearson2026wildwood, bennett2026behind, sarto2026why, mitchell2025girl, davis2025chris, guillen2007madame, mihailova2021coraline |
| F31 what only stop motion has | 11 | torre2021replacing, harris2021mixing, mihailova2021armatures, owen2021world, frank2016traces, voci2023paraanimation, wilson2018diagrams, maselli2018evolution, livingstone2025virtual, livingstone2026virtual, tillis1999art |
| F32 working conditions | 1 | omidvarnia2025dichotomies |
| F33 the triangle and the seat | 5 | grant2020objects, flabat2022experience, barker2019intersubjective, tillis1996actor, kaplin1999puppet |
| F34 what the audience does | 6 | diazbarriga2024in, sussman1999performing, clark2023social, kuhn2005magic, hetherington2017make, korywestlund2016transparency |
| F35 belief in AI characters | 9 | peter2025benefits, diefenbach2026why, so2026beyond, maeda2024when, metzger2024empowering, coghlan2024anthropomorphizing, osler2026hallucinating, ivarsson2023suspicious, jaidka2026why |
| F36 prior transfers | 1 | albadry2019possibilities |

The counts are by each card's first-listed facet, computed from the frontmatter; most cards list two.

Two of the 45 are depth upgrades of keys held in the sibling library ptanim (`clark2023social`, abstract to
full text; `kaplin1999puppet`). Seven are testimony (R37).

**The weak side.** Sixteen cards list F32, one of them first; none is a labour study: no source read today describes who
approves, schedules and pays a stop-motion animator from the animator's side except passages in Purves,
Shaw and Livingstone. Gambrell (2011), the one article on the work process of stop motion, is not licensed.
q5 therefore rests on thin evidence whatever Roger rules.

**In hand, not carded.** `deloache1997credible` (SAGE PDF, 6 pp.) and `bell1999puppets` (Project MUSE
text): fetched as background for F34 and F33 and set aside when the count reached 45. Five PDFs fetched in
the morning for run 7 also await cards (`gonzalez1997animation`, `guo2023first`, `choi2026im`,
`cain2005dirt`, `bernheim1986common`).

**Not obtained.** Listed with identifiers and reasons in `BROWSER_LIST.md`, "Run 8". The ones that bear on
a verdict: Tillis (1992), so "double vision" has no source read in this library; Walton (1990), in print on
the shelf at Bentley; Crafton (2012); Gambrell (2011); the four *Crafty Animator* chapters; Purves (2014);
Hamilton (2015); Darlington (2018); Bernini (2025).

**Seed check (R36).** *The Proud Family*: no source read today names its technique, and nothing found
describes it as stop motion. No card uses it. It stays a question for Roger.

**Mistakes on my side, corrected or recorded.** (1) I ran `quote_check.py --help`; the flag is not a help
flag and the tool rewrote `QUOTE_CHECK.md` mid-run. The file was regenerated at S8. (2) I re-ran `fetch.py`
on `siskind2024would`, a card from run `dxda-lib-2026-11`; the script replaced its saved HTML copy with a
new download of the same length and a different hash. The card's 11 quotations are all still found in the
new copy, and `FETCH_LOG.tsv` has both rows. (3) Each browser copy passed through the system clipboard,
which overwrote Roger's clipboard several times.

### Run 8, S3: triage A (F30–F31), checked by the lead (5 Dec 2026)

`triage/RUN8_A.md` (Opus agent) screened 489 lines: F30 has 262 (Crossref 152, arXiv 72, Semantic Scholar
38) and F31 has 227 (138, 68, 21). OpenAlex returned HTTP 429 on all 18 queries and Semantic Scholar on 13,
so both facets rest mainly on Crossref. About 45 distinct works are on topic, most of them chapters of books
the run already holds. The seed queries found nothing on Lavis or on *The Proud Family*.

**My check.** I looked up four of the ten ranked records myself: Holliday 2018 (Crossref abstract), Linhart
2020 (DataCite), Sawicki 2012 and Choi and Ok 2026 (Crossref records; abstracts in OpenAlex). Titles, years,
authors and the quoted abstract lines match the note.

**Decisions.**
1. No card is added. The run is at its target of 45, and each further card costs a writer, a verifier and
   a hand-check.
2. Reserves, in order: `linhart2020how` (open access thesis, 10.25904/1912/5; q3, q4), `sawicki2012animating`
   (10.4324/9780080959405; q4, would date capture software), `giesen2017stop` (10.4324/9781315155036; q1,
   interviews with several animators).
3. q4: the note found no record against the reading that preview and clean-up are ordinary practice. One
   publisher's blurb supports it (Sawicki). It is a blurb and is cited as nothing more.
4. q3: two abstracts cut against answer A and go into the review as unread counter-cases: Holliday 2018
   (10.3366/EDINBURGH/9781474427883.003.0007) claims puppet-like acting for computer animation, and Choi and
   Ok 2026 (10.9728/dcs.2026.27.10.3075) describe a stop-motion look made with generative tools, with bad
   frames regenerated.
5. The rival queries for q1 and q2 found no work on the rival claims themselves. One title is unread:
   Guzmán 2018, "Acting as an Invisible Force in Animation".
6. Reruns owed: OpenAlex for the 18 queries after its daily budget resets; Semantic Scholar for the 13 that
   failed.

### Run 8, S3: triage B (F32) and triage C (F36), checked by the lead (5 Dec 2026)

**Triage B, F32** (`triage/RUN8_B.md`, Opus agent). 248 lines (Crossref 158, arXiv 70, Semantic Scholar 20,
OpenAlex 0); about 35 distinct works on topic. Nothing in it breaks the reading of q4 (preview and clean-up
are ordinary practice) or of q5 (direction and commissioning, no evaluating device that binds two parties).
It cannot show that no such device exists: OpenAlex answered nothing and Semantic Scholar one query of
nine. I looked up two of its records in Crossref (Traldi and Zuanon 2012; Okeda and Koike 2011) and read
loci 11 and 14 of the held card `tschang2010outsourcing`, which the note cites; all match. Gambrell 2011
does not appear in the F32 results.

Decisions: no card added from F32. Reserves: `traldi2012stop` (open access, Portuguese; three Wallace and
Gromit films from 1989 to 2005, so it could date the tools at Aardman), the post-production chapters of the
Gasek and Shaw books already held in part, `okeda2011working` (a survey of Japanese animators' working
conditions; drawn animation). q5 is worded "none found", never "none exists".

**Triage C, F36** (`triage/RUN8_C.md`, Opus agent, briefed to break the novelty claim). 37 queries of its own
in Crossref, arXiv, Consensus and the web, a citation snowball in OpenCitations, and the 277 lines of the
facet search. It found no work applying stop-motion craft to conversational agents, chatbots or language-model
interfaces. It flagged one robot paper it could not confirm: Madill et al. 2025 (CHI, 10.1145/3706598.3713996).

**My check of the flag.** I opened the article's full-text page in Chrome (the page is marked free access),
saved its text to the local folder (sha256 5ef697d9…, 17,470 words including page furniture) and read every
passage that mentions stop motion. The flag is confirmed: the authors made stop-motion animations with
3D-printed robot figurines and a wooden mannequin to prototype twelve movement patterns before programming
the robots, and §7.1.2 argues that stop motion is underused in HCI and HRI as a prototyping tool. The text
has no instance of "chatbot", "conversational" or "language model". I also read the abstracts of Bonanni and
Ishii 2009 and Kotsios et al. 2024 on their ACM pages; both match the note.

Decisions.
1. **q11 is narrowed.** The gap sentence is scoped to conversational AI and names Madill et al. 2025 and
   Bonanni and Ishii 2009 as stop motion used for prototyping.
2. **Wave 3, two cards**, taking the count to 47 against the ceiling of 50: `madill2025playing` (q10, q11;
   full text in hand) and `nasir2022questioning` (q8, q10; an open repository copy fetched by `tools/fetch.py`;
   the nearest measured test of revealing a hidden robot operator). Writer W10 and a separate verifier, then
   my hand-check.
3. Not carded: `kotsios2024only` (the ACM page gives the abstract only; the PDF is refused to scripts),
   `song2022costume` (IEEE; not tried at this point), `bonanni2009stop` (abstract only). All three go to the loan list.
   Correction, same day: I first wrote "IEEE, not licensed" for Song without trying it. The loan list
   shows that the IEEE institutional sign-in worked for two items on 3 Dec.
4. One mistake of mine that the note exposed: I ran my first Consensus query of 12:33 without saving its
   results; only the second and third were saved to the local folder. The query text is in `SEARCH_LOG.md`.

### Run 8, S3: F33 screened by the lead (5 Dec 2026)

`search/F33.jsonl`: 190 lines (Crossref 133, arXiv 52, Semantic Scholar 5, OpenAlex 0), 177 distinct titles.
I read every title. Most are noise: "puppet" as a configuration language, a political metaphor or a robot
platform. On topic and not held:

- Kruger 2006, "The Power of Double Vision: Tradition and Social Intervention in African Puppet Performance",
  *New Theatre Quarterly* 22(4), 324–335, 10.1017/s0266464x06000510. Crossref abstract read: the puppet is "at
  once a representative object without life" and enacts an imagined life. A second route to "double vision"
  for q7. Loan list.
- Coetzee 1998, "Visibly Invisible", *South African Theatre Journal* 12(1–2), 35–51,
  10.1080/10137548.1998.9687664: the conventions of the invisible puppeteer (title only; q6, q8). Loan list.
- Meerzon 2008, *Semiotica*, 10.1515/sem.2008.011: actor, puppet, video projection and spectator (title
  only; q6).
- Orenstein 2023, "A Puppet Being and a Puppet Doing", 10.4324/9781003096627-2 (title only; q6).
- Panagiotidis 2025, "Theatre in the Loop", arXiv 2508.03514: a rehearsal-based workflow for robot behaviour
  (title only; q10).

Held elsewhere: line 185 is Sun and Gualeni, held in ptanim as `sun2026between` (full text); it is a
pointer. No title places the stop-motion animator in a three-party relation, and none treats the animator's
seat. No card is added from F33.

### Run 8, S3: F34 screened by the lead (5 Dec 2026)

`search/F34.jsonl`: 286 lines (Crossref 171, arXiv 83, Semantic Scholar 32, OpenAlex 0), nine queries, 273
distinct titles. I read every title. Semantic Scholar answered three of the nine queries and OpenAlex none.

- **q12, gaze.** No title is an eye-movement study of viewers of stop motion or of a puppet film. The nearest
  is Batty, Dyer, Perkins and Sita 2016, "Seeing Animated Worlds", in *Making Sense of Cinema*,
  10.5040/9781501302978.ch-009: eye tracking of spectators watching the non-dialogue montage from *Up*
  (OpenAlex abstract, read by me; closed). The abstract calls *Up* an "animation film" and names no
  technique. Also returned: studies of gaze in live-action
  film viewing (Loschky et al. 2015, 10.1371/journal.pone.0142474; Hutson et al. 2017,
  10.1186/s41235-017-0080-5; titles only) and one chapter on shot scale in animated films (Bálint 2018,
  10.4324/9780203731253-9; title only).
- **q8, the fade.** The query on a visible puppeteer whom the audience stops noticing returned reference
  entries on bunraku and nothing measured. Six titles treat gaze and misdirection in stage magic (Barnhart
  2014 and 2016; Kuhn 2008; Hergovich 2016; a 2010 article on inattentional blindness; Dwyer 2017); the
  library holds Kuhn and Tatler 2005 for that rival.
- **q7.** Kruger 2006 again (recorded under F33). One chapter of *Acting for Animators* pairs the willing
  suspension of disbelief with the uncanny valley (Hooks 2023, 10.4324/9781003289753-6; title only). DeLoache
  2000, 10.1111/1467-8624.00148, is the dual-representation study; `deloache1997credible` is in hand and
  not carded.

No card is added from F34. Batty et al. 2016 goes to the loan list as the first reserve for q12.

### Run 8, S3: F35 screened by the lead (5 Dec 2026)

`search/F35.jsonl`: 280 lines (Crossref 179, arXiv 81, Semantic Scholar 20, OpenAlex 0), nine queries, 266
distinct titles. I read every title. OpenAlex answered no query. Semantic Scholar answered one of the nine,
the ELIZA query, and its 20 records are off topic.

- **Recall is low.** Of the 13 cards tagged F35, the search returned two by DOI: Peter et al. 2025 and
  Metzger et al. 2024. It also returned the held Shanahan et al. 2023 and two seamful-design works in the
  lab registry (Chalmers 2003; Ehsan et al. 2024). It did not return Diefenbach and Ullrich, So et al.,
  Maeda and Quan-Haase, Osler, Ivarsson and Lindwall, Jaidka and Cai or Coghlan, and it did not return
  Pataranutaporn et al. 2023. A "none found" for q9 from this search carries little weight.
- **q9, measured studies exist and are unread.** By title the search returned surveys and studies of
  companion-chatbot users. I read two arXiv abstracts.
  - Liu, Pataranutaporn and Maes 2024 (arXiv:2410.21596): a survey of 404 regular users of companion
    chatbots. Usage did not directly predict loneliness, and outcomes differed across seven user profiles.
  - Guingrich and Graziano 2023 (arXiv:2311.10599; journal reference *Oxford Intersections: AI in Society*,
    2025): users reported the relationships as beneficial to their social health, and perceiving the chatbot
    as more conscious and humanlike correlated with more reported benefit.
  - Titles only: Brandtzaeg 2022 (10.1093/hcr/hqac008); Wang 2026 (10.1016/j.chbr.2026.101386); Youn 2021
    (10.1016/j.chb.2021.106721); Brailovskaia (10.1016/j.chb.2026.109199; Crossref gives 2027); Budde 2026
    (10.1145/3820253.3831388); and seven titles on "AI psychosis" and delusion, among them Hudon 2025
    (10.2196/preprints.85799), Shimgekar 2026 (10.18653/2026.emnlp-main.20), Yeung 2025 (arXiv:2509.10970)
    and Mehta 2026 (arXiv:2604.25096).
- **q8, notices and seams.** Metzger et al. 2024 is carded. Titles only: Zhang 2024, "Explaining the Wait:
  How Justifying Chatbot Response Delays Impact User Trust" (10.1145/3640794.3665550), which also bears on
  q0; Dubiel 2022, "Conversational Agents Trust Calibration" (10.1145/3543829.3544518); Al-Othmani 2025, a
  scoping review of trust and conversational agent design (10.1145/3750069.3750090). The seamful-design
  query returned the two registry works and applications to software engineering and visualization. No
  title tests showing seams to users of a conversational agent.
- **The rival, attribution with no craft.** Xu 2022, "Deep mind in social responses to technologies"
  (10.1016/j.chb.2022.107321); Johnson, a thesis on mindlessness and the media equation
  (10.14264/uql.2017.397); Riehm 2026, "The Interpersonal ELIZA Effect" (10.3389/fpsyg.2026.1869060);
  Shrager 2024, "ELIZA Reinterpreted" (arXiv:2406.17650). Titles only. The library has `reeves1996media` as a
  pointer and `weizenbaum1966eliza` at abstract depth.
- **q0 and q12.** Zhou 2025, "Beyond Words: Infusing Conversational Agents with Human-like Typing Behaviors"
  (arXiv:2510.08912); Ouyang 2026, eye-tracked attention to the appearance of medical conversational agents
  (10.3390/jemr19020038). Titles only.

No card is added from F35: q9 already has more than the six cards the plan allows an issue. Liu et al. 2024
and Guingrich and Graziano 2023 go to the reserve list as first in line for q9; both are open access. The
review's q9 row now says "nothing measured in the works read in full" and reports the two abstracts.

## Run 9 (`dxda-lib-2026-12g`), 5 Dec 2026: three cards after an outside report

- **R39 (go):** Roger: "go", in answer to my recommendation of "a small card run on Chen, Ivins-Hulley and
  Gnewuch et al. (2024)". The three works are leads from an outside deep-research report on
  `ARGUMENT_250_R34.md` that Roger pasted the same day. The report is saved outside the repository and is not
  a source. The run has no search stage: each work was named, and I found each in an arXiv or Crossref record
  before fetching it.
- **What each card can change.** The issues and their two answers stand as fixed in `RUN8_S0.md` §2.
  - Chen, Zhu and Zheng (2026) bears on q0 and on the limitation ruled in R28. Its abstract reports that the
    same stored answer won fewer blind votes when shown at once than when streamed.
  - Gnewuch et al. (2024) bears on q8: it discloses human involvement behind a service chatbot.
  - Ivins-Hulley (2008) bears on q3, q6 and q7: it asks who performs in a stop-animated film. The run-8
    searches did not return it.
- **Pipeline.** As run 8: one Opus writer and one separate Opus verifier a card (R19), then my hand-check
  before indexing. Brief: `triage/RUN9_BRIEF.md`.
- **Fetched.** Chen from arXiv (v1, 25 pp.). Gnewuch from the KIT repository through OpenAlex (the INFORMS
  "Articles in Advance" PDF, 21 pp., marked "Copyright © 2023 The Author(s)"). Ivins-Hulley is an open-access
  web page with no PDF: `tools/fetch.py` logged it closed, so I saved the page with a plain request and made a
  text layer with numbered paragraphs (`provenance.txt` in its local folder).
- **Outcome (5 Dec).** Three cards written, verified (3 corrected) and hand-checked (3 index;
  `hand_check/part9.md`). Index: 312 cards. No verdict in the review's ledger changes; dated additions are in
  `../reviews/2026-12-05/REVIEW_RUN8.md`. Decisions I took at S7, each recorded in the card's Hand-check
  section: cite the author as Ivins-Hulley; treat Chen's blind vote as a judgement of the answer and leave R28
  as ruled; leave `registered_year` unset on `gnewuch2024more`; follow Table 5 where Gnewuch's text and table
  disagree.

## Model-paper search (`dxda-model-2026-12`), 6 Dec 2026

- **R39 (a model for the form).** Roger, verbatim: "Ok, now I want you to use Fable to plan out a search for a
  model paper.  We need to find a published, peer reviewed, well cited paper that makes this KIND of argument.
  it doesnt need to be related content wise at all, so dont limit to the current literature domain.  and avoid
  previosuly selected model papers, those are not good.  look far and wide.  plan out the search so that we dont
  get lost in context". He approved the plan the same day
  (`~/.claude/plans/purrfect-prancing-torvalds-of-3786a30d-4bd8-4b27-8c38-d6e4f696d448.md`).
  - **What I took "this kind of argument" to mean:** the R34 argument as written in `ARGUMENT_250_R34.md`.
    Roger saw that reading in the plan and did not change it.
  - **Where the run lives:** `../../model_search/`. `SPEC.md` there fixes the six moves, the gates, the
    scorecard, the exclusion list and the controls before the first query; `STATE.md` says where the run stands.
  - **What it is not:** a library run. It writes no cards and changes no outline or draft, and it ends with a
    shortlist for Roger to choose from.
  - **Defaults Roger saw and left as they were:** a floor of 150 citations (15 a year from 2017 on); full papers
    in archival proceedings count as peer reviewed; papers already in this library lose two points for
    distance; 5,000 to 14,000 words.

### The model, chosen by the lead on Roger's delegation (7 Dec 2026)

- **R40 (delegation).** Roger, verbatim: "you evaluate them all and make the call". It hands the choice of
  model to me. It replaces "Roger picks" in `../../model_search/SHORTLIST.md` and `STATE.md`.
- **M1, the model: Vera and Crossan (2004), *Organization Studies* 25(5), 727–749.** It is the one model for
  both form and words, for the course paper and the TIES paper.
  - **Why this one.** It scores 19 of 20 and meets every gate (`SHORTLIST.md`). Its sentences are the
    plainest of the three that clear the bar. Its evidence is practitioners' own books, which is what R34
    rests on. It gives the reason for its craft over the nearest rival (p. 728), and it states where the
    analogy stops (pp. 737, 743) and what is untested (p. 744). It is 8,700 words, under TIES's 10,000.
    Cornelissen (2004), from the same issue, judges theatre as a metaphor and does not count against this
    use of a craft's practice (`reads/cornelissen2004what.md`).
  - **How its structure carries R34.** Its three lessons map onto our three groups of strategies. Each
    lesson gives the craft first and the field second, so each group gives the animators' practice and then
    its design counterpart. Its Lesson 3, four techniques under headings that name both ends, is the form
    for the strategies inside a group.
  - **Against the others.** Kamoche and Cunha (19) gives every move its own passage, but its prose scored
    1, it is 11,600 words, and a quarter of it reviews earlier models that R34 has no counterpart for.
    Barrett (18) has our outline's order, but it is 13,350 words and its framing relies on epigraphs and
    exhortation. Chang and Ungar (17) has the nearest structure and the course paper's length. It is a source
    this paper cites, though, so a rebuild on its sentences would sit too close to it. Weick (16) carries
    properties of improvising, not practices.
- **M2, what is borrowed from elsewhere: structure only, no sentences.** Two devices that Vera and Crossan
  lack come from Chang and Ungar (1993): one table that pairs each strategy with its design counterpart
  (their p. 52), and a section of its own on where the transfer stops (their p. 53). Kamoche and Cunha's
  Table 3 is the second precedent for the table.
- **M3, the order of strategies and transfer: interleaved.** R34 carries each group across as soon as the
  group is described, as Vera and Crossan do. This replaces the strategies-then-transfer order of the
  earlier outline. The word budget decides it. At the 400 to 610 words an item that the papers in this run
  spend (`STRUCTURES.md`), ten strategies in two blocks would fill the course paper. Interleaving puts the
  ten in the table and spends the prose on three groups.
- **M4, the course paper.** The same model at about two thirds of its length: each lesson's share is cut in
  proportion, and the table carries what the prose cannot.
- **What stays open.** No paper of the 25 turns each strategy into a question for a designer, so R34 has no
  model for that step. Vera and Crossan turn each technique into a property a firm should have. The
  sentence-by-sentence rebuild needs a draft from Roger and starts only when he asks for it.
