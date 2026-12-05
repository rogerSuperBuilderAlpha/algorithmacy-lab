# RV: voices beyond the US and EU (stage D report)

Agent-drafted. The author has not reviewed it and none of the text is his. Drafted 4 Dec 2026 by the RV drafter
(Opus 5.5). Every item below is pending the lead's hand check against its source.

## 1. Counts

| Read status | Cards |
|---|---|
| full-text | 3 (jcwyh2025shiyong, jcwyh2025tongshi, japan2025act) |
| partial-text | 5 (au2024continental, mcti2025ai, chile2024aprueba, kenya2025ai, fmcide2025national) |
| abstract / secondary | 0 |
| BLOCKED | 1 (miao2024ai) |
| CARDED, not re-carded | 6 (moe2025guide, moe2026notice, meity2025india, oecd2026empowering, pib2026yuva, unesco2024students) |

Precheck (`tools/precheck.py RV --no-net`, run by me; its output file `verify/PRECHECK_RV.tsv` was deleted afterwards because `verify/` is outside my write set, so the lead should rerun it; no card has a DOI): 0 field issues, 8 of 8 sha256 match.
9 quotations NOT FOUND, all expected: 6 are CSET's English on jcwyh2025shiyong and 3 are the Cabinet Office outline's
English on japan2025act. Both sources sit in other files (named on the cards), and I found all 9 there by script.
Chinese quotations under 25 characters, which the precheck skips, were checked by script against page.txt: all found.

## 2. Entries

| Citekey | Record verified by | Read | Gives: tool / competence / control / record / recourse | Bearing |
|---|---|---|---|---|
| jcwyh2025shiyong | eol.cn reprint page (title, body, date); CSET p. 1 agrees; no moe.gov.cn original found | full (Chinese) | partial / partial / no / partial / no | supports E6, E10, E8 in part; narrows E6 (critical use taught, §四(四)); **translation check: no mistranslation in passages L344-346 relies on** |
| jcwyh2025tongshi | eol.cn reprint page | full (Chinese) | partial / yes as norm / no / no / no | narrows Table 1 China competence cell and the error-5 cell; supports E6, E8, E14 |
| au2024continental | au.int PDF; adoption stated PDF p. 5 | partial (~1/5) | no / partial / no / partial in form / partial in form | counter in part (redress and remedy bodies, registers with complaint routes, printed pp. 34-35; recommendation only) |
| mcti2025ai | gov.br PDF; ISBN on cataloguing page | partial (~1/5) | no / partial / no / no / no | supports (5.0% of R$ 23.03 bn to training; 0.4% to governance; no record or recourse) |
| chile2024aprueba | Diario Oficial PDF p. 1 (decree no., dates, CVE) | partial (10 of 18 pp.) | no / partial / partial in form / partial in form / no | narrows in form (explanation to users and human control as policy principles, p. 5); supports in substance |
| kenya2025ai | ministry-domain PDF; URL found by path probe, not a link (logged) | partial (~1/8) | no / partial / partial in form / no / partial, planned | counter in part (planned citizens' complaints and redress mechanism, printed p. 81; "define AI rights", p. 82) |
| fmcide2025national | NCAIR (NITDA) PDF; acknowledgements p. 2 | partial (~1/6) | no / partial / no / no / no | supports (70% of 16-35s to be skilled, p. 35; no record or recourse found) |
| japan2025act | e-Gov Law API (law number, promulgation 2025-06-04); Cabinet Office outline | full (Japanese) | no / partial / no / no / no | supports (citizen's statutory duty to understand AI and cooperate, art. 8; state investigates, no remedy, art. 16; 0 hits for 罰, 申立, 苦情, 救済) |

## 3. What each DRAFT_v6 line in scope can rest on

| Line(s) | Claim | Verdict | Cards |
|---|---|---|---|
| L344-346 | China's 2025 guide makes error 5 (literacy for docility); the 2026 framework narrows it | **supports, narrowed** | jcwyh2025shiyong (full): the values clauses are in the Chinese as CSET renders them (§一, §二 principles 1 and 3); the same text asks pupils to think independently and use AI critically (§四(四)). jcwyh2025tongshi (full), issued the same day, teaches a "基础质疑意识" from primary school (§三(一)). The error-5 cell rests on the values clauses, not on any absence of critical-use teaching |
| L344-346 (translation) | the draft relies on CSET's English (moe2025guide) | **no mistranslation found** | jcwyh2025shiyong: three rendering notes (育人 as "training"; CSET's "[detection]" gloss; 弱势群体), none changing a cell. Unverified: whether the eol.cn reprint matches the WeChat original CSET used |
| L592 (Table 1, China) | partial / partial / no / partial / no | **supports, with one narrowing** | Tool, control, record and recourse cells hold on jcwyh2025shiyong. Competence "partial" is narrowed by jcwyh2025tongshi (competence for all pupils as a norm, L89) and by the carded moe2026notice (competence yes) |
| L593 (Table 1, India) | partial / partial / no / no / no | **not tested by new cards; discrepancy noted** | VOICES_MAP §7 rests this row on pib2025soar alone. The carded meity2025india (verified true) gives control partial (p. 12) and recourse partial (recommended grievance mechanisms, pp. 32-33, 42). This is the admission question already open under ADJUDICATION G16 / V5_NOTES §5 |
| L591 (Table 1, OECD) | no / partial / partial / no / no | **supports** | Matches oecd2026empowering's Gives line. No new OECD text carded |
| L629 (error 5) | China (2025 guide) makes it | **supports, narrowed** | as for L344-346 |
| L631 (error 7) | China makes it in part | **supports** | jcwyh2025shiyong (crisis reports, archive data about pupils, §三(三)); jcwyh2025tongshi (an AI-literacy growth file, §四(三)2) |
| L633 (error 9) | China makes it | **supports** | jcwyh2025shiyong §三 opening (use graded by school stage) |
| L637 (error 13) | mismeasured progress | **supports; new candidates** | jcwyh2025tongshi (literacy as an evaluation item, §四(三)3); fmcide2025national (outcome counted as more skilled individuals, p. 40) |
| L561-566 | fifteen voices: no African or Latin American voice | **coverage gap confirmed** | au2024continental, kenya2025ai, fmcide2025national, mcti2025ai, chile2024aprueba, japan2025act are all outside the fifteen |
| L600-604 | the last three columns nearly empty; "No row gives a record or a remedy that a person acted on by someone else's system can enforce" | **holds as worded; narrowed in form** | Every new voice gives competence (all 8 cards). Record and recourse appear only in form: AU recommends redress bodies and public registers with complaint routes (printed pp. 34-35); Kenya plans a citizens' complaints and redress mechanism (printed p. 81); Chile's policy says users are to be informed how a system reached its results (p. 5). None is enforceable by the person. Japan, Nigeria and Brazil give no record or recourse at all. The words "nearly empty" would get more "partial, in form" cells if these voices were admitted |
| L605-608 | Korea's art. 3(2) right is unique among the voices | **supports** | japan2025act has no equivalent right (arts. 8, 15, 16; keyword search) |

## 4. Claims the sources contradict

- None contradicted outright. Two narrowings for the lead: (a) the Table 1 China competence cell and the error-5
  cell leave out the companion 2025 general-education guide (jcwyh2025tongshi); (b) the finding that voices give
  competence but no recourse holds only if "gives" means enforceable. Non-binding African texts name redress and
  complaint routes (au2024continental printed p. 34; kenya2025ai printed p. 81).
- Japan's statute frames AI competence as the citizen's statutory duty (japan2025act art. 8). This is a new
  instance for F4/E12 and none of the fifteen voices supplies it.

## 5. Gaps and blocks

| Item | Status | Where a library user would find it |
|---|---|---|
| miao2024ai, UNESCO *AI competency framework for teachers* (2024), DOI 10.54675/zjte2084 | BLOCKED: unesdoc.unesco.org returned 403 to the ark URL and to the DOI redirect (3 attempts) | UNESDOC record pf0000391104; the DOI above |
| Official English translation of Japan's AI Act | not opened (japaneselawtranslation.go.jp 303 to redirect.html) | Japanese Law Translation database, law 5066; renderings on japan2025act are mine until checked against it |
| moe.gov.cn originals of the two 2025 guides | not found (scout); both cards rest on eol.cn reprints, provenance UNVERIFIED | CSET's source line names the WeChat account "Educational Informatization Information" |
| Brazil plan, Portuguese edition | not opened | gov.br MCTI; ISBN 978-65-5775-097-1 per scout snippet, UNVERIFIED |
| pib2024cabinet (IndiaAI Mission cabinet note), ncair2026nais (Nigeria 2-year report) | reserve rows, not pursued | PIB release PRID 2012355; ncair.nitda.gov.ng |
| Implementation of AU registers, Kenya's complaints mechanism (7.1.4), Kenya's AI rights (7.2.2) | no evidence sought or found; UNVERIFIED | national DPA or ombudsman sites; outside this facet |
