# How typical is this failure?

[Yao et al., pp. 5–6, Table 2](https://arxiv.org/pdf/2210.03629v1#page=6) examine sampled HotpotQA trajectories separately by method and answer correctness.

**A misleading summary**

> Uninformative searches derailed 23% of all ReAct runs.

**Illustrative revision**

> Among the ReAct errors examined on HotpotQA, the authors attributed 23% to uninformative search results. This describes the mix of errors in their review. Estimating how often the problem affects a query also requires knowing how often queries end in error.

**Why it works.** Selecting failures for inspection changes the question a percentage can answer. Even a frequent pattern among errors can be rare across all queries.

**Try it.** Identify how runs entered the review. If the same run failed repeatedly, distinguish affected runs from events. Give a count of affected runs only when the records let you identify them. With a handpicked example alone, illustrate the failure and leave its frequency open.
