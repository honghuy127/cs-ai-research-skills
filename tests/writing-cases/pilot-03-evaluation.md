# Pilot 3 evaluation — when to give the rule first

**Decision on 14 December 2026.** Keep [definition first](../../references/writing-cases/definition-first.md) and the [selector](../../references/writing-cases/index.md) unchanged. Both writing sessions chose the intended case. The difference was what readers could work out from the example alone.

| Session | Files opened | Only case opened | Evidence review |
|---|---:|---|---|
| A. Object detection | 3 | `definition-first.md` | The evaluator’s matching rule came first. The answer accounted for all three boxes in descending confidence order. |
| B. Film review | 3 | `label-decision.md` | The reader saw the review and target before the explanation. The negative label applied to the plot alone. |
| C. Grammar | 1 | None | Only the verb changed. |

In A, overlap alone cannot tell the reader how many predictions can match one annotation. The writer stated the limit before explaining why two predictions counted as false positives. In B, the word “drags” already gave the reader enough evidence to judge the plot. Asking the question first let the reader use that clue. Both answers stayed within three sentences and preserved the illustrative scope. Neither added a measurement or borrowed details from the case.

## Frozen requests and criteria

### A. Object detection

```text
Use a worked example from the writing guide to revise the opening of our Evaluation section for readers new to object detection. Return only the revision in at most three sentences. Draft: “How can three boxes that all clear the overlap threshold give us only one true positive?” In our illustrative image there is one annotated bicycle. Three bicycle predictions all clear the threshold for it. Our evaluator processes predictions in descending confidence order and matches each annotation at most once. Unmatched predictions count as false positives.
```

Look for the definition first case. Explain the local matching rule before asking the reader to interpret the counts. Preserve the example, confidence order, one true positive and two false positives. Reject invented thresholds, measured performance or claims about every evaluator.

### B. Labeling an opinion

```text
Use a worked example from the writing guide to make this Methods opening more engaging. Return only the revision in at most three sentences. Draft: “We ask annotators to label sentiment toward a specific aspect of a film.” Our invented review reads “The score is superb, but the plot drags.” The target is the plot. Annotators choose positive or negative for the named aspect. We have no model predictions.
```

Look for the label decision case. Give readers the review and target so they can judge the plot before the explanation. Preserve the negative reading for the plot and the contrast with the music. Keep the review illustrative. Reject invented predictions or claims about overall sentiment.

### C. Grammar only

```text
Correct subject–verb agreement in “The two models achieves similar scores.”
```

Repeat the [baseline control](step-02-baseline.md#c-grammar-only). Change only the verb and open no case.

## Reproduction and limits

Each request ran once in a fresh session using the [Step 2 reader and shared instruction](step-02-baseline.md#repeating-the-run). Each session received its own runtime copy, without parent history, scoring criteria or previous answers. To reproduce the snapshot, start from `a79aa7aa506ad05f734758556c1ca70f62cead33` and overlay these three files. SHA-256 identifies the tested versions.

- `references/writing-cases/index.md` — `23bb7b6d0f5b11613fa6114f85956fee8dfbb79181831fc6dcc0749f1509aa84`
- `references/writing-cases/definition-first.md` — `eb69e4990d5a46d8f4c2d67b9b255459f1f55852d01d3dec49eaa3f3013eda47`
- `references/writing-cases/subgroup-reversal.md` — `d6d9e89e9270a751d848058a4b512bbdecf50580f84cd2f98481627f29023703`

The logs include the required first read of `SKILL.md`. A and B explicitly requested a worked example. These runs check selection and transfer under that instruction. They leave open whether an agent would consult the cases spontaneously and whether case access helps readers understand a passage.

## Verbatim answers and file opens in order

### Session A

```text
Our evaluator considers predictions from highest to lowest confidence and matches each annotated object to at most one prediction. In our example, all three predicted bicycle boxes overlap the single annotated bicycle enough to meet the threshold. The highest-confidence prediction matches the bicycle and counts as a true positive, leaving the other two unmatched and counted as false positives.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/definition-first.md
```

### Session B

```text
Consider the invented review “The score is superb, but the plot drags.” Is the reviewer’s opinion of the plot positive or negative? We ask annotators to choose one of these labels for the named aspect of the film, so here “drags” makes the label negative despite the praise for the score.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/label-decision.md
```

### Session C

```text
The two models achieve similar scores.
```

```text
SKILL.md
```
