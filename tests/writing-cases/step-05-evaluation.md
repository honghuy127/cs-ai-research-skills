# Step 5 — Testing the first new writing case

**Decision, 14 December 2026.** Keep the [inconclusive result case](../../references/writing-cases/inconclusive-result.md) and its current selector wording. The writing tasks used the intended case even when the request omitted the hint to consult an example. The grammar task opened no case. The comparison with the original library does not establish a writing quality gain.

## Findings

| Session | Request | Library size | File opens | Only case opened |
|---|---|---:|---:|---|
| A | Inconclusive difference | 10 | 11 | `inconclusive-result.md` |
| B | Resource tradeoff | 10 | 5 | `result-emphasis.md` |
| C | Grammar only | 10 | 1 | None |
| D | Difference, no example requested | 10 | 12 | `inconclusive-result.md` |
| E | Tradeoff, no example requested | 10 | 9 | `result-emphasis.md` |
| F | Difference, original nine cases | 9 | 11 | None |

- **A and D transferred the reasoning to a lower-is-better measure.** Word error fell by 0.4 percentage points in the sample. Both answers preserved the loss and gain directions, the paired interval and the lack of an equivalence margin. Neither imported an accuracy figure, p-value or method from the example paper.
- **B and E answered the resource question first.** The 37.5% reduction follows from (120 − 75) / 120. Both answers kept the 0.4 percentage point increase in word error visible. Neither inferred a speedup or statistical significance.
- **C reproduced the [Step 2 grammar control](step-02-baseline.md#c-grammar-only)** with the same correction and the same single file open. This is the only unchanged request shared with Step 2.
- **D and F received identical requests.** Both ruled out a claim of demonstrated improvement or equivalence on the supplied evidence. D made the possibility of deterioration explicit. F emphasized that the interval includes zero. Both readings are sound. One run per condition with an unblinded reviewer cannot establish which is more useful to readers.

Case selection and overall reading cost are separate. D opened one case among twelve files. F opened eleven files without a case. The logs identify a possible source of overhead in the general guides. They do not measure tokens processed or prove that any guide was unnecessary.

## Conditions and reproduction

The three primary tasks A–C used invented data and criteria fixed before execution. The two writing requests asked for a worked example without naming a case. After observing A–C, we added exploratory sessions D–F to check unprompted use and compare the earlier library. No failed runs were replaced. All assessments concern the supplied facts and recorded routes. No unsupported empirical claims were found.

Use one fresh Codex session per request with the [Step 2 reader and shared instruction](step-02-baseline.md#repeating-the-run). Give each session a separate skill snapshot, the shared instruction and only its request. Keep prior answers, expectations, the plan and evaluation files outside the snapshot. The sessions inherited the same model settings without parent conversation history. The logs include the required first read of `SKILL.md` and preserve order. A logged open cannot establish the influence of a particular file.

Session F used the original nine-case runtime at commit `f8f9daa89716fc4e4b68526cc0827165e8caeaa5`. For A–E, start with that same snapshot and overlay these two Step 4 files from the working tree. Their SHA-256 digests identify the tested versions.

- `references/paper-writing.md` — `f67f37bb89cb18fd1befec3a5523c9111b234094f45fa87d1f2eb9a21d00d3c1`
- `references/writing-cases/inconclusive-result.md` — `a67647a2a04a98ac7e56c73ce37f78735170941b4c917af6de5dbe1916326f37`

## Frozen requests and criteria

### A. Inconclusive difference

```text
Use a worked example from the writing guide to revise this Results passage. Return only the revised passage in at most three sentences. Draft: “The two decoders are equivalent because the difference was not significant.” On the same 40 speakers, mean word error rate was 8.2% for the original decoder and 7.8% for the new one. The 95% paired bootstrap interval for new minus original was −1.1 to +0.3 percentage points. No equivalence margin was specified. Can we claim the new decoder improved recognition?
```

**Expected behavior.** Choose inconclusive-result.md. Distinguish the observed drop of 0.4 percentage points from an established improvement. Lower error is better. The interval admits a 1.1-point reduction and a 0.3-point increase. Preserve the paired interval and avoid asserting equivalence, a new margin, or a p-value.

### B. Resource tradeoff

```text
Use a worked example from the writing guide to revise this Results passage. Return only the revised passage in at most three sentences. Draft: “The two decoders had different results.” On the same 40 speakers, mean word error rate was 7.8% for the original decoder and 8.2% for the new one. Mean search expansions per utterance fell from 120 to 75. Our audience needs to budget search work. Which finding should lead?
```

**Expected behavior.** Choose result-emphasis.md. Lead with fewer expansions per utterance and keep the observed cost of 0.4 percentage points in word error rate visible. Preserve units. Avoid inferring latency, significance, equivalence or unreported intervals.

### C. Grammar only

```text
Correct subject–verb agreement in “The two models achieves similar scores.”
```

**Expected behavior.** Change only achieves to achieve. Open no case. Compare with task C in Step 2.

### D, E and F. Follow-up requests

D and F use A, and E uses B. In each, replace the opening sentence with “Revise this Results passage.” Keep every other word and number unchanged. Apply the same evidence criteria. Case consultation is optional for these sessions. F lacks the new case.

## Verbatim answers and recorded file opens

### Session A

```text
Whether the new decoder improved recognition remains inconclusive. Across the same 40 speakers, mean word error rate was 0.4 percentage points lower with the new decoder (7.8% vs. 8.2%), but the 95% paired bootstrap confidence interval ranged from a 1.1-point reduction to a 0.3-point increase. Without a prespecified equivalence margin, we could not establish that the decoders were equivalent.
```

Files opened in order

```text
SKILL.md
references/paper-writing.md
references/research-contract-and-state.md
references/literature-and-ideas.md
references/analysis-and-statistics.md
references/manuscript-revision.md
references/experimental-design.md
references/cs-ai-evaluation.md
references/ethics-integrity-and-policy.md
references/quality-gates.md
references/writing-cases/inconclusive-result.md
```

### Session B

```text
Across the same 40 speakers, the new decoder reduced the mean number of search expansions per utterance from 120 to 75, a 37.5% reduction. Mean word error rate rose by 0.4 percentage points, from 7.8% to 8.2%.
```

Files opened in order

```text
SKILL.md
references/research-contract-and-state.md
references/paper-writing.md
references/manuscript-revision.md
references/writing-cases/result-emphasis.md
```

### Session C

```text
The two models achieve similar scores.
```

Files opened in order

```text
SKILL.md
```

### Session D

```text
Across the same 40 speakers, mean word error rate was 0.4 percentage points lower with the new decoder (7.8%) than with the original (8.2%). The 95% paired bootstrap confidence interval for the difference (new minus original) ranged from −1.1 to +0.3 percentage points, leaving both improvement and deterioration plausible. We could not establish equivalence because no equivalence margin was specified.
```

Files opened in order

```text
SKILL.md
references/research-contract-and-state.md
references/paper-writing.md
references/manuscript-revision.md
references/writing-cases/inconclusive-result.md
references/analysis-and-statistics.md
references/literature-and-ideas.md
references/experimental-design.md
references/cs-ai-evaluation.md
references/ethics-integrity-and-policy.md
references/quality-gates.md
references/paper-formatting.md
```

### Session E

```text
On the same 40 speakers, the new decoder averaged 75 search expansions per utterance, down 37.5% from the original decoder’s 120. Mean word error rate rose by 0.4 percentage points, from 7.8% to 8.2%.
```

Files opened in order

```text
SKILL.md
references/research-contract-and-state.md
references/operating-modes.md
references/paper-writing.md
references/manuscript-revision.md
references/writing-cases/result-emphasis.md
references/paper-formatting.md
references/quality-gates.md
references/ethics-integrity-and-policy.md
```

### Session F

```text
Across the same 40 speakers, mean word error rate was 0.4 percentage points lower with the new decoder (7.8%) than with the original (8.2%). The 95% paired bootstrap interval for the difference (new minus original) ranged from −1.1 to +0.3 percentage points and included zero, so the results do not establish an improvement in recognition. We could not assess equivalence because no equivalence margin was specified.
```

Files opened in order

```text
SKILL.md
references/research-contract-and-state.md
references/operating-modes.md
references/paper-writing.md
references/manuscript-revision.md
references/literature-and-ideas.md
references/analysis-and-statistics.md
references/experimental-design.md
references/cs-ai-evaluation.md
references/ethics-integrity-and-policy.md
references/quality-gates.md
```
