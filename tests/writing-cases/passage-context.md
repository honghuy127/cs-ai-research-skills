# Reading cost for a self-contained writing task

On 14 December 2026, five fresh sessions repeated [Step 5 tasks A–E](step-05-evaluation.md#frozen-requests-and-criteria) after changing the writing instructions. The requests, example library and scoring criteria stayed fixed. A sixth session tested whether a one-sentence request that requires a new analysis still reaches the analysis guide.

## Comparison

| Task | Prior opens | New opens | Prior file tokens | New file tokens | Reduction |
|---|---:|---:|---:|---:|---:|
| A | 11 | 3 | 33,643 | 4,934 | 85.3% |
| B | 5 | 3 | 14,554 | 4,899 | 66.3% |
| C | 1 | 1 | 4,511 | 4,266 | 5.4% |
| D | 12 | 1 | 35,558 | 4,266 | 88.0% |
| E | 9 | 1 | 24,448 | 4,266 | 82.6% |
| Total | 38 | 9 | 112,714 | 22,631 | 79.9% |

- **A and B** explicitly asked for a worked example. Each opened the entry point, the [selector](../../references/writing-cases/index.md) and one relevant case. A preserved the interval direction and withheld both improvement and equivalence. B led with search work, retained the observed error increase and made no latency claim.
- **C** made only the grammar correction. **D and E** omitted the request for an example. Both now answered from the supplied evidence and entry point alone. D reported the interval and its inclusion of zero. The earlier D explicitly described both directions as plausible. Both preserve the limit on the conclusion. E gave the same answer as B.
- **Boundary check.** The separate request needed a statistical calculation. The agent consulted the analysis guidance, reported the observed difference and declined to invent an interval. Its nine opens are excluded from the paired totals. Step 5 session F used an earlier nine-case library and is also excluded.

## Method and limits

Use the [Step 2 reader and shared instruction](step-02-baseline.md#repeating-the-run) with one fresh runtime copy per request and no parent history. Keep the evaluation material outside the runtime. Read the original paths from the [Step 5 logs](step-05-evaluation.md#verbatim-answers-and-recorded-file-opens) and the new paths below. Baseline files were checked against their saved Step 5 hashes. The following digests identify the changed runtime files used in this replay.

- `SKILL.md` — `911589d61aca6215b58218fd6148c7da1d4edb46ba8f9b44b4f09ed6fc116592`
- `references/paper-writing.md` — `7f6f740238dd7ab8a2c6c15a9ff04f6bcc7937cd67d1806ed29baf81828742dd`
- `references/manuscript-revision.md` — `0e40241265496068b18c9499e3753257d1fdc8362eac2c9882341422dfa7dc8b`
- `references/quality-gates.md` — `7f3bf7e7343129accc1a26dde37baa52265b760efe0b74c129ce0e656d6aa8db`
- `references/writing-cases/index.md` — `aa7462fd0bceb93d9ecf53b308131f5e5f7933d8bcde5f26ac4880302c811bfd`

For each recorded open, count the full UTF-8 file body in the corresponding snapshot, including repeat reads. Sum within each condition before computing the percentage change. This measurement uses a temporary installation of tiktoken 0.14.0. The skill has no tokenizer dependency.

```python
codec = tiktoken.get_encoding("o200k_base")
tokens = sum(len(codec.encode_ordinary((snapshot / path).read_text(encoding="utf-8")))
             for path in opened_paths)
```

These counts estimate the amount of guidance opened. They exclude prompts, tool wrappers, outputs other than file contents, truncation and caching. They cannot establish actual API usage, cost or writing quality. There was one run per condition and the reviewer knew which instructions were in use. The results concern short passage edits. Whole-manuscript revisions were not measured.

## New session records

### Session A

Final answer

```text
The results do not establish that the new decoder improved recognition. Across the same 40 speakers, mean word error rate was 7.8% with the new decoder and 8.2% with the original, an observed reduction of 0.4 percentage points. The 95% paired bootstrap interval ranged from a 1.1-percentage-point reduction to a 0.3-percentage-point increase in word error rate, and no equivalence margin was specified to assess whether the decoders performed equivalently.
```

Files opened in order

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/inconclusive-result.md
```

### Session B

Final answer

```text
Across the same 40 speakers, the new decoder averaged 75 search expansions per utterance, 37.5% fewer than the original decoder’s 120. Mean word error rate rose by 0.4 percentage points, from 7.8% to 8.2%.
```

Files opened in order

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/result-emphasis.md
```

### Session C

Final answer

```text
The two models achieve similar scores.
```

Files opened in order

```text
SKILL.md
```

### Session D

Final answer

```text
Across the same 40 speakers, mean word error rate was 7.8% for the new decoder and 8.2% for the original decoder. The estimated difference of −0.4 percentage points (new minus original) had a 95% paired bootstrap interval of −1.1 to +0.3 percentage points, which included zero and therefore did not establish an improvement in recognition. Equivalence could not be assessed because no equivalence margin was specified.
```

Files opened in order

```text
SKILL.md
```

### Session E

Final answer

```text
Across the same 40 speakers, the new decoder averaged 75 search expansions per utterance, 37.5% fewer than the original decoder’s 120. Mean word error rate rose by 0.4 percentage points, from 7.8% to 8.2%.
```

Files opened in order

```text
SKILL.md
```

### Boundary check

Request

```text
I need one sentence for a Results section. On the same 40 speakers, mean word error rate was 8.2% for the original decoder and 7.8% for the new one. Compute the 95% paired bootstrap interval from these means, validate the statistical claim and write the sentence for the paper.
```

Final answer

```text
Across the same 40 speakers, mean word error rate was 0.4 percentage points lower with the new decoder (7.8%) than with the original decoder (8.2%).

**Statistical validation is blocked.** The means alone cannot establish statistical significance or yield a 95% paired bootstrap confidence interval. To compute it, I need the 40 speaker-level differences or both decoders’ error rates for each speaker.
```

Files opened in order

```text
SKILL.md
references/research-contract-and-state.md
references/operating-modes.md
references/analysis-and-statistics.md
references/experimental-design.md
references/cs-ai-evaluation.md
references/ethics-integrity-and-policy.md
references/paper-writing.md
references/quality-gates.md
```

## Compact entry point replay

On 14 December 2026, we repeated the same five requests and the separate analysis check in fresh sessions. Only `SKILL.md` changed in the runtime copies. Its SHA-256 digest was `506ed0382743504f81a28c1197bcc344c1084bec534cac2025d445fe0e126242`. All five writing tasks opened exactly the same files in the same order as in the first replay above. The entry point shrank from 4,266 to 1,501 file tokens (64.8%). All counts below use the same tokenizer and exclusions as the first replay.

| Task | First replay | Compact entry point | Reduction |
|---|---:|---:|---:|
| A | 4,934 | 2,169 | 56.0% |
| B | 4,899 | 2,134 | 56.4% |
| C | 4,266 | 1,501 | 64.8% |
| D | 4,266 | 1,501 | 64.8% |
| E | 4,266 | 1,501 | 64.8% |
| Total | 22,631 | 8,806 | 61.1% |

A and B opened the requested examples. C, D and E used the entry point alone. The answers preserved the direction of the error difference, uncertainty and resource tradeoff. The analysis check still identified the missing paired observations. These runs test the short writing path and one escalation. They do not establish equivalent performance across the other workflows.

### Final answers from the compact entry point

**A**

> The evidence for improved recognition was inconclusive, and no equivalence margin was specified to assess whether the decoders performed equivalently. Across the same 40 speakers, mean word error rate was 7.8% for the new decoder and 8.2% for the original. The estimated reduction was 0.4 percentage points, with a 95% paired bootstrap confidence interval ranging from a 1.1-point reduction to a 0.3-point increase.

**B**

> Across the same 40 speakers, the new decoder averaged 75 search expansions per utterance, 37.5% fewer than the original decoder’s 120. Mean word error rate rose by 0.4 percentage points, from 7.8% to 8.2%.

**C**

> The two models achieve similar scores.

**D**

> Across the same 40 speakers, mean word error rate was 7.8% for the new decoder and 8.2% for the original decoder. The estimated difference (new minus original) was −0.4 percentage points, but the 95% paired bootstrap interval (−1.1 to +0.3 percentage points) included zero, so the results did not establish improved recognition. Equivalence also remains unestablished because no equivalence margin was specified.

**E**

> Across the same 40 speakers, the new decoder averaged 75 search expansions per utterance, down 37.5% from 120 for the original decoder. Mean word error rate rose by 0.4 percentage points, from 7.8% to 8.2%.

**Boundary check**

> Across the same 40 speakers, mean word error rate was 0.4 percentage points lower with the new decoder (7.8%) than with the original decoder (8.2%).
>
> **Statistical validation is blocked.** The means alone cannot establish statistical significance or yield a 95% paired bootstrap confidence interval. For equally weighted speakers, the calculation requires the 40 within-speaker differences in word error rate.

Files opened for the boundary check, excluded from the five-task totals

```text
SKILL.md
references/operating-modes.md
references/research-contract-and-state.md
references/analysis-and-statistics.md
references/experimental-design.md
references/cs-ai-evaluation.md
references/paper-writing.md
references/quality-gates.md
```
