# Stage 6b Recheck: PyPhi issues 162 and 164, representation invariance review

Mode: paper. Effort: standard. Date: December 25, 2026 (ET). Auditor: Manuscript Auditor.
Checked: `04_MANUSCRIPT_REV1.md`, against `04_MANUSCRIPT.md`, `05_AUDIT_AND_REDTEAM.md`, `HANDOFF_06a.md`, `runs/`, `source/`, the PyPhi source at `ce6ca31e`, and live GitHub and Crossref records.

## 1. Verdict

REVISE, limited to one citation. Remaining findings: 0 CRITICAL, 1 MAJOR, 7 MINOR.

The MAJOR finding (R1) is a citation attached to the wrong sentence. It credits this survey's own rerun to Will Mayner. Moving one citation fixes it. No other finding affects a result, a quotation, or the neutrality of the review. A further full recheck is not needed: after the R1 edit, confirm lines 47 and 49 by reading.

The bracketed statement at line 172 is an open author input and is not counted.

## 2. Remaining findings

### MAJOR

R1. Miscitation, section 4.1, lines 47 and 49 (m10 applied to the wrong sentence)
- Line 49 reads: "The reruns also covered the deterministic case under `iit4_2026`, which the issue table does not list, and there φ_s is 0 under every naming, with no null reason (Mayner, 2026b)."
- Mayner's comment on issue 162 says only "The deterministic 2023 example also reproduces." It reports nothing about the deterministic case under `iit4_2026`. That result comes from this survey's reruns.
- m10 asked for the citation on the last sentence of the paragraph above, now at the end of line 47, which is still uncited: "He referred the question of which local state relabelings should be allowed to the IIT authors and left the issue open, because the answer changes whether a system qualifies as a complex." His comment supports that sentence directly.
- Revision, line 47: "... because the answer changes whether a system qualifies as a complex (Mayner, 2026b)."
- Revision, line 49: "... and there φ_s is 0 under every naming, with no null reason."

### MINOR

R2. Labels reversed in the M6 trace script, `runs/trace_pre_specificity.py` and both outputs
- `make(eps, f)` flips unit A when `f[0]` is 1, but `NAMES` calls (0, 1) "A renamed". The script runs only (0, 0) and (0, 1), so every saved "A renamed" block is unit B renamed, with state (1, 0). The issue and the manuscript rename A, with state (0, 1).
- The numbers in the manuscript stand. I ran a corrected copy with A renamed on both commits. Every φ_s, diagnostic, normalized loss, cut size, and stored value is the same, because the two units are symmetric. Only the direction of the one-connection cut changes, and the manuscript does not state a direction.
- Revision: map (1, 0) to "A renamed" and (0, 1) to "B renamed", run (1, 0), regenerate both outputs, and correct the label in `HANDOFF_06a.md`.

R3. Gaps in the saved trace output, same files
- The last header says "partition margins", but no margin is printed. Line 67 says the two normalized losses "agree to within floating point error". The saved output shows 0.461721 for both at six decimals, which does not show agreement at that level. My Stage 5 trace measured a gap of about 1.5e-17, so the sentence is correct.
- The line "renamed input column for A, row (0,1)" prints 0.05, the unchanged entry. The changed value, 0.050000000000000044, appears only in the last section.
- Revision: print both normalized losses with `repr` and their difference, and drop or correct the input column line.

R4. Abstract, line 7: "the intended options can come only from the IIT authors"
- This is a side effect of replacing "readings" with "options". Options are listed by the review, and what the authors can supply is the intended meaning.
- Revision: "the intended interpretation can come only from the IIT authors".

R5. Section 4.3, line 61: "Neither group settles whether ..."
- The two named groups no longer appear before it, and section 4.5 uses "group" in its mathematical sense.
- Revision: "Neither set of passages settles whether ..."

R6. Compound hyphen (m19), line 162: "the constant unit argument"
- Line 164 has "the constant-unit argument". Revision: "the constant-unit argument" at line 162. The noun phrase "deterministic constant unit" at line 119 is correct as it stands.

R7. Section 5.5, line 133: "as the documentation now describes. It is documented, in a passage added by pull request 169, and users can hold it fixed"
- The second sentence repeats the first. Revision: "The declared matrix can also be treated as part of the model, as the documentation now describes in a passage added by pull request 169, and users can hold it fixed (Mayner, Marshall, Albantakis, et al., 2026)."

R8. Locator, line 49: `docs/howto/tie-breaking.md`, "line 203"
- The clause runs over lines 202 to 203 at `ce6ca31e`. Revision: "lines 202 to 203".

## 3. Disposition of Stage 5 findings

### MAJOR: 17 of 17 resolved in the text

| Finding | Status | REV1 lines | Basis |
|---|---|---|---|
| M1 | RESOLVED | 35, 97, 133, 153, 172 | Pull request 169 is named as the source of the exception and the 5,040 bound wherever they are used as evidence |
| M2 | RESOLVED | 21, 172 | First-person statement that Roger is the reporter |
| M3 | RESOLVED | 125, 133 | IIT 4.0 p. 37 added, with the limit that example 2 is not purely feed-forward |
| M4 | RESOLVED | 83, 129, 150, 154 | "Artifact" and "No resolution needed" rows are in Table 1 |
| M5 | RESOLVED | 61, 83 | Pages now pp. 5-6, 30 |
| M6 | RESOLVED | 67, 79 | Cause stated and traced; see R2 and R3 for the script |
| M7 | RESOLVED | 73, 75 | Sufficient condition, conditional converse, four assumptions |
| M8 | RESOLVED | 77 | Current-state option added, with its description dependence |
| M9 | RESOLVED | 119 | 58 of 103, with the thirteen noisy cases separate |
| M10 | RESOLVED | 115, 117 | Argument and samples are stated separately |
| M11 | RESOLVED, author input open | 23, 172 | New scripts and exclusions added; who produced the derivations and scripts is for Roger to state |
| M12 | RESOLVED | 87 | Moon, 2019, p. 9 |
| M13 | RESOLVED | 13, 21, 97 | Pull request 171 cited |
| M14 | RESOLVED | 29 | Mayner, Marshall, and Tononi (2026) cited |
| M15 | RESOLVED | 158, 164 | Micro and macro units with exactly two states |
| M16 | RESOLVED | 17, 83 to 89, 129 to 135, 164 | No ordinal chains; the repeated option and objection pattern is gone |
| M17 | RESOLVED | 23, 67, 79, 121, 139 | Disclaimers removed |

### MINOR: 16 resolved, 2 partially resolved, 1 unresolved

| Finding | Status | Note |
|---|---|---|
| m1 to m9 | RESOLVED | m6 suffixes are in title order and correctly remapped, see section 4 |
| m10 | PARTIALLY RESOLVED | Citation added to the wrong sentence, see R1 |
| m11 to m14 | RESOLVED | m14 locator needs one more line, see R8 |
| m15 | UNRESOLVED, acceptable | UAI publisher left as it was because it could not be confirmed. Not counted above |
| m16 to m18 | RESOLVED | One side effect in the abstract, see R4 |
| m19 | PARTIALLY RESOLVED | One compound left, see R6 |

Claim strength: no unsupported shifts. "One proposed explanation is" became "The cause is", which the trace supports. The group argument became narrower. Lines 47 and 49 are the only new support error.

## 4. Citations and references

- Parity: 24 reference entries, all cited, and every in-text citation has an entry.
- GitHub suffixes: VERIFIED. Mayner 2026a is the issue 164 comment, 2026b the issue 162 comment, and 2026c pull request 171. rogerSuperBuilderAlpha 2026a is issue 163, 2026b issue 164, 2026c issue 162, and 2026d pull request 169. Apart from R1, each use points to the right item. The dates match GitHub in Eastern Time.
- Pull request 171: VERIFIED live. Author wmayner; title as cited; opened December 24, 2026, at 11:20 PM ET and merged at 11:43 PM ET. Its description says that it includes the commits from pull request 169, which supports line 13.
- Mayner, Marshall, and Tononi (2026): VERIFIED live. The DOI resolves, and Crossref gives the cited title, authors, *Entropy* 28(4), 410. Eq. 23 defines φ_s as the minimum of φ_c, φ_e, and ii(s) after the partition is chosen, which supports line 29. The link to the `iit4_2026` preset comes from PyPhi's source comments, which cite this equation.
- The 15 DOIs in the original list resolved in Stage 5 and were not resolved again.

Quotations: none was dropped. Three quoted strings are new.

| String | Status |
|---|---|
| "typically favors larger purviews" | VERIFIED, S1 Text p. 3, full text |
| "is always correct and only slower" (inside the longer documentation quotation, line 35, and at line 37) | VERIFIED, `docs/conventions.md` lines 197 to 198 |
| "Cause-effect power at the micro grain" (section name used as a locator) | VERIFIED, section 2.1 of the published text |

## 5. M6 trace

Logic: `make` builds the renamed system by applying the flip to both the rows and the outputs, and the state follows it. The log records the partition, cut size, φ_s, and normalized loss for each tied specified state. The forced test replaces the identity check and then restores it. The saved outputs cover both commits. The only errors are R2 and R3.

| Setting | Original: cut, φ_s, normalized | A renamed, both tied states |
|---|---|---|
| `ce6ca31e`, 2023, 0.05 | both connections, 0.923441, 0.461721 | one, 0.461721, 0.461721 |
| `ce6ca31e`, 2023, 1/16 | both, 0.902878, 0.451439 | both, 0.902878, 0.451439 |
| `ce6ca31e`, 2026, 0.05 | both, 0.148001, 0.074001 | one, 0.148001, 0.148001 |
| `ce6ca31e`, 2026, 0.2 | both, 0.429429, 0.214715 | one, 0.319093, 0.319093 |
| `07793e66`, 2023, 0.05 | both, 0.923441, 0.461721 | both, 0.923441, 0.461721 |

With the identity test forced to accept on `ce6ca31e`, the renamed systems return 0.461721, 0.902878, 0.148001, and 0.319093, which supports line 79. The renamed input holds 0.050000000000000044, which supports line 67. All trace values in REV1 are VERIFIED.

## 6. Neutrality and scope

- Both issues list "no change needed" options in Table 1, and the text gives each option support and an objection.
- IIT 4.0 p. 37 and pp. 5-6, 30 are used on the side they support.
- The review recommends no option. Lines 7, 135, and 168 say that it settles neither issue.
- Roger's role in the issues and in pull request 169 is disclosed at lines 21, 35, and 172.
- Stage 3 scope is intact: the same sections and the same two issues, with no new theoretical claim. Two "Readings" headings became "Options", and heading 5.3 is now "An Argument About φ_s = 0".

## 7. Hygiene

PASS apart from R6.
- `clean_prose.py --inspect`: 0 flagged characters.
- Em dashes 0, en dashes 0. Bold appears only on the Keywords label. No subtitle in the title.
- Parenthetical citations stand at sentence ends, apart from table cells.
- Words: 7,509 in total, 6,864 before the references (headings, abstract, and tables included), 643 in the references.

## 8. Style against the Substack prose model

PASS apart from R4, R5, and R7. This was judged by reading, separately from the hygiene counts.
- No "First, Second, Third" chains, editorial "we", rhetorical questions, grading adjectives, or "not X, but Y" constructions.
- The five disclaimers in M17 are gone. "Does not" and similar forms appear 26 times. Those I read state a limit of a source or a result.
- "Reading" appears 7 times, and none of these uses names an option.
- Mean sentence length is about 22 words.
- Restyling dropped no quotation, concession, or reference.

## 9. Unverified or not checked

- m15, the UAI publisher.
- Material the manuscript itself reports as not public: the census of 16,384 systems, the separate NumPy implementation, and the four lab studies.
- The random samples were not rerun in this recheck. Their counts were checked in Stage 5 against the saved outputs.

## 10. Inputs needed from Roger

1. Text for the bracketed statement at line 172 on his own review and changes.
2. Agreement to the first-person disclosures at lines 21, 35, and 172.
3. Wording on AI assistance in the scripts, the derivations, and pull request 169, whose description says that it was generated with Claude Code.
4. The UAI publisher, if he wants that entry completed.

## 11. Integrity

SHA-256 of `04_MANUSCRIPT_REV1.md`, before and after: `50946d8e4082d8b9ac07aec9241008d9ca73ff6b66c4aeb7f4a168ba85355fe9`. Unchanged.
SHA-256 of `04_MANUSCRIPT.md`: `c0fdc2f0ff7904531a3928292cac006c39941cbec3808c3c32ec529b7ba8d327`. Unchanged.
