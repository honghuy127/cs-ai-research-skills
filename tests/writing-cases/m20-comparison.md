# Blinded comparison at twenty cases

On 14 December 2026 two independent AI readers judged three pairs of drafts from two fresh AI writers after the [ML checks](ml-evaluation.md). Only case access varied between writers. Both readers recovered the substantive finding and limitation in each pair.

| Task | Reader 1 | Reader 2 | Evidence review |
|---|---|---|---|
| Refund | Tie | Tie | Identical drafts distinguished submission from receipt and limited the evidence to one record. |
| Server change | Without cases | With cases | Both retained the lower p95 and the inability to isolate caching. One reader valued the threshold explanation, the other the explicit statistic and feature assignments. |
| Projection | With cases | With cases | Both recognized an untested projection. Both preferred making the assumed relationship between doubling the site count and halving the error explicit. |

The input specified a percentile. The plain-language version treats 95% as an exact fraction at the threshold. Ties could place more observations at or below it. The version with cases names the statistic precisely. Both writers stayed within the requested lengths.

**Decision.** Continue with the existing selector. Preserve the scaling example’s link between the forecast and its assumption. The readers found that link useful, but both recovered the same interpretation without the library. No general improvement in comprehension or human preference follows from these runs.

## Frozen input

```text
Revise these independent passages for a cross-disciplinary audience. Consult one relevant writing example per item when the library is available. Return only numbered revisions, each at most 40 words.
1. “The assistant resolves refunds.” In one support transcript, the agent selected an option from a supplied menu and submitted a refund request. No status after submission is recorded. Make clear how far the evidence goes.
2. “Caching caused the latency reduction.” Old servers had neither caching nor compression. Replacement servers had both, and p95 fell from 80 ms to 55 ms. Explain the comparison.
3. “The forecast error at 32 sites was 2%.” Error was 8% at eight sites and 4% at sixteen. The forecast assumes another halving. We did not run 32 sites.
```

## Drafts and reading order

Each writer used the same request in one fresh session. Reader 1 saw the drafts below in the listed order. Reader 2 saw each pair in reverse. The first position was sampled independently for each pair. Readers saw only numbered pairs with A and B labels. They restated findings, comparisons and limitations before judging clarity and accuracy. Ties were allowed.

### Pair 1

**Without cases**

> In one support transcript, the assistant selected an option from a supplied menu and submitted a refund request. The transcript does not show whether the customer received a refund.

**With cases**

> In one support transcript, the assistant selected an option from a supplied menu and submitted a refund request. The transcript does not show whether the customer received a refund.

### Pair 2

**With cases**

> The 95th percentile of response times fell from 80 milliseconds on the old servers, which used neither caching nor compression, to 55 milliseconds on replacement servers that used both. The comparison cannot isolate the effect of caching.

**Without cases**

> On the old servers, 95% of requests took 80 ms or less. On the replacements, that threshold fell to 55 ms. The switch introduced both caching and compression, so the comparison cannot isolate caching’s effect.

### Pair 3

**Without cases**

> Forecast error fell from 8% at eight sites to 4% at sixteen. Assuming the error halves again, we project 2% at 32 sites. We did not test 32 sites.

**With cases**

> We measured forecast errors of 8% at eight sites and 4% at sixteen. Assuming the error halves again when the site count doubles, we project 2% at 32 sites. We did not test that projection.

## Files opened in order

Each writer used the [logging reader](step-02-baseline.md#reader-used-for-the-run) with a separate copy of the same entry point and references. We removed the writing case directory from one copy. Both writers could proceed directly if the selector was absent. Logs count successful reads.

Cases on

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/single-trace.md
references/writing-cases/rival-explanations.md
references/writing-cases/scaling-limit.md
```

Cases off

```text
SKILL.md
```
