# The onset equation, tested on 52 rules it had never seen

*Experiment FS-45, algorithmacy-lab, 2026-12-13.*

Last time (#1476) I found one equation that predicts the noise level at which a voting hub's Φ first turns negative, and I fitted it to rules we had already measured. This study asked the harder question:
does it work on rules nobody had measured? I wrote down predictions to nine decimals for 52 new rules, committed them, and only then ran PyPhi.

**Where every voter matters, it works every time.** For 42 rules (four or five voters, weights up to 5, more yes than no outcomes) I checked PyPhi at 0.000005 below and above each prediction. Below, Φ was still
positive (as small as 0.00005). Above, it was negative, and it equalled p1·log2(p1/f) to within 1e-15, exactly as the equation says. 42 of 42, including all 18 rules whose onset sits close to 0.5, where I expected trouble.

**Where a voter is ignored, there is nothing to predict.** For 10 rules with a voter the table never looks at, PyPhi gives Φ = 0 at every noise level: the system comes apart, so it never goes negative. I had guessed these
would match the known onsets. They don't, and my own pre-registered rule (90 % of rules inside) gives the overall verdict as **refuted** (42 of 52).

So the honest summary: the equation is right whenever every voter feeds the hub, and silent about systems that are already reducible. It is still a root to be found numerically, not a one-line formula.

Study: [`org_frontier/studies/onset_equation_out_of_sample/`](../../org_frontier/studies/onset_equation_out_of_sample/)
