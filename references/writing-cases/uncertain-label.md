# Where did the uncertain cases go?

[CheXpert, Binary Mapping, p. 4](https://arxiv.org/pdf/1901.07031#page=4) evaluates different ways of assigning training targets to uncertain observations.

**Illustrative revision**

> Consider a report that leaves the presence of an effusion uncertain. In one training run, the image contributes to the negative class for that finding. In another, it contributes to the positive class. The report stays the same. What changes is the target used to train the classifier.

**Why it works.** Following one record through both policies separates the annotation from the researcher’s decision about its use. Neither assignment resolves the underlying clinical uncertainty.

**Try it.** Pick one finding and name the original label, the transformation and the stage at which it applies. Distinguish an uncertain mention from an unmentioned finding. Check the evaluation reference separately before implying the training rule also governs scoring.
