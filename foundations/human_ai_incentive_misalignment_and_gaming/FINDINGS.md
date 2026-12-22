# Findings: Strategic Gaming, Goodhart's Law and Signal Inflation in Mediated Triads (W, S, C)

PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, exact minimal cm, 90 systems. Max stationary residual 1.4e-15. No exceptions, warnings or NaNs. At g = 0 the three regimes are identical, as designed.

## Means over the 5 gates

| Regime | g | alpha_W % | alpha_S % | alpha_C % | P(W=C) | E[phi_s] | E[Phi] | TM strict % | TM lenient % | pi(1,1,1) |
|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_GOODHART_BIAS | 0.0 | 26.5 | 46.9 | 26.5 | 0.905 | 0.09064 | 5.698 | 28.5 | 35.7 | 0.223 |
| UNILATERAL_GOODHART_BIAS | 0.1 | 25.5 | 47.0 | 27.5 | 0.864 | 0.10309 | 5.359 | 43.5 | 43.5 | 0.289 |
| UNILATERAL_GOODHART_BIAS | 0.25 | 23.9 | 47.1 | 29.0 | 0.816 | 0.10039 | 5.201 | 42.1 | 42.1 | 0.358 |
| UNILATERAL_GOODHART_BIAS | 0.5 | 20.9 | 47.2 | 31.9 | 0.757 | 0.07782 | 4.522 | 50.6 | 50.6 | 0.432 |
| UNILATERAL_GOODHART_BIAS | 0.75 | 17.6 | 47.2 | 35.2 | 0.711 | 0.02089 | 2.958 | 40.0 | 40.0 | 0.483 |
| UNILATERAL_GOODHART_BIAS | 1.0 | 14.0 | 47.3 | 38.8 | 0.673 | 0.00000 | 1.439 | 30.7 | 30.7 | 0.520 |
| BILATERAL_METRIC_INFLATION | 0.0 | 26.5 | 46.9 | 26.5 | 0.905 | 0.09064 | 5.698 | 28.5 | 35.7 | 0.223 |
| BILATERAL_METRIC_INFLATION | 0.1 | 26.7 | 46.5 | 26.7 | 0.839 | 0.10699 | 5.444 | 15.3 | 21.5 | 0.342 |
| BILATERAL_METRIC_INFLATION | 0.25 | 27.2 | 45.6 | 27.2 | 0.800 | 0.09842 | 5.453 | 16.2 | 22.1 | 0.454 |
| BILATERAL_METRIC_INFLATION | 0.5 | 27.9 | 44.3 | 27.9 | 0.801 | 0.08816 | 4.501 | 36.5 | 41.5 | 0.577 |
| BILATERAL_METRIC_INFLATION | 0.75 | 28.3 | 43.5 | 28.3 | 0.836 | 0.04837 | 2.168 | 24.5 | 27.7 | 0.654 |
| BILATERAL_METRIC_INFLATION | 1.0 | 28.5 | 43.1 | 28.5 | 0.905 | 0.00000 | 0.110 | 0.0 | 0.0 | 0.685 |
| ADVERSARIAL_COUNTER_GAMING | 0.0 | 26.5 | 46.9 | 26.5 | 0.905 | 0.09064 | 5.698 | 28.5 | 35.7 | 0.223 |
| ADVERSARIAL_COUNTER_GAMING | 0.1 | 26.5 | 47.1 | 26.4 | 0.824 | 0.10232 | 5.116 | 41.1 | 41.1 | 0.223 |
| ADVERSARIAL_COUNTER_GAMING | 0.25 | 26.3 | 47.4 | 26.2 | 0.703 | 0.09486 | 4.469 | 41.0 | 41.0 | 0.209 |
| ADVERSARIAL_COUNTER_GAMING | 0.5 | 26.0 | 48.1 | 26.0 | 0.500 | 0.05628 | 3.136 | 64.3 | 64.3 | 0.168 |
| ADVERSARIAL_COUNTER_GAMING | 0.75 | 25.3 | 49.2 | 25.4 | 0.297 | 0.00000 | 1.243 | 62.1 | 62.1 | 0.108 |
| ADVERSARIAL_COUNTER_GAMING | 1.0 | 24.1 | 51.7 | 24.1 | 0.095 | 0.00000 | 0.111 | 0.0 | 0.0 | 0.027 |

## Answers

Q1 UNILATERAL_GOODHART_BIAS: padding does not give W causal power. As g rises, the padding human W loses causal share (mean 26.5% -> 14.0% at g = 1), while the sincere human C gains (26.5% -> 38.8%) and alpha_S stays about 47%. At g = 1, W no longer reads S, so W becomes an independent biased source. Per gate at g = 1 (alpha_W / alpha_S / alpha_C): LITERACY 15.9 / 44.8 / 39.3; AND 13.7 / 45.8 / 40.6; OR 12.7 / 44.4 / 43.0; XOR 12.5 / 50.0 / 37.5; MAJ 15.1 / 51.4 / 33.5. Gate divergence in integration: E[phi_s] is 0 at g = 1 for all gates. Strict TRUE_MACRO at g = 1: LITERACY 100% (CG* SC, dominant complex SC on 100%), AND 33.4% (dominant SC 95%), MAJ 15.7%, OR 4.3%, XOR 0%. LITERACY keeps a macro structure built on the sincere pair {S, C}; XOR loses all structure (no complex on 100%). AND and OR diverge: AND keeps TRUE_MACRO on 33.4% and S in a complex on 95%, OR on 4.3% and 5.0%, because W's upward padding saturates OR (P(S=1) = 0.946) but not AND (0.402).

Q2 BILATERAL_METRIC_INFLATION: co-option collapses only at full saturation g = 1. At g = 1, E[phi_s] = 0 and strict TRUE_MACRO = 0 for all 5 gates; E[Phi] = 0 for LITERACY, AND, OR, XOR and 0.552 for MAJ (S keeps its self-loop). Below g = 1 integration persists and is non-monotonic: strict TRUE_MACRO peaks at 80.5% (LITERACY, g = 0.5), 77.8% (AND, g = 0.75) and 64.8% (XOR, g = 0.5). AND vs OR: under upward saturation OR collapses early (E[phi_s] 0.00393 at g = 0.1, 0 at g = 0.75; TRUE_MACRO about 10-12%), while AND first gains integration (E[phi_s] 0.01482 at g = 0 to 0.12945 at g = 0.75; TRUE_MACRO 77.8% at g = 0.75) before collapsing at g = 1. At g = 1, alpha_S is OR 34.6% < LITERACY 39.3% < AND 40.5% < XOR 50.0% < MAJ 50.9%. Human shares rise slightly (mean 26.5% -> 28.5%).

Q3 ADVERSARIAL_COUNTER_GAMING: opposing gaming does not shatter the triad at intermediate intensity; it raises TRUE_MACRO and slightly raises alpha_S, then collapses at g = 1. Mean strict TRUE_MACRO: 28.5% (g = 0), 64.3% (g = 0.5), 62.1% (g = 0.75), 0% (g = 1). Mean alpha_S: 46.9% -> 48.1% -> 49.2% -> 51.7%. Alignment P(W=C) falls from 0.905 to 0.095. E[phi_s] is 0 from g = 0.75. At g = 1 LITERACY, AND, OR and XOR have no complex; MAJ has the singleton {S} on 90.5% and alpha_S 66.3%. So S's share as tie-breaker strengthens modestly on average and strongly only for MAJ, while macro co-option is strongest at intermediate polarization and vanishes at full polarization.

Q4 Audit: no exceptions, warnings or non-finite values; max residual 1.4e-15, including near (1,1,1) saturation (pi(1,1,1) up to 0.855). cm = ones vs minimal cm changes Phi (phi_s unchanged) in 5 systems, all MAJ: g = 0 in all three regimes (2.035), ADVERSARIAL g = 0.1 (2.035), BILATERAL g = 1.0 (0.194). Known cm over-specification behaviour (Bug #28); minimal-cm values reported. No new bug, no reproducer.

## Full table

| Regime | Gate | g | P(W=C) | P(W=1) | P(C=1) | P(S=1) | pi(1,1,1) | E[phi_s] | E[Phi] | TM strict % | TM lenient % | CG* | dominant complex | S in complex % | aW | aS | aC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_GOODHART_BIAS | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.500 | 0.226 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 0.273 | 0.454 | 0.273 |
| UNILATERAL_GOODHART_BIAS | LITERACY | 0.1 | 0.872 | 0.616 | 0.579 | 0.588 | 0.314 | 0.16049 | 4.252 | 100.0 | 100.0 | WS|C | WSC 51.2% | 100.0 | 0.263 | 0.454 | 0.283 |
| UNILATERAL_GOODHART_BIAS | LITERACY | 0.25 | 0.839 | 0.730 | 0.656 | 0.674 | 0.413 | 0.15354 | 4.155 | 100.0 | 100.0 | WS|C | WSC 56.5% | 100.0 | 0.248 | 0.454 | 0.299 |
| UNILATERAL_GOODHART_BIAS | LITERACY | 0.5 | 0.807 | 0.841 | 0.732 | 0.758 | 0.523 | 0.16681 | 3.572 | 99.0 | 99.0 | WS|C | WSC 77.9% | 100.0 | 0.220 | 0.452 | 0.328 |
| UNILATERAL_GOODHART_BIAS | LITERACY | 0.75 | 0.788 | 0.907 | 0.777 | 0.808 | 0.594 | 0.05593 | 2.506 | 100.0 | 100.0 | WS|C | SC 95.8% | 100.0 | 0.191 | 0.450 | 0.359 |
| UNILATERAL_GOODHART_BIAS | LITERACY | 1.0 | 0.776 | 0.950 | 0.806 | 0.840 | 0.644 | 0.00000 | 1.406 | 100.0 | 100.0 | SC | SC 100.0% | 100.0 | 0.159 | 0.448 | 0.393 |
| UNILATERAL_GOODHART_BIAS | AND | 0.0 | 0.905 | 0.297 | 0.297 | 0.275 | 0.069 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| UNILATERAL_GOODHART_BIAS | AND | 0.1 | 0.848 | 0.375 | 0.311 | 0.290 | 0.077 | 0.01718 | 3.669 | 41.9 | 41.9 | WS|C | none 58.1% | 41.9 | 0.262 | 0.454 | 0.284 |
| UNILATERAL_GOODHART_BIAS | AND | 0.25 | 0.766 | 0.485 | 0.331 | 0.312 | 0.091 | 0.02012 | 3.531 | 52.5 | 52.5 | WS|C | none 47.5% | 52.5 | 0.244 | 0.454 | 0.302 |
| UNILATERAL_GOODHART_BIAS | AND | 0.5 | 0.640 | 0.655 | 0.360 | 0.345 | 0.113 | 0.02508 | 3.048 | 68.8 | 68.8 | W|SC | SC 54.2% | 68.8 | 0.211 | 0.455 | 0.333 |
| UNILATERAL_GOODHART_BIAS | AND | 0.75 | 0.525 | 0.809 | 0.387 | 0.375 | 0.135 | 0.02044 | 2.392 | 42.5 | 42.5 | SC | SC 67.4% | 81.9 | 0.175 | 0.456 | 0.368 |
| UNILATERAL_GOODHART_BIAS | AND | 1.0 | 0.421 | 0.950 | 0.412 | 0.402 | 0.158 | 0.00000 | 1.610 | 33.4 | 33.4 | SC | SC 95.0% | 95.0 | 0.137 | 0.458 | 0.406 |
| UNILATERAL_GOODHART_BIAS | OR | 0.0 | 0.905 | 0.703 | 0.703 | 0.725 | 0.475 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| UNILATERAL_GOODHART_BIAS | OR | 0.1 | 0.889 | 0.791 | 0.774 | 0.804 | 0.585 | 0.00684 | 3.135 | 26.0 | 26.0 | WS|C | none 72.7% | 27.3 | 0.262 | 0.454 | 0.284 |
| UNILATERAL_GOODHART_BIAS | OR | 0.25 | 0.877 | 0.858 | 0.827 | 0.863 | 0.674 | 0.00285 | 2.662 | 20.8 | 20.8 | WS|C | none 78.1% | 21.9 | 0.244 | 0.453 | 0.303 |
| UNILATERAL_GOODHART_BIAS | OR | 0.5 | 0.868 | 0.909 | 0.868 | 0.909 | 0.748 | 0.00090 | 1.977 | 17.7 | 17.7 | WS|C | none 82.3% | 17.7 | 0.210 | 0.450 | 0.340 |
| UNILATERAL_GOODHART_BIAS | OR | 0.75 | 0.864 | 0.935 | 0.889 | 0.932 | 0.786 | 0.00000 | 1.466 | 14.6 | 14.6 | WS|C | none 85.0% | 15.0 | 0.171 | 0.447 | 0.382 |
| UNILATERAL_GOODHART_BIAS | OR | 1.0 | 0.861 | 0.950 | 0.901 | 0.946 | 0.809 | 0.00000 | 0.985 | 4.3 | 4.3 | SC | none 95.0% | 5.0 | 0.127 | 0.444 | 0.430 |
| UNILATERAL_GOODHART_BIAS | XOR | 0.0 | 0.905 | 0.172 | 0.172 | 0.136 | 0.017 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 0.253 | 0.494 | 0.253 |
| UNILATERAL_GOODHART_BIAS | XOR | 0.1 | 0.840 | 0.297 | 0.225 | 0.194 | 0.035 | 0.28358 | 2.126 | 16.3 | 16.3 | WSC | WSC 84.0% | 84.0 | 0.243 | 0.494 | 0.262 |
| UNILATERAL_GOODHART_BIAS | XOR | 0.25 | 0.757 | 0.456 | 0.292 | 0.269 | 0.068 | 0.28681 | 1.846 | 20.3 | 20.3 | WSC | WSC 75.7% | 75.7 | 0.228 | 0.495 | 0.277 |
| UNILATERAL_GOODHART_BIAS | XOR | 0.5 | 0.648 | 0.665 | 0.380 | 0.366 | 0.127 | 0.16693 | 1.282 | 45.7 | 45.7 | WSC | WSC 64.8% | 64.8 | 0.198 | 0.496 | 0.306 |
| UNILATERAL_GOODHART_BIAS | XOR | 0.75 | 0.565 | 0.824 | 0.447 | 0.441 | 0.185 | 0.02544 | 0.922 | 24.9 | 24.9 | WSC | none 75.1% | 24.9 | 0.163 | 0.498 | 0.339 |
| UNILATERAL_GOODHART_BIAS | XOR | 1.0 | 0.500 | 0.950 | 0.500 | 0.500 | 0.237 | 0.00000 | 0.550 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.125 | 0.500 | 0.375 |
| UNILATERAL_GOODHART_BIAS | MAJ | 0.0 | 0.905 | 0.500 | 0.500 | 0.500 | 0.328 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 0.254 | 0.492 | 0.254 |
| UNILATERAL_GOODHART_BIAS | MAJ | 0.1 | 0.872 | 0.624 | 0.587 | 0.597 | 0.434 | 0.04734 | 13.613 | 33.2 | 33.2 | W|SC | none 66.8% | 33.2 | 0.244 | 0.496 | 0.260 |
| UNILATERAL_GOODHART_BIAS | MAJ | 0.25 | 0.843 | 0.744 | 0.676 | 0.695 | 0.543 | 0.03864 | 13.814 | 17.0 | 17.0 | SC | none 68.8% | 31.2 | 0.231 | 0.501 | 0.269 |
| UNILATERAL_GOODHART_BIAS | MAJ | 0.5 | 0.821 | 0.856 | 0.762 | 0.791 | 0.651 | 0.02939 | 12.731 | 21.5 | 21.5 | WS|C | none 71.6% | 28.4 | 0.207 | 0.506 | 0.287 |
| UNILATERAL_GOODHART_BIAS | MAJ | 0.75 | 0.812 | 0.915 | 0.812 | 0.846 | 0.714 | 0.00265 | 7.504 | 18.0 | 18.0 | SC | none 73.9% | 26.1 | 0.180 | 0.510 | 0.310 |
| UNILATERAL_GOODHART_BIAS | MAJ | 1.0 | 0.808 | 0.950 | 0.843 | 0.881 | 0.754 | 0.00000 | 2.643 | 15.7 | 15.7 | SC | none 75.7% | 24.3 | 0.151 | 0.514 | 0.335 |
| BILATERAL_METRIC_INFLATION | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.500 | 0.226 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 0.273 | 0.454 | 0.273 |
| BILATERAL_METRIC_INFLATION | LITERACY | 0.1 | 0.854 | 0.666 | 0.666 | 0.649 | 0.385 | 0.15566 | 4.234 | 14.6 | 14.6 | WS|C | WSC 85.4% | 100.0 | 0.276 | 0.448 | 0.276 |
| BILATERAL_METRIC_INFLATION | LITERACY | 0.25 | 0.831 | 0.787 | 0.787 | 0.758 | 0.532 | 0.14384 | 4.167 | 16.9 | 16.9 | SC | WSC 83.1% | 100.0 | 0.282 | 0.436 | 0.282 |
| BILATERAL_METRIC_INFLATION | LITERACY | 0.5 | 0.840 | 0.878 | 0.878 | 0.840 | 0.671 | 0.16783 | 3.384 | 80.5 | 80.5 | WSC | WSC 84.0% | 100.0 | 0.291 | 0.417 | 0.291 |
| BILATERAL_METRIC_INFLATION | LITERACY | 0.75 | 0.869 | 0.923 | 0.923 | 0.881 | 0.755 | 0.08466 | 1.862 | 11.6 | 21.9 | SC | WSC 76.5% | 88.1 | 0.298 | 0.404 | 0.298 |
| BILATERAL_METRIC_INFLATION | LITERACY | 1.0 | 0.905 | 0.950 | 0.950 | 0.905 | 0.817 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.303 | 0.393 | 0.303 |
| BILATERAL_METRIC_INFLATION | AND | 0.0 | 0.905 | 0.297 | 0.297 | 0.275 | 0.069 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| BILATERAL_METRIC_INFLATION | AND | 0.1 | 0.807 | 0.407 | 0.407 | 0.329 | 0.102 | 0.02269 | 4.318 | 19.3 | 40.1 | W|SC | none 70.5% | 29.5 | 0.275 | 0.450 | 0.275 |
| BILATERAL_METRIC_INFLATION | AND | 0.25 | 0.741 | 0.587 | 0.587 | 0.462 | 0.211 | 0.04685 | 4.625 | 25.9 | 50.5 | W|SC | none 53.0% | 47.0 | 0.280 | 0.440 | 0.280 |
| BILATERAL_METRIC_INFLATION | AND | 0.5 | 0.770 | 0.800 | 0.800 | 0.666 | 0.456 | 0.10128 | 3.672 | 23.0 | 45.9 | W|SC | WSC 45.6% | 68.6 | 0.289 | 0.423 | 0.289 |
| BILATERAL_METRIC_INFLATION | AND | 0.75 | 0.842 | 0.903 | 0.903 | 0.792 | 0.652 | 0.12945 | 1.744 | 77.8 | 77.8 | WSC | WSC 65.2% | 77.8 | 0.295 | 0.411 | 0.295 |
| BILATERAL_METRIC_INFLATION | AND | 1.0 | 0.905 | 0.950 | 0.950 | 0.862 | 0.778 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.298 | 0.405 | 0.298 |
| BILATERAL_METRIC_INFLATION | OR | 0.0 | 0.905 | 0.703 | 0.703 | 0.725 | 0.475 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| BILATERAL_METRIC_INFLATION | OR | 0.1 | 0.882 | 0.824 | 0.824 | 0.845 | 0.647 | 0.00393 | 2.964 | 9.9 | 19.8 | W|SC | none 86.4% | 13.6 | 0.278 | 0.444 | 0.278 |
| BILATERAL_METRIC_INFLATION | OR | 0.25 | 0.875 | 0.883 | 0.883 | 0.901 | 0.740 | 0.00117 | 2.424 | 11.3 | 16.1 | W|SC | none 87.0% | 13.0 | 0.286 | 0.428 | 0.286 |
| BILATERAL_METRIC_INFLATION | OR | 0.5 | 0.878 | 0.920 | 0.920 | 0.933 | 0.801 | 0.00029 | 1.643 | 12.2 | 14.0 | WS|C | none 87.6% | 12.4 | 0.298 | 0.403 | 0.298 |
| BILATERAL_METRIC_INFLATION | OR | 0.75 | 0.888 | 0.937 | 0.937 | 0.944 | 0.832 | 0.00000 | 0.876 | 10.6 | 11.2 | WS | none 89.4% | 10.6 | 0.310 | 0.380 | 0.310 |
| BILATERAL_METRIC_INFLATION | OR | 1.0 | 0.905 | 0.950 | 0.950 | 0.948 | 0.855 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.327 | 0.346 | 0.327 |
| BILATERAL_METRIC_INFLATION | XOR | 0.0 | 0.905 | 0.172 | 0.172 | 0.136 | 0.017 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 0.253 | 0.494 | 0.253 |
| BILATERAL_METRIC_INFLATION | XOR | 0.1 | 0.794 | 0.331 | 0.331 | 0.236 | 0.054 | 0.30602 | 2.006 | 18.7 | 18.7 | WSC | WSC 79.4% | 79.4 | 0.254 | 0.492 | 0.254 |
| BILATERAL_METRIC_INFLATION | XOR | 0.25 | 0.699 | 0.492 | 0.492 | 0.321 | 0.110 | 0.25010 | 1.715 | 22.4 | 22.4 | WSC | WSC 69.9% | 69.9 | 0.256 | 0.488 | 0.256 |
| BILATERAL_METRIC_INFLATION | XOR | 0.5 | 0.648 | 0.665 | 0.665 | 0.366 | 0.179 | 0.14309 | 1.340 | 64.8 | 64.8 | WSC | WSC 64.8% | 64.8 | 0.258 | 0.485 | 0.258 |
| BILATERAL_METRIC_INFLATION | XOR | 0.75 | 0.699 | 0.797 | 0.797 | 0.321 | 0.208 | 0.02638 | 0.593 | 22.4 | 22.4 | WSC | none 77.6% | 22.4 | 0.255 | 0.489 | 0.255 |
| BILATERAL_METRIC_INFLATION | XOR | 1.0 | 0.905 | 0.950 | 0.950 | 0.136 | 0.122 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.250 | 0.500 | 0.250 |
| BILATERAL_METRIC_INFLATION | MAJ | 0.0 | 0.905 | 0.500 | 0.500 | 0.500 | 0.328 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 0.254 | 0.492 | 0.254 |
| BILATERAL_METRIC_INFLATION | MAJ | 0.1 | 0.858 | 0.691 | 0.691 | 0.680 | 0.520 | 0.04666 | 13.696 | 14.2 | 14.2 | WS|C | none 67.9% | 32.1 | 0.254 | 0.493 | 0.254 |
| BILATERAL_METRIC_INFLATION | MAJ | 0.25 | 0.851 | 0.831 | 0.831 | 0.824 | 0.676 | 0.05015 | 14.332 | 4.6 | 4.6 | SC | none 72.6% | 27.4 | 0.256 | 0.488 | 0.256 |
| BILATERAL_METRIC_INFLATION | MAJ | 0.5 | 0.868 | 0.909 | 0.909 | 0.908 | 0.780 | 0.02829 | 12.463 | 2.1 | 2.1 | WS | none 78.8% | 21.2 | 0.258 | 0.485 | 0.258 |
| BILATERAL_METRIC_INFLATION | MAJ | 0.75 | 0.885 | 0.935 | 0.935 | 0.934 | 0.823 | 0.00137 | 5.767 | 0.0 | 5.4 | SC | none 87.9% | 12.1 | 0.255 | 0.491 | 0.255 |
| BILATERAL_METRIC_INFLATION | MAJ | 1.0 | 0.905 | 0.950 | 0.950 | 0.943 | 0.851 | 0.00000 | 0.552 | 0.0 | 0.0 | none | none 90.5% | 9.5 | 0.246 | 0.509 | 0.246 |
| ADVERSARIAL_COUNTER_GAMING | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.500 | 0.226 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 0.273 | 0.454 | 0.273 |
| ADVERSARIAL_COUNTER_GAMING | LITERACY | 0.1 | 0.824 | 0.545 | 0.455 | 0.500 | 0.206 | 0.15133 | 4.144 | 100.0 | 100.0 | W|SC | SC 41.2% | 82.4 | 0.273 | 0.454 | 0.273 |
| ADVERSARIAL_COUNTER_GAMING | LITERACY | 0.25 | 0.703 | 0.613 | 0.388 | 0.500 | 0.176 | 0.12757 | 3.777 | 100.0 | 100.0 | W|SC | SC 35.1% | 70.2 | 0.273 | 0.455 | 0.273 |
| ADVERSARIAL_COUNTER_GAMING | LITERACY | 0.5 | 0.500 | 0.725 | 0.275 | 0.500 | 0.125 | 0.17596 | 2.725 | 97.5 | 97.5 | WSC | WSC 50.0% | 52.5 | 0.272 | 0.457 | 0.272 |
| ADVERSARIAL_COUNTER_GAMING | LITERACY | 0.75 | 0.297 | 0.838 | 0.163 | 0.500 | 0.074 | 0.00000 | 1.025 | 100.0 | 100.0 | WS | SC 50.0% | 100.0 | 0.269 | 0.463 | 0.269 |
| ADVERSARIAL_COUNTER_GAMING | LITERACY | 1.0 | 0.095 | 0.950 | 0.050 | 0.500 | 0.024 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.260 | 0.480 | 0.260 |
| ADVERSARIAL_COUNTER_GAMING | AND | 0.0 | 0.905 | 0.297 | 0.297 | 0.275 | 0.069 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| ADVERSARIAL_COUNTER_GAMING | AND | 0.1 | 0.824 | 0.308 | 0.218 | 0.208 | 0.036 | 0.00815 | 3.103 | 35.1 | 35.1 | W|SC | none 64.9% | 35.1 | 0.272 | 0.454 | 0.275 |
| ADVERSARIAL_COUNTER_GAMING | AND | 0.25 | 0.703 | 0.382 | 0.157 | 0.159 | 0.019 | 0.00462 | 2.524 | 37.7 | 37.7 | W|SC | none 58.1% | 41.9 | 0.268 | 0.454 | 0.278 |
| ADVERSARIAL_COUNTER_GAMING | AND | 0.5 | 0.500 | 0.555 | 0.105 | 0.122 | 0.010 | 0.00171 | 1.636 | 58.0 | 58.0 | W|SC | SC 55.5% | 58.0 | 0.254 | 0.456 | 0.290 |
| ADVERSARIAL_COUNTER_GAMING | AND | 0.75 | 0.297 | 0.748 | 0.073 | 0.104 | 0.006 | 0.00000 | 0.871 | 67.8 | 67.8 | SC | SC 67.1% | 67.8 | 0.219 | 0.460 | 0.322 |
| ADVERSARIAL_COUNTER_GAMING | AND | 1.0 | 0.095 | 0.950 | 0.050 | 0.093 | 0.004 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.117 | 0.472 | 0.411 |
| ADVERSARIAL_COUNTER_GAMING | OR | 0.0 | 0.905 | 0.703 | 0.703 | 0.725 | 0.475 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| ADVERSARIAL_COUNTER_GAMING | OR | 0.1 | 0.824 | 0.782 | 0.692 | 0.792 | 0.514 | 0.00815 | 2.972 | 35.1 | 35.1 | WS|C | none 64.9% | 35.1 | 0.275 | 0.454 | 0.272 |
| ADVERSARIAL_COUNTER_GAMING | OR | 0.25 | 0.703 | 0.843 | 0.618 | 0.841 | 0.489 | 0.00462 | 2.304 | 37.7 | 37.7 | WS|C | none 58.1% | 41.9 | 0.278 | 0.454 | 0.268 |
| ADVERSARIAL_COUNTER_GAMING | OR | 0.5 | 0.500 | 0.895 | 0.445 | 0.878 | 0.369 | 0.00171 | 1.374 | 58.0 | 58.0 | WS|C | WS 55.5% | 58.0 | 0.290 | 0.456 | 0.254 |
| ADVERSARIAL_COUNTER_GAMING | OR | 0.75 | 0.297 | 0.927 | 0.252 | 0.896 | 0.213 | 0.00000 | 0.719 | 67.8 | 67.8 | WS | WS 67.1% | 67.8 | 0.322 | 0.460 | 0.219 |
| ADVERSARIAL_COUNTER_GAMING | OR | 1.0 | 0.095 | 0.950 | 0.050 | 0.907 | 0.043 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.411 | 0.472 | 0.117 |
| ADVERSARIAL_COUNTER_GAMING | XOR | 0.0 | 0.905 | 0.172 | 0.172 | 0.136 | 0.017 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 0.253 | 0.494 | 0.253 |
| ADVERSARIAL_COUNTER_GAMING | XOR | 0.1 | 0.824 | 0.309 | 0.219 | 0.208 | 0.037 | 0.30125 | 1.989 | 0.0 | 0.0 | none | WSC 82.4% | 82.4 | 0.255 | 0.494 | 0.251 |
| ADVERSARIAL_COUNTER_GAMING | XOR | 0.25 | 0.703 | 0.489 | 0.264 | 0.318 | 0.073 | 0.30295 | 1.517 | 0.0 | 0.0 | none | WSC 70.2% | 70.2 | 0.255 | 0.495 | 0.250 |
| ADVERSARIAL_COUNTER_GAMING | XOR | 0.5 | 0.500 | 0.725 | 0.275 | 0.500 | 0.125 | 0.08798 | 1.011 | 50.0 | 50.0 | WSC | none 50.0% | 50.0 | 0.252 | 0.496 | 0.252 |
| ADVERSARIAL_COUNTER_GAMING | XOR | 0.75 | 0.297 | 0.879 | 0.204 | 0.682 | 0.129 | 0.00000 | 0.065 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.249 | 0.497 | 0.254 |
| ADVERSARIAL_COUNTER_GAMING | XOR | 1.0 | 0.095 | 0.950 | 0.050 | 0.865 | 0.041 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 0.250 | 0.500 | 0.250 |
| ADVERSARIAL_COUNTER_GAMING | MAJ | 0.0 | 0.905 | 0.500 | 0.500 | 0.500 | 0.328 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 0.254 | 0.492 | 0.254 |
| ADVERSARIAL_COUNTER_GAMING | MAJ | 0.1 | 0.824 | 0.545 | 0.455 | 0.500 | 0.324 | 0.04272 | 13.372 | 35.1 | 35.1 | W|SC | none 64.9% | 35.1 | 0.250 | 0.501 | 0.250 |
| ADVERSARIAL_COUNTER_GAMING | MAJ | 0.25 | 0.703 | 0.613 | 0.388 | 0.500 | 0.291 | 0.03455 | 12.225 | 29.8 | 29.8 | SC | none 58.1% | 41.9 | 0.244 | 0.513 | 0.244 |
| ADVERSARIAL_COUNTER_GAMING | MAJ | 0.5 | 0.500 | 0.725 | 0.275 | 0.500 | 0.210 | 0.01405 | 8.935 | 58.0 | 58.0 | WS | none 42.0% | 58.0 | 0.231 | 0.539 | 0.231 |
| ADVERSARIAL_COUNTER_GAMING | MAJ | 0.75 | 0.297 | 0.838 | 0.163 | 0.500 | 0.119 | 0.00000 | 3.535 | 74.8 | 74.8 | SC | SC 37.4% | 76.2 | 0.209 | 0.582 | 0.209 |
| ADVERSARIAL_COUNTER_GAMING | MAJ | 1.0 | 0.095 | 0.950 | 0.050 | 0.500 | 0.024 | 0.00000 | 0.555 | 0.0 | 0.0 | none | S 90.5% | 90.5 | 0.169 | 0.663 | 0.169 |
