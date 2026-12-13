# Give the control a prediction

[The Lottery Ticket Hypothesis, pp. 2–3](https://arxiv.org/pdf/1803.03635v5#page=2) asks what makes a pruned network trainable. A mask fixes which connections remain.

**Flat draft**

> We also ran an experiment with random reinitialization. Performance decreased.

**Illustrative revision**

> Could the surviving connections alone explain why the smaller network trained so well? If so, drawing fresh initial weights for those same connections should preserve the advantage. In these experiments the reinitialized networks fell short of those trained from their original initial weights.

**Why it works.** The prediction gives the reader a reason to care which quantity stayed fixed. The result weakens a specific explanation while leaving room for other factors.

**Try it.** Write down two plausible explanations, the factor held fixed and the outcome that would distinguish them. Check the actual comparison before using this structure. If the training budget or data also changed, name that ambiguity. If both explanations predict the observed outcome, report the observation and keep the mechanism open.
