# Backlog: tied_cut_check

1. Predict which tied partition PyPhi reports from the enumeration order of `system_partitions`, then test it on new rules and sizes.
2. Test whether the cause formula of `spare_cause_law` equals the cause value at the first tied partition exactly, and for which other tied partitions it also holds (person 2's cut matched in 24/24 here).
3. Explain the 2^m − 1 near-ties among controls at p=0.07, q=0.25 (raw φ in multiples of the smallest) and find which (p, q) region has them.
4. Find why a strict floating-point comparison disagrees with PyPhi's returned partition by one unit in the last place.
5. Re-derive the k = m inconsistency noted in `spare_cause_law` with ties in mind.

Status: items 1–5 open as of 2026-11-28.
