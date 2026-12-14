# Pilot 2 candidate review — a subgroup reversal in the abstract

**Decision on 14 December 2026.** Accept for drafting as case 11. The [selector](../../references/writing-cases/index.md) listed ten cases at the time of review.

**Reader’s question.** If I care about translation from high-resource languages, does the overall ranking still hold?

## Source and arithmetic

Radford et al., [Robust Speech Recognition via Large-Scale Weak Supervision](https://proceedings.mlr.press/v202/radford23a.html), ICML 2023, PMLR 202, pp. 28492–28518. Checked the proceedings version against the saved text for collection entry `SRC-SPEECH-10`.

[Section 3.5 and Table 3, PDF p. 7](https://proceedings.mlr.press/v202/radford23a/radford23a.pdf#page=7) compare speech translation into English on CoVoST 2. Higher BLEU is better. Each difference below subtracts Maestro’s displayed score from zero-shot Whisper’s score.

| Source languages by training data available in CoVoST 2 | Directions | Whisper | Maestro | Difference in BLEU |
|---|---:|---:|---:|---:|
| All | 21 | 29.1 | 25.2 | +3.9 |
| High-resource | 4 | 36.2 | 38.2 | −2.0 |
| Mid-resource | 5 | 32.6 | 31.3 | +1.3 |
| Low-resource | 12 | 25.2 | 18.4 | +6.8 |

The paper’s prose gives a 6.7-point low-resource gain over **mSLAM**. Keeping Maestro as the comparator throughout gives 6.8 points. [Chen et al., Table 3, PDF p. 4](https://arxiv.org/pdf/2204.03409#page=4) confirm Maestro’s overall 25.2. The subgroup scores come from Radford et al.

The 21 Whisper large-v2 scores in [Table 13, PDF p. 25](https://proceedings.mlr.press/v202/radford23a/radford23a.pdf#page=25) average 29.06 BLEU, which rounds to 29.1. The [language groups in Babu et al., §3.2.1, PDF p. 6](https://arxiv.org/pdf/2111.09296#page=6) explain why the three group means carry different weights. Twelve of the 21 translation directions belong to the low-resource group.

## What changes in the abstract

The overall lead holds. A reader choosing between systems for the high-resource group would see the opposite ordering. The authors make that exception explicit in the caption and discussion. Their [multitask abstract](https://proceedings.mlr.press/v202/radford23a.html) makes no specific claim about this comparison.

Our editorial exercise assumes a translation abstract that leads with this benchmark. Under a tight word limit, cut the other two winning margins first. Keep the overall lead beside the named group where Whisper trails. A broad abstract that omits this comparison need not list its subgroups.

These are observed group means. They do not establish the ranking for every language, statistical significance or a cause for the reversal. The systems used different training data.

## Why a separate case helps

The [results guidance](../../references/paper-writing.md#results) asks writers to carry consequential exceptions into the abstract. This case shows how to decide which exception matters. Remove it and ask whether a reader could apply the overall ranking to a group where it reverses.

[Result emphasis](../../references/writing-cases/result-emphasis.md) and [quality dimensions](../../references/writing-cases/quality-dimensions.md) weigh two outcomes. Here the outcome and comparator stay fixed. [Data source](../../references/writing-cases/data-source.md) asks what could explain a pooled score. We can limit the claim before we know the cause. [Inconclusive result](../../references/writing-cases/inconclusive-result.md) concerns uncertainty in one difference. Here two observed differences have opposite signs.
