# Hand-check log — run cmr-lib-2026-12

The lead's own check of the cards a surviving gap rests on, against the held source (README rule 10).
`quote_check.py` matches strings; the entries below record what I read in context. Date for all: 2026-12-18.

## Machine pass on the load-bearing cards

`python3 -I tools/quote_check.py` on okhuysen2009, grote2026taming, gong2026cognitive, stoiacovici2026trusted,
zhang2026when, pisano2026dual, farach2026scaffolding, leon2026governing, firth2026designing, klonek2026does,
afshar2025pragmatic, savolainen2026social: 146 quotations; 141 found, 5 found-nospace (text-layer run-together),
0 not-found.

## Read in context

**okhuysen2009** (T&F PDF, sha256 25f4a28f…; text layer). Gap D (theory half).
- Predictability and common understanding: read the defining passages in context ("Predictability is achieved
  through plans and objects …"; "Common understanding is high when participants in an interdependent activity
  share knowledge of the work …"). They match the card's Loci.
- Absence claim re-run by me on the text layer: stress 0, workload 0, well-being/wellbeing 0, burnout 0,
  fatigue 0, exhaust* 0, anxiety 0, tension 0; "strain" 1 (inside "constrained"); "overload" 1 (a reference
  title). Confirms the card: the article names no worker strain.
- Accountability definition not located by my regex; the card's locator (p. 483) rests on the verifier.

**grote2026taming** (NSF accepted manuscript, sha256 befe7edf…, 54 text pages). Gap D (what D must differ from).
- Okhuysen 0, Gittell 0, "relational coordination" 0 occurrences. "Bechky" twice, both for Anthony, Bechky &
  Fayard 2023 (MS p. 7 text, p. 36 references).
- "coordinat" on MS pp. 32 and 53 only: p. 32 is a future-research passage ("coordination requirements and
  liabilities are assessed by both, putting the AI at the same level as the human actor"); p. 53 is an author
  biography. Coordination theory does not carry the argument. Confirms the ledger's F1 entry.
- "stress" occurs 9 times (MS pp. 6, 10, 20, 24, 25, 29, 42, 53): strain is in the paper as a risk of
  misalignment, so D cannot claim "first to link accountability to strain under AI".

**gong2026cognitive** (Europe PMC full-text XML PMC13437520 and its text). Gap A.
- Read both passages whole. Discussion: "Finally, none of the 21 studies directly measured the subtler costs of
  working with AI. These unmeasured costs include the effort required to verify its output, the tendency to
  overtrust the system, and the subsequent loss of vigilance." Earlier: "None of the 21 studies measured these
  constructs directly with validated tools." The ledger's quotation joins the first two sentences; quote them
  as two (ledger entry of today records this).

**stoiacovici2026trusted** (PMC HTML and text). Gap A.
- Verification share (mean 70.3% of outputs verified line by line) is related only to trust (Spearman ρ =
  −0.31; bootstrap 95% CI −0.53 to −0.06; p = 0.020) and to error exposure. Emotional exhaustion (MBI) is
  compared between users and non-users with propensity-score overlap weighting; the abstract calls those
  associations "inconclusive". Hours per week of use is collected (item B2). No model enters use hours and
  verification share against exhaustion. Supports gap A as worded.

**grisold2025guardrails** (KUPS CC BY published PDF, sha256 90162c31…, my own pdftotext). Gap D (round D5).
- Okhuysen & Bechky: 2 hits — one in-text citation for how "agents acquire information through communication
  and environmental cues (Faraj & Xiao, 2006; Okhuysen & Bechky, 2009)", and the reference entry. The
  integrating conditions are not used.
- Gittell 2002: 4 in-text uses, all for structured vs unstructured coordination and information processing,
  none for relational coordination as a construct; plus the reference entry.
- "Predictability" is a design goal for norms ("Norms enable coordination among diverse agents in no small part
  because they render behavior predictable").
- burnout 0, exhaust* 0, overload 0, workload 0, fatigue 0, strain (word) 0; "stress" 1 (the verb, "HCI
  research stresses"); "well-being" 1 (a list of EU AI Act values). Confirms D5: Grisold does not close D.

**zhang2026when** (Frontiers PDF, reading-order text). Gap A (nearest study).
- Read in context: 642 hybrid employees, two waves seven weeks apart; controls "age, gender, organizational
  tenure, AI-use frequency, remote-work frequency, and workload" in all equations; emotional exhaustion only
  as a robustness outcome (α = 0.750; the text does not name a validated instrument here). AI process
  vigilance is a felt state (12 Likert items), not a measured amount of checking (minutes, share checked).
  So Zhang is the nearest field study but does not meet gap A's wording: A must keep "measured amount of
  checking" and "validated" explicit, and the report must name Zhang as the near miss.

**farach2026scaffolding** (arXiv v2). D3a. "All participants had access to the same AI tool; we varied only
the structure surrounding its use" (abstract). Strain terms: burnout, exhaust*, Maslach, NASA/TLX, stress,
well-being, anxi*: 0 each. Confirms: a mechanism varied with AI constant, but no strain measure.

**leon2026governing** (Springer PDF). D3a. Burnout, exhaust*, Maslach, TLX, stress, well-being, anxi*: 0;
"strain" 2, both inside "constrain". Confirms no strain scale.

**pisano2026dual** (proceedings pp. 659–677). D3a. Stress and frustration rose less in teams than for
individuals ("Participants working in teams reported lower increases in frustration and stress compared to
individuals"); pre-survey emotional states (enthusiasm, anxiety, stress) as controls; no named validated
instrument found by my search (Maslach 0, TLX 0). Team vs individual is composition, not a specified
coordination mechanism. Confirms the ledger.

**D_STAKES2 anchors** (okhuysen2009 text layer; garousi2026human arXiv text). Checked by the lead.
- Substitution, journal p. 490: "the relationship between these integrating conditions is one of substitution—
  common understandings can replace predictability and vice versa." The example is shipping a unique item;
  the authors generalise only to "some situations". Confirmed.
- Familiarity defined p. 480; "Predictability is built through familiarity" p. 487; turnover affects "the
  familiarity that enables predictability" p. 493. Confirmed.
- Garousi Table 2: "Rotate AI-Intensive Task: Avoid prolonged AI-heavy sessions by alternating with non-AI
  tasks to reduce mental fatigue." This rotates task type within one person, not reviewer assignments.
  **Correction to D_STAKES2:** stable author–reviewer pairings are absent from Garousi's list but do not
  contradict it.

## Still to hand-check before any sentence is drafted
firth2026designing (role of relational coordination; verifier V1 confirmed its quotations), and every card
cited in GAP_REPORT.md that sits below full text (marked there as such; those are not hand-checkable here).
