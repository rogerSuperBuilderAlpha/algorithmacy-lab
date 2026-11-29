# Backlog (from three_node_recall)

1. Stops at positions 1 and 2 are where three-node prediction is weakest (62% accuracy for both models on 843 test networks): derive from the position-0 and position-1 cut scores whether the full search can find something lower (compare `line_position_one`, where position 1 is exactly zero for networks whose first node ignores the rest).
2. The same cut-off idea for four and five nodes (v2 recall 77% and 80% there, precision 70% and 64%): the trade-off may go the other way, and a different cut-off could raise precision instead.
3. A pre-registered prospective test of the cut-off 0.35 and 0.45 choices, to see whether the recall-precision curve on a new seed matches the sweep here (pre-registered).
