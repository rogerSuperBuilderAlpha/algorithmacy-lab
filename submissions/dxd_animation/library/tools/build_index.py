#!/usr/bin/env python3
"""Generate the dxd_animation library's index files from the card frontmatter.

Deterministic: output depends only on the card files on disk (sorted). Adapted from
D/current/monograph/library/tools/build_index.py; the only changes are the facet/claim tags in place of
chapter/section tags and the body heading "What the paper uses it for". It formats the records; it
writes no card prose.

    python3 -I tools/build_index.py           # rewrite INDEX.md, TRACKER.tsv, references.bib, REFERENCES_APA.md
    python3 -I tools/build_index.py --check   # exit 1 if any output is stale or a card is malformed
"""
import glob
import os
import re
import sys

LIB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(LIB, "cards")
OUTS = {k: os.path.join(LIB, k) for k in ("INDEX.md", "TRACKER.tsv", "references.bib", "REFERENCES_APA.md")}

VOCAB = {
    "type": {"article", "book", "chapter", "proceedings", "report", "thesis", "preprint", "web", "legal",
             "dataset", "software"},
    "role": {"anchor", "support", "contrast", "method", "data"},
    "load": {"load-bearing", "exists"},
    "read_depth": {"full_text", "partial", "abstract", "metadata"},
    "verified": {"pending", "verified", "corrected", "unverifiable"},
    "status": {"cited", "candidate", "dropped"},
}
REQUIRED = ["key", "apa", "authors", "year", "title", "type", "facets", "claims", "role", "load",
            "read_depth", "object_read", "verified", "status", "added", "run"]
LISTS = {"facets", "claims", "prior_cards"}
BODY = ["## What it argues", "## What the paper uses it for", "## Loci", "## Caution"]
FACETS = {
    "F1": "Animation theory and the animator's craft",
    "F2": "Apparent motion and film perception",
    "F3": "Anthropomorphism, the ELIZA effect, the media equation",
    "F4": "Stream timing: typing delays, token pacing, latency",
    "F5": "Deciding with a moving goal: goal formation, constructed preference, NDM",
    "F6": "Choice architecture, digital nudging, dark patterns",
    "F7": "Platform opacity, co-optation, transparency critique",
    "F8": "The HF automation dyad versus a triad",
    "F9": "Interface animation in HCI",
    "F10": "Agent-mediated shopping and agentic commerce",
    "G": "Gap check: prior work framing LLM interfaces as animation",
    # run 2 (dxda-lib-2026-11b), added 2026-11-11 for the model paper
    "F11": "The animator's craft: principles, keys and in-betweens, timing, staging",
    "F12": "Animation principles carried to interfaces, robots and agents",
    "F13": "Competence and intuition under opaque, changing rules",
    "G2": "Gap check 2: prior work selecting animation craft for decision design",
    # run 3 (dxda-lib-2026-12), added 2026-12-02 for the full rewrite (R9-R12)
    "F14": "Emergent goals: goal discovery in conversational search and agent-assisted choice",
    "F15": "Anticipated change: change blindness, rule-change notification, warning cues, calibration",
    "F16": "Triadic intermediaries: agentic commerce, multi-stakeholder recommenders, AI principal-agent",
    "F17": "Attribution and provenance in LLM output; stability across regenerations",
    "F18": "Commitments and provisional output: mixed initiative, editable plans, keyframed LLM work",
    "F19": "Character versus decision craft: LLM anthropomorphism, persona, trust and accuracy",
    "F20": "Method warrant: cross-domain design transfer and theory-building in HF/E",
    "F21": "Animation craft, the unread core: Silvio, Thomas & Johnston, Williams, Lamarre",
    "F22": "Watching the stream: eye movements in reading, event segmentation, attention and automation monitoring (Spaces proposal)",
    "G3": "Gap check 3: all legs, including 2026 preprints",
    # run 4 (dxda-lib-2026-12b), added 2026-12-03: leads from the Gemini Deep Research report (R18)
    "G4": "Gemini leads (run 4): Q1-Q9 of GEMINI_BRIEF.md, each fetched, carded and verified here",
    # run 7 (dxda-lib-2026-12e), added 2026-12-04: under-researched topics after v3 (R23, R24)
    "F23": "Dynamic and generated text as display: RSVP, scrolling, kinetic type, token pacing, animated vs static, segmenting, position and order effects",
    "F24": "Rival accounts: dark patterns, mandated disclosure, common agency, algorithmic management and competencies, folk theories",
    "F25": "Human factors foundations: mode awareness, trust in automation, situation awareness, attention theory, signal detection, Norman's gulfs",
    "F26": "Primary craft and theory sources: Thomas & Johnston, Silvio, Saenger, Rayner, Lachman, Stark & Vanden Broeck, Burrell, Kaplin, Lamarre",
    "F27": "Gaps in the model: goal formation, counterpart inference, operator incentives and ranking rules, learning over time, designers, the triad in people, measuring algorithmacy",
    "F28": "Scope: voice agents and screen-reader access, agent-to-agent negotiation, culture and anthropomorphism",
    "F29": "Novelty check 7: selection of animation techniques by decision competencies",
    # run 8 (dxda-lib-2026-12f), added 2026-12-05: the restart on stop motion (R34)
    "F30": "Stop-motion craft in practitioners' words: Purves, Shaw, Gasek; Laika and Knight; Lavis and Szczerbowski; trade interviews as testimony",
    "F31": "What only stop motion has: the hand's trace, replacement faces, seams, real material; against drawn and computer animation",
    "F32": "The animator's working conditions: what cannot be seen or undone, preview tools; who judges and binds the animator",
    "F33": "The puppet triangle and the animator's seat; the animator as performer",
    "F34": "What the audience does: disbelief, double vision, make-believe, depiction; stage magic and ventriloquism; eye-movement studies",
    "F35": "Belief in AI characters: benefit and harm; fiction and role-play accounts; disclosure and breaking the illusion",
    "F36": "Prior transfers from animation and puppetry to agents and robots; novelty check 8: stop-motion craft applied to human-AI interaction",
}
CLAIMS = {
    "c1": "a moving goal breaks conversion-era design",
    "c2": "the user is human: biological, cognitive, emotional",
    "c3": "the platform environment is opaque, co-optive and triadic",
    "c4": "an LLM interface is an animation",
    "c5": "animation is opaque: the missing frames",
    "c6": "animation is co-optive: the viewer locks in; the user also animates",
    "c7": "animation is triadic: viewer, character, animator",
    "c8": "DXD must apply the animator's methods",
    "c9": "gap: no prior work frames LLM interfaces as animation for decision design",
    # run 2 (dxda-lib-2026-11b): claims of the model (../../MODEL.md)
    "m1": "opaque row: idempotent interpretation; staging and labelled sources",
    "m2": "co-optive row: intent specification; key poses and instructions to other hands",
    "m3": "triadic row: intuitive governance tracking; anticipation and change between moves",
    "m4": "transfer warrant: craft carries over only through an account of the receiver",
    "m5": "dissociation: craft spent on the character versus craft spent on the decision",
    "m6": "boundary: the model applies where an intermediary binds a counterpart",
    "m7": "gap: no prior model selects animation craft through decision competencies",
    # run 3 (dxda-lib-2026-12): the propositions as claims, so cards can be tagged against P1-P7
    "p1": "P1 selection: techniques passing the selection rule beat principles applied wholesale",
    "p2": "P2 staged seats: labelled staging stabilises attribution across regenerations",
    "p3": "P3 key poses: fixed commitments with provisional in-betweens raise decision quality",
    "p4": "P4 anticipated change: a cued, between-decision rule change is detected and calibrated",
    "p5": "P5 dissociation: character craft raises liking and confidence, decision craft raises quality",
    "p6": "P6 boundary: gains are larger when the intermediary binds a counterpart",
    "p7": "P7 designers: competencies beat a principles list for designers",
    # run 7: R23 thesis and the v3 propositions not covered by p1-p7
    "p0": "P0 medium: display, order and content selection change detection and choice, not only ratings",
    "r23": "R23 thesis: on-screen text is an image; display, order and content are the animation",
    # run 8: the issues of RUN8_S0.md section 2, each with answer A and rival answer B fixed before reading
    "q0": "Q0: is AI interaction animation rather than text?",
    "q1": "Q1: how stop-motion animators carry a story frame by frame",
    "q2": "Q2: what makes an audience accept the puppet: hiding the making, showing it, or both",
    "q3": "Q3: why stop motion and not drawn or computer animation",
    "q4": "Q4 opaque: what the animator cannot see or undo",
    "q5": "Q5 co-optive: whether anything evaluates and binds the animator with another party",
    "q6": "Q6 triadic: who the three parties are and where the animator sits",
    "q7": "Q7: the audience's state: suspended disbelief, double vision, make-believe, depiction",
    "q8": "Q8: whether showing the operator keeps the operator in mind",
    "q9": "Q9: what belief in an AI character does to people",
    "q10": "Q10: what has been carried from animation and puppetry to agents and robots, and what was tested",
    "q11": "Q11 gap: whether anyone has applied stop-motion craft to human-AI interaction",
    "q12": "Q12: where audiences of puppets and animation look",
}


def frontmatter(text):
    fm = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    for line in m.group(1).splitlines():
        mm = re.match(r"([A-Za-z_]+):\s*(.*)$", line)
        if not mm:
            continue
        k, v = mm.group(1), mm.group(2).strip()
        if k in LISTS:
            v = [x.strip().strip('"') for x in v.strip("[]").split(",") if x.strip()]
        else:
            v = v.strip('"')
        fm[k] = v
    return fm


def load():
    cards, malformed = [], []
    for p in sorted(glob.glob(os.path.join(CARDS, "*.md"))):
        name = os.path.basename(p)[:-3]
        text = open(p, encoding="utf-8").read()
        fm = frontmatter(text)
        problems = []
        if fm is None:
            malformed.append(f"{name}: no frontmatter")
            continue
        problems += [f"missing {k}" for k in REQUIRED if not fm.get(k)]
        if fm.get("key") and fm["key"] != name:
            problems.append(f"key {fm['key']} != filename")
        for k, allowed in VOCAB.items():
            if fm.get(k) and fm[k] not in allowed:
                problems.append(f"{k}={fm[k]}")
        bad = [c for c in fm.get("facets", []) if c not in FACETS]
        if bad:
            problems.append(f"facets {bad}")
        bad = [c for c in fm.get("claims", []) if c not in CLAIMS]
        if bad:
            problems.append(f"claims {bad}")
        problems += [f"no section '{h}'" for h in BODY if h not in text]
        if problems:
            malformed.append(f"{name}: " + "; ".join(problems))
        fm["_path"] = f"cards/{name}.md"
        cards.append(fm)
    return cards, malformed


def cell(s, n=None):
    s = (s or "").replace("|", "\\|")
    return s if n is None or len(s) <= n else s[: n - 1] + "…"


def table(rows):
    L = ["| key | work | role | load | read | verified |", "|---|---|---|---|---|---|"]
    L += [f"| [{c['key']}]({c['_path']}) | {cell(c.get('authors'), 40)} ({c.get('year')}). "
          f"{cell(c.get('title'), 70)} | {c.get('role')} | {c.get('load')} | {c.get('read_depth')} | "
          f"{c.get('verified')} |" for c in rows]
    return L


def index_md(cards):
    live = [c for c in cards if c.get("status") != "dropped"]
    n = len(live)
    count = lambda k, v: sum(1 for c in live if c.get(k) == v)
    L = ["# Option C library — index", "",
         "*Generated by `tools/build_index.py`. Do not edit by hand — edits are overwritten.*", "",
         f"**{n} live cards** ({len(cards) - n} dropped). "
         f"Read depth — full_text {count('read_depth', 'full_text')}, partial {count('read_depth', 'partial')}, "
         f"abstract {count('read_depth', 'abstract')}, metadata {count('read_depth', 'metadata')}. "
         f"Verification — verified {count('verified', 'verified')}, corrected {count('verified', 'corrected')}, "
         f"unverifiable {count('verified', 'unverifiable')}, pending {count('verified', 'pending')}.", "",
         "Vocabularies and the card format are in `README.md`. `TRACKER.tsv` holds the same records for "
         "sorting and filtering.", ""]
    L += ["## Load-bearing cards not read in full", ""]
    weak = [c for c in live if c.get("load") == "load-bearing" and c.get("read_depth") in ("abstract", "metadata")]
    L += [f"- [{c['key']}]({c['_path']}) — {c.get('read_depth')}; claims {', '.join(c.get('claims', []))}"
          for c in weak] or ["*None.*"]
    L.append("")
    L += ["## By facet", ""]
    for f, name in FACETS.items():
        here = sorted((c for c in live if f in c.get("facets", [])), key=lambda c: c["key"])
        L += [f"### {f} — {name} ({len(here)})", ""]
        L += table(here) if here else ["*No cards yet.*"]
        L.append("")
    L += ["## By claim", ""]
    for cl, name in CLAIMS.items():
        here = sorted((c for c in live if cl in c.get("claims", [])), key=lambda c: c["key"])
        L += [f"### {cl} — {name} ({len(here)})", ""]
        L += table(here) if here else ["*No cards yet.*"]
        L.append("")
    L += ["## All cards, A–Z", "", "| key | year | title | facets | claims | status |", "|---|---|---|---|---|---|"]
    L += [f"| [{c['key']}]({c['_path']}) | {c.get('year')} | {cell(c.get('title'), 80)} | "
          f"{', '.join(c.get('facets', []))} | {', '.join(c.get('claims', []))} | {c.get('status')} |" for c in cards]
    return "\n".join(L).rstrip() + "\n"


def tracker(cards):
    cols = ["key", "year", "authors", "title", "type", "doi", "facets", "claims", "role", "load",
            "read_depth", "verified", "status", "object_read", "prior_cards", "added", "run"]
    rows = ["\t".join(cols)]
    for c in cards:
        rows.append("\t".join((", ".join(c.get(k, [])) if k in LISTS else str(c.get(k, ""))).replace("\t", " ")
                              for k in cols))
    return "\n".join(rows) + "\n"


BIBTYPE = {"article": "article", "book": "book", "chapter": "incollection", "proceedings": "inproceedings",
           "report": "techreport", "thesis": "phdthesis", "preprint": "misc", "web": "misc", "legal": "misc",
           "dataset": "misc", "software": "misc"}


def bib(cards):
    out = []
    for c in cards:
        if c.get("status") == "dropped":
            continue
        f = [("author", c.get("authors", "").replace(";", " and")), ("title", c.get("title")),
             ("year", c.get("year")), ("journal" if c.get("type") == "article" else "booktitle", c.get("venue")),
             ("volume", c.get("volume")), ("number", c.get("issue")), ("pages", c.get("pages")),
             ("doi", c.get("doi")), ("url", c.get("url"))]
        body = ",\n".join(f"  {k} = {{{v}}}" for k, v in f if v)
        out.append(f"@{BIBTYPE.get(c.get('type'), 'misc')}{{{c['key']},\n{body}\n}}")
    return "% Generated by tools/build_index.py from card frontmatter. Do not edit by hand.\n\n" + \
        "\n\n".join(out) + "\n"


def apa(cards):
    live = sorted((c for c in cards if c.get("status") == "cited"), key=lambda c: c.get("apa", "").lower())
    return "# References (APA 7) — cards with status `cited`\n\n" \
           "*Generated by `tools/build_index.py` from each card's `apa` field. Do not edit by hand.*\n\n" + \
           "\n\n".join(c["apa"] for c in live) + "\n"


def main():
    cards, malformed = load()
    outs = {"INDEX.md": index_md(cards), "TRACKER.tsv": tracker(cards), "references.bib": bib(cards),
            "REFERENCES_APA.md": apa(cards)}
    if "--check" in sys.argv:
        stale = [k for k, v in outs.items()
                 if not os.path.exists(OUTS[k]) or open(OUTS[k], encoding="utf-8").read() != v]
        for m in malformed:
            print("MALFORMED", m)
        if stale:
            print("STALE:", ", ".join(stale), "— run tools/build_index.py")
        print(f"{len(cards)} cards; {len(malformed)} malformed; {len(stale)} stale outputs")
        sys.exit(1 if (stale or malformed) else 0)
    for k, v in outs.items():
        open(OUTS[k], "w", encoding="utf-8").write(v)
    print(f"{len(cards)} cards; wrote {', '.join(outs)}")
    for m in malformed:
        print("WARNING malformed", m)


if __name__ == "__main__":
    main()
