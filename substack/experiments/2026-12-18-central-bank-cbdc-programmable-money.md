# Programmable money leaves the commercial bank out, but rarely pulls everyone into one system

**Study:** [`org_frontier/studies/central_bank_cbdc_programmable_money_n4/`](../../org_frontier/studies/central_bank_cbdc_programmable_money_n4/)

A retail central bank digital currency (CBDC) can carry programmable payment rules, and it can let households deal with the central bank directly instead of through a commercial bank. We asked what that does to the structure of the monetary system: does the commercial bank drop out, and if it does, what is left at the core?

## Setup

We modeled four parts as binary nodes: the Household `H`, the Commercial Bank `B`, a Programmable Payment Ledger `L`, and the Central Bank `C`. Two dials control the design:

- `d`, direct central-bank programmability: as it rises, the household reads the ledger and the central bank instead of its bank.
- `c`, commercial-bank coupling: as it rises, the bank reads the household and the ledger and feeds into the ledger and the central bank.

We swept both dials over 0, 0.25, 0.5, 0.75 and 1 for three update rules (AND, XOR, MAJ), and computed exact Integrated Information Theory 4.0 with PyPhi 4.0 for every state and every subsystem. The core of a state is the subsystem with the highest integration.

## What we found

**The bank drops out when it is not coupled, at any level of programmability.** When the bank does not read the household or the ledger (`c = 0`), the bank is never in the core, even in the fully two-tier system. All 108 positive states in those cells have their core outside the bank.

**What replaces the bank depends on the rule.** At full direct programmability with no bank coupling, the bank is out in every rule, but the remaining core differs:
- MAJ: the ledger-central-bank pair `{L, C}` wins 8 states and the household-ledger pair `{H, L}` wins 4.
- XOR: the household, ledger and central bank `{H, L, C}` win all 8 positive states.
- AND: the 2 positive states are ties.

**Bank coupling brings the bank back, but usually not into one system with everyone.** With full bank coupling, mean bank inclusion is 55% (XOR), 30% (MAJ) and 5% (AND), compared with 0% without coupling. But the bank mostly joins smaller groups: in the two-tier XOR system the bank, ledger and central bank `{B, L, C}` win 8 of 16 states, and in MAJ the household-bank pair `{H, B}` wins 6 of 16.

**The full four-part system integrates only in one rule.** Across the 75 main cells there are 34 states where the whole `{H, B, L, C}` system is the unique core: 33 under XOR, 1 under AND, none under MAJ. Under XOR this happens when direct programmability and bank coupling are both strong, for example 8 of 16 states at `d = 1, c = 1`.

**Rules and noise behave as expected.** Mean four-node integration orders XOR (0.056718 bits) > AND (0.034694) > MAJ (0). Added noise never raised four-node integration in any of the 15 noise sequences checked.

Of six pre-registered hypotheses, three held (rule ordering, noise monotonicity, and the PyPhi audit) and three did not (the collapse into `{L, C}`, a threshold in `d`, and four-part integration from bank coupling).

## PyPhi issues found while running

Following our standing rule, we logged 10 PyPhi 4.0 issues with source locations and reproducers. The main ones: negative `sia.phi` on 19.81% of calls, which changed under node relabeling on 29 of 30 negative states; a TPM conversion round-trip that added 227 false edges across 73 of 75 networks; tied purview states dropped because of exact float comparison (39,635 of 540,000 specifications); and large slowdowns from `cm=None` (20.08x) and from a 1e-6 ghost edge (37.01x).

## Limits

Four binary nodes, linear mixtures between two-tier and direct designs, three update rules, and one main noise level plus a noise sweep. The results describe this model, not real CBDC systems.
