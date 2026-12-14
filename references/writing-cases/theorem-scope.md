# When does the convergence claim hold?

[Goodfellow et al., §4.2, Proposition 2](https://arxiv.org/pdf/1406.2661#page=5) analyze an idealized update to the generator distribution.

**Overreach**

> Alternating training converges to the data distribution.

**Illustrative revision**

> The convergence argument lets the discriminator reach its optimum for the current generator at every step. With sufficient capacity in both models and updates to the generator distribution that improve the stated criterion, the proposition establishes convergence to the data distribution. A finite schedule of discriminator updates need not reach that optimum.

**Why it works.** The first condition tells an implementer where the guarantee may cease to apply. Keeping the other hypotheses visible prevents a reader from treating optimal discrimination alone as sufficient.

**Try it.** Put the theorem next to the procedure used in the experiment. Which premise is hardest to verify in the procedure? Explain that premise near the conclusion. An unmet premise leaves the theorem silent about that run. A claim of divergence needs its own evidence.
