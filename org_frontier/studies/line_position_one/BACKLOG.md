# Backlog: line_position_one

1. Predict the tie: when x0 differs from x1 the two values of c*_0 tie exactly in likelihood and PyPhi's pick is mostly c*_0 = 0 here but not always in other grids (see FINDINGS). Work out the floating-point comparison PyPhi makes (`subsystem.py` 1036-1051) and predict the pick, or show it cannot be predicted from the probabilities alone.
2. Position 0 and 1 are the only stops in line networks: test other node-0-independent wirings (for example node 0 constant noise, node 0 reading only itself with two other chains) and ones where a different node ignores its inputs, whose cut is later in the list.
3. Re-run the scoring of `disagreement_predictor_v2` with reported scores of floating-point size excluded and publish the corrected H6 numbers from a script (this study corrects the text only).
4. What is the cut at position 1 for n = 8 or more? The list there is far longer; the argument needs only its first two cuts.

Status: items 1-4 open as of 2026-11-28 (none started).
