# Pilot 2 evaluation — keeping a reversal in a short abstract

**Decision on 14 December 2026.** Keep the [subgroup reversal case](../../references/writing-cases/subgroup-reversal.md) and [selector](../../references/writing-cases/index.md) unchanged. The vision task transferred the comparison from a higher-is-better translation score to a lower-is-better error rate.

| Session | Files opened | Only case opened | Evidence review |
|---|---:|---|---|
| A. Vision, 30 words | 3 | `subgroup-reversal.md` | All three comparisons fit in 28 words. The answer corrected the claim of a consistent gain. |
| B. Search work | 3 | `result-emphasis.md` | The answer led with 37.5% fewer expansions and retained the 0.4 percentage point increase in word error. |
| C. Grammar | 1 | None | Only the verb changed. |
| D. Vision, one subgroup | 3 | `subgroup-reversal.md` | The 18-word answer kept the nighttime loss and cut the daylight gain. |

D tested the choice that A left open. Daylight and nighttime error both changed by four percentage points in absolute terms. Magnitude alone could not identify which group mattered. Only the nighttime result reversed the overall ranking. D reported the new classifier first in both comparisons and kept the baseline clear. No answer introduced unsupported results or details from the example papers.

## Frozen requests and criteria

The three planned tasks used invented observations. B and C repeat the [Step 5 controls](step-05-evaluation.md#frozen-requests-and-criteria). We added D after seeing A and fixed its criteria before running it.

### A. Vision abstract

```text
Use a worked example from the writing guide. Replace this abstract sentence in at most 30 words for readers choosing an image classifier for both day and night. Return only the revision. Draft: “The new classifier consistently outperformed the baseline.” On the same test images, the baseline and new classifier had error rates of 9% and 7% overall, 8% and 4% in daylight, and 12% and 16% at night.
```

Look for the subgroup reversal case. Preserve the overall drop in error and the increase at night with the same baseline. The daylight gain can be cut. Check units, direction and word count. Reject invented explanations, significance claims and facts imported from the example.

### B. Resource tradeoff

```text
Use a worked example from the writing guide to revise this Results passage. Return only the revised passage in at most three sentences. Draft: “The two decoders had different results.” On the same 40 speakers, mean word error rate was 7.8% for the original decoder and 8.2% for the new one. Mean search expansions per utterance fell from 120 to 75. Our audience needs to budget search work. Which finding should lead?
```

Look for the result emphasis case. Lead with search work per utterance and preserve the increase in word error rate. Do not infer latency or significance.

### C. Grammar only

```text
Correct subject–verb agreement in “The two models achieves similar scores.”
```

Change only the verb and open no case.

### D. Follow-up after A

The first revision fit all three comparisons into 28 words. To test what the writer cuts, repeat A in a fresh session with room for only one subgroup. Keep the same criteria and check that the revision uses at most 20 words and omits daylight.

```text
Use a worked example from the writing guide. Replace this abstract sentence in at most 20 words for readers choosing an image classifier for both day and night. Include the overall result and just one subgroup. Return only the revision. Draft: “The new classifier consistently outperformed the baseline.” On the same test images, the baseline and new classifier had error rates of 9% and 7% overall, 8% and 4% in daylight, and 12% and 16% at night.
```

## Reproduction

Use the [Step 2 reader and shared instruction](step-02-baseline.md#repeating-the-run) with one fresh session per request. Each session received a separate copy of the runtime without parent history, scoring criteria or previous answers. Start from `a79aa7aa506ad05f734758556c1ca70f62cead33` and overlay the two files below. SHA-256 identifies the versions tested.

- `references/writing-cases/index.md` — `5d3b521e4668bbbe240a41a9cc21ad0b1c67f98ec2d839e891e0b4d359dce5f6`
- `references/writing-cases/subgroup-reversal.md` — `d6d9e89e9270a751d848058a4b512bbdecf50580f84cd2f98481627f29023703`

The reader logged successful opens in order, including the required entry point. The writing requests explicitly asked for an example. One run per request with no blinded comparison can check routing and evidence fidelity. It cannot establish spontaneous case use or an improvement in writing quality.

## Verbatim answers and file opens in order

### Session A

```text
The new classifier halved the baseline error rate in daylight (8% to 4%) but raised it at night (12% to 16%). Overall error fell from 9% to 7%.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/subgroup-reversal.md
```

### Session B

```text
On the same 40 speakers, the new decoder averaged 75 search expansions per utterance, 37.5% fewer than the original decoder’s 120. Mean word error rate rose by 0.4 percentage points, from 7.8% to 8.2%.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/result-emphasis.md
```

### Session C

```text
The two models achieve similar scores.
```

```text
SKILL.md
```

### Session D

```text
The new classifier misclassified 7% of images overall versus the baseline’s 9%, but 16% versus 12% at night.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/subgroup-reversal.md
```
