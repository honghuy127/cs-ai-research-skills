# What can we buy with the same compute?

[Hoffmann et al., §3.2 and Figure 3](https://arxiv.org/pdf/2203.15556#page=6) compare final losses at fixed training compute.

**Illustrative revision**

> With a fixed training budget, a larger model leaves room for fewer training tokens. We therefore varied the token count with model size so that each run in a comparison used the same number of floating-point operations. The lowest point on each fitted curve estimates how to divide that budget between model size and training data.

**Why it works.** Holding the token count fixed would answer a different question. The constraint explains why two runs deliberately see different amounts of data.

**Try it.** Name the unit, what counts toward the total and which quantities can vary. If one method received extra tuning or pretraining, specify where the comparison starts. A total budget and a sequence length alone leave the cost per token unknown. Describe the allocation without inventing a cost model or a speedup.
