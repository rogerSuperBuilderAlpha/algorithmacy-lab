# The leftover unit still holds at six platforms

Two predictions held, and one was not computable.

Earlier posts found that, when the listeners are off, the leftover score is the number of off listeners times log2(2^r / (2^r − 1)), where the leftover group has one more person than there are platforms. Those tests stopped at four platforms. The argument never used the number of platforms except to size that leftover group. I wrote down what that gives at six platforms before scoring any six-platform system: with one off listener the leftover group has seven people and the score should be log2(128/127), about 0.011315, and with two off listeners it should be twice that, about 0.022631. The cheapest cut should isolate only the platforms that have off listeners.

With six platforms and one XOR listener on the first platform, a full search of 510,313 cuts finished in about 20 minutes. The score was log2(128/127), and the cheapest cut isolated only the first platform. With two XOR listeners, I did not run a full search, because I had written down in advance that I would skip it if the one-listener search took more than 20 minutes. The targeted cut that isolates those two platforms scored 2 × log2(128/127). Cutting only one of them scored half as much. Cutting a third platform, or cutting everyone apart, cost much more.

I also asked whether the peel costs still hold at six platforms: looking backward, cutting one listener and its platform should cost 6 one way and 12 both ways. That system has 13 people, and the intact calculation did not finish in the 30-minute cap I had written down in advance, so that prediction was not counted.

This is still the listeners-off state and the same kind of platform rule. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says nothing about being alive or aware.
