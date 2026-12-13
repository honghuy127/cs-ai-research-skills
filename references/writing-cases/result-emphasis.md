# Which number should lead?

[CAMEC, Table 5 and discussion on pp. 8–9](https://aclanthology.org/2026.acl-long.1781.pdf#page=8) compares routing to calling all three experts. The two drafts below preserve the same observations.

**A systems reader asks how much work routing saves.**

> On MedQA-CN, routing reduced the mean number of experts per query from 3.00 to 2.32. Accuracy fell by 0.21 percentage points, from 84.36% to 84.15%.

**An evaluator asks how much accuracy the extra calls buy.**

> Calling all three experts yielded 84.36% accuracy on MedQA-CN. The routed system reached 84.15% while calling 2.32 experts on average.

**Why it works.** The first sentence answers the intended reader. The next keeps the price of the choice visible. Neither estimate establishes equivalent performance or measured speedup.

**Try it.** Imagine a reader asking whether the same queries failed. A small net difference can conceal many gains and losses that cancel. If the available evidence consists only of totals, leave that question open. Use paired outcomes when available. Preserve uncertainty and the comparison unit in either order.
