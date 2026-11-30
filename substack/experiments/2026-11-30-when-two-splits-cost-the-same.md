# When two ways of splitting a group cost the same, the score does not double

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/family_ties_r_ge2/`.*

An earlier experiment found something odd about a pair: a hub and one person. PyPhi, the open IIT 4.0 tool this lab uses as a harness, can split that pair in two ways — cut what the hub says to the person, or cut what the person says to the hub. At the one noise level where those two splits cost exactly the same, PyPhi reports both cuts at once and **doubles** the score. I wanted to know whether the same thing happens for a group of three or four.

## The idea, in plain words

PyPhi chooses the cheapest split, after first dividing each score by the number of cells that split covers in its table. For a pair, "both cuts at once" covers twice as many cells and (if you add the two scores) twice the raw score, so the per-cell figure is the same. The tool then breaks the tie by taking the larger raw score, and you see a double.

For a group of three or four the table also has cells for people talking to people, even though those links are not in the network. Each single split already covers those cells. The combined split covers them only once, together with both directional bundles, so it covers *more* than twice the cells of a single split. The per-cell figure gets worse, and the combined split should lose. I predicted that at the exact tie the score would stay ordinary — not double — and the reported cut would be one split, not both.

## The test

I wrote the predictions down before running the new cells, including the exact noise level where the two splits cost the same, and a tiny step on each side of it. I used five kinds of group: a trio on its own, a trio inside a group of four and inside a group of five, a quartet on its own, and a quartet inside a group of five. Five new noise settings for the hub, none of which I had run in the earlier look. As a check, I also ran seven new pair ties, where the score *should* still double.

The three checks I set up in advance passed: the seven new pair ties all doubled and reported both links; a step off the group tie, the ordinary formula and the named split still matched, in all 50 cells; and the named split switched sides across the tie, exactly as written, in all 50.

The main prediction held in all 25 designed ties: the score matched the ordinary formula, never the double, to better than two parts in a thousand trillion, and the reported cut was always one split, never both.

One sentence of the write-up of that prediction is wrong as written. I also said the gap to the doubled value would be greater than 0.05 in every cell. That fails in two cells, not because they doubled, but because their ordinary scores are themselves 0.0309 and 0.0402, both below 0.05. In both cells the score still matches the ordinary formula exactly, so the gap to a double *is* 0.0309 and 0.0402. I should have set the margin below the smallest ordinary score, which I already had in hand.

## What it means

The doubling is special to the pair. For a group of three or four, even when the two ways of splitting cost the same, PyPhi reports one of them and the ordinary score. That is a fact about this tool's tie-breaking rule, not a fact about organisations.

## Limits

I only tested hubs that need all their people, in the state where everyone is on, with the same noise for every person. I looked at nine cells at one other noise setting before writing the predictions down (same pattern, not part of this grid). Larger groups, mixed states, and uneven noise are not in this test.

Everything is in the study folder. The predictions were committed in `a93533d4` before the new cells ran.
