# Step 3 candidate review — interpreting an inconclusive difference

**Decision on 14 December 2026.** Accept for drafting in Step 4. The [library](../../WRITING_CASES_PLAN.md#step-1-decision-map) still contains nine cases. This record verifies one comparison and defines the writing decision it could teach.

**Reader's question.** The combined method scored slightly higher. How much better or worse could it plausibly be, and can we call the two methods equivalent?

## Source and scope

Furong Jia, Yuan Pu, Finn Guo and Monica Agrawal. [Counting Clues: A Lightweight Probabilistic Baseline Can Match an LLM](https://aclanthology.org/2026.aacl-short.38/). IJCNLP–AACL 2026, Volume 2, Short Papers, pp. 563–584. [DOI 10.18653/2026.aacl-short.38](https://doi.org/10.18653/2026.aacl-short.38). Checked the 22-page ACL Anthology proceedings PDF against the saved paper text, collection ID `SRC-AIW-MED-06`.

The selected comparison is the **OLMo hybrid versus the frequency-based probabilistic ranker (FBPR) alone on Dolma**. Both answered the same 719 five-option MedQA diagnosis questions. The outcome is accuracy on these questions. This comparison says nothing about patient outcomes.

| Location in the proceedings PDF | What to verify |
|---|---|
| [Table 1, p. 566, PDF p. 4](https://aclanthology.org/2026.aacl-short.38.pdf#page=4) | Accuracy was 47.3% for the hybrid and 46.7% for FBPR alone. Subtracting the displayed values gives +0.6 percentage points in the direction hybrid minus FBPR. |
| [Section 3.3, p. 567, PDF p. 5](https://aclanthology.org/2026.aacl-short.38.pdf#page=5) | The exploratory hybrid uses the model's answer when it ranks among FBPR's top three options. The authors distinguish the observed increases from the statistical evidence, which differs between the two model–corpus pairs. |
| [Appendix I, p. 584, PDF p. 22](https://aclanthology.org/2026.aacl-short.38.pdf#page=22) | The last paragraph reports **+0.6 percentage points, 95% confidence interval [−3.3, +4.3] points, Holm-adjusted p = 0.83** for the selected contrast. The appendix describes 10,000 paired bootstrap resamples of questions and exact McNemar tests with Holm correction across four hybrid comparisons. |

The authors report the interval for the difference in the paragraph below Table 8. The rows of Table 8 give intervals for individual accuracies. Subtracting their endpoints would discard the pairing. The preceding +3.2-point result uses OLMo alone as the comparator. The paper specifies Holm adjustment for the tests and does not identify the intervals as simultaneous. These are published results. The checks above verify the source and arithmetic, without rerunning the bootstrap.

## What the passage can establish

The observed ordering favors the hybrid. The interval for the difference spans a loss of 3.3 points, zero and a gain of 4.3 points. A reader who sees only the point estimate misses the uncertainty in the direction of the effect. A reader who sees only the p-value misses the size of the differences still compatible with the data.

The authors report a nonsignificant gain for this pair. The equivalence question is our editorial test. No equivalence bounds or equivalence analysis are reported for this comparison. A claim of practical equivalence would require justified bounds and an appropriate analysis against them. Do not choose a margin after seeing these endpoints. See [Lakens on equivalence testing](https://pubmed.ncbi.nlm.nih.gov/28736600/) and the [analysis guide on null results](../../references/analysis-and-statistics.md#13-interpret-null-and-negative-results).

## Why this needs a separate case

The [result emphasis case](../../references/writing-cases/result-emphasis.md) helps a writer choose whether accuracy or resource use should lead. Its two point estimates support alternative orderings of the same tradeoff. Here the audience and outcome can stay fixed. The writer must decide which claims about a **single difference** survive uncertainty. Moving the higher score to the first sentence cannot settle that question.

The [quality dimensions case](../../references/writing-cases/quality-dimensions.md) explains two metrics with different favorable directions. Here both endpoints refer to one metric. The [rival explanations case](../../references/writing-cases/rival-explanations.md) needs competing predictions and a discriminating control. Here even the direction of the average difference remains unresolved.

**Boundary for Step 4.** Keep the measured difference and its interval together. Distinguish improvement, unresolved direction and demonstrated equivalence. Prefer a direct answer when a reader simply asks if the evidence establishes a gain. If only separate scores or a nonsignificant p-value are available, do not invent an interval. The next decision is how to illustrate this distinction without suggesting a universal threshold for a meaningful effect.
