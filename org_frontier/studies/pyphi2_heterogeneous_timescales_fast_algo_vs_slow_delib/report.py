"""Render the timescale study report from computed results."""
from __future__ import annotations

from typing import Any


def render(res: dict[str, Any]) -> str:
    rows = res["rows"]
    index = {(r["n"], r["condition"], r["state_label"], r["formalism"]): r for r in rows}

    def find(n: int, regime: str, layout: str, rate: float) -> dict[str, Any]:
        return next(
            c for c in res["structure"]
            if c["n"] == n and c["regime"] == regime and c["layout"] == layout
            and c["r_slow"] == rate
        )

    def get(n: int, regime: str, layout: str, rate: float,
            label: str = "consensus", year: str = "2026") -> dict[str, Any]:
        c = find(n, regime, layout, rate)
        return index[n, c["condition"], label, "IIT_4_0_" + year]

    def num(v: Any, digits: int = 4) -> str:
        return "unresolved" if v is None else f"{v:.{digits}f}"

    def cell(r: dict[str, Any]) -> str:
        score = "null" if r["partition_score"] is None else f'{r["partition_score"]:.5f}'
        if r["complex_units"] is None:
            us = "unresolved"
        elif len(r["complex_units"]) == r["n"]:
            us = f'all {r["n"]}'
        elif not r["complex_units"]:
            us = "none"
        else:
            us = ",".join(str(u) for u in r["complex_units"])
        return f'{num(r["phi_s"])} / {score} / [{us}]'

    names = {
        "uniform_fast_mobius": "Uniform fast",
        "uniform_slow_mobius": "Uniform slow",
        "fast_algo_slow_humans_mobius": "Two fast algorithms",
        "half_fast_half_slow_bipartite_mobius": "Half fast",
        "fast_coercive_algo_slow_humans": "One-way coercion",
    }

    def label(c: dict[str, Any]) -> str:
        name = names[c["regime"]]
        if c["layout"] in ("alternating", "block"):
            name += ", " + c["layout"]
        return name

    two = "fast_algo_slow_humans_mobius"
    het = {two, "half_fast_half_slow_bipartite_mobius"}

    def select(n: int, year: str, d: int) -> list[dict[str, Any]]:
        return [
            r for r in rows
            if r["n"] == n and r["formalism"] == "IIT_4_0_" + year
            and r["d"] == d and r["regime"] in het
        ]

    def unified(rs: list[dict[str, Any]]) -> int:
        return sum(r["complex_classification"] == "unified" for r in rs)

    h = res["headlines"]
    lines = [
        "# Fast algorithmic feedback and slow human deliberation",
        "",
        "An online committee may receive a new algorithmic recommendation every few seconds, while its members need hours to reconsider their positions. This study asks whether such a difference in speed can split a deliberating group. It changes the update rates of units that otherwise follow the same deliberative rules and measures whether the units remain integrated.",
        "",
        "## How the model represents time",
        "",
        "Each binary unit holds 0 or 1. In the deliberative network, unit u reads itself, unit (u + 1) mod n, and unit (u + n/2) mod n. Its rule returns the parity of these three bits: 1 when an odd number of them are 1, and 0 otherwise. Every unit can influence every other unit through some chain of these connections. The campaign calls this directed network a Möbius ring.",
        "",
        "The update rate r is the probability that a unit applies its rule during one time step. When it applies the rule, the output flips with noise probability eps = 0.05. With probability 1 - r, the unit keeps its previous state, so noise applies only when the unit updates. Given the current state, the units make their transitions independently. A unit with r = 0.10 updates once every ten steps on average.",
        "",
        "The fast baseline sets every rate to 1. The slow baselines set every rate to 0.25 or 0.50. In the main mixed regime, two algorithmic units, 0 and n/2, update at rate 1, and the remaining units update at 0.10, 0.25, 0.50, or 0.75. These two algorithmic units read each other directly. The half-and-half regime makes half of the units fast, either the even-numbered units (alternating) or the first half (block), with slow rates 0.10, 0.25, or 0.50. The recorded name of this regime contains the word bipartite, although the Möbius graph also has connections within each speed group.",
        "",
        "The coercive control has one fast controller, unit 0, which retains its own state unless noise flips it. Every other unit copies the controller at rate 0.25, retaining its previous state on steps when it skips an update. None of these units sends information back to the controller. This control changes both wiring and logic, so comparing it with the deliberative networks does not isolate the effect of speed.",
        "",
        "## What is measured",
        "",
        "Integrated information theory (IIT 4.0) measures how much a system's current state constrains its own past and future, comparing the intact system with versions in which connections are cut. Each table cell first gives phi_s, the integrated information of the whole system. The second value is partition_score, the normalized score of the selected partition; null means PyPhi returned no partition. The third value lists the units in the strongest complex, a complex being a set of units that IIT identifies as an integrated entity. The time ratio divides the fast rate by the slow rate.",
        "",
        "Six units are evaluated with exact partition search (EXACT), and the complex search considers every subset. Sixteen units use the upper-bound partition search (UPPER_BOUND). At sixteen units, the complex search considers only the whole system, the fast group, the slow group, and each single unit; uniform regimes use the two contiguous halves as groups. An untested subset could contain a stronger complex at sixteen units.",
        "",
        "Both IIT_4_0_2026 and IIT_4_0_2023 evaluate every condition. The 2026 version adds an intrinsic-information limit to system integration. The installed PyPhi commit 404a74b810f2932712740ac0c82c6d6b4fb93b7a (PR #187) has no separate IIT_4_0_2022 formalism. Its available versions are IIT 3.0, IIT 4.0 (2023), and IIT 4.0 (2026), so this study reports the two available IIT 4.0 versions.",
        "",
        "Consensus (d = 0) means every unit is 0. One dissent state sets only unit 0 to 1, and the other sets only unit n - 1 to 1. Unit 0 is fast and unit n - 1 is slow in every mixed regime; uniform regimes use the same positions. The results cover these three states, out of 64 possible states with six units and 65,536 with sixteen.",
        "",
        "## Results",
        "",
    ]
    for n in (6, 16):
        for year in ("2026", "2023"):
            scope = "exact partitions, all subsets" if n == 6 else "upper-bound partitions, restricted complex candidates"
            lines += [
                f"### n = {n}, IIT 4.0 ({year}), {scope}",
                "",
                "Each entry is phi_s / partition_score / [complex units].",
                "",
                "| Regime | Slow rate | Time ratio | Consensus | Fast-unit dissent | Slow-unit dissent |",
                "| --- | --- | --- | --- | --- | --- |",
            ]
            for c in res["structure"]:
                if c["n"] != n:
                    continue
                cells = [cell(index[n, c["condition"], s, "IIT_4_0_" + year])
                         for s in ("consensus", "fast_unit_dissent", "slow_unit_dissent")]
                ratio = f'{c["timescale_ratio"]:.2f}'.rstrip("0").rstrip(".")
                lines.append(f'| {label(c)} | {c["r_slow"]:.2f} | {ratio} | ' + " | ".join(cells) + " |")
            lines.append("")

    a6 = get(6, two, "opposed_pair", .10)
    a16 = get(16, two, "opposed_pair", .10)
    f6 = get(6, "uniform_fast_mobius", "uniform", 1)
    f16 = get(16, "uniform_fast_mobius", "uniform", 1)
    s6 = get(6, "uniform_slow_mobius", "uniform", .25)
    s16 = get(16, "uniform_slow_mobius", "uniform", .25)
    b6 = get(6, two, "opposed_pair", .25)
    b16 = get(16, two, "opposed_pair", .25)
    p6 = get(6, two, "opposed_pair", .75, "fast_unit_dissent")
    q6 = get(6, two, "opposed_pair", .75, "slow_unit_dissent")
    p16 = get(16, two, "opposed_pair", .75, "fast_unit_dissent")
    q16 = get(16, two, "opposed_pair", .75, "slow_unit_dissent")
    a6_23 = get(6, two, "opposed_pair", .10, year="2023")

    lines += [
        "## Where the fast algorithms separate from slow units",
        "",
        f'With six units in consensus under the 2026 version, the uniform fast network has phi_s = {num(f6["phi_s"])}. Slowing every unit to 0.25 reduces this to {num(s6["phi_s"])} while retaining all six units in one complex. Keeping two units fast and setting the other four to 0.25 gives phi_s = {num(b6["phi_s"])}, again with all six units. Slowing those four units further to 0.10, a tenfold difference in speed, gives whole-system phi_s = {num(a6["phi_s"])}. The strongest complex then consists only of the two fast units {a6["complex_units"]}, with phi_s = {num(a6["complex_phi"])}, and the four slower units remain in smaller separate complexes.',
        "",
        f'The same tenfold mismatch separates the fast pair at sixteen units. Under the 2026 version at consensus, units {a16["complex_units"]} form the strongest candidate complex ({num(a16["complex_phi"])}), while the whole system has phi_s = {num(a16["phi_s"])}. At slow rate 0.25, all sixteen units form the strongest candidate complex, with phi_s = {num(b16["phi_s"])}. For comparison, sixteen-unit consensus gives {num(f16["phi_s"])} when every unit is fast and {num(s16["phi_s"])} when every unit has rate 0.25.',
        "",
        "At sixteen-unit consensus, both half-and-half layouts also lose unity under the 2026 version when the slow rate is 0.10. In those two cases the strongest candidate is a single fast unit. At six-unit consensus, both half-and-half layouts retain all six units even at slow rate 0.10.",
        "",
        "## Dissent breaks integration at lower speed differences",
        "",
        f'Under the 2026 version, {unified(select(6, "2026", 0))} of {len(select(6, "2026", 0))} mixed deliberative conditions at six units and {unified(select(16, "2026", 0))} of {len(select(16, "2026", 0))} at sixteen units include everyone at consensus. With one dissenting unit, the counts fall to {unified(select(6, "2026", 1))} of {len(select(6, "2026", 1))} and {unified(select(16, "2026", 1))} of {len(select(16, "2026", 1))}. The only mixed condition that preserves unity during dissent has two fast units and slow rate 0.75, and it preserves unity for both dissent locations. Its six-unit values are {num(p6["phi_s"])} for fast-unit dissent and {num(q6["phi_s"])} for slow-unit dissent. Its sixteen-unit values are {num(p16["phi_s"])} and {num(q16["phi_s"])}, respectively.',
        "",
        f'The two six-unit dissent values at slow rate 0.75 exceed the fast baseline value of {num(f6["phi_s"])}. The 2023 version gives {num(get(6, two, "opposed_pair", .75, "fast_unit_dissent", "2023")["phi_s"])} and {num(get(6, two, "opposed_pair", .75, "slow_unit_dissent", "2023")["phi_s"])} for those same cases, below its fast baseline of {num(get(6, "uniform_fast_mobius", "uniform", 1, "fast_unit_dissent", "2023")["phi_s"])}. The increase therefore occurs only under the 2026 measure. This study did not compute causal-structure measures.',
        "",
        "Uniform slow networks also lose whole-system integration under dissent, at both sizes and under both versions. Fragmentation during dissent is consequently not unique to unequal speeds. When a mixed network fragments, the strongest fragment is sometimes a slow unit. At six units under the 2026 version, with two fast units, slow rate 0.10, and dissent by unit 0, slow unit 5 is the strongest complex.",
        "",
        "## Dependence on the IIT version",
        "",
        f'The 2023 and 2026 versions agree on whether whole-system phi_s is positive in {len(rows) // 2 - sum(x["whole_system_positive_zero_disagreement"] for x in h["formalism_disagreements"])} of {len(rows) // 2} paired evaluations, but they often select different complexes. Under the 2023 version, the mixed deliberative networks include everyone in {unified(select(6, "2023", 0)) + unified(select(6, "2023", 1))} of {len(select(6, "2023", 0)) + len(select(6, "2023", 1))} evaluations at six units and {unified(select(16, "2023", 0)) + unified(select(16, "2023", 1))} of {len(select(16, "2023", 0)) + len(select(16, "2023", 1))} at sixteen units. All three unified six-unit cases under 2023 have two fast units and slow rate 0.75.',
        "",
        f'Most fragmented 2023 cases have a slow unit as their strongest complex. For example, six-unit consensus with two fast units and slow rate 0.10 selects units {a6_23["complex_units"]} under 2023 and units {a6["complex_units"]} under 2026. A slow unit retains its previous state often, which may explain why individual slow units compete successfully under 2023; the study does not isolate that mechanism. Units outside the strongest complex can still belong to smaller complexes, and the JSON records all coexisting complexes found within each search.',
        "",
    ]
    coercive = [r for r in rows if r["regime"] == "fast_coercive_algo_slow_humans"]
    cz = sum(r["phi_s"] == 0 for r in coercive)
    cs = sum(r["complex_size"] == 1 for r in coercive)
    fence = chr(96) * 3
    lines += [
        "## Coercive control",
        "",
        f'The one-way controller gives whole-system phi_s = 0 in {cz} of {len(coercive)} evaluations across both sizes, all three states, and both versions. In {cs} of {len(coercive)} evaluations the strongest complex is a single unit.',
        "",
        "## Limits and verification",
        "",
        "These results concern a single transition of a binary parity network with one noise level. In the deliberative networks, the units designated as algorithms and humans differ only in their update rates. The model therefore tests unequal update rates and provides no direct evidence about actual people or software. Because several fragments can have similar or equal values, the distinction between a unified system and a fragmented one is more informative than the identity of an individual singleton.",
        "",
        f'Every local transition distribution was constructed with exact fractions. The script checked {h["local_distributions_checked"]} local distributions and {h["joint_transitions_checked"]} joint transitions covering all six-unit states. The largest floating-point normalization errors were {h["max_local_normalization_error"]:.2e} for local distributions and {h["max_joint_normalization_error"]:.2e} for joint distributions. Of {h["n_evaluations"]} evaluations, {len(h["unresolved"])} had an unresolved whole-system or complex calculation.',
        "",
        "Run from the repository root:",
        "",
        fence + "bash",
        f'OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/{res["study"]}/run.py',
        f'/tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies {res["study"]}',
        fence,
        "",
        "The default run writes results/summary.json and an identical results.json, together with this report in summary.md and README.md. CI invokes study.py with a separate output path and leaves the stored results unchanged.",
        "",
    ]
    return "\n".join(lines)
