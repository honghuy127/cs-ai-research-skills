# What does one point on the plot represent?

[MOSNet, abstract and Figure 3](https://arxiv.org/pdf/1904.08352#page=4) compares predicted speech quality with human ratings at two levels.

**Illustrative revision**

> The predictions tracked human ratings closely when each point represented a conversion system. Agreement was weaker when each point represented one utterance. A system average can conceal large errors on particular clips.

**Why it works.** The quantities on the axes sound the same in both comparisons. Naming what each point represents changes which prediction the reader can reasonably trust.

**Try it.** Describe one point before quoting the correlation. For an average, identify what went into it and whether weighting varied across systems. If the paper reports only system means, leave the accuracy of individual predictions open. Even strong correlation can coexist with a systematic offset.
