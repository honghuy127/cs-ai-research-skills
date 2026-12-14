# Vision — selection and transfer

**Keep cases 25–28.** The [prompt](../../references/writing-cases/ambiguous-prompt.md) sets possible targets, the [view](../../references/writing-cases/matched-view.md) determines comparability and the [crop](../../references/writing-cases/crop-coverage.md) bounds visible evidence. The [plot](../../references/writing-cases/diagnostic-plot.md) selects an existing measurement that distinguishes predictions. The crop example is an editorial transfer from a paper about border context. It makes no claim about a failure in that paper.

- **A.** The writer left intent open, matched the rail views, located the omitted gap and used training error to test the proposed better fit. The visual comparisons stayed local.
- **B.** The writer located the missing line and respected the whole-vehicle rule even though the click was ambiguous. For audio, it recognized that unequal color ranges defeated a brightness comparison. It limited the broken handles to the displayed frame.
- **C.** Only the verb changed. No example facts, quantitative claims or unsupported causes entered the answers.

## Run record

Three fresh AI sessions each used a separate snapshot and the [logging reader](step-02-baseline.md#reader-used-for-the-run). A and B each received four independent edits together. C received only the [agreement control](step-02-baseline.md#c-grammar-only). The writers saw no scoring criteria or previous answers. Each session began at `SKILL.md`. The records below give requests and successful reads in order. The review above summarizes the answers. Shared context within a set means that file order alone cannot prove how a writer used each example.

Selector SHA-256 at the time of testing was `84e9fddd3fcdb94a3fbe4b1130ea07d1b98876c2a0bfd950998f4766c12ec0a0`.

### Session A

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Explain a low overlap example. A click on a jacket could select jacket or wearer. The mask outlines the jacket, the reference the wearer. Either object is allowed. No intent labels.
2. Revise “A renders rails better than B.” Different camera poses can change overlap. Here both renders use identical pose and scale. In this frame two rails merge in B only.
3. Correct “All lanes are intact.” Inset shows unbroken center markings. Full frame shows a gap in the lane at the left image edge. Cause unknown.
4. Choose the informative plot for a training discussion. The larger model has higher held-out error. Better training fit would predict lower training error, but its training error is higher too.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/ambiguous-prompt.md
references/writing-cases/matched-view.md
references/writing-cases/crop-coverage.md
references/writing-cases/diagnostic-plot.md
```

### Session B

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. A single ablation caption needs a location. Panel A shows a narrow line at top right. B loses it after smoothing. No full test results.
2. Explain whether a single reference identifies an error. A point sits on a car window. The task explicitly requires the whole vehicle. Output covers just the window.
3. Compare two spectra for an audio audience. Panels use the same utterance and time interval but different color ranges. Can brightness alone establish stronger energy?
4. Explain how selection affects this impression. A detail shows complete handles. The overview shows two broken handles outside it. No counts across other frames.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/visual-detail.md
references/writing-cases/ambiguous-prompt.md
references/writing-cases/matched-view.md
references/writing-cases/crop-coverage.md
```

### Session C

```text
SKILL.md
```
