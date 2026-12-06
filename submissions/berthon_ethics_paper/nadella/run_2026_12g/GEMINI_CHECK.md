# G2: Gemini's claims checked against saved sources

*Lead (Claude, Opus 5.5), 3 Dec 2026, by hand. Lookups were run with `tools/find_in_card.py` and `tools/context.py`
(read-only; they print where a string occurs and nothing else). Each verdict below was read off the saved text.
Gemini's document is held locally (`berthon_ethics_local/run_2026_12g/gemini/`, hashes in SHA256SUMS); "A.3-n"
is its corrections table, "A.4" its source table.*

Verdicts: **holds** (Gemini is right and we were wrong), **half**, **fails** (our card and source stand),
**access** (Gemini only says it could not open the source; our card stands), **new** (claim rests on a source we
have not carded; it goes to a drafter as an unverified lead).

## 1. Gemini's sixteen corrections (A.3)

| # | Gemini says | Verdict | Saved source |
|---|---|---|---|
| 1 | Felt et al. 2015: 30.9→58.3% is not in the paper; the figure is 37→62% | **fails** | `felt2015.txt` L463–475, Table 5 (30.9%, 58.3%, lab); L48 and L556 (37%→62%, field). Both pairs are in the paper; they measure different things |
| 2 | Omnibus 2026/1744 amended art. 4 and deferred arts. 26 and 86 to 2 Dec 2027 | **half** | `32026R1744.txt` L169 (new art. 4 wording: holds); L612–625, art. 113(c) defers Chapter III §§1–3 to 2 Dec 2027 (Annex III) and 2 Aug 2028 (Annex I). Art. 26 sits in Chapter III §3, so it is deferred; art. 86 (Chapter IX) is not named |
| 3 | The "laugh or cry" remark is Las Casas's, not Oviedo's | **holds** | Fixes the brief (§2.5 E11), not DRAFT_v4, which already gives Las Casas. Oviedo's own wording still owed from `oviedo1853historia` |
| 4 | Pichai paragraph numbers off by one | **not an error** | `pichai2025remarks` counts the editor's note as P1; Gemini does not. Same text |
| 5 | UNESCO framework is by Miao and Shiohira, Lao only a contributor | **fails** | `unesco_students_mirror_youthguards.txt` @8042: "The framework was drafted by Fengchun Miao … Kelly Shiohira … and Natalie Lao"; Kralj is the contributor |
| 6 | QJE version has 5,172 agents and 15%; Table A.6 not checkable | **access** | Card and `arxiv_2304.11771.txt` already give 5,172 and 15%; Table A.6 Q1 0.527 is in the saved text. Page numbers in the QJE version of record still owed (L library) |
| 7 | Otis: +0.16 s.d., p = 0.07 not in the published paper | **access** | `osf_v3.txt`: "β = 0.16 s.d., p = 0.07" and "−0.08 s.d., p = 0.01". Whether *Management Science* kept the +0.16 is open: fetch the VoR (L library) |
| 8 | Liu & Wang: article 107260; GIGA says 18 months | **fails** (on 16) | `wps10870.txt`: "reached 209 of 218 economies"; 16 months in the same paper. Card already holds DOI …107260. The GIGA brief (row 180) is secondary |
| 9 | No "Quigley 2021" exists; use Quigley 1997 | **fails** | `lit_ethics_review/quigley2021naming/paper.txt`, DOI 10.35847/BQuigley.3.3.41. **Our gap:** the paper is saved but has no card |
| 10 | *L'Estrange*: Divisional Court; Landon 51 LQR 272 called it "a menace" | **holds / new** | The card already says Divisional Court. "menace" and "Landon" are not in `spencer1973signature`'s saved text: Landon goes to GH as new |
| 11 | "Tests of opportunity" is in the 1915 veto, not 1917 | **fails** | `pdfs/D/wilson17.txt` holds "tests of opportunity surely may be" in the 1917 message. Gemini did not open it |
| 12 | "14 Oct 2026" is not in the 2026 Annual Report | **fails** | `nadella2026building.txt` @23966: "Satya Nadella … October 14, 2026" |
| 13 | The 20M pledge rolls; "by 2028" unverified | **fails** on 2028; rolling dates are ours already | `smith2026we.txt`: "…credentials by 2028"; `elevate.txt` and `nadella2025shareholder.txt` (20M, two years); `spelhaug2026microsofts.txt` (17M). Gemini's five-date sequence is consistent with the cards; it adds nothing new |
| 14 | Tang et al. quotation not found | **fails** | `tang2025darkgui` card, p. 16 quote verified in run_2026_12 |
| 15 | Locators for Thomson, *Statutes*, Hunter, EWLP, Bhola, AFT, VRA s. 208 unverified; Easton 1758? | **access** | `thomson1759enquiry` card and djvu text: July 1757. Other locators are on verified cards. **But see §3: Hunter 1883 and Arnold 1889 have no card** |
| 16 | MSA §14(s)(viii)–(ix) numbering unverified | **access** | `ms_servicesagreement.txt` @83627: "viii. Third-party claims. You are solely responsible…" then "ix. Usage Restrictions … 1. To make decisions…"; card lines 44–45 match |

Kamperman DOI (A.2 Task 1, A.4): Gemini gives 10.1080/00091383.2026.2706419; card `kamperman2026ai` holds
…2706429. **fails** (typo in Gemini). The p. 36 quotation is on our card.

**Tally:** 2 hold (3; 10 in part), 1 half (2), 7 fail, 5 access only, 1 not an error. None of the failures touches a
sentence in DRAFT_v4.

## 2. Gemini's claims about works we have carded (A.2, A.4)

All found in the saved source unless marked.

| Claim | Card | Verdict |
|---|---|---|
| Keele: −29.8 Black, −2.2 white | keele2021suppressing | holds (appendix table) |
| *Davis v. Schnell* "arbitrary power to register or to refuse…", at 878 | davis1949davis | holds (`davis1949.txt`; the card quotes other p. 878 text, not this phrase) |
| *Jones v. Meehan* "naturally be understood by the Indians", p. 11 | jones1899meehan | holds |
| Jobin: "Featured in 73 of our 84 sources" | jobin2019global | **misquoted**: source reads "Featured in 73/84 sources" (`jobin.txt` @19391) |
| Bick et al. "does not require any technical expertise", p. 3 | bick2024rapid | holds; card gives printed p. 2 |
| Epoch: 47% a quarter | emberson2026plunging | holds |
| Epoch: five hyperscalers hold 71% of compute (Apr 2026) | — | **new**: not on our card; Gemini cites a staff page. GD seeks the Epoch primary |
| Microsoft diffusion 24.7 / 14.1; gap 9.8→10.6 | microsoft2026global | holds |
| OpenAI: "access to AI should be a right"; 10M Americans by 2030 | openai2025ai | holds |
| EO 14277 sec. 8(c) "enforceable at law" | eo14277 | holds |
| EC Q&A "guarantee any specific level" | europeancommission2026ai | holds |
| Kim & Routledge p. 77 "uniquely helps to complete informed consent" | kim2022why | holds |
| Martin 2019 "preclude individuals from taking responsibility" | martin2019ethical | holds |
| Dakar 50% improvement; EFA "17 out of 73" | unesco2000dakar, unesco2015efa | holds |
| Nadella AR 2025 "20 million people earn AI credentials" | nadella2025shareholder | holds |
| IMDA "user's own responsibilities", p. 4 | imda2026agentic | holds in source; not on card |
| Chamberlain "taught to read but not to write" | chamberlain2014looking | holds |
| Nama "paid by the users, patients, and citizens" | nama2026agentic | holds; Gemini's "and citizens the agents act upon" in A.2 is its own paraphrase in quotation marks |
| Amodei 2026 "lower intellectual ability (which is harder to change)" | amodei2026adolescence | holds |
| Amodei 2024 benefits "could be unevenly distributed" | amodei2024machines | **fails**: "uneven" does not occur in the saved essay; "talking your book" does |
| Hassabis "human experts" | hassabis2026ai | holds |
| Zuckerberg "without us or anyone else seeing your data" | zuckerberg2024open | holds |
| UNESCO "profit-driven AI platforms", p. 12 | unesco2024students | holds |
| Bartha "no known critical disanalogy" | bartha2019analogy | holds in source; Gemini's §4.3 locator to be read |
| Nadella Oct 2026 "separate the supply…", "emergency brake" | nadella2026models | holds on card (P5, P19). Gemini's "UNVERIFIED (secondary only)" is an access failure |
| Altman "cost of electricity", "too cheap to meter" | altman2025gentle | holds |
| AFT MOA "externally consequential actions off by default" | aft2026ai | holds |
| Spelhaug "healthy skepticism toward outputs" | spelhaug2026microsofts | holds |
| Smith & Crampton "under their control" | smith2026we | holds |
| Girdharry "did not follow a single path" | girdharry2026literacy | holds, but it is in Girdharry's article; Gemini credits the editors' introduction |
| Proctor & Rish p. 137 Graff citation | proctor2025song | holds |
| Nadella podcasts "pro tier", "benchmark hacking" | nadella2025how, nadella2025microsofts | holds |
| China MOE guide "Xi Jinping Thought"; "real-time monitoring" | moe2025guide | holds in source |
| EWLP "work-oriented" | unescoundp1976critical | holds |
| *L'Estrange* "wholly immaterial whether he has read" | lestrange1934graucob | holds |
| Gädeke "arbitrary power"; Hoeksema structural domination | gadeke2020mugger, hoeksema2025republican | holds in substance; Gemini marks both unverified (access) |
| Anthropic "all four layers working together" | — | **new**: not in `anthropic2025safeagents`; it is in the Apr 2026 *Trustworthy agents in practice* (row 15), GV |

## 3. What this check found wrong on our side

1. **Hunter 1883 and Arnold 1889 have no cards.** DRAFT_v4 quotes Hunter (paras. 143, 587, 589) and Arnold (p. 124),
   and lists both in its references (L965, L1000; Hunter "checked against page images of the archive.org scan"), but
   neither is in `CARD_INDEX.md` or `references.bib`. Both go to GH as new (intake rows 228, 252). The citation
   audit (task b) must cover them.
2. **Quigley 2021 has no card** though the paper is saved (`lit_ethics_review/quigley2021naming/`). To GS.
3. **Lowe 1862** ("cheap … efficient"): no card found by phrase. The audit must trace DRAFT_v4 L564–566.
4. `bick2024rapid`: Gemini says p. 3, card p. 2 (printed). Card stands; noted for the audit.

## 4. Claims that rest on sources not yet carded (to the drafters, labelled unverified)

GV: Pichai AI Impact Summit 2026 wording; Hassabis Nobel "kind of neutral … a geopolitical question" and *Masters of
Scale* "not ready"; Huang COMPUTEX 2023 "Everyone is a programmer now" (Gemini has press copies only, no timestamp);
Huang GTC 2026 "finds OpenClaw"; Altman–Brockman 30 Nov 2026 "evolving limits"; Anthropic Apr 2026 and the "93% of
permission prompts" figure (third-party only: stays UNVERIFIED unless the NIST filing is found); M365 Copilot
"Admins have full control"; consumer Copilot "you don't want us to review".

GP: Korea AI Basic Act dates (signed 21 Jan 2025, in force 22 Jan 2026), "meaningful explanation", KRW 30M,
grace period; Korea textbook reversal 4 Aug 2025; China K–12 AI Literacy Framework (Dec 2026, press only); India
SOAR partners, YUVA 8.53M, AI Governance Guidelines; Markey and Casar letters; Google class action of 1 Dec 2026;
the 12 June 2026 Commerce directive (Gemini cites no primary).

GH: Askew "know(s) Paules meanynge so well as he"; Gu Yanwu on the eight-legged essay; Wu Jingzi; Washington "hold
out a temptation for the election officer to perjure"; Kenez 57% illiteracy in 1926 (ages 9–49); Fitzpatrick; Cuba
first-grade benchmark; Macaulay 1835, Auckland 1839, Wood 1854; Phule 1873 Preface "virtual monopoly of all higher
offices … by the Brahmins"; Landon "a menace to the community"; Quigley 1997 p. 5 "lazy loafers" and Graff 2011
p. 24 "illiteracy is stigma" (both "as quoted in" a third work); Pole 1816 "meekness, Christian Fortitude" (Gemini:
secondary only); Lowe 1862.

GS: MLA essay (Gemini says read in full; we hold it uncarded); Lund & Teel abstract "consumer orientation"; Nama
2026b; Oleart & Flores Moleón 2026b p. 14; ISCAP 6753 levels; IAPQB 15 (517,477 SOAR enrolments) and 34;
Himmelreich 2023 abstract; Hao 2025; Bender & Hanna 2025.

GD: Epoch 71% compute share; QJE, *Management Science* and *World Development* pages of record; Gallup/Walton 2026;
MIT FutureTech *Price of Progress*.

## 5. Corrections to this check (after D and V)

- **"93% of permission prompts" (§4, GV).** Not "no primary". The figure is in an Anthropic engineering post of
  25 Mar 2026, already carded as `dxd_foundation/anthropic2026how` ("Claude Code users approve 93% of permission
  prompts", opening; Anthropic-authored). Gemini credits it to Anthropic's NIST filing and the April 2026
  *Trustworthy agents in practice* post; GV found it in neither (the filing is dated 9 Mar 2026, not April, and
  its only percentage is 16.4%, p. 10). Verdict on Gemini's claim: **fails on attribution; the number has an
  interested primary.** Found by verifier V-1.
- **AI Act art. 86 (§1 row 2).** Confirmed by GP and V-1 against the consolidated text: Omnibus Art. 1, point (40)
  rewrites AI Act art. 113; arts. 26(6)–(7) move to 2 Dec 2027 (Annex III) and 2 Aug 2028 (Annex I); art. 86 is not
  named and keeps 2 Aug 2026. "Half" stands.
