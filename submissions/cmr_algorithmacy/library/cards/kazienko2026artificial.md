---
key: kazienko2026artificial
apa: "Kazienko, P., Mieleszczenko-Kowszewicz, W., Kocoń, J., Bajcar, B., Sienkiewicz, J., Hołyst, J., Mayr, P., Frommholz, I., & Cambria, E. (2026). Artificial intelligence overload: A multilevel taxonomy and the path forward. *IEEE Intelligent Systems*, *41*(3), 5–12. https://doi.org/10.1109/mis.2026.3666685"
authors: "Kazienko, Przemysław; Mieleszczenko-Kowszewicz, Wiktoria; Kocoń, Jan; Bajcar, Beata; Sienkiewicz, Julian; Hołyst, Janusz; Mayr, Philipp; Frommholz, Ingo; Cambria, Erik"
year: 2026
title: "Artificial Intelligence Overload: A Multilevel Taxonomy and the Path Forward"
venue: "IEEE Intelligent Systems"
volume: "41"
issue: "3"
pages: "5–12"
doi: "10.1109/mis.2026.3666685"
url: ""
type: article
facets: [F2, F6, G]
claims: [c6, c12]
role: contrast
load: load-bearing
read_depth: partial
object_read: "version: Consensus full-text layer of the IEEE article (Consensus id w:7cf958a4-d1de-4969-8a42-fba4144a2bbb; 2,943 words; chars 0–22,422 of 22,422; running head 'AFFECTIVE COMPUTING AND SENTIMENT ANALYSIS, May/June 2026'), retrieved by W1 with get_full_text on DOI 10.1109/mis.2026.3666685; not saved to disk (no sha256); the layer starts mid-introduction and omits the reference list, Figure 1 and the overload equation; place: Consensus; date read: 2026-12-18; reference fields from pdfs/kazienko2026artificial/crossref.json (sha256 098042b90d6dac733717d585f0467e30c8d09232e9497614c09c196b5ad37d33)"
verified: verified
verified_against: "Consensus get_full_text on DOI 10.1109/mis.2026.3666685, re-run by V1 on 2026-12-18 (same id w:7cf958a4…, 2,943 words, chars 0–22,422 of 22,422); crossref.json (sha256 098042b9…, matches)"
prior_cards: []
status: candidate
added: 2026-12-18
run: cmr-lib-2026-12
---

## What it argues

Read: the whole Consensus text layer (from the middle of the introduction through Background,
Taxonomy, Levels 1–3, Agency and Control, Implications, Opportunities and Risks, Mitigation, AI
Overload Dynamics and Conclusion, with Table 1 as text). Missing: the opening of the introduction,
Figure 1, the equation for Δ(t), endnotes and references. No page numbers; locators are section
headings.

Kazienko and eight co-authors (Wrocław, Warsaw, GESIS, MODUL Vienna, NTU, per OpenAlex) define **AI
overload** as "a sustained mismatch between AI-amplified demands (generation, interaction,
coordination, and verification) and the human and institutional capacity required to supervise,
deliberate, and remain accountable" (Introduction). They say people "are increasingly supervisors of
AI-enabled workflows" and that the limiting resource is "not generation but oversight" (Introduction;
Conclusion).

Their taxonomy (Table 1) has seven types across three levels (individual, organizational, societal):
cognitive, information, interaction, **coordination** ("Humans manage multiple agents and handoffs;
agent-agent conflicts; escalation and arbitration load"), **control/monitoring** ("Supervisory burden
rises: audit trails, provenance checks, safety constraints; 'human-in-the-loop' fatigue"), normative,
and **affective** (anxiety, learned helplessness, emotional exhaustion). At the organizational level
they write that "The dominant burden is often smart management rather than use: validating outputs,
coordinating AI-enabled workflows, and maintaining accountability under partial automation", and that
employees experience "fatigue, exhaustion, and technostress" (Level 2).

**Mitigation** (Design; Governance): bounded autonomy (permission scopes, rate limits, escalation
rules), friction at consequential boundaries, attention budgeting (fewer alerts, batching),
affect-aware adaptation of pace, logging and "clear assignment of responsibility", selective
non-adoption in high-integrity contexts, provenance and watermarking. They model overload as demand
minus capacity, with capacity shaped by "human skill, tooling, buffers, and governance maturity" (AI
Overload Dynamics), and call for validated indicators and "rigorous tests of interventions in
controlled and field settings" (Conclusion).

No data. A short magazine article in the "Affective Computing and Sentiment Analysis" department.

## What the paper uses it for

- **c6 (existing accounts each explain part).** Contrast: a rival, broad account. Overload as a
  demand–capacity mismatch covers supervision, coordination and affect together; it does not separate
  supervising from coordinating as causes, and it treats both as burdens that rise with AI agency.
- **c12 (the gap).** Contrast that narrows gap D (GAP_LEDGER D2b). The article already names
  "coordination" overload and supervisory overload as AI-related burdens and lists organizational
  mitigations. What it does not do: draw on coordination theory (Okhuysen and Bechky's mechanisms or
  integrating conditions, or relational coordination), treat strain as a failure of predictability or
  common understanding among people, or test anything. Its "coordination" means humans managing agents
  and handoffs, largely human–AI and agent–agent, not coordination among co-workers through the AI.
  It also cuts against the editor's reading: coordination appears here as a source of overload, not as
  the relief from supervision.

## Loci

All from the Consensus text layer (object_read), retrieved 2026-12-18; locators are section headings.

- Introduction: "people are no longer only users of AI systems; they are increasingly supervisors of AI-enabled workflows and, at times, passive participants in AI-to-AI exchanges."
- Introduction: "we define AI overload as a sustained mismatch between AI-amplified demands (generation, interaction, coordination, and verification) and the human and institutional capacity required to supervise, deliberate, and remain accountable."
- Level 1, Affect: "The affective overload reflects the emotional signature of persistent supervision, uncertainty, and comparison."
- Level 2: "The dominant burden is often smart management rather than use: validating outputs, coordinating AI-enabled workflows, and maintaining accountability under partial automation."
- Table 1, Coordination: "Humans manage multiple agents and handoffs; agent-agent conflicts; escalation and arbitration load."
- Table 1, Control/monitoring: "Supervisory burden rises: audit trails, provenance checks, safety constraints; 'human-in-the-loop' fatigue."
- Level 2, Structure and Employees: "For employees, overload commonly appears as fatigue, exhaustion, and technostress as a result of unpredictability, reduced autonomy, and de-skilling pressure in AI using."
- Agency and Control: "As the AI agency increases, supervisory and coordination burdens grow (auditing, monitoring, exception handling, orchestration)"
- Conclusion: "The limiting resource is not generation but oversight, producing multilevel tensions across individuals, organizations, and societies."

Inner double quotation marks in the Table 1 locus are written as single quotes.

## Caution

- **Object not saved.** I read the text through Consensus and did not save it; the verifier must
  re-run `get_full_text` on the DOI or read the IEEE version. OpenAlex marks the article hybrid OA with
  repository copies at SSOAR (handle 110817) and DR-NTU (10356/220351); SSOAR's page returned no PDF
  link to a plain request and DR-NTU served a captcha (not pursued). **Add to BROWSER_LIST** for page
  numbers and the reference list.
- **Grammar in the layer.** The text layer drops initial letters after figure breaks ("orkplace",
  "nder", "his changes"); loci avoid those sentences.
- **Authors.** Crossref lists nine authors; OpenAlex's short list shows six. The card follows Crossref.
- **Tier.** Peer-reviewed magazine (IEEE Intelligent Systems), short department article; no data.

## Verification

2026-12-18, verifier V1 (Fable subagent). Verdict: **verified**.

Re-obtained the Consensus text layer with get_full_text this session; the object is still not saved
to disk (this verifier may edit only its cards). Checked: 9 of 9 Loci quotations verbatim in the
re-obtained layer under the stated headings; the layer's description in object_read (words, characters,
running head, missing opening, equation absent, dropped initial letters such as "orkplace", "nder",
"his changes") is accurate. Taxonomy (seven types, three levels, Table 1 rows), mitigation list and
the D(t)/C(t) description match. Bibliographic fields against Crossref (9 authors, title, venue,
volume 41, issue 3, pages 5–12, DOI, year). Page numbers and references still need the IEEE or a
repository copy: not on BROWSER_LIST at the time of this check. No changes.
