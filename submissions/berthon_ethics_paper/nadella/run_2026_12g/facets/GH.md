# GH facet report: literacy history (run_2026_12g, stage D)

## 1. Header

Agent-drafted. The author has not reviewed it and none of the text is his. Drafter GH, 3 Dec 2026. Every item below
comes from a file saved this run under `~/iit-playground/berthon_ethics_local/run_2026_12g/GH/`; nothing is from
model memory. Nothing here is a sentence for the paper.

## 2. Counts by read status

| Status | n | Keys |
|---|---|---|
| Carded, partial-text (with page images for the quoted pages unless marked) | 11 | hunter1883report, arnold1889reports, lowe1862revised, bale1546first, washington1899future, phule1873slavery, kenez1980origins, richey1922selections, sharp1920selections, pole1815history (RESERVE), holdsworth1920press (RESERVE) |
| Carded, full-text | 0 | |
| BLOCKED | 3 | landon1935lestrange, kenez1985birth, johnston2016record |
| SKIPPED (RESERVE not needed or closed) | 1 opened, 11 not attempted | goldman2017islands opened, not carded; others in the log |

## 3. Entries

| Citekey | Record verified by | Read status | Tags (structure_sections) | Bearing |
|---|---|---|---|---|
| hunter1883report | archive.org item + title page; "W. W. HUNTER, President" in signature list (OCR) | paras. 143, 202, 587-591; images of pp. 88, 149, 513-517 | F1; E1; E3; E5; E10; correction; counter | supports E1, E3, E5; correction (1854/1858 despatches); counter (Bombay enrolment 592 -> 3,512) |
| arnold1889reports | archive.org 1889 Macmillan scan, title page | pp. 109-116, 124-125, 135-138; images pp. 124, 137 | F5; E14; E13; counter | supports E14; narrows (Cowie: system "works well" where allowances kept) |
| lowe1862revised | Historic Hansard page, column anchors | cc. 191-245 by search | F5; E14; E13 | supports E14 ("quantum", not "quality", c. 215); narrows E13 (Lowe hedges his promise) |
| bale1546first | UvA STC 848 pages; Basu edition's note on base text | Basu ed. pp. i-iii, 24-27, 40-42 | F1; F2; E10; E1; counter | supports E10; counter (Askew accepts Paul's bar on women teaching) |
| washington1899future | archive.org 1899 Small, Maynard scan, title page | pp. 140-145, 208-213; images pp. 145, 212 | F1; E1; E2; counter | supports E2; counter E1 (accepts educational and property test) |
| phule1873slavery | archive.org LoC copy, 1873, 117 [41] p. | English Preface pp. 1-17 (OCR made this run); images pp. 14, 16 | F1; F4; E5; E10 | supports E5, F4, E10 |
| kenez1980origins | PDF title page, Wilson Center server | pp. 1-2, 19, 24-29, 36-43 | F3; E7; E8; E14; counter | supports E7, E8; counter (Lenin's pre-October plan, p. 25) |
| richey1922selections | archive.org DLI 534291 scan, contents | Despatch of 1854 paras. 33-46, pp. 374-377; images pp. 374, 376 | F1; F2; E5; correction; counter | correction (para. 41); supports E5 ("suited to every station in life") |
| sharp1920selections | title page image (Calcutta, 1920) | Macaulay 1835 pp. 107-117; Auckland 1839 pp. 147-170 by search; images pp. 116, 152 | F1; F2; E5; E10 | supports E5, F1; narrows (both frame the restriction as a sequence) |
| pole1815history | archive.org 1815 New York reprint, title page (OCR) | pp. 22-26, 56-58, 66-67; images pp. 25, 57, 67 | F2; E6; counter | supports E6; counter (reading gives "clearer judgment", p. 57) |
| holdsworth1920press | Crossref 10.2307/786947 | pp. 841-843, 846-851, 853, 855-856 | F3; E7; E9; law; correction | supports E7, E9; correction (1695 lapse on commercial grounds) |

## 4. What each section in scope can rest on

| Section | Cards (read depth) |
|---|---|
| E1 the gate | hunter1883report (paras. 202, 587-589, images); washington1899future as counter (pp. 143-144) |
| E2 the self-justifying gate | washington1899future (p. 212, image: discretion in the "understanding" clause) |
| E3 the accommodated veto | hunter1883report (paras. 589 and 591, images: objectors may "set up a 'special school,' and apply for a grant-in-aid"; principle "applied with due caution") |
| E5 selective provision | sharp1920selections (pp. 116, 152, images); richey1922selections (para. 39, OCR; paras. 41-42, image); phule1873slavery (p. 14, image); hunter1883report (para. 143, image) |
| E6 literacy for docility | pole1815history (pp. 25, 57, 67, images) |
| E7 custody of the medium | holdsworth1920press (pp. 843, 847-848, 853); kenez1980origins (pp. 24, 26, 37) |
| E8 record over the voice | kenez1980origins (p. 39, resolution on papers "filled with decrees") - thin, one passage |
| E10 restriction by reader class | bale1546first (fol. 3, fol. 10); sharp1920selections; phule1873slavery |
| E13 oversold promise | lowe1862revised narrows it (c. 229: Lowe promised only one of cheap or efficient) |
| E14 mismeasured progress | arnold1889reports (pp. 124, 136-137, images); lowe1862revised (cc. 215, 229) |
| correction | richey1922selections (1854 Despatch para. 41); hunter1883report (1858 order); holdsworth1920press (1695) |
| counter | washington1899future; bale1546first; pole1815history p. 57; arnold1889reports p. 115; hunter1883report para. 202; kenez1980origins p. 25 |

## 5. Draft and Gemini checks; claims the sources contradict

Draft checks (DRAFT_v4 lines 460-468, 560-572, 726-746; words and locators against saved sources):

| Draft item | Source line / image | Verdict |
|---|---|---|
| Hunter 1883 para. 143 "the light must touch the mountain tops before it could pierce to the levels and depths" | hunter_djvu.txt l. 13872-13874; image PDF p. 106 = p. 88 | Words and para. hold. Narrow: the words are the 1841 remark of the President of the University Board (Madras), reported by the Commission, which adds that Mr Thomas "entirely disapproved"; "downward filtration" is the Commission's label. The draft's "officials preferred" generalises from one speaker in one presidency. |
| Hunter 1883 para. 587 "contribute to the local cesses ... which support the State primary schools ... have a claim to some return for their contributions" | l. 63722-63733; images PDF pp. 536-537 = pp. 513-514 | Holds (para. 587 runs pp. 513-514). |
| Hunter 1883 para. 589: 1858 Court of Directors, "open to all classes", low-caste boy refused admission | l. 63809-63822; image PDF p. 538 = p. 515 | Holds: Despatch No. 58 dated 28 April 1858, Dharwar, a low-caste boy "denied admission into the Government school". |
| Hunter paras. 202, 588 ("admitted in theory", "few or none", Dharwar "seceded at once") | l. 19633-19635 (image PDF p. 169 = p. 149); l. 63758 (image p. 514) | Holds. "admitted in theory" and "few or none" are para. 202; the Dharwar secession is para. 588. |
| Arnold 1889 p. 124 "it is now found possible, by ingenious preparation ... read, write, or cipher" | arnold1889_djvu.txt l. 4269-4273; image PDF p. 144 = p. 124 | Holds in the 1889 edition, General Report for 1867 (so "five years later" holds). A near-repeat is on p. 136 (1869), with "and cipher". |
| Lowe 1862 c. 229 "If it is not cheap it shall be efficient; if it is not efficient it shall be cheap" | lowe1862.html, between anchors column_229 and column_230 | Holds. Narrow: the preceding sentence says "I cannot promise ... economical ... I cannot promise ... efficient, but I can promise that it shall be either one or the other". |
| Phule 1873/1991 p. 22 ("expend profusely ...", "anything but just or equitable") | 1873 print p. 14, image | Words hold with two differences in the 1873 print: no comma after "raised"; "any thing" as two words. The 1991 edition and its p. 22 were not reached: locator unverified. |

Gemini checks (GEMINI_CHECK.md §4, GH line):

| Gemini claim | Result | Locator |
|---|---|---|
| Askew "know(s) Paules meanynge so well as he" | half: holds in substance; Basu's modern-spelling edition reads "I knew Paul's meaning so well as he"; old-spelling form and "know(s)" not found in pages read | Basu ed. p. 41, STC 848 fol. 10 |
| Washington "hold out a temptation for the election officer to perjure" | holds | p. 212 (image) |
| Kenez "57% illiteracy in 1926 (ages 9-49)" | not found in pages read: absent from Kenez 1980 (no literacy rates at all); in Kenez 1985, searched only in a copy of doubtful origin (locate only, not quotable), no 57% and no ages 9-49 found; that copy gives the 1926 census as 445 literate per 1,000 of the whole population, children included (to be confirmed by the library on the book, p. 157 in that copy) | kenez1980origins; kenez1985birth BLOCKED |
| Phule 1873 "virtual monopoly of all higher offices ... by the Brahmins" | half: holds against the 2013 web copy; the 1873 print reads "the virtual monopoly of all the higher offices under them by Brahmins" | 1873 print pp. 15-16 (p. 16 image) |
| Pole "meekness, Christian Fortitude" | holds (print: "meekness, christian fortitude, and resignation"); Gemini's 1816 is an edition date not seen | p. 25, 1815 New York reprint (image) |
| Lowe 1862 | holds | c. 229 |
| Macaulay 1835, Auckland 1839, Wood 1854 (as "downward filtration") | texts found in print; the phrase "downward filtration" does not occur in either minute's OCR; it is the 1883 Commission's term | sharp1920selections pp. 116, 152; richey1922selections p. 376; hunter1883report para. 143 |
| Landon "a menace to the community" | not tested (BLOCKED) | |
| Gu Yanwu; Wu Jingzi; Fitzpatrick; Cuba first-grade benchmark; Quigley 1997 p. 5 "lazy loafers"; Graff 2011 p. 24 "illiteracy is stigma" | not tested (closed or not attempted within the card cap) | |

Tally: holds 3 (Washington, Pole, Lowe); half 2 (Askew, Phule); fails 0; not found in pages read 1 (Kenez 57%);
not tested 7.

Counter-cases found (historical episodes that do not show the error the paper assigns, or show it only in part):

- Washington 1899 (pp. 143-144): a Black objector who accepts the literacy and property test and objects only to its
  unequal administration. Against reading the gate itself (E1) as what objectors opposed.
- Askew 1546 (fol. 10): she accepts that a woman "ought not to speak in the congregation by the way of teaching";
  her claim is to read and discuss, not to preach.
- Wood's Despatch 1854 (paras. 39-41) and the 1858 order (Hunter para. 589): the colonial authority itself named
  the higher-class bias as an error and ordered mass provision and open admission. The error was diagnosed from
  inside, though the 1883 Commission shows weak follow-through.
- Hunter para. 202: Bombay raised low-caste enrolment from 592 (1871) to 3,512.
- Arnold p. 115 (quoting Cowie): payment by results "works well" where managers kept the teachers' allowances.
- Pole p. 57: the same promoter who preaches submission also says reading yields "a clearer judgment of men and
  things".
- Holdsworth p. 856: English press licensing ended in 1695 because of complaints about monopoly, bad editions and
  scholars' access, not because Milton's liberty argument won.

## 6. Gaps and blocks

| Item | Status | Where a library user finds it |
|---|---|---|
| landon1935lestrange | BLOCKED: no database record; no open copy. Not carded from Spencer 1973. | Law Quarterly Review vol. 51 (1935), p. 272, in the bound journal or a legal research database holding the LQR back file |
| kenez1985birth | BLOCKED: CUP, OpenAlex oa_status closed; archive.org lending copy restricted; a community upload exists but is of doubtful origin (used only to look for the 57% claim) | Peter Kenez, *The Birth of the Propaganda State* (Cambridge University Press, 1985), doi 10.1017/cbo9780511572623; ch. "The Literacy Campaign" (p. 157 in the doubtful copy has the 1926 census figure) |
| johnston2016record | BLOCKED: Columbia UP, OpenAlex oa_status closed | Gu Yanwu, *Record of Daily Knowledge and Collected Poems and Essays*, trans. Ian Johnston (Columbia University Press, 2016), doi 10.7312/gu--17048 |
| Phule 1991 edition (DRAFT_v4's p. 22, p. 23) | not reached | *Collected Works of Mahatma Jotirao Phule*, vol. 1, *Slavery*, trans. P. G. Patil (Government of Maharashtra, 1991) |
| STC 848 old spelling (Askew fol. 10) | not reached (EEBO images by subscription) | Early English Books Online, STC 848, British Library copy, fol. 10 |
| goldman2017islands | opened, not carded (year unverified; cap) | Arcade/Republics of Letters vol. 5 no. 3 page, saved locally |
| Gertz 2012, Graff 2017, Quigley 1997, Ropp 1981, Wu 1973, Fitzpatrick 1970, Abendroth 2009, Carceles 1990, Lanoux 2021, Rex 2014, Walcott 1970 | not attempted (closed or cap) | see SOURCES.tsv rows |

Notes for the lead: (a) Hunter para. 591 quotations "be now re-affirmed ... applied with due caution" and the
"special school" sentence were read on the page image; the "indifferent" sentence is OCR only. (b) The Sharp and
Phule texts are tesseract OCR made this run (no text layer in the scans); every quotation marked "page image read"
was checked on the image. (c) The Kenez 1985 doubtful copy sits in its own folder, `kenez1985birth_LOCATE_ONLY/`;
nothing from it is quoted on any card.
