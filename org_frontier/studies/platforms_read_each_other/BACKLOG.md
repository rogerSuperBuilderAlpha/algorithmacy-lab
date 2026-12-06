# Experiment backlog after platforms_read_each_other

1. **Why 6.0 at P1P2A2?** Vary which of A1, A3 are present (drop them one at a time) to see which dependency
   produces the 6.0 three-node unit.
2. **Why does the mismatch now give 0.415037** (the number seen in `gate_census` with P ∧ ¬G gates)? Check
   whether the same truth table appears in the platform-reads-platform wiring.
3. **Mutual reads with different operators** (P1 AND, P2 OR).
4. **One-way platform-to-platform read** (P1 reads P2, not the reverse).

None of these had been started when PR #986 was opened.
