# Opaque delivery dispatch cuts the kitchen out early — and letting kitchen, rider and customer coordinate directly only reunites all four under one rule

*Algorithmacy lab, experiment notes — December 18, 2026*

A food-delivery order passes through four parties: the customer, the restaurant kitchen, the delivery worker, and the platform's dispatch algorithm. We asked a structural question: when dispatch becomes opaque and batches orders on its own logic, does the delivery stay one coordinated system, or does the platform lock the worker or the customer into a pair with the algorithm and cut the kitchen out? And does direct coordination between kitchen, worker and customer put everyone back together?

We modeled four binary nodes — Customer (`C`), Merchant/Kitchen (`M`), Delivery Worker (`W`) and Dispatch Algorithm (`D`). We swept dispatch opacity/batching (`b`) against direct merchant–worker–customer coordination (`h`), each from `0` to `1` in steps of `0.25`, under three coordination rules: `AND` (strict joint readiness), `MAJ` (quorum) and `XOR` (parity). A separate sweep raised channel noise `eps` from `0.01` to `0.50`. That is 75 main-grid cells plus 45 noise cells, 16,752 exact IIT 4.0 `sia` evaluations in total, with all three controls passing.

## What we found

- **Full opacity does cut the kitchen out, but it rarely leaves a clean platform pair.** At `b = 1, h = 0`, the kitchen is in the winning complex on **0.0%** of states under all three rules. But the platform pairs `{W, D}` and `{C, D}` uniquely win only under `MAJ` (66.67% of positive states). Under `AND` the two positive states tie `{C, D}` with `{W, D}`, and under `XOR` the customer–worker–dispatch triad `{C, W, D}` wins all 8 positive states (H1 refuted).
- **Kitchen, worker and customer stop showing up together early.** With no direct human coordination, the share of positive states whose winning complex contains all of `C`, `M` and `W` halves by `b = 0.25` in every rule and never recovers. Under `MAJ` that share was already zero with transparent dispatch, so its early "halving" is vacuous, though kitchen inclusion there still drops from 50% to 0% at `b = 0.25` (H2 supported).
- **Direct human coordination reunites all four only under the parity rule.** At full opacity, moving `h` from `0` to `1` raises the share of states where all four nodes win together from 0% to **50%** under `XOR`, but it stays at **0%** under `AND` and `MAJ`. There the humans split into pairs such as `{C, M}`, `{C, W}` and `{M, W}`, and under `MAJ` dispatch drops out of the winning complex entirely. The kitchen does come back (inclusion 0% to 37.5%–50%), just not inside one four-party whole (H3 refuted).
- **Parity coordination integrates the four parties best.** In the middle of the grid, mean four-node integration is `0.224966` bits for `XOR`, `0.096756` for `AND`, and `0.021388` for `MAJ`. `MAJ` never makes all four nodes the unique winner anywhere on the grid (H4 supported).
- **Noise weakens integration where integration exists.** At `b = h = 0.5`, four-node integration falls steadily to zero at `eps = 0.50` under `AND` and `XOR`; `MAJ` is already zero at every noise level, so the strict prediction fails (H5 refuted).

## PyPhi notes

Running these experiments surfaced eight reproducible issues in pinned PyPhi 4.0, logged with file and line references in `results/pyphi_audit.json`. The most consequential: leaving out the connectivity matrix makes PyPhi assume every node is connected (`pyphi/network.py:94-106`), which ran about **21x** slower when dispatch ignored the kitchen and returned nonzero `Phi` (up to `1.025` bits) for a system whose kitchen is disconnected. A ghost direct-coordination weight of `1e-6` at full opacity added six connections and slowed the calculation **27.9x–71.8x** (`pyphi/tpm.py:446-476`). `maximal_complex()` changed its winner under node relabeling on 21 of 114 positive probed states. Negative `sia.phi` appeared on **17.72%** of calls.

## A caution

This is a minimal four-node binary model, not data from a real delivery platform. Three of five substantive predictions were refuted, which is what pre-registration is for: opaque dispatch does exclude the kitchen, but it does not usually lock a clean platform pair, and direct human coordination reunites all four parties only when coordination is parity-like.

*Method details, code and every number:* [`org_frontier/studies/gig_dispatch_rider_restaurant_n4/`](../../org_frontier/studies/gig_dispatch_rider_restaurant_n4/).  
The calculation uses exact IIT 4.0 PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`); one unused helper library (`graphillion`) is replaced by a stub, disclosed in the study.
