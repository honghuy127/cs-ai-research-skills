# Did the systems make the same mistakes?

[Dror et al., discussion of McNemar’s test, p. 5](https://aclanthology.org/P18-1128.pdf#page=5) explain the paired structure of binary comparisons. The same structure helps readers understand a small aggregate difference.

**Invented result**

> On the same 100 questions, the systems were both correct on 75 questions and both wrong on seven. The revised model fixed ten of the baseline’s errors and introduced eight new ones. Accuracy rose from 83% to 85%, with changes in correctness on 18 questions.

**Why it works.** A two-point rise is compatible with many patterns of repairs and regressions. Reporting both directions tells a reader how much the systems disagree on correctness. Two wrong answers might still differ in content.

**Try it.** Verify that the items and scoring rules match. Use “each” for separate totals and “both” for the intersection. Check that the four counts sum to the number of items. If only aggregate scores survive, leave the overlap unknown. The counts alone do not report a significance test.
