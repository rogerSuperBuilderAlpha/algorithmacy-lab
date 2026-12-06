# From link values to the one number PyPhi reports, and a prediction of mine that broke on a tie

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/system_phi_from_links/`.*

The last studies gave the cost of cutting any set of links in a coordinator that says yes when at least k of m people said yes. But PyPhi (the exact IIT 4.0 code the lab uses) does not report a list of costs. It tries every way of cutting the system into parts, divides each cost by how many connections that cut removes, and reports the cheapest cut per connection. That cut's cost is the system's integrated information (Φ). Here I tried to predict that single number, and which cut PyPhi picks, from the link costs alone.

The one thing worth knowing about PyPhi's count: it counts every connection a cut removes, including person-to-person ones that don't exist in this system. A cut that removes many empty connections is therefore cheap per connection.

I wrote the predictions down first (24 cases: six rules, two settings of each error rate), then ran PyPhi's full analysis.

## What happened

Not everything held as written. Seven checks:

- **System Φ matched in 22 of 24 cases and was wrong in 2.** The wrong ones: three people needing all three, with the larger people-error 0.35. I predicted 0.096672 and 0.083159; PyPhi gave 0.290017 and 0.249477.
- **Why:** in those cases seven different cuts have exactly the same cost per connection (a single link, a pair, or all three links, whose costs and connection counts grow in step). My program picked among them with an exact comparison, and a rounding difference in the 17th decimal put a single link first. PyPhi's rule is that ties go to the larger value, which is the all-three cut. That was a bug in my prediction, not something new about PyPhi.
- **The cost per connection matched in all 24 cases.** Only the choice among tied cuts was off.
- **PyPhi's list of cuts is the one I wrote down:** 150 cuts for four nodes, 1,061 for five.

## After fixing the tie rule (post-hoc)

I changed the program to treat costs equal to within 1e-9 as tied and then take the larger one, which is what my written hypotheses already said. This was fitted after seeing two wrong cases, so treat it as a fix, not a second test. With it, all seven predictions match PyPhi in every case.

- **With a spare voter** (needing fewer yeses than there are people): the system's Φ is exactly 0 in all 16 cases, because some cut costs nothing.
- **When everyone must say yes:** 3 people, 1.562753, 0.290017, 0.559439, 0.249477; 4 people, 1.366517, 0.251348, 0.368801, 0.216213 (error settings (0.07, 0.10), (0.07, 0.35), (0.20, 0.10), (0.20, 0.35)).
- **Which cut:** with small people-error (0.10) the reported cut removes every link from a person to the coordinator, and Φ is its cause-side value. With large people-error (0.35) it removes every link from the coordinator to the people, and Φ is its effect-side value.

## Limits

Three and four people, the all-yes present state, two settings of each error rate, and only the threshold coordinator. The tie fix is post-hoc. I did not yet derive the winner in closed form or the error level where the winner switches sides.
