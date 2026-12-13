# Could the source alone explain a high score?

[Zech et al., abstract and Figure 1](https://journals.plos.org/plosmedicine/article/file?id=10.1371/journal.pmed.1002683&type=printable#page=1) report a useful baseline for interpreting a pooled pneumonia screening result.

**Flat draft**

> We evaluated performance on the combined test set and on external data.

**Illustrative revision**

> How well could we rank pneumonia risk without inspecting a single radiograph? On the combined MSH–NIH test set, ranking patients by their hospital's pneumonia prevalence alone yielded an AUC of 0.861 (95% CI 0.855–0.866). The two sites had very different rates of pneumonia. How much of the image model's performance would survive a change of hospital?

**Why it works.** A reader sees exactly how a high pooled score can arise before encountering the external evaluation. The number belongs to the site baseline. It cannot tell us which features the image model actually used.

**Try it.** Name the grouping variable, the outcome distribution and the evaluation split. In a language benchmark, the analogous question might concern the source publication. Report a source-only score only if that analysis exists. Otherwise describe the possible confound and leave the size of its effect unknown.
