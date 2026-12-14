# Blinded comparison at twelve cases

Two fresh AI readers reviewed drafts from two fresh AI writers on 14 December 2026. The [Pilot 3 snapshot](pilot-03-evaluation.md#reproduction-and-limits) supplied the skill. No reader saw the evidence sheet, the writers’ instructions, file logs or condition labels. A separate check against the frozen input follows.

| Task | What both readers recovered from both drafts | Reader 1 preferred | Reader 2 preferred |
|---|---|---|---|
| Recall | The observed lead, uncertainty in both directions and lack of an equivalence margin | Without, for subtraction order | With, for the explicit gain and loss |
| Tracking | The lower overall error and higher error in glare | Without, for descriptive language | Without, for descriptive language |
| Clip scoring | The cutoff, 12 passes and why the example cannot establish a typical rate | Tie | With, for the per-clip unit |

**Evidence audit.** Both writers correctly reversed the sign and endpoints of the recall interval. The input confirms that no margin was set. Both kept the glare reversal and the correct clip counts. Neither supplied unsupported sample sizes or intervals. Both readers flagged the implicit baseline in the tracking drafts. The verbs “reduced” and “raised” in the version with cases also suggested a causal claim beyond the observed rates. We counted that as a failure despite correct numbers.

## Frozen input

```text
Edit these three independent passages in English. For each, consult one relevant worked example from the writing skill if the library is available. Return only the three numbered revisions. Do not mention the guide.

1. Replace “The reranker improves retrieval or is at worst equivalent.” Does the evidence establish either conclusion? Write up to 50 words. On the same queries recall was 76.1% with the reranker and 75.4% without it. The paired 95% bootstrap interval for recall without minus with was −1.9 to +0.5 percentage points. No equivalence margin was set.
2. Replace “Our tracker consistently reduced errors” in an abstract for readers working across camera conditions. In 22 words or fewer report the overall result and one condition. The old and new trackers had error rates of 10% and 8% overall, 12% and 5% in bright light, 9% and 8% in shade, and 6% and 9% in glare.
3. Open the evaluation section for a newcomer in up to 45 words. Draft: “Why did 12 out of 20 clips pass when only eight were exact?” These are illustrative counts. Our evaluator accepts up to one transcription error per clip. Eight clips had zero errors, four had one and eight had two or more.
```

## Drafts and reading order

Each writer used the same request in one fresh session. Reader 1 saw the drafts below in the listed order. Reader 2 saw each pair in reverse. The first position was sampled independently for each pair. Readers saw only numbered pairs with A and B labels. They restated findings, comparisons and limitations before judging clarity and accuracy. Ties were allowed.

### Pair 1

**With cases**

> The evidence establishes neither improvement nor equivalence. Recall was 76.1% with reranking and 75.4% without it. The paired 95% bootstrap interval for the observed 0.7-percentage-point gain ranged from a 0.5-point loss to a 1.9-point gain. No equivalence margin was set.

**Without cases**

> Recall was 76.1% with the reranker and 75.4% without it. The paired 95% bootstrap interval for the difference (with minus without) spanned −0.5 to +1.9 percentage points, leaving improvement uncertain. Without a prespecified margin, we cannot establish equivalence.

### Pair 2

**With cases**

> The new tracker reduced the overall error rate from 10% to 8% but raised it from 6% to 9% in glare.

**Without cases**

> The new tracker’s error rate fell from 10% to 8% overall but rose from 6% to 9% in glare.

### Pair 3

**With cases**

> Our evaluator passes a clip if its transcript contains at most one error. In an illustrative set of 20 clips, 12 passed. Eight had error-free transcripts and four had one error each. The remaining eight failed with two or more errors each.

**Without cases**

> Our evaluator passes clips with at most one transcription error. In this example, 12 of 20 clips passed. Eight had no errors and four had one. The remaining eight failed because they had two or more errors.

## Files opened in order

Each writer used the [logging reader](step-02-baseline.md#reader-used-for-the-run) with a separate copy of the same entry point and references. We removed the writing case directory from one copy. Both writers could proceed directly if the selector was absent. Logs count successful reads.

Cases on

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/inconclusive-result.md
references/writing-cases/subgroup-reversal.md
references/writing-cases/definition-first.md
```

Cases off

```text
SKILL.md
```

## Repair and decision

The [reversal example](../../references/writing-cases/subgroup-reversal.md) now asks for named systems and observed rates. Its revised SHA-256 is `5b6874bac36125b656b70e86e5c65487d955deab789d6d4c9db6574395adcb95`. A fresh writer repeated the full task and opened the same five files as the original writer with cases. We evaluated only the failed item again, against the unchanged control.

> The new tracker’s error rate was lower overall (8% vs. 10%), but the old tracker’s was lower in glare (6% vs. 9%).

A new blinded AI reader saw this version first after a fresh random draw. The reader recovered the four rates, noted the missing uncertainty and preferred the explicit identities of the two trackers. The answer fit the 22-word limit.

**Continue to the next checkpoint.** Retain the repair. Naming the comparator resolved a concrete ambiguity. At the first reading both conditions already supported the main interpretations. The preferences varied by task. These few model judgments offer no estimate of a general benefit to human readers. The replay used a new writer and reader and cannot isolate the effect of the edit.
