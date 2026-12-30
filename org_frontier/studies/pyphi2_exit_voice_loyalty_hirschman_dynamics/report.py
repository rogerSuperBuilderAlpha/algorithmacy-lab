"""Generate the readable report for the Hirschman study."""

from __future__ import annotations

from typing import Any


def fmt(x: Any) -> str:
    if x is None:
        return "null"
    return f"{x:.4f}"


def label(r: dict[str, Any]) -> str:
    names = {
        "voice_reciprocal_mobius": "Full reciprocal voice",
        "loyalty_silent_majority": "Loyalty",
        "voice_suppressed_oneway": "Suppressed voice",
        "exit_isolated_singletons": "Isolated exit",
        "exit_counterpublic_enclave": "Counterpublic exit",
    }
    variants = {
        "parity": "",
        "conformist_majority": "majority",
        "one_way_obedience": "obedience",
        "upward_out_only": "upward only",
        "majority_overridden": "majority override",
        "singletons": "",
        "unbridged": "unbridged",
        "bridged": "bridged",
    }
    out = names[r["regime"]]
    if variants[r["variant"]]:
        out += ", " + variants[r["variant"]]
    if r["k_exit"]:
        out += f", k = {r['k_exit']}"
    return out


def cell(r: dict[str, Any]) -> list[str]:
    return [
        fmt(r["phi_s"]),
        fmt(r["partition_score"]),
        str(r["complex_size"]),
        str(r["complex_units"]),
    ]


def subgroup(r: dict[str, Any]) -> str:
    values = []
    for name in ("main", "enclave"):
        for g in r["subsystems"]:
            if g["group"] == name:
                values.append(f"{name} {fmt(g['phi_s'])} ({fmt(g['partition_score'])})")
    return "; ".join(values)


def render(res: dict[str, Any]) -> str:
    rows = res["rows"]

    def get(
        n: int,
        condition: str,
        state: str = "consensus",
        formalism: str = "IIT_4_0_2026",
    ) -> dict[str, Any]:
        return next(
            r
            for r in rows
            if r["n"] == n
            and r["condition"] == condition
            and r["state_label"] == state
            and r["formalism"] == formalism
        )

    def phi(n: int, condition: str, state: str = "consensus") -> str:
        return fmt(get(n, condition, state)["phi_s"])

    def local(
        n: int,
        condition: str,
        group: str = "main",
        state: str = "consensus",
        formalism: str = "IIT_4_0_2026",
    ) -> str:
        r = get(n, condition, state, formalism)
        return fmt(next(g["phi_s"] for g in r["subsystems"] if g["group"] == group))

    counts: dict[str, list[int]] = {}
    for r in rows:
        key = r["regime"]
        if key == "exit_counterpublic_enclave":
            key += "_" + r["variant"]
        c = counts.setdefault(key, [0, 0])
        c[1] += 1
        c[0] += int(r["phi_s"] is not None and r["phi_s"] > 1e-9)

    def count(key: str) -> str:
        a, b = counts[key]
        return f"{a}/{b}"

    a = [r for r in rows if r["n"] == 6 and r["formalism"] == "IIT_4_0_2026"]
    b = {
        (r["condition"], r["state_label"]): r
        for r in rows
        if r["n"] == 6 and r["formalism"] == "IIT_4_0_2023"
    }
    agree = sum(
        (r["phi_s"] > 1e-9) == (b[(r["condition"], r["state_label"])]["phi_s"] > 1e-9)
        for r in a
    )
    score_agree = sum(
        r["partition_score"] == b[(r["condition"], r["state_label"])]["partition_score"]
        for r in a
    )
    complex_differ = sum(
        r["complex_units"] != b[(r["condition"], r["state_label"])]["complex_units"]
        for r in a
    )

    v6 = get(6, "voice_reciprocal_mobius_parity")
    v16 = get(16, "voice_reciprocal_mobius_parity")
    v20 = get(20, "voice_reciprocal_mobius_parity")
    br16 = br20 = "exit_counterpublic_enclave_bridged_k4"
    br6 = "exit_counterpublic_enclave_bridged_k3"
    un6 = "exit_counterpublic_enclave_unbridged_k3"

    text = f"""# PyPhi 2.0 Study: Exit, Voice, and Loyalty

Suppose a member of an online community disagrees with a decision. The member can complain, stay quiet, or leave. Albert Hirschman called the first and last choices voice and exit, and he examined how loyalty keeps people inside an organization while they wait for it to improve (Hirschman, 1970). A complaint may change the organization only if other members listen and answer. This study compares these responses in binary networks of 6, 16, and 20 units.

## How the networks were built

Each unit stores 0 or 1. A unit updates from the units it reads, and its output flips independently with probability 0.05. A deliberative unit outputs the parity of its inputs, which is 1 when an odd number of inputs are 1. Changing any one input therefore changes the intended output. A conformist unit follows the majority of its inputs, so one changed input often has no effect.

In a deliberative ring, each unit reads itself, the next unit, and the unit halfway around the ring. The laboratory calls this arrangement a Möbius ring. Information travels around its cycles and returns, although a unit does not always receive information directly from every unit it reads. A ring of three units has no distinct opposite member, so each of its members reads all three members.

The full voice network uses this deliberative rule for every unit. Silent loyalty uses the same connections with majority voting. A second loyalty condition has one controller, and every other unit copies the controller.

Two further conditions restrict voice. In both, the last two units retain their own opinions and send messages upward, and neither receives a message from the hierarchy. Under upward only reporting, officials pass parity messages toward the controller, who receives reports from the two speakers and from one official. The controller can change in response to those reports, but no reply reaches the speakers. Under majority override, the controller takes a majority vote of three governing members and the two speakers. If the three governing members agree, the two speakers cannot change that vote.

When members exit, the last k units leave the main ring. The remaining members form a new deliberative ring. Individual leavers retain their own state and have no connection to anyone else. Members who leave together form a separate deliberative ring, which we call a counterpublic enclave: a group that maintains its own discussion apart from the main organization. The unbridged condition has no connection between the two rings. The bridged condition adds one reciprocal connection between unit 0 in the main ring and the first unit of the enclave, leaving every internal connection in place. These are fixed snapshots of alternative arrangements. The study does not simulate members choosing when to leave.

The individual exit counts are k = 1 and 2 at n = 6, and k = 1, 2, 4, and 8 at n = 16 and 20. Enclaves contain 3 units at n = 6, 4 or 8 units at n = 16, and 4 or 10 units at n = 20.

In consensus, every unit is 1 (d = 0). A dissenter has state 0. The single dissenter is either main unit 0 or the last unit, which is an exiting member in every exit condition (d = 1). Paired dissent sets both of those units to 0 (d = 2). The same four states are used for networks without exit, so each regime is compared at identical states.

## What was measured

Integrated information theory measures how much a system specifies its own causes and effects as a whole. The system value phi_s is zero when the system can be divided without losing that information. The partition score divides phi by a normalizing factor based on the connections a partition cuts, and PyPhi minimizes this score when choosing a partition. Tables show null when PyPhi returns no partition. This usually occurs when the system is already reducible.

A complex is a group of units that is integrated and is not excluded by an overlapping group with greater integration. The complex size and units reported here belong to the complex with the largest phi_s. Size zero means that no positive complex was found. Every coexisting complex is stored in the JSON results.

The six unit networks use EXACT partition search under IIT_4_0_2026 and IIT_4_0_2023. At this size PyPhi searches all candidate subsets for complexes. The 16 and 20 unit networks use UPPER_BOUND search under IIT_4_0_2026. Their complex searches consider a limited set of candidates: the whole system, the main and exiting groups, two selected single units, and, for loyalty and suppressed voice, every single unit and the three governing members. These larger complex results apply only to those candidates. The local values of each group are also recorded separately. Disconnected groups are evaluated as standalone networks, and bridged groups are evaluated as subsets of the full network.

The installed PyPhi, commit {res["pyphi_commit"][:9]}, provides presets for IIT 4.0 (2026), IIT 4.0 (2023), and IIT 3.0. It has no IIT_4_0_2022 preset. This study reports the two available IIT 4.0 versions and does not substitute another formalism under the 2022 name. The run completed {res["headlines"]["computed"]} of {res["headlines"]["n_evaluations"]} whole system evaluations.

## What happened in each regime

Full reciprocal voice integrates the whole network in every tested state. Under IIT_4_0_2026, its phi_s is {fmt(v6["phi_s"])} at n = 6, {fmt(v16["phi_s"])} at n = 16, and {fmt(v20["phi_s"])} at n = 20. The corresponding partition scores are {fmt(v6["partition_score"])}, {fmt(v16["partition_score"])}, and {fmt(v20["partition_score"])}. Adding one or two dissenters leaves these values unchanged in this model.

Loyalty gives zero whole system integration in all {counts["loyalty_silent_majority"][1]} evaluations, and suppressed voice does so in all {counts["voice_suppressed_oneway"][1]}. In these conditions the largest reported complex contains at most one unit. Under obedience, that single complex is the controller. Sending messages upward without receiving replies gives the same whole system result as obedient loyalty. Receiving a report is therefore insufficient for integration when no information returns to the speaker in the networks tested here.

Individual exit also makes the integration of all n units zero, because the leavers are disconnected. The remaining members continue to deliberate. At n = 6, the remaining ring has phi_s = {local(6, "exit_isolated_singletons_singletons_k1")} after one departure and {local(6, "exit_isolated_singletons_singletons_k2")} after two, compared with {fmt(v6["phi_s"])} before anyone left. Each isolated leaver has phi_s = {local(6, "exit_isolated_singletons_singletons_k1", "exited_singleton")}. There is an exception to the decline at n = 20. When one or two members leave, the remaining ring has phi_s = {local(20, "exit_isolated_singletons_singletons_k1")} or {local(20, "exit_isolated_singletons_singletons_k2")}, respectively, above the original {fmt(v20["phi_s"])}. After eight members leave, the remaining 12 have phi_s = {local(20, "exit_isolated_singletons_singletons_k8")}.

Collective exit can preserve deliberation among the people who leave. At n = 16, four collective leavers form an enclave with phi_s = {local(16, "exit_counterpublic_enclave_unbridged_k4", "enclave")}, while the remaining 12 retain {local(16, "exit_counterpublic_enclave_unbridged_k4")}. Eight leavers at that size form two equal rings, each with phi_s = {local(16, "exit_counterpublic_enclave_unbridged_k8")}. At n = 20, an enclave of ten has phi_s = {local(20, "exit_counterpublic_enclave_unbridged_k10", "enclave")}. Each of these enclaves integrates its members in every tested state.

A reciprocal bridge reconnects the two groups. With four members in the enclave, the whole system phi_s rises from zero to {phi(16, br16)} at n = 16 and to {phi(20, br20)} at n = 20. These values are {100 * get(16, br16)["phi_s"] / v16["phi_s"]:.1f} percent and {100 * get(20, br20)["phi_s"] / v20["phi_s"]:.1f} percent of full reciprocal voice at the same sizes. The bridge restores some integration across the whole population, but gives less integration than the full ring.

Positive whole system integration does not mean that the whole system is selected as a complex. In every bridged case at n = 16 and 20, PyPhi selects the separate main group and enclave from the restricted candidate set, because each of those groups has a higher phi_s than the combined system. For example, at n = 16 with four enclave members, the separate groups have {local(16, br16)} and {local(16, br16, "enclave")}, compared with {phi(16, br16)} for all units.

The six unit enclaves depend on where dissent occurs. Each unbridged triad has phi_s = {local(6, un6)} when its own members agree, and zero when one of its own members dissents. If both groups contain a dissenter, PyPhi finds no complex. Adding the bridge gives whole system phi_s = {phi(6, br6)} at consensus and when the main member dissents. The value falls to zero when the enclave member dissents, alone or together with the main member. At consensus, the bridged six unit network forms one complex of all six units under IIT_4_0_2026, but its phi_s is still below the {fmt(v6["phi_s"])} of full reciprocal voice.

## Do the two formalisms agree?

At n = 6, IIT_4_0_2026 and IIT_4_0_2023 agree on whether whole system phi_s is positive in {agree} of {len(a)} comparisons. Their partition scores agree in {score_agree} of {len(a)}. The magnitudes of phi_s can differ because the 2026 formalism adds an intrinsic information limit. For full voice, IIT_4_0_2023 gives {fmt(get(6, "voice_reciprocal_mobius_parity", formalism="IIT_4_0_2023")["phi_s"])}, compared with {fmt(v6["phi_s"])} under IIT_4_0_2026. Under IIT_4_0_2023, individual exit raises the phi_s of the remaining ring, to {local(6, "exit_isolated_singletons_singletons_k1", formalism="IIT_4_0_2023")} after one departure and {local(6, "exit_isolated_singletons_singletons_k2", formalism="IIT_4_0_2023")} after two.

The units of the selected complex differ between formalisms in {complex_differ} of {len(a)} comparisons. Two of these differences arise in the bridged six unit network, at consensus and with main dissent: IIT_4_0_2023 selects pairs, while IIT_4_0_2026 selects a larger group. Some other differences occur among equally valued single units.

Across all sizes, states, and formalisms, positive whole system integration occurred in {count("voice_reciprocal_mobius")} evaluations of full reciprocal voice and {count("exit_counterpublic_enclave_bridged")} evaluations of bridged enclaves. Loyalty, suppressed voice, and every unbridged form of exit each gave zero in every evaluation. For unbridged exit, this follows from removing all connections between groups, so the local values of the surviving groups are needed to distinguish individual exit from collective exit. These calculations describe the chosen binary rules and four states. They leave open how human members decide to speak, remain loyal, or leave.

## Results
"""
    lines = [text]
    state_names = {
        "consensus": "d = 0, consensus",
        "main_dissenter": "d = 1, main dissenter",
        "exiting_dissenter": "d = 1, last unit dissents",
        "paired_cross_dissent": "d = 2, paired dissent",
    }
    for n in (6, 16, 20):
        for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
            selected = [r for r in rows if r["n"] == n and r["formalism"] == formalism]
            if not selected:
                continue
            lines.append(f"\n### n = {n}, {formalism}\n\n")
            lines.append(
                "| Condition | State | phi_s | partition_score | complex_size | complex_units | Group phi_s (partition_score) |\n"
                "|---|---|---:|---:|---:|---|---|\n"
            )
            conditions = list(dict.fromkeys(r["condition"] for r in selected))
            for condition in conditions:
                group = [r for r in selected if r["condition"] == condition]
                signatures = [cell(r) + [subgroup(r)] for r in group]
                if all(x == signatures[0] for x in signatures):
                    display = [("all four states", signatures[0])]
                else:
                    display = [
                        (state_names[r["state_label"]], sig)
                        for r, sig in zip(group, signatures, strict=True)
                    ]
                for state, values in display:
                    lines.append(
                        "| " + " | ".join([label(group[0]), state] + values) + " |\n"
                    )
    lines.append("""
## Reproduction

Run from the repository root:

~~~bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_exit_voice_loyalty_hirschman_dynamics/run.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_exit_voice_loyalty_hirschman_dynamics
~~~

The campaign runner discovers study.py, and run.py executes that same script. The results are saved as results.json and results/summary.json, and this report is saved as summary.md and README.md.

## Reference

Hirschman, A. O. (1970). *Exit, voice, and loyalty: Responses to decline in firms, organizations, and states*. Harvard University Press.
""")
    return "".join(lines)
