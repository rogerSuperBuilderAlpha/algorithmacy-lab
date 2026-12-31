# PyPhi 2.0 (PR #187) interfaces, caching, and mip_search audit

Round 31 of the PyPhi 2.0 campaign, run on wmayner/pyphi PR #187 at 404a74b81 (2.0.0rc5.dev1374).

## Hypotheses

Written before the runs.

1. The disk cache keeps results apart when the substrate, subset, or background state differs.
2. The pyphi-mcp server returns the same numbers as the Python API.
3. A mip_search option set with pyphi.config.override applies to every call made inside it.
4. mip_search="UPPER_BOUND" gives the same phi_s as the exact search on systems of 13 to 15 units.
5. Macro analysis accepts units with more than two states.

## How to run

    python study.py               # writes results/summary.json, about 10 s
    python upper_bound_parity.py  # writes the parity rows, about 5 s

The MCP part needs the optional pyphi[mcp] dependencies and is skipped without them. Upstream main at 00b5adaf4 no longer includes the MCP server; PyPhi now ships an agent skill in pyphi/.agents/skills/pyphi. On that commit, this study records that the server check was skipped and computes direct_phi_s through the Python API under both formalisms. The campaign runner compares those values and the other audit results with the archived run, excluding only the fields that the removed server produced. The archived results/summary.json retains the original MCP results.

## Results

1. Held. Seven cases on one 5-unit Ising ring (the whole system, three subsets, three background states) gave the same phi_s and the same number of distinctions with the disk cache off, on a cold cache, and on a warm cache. Fourteen cache files, no warnings.
2. Held. Over stdio, analyze on a 3-unit Ising ring gave phi_s 0.05346610845319044 and big Phi 0.37217400211521706 under both IIT_4_0_2026 and IIT_4_0_2023, equal to the direct API. A repeated call was reused, a change of formalism was not, and a state of the wrong length came back as a tool error. The server lists 22 tools.
3. Did not hold. Inside pyphi.config.override(mip_search="UPPER_BOUND"), System.sia(formalism=...) and pyphi.analyze(..., formalism=...) apply the whole preset, which sets mip_search back to EXACT. Nothing warns. At 13 units the result records EXACT. At 22 units the call raises the exact-search error, which tells the user to set mip_search='UPPER_BOUND', the option they had already set. Writing the option after the preset, pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"), works. Logged as PW-18 in the campaign ISSUES.md.
4. Held in 17 of 18 cases. In the other (n=13, seed 1, all units on), the faster search returned phi_s 0.008119998114415694 over a 2-part partition, while the exact search returned 0.01615295725941331 over a 4-part partition with a lower normalized phi (1.9229711e-4 against 1.9333329e-4). So the faster search missed the minimum partition, as its documentation warns, and its phi_s came out lower than the exact one, not higher. The name UPPER_BOUND refers to normalized phi, not to phi_s.
5. Did not hold, by design. macro.complexes raises "each history entry must be a binary universe state" for a (3,2,2) substrate. The error is clear. The macro how-to does not say that macro analysis is binary only.

## Correction to earlier rounds

PyPhi searches systems of 12 units or fewer exactly whatever mip_search says (MAX_EXACT_UNITS = 12, the same in PR #185 and PR #187). Every earlier UPPER_BOUND against EXACT comparison in this campaign at 12 units or fewer therefore compared the exact search with itself. That covers the 210 checks at n=4..10 (exp_231), the Round 28 sia_upper benchmarks at n=6..8, and the PR #185 side of PW-10 and PW-12. Those runs still show that the exact search is right. They say nothing about the faster search. The checks in result 4 above are the first real ones.
