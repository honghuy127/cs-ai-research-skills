# What reached the model?

[Retrieval-Augmented Generation, §4.4](https://arxiv.org/pdf/2005.11401#page=7) compares retrieved article titles with FEVER evidence annotations.

**Illustrative revision**

> For 90% of the evaluated claims, at least one of the ten highest-ranked documents came from an article in the evidence annotations. The match was at the article level. It leaves open whether the retrieved text included the decisive sentence or whether that sentence affected the prediction.

**Why it works.** The reader knows exactly what the overlap measures. Even a correct prediction beside a relevant document could reflect information already available to the model.

**Try it.** Trace the evidence from the retrieval list to the supplied context and then to the output. Which transition was actually checked? If a study varied the evidence while holding other inputs fixed, report the observed response to that change. Leave reliance open when only retrieval was measured.
