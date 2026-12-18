# Halfway Decentralization Is Worse Than a Pure Hub: Exact IIT 4.0 on Star-to-Ring Coordination

*Every number below comes directly from [`org_frontier/studies/hub_star_vs_ring_homotopy_n4/`](../../org_frontier/studies/hub_star_vs_ring_homotopy_n4/) (105 evaluations, 21,648 exact PyPhi 4.0 `sia()` calls, `n = 4` nodes `(H1, H2, A, O)`).*

When an organization tries to decentralize an AI-mediated workflow, it rarely flips a switch overnight. Instead, it usually lands in a hybrid: keep the central algorithmic hub `A` connected to everyone, and bolt on peer-to-peer links between the humans (`H1, H2`) and the outcome node (`O`).

We tested that exact transition using Integrated Information Theory (IIT 4.0) via PyPhi on a 4-node system `(H1, H2, A, O)`, smoothly interpolating (`alpha` from `0.0` to `1.0`) between:
- **Centralized star hub (`alpha = 0.0`):** `A` connects bidirectionally to `H1`, `H2`, and `O`, with zero peer edges.
- **Decentralized bidirectional ring (`alpha = 1.0`):** `H1 <-> A <-> O <-> H2 <-> H1`, where every node has degree 2.

## What happened

1. **The pure ring beats the pure star by 2.67x — but the 50/50 hybrid crashes below both.**  
   At full coupling (`c = 1.0`) and `eps = 0.05` noise, pooled across `{AND, XOR, MAJ}`, mean whole-system integration `Phi_4` is `0.057103` bits on the star and `0.152700` bits on the ring (`+0.095598` bits). At the 50/50 hybrid (`alpha = 0.50`), `Phi_4` drops to **`0.034530` bits**—lower than either endpoint—and full 4-node complex wins collapse from `10.42%` (star) and `18.75%` (ring) down to **`2.08%`**. Blending conflicting hub-based and peer-based rules pulls next-state probabilities toward `0.5`, eroding whole-system causal integration.

2. **Hybrid topologies double hub dominance instead of reducing it.**  
   On the pure star, algorithmic hub `A` appears in `50.00%` of winning complexes vs `23.61%` for each human (`+26.39 pp` hub skew). On the pure ring, symmetry eliminates hub skew completely (`0.00 pp`) and raises human inclusion to `39.58%`. In the 50/50 hybrid, however, hub `A` inclusion jumps to **`89.58%`** while human inclusion stays at `33.85%`—a **`+55.73 pp`** hub skew (reaching `+75.00 pp` under `MAJ`). Partial peer links give the hub *more* structural leverage over sub-complexes until the hub's central shortcut is actually removed.

3. **Majority voting fails completely on a star, but thrives on a ring.**  
   Under unbiased majority (`MAJ`), the 4-node star has exact `Phi_4 = 0.000000` at every noise level from `eps = 0.00` to `0.50`. Switching to the ring raises `MAJ` whole-system `Phi_4` to `0.160897` bits (`0.184461` at `eps = 0.00`) and lifts human inclusion from `25.00%` to `62.50%`.

4. **Rule ordering defied our prediction (`AND > XOR > MAJ`).**  
   We pre-registered `XOR > AND > MAJ`, but exact IIT 4.0 gave **`AND` (`0.133225`) > `XOR` (`0.064404`) > `MAJ` (`0.048763`)** across the homotopy. All 6 star/ring noise corners declined monotonically to `0.000000` at `eps = 0.50`.

## PyPhi 4.0 upstream audit

While running the 21,648 exact `sia()` calls (with `0/77` PyPhi files modified), we reproduced **8/8** upstream PyPhi 4.0 (`b78d0e342`) defects—including `2,147` negative raw `sia.phi` values (min `-4.307221` bits), `177/1,584` raw relabeling asymmetries from early-stop short-circuiting (`0/1,584` once clamped), `728` `eps = 0.0` `StateUnreachableError`s (all `728` doubling their message on pickle round-trip), and a live bypass where `VALIDATE_SUBSYSTEM_STATES = False` still raises `528` `StateUnreachableError`s inside `_backward_tpm` (`pyphi/tpm.py:699`).

**Reproduce:** `python -m org_frontier.studies.hub_star_vs_ring_homotopy_n4.run --quick --jobs 2` (~11.5 s).
