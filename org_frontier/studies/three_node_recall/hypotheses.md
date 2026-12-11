# Hypotheses (committed before any test network ran): raising predictor v2's recall on three-node networks

Predictor v2 (`disagreement_predictor_v2`, PR #1145) misses many of the three-node networks where the full search finds a lower-scoring cut than PyPhi reports: recall 83 of 138 = 60.1% on #1145's test set (precision 82.2%), and 63.5% on the new training set below (precision 84.7%). `predictor_permutation_control` (PR #1154) showed v2 is far better than chance but did not look at recall by size. Question: can recall on three-node networks be raised, and is it extra information or just a different threshold?

**Training set (exploration, not a test):** 4,000 random three-node networks, seed 20261206 (`gen_data.py`, `results/train.json`; the same generator as before: TPM entries uniform on [0.02, 0.98], random present state, full connectivity). 2,820 of them stopped with a reported score below -1e-9 (the scored population), 1,303 of those (46.2%) disagree with the full search.

**Disclosure of exploration.** On those 2,820 rows only, I tried logistic regression and gradient boosting (scikit-learn) on v2's four features and on a longer list (the model M2 below), at probability thresholds 0.5, 0.4, 0.35, 0.3, with 10-fold cross-validation. What I saw: the longer feature list gave no meaningful gain in accuracy over the four features (about 77% to 78% for all of them); what changes recall is the threshold. At 0.4 the four-feature logistic regression got about 80% recall at about 74% precision (accuracy about 78%, the same as at 0.5, where recall is about 65% and precision 84%). No test network has been generated or looked at (seed 20261207).

**Models (frozen before the test; coefficients in `predictions.json`, produced by `fit_models.py`, cross-validated figures in `predictions.json` under `cv`):**
- **M0** = v2 unchanged (cut-off: probability 0.5).
- **M1** = v2's four features (stop/n_cuts, N_reported/2, log10(-score), log10(stop+1)) refitted on the 2,820 three-node training rows; predict "disagree" when the probability is above 0.4. 10-fold CV: accuracy 77.7%, recall 79.7%, precision 74.0% (at 0.5: 78.3%, 65.0%, 84.4%).
- **M2** = the same fit on a longer list of 20 read-off features (the four, the score relative to the system's intrinsic information, the cause and effect intrinsic information, the negative read cut scores, the minimum and mean read cut score, the cut matrix and the state bits; see `laws.py`), threshold 0.4. 10-fold CV: accuracy 77.4%, recall 81.1%, precision 73.0%.

**Test set** (seed 20261207, hash in `predictions.json`): 2,500 fresh random three-node networks. "Disagree" = the smallest `sia_minimization_key` over all 22 cuts is below the key of PyPhi's reported cut. Scored = PyPhi stopped, a cut was reported and its score is below -1e-9.

- **H1.** On the scored test networks M1 has recall at least 75% and precision at least 70%.
- **H2.** M1's recall exceeds M0's recall by at least 8 percentage points.
- **H3.** M1's accuracy is at least M0's accuracy minus 2 percentage points (the recall is bought at small cost in accuracy).
- **H4.** M2's accuracy is within 1.5 percentage points of M1's (the extra features add nothing).
- **H5.** M0's recall on the fresh set is at most 70% (the weak recall of v2 on three nodes replicates).
- **H6 (recall is not just predicting more).** 10,000 random predictors that mark the same number of networks as M1 (random choice, numpy seed 23): at most 10 reach M1's recall; and at most 10 of 10,000 label permutations reach M1's accuracy.
- **C1 (control, as before).** Networks where PyPhi read every cut equal the full search: 100%. Failure: I stop.
- **C2 (positive control for the permutation test).** M0 passes the label-permutation accuracy test (at most 10 of 10,000 permutations at least as accurate). Failure: I stop and write no result.
- **C3 (negative control, calibration).** 200 placebo copies of the test labels (permuted, seed 29), each tested for M1's accuracy against a 2,000-permutation null at p <= 0.05: between 2 and 20 may reject. Outside: I stop.

Refutation: any H bar missed counts as refuted as written and the post says so. A failed control means I stop and do not write the post as a result. A post-hoc look at errors is allowed and will be labelled.
