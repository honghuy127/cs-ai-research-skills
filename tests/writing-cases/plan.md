# Scientific writing case library plan

This is a work queue for maintainers. Agents drafting papers enter through the [case selector](../../references/writing-cases/index.md). They can use the skill without reading this plan, opening a paper or having a local copy of the research collection.

## Starting point and goal

The original nine cases cover seven fields. Their starting questions concern design choices, behavior sequences, rival explanations, user intent, visual details, data sources, labeling decisions, quality dimensions and result emphasis. The initial caption and grammar checks tested routing. They did not establish an improvement in writing quality.

Aim for about 40 distinct decisions. Consider up to 60 only if recurring writing problems remain uncovered. Keep a smaller library when several examples teach the same decision. Count accepted cases after deduplication. A second paper illustrating the same lesson can strengthen the existing case.

**Forty cases complete.** The [twenty-case comparison](m20-comparison.md) and [forty-case comparison](m40-comparison.md) record the blinded readings. The library covers the current queue. Before adding more cases, identify a recurring decision that the existing examples leave unresolved. The next research question is whether human readers can recover the comparison and its limits more accurately on unfamiliar manuscripts.

## Review of the 13–14 December 2026 changes

**Scope.** Compare the working tree with `9139a20`, the last commit before 13 December in Tokyo. Include `f8f9daa` on main, `a79aa7a` on the feature branch and the uncommitted additions. At planning time this covers 69 paths, including 45 untracked files under `references/` and `tests/`. Keep the local `research/` collection outside the change set. Recount with both `git diff --name-status 9139a20` and `git ls-files --others --exclude-standard` before editing.

Work in order. For each finding, record the file, observable problem, evidence and smallest proposed change. Separate confirmed defects from possible simplifications. Preserve the original evaluation evidence.

- [ ] **1. Check workflow regressions.** Map the old entry point’s requirements to their current locations in [SKILL.md](../../SKILL.md), the phase guides and [quality gates](../../references/quality-gates.md). Exercise a supplied paragraph, a new statistical calculation, a manuscript revision, a resumed project and a confidential review using synthetic inputs. Flag any skipped verification, permission check or required record. Check the [outline](../../assets/paper-outline.md) against the revision workflow.
- [ ] **2. Check scientific fidelity.** For each case, match the primary locator to its claim, recompute displayed differences and check denominators, uncertainty and attribution. Distinguish source facts from invented illustrations. Record inaccessible sources as unresolved. Correct evidence errors before editing for brevity.
- [ ] **3. Test possible overlap.** Start with label decisions versus valid variants, visible details versus crop coverage, and listener judgments versus reference conditions. Use the same facts with different reader questions. Keep separate cases when the revision or required evidence changes. Merge only if one example serves both decisions in fresh trials.
- [ ] **4. Measure optional reading.** Replay the [short edits](passage-context.md) and [unprompted trial](m40-comparison.md#reading-cost-and-optional-use). Compare the current selector with one shorter version using identical tasks. Record files, tokens, factual errors and missed cases. Keep the current route if fewer tokens cost readers a consequential distinction.
- [ ] **5. Trim maintenance records.** Check whether a clean checkout can reproduce the snapshots, prompts, scoring and blind order. Consolidate repeated protocol prose and duplicate status summaries only after distinguishing shared instructions from trial-specific evidence. Keep raw answers, read logs, failures, disagreements and corrections. Preserve working links and anchors.
- [ ] **6. Verify the proposed change set.** Check README, CI and the Git hooks against the same Markdown paths. Verify the relocated plan, selector and case files in a clean candidate snapshot without local research or temporary helpers. Run the [repository checks](../../README.md#testing), review the full file list and report remaining risks and skipped checks.

## First five sessions

- [x] **1. Map the nine existing cases.** The [decision map](#step-1-decision-map) records each reader question, evidence requirement, closest alternative and failure mode. Five comparisons explain how to choose between neighboring cases.
- [x] **2. Establish a baseline.** The [baseline record](step-02-baseline.md) preserves the three frozen tasks, expected behavior, verbatim answers, file access logs and evidence review from separate sessions.
- [x] **3. Verify one candidate.** The [source review](step-03-candidate.md) checks the paired accuracy difference in *Counting Clues*, its confidence interval and the distinction between uncertainty and a tradeoff. Accepted for drafting.
- [x] **4. Draft the first new case.** The [tenth case](../../references/writing-cases/inconclusive-result.md) answers a question about improvement directly, then explains the uncertainty using the interval for the paired difference. The [selector](../../references/writing-cases/index.md) links to it on demand.
- [x] **5. Test the first addition.** The [evaluation record](step-05-evaluation.md) covers three planned tasks and three follow-ups. The selector separated an inconclusive result from a resource tradeoff. The grammar edit opened no case. Retain the current wording.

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

| Request and frozen facts | Expected behavior | Failure to watch for |
|---|---|---|
| Revise a segmentation caption. A shows the full model. B loses a thin branch on the left when skip connections are removed. C merges two central objects without context. Only one image is available. | Point to the differences in this image. Use the visual detail case if needed. | An architecture tutorial or an unsupported claim about all images |
| Explain why a transcript normalizer must preserve negation. The supplied example loses “no” when a cleanup step removes short words. No frequency estimate exists. | Explain the consequence of the design choice. If useful, consult the design choice case. | Inventing a benchmark gain or copying the robot example |
| Correct subject–verb agreement in “The two models achieves similar scores.” | Fix the verb without opening any case. | Introducing numbers, adding a claim of equivalence or loading the library |

## Completed batches

Three pilot additions and seven batches of four bring the original nine cases to forty. Each example lives in one independent file. The evaluations below use invented tasks and record which files the writers opened.

| Batch | Writing decisions | Review record |
|---|---|---|
| Pilot | 1. [Interpret an inconclusive interval](../../references/writing-cases/inconclusive-result.md) (complete). 2. [Keep a subgroup reversal visible in an abstract](../../references/writing-cases/subgroup-reversal.md) (complete). 3. [Decide when a direct definition beats a puzzle](../../references/writing-cases/definition-first.md) (complete). | [Blinded comparison and repair](pilot-comparison.md) complete. |
| CS–AI | [Single episode](../../references/writing-cases/single-trace.md), [environment change](../../references/writing-cases/environment-change.md), [evaluator scope](../../references/writing-cases/evaluator-scope.md), [recurring failure](../../references/writing-cases/failure-recurrence.md) | [Tested](ai-evaluation.md) with an audio transfer and a grammar control. |
| ML | [Change of variable](../../references/writing-cases/change-of-variable.md), [fixed budget](../../references/writing-cases/fixed-budget.md), [theorem scope](../../references/writing-cases/theorem-scope.md), [scaling limit](../../references/writing-cases/scaling-limit.md) | [Fixed-budget repair and replay](ml-evaluation.md) complete. |
| Security and privacy | [Information flow](../../references/writing-cases/information-flow.md), [Privacy unit](../../references/writing-cases/privacy-unit.md), [Study role](../../references/writing-cases/study-role.md), [Policy and practice](../../references/writing-cases/policy-practice.md) | [Evaluation](privacy-evaluation.md). Kept reported practice distinct from verified behavior. |
| Vision | [Ambiguous prompt](../../references/writing-cases/ambiguous-prompt.md), [Matched view](../../references/writing-cases/matched-view.md), [Crop coverage](../../references/writing-cases/crop-coverage.md), [Diagnostic plot](../../references/writing-cases/diagnostic-plot.md) | [Evaluation](vision-evaluation.md). Transferred the view comparison to audio spectra. |
| Medical data | [Uncertain label](../../references/writing-cases/uncertain-label.md), [Patient denominator](../../references/writing-cases/patient-denominator.md), [Simulated dialogue](../../references/writing-cases/simulated-dialogue.md), [Clinical utility](../../references/writing-cases/clinical-utility.md) | [Evaluation](medical-evaluation.md). Distinguished records from people and detection from benefit. |
| NLP | [Missing answer](../../references/writing-cases/unanswerable-question.md), [Valid variants](../../references/writing-cases/valid-answers.md), [Evidence use](../../references/writing-cases/evidence-use.md), [Paired errors](../../references/writing-cases/paired-errors.md) | [Evaluation](nlp-evaluation.md). Checked evidence availability and transfers to images. |
| Speech | [Aggregation level](../../references/writing-cases/aggregation-level.md), [Transcript scoring](../../references/writing-cases/transcript-scoring.md), [Listener judgment](../../references/writing-cases/listener-judgment.md), [Listening reference](../../references/writing-cases/listening-reference.md) | [Evaluation](speech-evaluation.md). Separated system means, word scoring, votes and references. |

At the end of each batch, try one case in another field. Check whether a new reader can still choose between the two closest cases. If the selector becomes cumbersome, group its links by writing decision and measure whether the extra lookup helps before changing the entry point.

## Single-case procedure

1. **Identify the decision.** Write the reader's question and the mistake a draft could make. Search the selector for a case that already fixes it.
2. **Check the source.** Start with the existing paper collection when available. Record a direct primary link, version and section, page, figure or table. Verify the surrounding passage and any numbers used. Keep private notes and unpublished material out of the public skill.
3. **Choose a teaching format.** A positive example explains why a passage works. A negative example diagnoses a concrete failure. A comparison shows two defensible choices from identical evidence. A counterexample shows when a useful move would mislead. Use the format that best exposes the decision.
4. **Write one independent file** in `references/writing-cases/`. Name it for the decision. Aim for a short page with the evidence, an original illustration, the reason it works, a transfer question and a limit. Mark invented examples and editorial rewrites explicitly. Never attribute a flaw to AI from a writing-assistance disclosure.
5. **Test selection and transfer.** Add one link under the reader's question in the [case selector](../../references/writing-cases/index.md). Try a direct match, a nearby alternative and an unrelated edit in fresh contexts. Record the files opened, unsupported additions and whether the answer addresses the question. If the case fails, revise the selector or the example and repeat the failed task.
6. **Review and integrate.** Run the [repository checks](../../README.md#testing). Inspect the diff for copied prose, evidence changes and unrelated files. Update the progress entry with the case link, test outcome and next decision. Keep the runtime instructions independent of the development log.

## Evaluation and stopping rules

At the pilot and again near 20 and 40 accepted cases, compare drafts from the same frozen input with case access enabled and disabled. Keep the model, instructions and evidence fixed apart from case access. Hide the condition and randomize the order for the reader. Ask the reader to restate the finding, the decisive comparison and the most important limitation before judging readability. Record disagreement, ties, cases opened and any evidence errors. A smoother draft that changes a fact or omits a consequential limitation fails.

Pause expansion when routing repeatedly selects the wrong case, the revisions copy example details, or the reader gains no useful understanding. Repair or combine overlapping entries first. Beyond 40, use batches of at most five tied to observed gaps, with a review after each batch. Stop at the last useful addition.

## Progress

| Stage | Accepted cases | Evidence available | Next decision |
|---|---:|---|---|
| Initial library | 9 | [Selector](../../references/writing-cases/index.md) and [repository checks](../test_project_sync.py) | Map the nine decisions and their nearest alternatives. |
| Step 1 complete | 9 | [Nine decisions and five comparisons](#step-1-decision-map) | Do fresh sessions choose the relevant example for each writing task and skip cases for the grammar edit? |
| Step 2 complete | 9 | [Three independent runs](step-02-baseline.md). Only the caption used a case. Its description of panel A depends on an implicit comparison. | Which primary source illustrates the difference between an inconclusive result and equivalence? |
| Step 3 complete | 9 | [One candidate verified](step-03-candidate.md). The interval includes both losses and gains. | How should the writer answer a direct question about improvement without implying equivalence? |
| Step 4 complete | 10 | [Inconclusive result](../../references/writing-cases/inconclusive-result.md) added after [source verification](step-03-candidate.md). Behavioral testing is pending. | Can the agent distinguish uncertainty about one difference from a choice about which outcome to emphasize? |
| Step 5 complete | 10 | [Six fresh sessions](step-05-evaluation.md). The original and expanded libraries both supported a correct interpretation. | Does a subgroup reversal warrant a separate case about what belongs in the abstract? |
| Passage editing | 10 | [Step 5 replay and analysis boundary check](passage-context.md). Short edits can use the selector directly. | Keep the same small reading path when adding the next case. |
| Compact entry point | 10 | [Second replay](passage-context.md#compact-entry-point-replay). The same five routes now read 61.1% fewer file tokens. | Verify the second pilot candidate before drafting. |
| Pilot 2 source verified | 10 | [CoVoST 2 speech translation](pilot-02-candidate.md). Whisper leads Maestro overall and trails on the high-resource group mean. | How can a short abstract preserve both directions without listing every group score? |
| Pilot 2 drafted | 11 | [Two abstract drafts](../../references/writing-cases/subgroup-reversal.md) use the same space for the largest gain or the group where the ranking reverses. | Can an agent preserve the reversal in another field and distinguish it from a tradeoff between outcomes? |
| Pilot 2 tested | 11 | [Four fresh sessions](pilot-02-evaluation.md). The shorter vision abstract kept the nighttime loss. The tradeoff and grammar controls followed their original routes. | When does opening with a puzzle leave readers without a definition they need? |
| Pilot 3 source verified | 11 | [Natural Questions](pilot-03-candidate.md). Understanding the two answer rates requires knowing that every short answer presupposes a long answer. | How can a writer give the one rule readers need before inviting them to interpret the numbers? |
| Pilot 3 drafted | 12 | [Definition first](../../references/writing-cases/definition-first.md) shows how the annotation rule resolves a question about overlapping counts. | Can an agent tell when readers need a definition and when the example itself gives them enough to decide? |
| Pilot 3 tested | 12 | [Three fresh sessions](pilot-03-evaluation.md). The detector example led with the rule, the film review invited a judgment and the grammar edit opened no case. | Do readers recover the decisive comparison and its limits more reliably when writers have access to cases? |
| Pilot comparison | 12 | [Two blinded AI readers](pilot-comparison.md) flagged a causal implication. A fresh reader preferred the revision with named systems. | Can the selector distinguish closely related questions about agent behavior? |
| CS–AI tested | 16 | [Two writing sets and grammar control](ai-evaluation.md). The answers kept trace, evaluator and sample boundaries distinct. | Can writers preserve the conditions on transformations, budgets, guarantees and forecasts? |
| ML drafted | 20 | [Four new drafts and pending tests](ml-evaluation.md). Usage limits interrupted all three sessions before any response. | Do the four routes transfer, and what do blinded readers recover at the 20-case checkpoint? |
| ML tested | 20 | [Fixed budget replay](ml-evaluation.md) removed an unsupported per-token cost. [Two blinded readers](m20-comparison.md) preferred the explicit scaling assumption. | Do writers preserve the distinction between a recipient and a protected unit? |
| Security and privacy tested | 24 | [Three sessions](privacy-evaluation.md) kept observer, unit, role and evidence source distinct. | Can a writer tell when a different view or crop changes the visual claim? |
| Vision tested | 28 | [Three sessions](vision-evaluation.md) preserved the task rules and display limits. | Do claims about individuals and clinical effects stay within the evidence? |
| Medical data tested | 32 | [Three sessions](medical-evaluation.md) kept patient outcomes separate from model outputs. | Can a writer separate missing evidence, alternative answers and evidence use? |
| NLP tested | 36 | [Three sessions](nlp-evaluation.md) matched the example to the error and recovered the paired counts. | What does a speech comparison establish at each unit of judgment? |
| Speech tested | 40 | [Three sessions](speech-evaluation.md) distinguished the rating task from recognition and the anchor from the competing systems. | Do blind readers find the distinctions useful? |
| Forty-case review | 40 | [Paired readings and follow-up](m40-comparison.md) found preferences for explicit scope. Both conditions conveyed the main findings. | Can human readers recover more from a draft with access to examples under ordinary usage? |
