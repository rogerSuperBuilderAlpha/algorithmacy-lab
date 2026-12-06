# RM facet report (run_2026_12v, stage D)

Agent-drafted. The author has not reviewed it and none of the text is his.

Facet RM: how literacy measurement moved from schooling to performance (IALS, ALL, PIAAC) and its critiques; how AI literacy is measured now; whether credentials, courses or training counts predict what people can do with AI. Tested against DRAFT_v9 §6 slot R3 and §3 F4 (F4a oversold promise, F4b mismeasured progress).

## 1. Counts by read status

| Status | n | Cards |
|---|---|---|
| full-text | 2 | sticht2001international, smithgreenaway2015educational |
| partial-text | 7 | lintner2024systematic, jin2025glat, markus2025objective, fernandes2026ai (arXiv v2 text), waltzer2024can, huang2026from, kirsch2017piaac |
| abstract | 1 | hamilton2000international |
| secondary | 0 | |
| BLOCKED | 5 | Kirsch 2001 (ETS RR), Kirsch 2001 (EJPE), Darcovich 2000 (full text), Blum et al. 2001, Tunstall 2020; plus the Fernandes version of record |

All ten are peer-reviewed journal articles. Exceptions to flag: fernandes2026ai was read in its arXiv preprint form; kirsch2017piaac is a short report by the surveys' designers (interested source); smithgreenaway2015educational is a short "Descriptive Finding". The precheck script run offline found every Key-facts quotation in the saved text, with each sha256 matching.

## 2. Entries

| Citekey | Record verified by | Read | Tags | Bearing |
|---|---|---|---|---|
| sticht2001international | Crossref DOI | full, pp. 19-34 | R3; F4; counter; method | narrows R3; supports F4 |
| hamilton2000international | Crossref DOI; ERIC EJ621883 | abstract | R3; counter; method | narrows R3 |
| kirsch2017piaac | Crossref DOI | pp. 1-6 | R3; method | supports R3 (history only; interested source) |
| smithgreenaway2015educational | Crossref DOI | full, pp. 1015-1029 | R3; F4; method | supports R3 and F4 |
| lintner2024systematic | Crossref DOI | pp. 1-2, 6-8 | R3; F4; method | narrows R3; supports F4 |
| jin2025glat | Crossref DOI | pp. 1-4, 8-9, 11-12 | R3; F4; method | supports R3 and F4 |
| markus2025objective | Crossref DOI | pp. 1-4, 7-11 | R3; F4; counter; method | supports R3 and F4; narrows "credentials say nothing" |
| fernandes2026ai | Crossref DOI; arXiv | arXiv v2 pp. 1-3, 5, 11, 17, 19 | R3; F4; method | supports R3 and F4 |
| waltzer2024can | Crossref DOI | pp. 1, 3-4, 7-9 | R3; F4; counter; method | supports R3 and F4; narrows (role predicted) |
| huang2026from | Crossref DOI | pp. 1, 4, 9, 13-14 | R3; F4; counter; rival | narrows F4; supports R3 |

## 3. What each draft line can rest on

**R3, "Measure what people can do where the system acts on them": supported in direction, narrowed in reach.**
- Direct measures beat credential proxies for literacy: smithgreenaway2015educational (full). Schooling misclassifies readers both ways, e.g. 39% of secondary-educated Ghanaian women could not read the test sentence (p. 1029).
- For AI, self-reported literacy does not track tested ability or task performance:
  - markus2025objective (partial): r = .04 with MAILS.
  - fernandes2026ai (preprint text): SNAIL correlates with performance at r = −.06 to .12, none significant.
  - jin2025glat (partial): a performance test predicted AI-assisted task scores and self-report did not.
  - waltzer2024can (partial): ChatGPT use and self-rated experience did not predict detection of AI-written essays.
- **Narrows 1: the instruments are immature.** Up to mid-2024, 13 of 16 AI-literacy scales were self-report. No scale was tested for criterion validity, and none had a gold standard to be tested against (lintner2024systematic). The newer tests are multiple-choice knowledge tests, validated against a quiz or a single lab task. None of these sources measures ability in the setting R3 names, where a system acts on the person.
- **Narrows 2: a performance measure is not neutral.** Its cut-off is a policy choice that sets the headline count. Kolstad's recalculation of the US NALS data, which used the method later adopted for IALS, put about 20% at prose Level 1 under the 80% response-probability standard and 9% under 50%. Sticht infers a similar halving for IALS (sticht2001international, pp. 26-27). Real-life-looking items may still not be real life (hamilton2000international, abstract; sticht2001international, p. 33).
- **Anchor check.** The DRAFT_v9 R3 slot quotes Darcovich (2000): "was designed as a vehicle to directly measure the functional literacy skills of adults". The publisher's abstract page has these words exactly. The full text was not reachable, so the anchor stays abstract-only. kirsch2017piaac (open access, peer-reviewed, by the designers) can carry the same design history, with the interested-source caveat.
- **Sticht 2001 is now read in full.** The slot calls it "Rival: Sticht 2001 (abstract)". It is a rival to performance-only measurement, but its remedy, self-assessment, is the very measure the AI cards find uncorrelated with performance.

**F4a, the oversold promise, and the sentence "What a credential will do for its holder, no pledge says":**
- No peer-reviewed study found tests whether an AI course certificate or credential predicts what its holder can do with AI.
- The only evidence on AI credentials remains stephany2026ai, an already-carded preprint that measures recruiters' stated choices.
- Evidence that cuts against "credentials are empty":
  - General educational attainment correlates with tested AI literacy (rho = .31), and degree holders score higher (markus2025objective, p. 8).
  - Instructors detected AI text better than students (waltzer2024can, p. 8).
- Evidence that cuts against "training does not work": a 45-minute task-specific training raised AI-assisted performance (d = 0.81), and its effect was visible only because performance was measured (huang2026from). That effect was immediate and on repeated items.

**F4b, mismeasured progress:**
- Supported by smithgreenaway2015educational, a peer-reviewed instance of the attainment-as-literacy proxy failing. It is independent of Barakat and Cárceles.
- Supported by lintner2024systematic, fernandes2026ai, markus2025objective and jin2025glat: the dominant count of AI literacy is self-report, which does not track ability.
- sticht2001international adds that a performance survey can itself produce a mismeasured headline.

## 4. Draft claims the sources contradict or qualify

- The R3 slot cites Sticht 2001 as "(abstract)". It is now read in full, and its argument favours self-assessment for some uses, so "rival" should be read as a rival to performance-only measurement.
- The R3 heading speaks of measuring "where the system acts on them". None of the ten sources measures ability in situ. That clause is a proposal, not something the measurement literature supplies. UNSUPPORTED by this facet beyond lab tasks.
- If the text implies that credentials or training say nothing about ability, markus2025objective, waltzer2024can and huang2026from qualify it: general education and role correlate modestly with ability, and well-designed training worked when measured. F4a as drafted ("no pledge says") is not contradicted.

## 5. Gaps and blocks (where a library user would find them)

- **Kirsch, I. S. (2001).** *The International Adult Literacy Survey (IALS): Understanding What Was Measured*. ETS Research Report Series 2001(2). doi 10.1002/j.2333-8504.2001.tb01867.x. Wiley Online Library; the ETS legacy URL returns 404.
- **Kirsch, I. S. (2001).** The framework used in developing and interpreting IALS. *European Journal of Psychology of Education* 16(3). doi 10.1007/bf03173187. Springer.
- **Darcovich, N. (2000).** *International Review of Education* 46(5), 367-376. doi 10.1023/a:1004181829590. Springer; the abstract is public.
- **Hamilton, M. and Barton, D. (2000).** *International Review of Education* 46(5), 377-389. Springer. Full text would upgrade the abstract card.
- **Blum, A., Goldstein, H. and Guérin-Pace, F. (2001).** IALS: an analysis of international comparisons of adult literacy. *Assessment in Education* 8(2). doi 10.1080/09695940123977. Taylor & Francis. A peer-reviewed comparability critique, not read.
- **Tunstall, S. L. (2020).** Measuring Numeracy: Validity and PIAAC. *Numeracy* 13(2), art. 6. doi 10.5038/1936-4660.13.2.1348. Open access at USF Digital Commons, but its bot wall returned 403 and the SSOAR mirror timed out or returned 503. A peer-reviewed PIAAC validity critique, worth a library or browser read.
- **Fernandes et al. (2026)**, *Computers in Human Behavior* 175, 108779, version of record. Open access (CC BY) on ScienceDirect; the Elsevier API returned 429. Check the card's numbers against it.
- **Not found:** any peer-reviewed study that ties a named AI credential (for example, a firm's certificate) to measured performance with AI.

---
**Lead's erratum (5 Dec 2026, after V-2 and R-2).** "The surveys' designers" for Kirsch and Lennon 2017 is not supported
by the pages read and was removed from the card (guard 1); the card is an ETS report on PIAAC's design. Sticht's
"essentially arbitrary" (p. 27) is Sticht's own judgement; the headline example is NALS, not IALS (p. 28).
