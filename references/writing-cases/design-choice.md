# Why add another component?

[Projected Coupled Diffusion, §1 and Figure 1](https://proceedings.iclr.cc/paper_files/paper/2026/file/d3831fa12e608fc9f7690e05b599e69e-Paper-Conference.pdf#page=4) uses two blocks in a narrow corridor to distinguish reducing overlap from staying within bounds.

**Flat draft**

> We use separate diffusion models, couple them during sampling and apply a projection.

**Illustrative revision**

> Suppose one robot in a team changes how it moves. Must we retrain a model of the whole team? Coupling the robots’ individual models at sampling time lets us reuse the others. Yet a coordinated plan can still violate a hard constraint. We therefore project each update back into the feasible set.

**Why it works.** The change to one robot explains the value of reuse. A remaining failure explains projection. A reader can now predict what an experiment removing projection should measure.

**Try it.** Cover the last design choice. What problem would still be visible to a reader? If the only reason for the choice was implementation convenience, say so. A motivating scenario supplies no evidence that the authors tried and rejected another design.
