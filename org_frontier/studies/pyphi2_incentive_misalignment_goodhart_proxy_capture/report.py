"""Render the study report from computed results."""

from __future__ import annotations

from typing import Any

LABELS = {
    "direct_mobius_peer_accountability": "Direct peer accountability",
    "single_kpi_bottleneck_parity": "Single parity KPI",
    "single_kpi_bottleneck_majority_goodhart": "Single majority KPI",
    "gamed_kpi_constant_saturation": "Saturated KPI",
    "dual_kpi_balanced_scorecard": "Dual KPI scorecard",
    "hybrid_kpi_plus_peer_backchannel": "Hybrid KPI and peers",
    "control_gamed_kpi_plus_peer_backchannel": "Control: saturated hybrid",
}
STATE_LABELS = {
    "consensus": "consensus (d = 0)",
    "worker_dissent": "worker (d = 1)",
    "kpi_dissent": "KPI (d = 1)",
    "paired_worker_dissent": "two workers (d = 2)",
    "paired_worker_kpi_dissent": "KPI and worker (d = 2)",
}


def fmt(v: Any, digits: int = 4) -> str:
    if v is None:
        return "null"
    return f"{float(v):.{digits}f}"


def render(res: dict[str, Any]) -> str:
    rows = res["rows"]
    idx = {(r["n"], r["formalism"], r["regime"], r["state_label"]): r for r in rows}
    direct, parity, majority, gamed, dual, hybrid = res["regimes"]
    control = res["control_regimes"][0]

    def get(n: int, reg: str, state: str = "consensus", f: str = "IIT_4_0_2026"):
        return idx[(n, f, reg, state)]

    lines: list[str] = []
    add = lines.append
    add("# PyPhi 2.0 Study: Incentive Misalignment and Goodhart Proxy Capture")
    add("")
    add("Suppose a manager asks each worker to report to a dashboard, and the workers then learn only what the dashboard broadcasts. A dashboard reduces the number of conversations people need to follow. It also puts every exchange through one number. This study asks what happens to the causal integration of such an organization when workers remain accountable directly to one another, when they communicate only through performance indicators, and when those indicators stop responding to their work.")
    add("")
    add("Goodhart's law describes a measure that loses its usefulness once people are rewarded for improving it. Here the dashboard is a key performance indicator (KPI), a binary unit that summarizes the workers. The experiment represents the end state of gaming by making the KPI independent of the workers. It does not simulate workers learning to game the measure.")
    add("")
    add("## How the organizations are modeled")
    add("")
    add("Each organization has n binary units, with n = 6, 12, or 16. Keeping the total size fixed means that a KPI replaces one peer in the comparison with direct accountability. Units are numbered from zero. The single KPI is unit 0, and the dual KPIs are units 0 and 1. All remaining units in those regimes are workers.")
    add("")
    add("Most units compute parity, which is 1 when an odd number of their inputs are 1. Flipping any one input changes a parity output. Each unit flips its intended output with probability epsilon = 0.05. In a Möbius ring, each unit reads itself, the next unit around the ring, and the unit halfway around.")
    add("")
    add("1. `direct_mobius_peer_accountability`: all n units form a Möbius parity ring.")
    add("2. `single_kpi_bottleneck_parity`: the KPI computes the parity of every worker and broadcasts its value to every worker. Each worker computes the parity of itself and the KPI. Workers have no direct links to one another.")
    add("3. `single_kpi_bottleneck_majority_goodhart`: the connections and worker rules are the same as for the single parity KPI, and the KPI reports the strict majority of the workers. The number of workers is odd at every tested size. This comparison isolates the effect of changing the KPI rule.")
    add("4. `gamed_kpi_constant_saturation`: the KPI outputs 1 with probability 1 - epsilon, regardless of any input. Every worker copies the KPI, subject to the same noise.")
    add("5. `dual_kpi_balanced_scorecard`: two KPIs each read half of the workers and read each other. Each KPI computes parity, and each worker reads itself and its own KPI. There are no links between workers.")
    add("6. `hybrid_kpi_plus_peer_backchannel`: the single parity KPI remains, and the workers also form a Möbius ring among themselves. Each worker adds the KPI to the parity of its ring inputs.")
    add("")
    add("The responsive KPIs read workers and, in the dual case, each other. The workers retain their own previous state as an input. A supplementary check below also gives the KPIs memory of their own previous state.")
    add("")
    add("An additional control, `control_gamed_kpi_plus_peer_backchannel`, saturates the KPI in the hybrid organization and leaves every worker's rule unchanged. The main hybrid contains a functioning KPI, so this control is needed to test whether peer deliberation protects workers after the KPI has been captured.")
    add("")
    add("## States and measurements")
    add("")
    add("Consensus (d = 0) sets every unit to 1. Dissent sets d units to 0. The two d = 1 states flip worker 2 or KPI 0. The two d = 2 states flip two workers, one from each dual KPI group, or flip KPI 0 together with worker 2. Every regime uses the same five states, including direct peer accountability, where unit 0 is an ordinary peer. These selected states cover only part of the possible states.")
    add("")
    add(f"The calculations use PyPhi `{res['pyphi_version']}`, commit `{res['pyphi_commit']}`. At n = 6, PyPhi searches partitions with `EXACT` under `IIT_4_0_2026` and `IIT_4_0_2023`. At n = 12 and 16, it uses `UPPER_BOUND` under `IIT_4_0_2026`. The installed version has no `IIT_4_0_2022` preset, so the requested 2022 comparison could not be run. Its available presets are IIT 3.0 and the 2023 and 2026 versions of IIT 4.0. The run uses one process and single threaded numerical libraries.")
    add("")
    add("Integrated Information Theory (IIT) measures how much a system depends on its parts acting together. The value phi_s is the integrated information of the whole organization. A value of zero means the whole organization can be separated without losing the measured causal information. The partition score is the normalized value PyPhi uses to choose a partition, before applying the 2026 intrinsic information requirement. A null partition score means PyPhi returned no partition.")
    add("")
    add("Parts of an organization can remain integrated even when the whole is separable. PyPhi calls an integrated set of units a complex. Each row records the complex with the highest phi_s, its size, and its units. At n = 6, the search covers all subsets. At n = 12 and 16, it covers all subsets for the saturated KPI. For the other large systems, it compares a fixed set of candidates: the whole system, all workers, individual units, and selected groups built around KPIs or ring neighborhoods. The JSON file lists these candidates. A complex with a higher value could exist outside that set. An empty complex means that no complex was found.")
    add("")
    add("## Results")
    add("")
    h = res["headlines"]
    add(f"There are {h['n_primary_evaluations']} evaluations of the six main regimes and {h['n_control_evaluations']} of the saturated hybrid control. PyPhi completed {h['computed']} of {h['n_evaluations']} whole system evaluations.")
    add("")

    groups = [(6, "IIT_4_0_2026"), (6, "IIT_4_0_2023"), (12, "IIT_4_0_2026"), (16, "IIT_4_0_2026")]
    for n, f in groups:
        solver = "EXACT" if n == 6 else "UPPER_BOUND"
        add(f"### n = {n}, {f}, {solver}")
        add("")
        add("| Regime | State | phi_s | partition_score | complex_size | complex_units | complex phi |")
        add("|---|---|---:|---:|---:|---|---:|")
        for r in rows:
            if r["n"] == n and r["formalism"] == f:
                if r["status"] != "computed":
                    ph = sc = "unresolved"
                else:
                    ph, sc = fmt(r["phi_s"]), fmt(r["partition_score"], 5)
                units = "unresolved" if r["complex_units"] is None else str(r["complex_units"])
                size = "unresolved" if r["complex_size"] is None else str(r["complex_size"])
                cp = "unresolved" if r["complex_phi"] is None else fmt(r["complex_phi"])
                add(f"| {LABELS[r['regime']]} | {STATE_LABELS[r['state_label']]} | {ph} | {sc} | {size} | {units} | {cp} |")
        add("")

    d6, p6, u6, h6 = [get(6, x) for x in (direct, parity, dual, hybrid)]
    d23, p23, u23, h23 = [get(6, x, f="IIT_4_0_2023") for x in (direct, parity, dual, hybrid)]
    add("## What routing information through a KPI changes")
    add("")
    add(f"At consensus with n = 6 under IIT 4.0 2026, direct accountability, the single parity KPI, the dual scorecard, and the hybrid all have phi_s = {fmt(d6['phi_s'])}." )
    same = all(
        abs(get(6, reg, st)["phi_s"] - d6["phi_s"]) < 1e-8
        for reg in (direct, parity, dual, hybrid) for st in res["states"]
    )
    if same:
        add("")
        add(f"The same equality holds in all five states. This shared value is the noise limit of the 2026 measure, -n log2(1 - epsilon). The partition scores distinguish the four organizations: {fmt(d6['partition_score'],5)} for direct accountability, {fmt(p6['partition_score'],5)} for one parity KPI, {fmt(u6['partition_score'],5)} for two KPIs, and {fmt(h6['partition_score'],5)} for the hybrid, each at consensus.")
    add("")
    add(f"The 2023 measure also separates these organizations by phi_s. At n = 6 consensus, direct accountability gives {fmt(d23['phi_s'])}, the single parity KPI gives {fmt(p23['phi_s'])}, the dual scorecard gives {fmt(u23['phi_s'])}, and the hybrid gives {fmt(h23['phi_s'])}.")
    add("")
    add(f"For the dual scorecard, the two formalisms identify different units as its largest complex. At consensus under 2026, that complex contains units {u6['complex_units']}. Under 2023, it contains units {u23['complex_units']}, with complex phi = {fmt(u23['complex_phi'])}. In the 2023 result, the two indicators form the strongest integrated group and exclude all four workers.")
    add("")
    add("| n | Direct phi_s | Single parity KPI phi_s | Dual KPI phi_s | Hybrid phi_s |")
    add("|---:|---:|---:|---:|---:|")
    for n in (6, 12, 16):
        vals = []
        for reg in (direct, parity, dual, hybrid):
            r = get(n, reg)
            vals.append("unresolved" if r["phi_s"] is None else fmt(r["phi_s"]))
        add(f"| {n} | " + " | ".join(vals) + " |")
    add("")
    add("The table above shows consensus under IIT 4.0 2026.")
    add("")
    d16, p16, h16 = get(16, direct), get(16, parity), get(16, hybrid)
    st16 = {s["regime"]: s for s in res["architecture_structure"] if s["n"] == 16}
    add(f"At n = 16 consensus, direct accountability gives phi_s = {fmt(d16['phi_s'])} and the single parity KPI gives {fmt(p16['phi_s'])}. The KPI retains {100*p16['phi_s']/d16['phi_s']:.1f}% of the direct value. The hybrid gives {fmt(h16['phi_s'])}. Its partition score is {fmt(h16['partition_score'],5)}, compared with {fmt(d16['partition_score'],5)} for direct accountability and {fmt(p16['partition_score'],5)} for the single parity KPI. The hybrid also uses more connections: {st16[hybrid]['directed_edges_excluding_self']} directed links between different units, compared with {st16[direct]['directed_edges_excluding_self']} for direct accountability and {st16[parity]['directed_edges_excluding_self']} for the single KPI.")
    add("")
    add(f"The dual scorecard is more sensitive to the current state at the larger sizes. With two dissenting workers in different groups, its phi_s is {fmt(get(12,dual,'paired_worker_dissent')['phi_s'])} at n = 12 and {fmt(get(16,dual,'paired_worker_dissent')['phi_s'])} at n = 16. At n = 16, both worker dissent and KPI dissent give phi_s = {fmt(get(16,dual,'worker_dissent')['phi_s'])}. Consensus and the mixed KPI and worker dissent remain unresolved at both larger sizes, because two specified states tie and resolving that tie requires a costly calculation of causal structures. The JSON retains the values before this tie resolution, separately from the final results.")
    add("")
    add("## What majority compression and saturation change")
    add("")
    comps = res["metric_compression"]
    add("Both the parity KPI and the majority KPI compress the workers into one bit. They differ in how often a change by one worker changes that bit. Across every possible assignment of worker states, flipping one worker changes the parity KPI in "
        + f"{100*comps[0]['parity']['single_worker_flips_changing_output_fraction']:.1f}% of cases. "
        + "The fraction of single worker flips that changes the majority KPI is "
        + ", ".join(f"{100*c['majority']['single_worker_flips_changing_output_fraction']:.1f}% at n = {c['n']}" for c in comps[:-1])
        + f", and {100*comps[-1]['majority']['single_worker_flips_changing_output_fraction']:.1f}% at n = {comps[-1]['n']}"
        + ". This calculation enumerates all worker assignments and gives each equal weight.")
    add("")
    maj = [r for r in rows if r["regime"] == majority]
    mp = get(6, majority, "paired_worker_dissent")
    add(f"The majority KPI gives zero whole system phi_s in {sum(r['phi_s']==0 for r in maj)} of its {len(maj)} evaluations. Smaller complexes can remain. At n = 6 under 2026, when two workers dissent, the largest complex contains units {mp['complex_units']}, with complex phi = {fmt(mp['complex_phi'])}.")
    add("")
    ga = [r for r in rows if r["regime"] == gamed]
    co = [r for r in rows if r["regime"] == control]
    add(f"Complete saturation gives zero whole system phi_s in {sum(r['phi_s']==0 for r in ga)} of {len(ga)} evaluations, and no complex is found in {sum(r['complex_size']==0 for r in ga)} of them. The saturated KPI ignores the workers, and each worker only copies the KPI, so no worker sends information back along a cycle.")
    add("")
    add(f"The saturated hybrid control gives zero whole system phi_s in {sum(r['phi_s']==0 for r in co)} of {len(co)} evaluations. No complex is found in {sum(r['complex_size']==0 for r in co)} of these evaluations, within the search scope described above. Horizontal peer links support integration while the KPI still responds to workers. In this model, that integration is lost when the KPI is captured and every worker continues to incorporate it through parity. Workers who stopped listening to the captured KPI would constitute a different organization, which this study does not test.")
    add("")
    add("## What if each KPI remembers its previous value?")
    add("")
    add("The supplementary check repeats the n = 6 whole system calculation after adding each responsive KPI's own previous state to its inputs. Worker rules stay the same. The table counts positive phi_s values across the five selected states, and the last column follows the order used in the tables above.")
    add("")
    add("| Regime | Formalism | KPI without memory: positive | KPI with memory: positive | phi_s with memory |")
    add("|---|---|---:|---:|---|")
    mem = res["kpi_memory_sensitivity_rows"]
    for reg in (parity, majority, dual, hybrid):
        for f in ("IIT_4_0_2026", "IIT_4_0_2023"):
            original = [r for r in rows if r["n"] == 6 and r["regime"] == reg and r["formalism"] == f]
            mr = [r for r in mem if r["regime"] == reg and r["formalism"] == f]
            add(f"| {LABELS[reg]} | {f} | {sum(r['phi_s']>1e-9 for r in original)}/{len(original)} | {sum(r['phi_s']>1e-9 for r in mr)}/{len(mr)} | "
                + ", ".join(fmt(r["phi_s"]) for r in mr) + " |")
    add("")
    changed = 0
    for r in mem:
        original = get(6, r["regime"], r["state_label"], r["formalism"])
        changed += int((original["phi_s"] > 1e-9) != (r["phi_s"] > 1e-9))
    add(f"Adding KPI memory changes whether whole system phi_s is positive in {changed} of {len(mem)} comparisons. The finding that dissent preserves integration therefore depends in part on treating the KPI as a current summary of the workers.")
    add("")
    add("## Limits of the comparison")
    add("")
    add("The model assigns one binary state to each person or indicator and evaluates one transition. It includes neither learning nor strategic choice, and it uses a single noise level. Complete saturation also changes worker behavior, because workers copy the indicator. The saturated hybrid control changes only the KPI. Conclusions about the larger organizations are limited to the five selected states, the upper bound partition search, and the restricted search for complexes.")
    add("")
    add(f"At n = 16 consensus, the responsive hybrid has phi_s = {fmt(h16['phi_s'])}, and saturating that same hybrid KPI gives phi_s = {fmt(get(16,control)['phi_s'])}.")
    add("")
    add("## Reproduction")
    add("")
    add("Run from the root of the repository:")
    add("")
    add("```bash")
    add("OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_incentive_misalignment_goodhart_proxy_capture/run.py")
    add("OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --studies pyphi2_incentive_misalignment_goodhart_proxy_capture")
    add("```")
    add("")
    return "\n".join(lines)
