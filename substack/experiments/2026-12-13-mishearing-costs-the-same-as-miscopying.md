# Mishearing costs the same as miscopying, but where the mistakes sit matters

*An app can get a person wrong in two ways: it can misread what the person said, or the person can
misread what the app said. We expected misreading by the app to do less harm. It does exactly the same
harm. What matters is where the two mistakes sit relative to each other.*

## The question

Take our simplest three-way setup: the app says yes only when both people say yes, and both people
follow the app. Last week we put mistakes on the people's side and found the group holds together best
when both people are equally error-prone.

This time we put mistakes on single links. "Mishearing" means the app misreads a person. "Miscopying"
means a person misreads the app. Each mistake rate was 0%, 5%, 10%, 15%, 20%, 30%, 40% or 50%, in
three combinations:

- **A**: the app mishears both people;
- **B**: the app mishears one person, and the other person miscopies the app;
- **C**: both mistakes involve the same person: the app mishears them, and they miscopy the app.

We predicted that mishearing would cost less than miscopying, that the equal-mistakes peak would show
up in A but not in B, and that in C two mistakes on one person could never help.

## What we found

**Mishearing and miscopying cost exactly the same.** With no mistakes the group scores 2.0. One link
wrong 5% of the time gives 0.88, whichever direction that link points. At 20% it is 0.54 either way.

**A has the equal-mistakes peak.** The app mishearing both people 5% of the time scores 1.67, just
like last week's result with the people making the mistakes.

**B does not.** If the app mishears one person 5% of the time and the other person miscopies 5% of the
time, the score is 0.84. That is lower than leaving the second person error-free (0.88). Here, matching
the mistakes makes things worse.

**C has the peak too, which surprised us.** If the app mishears one person 5% of the time and that same
person also miscopies 5% of the time, the score rises to 1.67, higher than with the mishearing alone
(0.88). But that person drops out of the tightest unit: the app and the other person hold together on
their own.

After the run we noticed one rule that fits every pairing where the two mistake rates differ: the score
is the score for the bigger mistake alone, times one minus the smaller rate. Only the matched pairings
in A and C rise above that rule.

## Why it matters

When a platform worries about getting signals wrong, it does not matter whether the platform misreads
users or users misread the platform. What matters is the pattern. Mistakes that are balanced around the
app, coming in from both people or concentrated on one person, can leave the setup more tightly bound
than a single mistake. Mistakes that run along a chain, from one person through the app to the other,
just pile up.

## Limits

One setup ("yes only if both say yes"), one kind of mistake, and the app's own output is error-free. The
"bigger times one minus smaller" rule was noticed after the run and has only been checked on these 192
pairings.

*Study: [`org_frontier/studies/listening_vs_speaking_noise/`](../../org_frontier/studies/listening_vs_speaking_noise/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
