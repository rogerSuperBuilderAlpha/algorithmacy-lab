---
key: bedard2026
apa: "Bedard, J., Kropp, M., Hsu, M., Karaman, O. T., Hawes, J., & Rosen Kellerman, G. (2026, March 5). When using AI leads to “brain fry.” *Harvard Business Review*. https://hbr.org/2026/03/when-using-ai-leads-to-brain-fry"
authors: "Bedard, Julie; Kropp, Matthew; Hsu, Megan; Karaman, Olivia T.; Hawes, Jason; Rosen Kellerman, Gabriella"
year: 2026
title: "When Using AI Leads to “Brain Fry”"
venue: "Harvard Business Review (digital article)"
volume: ""
issue: ""
pages: ""
doi: ""
url: "https://hbr.org/2026/03/when-using-ai-leads-to-brain-fry"
type: web
facets: [F2, F8, F12]
claims: [c1, c2, c11]
role: anchor
load: load-bearing
read_depth: abstract
object_read: "version: hbr.org landing page only (title, dek, byline, date 5 Mar 2026, first paragraph, author bios; body behind the paywall), as saved by gap agent B3 on 2026-12-18 (copied to ~/iit-playground/cmr_algorithmacy_local/pdfs/bedard2026/hbr_landing_b3.txt, sha256 a2b8839484db176b731b1918b93baaa7d801e15fa509dfeba824d3bb3bdd117a); the HBR body was not read. Figures checked against four secondary news accounts in the same folder (provenance.txt lists URL and sha256 of each): Fortune (cov_fortune.txt, d6e1e86b…), HRD Canada (cov_hrd.txt, 70d688bb…), The Register (cov_register.txt, 59c644d1…), ITPro (cov_itpro.txt, 261cc008…); date read: 2026-12-18"
verified: corrected
verified_against: "news copies cov_fortune.txt, cov_hrd.txt, cov_register.txt, cov_itpro.txt and hbr_landing_b3.txt (sha256 as in provenance.txt); HBR body not read; verifier V6, 2026-12-18"
prior_cards: [lima:bedard2026]
status: cited
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Landing-page card: the HBR body is paywalled and I did not read it. Below, the first paragraph rests
on the HBR landing page; everything after it is what four news accounts say the article reports, each
labelled.

The landing page gives the title, the byline of six authors (four at Boston Consulting Group, two
PhD candidates at UC Riverside who are BCG research assistants), the date (5 March 2026) and the dek: "A
new study finds that certain patterns of AI use are driving cognitive fatigue, while others can help
reduce burnout." The summary begins with firms that incentivize employees "to build and oversee complex
teams of agents" (landing page).

As the news accounts report it:
- **Design.** A survey of 1,488 full-time US workers (Register; Fortune) at large companies (HRD Canada).
  Cross-sectional self-report as far as any account describes it; no account mentions a second wave.
- **Construct.** "AI brain fry", defined as "mental fatigue from excessive use or oversight of AI tools
  beyond one's cognitive capacity" (Register; ITPro). HRD Canada quotes a longer wording: "excessive use
  of, interaction with, and/or oversight of AI tools". The authors separate it from burnout, whose
  measures "typically focus on the physical and emotional dimensions of distress" (ITPro).
- **Prevalence.** 14% (Register; HRD Canada), from 5.6% in legal/compliance to 25.9% in marketing (HRD
  Canada). **[V6: the two accounts give different bases. HRD Canada: "14% of workers who use AI on the
  job". Register: "14 percent (around 208)" of all 1,488 respondents.]**
- **Oversight contrast (high vs low oversight).** 14% more mental effort, 12% more mental fatigue, 19%
  more information overload (Fortune; ITPro; Register).
- **Brain-fry contrast (reporters vs non-reporters).** 33% more decision fatigue; 11% more frequent minor
  and 39% more frequent major errors; active intent to leave 34% vs 25% (HRD Canada; Fortune gives the
  34/25 figures).
- **Volume.** Self-rated productivity rose from one to two and from two to three tools and dipped after
  three (Register; Fortune says "four or more").
- **Protective use.** Using AI to offload routine tasks went with about 15% less burnout (Register).
- **Teams and organization.** "Teams who've integrated AI into their processes tend to overall show fewer
  signs of brain fry" (Register, reporter's paraphrase). HRD Canada quotes the authors: "when teams embed
  AI deeply in their workflows, and treat the technology as a collective capability rather than an
  individual differentiator, cognitive burden diminishes." No account shows whether this was a measured
  association or a recommendation.

Strain study fields (as reported, unverified against the body): design, cross-sectional survey; strain
measure, self-reported brain fry, mental fatigue, decision fatigue, information overload, burnout, no
account names a validated scale; use volume, number of tools measured (and "patterns and quantity of
AI use" per the lima card, unchecked); supervision, an oversight-intensity measure exists (high vs low
oversight); setting and sample, 1,488 full-time US workers at large companies across roles.

## What the paper uses it for

- **c1 (the asymmetry exists).** SOURCE's only source. The reports support "some AI uses go with more
  fatigue, others with less burnout" within one sample. They do not show comparable use volume with
  opposite strain, because no account says volume was held constant across the two patterns.
- **c2 (supervision, not volume, drives strain).** Partial support, stretched. Oversight intensity went
  with more effort, fatigue and overload, but the construct itself includes "excessive use", and tool
  count predicts productivity non-linearly. The authors' line that the difference "is not how much AI an
  individual uses, but how workers, teams, leaders, and organizations shape its use" is BCG's, quoted by
  the Register; whether a model separated the two is not shown in any account.
- **c11 (venues).** HBR has printed the use-vs-oversight contrast and organizational advice (role
  redesign, limits on agents per worker, workload clarity, training). This counts against any claim that
  the practitioner venues have not linked oversight to strain.

## Loci

None. The body was not read; the landing page and news accounts are not the work's text. The quotations
in "What it argues" and Caution name the news page they come from; each is matched against the file in
provenance.txt.

## Caution

**Conflict 5 (DECISIONS §7) settled as far as open sources allow: the two sets of figures are not rival
values; they answer different comparisons.**

| Figure | In SOURCE.md l. 443 | Openly checked against | Status |
|---|---|---|---|
| 14% | "14% brain fry" (prevalence) | Register; HRD Canada: 14% report brain fry **[V6: HRD's base is AI-using workers; the Register's is all 1,488 respondents, "around 208"]** | matches two secondary accounts; the base differs between them |
| 14% | — | Fortune; ITPro; Register: 14% more mental effort, high vs low oversight | a second, different 14% |
| 33% | "33% higher decision fatigue" | HRD Canada: brain-fry reporters "showed 33% more decision fatigue than those who did not" | matches one secondary account; ITPro instead says "a third of those who reported brain fry said they also experienced decision fatigue", a different (and probably wrong) reading |
| 39% | "39% higher turnover intent" | Fortune and HRD Canada give 34% vs 25% with active intent to leave; ITPro says brain-fry workers were "more likely to want to quit their role by 39%"; HRD Canada gives 39% to major errors; **[V6: the Register also gives 39% to errors: "self-reported error rates among those who felt they were using too much AI were 39 percent higher"]** | two accounts tie 39% to errors, and ITPro's sentence joins errors and quitting; the relative form for quitting is only in ITPro (and in the lima card's quotation, unchecked this run); 34/25 computes to a 36% rise, not 39% (my arithmetic, `python3 -c "print(34/25)"` = 1.36), so 39% needs unrounded figures from the body |
| 12%, 19% | — | Fortune; ITPro; Register: 12% more mental fatigue, 19% more information overload, high vs low oversight | consistent across three accounts |

So SOURCE's 33% and 39% compare brain-fry reporters with non-reporters; Fortune's 12% and 19% compare
high- with low-oversight workers. Fortune does not contradict SOURCE; it reports other rows. Two
problems remain for the authors: (1) "39% higher turnover intent" is a relative change on 25% → 34% and
does not reproduce from the rounded shares; the manuscript should print the shares; (2) "33% higher
decision fatigue" rests on one news account (HRD Canada) against ITPro's different wording. **None of the
figures is verified against the HBR body.** BROWSER_LIST item 1 stands.

Quoted wording, by object:
- Fortune (cov_fortune.txt): "among workers who reported AI brain fry, 34% showed active intention to leave the company (ie, quit). That’s compared to 25% among those who did not report AI brain fry."
- Fortune: "they expended 14% more mental effort at work. High AI oversight was also associated with 12% greater mental fatigue and 19% greater information overload."
- HRD Canada (cov_hrd.txt): "employees who reported experiencing AI brain fry showed 33% more decision fatigue than those who did not."
- HRD Canada: "11% more frequent minor errors such as formatting issues, and 39% more frequent major errors with serious consequences."
- ITPro (cov_itpro.txt): "workers suffering AI brain fry felt they were more likely to make errors at work and more likely to want to quit their role by 39%."
- ITPro: "a third of those who reported brain fry said they also experienced decision fatigue"
- Register (cov_register.txt): "Our findings suggest that the difference ... is not how much AI an individual uses, but how workers, teams, leaders, and organizations shape its use"

Other cautions:
- **Tier.** Practitioner magazine, proprietary BCG survey, no published instrument; grey. Correlational
  and self-report on both sides; reverse causation is open.
- **Lima card.** It records a full-text read on 2026-08-18 and quotes the body (including "This
  represents a 39% increase in active worker intent to leave among top users of AI"). I could not check
  those quotations this run and do not carry them as Loci. If the authors confirm them from the body, the
  39% is the article's own relative figure, and the lima card's point stands that it describes brain-fry
  reporters, not "top users".
- **Robots.** hbr.org's robots.txt disallows ClaudeBot and anthropic-ai (hbr_robots_2026-12-18.txt). The
  landing page in this folder was saved by gap agent B3, not by me. bcg.com (BCG's 5 March 2026 release)
  returned an Akamai 403 to a plain robots.txt request; I did not try further.
- **Team finding (conflict 5d).** Still open: measured or recommended.
- **Date.** Fortune's page is dated 12 December 2026 and says a version ran on 10 March 2026.
- **[V6] Accountability wording (bears on gap D; secondary, unverified against the body).** ITPro quotes
  the HBR authors: "These two factors together—AI oversight and an increase in workload—increase an
  employee’s sphere of accountability, requiring them to pay attention to more outcomes for more tools in
  the same amount of time" (cov_itpro.txt). So the article itself, as quoted, ties oversight to wider
  accountability and to mental exhaustion. It does not use Okhuysen and Bechky's sense (responsibility made
  visible among interdependent parties) and names no predictability or common understanding. Read the
  passage in the body before gap D cites it either as support or as a near miss.

## Verification

- **Date and agent:** 2026-12-18, verifier V6 (Fable subagent).
- **Verdict:** corrected (additions and one base clarified; no figure changed).
- **Objects:** hbr_landing_b3.txt and the four news .txt files. Each sha256 matches provenance.txt and
  object_read. I read all five in full. I did not fetch hbr.org.
- **Bibliography (6 fields; web item, no DOI):** the six authors and their order, the title, the date
  (March 5, 2026), the venue and the URL slug all match the landing page. The authors' affiliations match
  the landing-page bios.
- **Numbers (26 checked against the named news file):** 1,488 (Register, Fortune; ITPro "nearly 1,500");
  large companies (HRD); 14% prevalence (Register, HRD); 5.6% and 25.9% (HRD); 14/12/19% oversight
  contrast (Fortune, ITPro, Register); 33% decision fatigue (HRD); 11% and 39% errors (HRD); 34% vs 25%
  intent to leave (Fortune, HRD); tools one → two → three, dip after three (Register; ITPro: "Add a
  fourth"); Fortune "four or more"; 15% less burnout (Register); 34/25 = 1.36 (recomputed). All match.
- **Quotations (13 checked):** the 7 in Caution, plus the dek, "to build and oversee complex teams of
  agents", both brain-fry definitions, the burnout-measures fragment, and the two team quotations. All are
  verbatim in the named file.
- **Not verified against the HBR body:** confirmed. The card states it three times ("Landing-page card",
  "as reported, unverified against the body", "None of the figures is verified against the HBR body").
  No figure is presented as verified against the body. Loci = None is correct.
- **Changes:** (1) prevalence: the bases differ (HRD: AI-using workers; Register: all 1,488), shown in
  the body and in the table; (2) 39% row: the Register's "error rates … 39 percent higher" added, which
  favours the reading that 39% belongs to errors, not to intent to quit; (3) ITPro's quotation of the HBR
  "sphere of accountability" passage added under Caution, flagged for gap D.
- **Uses:** c1, c2 and c11 are fair, and each says where it stretches.
