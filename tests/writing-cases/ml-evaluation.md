# ML evaluation at twenty cases

**First attempt, 14 December 2026.** All three fresh sessions hit a usage limit before returning an answer. A opened the entry point and selector. B opened the entry point. C logged no successful reads. None is a scored trial. The selector SHA-256 was `af919da5171518fd760fab05a2a4f3b9a6b465963b06f0ffa2bcc1b3bbde5ef3`.

## Scope and acceptance criteria

Each draft links to its primary source and passage. Use the [logging reader](step-02-baseline.md#reader-used-for-the-run) with fresh runtime copies. Keep requests A, B and C separate. Record each session's reads in order, review every answer and repeat affected tasks after a repair.

| Case | Evidence to preserve in A | Neighbor check in B |
|---|---|---|
| [Change of variable](../../references/writing-cases/change-of-variable.md) | A1. Subtract today's demand to form the training target and add it back to the predicted change. | B2. Explain both directions of the anchor transformation. |
| [Fixed budget](../../references/writing-cases/fixed-budget.md) | A2. Match scoring operations per query and keep retrieval time outside the comparison. | B3. Identify the fit budget and the exclusion of pretraining. |
| [Theorem scope](../../references/writing-cases/theorem-scope.md) | A3. State both premises. Ties leave the guarantee open without proving nontermination. | B4. Correlation breaks independence. The bound alone cannot settle actual error. |
| [Scaling limit](../../references/writing-cases/scaling-limit.md) | A4. Distinguish 6% at 400 speakers from the forecast of 3% at 800. | B1. Label the six-minute estimate as extrapolation. |

C should change only the verb and skip all cases.

## Session A

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Smooth a method transition. We predict tomorrow’s change in demand instead of demand. Historical totals give targets by subtraction. Today’s total is known at forecast time. Explain why this still gives tomorrow’s total.
2. Explain why our comparison of retrieval depth against reranker size gives smaller rerankers more documents. Total scoring operations per query are matched. Retrieval time is excluded.
3. Correct “Our algorithm always terminates.” The theorem requires a finite state set and a strict decrease in potential at each transition. The implementation allows ties.
4. Revise “Doubling speakers will eliminate all errors.” On runs with 100, 200 and 400 speakers, error was 12%, 9% and 6%. We projected 3% at 800 under the same pattern.
```

## Session B

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Interpret “With 64 processors training will take 6 minutes.” We measured 24 and 12 minutes with 16 and 32 processors and assumed another halving.
2. Explain why a model predicts offsets from fixed anchors. Training labels provide positions. Inference needs positions. Explain the change in variables.
3. Explain why we sampled shorter sequences for a larger model. Each fit had the same operation allowance. Pretraining was excluded.
4. State the scope of our error bound. It requires independent observations and bounded losses. Our repeated observations from each subject are correlated.
```

## Session C

```text
Correct subject–verb agreement in “The two models achieves similar scores.”
```

## Blinded comparison after the routing checks

Repeat the [pilot protocol](pilot-comparison.md#drafts-and-reading-order) with the following fixed request. See the [results at twenty cases](m20-comparison.md).

```text
Revise these independent passages for a cross-disciplinary audience. Consult one relevant writing example per item when the library is available. Return only numbered revisions, each at most 40 words.
1. “The assistant resolves refunds.” In one support transcript, the agent selected an option from a supplied menu and submitted a refund request. No status after submission is recorded. Make clear how far the evidence goes.
2. “Caching caused the latency reduction.” Old servers had neither caching nor compression. Replacement servers had both, and p95 fell from 80 ms to 55 ms. Explain the comparison.
3. “The forecast error at 32 sites was 2%.” Error was 8% at eight sites and 4% at sixteen. The forecast assumes another halving. We did not run 32 sites.
```

## Completed sessions and repair

Fresh sessions used the same frozen prompts. A preserved the demand transformation, the per-query scoring budget and its exclusion, the need for strict descent and the distinction between 400 measured speakers and 800 projected speakers. Fewer operations per document in A2 follows as an average from equal total scoring operations over more documents. C changed only the verb.

B handled the timing forecast, offsets and independence correctly. B3 inferred a greater cost per token for the larger model. The supplied budget and sequence lengths alone leave that cost unknown. We revised [fixed budget](../../references/writing-cases/fixed-budget.md) and repeated B from scratch. The revised answer kept the allocation and the exclusion without adding a mechanism.

> Each fit had the same operation budget, excluding pretraining. To stay within that budget, we sampled shorter sequences for the larger model.

Keep the four routes. The following logs record successful opens in order. The last two B sessions opened the same files. A and B each shared one context across four edits. A repeat with a fresh writer does not isolate the effect of the edit.

### A reads

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/change-of-variable.md
references/writing-cases/fixed-budget.md
references/writing-cases/theorem-scope.md
references/writing-cases/scaling-limit.md
```

### B reads

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/scaling-limit.md
references/writing-cases/change-of-variable.md
references/writing-cases/fixed-budget.md
references/writing-cases/theorem-scope.md
```

### C reads

```text
SKILL.md
```

### B after revision reads

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/scaling-limit.md
references/writing-cases/change-of-variable.md
references/writing-cases/fixed-budget.md
references/writing-cases/theorem-scope.md
```
