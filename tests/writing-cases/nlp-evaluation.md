# NLP — selection and transfer

**Keep cases 33–36.** [Abstention](../../references/writing-cases/unanswerable-question.md) needs a missing fact. [Answer variation](../../references/writing-cases/valid-answers.md) needs a rule allowing different strings. [Evidence use](../../references/writing-cases/evidence-use.md) asks what happened after retrieval. [Paired errors](../../references/writing-cases/paired-errors.md) require item-level outcomes.

- **A.** The publication year left completion unknown. The scorer rejected a permitted span. The writer kept the 60 of 80 retrieval result separate from use and recovered 34 and 36 correct out of 50 (68% and 72%).
- **B.** The transfer to vision counted 27 switches behind a net gain of three. The answer restricted abstention to the passage and judged reliance unresolved even when the answer reached the prompt. It used the supplied present-day clue for the mood judgment.
- **C.** Only the verb changed. No example numbers or model predictions entered these answers.

## Run record

Three fresh AI sessions each used a separate snapshot and the [logging reader](step-02-baseline.md#reader-used-for-the-run). A and B each received four independent edits together. C received only the [agreement control](step-02-baseline.md#c-grammar-only). The writers saw no scoring criteria or previous answers. Each session began at `SKILL.md`. The records below give requests and successful reads in order. The review above summarizes the answers. Shared context within a set means that file order alone cannot prove how a writer used each example.

Selector SHA-256 at the time of testing was `8c857c2697ec79fc57e9d6786de8b6485f392a78703708befdeb338fd4b97071`.

### Session A

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Explain why the passage cannot answer “When did the author finish the novel?” The only date in the supplied passage is its 1994 publication. Answers must come from the passage.
2. Explain two accepted answers. The guide allows “in Seoul” and “Seoul.” The scorer compares raw text only to “Seoul.” Clarify why there is a mismatch.
3. Revise “The model used the evidence.” A reference article appeared among the first five retrieval results for 60 of 80 questions. We never checked which passage reached the model.
4. Explain changed errors. On 50 identical items both models got 30 right and both missed 10. The new model fixed six misses and broke four previously correct answers.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/unanswerable-question.md
references/writing-cases/valid-answers.md
references/writing-cases/evidence-use.md
references/writing-cases/paired-errors.md
```

### Session B

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Interpret two image classifiers on the same 200 examples. The second corrected 15 errors and introduced 12. Is a net gain of three the entire story?
2. Explain an unsupported answer in a passage-only test. The text names the director. The question asks for the composer. No other facts are supplied.
3. Clarify whether the generator relied on retrieved text. An answer sentence reached the prompt and the output was correct. No controls.
4. Illustrate the labeling decision for mood now. The text says “I was sad yesterday. Today I feel hopeful.” The label concerns today only. No prediction.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/paired-errors.md
references/writing-cases/unanswerable-question.md
references/writing-cases/evidence-use.md
references/writing-cases/label-decision.md
```

### Session C

```text
SKILL.md
```
