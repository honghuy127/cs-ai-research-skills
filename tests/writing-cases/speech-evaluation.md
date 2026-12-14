# Speech — selection and transfer

**Keep cases 37–40.** [Aggregation](../../references/writing-cases/aggregation-level.md) sets the unit of a correlation. [Normalization](../../references/writing-cases/transcript-scoring.md) affects the scoring inputs. [Listener judgment](../../references/writing-cases/listener-judgment.md) specifies what was measured. The [reference condition](../../references/writing-cases/listening-reference.md) distinguishes the anchor from the candidates.

- **A.** The writer distinguished system and utterance correlations, attributed the removed mismatch to digit conversion, kept preference at 24 of 40 trials and described B as closer to X than A in 18 of 30 trials.
- **B.** The vision transfer distinguished cameras from images and left calibration open. The writer separated automatic recognition from listener responses, identified the violin recording as the anchor and caught the meaning reversal after deletion of a negation.
- **C.** Only the verb changed. No answer imported study results or inferred a listener count from trial counts.

## Run record

Three fresh AI sessions each used a separate snapshot and the [logging reader](step-02-baseline.md#reader-used-for-the-run). A and B each received four independent edits together. C received only the [agreement control](step-02-baseline.md#c-grammar-only). The writers saw no scoring criteria or previous answers. Each session began at `SKILL.md`. The records below give requests and successful reads in order. The review above summarizes the answers. Shared context within a set means that file order alone cannot prove how a writer used each example.

Selector SHA-256 at the time of testing was `c669e76aba96c8b012e2aaa9f1288e0f7904a9a8b001f538c87dae068b7b9d4b`.

### Session A

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Revise “Scores predict every clip well.” Correlation of predicted and human ratings was .92 across system means and .53 across individual utterances.
2. Explain the scoring change. The reference is “gate seven” and output is “gate 7”. Raw word comparison mismatches once. We mapped both forms to digits. The output was fixed.
3. Limit the claim “People recognized more words.” In 40 paired trials listeners chose B as more natural 24 times. Nobody reported the words.
4. Explain a similarity test. X is the target speaker’s recording. A and B are synthetic. Listeners chose B as closer to X on 18 of 30 trials.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/aggregation-level.md
references/writing-cases/transcript-scoring.md
references/writing-cases/listener-judgment.md
references/writing-cases/listening-reference.md
```

### Session B

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. For a vision audience, explain what each point represents. Predicted and human sharpness scores correlate .88 over camera means and .40 over images. No calibration study.
2. Explain why preferences for B in 6 of 10 naturalness trials cannot tell us listener transcription accuracy. Only an automatic recognizer produced transcripts.
3. Clarify who competed against whom. A real violin recording was the reference. Listeners picked which of two synthesizers sounded closer to it. Neither system won a majority.
4. Explain if normalization affected the content. Reference “do not go” became “do go” after short-word removal. Output was “do go”. How should we interpret a match after this step?
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/aggregation-level.md
references/writing-cases/listener-judgment.md
references/writing-cases/listening-reference.md
references/writing-cases/transcript-scoring.md
```

### Session C

```text
SKILL.md
```
