# WV facet report, run_2026_12w (5 Dec 2026)

Agent-drafted. The author has not reviewed it and none of the text is his.

Question: voices and counter-examples, 2025-26. Does any firm give the affected person a record or remedy on its own?
Leads 30-40. Log: `facets/WV.log.md`. Downloads: `~/iit-playground/berthon_ethics_local/run_2026_12w/WV/`.

## Counts

| Read status | Cards |
|---|---|
| full-text | 7 (aft2026anthropic, sparks2026anthropic, cunningham2025teachers, openai2025working, manyika2025responsible, hannan2025introducing, cfpb2025interpretive) |
| partial-text | 2 (oversight2025charter, nyosc2025enforcement) |
| abstract / secondary | 0 |

No peer-reviewed article was carded: every lead in this facet is a firm's, state's or union's own text (objects of
study) or press reporting on one. Scholarship on the Oversight Board is already carded (douek2023meta, wong2022meta,
klonick2018new).

## Entries

| Citekey | Record verified by | Read | Bearing |
|---|---|---|---|
| aft2026anthropic | AFT release page + PDF on aft.org; DocuSign metadata | full | narrows central finding (counter; F8); correction to lead 31 |
| sparks2026anthropic | EdWeek page, JSON-LD author and date | full | corroborates aft2026anthropic; narrows (counter; F8) |
| cunningham2025teachers | CBS page, JSON-LD author and date | full | supports F6; fills aft2025aft's UNVERIFIED funding gap (correction) |
| openai2025working | openai.com page, date in HTML | full | supports F6, F3 |
| oversight2025charter | oversightboard.com governance page, both PDFs | partial | contests the central finding as an absolute; narrows in effect (counter; F8) |
| manyika2025responsible | blog.google page; Internet Archive capture 11 Nov 2024; live page | full | supports central finding (firm commitments revocable by the firm); F8 |
| hannan2025introducing | blog.coursera.org page | full | narrows "the course is free" (F2) via an intermediary (F6, F7) |
| nyosc2025enforcement | osc.ny.gov PDF, sha256 identical to earlier copy | partial | narrows the legal half: a remedy law put in place can fail in operation (law; R2, R3) |
| cfpb2025interpretive | Federal Register API record + GPO text | full | narrows the legal half for US credit law (law; R2); correction for any use of Circular 2022-03 |

## What the DRAFT_v10 lines in scope can rest on

| Line(s) | Status | Cards |
|---|---|---|
| Central finding (D7; L621-623): no firm gives the person a record or remedy on its own initiative | **narrows**; one counter-example contests the absolute wording | oversight2025charter (partial): Meta created a route for the person to obtain a binding decision, before any law required it; discretionary, firm-funded, binding by Meta's own commitment; whether anyone can compel Meta turns on the LLC Agreement, not read. aft2026anthropic + sparks2026anthropic (full): a firm accepted a contractual record and remedy, but at a union's demand, for one educator-only product, with rights running to districts, the Academy and AFT, not the person. manyika2025responsible (full): supports, a firm's own pledge withdrawn by the firm alone |
| "Law put it there" half of D7 | **narrows** | nyosc2025enforcement (partial): NYC's law exists, its complaint route mostly fails (3 of 12 test calls reached the agency). cfpb2025interpretive (full): the CFPB withdrew its algorithmic adverse-action guidance and deprioritised enforcement, May 2025; Regulation B itself stands (cfpb2026notifications) |
| Table 1 rows L614-615 and L586-587 (teachers' union agreement = Microsoft only) | **narrows / out of date** | aft2026anthropic: a second provider (Anthropic) on the same template, narrower; posted copy lacks Anthropic's signature |
| L524-529 (school standard as "the nearest exception") | supports, with Anthropic as a second instance | aft2026anthropic, sparks2026anthropic |
| Table 2 F6 row L652 (union academy as candidate corrector) and L666 | **narrows** | cunningham2025teachers: Microsoft $12.5m, OpenAI $10m, Anthropic $500k (first year) of the $23m, per AFT spokesperson; openai2025working: OpenAI's share partly in its own credits and tools |
| Google row L603; Hassabis (F4a, L649) | supports (recourse no) | manyika2025responsible |
| Meta rows L605-606 (recourse "no") | **contests** for content enforcement | oversight2025charter |
| "The course is free" (DECISIONS; L123, L998); F2 row L646 | narrows at one intermediary | hannan2025introducing |
| §7.2 eighth objection L991-992 (duties a designer adopts bind no one else) | supports | manyika2025responsible; oversight2025charter (binding only by Meta's commitment) |
| §7.2 other objections | nothing found | — |
| L54-57 (Art. 4(1) as amended) | supports; quotations exact | euomnibus2026 (CARDED), checked against the local OJ text l. 169 |

## Claims the sources contradict

- Lead 31's "signed by ... Anthropic (10 Nov 2026), legally enforceable, with damages and termination": 10 Nov is the
  release date; the posted agreement bears only the Academy's signature (22 Oct 2026) and a blank provider block
  (DocuSign "Status: Sent"); damages and termination belong to districts that opt in, and to the Academy/AFT, not to
  the person; Anthropic's addendum limits it to Claude for Teachers and narrows the indemnity to IP claims.
- The AFT release says the Standard "automatically applies" to existing district agreements; the agreement makes it a
  district option on request (pp. 2, 17); EdWeek reports existing contracts covered and opt-in for future ones.
- The AFT release (Nov 2026) calls Anthropic "a founding partner"; the July 2025 launch release (aft2025aft P1) named
  OpenAI as founding partner and Anthropic as partner.
- D7's "none of the firms gives one to her on its own initiative" is contested by the Oversight Board, if a binding,
  firm-funded review body counts as a remedy she or a body on her behalf can compel.
- Card euomnibus2026's ellipsis hides that new Art. 4(1) asks providers and deployers to consider "the persons or
  groups of persons on whom the AI systems are to be used" (OJ text l. 169): a consideration, not a duty to them.
- Card aft2026ai's note that who funds the Academy is unverified: now answered on the AFT spokesperson's word
  (cunningham2025teachers).

## Gaps and blocks

- Anthropic's signature: whether a fully signed counterpart exists is not knowable from the saved files. The lead
  should check with the AFT's posted file again or a firm statement before any text says Anthropic "signed".
- Oversight Board LLC Agreement and Trust Agreement (linked from oversightboard.com/governance/): not opened; they hold
  any contractual force against Meta.
- Microsoft's $12.5m period and Anthropic's amount: no firm-side source found; a NYT report (via Yahoo) said to give
  "over the next two years" was not opened (UNVERIFIED).
- Google principles: no capture from February 2025 opened; the removal is shown between 11 Nov 2024 and 5 Dec 2026,
  with the revision announced 4 Feb 2025.
- CFPB: whether any withdrawn circular was reissued after June 2025 was not checked.
- Coursera: claims that audit survives on some courses (third-party guides, a course provider's forum) not fetched.
- No paywall blocks. No BLOCKED items.
- Not carded, saved for the lead: K-12 Dive (WV/k12dive2026anthropic), Anthropic's Claude for Teachers page
  (WV/anthropic2026claude), Chalkbeat and EdWeek 2025 on the Academy, CTV (no article text).
- Precheck (a scratch copy, repo verify/ untouched): all fields ok, sha256 match, every quotation found except one
  marked in aft2026anthropic as from the Microsoft copy.
