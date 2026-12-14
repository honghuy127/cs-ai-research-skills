# Scientific writing case library

Writers can open the [selector](../../references/writing-cases/index.md) when an example would help. This plan is for maintainers. All forty planned cases have been tested. Add another only when a recurring reader question lacks a useful example.

## Progress

- **Original nine.** The [decision map](#step-1-decision-map) and [baseline](step-02-baseline.md) record the first routing tests.
- **Tenth case.** The [candidate review](step-03-candidate.md), [six trials](step-05-evaluation.md) and [context replays](passage-context.md) document the first addition and the shorter route for local edits.
- **Pilot.** See [subgroup reversal](pilot-02-candidate.md) and its [transfer test](pilot-02-evaluation.md), then [definition first](pilot-03-candidate.md) and its [transfer test](pilot-03-evaluation.md).
- **Blinded readings.** Compare the [pilot](pilot-comparison.md), [twenty-case](m20-comparison.md) and [forty-case](m40-comparison.md) records. The AI readers sometimes preferred drafts written with examples. The studies leave the benefit to human readers open.
- **Maintenance.** The [December review](#december-review) checked the workflow and condensed the selector. Test the next change against ordinary requests as well as explicit requests for examples.

## Completed batches

| Batch | Writing decisions | Review record |
|---|---|---|
| Pilot | 1. [Interpret an inconclusive interval](../../references/writing-cases/inconclusive-result.md). 2. [Keep a subgroup reversal visible in an abstract](../../references/writing-cases/subgroup-reversal.md). 3. [Decide when a direct definition beats a puzzle](../../references/writing-cases/definition-first.md). | [Blinded comparison and repair](pilot-comparison.md) complete. |
| CS–AI | [Single episode](../../references/writing-cases/single-trace.md), [environment change](../../references/writing-cases/environment-change.md), [evaluator scope](../../references/writing-cases/evaluator-scope.md), [recurring failure](../../references/writing-cases/failure-recurrence.md) | [Tested](ai-evaluation.md) with an audio transfer and a grammar control. |
| ML | [Change of variable](../../references/writing-cases/change-of-variable.md), [fixed budget](../../references/writing-cases/fixed-budget.md), [theorem scope](../../references/writing-cases/theorem-scope.md), [scaling limit](../../references/writing-cases/scaling-limit.md) | [Fixed-budget repair and replay](ml-evaluation.md) complete. |
| Security and privacy | [Information flow](../../references/writing-cases/information-flow.md), [Privacy unit](../../references/writing-cases/privacy-unit.md), [Study role](../../references/writing-cases/study-role.md), [Policy and practice](../../references/writing-cases/policy-practice.md) | [Evaluation](privacy-evaluation.md). Kept reported practice distinct from verified behavior. |
| Vision | [Ambiguous prompt](../../references/writing-cases/ambiguous-prompt.md), [Matched view](../../references/writing-cases/matched-view.md), [Crop coverage](../../references/writing-cases/crop-coverage.md), [Diagnostic plot](../../references/writing-cases/diagnostic-plot.md) | [Evaluation](vision-evaluation.md). Transferred the view comparison to audio spectra. |
| Medical data | [Uncertain label](../../references/writing-cases/uncertain-label.md), [Patient denominator](../../references/writing-cases/patient-denominator.md), [Simulated dialogue](../../references/writing-cases/simulated-dialogue.md), [Clinical utility](../../references/writing-cases/clinical-utility.md) | [Evaluation](medical-evaluation.md). Distinguished records from people and detection from benefit. |
| NLP | [Missing answer](../../references/writing-cases/unanswerable-question.md), [Valid variants](../../references/writing-cases/valid-answers.md), [Evidence use](../../references/writing-cases/evidence-use.md), [Paired errors](../../references/writing-cases/paired-errors.md) | [Evaluation](nlp-evaluation.md). Checked evidence availability and transfers to images. |
| Speech | [Aggregation level](../../references/writing-cases/aggregation-level.md), [Transcript scoring](../../references/writing-cases/transcript-scoring.md), [Listener judgment](../../references/writing-cases/listener-judgment.md), [Listening reference](../../references/writing-cases/listening-reference.md) | [Evaluation](speech-evaluation.md). Separated system means, word scoring, votes and references. |

## Evaluation protocol

### Selection and transfer

Use the [logging reader](step-02-baseline.md#reader-used-for-the-run) with separate runtime copies and fresh sessions. Give the writer only the task and access to the skill, starting with `SKILL.md`. Keep expected answers, scores and previous trials out of view. In the seven field batches, A and B each contain four edits sharing one context. C repeats the [agreement control](step-02-baseline.md#c-grammar-only). Logs show successful opens in order. They cannot assign a particular answer to a file or establish how much it influenced the draft. Field records summarize the answers.

### Blinded comparisons

Use identical frozen input, model and instructions in two fresh sessions. Remove the case directory from one runtime and let both writers proceed if the selector is absent. Hide the conditions and source material from two independent readers. Randomize the first position separately for each pair. Reader 1 sees the listed order, reader 2 the reverse. Ask for the finding, decisive comparison and main limitation before judging clarity. Allow ties. Compare both drafts to the frozen evidence separately. Record errors and conflicting judgments. Keep failures when repeating a trial.

### Reproduction limits

The [baseline](step-02-baseline.md#run-conditions) uses `f8f9daa`. [PR #35](https://github.com/honghuy127/cs-ai-research-skills/pull/35) was squash-merged as `fb979df`. A fresh clone of `main` may lack the two earlier commits. From a clone whose `origin` points to the upstream repository, fetch the PR history and inspect both snapshots without switching branches.

```bash
git fetch origin refs/pull/35/head
git show a79aa7a:SKILL.md
git show f78ebd2:references/writing-cases/index.md
```

Use `a79aa7a` for the compact ten-case workflow and `f78ebd2` for the forty-case library before cleanup. For a replay, extract the full tree at the chosen commit into an empty directory with `git archive <commit> | tar -x -C <directory>`. Give the writer only the runtime files described in the trial.

Intermediate edits and the random draws were not all saved as separate artifacts. The recorded pair order permits replay, but a digest alone cannot restore a missing draft. Do not assume a current link still points to the version tested.

## Single-case procedure

1. **Identify the decision.** Write the reader's question and the mistake a draft could make. Search the selector for a case that already fixes it.
2. **Check the source.** Start with the existing paper collection when available. Record a direct primary link, version and section, page, figure or table. Verify the surrounding passage and any numbers used. Keep private notes and unpublished material out of the public skill.
3. **Choose a teaching format.** A positive example explains why a passage works. A negative example diagnoses a concrete failure. A comparison shows two defensible choices from identical evidence. A counterexample shows when a useful move would mislead. Use the format that best exposes the decision.
4. **Write one independent file** in `references/writing-cases/`. Name it for the decision. Aim for a short page with the evidence, an original illustration, the reason it works, a transfer question and a limit. Mark invented examples and editorial rewrites explicitly. Never attribute a flaw to AI from a writing-assistance disclosure.
5. **Test selection and transfer.** Add one link under the reader's question in the [case selector](../../references/writing-cases/index.md). Try a direct match, a nearby alternative and an unrelated edit in fresh contexts. Record the files opened, unsupported additions and whether the answer addresses the question. If the case fails, revise the selector or the example and repeat the failed task.
6. **Review and integrate.** Run the [repository checks](../../README.md#testing). Inspect the diff for copied prose, evidence changes and unrelated files. Link the case and outcome in the batch table. Keep the runtime instructions independent of the development log.

## Evaluation and stopping rules

Repeat the blinded comparison after substantial changes. A smoother draft fails if it changes a fact or drops a consequential limitation. If routing repeatedly fails, examples leak into unrelated drafts or readers gain no useful understanding, repair or combine cases before expanding. Beyond forty, test at most five new decisions per batch. Keep only additions that address a demonstrated need.

## December review

The 13–14 December 2026 changes since `9139a20` touched 69 paths. We checked the [entry point](../../SKILL.md) against the earlier workflow, [outline](../../assets/paper-outline.md) and [quality gates](../../references/quality-gates.md). The revised instructions clarify who directs each step, which contribution sets the rubric, when Markdown needs GitHub guidance and when paper or artifact review requires a policy check. We also corrected the unit of the [hospital baseline](../../references/writing-cases/data-source.md) and made the four [paired counts](../../references/writing-cases/paired-errors.md) explicit.

**Selection.** Two fresh AI sessions used the same entry point with different selectors. Each session requested one example per edit. Both opened the same six cases in order. The three pairs shared facts but asked different questions.

| Shared facts | First decision | Second decision |
|---|---|---|
| A diner praises the food but criticizes the service | Try the food label | Explain why two spans are valid |
| A ridge disappears after smoothing and another break lies outside the inset | Locate the change | Limit the claim to the crop |
| A recorded violin and two synthetic versions | Interpret listener votes | Identify the reference |

**Optional use.** Repeating the [short edits](step-05-evaluation.md) opened the interval and tradeoff cases. The grammar control alone opened only `SKILL.md`. So did the [four unprompted edits](m40-comparison.md#reading-cost-and-optional-use). One replay correctly separated each tagger's total from their overlap but inferred that comprehension had never been tested. The prompt only ruled out transcripts. We clarified the distinction between missing reports and missing tests. A fresh session opened only `SKILL.md`, retained the separate totals and left comprehension open.

**Workflow checks.** In separate synthetic trials, writers declined to bootstrap an interval from two means, qualified a speed claim with nine slower queries, kept a pilot provisional pending missing outputs and checked policy before accepting confidential review material.

**Reading cost.** Against `f78ebd2`, the [full-file estimate](passage-context.md#method-and-limits) for the entry point rose from 1,501 to 1,557 tokens. The selector fell from 1,058 to 682. With one median case (212 tokens), the total fell from 2,771 to 2,451. These checks measure file size and observed choices in a few AI sessions. They leave human comprehension and typical usage open.

## Step 1 decision map

Start with the sentence the reader needs to understand. In a segmentation paper, a method paragraph might explain why a decoder needs fine spatial information. A caption might instead point to the thin branch that disappears in panel B. Both discuss skip connections, but only the second claim can be checked by inspecting that image alone.

The links lead to the nine existing cases. The nearest alternatives are editorial judgments to test in later sessions. When evidence is missing, narrow the sentence or leave the question open.

| Case and reader question | Evidence the writer needs | Closest alternative | When the advice fails |
|---|---|---|---|
| [Design choice](../../references/writing-cases/design-choice.md) · What problem remains after the simpler step? | A documented requirement, a situation where the simpler step falls short and an explanation of how the added component addresses it. | Visual detail | The component was added for convenience. A story about a failed prototype would invent a research history. |
| [Visual detail](../../references/writing-cases/visual-detail.md) · Where can I see the difference the caption describes? | Comparable panels, the change made in each condition and a feature visible at publication size. | Design choice | One selected crop shows a failure. It cannot establish how frequently that failure occurs. |
| [Behavior sequence](../../references/writing-cases/behavior-sequence.md) · What changed the options available at the next step? | An ordered trace or documented training stages, with the observation that changed the available actions. | User intent | Examples from unrelated runs have no established order. Joining them into a learning trajectory invents chronology. |
| [User intent](../../references/writing-cases/user-intent.md) · What supports the claim about what the person wanted? | A recorded event and evidence of preference tied to that situation, distinguishing a later report from a choice made at the time. | Behavior sequence | A click log alone cannot establish that the person understood or approved the action. |
| [Rival explanations](../../references/writing-cases/rival-explanations.md) · Which outcome would favor one account over the other? | Two plausible accounts, their differing predictions and a comparison showing what changed and what stayed fixed. | Data source | Both accounts predict the observed result. The control cannot distinguish them. |
| [Data source](../../references/writing-cases/data-source.md) · Could the mix of sources account for the pooled score? | Source groups, outcome rates and split definitions. Report how well source alone predicts the outcome only if a source-only baseline was evaluated. | Rival explanations | A strong source-only baseline can arise even if the model ignores source identity. It cannot establish which features the model used. |
| [Label decision](../../references/writing-cases/label-decision.md) · Which reading of the input determines the accepted answer? | An input, plausible readings and the task or annotation rule specifying what counts as correct. | User intent | The guide accepts multiple answers. Forcing one label would turn a valid reading into an apparent error. |
| [Quality dimensions](../../references/writing-cases/quality-dimensions.md) · Why can one change help one property and hurt another? | Two defined measures, their favorable directions, reference conditions and aggregation units for the same comparison. | Result emphasis | The scores come from different cohorts or interventions. Their directions alone cannot establish a tradeoff. |
| [Result emphasis](../../references/writing-cases/result-emphasis.md) · Which finding should lead for this reader? | The audience's decision, the relevant comparator, both outcomes, units and any reported uncertainty. | Quality dimensions | The reader asks which individual predictions changed. Reordering aggregate scores cannot answer that question. |

### Choosing between neighboring cases

1. **Design choice or visual detail.** Use design choice to explain why a component addresses a requirement, and visual detail to show where removing it changes a particular image.
2. **Behavior sequence or user intent.** Use behavior sequence to reconstruct what happened next, and user intent to assess whether a claim about someone's preference has support.
3. **Rival explanations or data source.** Use rival explanations when a control tests competing predictions, and data source when the first obstacle is understanding how group composition could inflate the pooled score.
4. **Label decision or user intent.** Use label decision to explain how an annotator should classify a request, and user intent to ask whether that label captures what the person actually wanted.
5. **Quality dimensions or result emphasis.** Use quality dimensions when the reader needs to understand why two falling scores can mean a gain and a loss, and result emphasis once the meanings are clear and the reader needs to weigh that tradeoff.

## Baseline tasks

The [original three requests, expected behavior, responses and logs](step-02-baseline.md#run-conditions) are preserved together.
