# RL facet report: law in practice (topic 1)

Agent-drafted. The author has not reviewed it and none of the text is his.

Drafter: Opus 5.5, stage D, 4 Dec 2026. Log: `RL.log.md`. Every card is `verified: pending`. Self-check with
`tools/precheck.py`: 0 field issues, 12/12 sha256 match, every quotation of 25+ characters located (output file deleted;
stage P regenerates it).

Question: do GDPR arts. 15(3) and 22(3), AI Act arts. 85-86 and Korea's Act give a person acted on by someone else's
AI system a record or remedy in practice?

## 1. Counts

| Read status | n | Cards |
|---|---|---|
| full-text | 7 | edpb2025implementation, cjeu2023ff, cjeu2023ft, cjeu2026brillen, beuc2026consumers, dexe2022explaining, ausloos2018shattering |
| partial-text | 5 | garante2024foodinho, garante2021foodinho, edpb2023guidelines, wp292018guidelines, fpf2022automated |
| abstract / secondary | 0 | |
| **Total cards** | **12** | (cap reached) |
| BLOCKED | 2 | amsterdam2023uber, arnesen2026comparing |
| CARDED already (no new card) | 10 keys | cjeu2025dun, cjeu2023schufa, euomnibus2026, eu2024aiact, euaiact2026dates, korea2025framework / korea2026enforcement / msit2026ai, kaminski2021right, wachter2017right |

## 2. Entries

| Citekey | Record verified by | Read | Tags | Bearing |
|---|---|---|---|---|
| edpb2025implementation | EDPB page (scout); PDF title page | full | law; F3; E7; counter | narrows + counter: art. 15(3) copy is enforced (fines, reprimands, notices), but ~74% of controllers had 0-10 requests in 2023 and copies are often incomplete; silent on automated decisions |
| cjeu2023ff | CELLAR CELEX 62021CJ0487 header | full | law; F3; E7; counter | supports: the copy is a faithful, intelligible reproduction of all data, incl. scores derived about her (para 26) and documents where needed (ruling 1); narrows: obtained only by litigation after the DPA refused |
| cjeu2023ft | CELLAR CELEX 62022CJ0307 header | full | law; F3; F4 | supports: first copy free, no reasons needed, even to build a claim against the controller (paras 38, 43, 68) |
| cjeu2026brillen | CELLAR SPARQL + text header (new, not in SOURCES.tsv) | full (provisional text) | law; F3; F4; counter | supports + counter: art. 82 damages for an infringed right of access (ruling 2); narrows: she proves damage and causation; a first request may be refused as abusive if the controller proves intent |
| garante2024foodinho | Garante docweb 10074601 (Reg. n. 675, 13 Nov 2024) | partial (§4.5, §§5-6, dispositive) | law; F1; E3; E8; counter | counter to L712-715: art. 22(2)(a) contract exception applied, yet the authority enforced 22(3), found human review not meaningful, fined EUR 5m, ordered contest + override; narrows: own-motion after a death, repeat of 2021, order to the firm not a remedy she holds |
| garante2021foodinho | Garante docweb 9675440 (Reg. n. 234, 10 Jun 2021) | partial (§3.3.6, dispositive) | law; F1; E3; counter | same pattern in 2021 (EUR 2.6m, 22(3) breach, no channel to contest); with 2024 shows no significant change in 3 years |
| beuc2026consumers | PDF cover | full | law; F3; E11; counter | narrows art. 86: on request only, displaced where GDPR applies (art. 86(3), BEUC's reading), no guidance as of Jan 2026, "risks becoming a purely formal obligation" (p. 11) |
| dexe2022explaining | Crossref/OpenAlex; PDF p. 669 | full | law; F3; E7; E11; counter | narrows art. 15(1)(h): 26 insurers, 2 no response, 3 empty, none exhaustive; secrecy and "not a decision"; only 3 clear breaches (delay) |
| ausloos2018shattering | Crossref/OpenAlex; Lirias PDF | full (advance-article pagination) | law; F3; E7; counter | narrows art. 15: 2017 test of 66 providers, 26% silent, 67% of answers insufficient, 22% satisfactory; human-in-loop sidesteps 15(1)(h) |
| edpb2023guidelines | EDPB page; PDF title + version history | partial | law; F3; E7 | supports in law: access covers credit scores and "algorithmic results"; art. 15(4) secrecy limit does not apply to the 15(1)(h) information |
| wp292018guidelines | EC newsroom; PDF title page | partial | law; F1; E3 | narrows L712-716: "necessary" read narrowly (less intrusive means test), 22(3) floor with "a simple way" to use it, no "token gesture" review |
| fpf2022automated | FPF page; PDF cover (authors) | partial | law; F1; F3; counter | counter: 70+ cases to Apr 2022, GDPR "effectively applied"; narrows: Amsterdam 2021 Uber cases, deactivations held not solely automated, access requests rejected as too general |

## 3. What each DRAFT_v6 line can rest on

| Line(s) | Claim tested | Verdict | Cards (read depth) |
|---|---|---|---|
| L27 | "only law gives the person a system acts on an enforceable record or remedy" | **supports**, with a narrowing | Every remedy found comes from law or a regulator, none from a firm's terms: garante2024foodinho, garante2021foodinho, fpf2022automated (partial); cjeu2026brillen, cjeu2023ft, cjeu2023ff (full). Narrowed: "enforceable" holds in law (damages, cjeu2026brillen ruling 2; DPA fines) but in practice the record is often late, partial or absent (ausloos2018shattering, dexe2022explaining, edpb2025implementation, full). |
| L79-80 | EU law gives "a record she can obtain or a remedy she can enforce" (arts. 15(3), 22(3); art. 86) | **narrows** | Art. 15(3): supported in law (cjeu2023ff, cjeu2023ft, edpb2023guidelines) and enforced (edpb2025implementation p. 28; cjeu2026brillen); narrowed in practice (ausloos2018shattering pp. 12-13; dexe2022explaining p. 693; edpb2025implementation pp. 12, 15-16). Art. 22(3): enforced by an authority against a contract-based system (garante2024foodinho) but not shown to reach the person as a route she uses. Art. 86: no evidence of use; see L604. |
| L604 | EU law gives a copy (15(3)), the right to contest (22(3)) and, for some high-risk systems, an explanation from the deployer (art. 86) | **narrows** (art. 86 most) | Art. 86: applies from 2 Aug 2026, not moved by the Omnibus (log; existing cards euomnibus2026, eu2024aiact); on request only, displaced where the GDPR right applies (art. 86(3); beuc2026consumers p. 7 n. 5); no Commission/AI Office guidance found (beuc2026consumers p. 4, p. 11; Commission Service Desk art. 86 page, log); no enforcement found. Also open: whether art. 86(1) bites before Annex III obligations apply on 2 Dec 2027 (UNVERIFIED, already on eu2024aiact). Arts. 15(3) and 22(3): as L79-80. |
| L605-618 | Korea's Act: explanation "to the extent technically and reasonably possible", no procedure, objection or remedy; fines do not reach the duty | **supports** (nothing new) | Existing cards korea2025framework, korea2026enforcement, msit2026ai: MSIT grace period "of at least one year" deferring investigations and penalties. Search found no reported investigation, fine or corrective order on the explanation duty (log; leads only). No official English text found (scout); "unofficial translation" stands. |
| L712-715 | art. 22(2)(a) lifts the prohibition where the stronger party's contract makes the decision necessary; even then 22(3) gives human intervention, a view, contest | **narrows / contested in part** | The bracketed 22(3) sentence is supported in law and in enforcement: garante2024foodinho (§4.5.1 last para: contract exception no answer to missing 22(3) measures; EUR 5m; order to provide contest and operator override), garante2021foodinho (§3.3.6), wp292018guidelines (p. 23 narrow necessity; p. 27 floor). This counts against reading the "accommodated veto" as leaving her nothing. It also shows the limits: the floor appeared only after an authority's own inquiry and was still missing three years after the first order. The SCHUFA para 52 quotation itself was not re-checked here (carded cjeu2023schufa). |
| L716 | "The stronger party writes the contract." | **supports** (as fact of the cases) | garante2024foodinho §4.5.4: contract "che ha ad oggetto una prestazione lavorativa effettuata mediante la piattaforma digitale"; the company invoked art. 22(2)(a) (§4.5.1). |
| L821 | §7 precedent: GDPR art. 22(1) as a prohibition in principle (*SCHUFA*, para 52) | **supports** (no new case) | CELLAR SPARQL (log): no CJEU judgment on art. 22 or automated decisions after SCHUFA other than C-203/22 (cjeu2025dun, carded), as indexed on 3 Dec 2026; wp292018guidelines p. 23 reads art. 22(1) as a general prohibition. |
| L823 (third duty: a copy of her part of the record) | | **supports as precedent, narrowly** | cjeu2023ff, cjeu2023ft, cjeu2026brillen: the GDPR copy is broad, free, purpose-blind and backed by damages, but covers her personal data, not an agent's action log that is not her personal data. |

## 4. Claims in DRAFT_v6 the sources contradict

- None contradicted outright.
- L712-715, read alone, can suggest the contract exception leaves the person exposed; `garante2024foodinho` and `garante2021foodinho` show an authority enforcing the 22(3) floor against exactly that exception and rejecting token human review. The bracketed C-edit at L715 is in line with this; any sentence that implies the floor is paper only would be contested.
- L604 lists art. 86 beside arts. 15(3) and 22(3) as if of the same standing. The sources show a difference: 15(3) has CJEU case law, enforcement and damages; art. 86 has applied only since 2 Aug 2026, has no guidance, may be displaced by the GDPR (art. 86(3)), and its own advocates call it at risk of being "purely formal" (beuc2026consumers p. 11).
- Scout notes resolved: (1) the Digital Omnibus did not move art. 86's date (no amendment; general date 2 Aug 2026); (2) no CJEU art. 22 judgment after SCHUFA beyond C-203/22, confirmed by a CELLAR metadata search, but a new art. 15 judgment was found and carded (C-526/24, 19 Mar 2026, `cjeu2026brillen`); (3) no Commission/AI Office guidance on art. 86 found, corroborated by BEUC (Jan 2026) and the Commission's own Service Desk page (4 Dec 2026).

## 5. Gaps and blocks

| Item | Status | Where a library user finds it |
|---|---|---|
| amsterdam2023uber (Gerechtshof Amsterdam, 4 Apr 2023, ECLI:NL:GHAMS:2023:804 Ola; Uber ECLIs UNVERIFIED) | BLOCKED: rechtspraak.nl and its open-data API return 403 to this client (3 attempts) | uitspraken.rechtspraak.nl by ECLI, in a browser. The strongest pending counter-evidence for L712-715 (appeal outcome of the Uber/Ola access and ADM claims; only the 2021 first-instance cases are summarised in fpf2022automated pp. 22-23). |
| arnesen2026comparing (IDPL 16(2), ipag008, doi 10.1093/idpl/ipag008) | BLOCKED: OUP serves a Cloudflare challenge to curl (pdf and article page) | OUP *International Data Privacy Law* 16(2), open access on the publisher site in a browser. Needed to test BEUC's art. 86(3) reading. |
| CJEU C-461/22 (11 Jul 2024, art. 15 per its CELLAR title) | SKIPPED (cap) | EUR-Lex/CURIA by case number |
| Mahieu et al. 2018; Urban et al. 2019; Lui et al. 2025; Bufalieri et al. 2020 | not read (reserves; cap) | DOIs in SOURCES.tsv |
| Turin labour court 12 Mar 2024 n. 231; Palermo labour court 17 Nov 2023 (cited in garante2024foodinho) | not opened; UNVERIFIED | Italian court databases |
| Commission high-risk guidelines section of the AI Act Service Desk | not browsed; whether any art. 86 item exists after Jan 2026 is UNVERIFIED | ai-act-service-desk.ec.europa.eu |
| Whether Foodinho appealed or complied with the 2024 order | not searched; UNVERIFIED | Garante site; Italian courts |
| A post-2023 independent test-request study of art. 15 / 15(1)(h) answers | none found or read; the newest field evidence carded is 2020-21 (dexe2022explaining) | |
