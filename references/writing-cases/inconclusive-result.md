# Does the higher score establish a gain?

[Counting Clues, Appendix I, p. 584](https://aclanthology.org/2026.aacl-short.38.pdf#page=22) compares an OLMo hybrid with the frequency-based ranker (FBPR) alone on Dolma. The last paragraph gives the interval for their difference. Table 8 gives separate intervals for each method.

**Illustrative overreach**

> The hybrid and the ranker performed equally well because the difference was statistically nonsignificant.

**Direct answer for a reader asking whether to claim improvement**

> The evidence for a gain is inconclusive. On the same 719 MedQA diagnosis questions, the hybrid scored 47.3% and the ranker 46.7%. The estimated advantage of 0.6 percentage points had a 95% paired bootstrap confidence interval ranging from a 3.3-point loss to a 4.3-point gain.

**Why it works.** The reader already knows the question. Answering it first makes the interval the reason for caution. Naming a loss and a gain shows what the observed ordering leaves unresolved.

**Try it.** Which outcomes would change the reader’s decision? Check the subtraction order and interpret both endpoints in the original units. If only separate scores or a p-value are available, leave the interval unknown. To claim practical equivalence, look for justified bounds specified in advance and an analysis that establishes equivalence within them.
