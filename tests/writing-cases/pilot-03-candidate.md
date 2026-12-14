# Pilot 3 candidate review — when the reader needs a definition first

**Decision on 14 December 2026.** Accept for drafting as case 12. The [selector](../../references/writing-cases/index.md) listed eleven cases at review.

**Reader’s question.** If 49% of training examples have a long answer and 36% have a short answer, what share have an answer of either kind?

## Source and scope

Kwiatkowski et al., [Natural Questions: A Benchmark for Question Answering Research](https://aclanthology.org/Q19-1026/), *Transactions of the Association for Computational Linguistics* 7 (2019), pp. 453–466. Checked the [journal version](https://doi.org/10.1162/tacl_a_00276) against the saved text for collection entry `SRC-J-NLP-01`.

| Location in the journal PDF | Evidence |
|---|---|
| [Introduction, pp. 453–454](https://aclanthology.org/Q19-1026.pdf#page=2) | Each question and Wikipedia page receives two answer fields. If the long answer is absent, the short answer must also be absent. |
| [Figure 2, p. 456](https://aclanthology.org/Q19-1026.pdf#page=4) | The annotation paths use the entire training set as the denominator. |
| [Sections 3.2–3.3, p. 457](https://aclanthology.org/Q19-1026.pdf#page=5) | A long answer identifies a page element containing enough information to answer the question. Only then can the annotator supply a short answer, using one or more spans within that element or a yes/no value. A long answer can stand alone. |

The paper reports long answers for 49% of examples and short answers for 36%. **The share with either is 49%.** The 36% already fall within the 49%. Adding the rates would count every example with a short answer twice. The reported 51% with neither field filled provides a cross-check. These are annotation frequencies. A page can contain relevant information spread across elements and still lack an eligible long answer.

## Why the order matters

The opening question above is our editorial test. The authors explain the dependency in the introduction before reporting the rates. In ordinary usage, “long” and “short” sound like alternative lengths of a single response. A reader who sees only the two percentages has no way to infer how much the groups overlap. Giving the dependency first makes the arithmetic immediate.

The [writing guide](../../references/paper-writing.md#find-the-question-that-organizes-the-paper) already encourages a direct definition when it exposes the problem. The [label decision case](../../references/writing-cases/label-decision.md) lets readers try a judgment because the example itself supplies the decisive clue. Here a reader needs a convention established by the authors. The [data source case](../../references/writing-cases/data-source.md) asks whether source composition could explain performance. Here the question concerns which records enter two counts.

**Drafting boundary.** Use a counterexample to the advice to open with a puzzle. Ask what a reader could infer before seeing the definition. If two plausible conventions yield different answers from identical observations, state the smallest rule that resolves the ambiguity. If the passage already supplies that rule, let the reader use it. Keep the illustration separate from the authors’ prose.
