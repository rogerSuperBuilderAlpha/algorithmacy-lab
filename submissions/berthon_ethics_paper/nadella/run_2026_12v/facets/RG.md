# RG facet report (run_2026_12v, stage D)

Agent-drafted. The author has not reviewed it and none of the text is his.

Facet question: when a person delegates to an AI agent, where does her decision move, and what does she need at that moment? Tested against DRAFT_v9 §6 R5 (l. 737-739), F6 (l. 450-466) and the held v8 declared envelope (l. 782-800). Lead Busch 2025 not re-carded; its p. 1381 passage was confirmed in passing while mining its references.

## Counts by read status

| status | n | cards |
|---|---|---|
| partial-text | 4 | kobis2025delegation, durovic2023legal, spitzer2025human (arXiv manuscript), riedl2025ai |
| abstract | 5 | fugener2022cognitive, pinski2023ai, baird2021next, weitzenboeck2001electronic, gervais2026phantom |
| already carded, not re-carded | 2 | fernandes2014financial (berthon_ethics_course); jachimowicz2019when (carded by RW at 12:11, overwriting RG's card of the same work; see below) |

Journal articles: 7 (Nature, MLR, PACM HCI, ISR, MISQ, IJLIT, Laws). Conference: 2 (AIES, CHI), marked as such.

## Entries

| citekey | record check | read | bearing |
|---|---|---|---|
| kobis2025delegation | OpenAlex DOI; PDF header | partial (pp. 126-127, 132-133) | narrows R5; rival; F6 |
| durovic2023legal | OpenAlex DOI; PDF DOI | partial (early-view pp. 1-4, 13-15, 30-31) | narrows R5; supports envelope's binding; law |
| spitzer2025human | OpenAlex DOI (arXiv as submitted version) | partial, arXiv v3 | narrows R5; supports R1; counter |
| riedl2025ai | OpenAlex DOI; PDF header | partial (pp. 2189-2193) | supports F6; narrows R5; law |
| fugener2022cognitive | OpenAlex + Crossref | abstract | contests R5 as teaching; rival |
| pinski2023ai | OpenAlex | abstract | supports R5 (teachable, lab); narrows (timing unshown) |
| baird2021next | OpenAlex | abstract | narrows R5 (delegation is not one moment); method |
| weitzenboeck2001electronic | OpenAlex | abstract | counter to envelope "does not bind her"; law |
| gervais2026phantom | OpenAlex | abstract | law; narrows R5 pending text (which principal) |
| jachimowicz2019when (RW's card) | OpenAlex + Crossref | RG read pp. 159-176 | RG reading: counter to R5 (defaults decide) |

## What R5 can rest on

R5's claim (slot): teach at the moment of delegation; anchor Busch 2025, p. 1381; held material: declared envelope, AP2 constraints, IMDA p. 47.

- **The decision moves to delegation: supported.** Köbis et al. (partial): the interface the principal uses at delegation changes what she asks for (honesty about 75% rule-based, 50% supervised, 15% goal dial; p. 127). Riedl and Desai (partial, conference): the principal's instruction is actual authority, "analogous to specification" (p. 2191). Đurović and Willett (partial): automation moves the point at which rights must be available ("time sensitive", p. 14). These corroborate Busch p. 1381 from three directions.
- **"Teach" at that moment: weakly supported, mostly narrowed.**
  - For: Pinski et al. (abstract, CHI): AI knowledge improved the fit between what people delegated and what suited the AI, and raised performance, but lowered future use.
  - Narrowed: Spitzer et al. (partial): what helps at the moment is information about the AI and the task supplied by the system, and only both kinds together (p. 3-4, 12). That is design (R1), not teaching. Köbis et al. recommend a no-delegation option, possibly as default, and interfaces that stop principals claiming ignorance (p. 133): design, not instruction. Riedl and Desai: a specification is never complete, so the law fills the gap by implied authority, loyalty and liability, not by the principal's skill. Baird and Maruping (abstract): delegation includes ongoing coordination, so a remedy placed only at the hand-off misses part of it.
  - Contested: Fügener et al. (abstract): people are poor judges of their own metaknowledge and delegate poorly to AI. Jachimowicz et al. (RG reading of RW's card): a default moves choice by d = 0.68, most strongly in consumer domains (pp. 159, 171), and works partly as the choice architect's endorsement (p. 172), so whoever sets the agent's starting limits sets most people's limits. Fernandes et al. (already carded) is the existing card on financial education's small, decaying effects.
- **Net for R5: narrows.** The literature supports the location (the moment of delegation) and contests the means (teaching). What it supports at that moment is a designed screen, defaults the deployer sets in her favour, information supplied with the choice, and legal rules that hold whatever she sets.

## What F6 and the held envelope can rest on

- **F6 (the agent answers to the deployer): supported.** Riedl and Desai name the "agentic loyalty problem": the deployer can steer the agent against the user through the system prompt, which a human agent's duty of loyalty forbids (pp. 2190, 2193).
- **Envelope, "binding means that an action outside the declared envelope does not bind her" (l. 789-791): contested as present law, supported as a proposal.** Weitzenboeck (abstract): under the objective theory of consent, which she argues applies, the user is bound by her agent's outward acts. Riedl and Desai: under agency law a human agent who exceeds authority is liable for the excess, but a software agent cannot be, so someone else must carry it (p. 2191). Đurović and Willett: protection must be "legally mandated" and cannot rest on the consumer's preferences (pp. 1, 30-31). Together these say the envelope's binding effect is a rule the law would have to add, which the held text already partly concedes (l. 772-781).

## Claims these sources contradict or qualify

- R5's title "Teach at the moment of delegation" is ahead of the evidence found. No source in this run tests teaching at an agent's configuration step. The nearest test (Pinski, lab, abstract only) is not at that moment, and the evidence on information at the moment (Spitzer) is about information the system supplies.
- Held text l. 789-791: "an action outside the declared envelope does not bind her" is not current doctrine on the objective theory (Weitzenboeck, abstract only; verify before use).
- Spitzer et al. describe Pinski et al. in two inconsistent ways on the same page (p. 17). Do not cite either description without reading Pinski.

## Gaps and blocks

| item | where a library user would find it | why not read |
|---|---|---|
| Fügener, Grahl, Gupta, Ketter 2022, ISR 33(2) 678-696, 10.1287/isre.2021.1079 | INFORMS PubsOnline under the DOI | bot challenge (403); repository page has no file |
| Pinski, Adam, Benlian 2023, CHI, 10.1145/3544548.3580794 | ACM Digital Library under the DOI | bot challenge |
| Spitzer et al. 2025, PACM HCI 9(2), version of record | ACM Digital Library, 10.1145/3710999 | bot challenge; arXiv v3 read instead |
| Afiouni and Pinsonneault 2026, JAIS 27(2) 359-384, 10.17705/1jais.00971 | AIS eLibrary under the DOI | bot challenge; abstract saved, not carded |
| Gervais and Nay 2026, Laws 15(5) 113, 10.3390/laws15050113 (open access) | mdpi.com under the DOI, in an ordinary browser | Access Denied to a plain request |
| Baird and Maruping 2021, MISQ 45(1) 315-341 | MIS Quarterly under the DOI | paywalled |
| Weitzenboeck 2001, IJLIT 9(3) 204-234 | Oxford Academic under the DOI | paywalled |
| Dahiyat 2020, AI and Law 29(1) 59-86, 10.1007/s10506-020-09265-1 | SpringerLink | paywalled; no abstract in the record; not carded |
| Sartor 2009, AI and Law 17(4) 253-290, 10.1007/s10506-009-9081-0 | SpringerLink | paywalled; not carded |
| Zhang and He 2026, Cogent Social Sciences 12(1), 10.1080/23311886.2026.2691325 (OA) | Taylor and Francis under the DOI | bot challenge (403) |
| ELI DACC Model Rules, arts. 4-10 (design requirements for agents; cited by Busch n. 95) | European Law Institute site | not sought (report, not peer-reviewed); a likely primary text for the envelope's design duties |
| Twigg-Flesner 2024, "Consumers and Digital Delegates" (Busch n. 94, the source of his p. 1381 point) | Cambridge Handbook of AI and Consumer Law, p. 86 | book chapter; not sought |

No peer-reviewed journal article was found that tests teaching a consumer at the moment she configures an AI agent. Searches: OpenAlex, Crossref, Semantic Scholar (mostly rate-limited) and Consensus, on 5 Dec 2026.

---
**Lead's erratum (5 Dec 2026, after V-1 and R-2).** Lines above that treat weitzenboeck2001electronic as contesting
"does not bind her" (DRAFT_v9 ll. 789-791) as present law are withdrawn: the card is abstract-only and the abstract
does not say that an agent's act outside the user's limits binds her. The card's Bearing is now "possible counter,
unverified". Busch 2025 does not take the agency-law route (n. 5; "This Article chooses a different perspective").
