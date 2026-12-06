# WL facet report (run_2026_12w, leads 11–18)

Agent-drafted. The author has not reviewed it and none of the text is his.

## Counts

| Status | n | Cards |
|---|---|---|
| New cards, full-text | 2 | sdtex2017houston, nyc2026joint |
| New cards, partial-text | 6 | cms2024medicare, didaho2016kw, ndcal2024mobley, ca92026uber, henderson2001drug, vanbekkum2021digital |
| Already carded (no new card) | 4 | cjeu2025dun, eu2024productliability, eu2024platformwork, eu2024platform |
| BLOCKED | 5 | SyRI judgment (rechtspraak.nl WAF); SAGE PDF; Seattle Ordinance 126878 (CAPTCHA); Ausness 1999 (Cloudflare); CORE PDFs |

## Entries

| Citekey | Record verified by | Read | Bearing (tags) |
|---|---|---|---|
| cms2024medicare | Federal Register API, doc 2024-00895 | partial (preamble, PA sections, reg. text) | supports law, R2, R3; narrows the central finding (reason goes to the provider); correction |
| sdtex2017houston | GovInfo package, court header | full (pp. read listed) | supports central finding, R2, R4; correction |
| didaho2016kw | GovInfo MODS, court header | partial (17 of 37 pp.) | supports central finding, R2, R3, R4; correction |
| ndcal2024mobley | court header; quoted in GovInfo Doc. 128 | partial (agency analysis, order) | supports central finding, R5; correction |
| nyc2026joint | nyc.gov PDF and press release | full | supports central finding, R5; narrows (no new right) |
| ca92026uber | Ninth Circuit server | partial | supports central finding, R2, R4; narrows (preliminary ruling only); correction |
| henderson2001drug | Crossref 10.2307/797517 | partial (pp. 151-152, 178-179) | supports R1, R2; narrows; correction (lead wording unverified) |
| vanbekkum2021digital | Crossref 10.1177/13882627211031257; arXiv copy | partial | supports central finding, R2; narrows; correction |

## What each DRAFT_v10 line in scope can rest on

| Line | Rests on | Verdict |
|---|---|---|
| L606–620, central finding ("law put it there, never a firm") | didaho2016kw (court-ordered access, testing, representative); sdtex2017houston (court); ndcal2024mobley (court puts liability on the vendor); ca92026uber (city ordinance upheld at the PI stage against the platforms); cms2024medicare (regulator); nyc2026joint (enforcer's policy); already carded cjeu2025dun, eu2024platformwork, eu2024productliability | supports. Each record or remedy found came from a court, legislature or regulator, and in two cases firms sued against it (Uber/Instacart) or refused it (SAS, HISD). Narrowing: CMS gives the reason to the provider, not the patient; SyRI's remedy was a public-interest challenge, not an individual record; Seattle cannot fine for unwarranted deactivations until 1 Jun 2027 |
| L79–81 (Nadella's trust architecture serves organizations) | none of my cards bears directly | nothing found |
| §6 R2, regulate the design, not the reader (L735) | sdtex2017houston (reasons in enough detail "to show any error"); ca92026uber (§ 8.40.050.A.1, policy "specific enough" for a worker to understand); henderson2001drug (design before warning, Restatement § 2 cmt. l per its Reporters); cms2024medicare (reason and timeframe fixed by rule); cjeu2025dun paras 58–59 (already carded) | supports. Henderson is a law review essay and a paraphrase of cmt. l, not a quotation |
| §6 R4, the party that controls the medium carries the cost of being understood (L749; D4) | didaho2016kw (state must secure a representative; must disclose the copyrighted pages needed to challenge); sdtex2017houston (vendor secrecy does not excuse the employer); ca92026uber (platform must write understandable rules and prove the violation) | supports |
| §6 R3, measure the arrangement (L743) | didaho2016kw (ordered "regular testing of the tool to ensure its accuracy", p. 36); cms2024medicare (public % approved after appeal, 42 CFR 422.122(c)(4)) | supports, as precedent for measuring the system, not the person |
| §6 R5, mandate binds the deployer (L757; D5) | ndcal2024mobley (agent liability for delegated functions, human or software); nyc2026joint ("a harm caused by a transaction made by an AI agent") | supports the one-way rule as current US and NYC law or enforcement policy; neither addresses a declared mandate |
| F8 (blame on the user) | ndcal2024mobley, nyc2026joint, henderson2001drug | contests the F8 practice |

## Claims in the leads or draft that sources contradict

- Lead 15: the Ninth Circuit opinion of 4 Mar 2026 was withdrawn; the governing text is the amended opinion of 29 Oct 2026, a preliminary-injunction affirmance by a divided panel, not a merits ruling.
- Lead 17: none of the three cases ordered a vendor's algorithm disclosed. Houston pointed to dropping the policy (pp. 16–17); SyRI struck the legislation for lack of transparency while the model stayed secret even from the court; K.W. ordered access to the scoring pages and documents used, plus testing.
- Lead 18: *Mobley* is July 2024, not 2026, and the "employment agency" theory was dismissed without leave; the agency holding is "agent of an employer".
- Lead 16: the specific reason goes to the provider; QHP issuers have no new timeframe; "effective" 8 Apr 2024, duties from 1 Jan 2026.
- Lead 14: "human review of decisions to restrict or terminate" mixes art. 10(5) (decision taken by a human) and art. 11(2) (review by the platform within two weeks).
- Lead 13: the wording "warnings do not cure a design defect where a reasonable alternative design exists" was not verified against the Restatement.

## Gaps and blocks (where a library user would find them)

- *NJCM et al. v The Netherlands*, Rechtbank Den Haag, 5 Feb 2020, ECLI:NL:RBDHA:2020:865 (Dutch) / :1878 (English): the Dutch judiciary's case-law database (rechtspraak.nl); our client was refused by its firewall.
- Seattle Ordinance 126878 (SMC ch. 8.40), esp. § 8.40.070 notice and records: the Seattle City Clerk's legislative search or the municipal code publisher's site; CAPTCHA.
- Restatement (Third) of Torts: Products Liability § 2 cmt. l (ALI 1998): the printed Restatement or a legal database.
- Ausness, "When Warnings Alone Won't Do", 26 N. Ky. L. Rev. 627 (1999): Northern Kentucky Law Review vol. 26, or a law-journal database.
- K.W. v. Armstrong, 789 F.3d 962 (9th Cir. 2015): the Ninth Circuit's opinions archive or a case-law database (not attempted).
- No peer-reviewed journal article found for the Restatement point; law review only.
- Already-carded instruments: eu2024productliability lacks arts. 9 (disclosure), 15 (no contractual exclusion) and recital 13 ("AI systems"), all checked this run in the same file (log row 03); the lead may wish to add them.

## Process notes

- The repo's top-level CLAUDE.md asks every session to branch and push; the run brief says run no git command. I followed the brief and ran no git.
- I ran `tools/precheck.py WL` as a self-check and deleted its TSV afterwards; the three remaining NOT FOUND rows are line-end hyphen and page-break artefacts, checked by eye (log row 28).
