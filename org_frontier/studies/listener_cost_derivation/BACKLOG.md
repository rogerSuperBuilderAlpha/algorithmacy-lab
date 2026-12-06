# Experiment backlog after listener_cost_derivation

1. Check the derivation step by step: read the cut values of each listener isolation (outputs cut vs inputs cut) and compare with 1 and −log2 P.
2. Test a listener whose cheapest cut is the outputs but whose input cost is between 1 and 2 (for example a NOR of three inputs): the derivation predicts cost 1.
3. Sweep the reader variants over their reachable states; eight-node subsystem search; listeners that read each other.
4. Not started: no-OR branch with the copy read by A.
