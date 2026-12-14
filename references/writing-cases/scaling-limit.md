# Where does the evidence for a trend end?

[Hestness et al., discussion of irreducible error, p. 11](https://arxiv.org/pdf/1712.00409#page=11) distinguish a possible error floor from the behavior they actually observed on real applications.

**Invented forecast**

> Doubling the training set again will halve the error.

**Illustrative revision**

> Error fell from 8% at 10,000 examples to 4% at 20,000 and 2% at 40,000. Extending that pattern to 80,000 examples gives a forecast of 1%. Our largest run used 40,000 examples, so the forecast still needs a test.

**Why it works.** The last measurement gives readers a place to stop tracing the data and start evaluating the assumption. A neat sequence of three points cannot establish a universal law.

**Try it.** Mark the measured range on each axis. Which statement depends on extending the fit beyond it? If the last few points flatten, check uncertainty and other constraints before declaring an irreducible floor.
