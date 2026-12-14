# Scientific writing case library plan

This is a work queue for maintainers. Agents drafting papers enter through the [case selector](references/writing-cases/index.md). They can use the skill without reading this plan, opening a paper or having a local copy of the research collection.

## Starting point and goal

The original nine cases cover seven fields. Their starting questions concern design choices, behavior sequences, rival explanations, user intent, visual details, data sources, labeling decisions, quality dimensions and result emphasis. The initial caption and grammar checks tested routing. They did not establish an improvement in writing quality.

Aim for about 40 distinct decisions. Consider up to 60 only if recurring writing problems remain uncovered. Keep a smaller library when several examples teach the same decision. Count accepted cases after deduplication. A second paper illustrating the same lesson can strengthen the existing case.

**Next session.** Start with the second pilot candidate. Verify a primary source where an aggregate finding reverses in a subgroup. Decide whether the reversal changes the abstract’s conclusion and whether an existing case already covers that decision. Complete one numbered step or one case at a time. Record the result and the next open question here, then stop. Each batch below is a queue of independent candidates.

## First five sessions

- [x] **1. Map the nine existing cases.** The [decision map](#step-1-decision-map) records each reader question, evidence requirement, closest alternative and failure mode. Five comparisons explain how to choose between neighboring cases.
- [x] **2. Establish a baseline.** The [baseline record](tests/writing-cases/step-02-baseline.md) preserves the three frozen tasks, expected behavior, verbatim answers, file access logs and evidence review from separate sessions.
- [x] **3. Verify one candidate.** The [source review](tests/writing-cases/step-03-candidate.md) checks the paired accuracy difference in *Counting Clues*, its confidence interval and the distinction between uncertainty and a tradeoff. Accepted for drafting.
- [x] **4. Draft the first new case.** The [tenth case](references/writing-cases/inconclusive-result.md) answers a question about improvement directly, then explains the uncertainty using the interval for the paired difference. The [selector](references/writing-cases/index.md) links to it on demand.
- [x] **5. Test the first addition.** The [evaluation record](tests/writing-cases/step-05-evaluation.md) covers three planned tasks and three follow-ups. The selector separated an inconclusive result from a resource tradeoff. The grammar edit opened no case. Retain the current wording.

## Step 1 decision map

Start with the sentence the reader needs to understand. In a segmentation paper, a method paragraph might explain why a decoder needs fine spatial information. A caption might instead point to the thin branch that disappears in panel B. Both discuss skip connections, but only the second claim can be checked by inspecting that image alone.

The links lead to the nine existing cases. The nearest alternatives are editorial judgments to test in later sessions. When evidence is missing, narrow the sentence or leave the question open.

| Case and reader question | Evidence the writer needs | Closest alternative | When the advice fails |
|---|---|---|---|
| [Design choice](references/writing-cases/design-choice.md) · What problem remains after the simpler step? | A documented requirement, a situation where the simpler step falls short and an explanation of how the added component addresses it. | Visual detail | The component was added for convenience. A story about a failed prototype would invent a research history. |
| [Visual detail](references/writing-cases/visual-detail.md) · Where can I see the difference the caption describes? | Comparable panels, the change made in each condition and a feature visible at publication size. | Design choice | One selected crop shows a failure. It cannot establish how frequently that failure occurs. |
| [Behavior sequence](references/writing-cases/behavior-sequence.md) · What changed the options available at the next step? | An ordered trace or documented training stages, with the observation that changed the available actions. | User intent | Examples from unrelated runs have no established order. Joining them into a learning trajectory invents chronology. |
| [User intent](references/writing-cases/user-intent.md) · What supports the claim about what the person wanted? | A recorded event and evidence of preference tied to that situation, distinguishing a later report from a choice made at the time. | Behavior sequence | A click log alone cannot establish that the person understood or approved the action. |
| [Rival explanations](references/writing-cases/rival-explanations.md) · Which outcome would favor one account over the other? | Two plausible accounts, their differing predictions and a comparison showing what changed and what stayed fixed. | Data source | Both accounts predict the observed result. The control cannot distinguish them. |
| [Data source](references/writing-cases/data-source.md) · Could the mix of sources account for the pooled score? | Source groups, outcome rates and split definitions. Report how well source alone predicts the outcome only if a source-only baseline was evaluated. | Rival explanations | A strong source-only baseline can arise even if the model ignores source identity. It cannot establish which features the model used. |
| [Label decision](references/writing-cases/label-decision.md) · Which reading of the input determines the accepted answer? | An input, plausible readings and the task or annotation rule specifying what counts as correct. | User intent | The guide accepts multiple answers. Forcing one label would turn a valid reading into an apparent error. |
| [Quality dimensions](references/writing-cases/quality-dimensions.md) · Why can one change help one property and hurt another? | Two defined measures, their favorable directions, reference conditions and aggregation units for the same comparison. | Result emphasis | The scores come from different cohorts or interventions. Their directions alone cannot establish a tradeoff. |
| [Result emphasis](references/writing-cases/result-emphasis.md) · Which finding should lead for this reader? | The audience's decision, the relevant comparator, both outcomes, units and any reported uncertainty. | Quality dimensions | The reader asks which individual predictions changed. Reordering aggregate scores cannot answer that question. |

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

## Expansion queue

The first milestone allows three pilot cases and seven batches of four, for a total of 40 including the original nine. Each semantically distinct question is one possible session. Cross out duplicates and replace weak candidates only when there is a demonstrated need.

| Batch | Candidate decisions, in suggested order | Review focus |
|---|---|---|
| Pilot | 1. [Interpret an inconclusive interval](references/writing-cases/inconclusive-result.md) (complete). 2. Keep a subgroup reversal visible in an abstract. 3. Decide when a direct definition beats a puzzle. | Try a negative example, a comparison and a counterexample. |
| CS–AI | 1. Separate an action trace from a capability claim. 2. Explain a change in the environment. 3. Distinguish task completion from evaluator success. 4. Present a failure that recurs across runs. | Distinguish single episodes, training stages and repeated evidence. |
| ML | 1. Motivate a change of variables. 2. Explain why a comparison needs a fixed budget. 3. State a theorem's decisive assumption. 4. Interpret a scaling curve near its measured limit. | Check predictions and limits against the actual proof or experiment. |
| Security and privacy | 1. Name who learns what. 2. State the boundary of a guarantee. 3. Explain how role-playing affects interpretation. 4. Separate a policy statement from observed compliance. | Distinguish assumptions, observations and reported preferences. |
| Vision | 1. Explain ambiguous prompts. 2. Justify a matched view. 3. Describe a failure hidden by a crop. 4. Choose a diagnostic plot for an optimization claim. | Ask what can be seen at publication size and what must be measured. |
| Medical data | 1. Explain uncertain reference labels. 2. Identify the patient-level denominator. 3. Separate simulated dialogue from observed consultations. 4. Bound a claim about clinical usefulness. | Keep label source, evaluation population and intended use visible. |
| NLP | 1. Explain an unanswerable question. 2. Handle multiple valid annotations. 3. Distinguish retrieval from use of evidence. 4. Interpret agreement from paired errors. | Verify the task definition before assigning an error. |
| Speech | 1. Compare utterance and system averages. 2. Explain transcript normalization. 3. Distinguish listener preference from recognition success. 4. Explain a reference condition in a listening test. | Check the judgment, reference, aggregation level and uncertainty. |

At the end of each batch, try one case in another field. Check whether a new reader can still choose between the two closest cases. If the selector becomes cumbersome, group its links by writing decision and measure whether the extra lookup helps before changing the entry point.

## Single-case procedure

1. **Identify the decision.** Write the reader's question and the mistake a draft could make. Search the selector for a case that already fixes it.
2. **Check the source.** Start with the existing paper collection when available. Record a direct primary link, version and section, page, figure or table. Verify the surrounding passage and any numbers used. Keep private notes and unpublished material out of the public skill.
3. **Choose a teaching format.** A positive example explains why a passage works. A negative example diagnoses a concrete failure. A comparison shows two defensible choices from identical evidence. A counterexample shows when a useful move would mislead. Use the format that best exposes the decision.
4. **Write one independent file** in `references/writing-cases/`. Name it for the decision. Aim for a short page with the evidence, an original illustration, the reason it works, a transfer question and a limit. Mark invented examples and editorial rewrites explicitly. Never attribute a flaw to AI from a writing-assistance disclosure.
5. **Test selection and transfer.** Add one link under the reader's question in the [case selector](references/writing-cases/index.md). Try a direct match, a nearby alternative and an unrelated edit in fresh contexts. Record the files opened, unsupported additions and whether the answer addresses the question. If the case fails, revise the selector or the example and repeat the failed task.
6. **Review and integrate.** Run the [repository checks](README.md#testing). Inspect the diff for copied prose, evidence changes and unrelated files. Update the progress entry with the case link, test outcome and next decision. Keep the runtime instructions independent of the development log.

## Evaluation and stopping rules

At the pilot and again near 20 and 40 accepted cases, compare drafts from the same frozen input with case access enabled and disabled. Keep the model, instructions and evidence fixed apart from case access. Hide the condition and randomize the order for the reader. Ask the reader to restate the finding, the decisive comparison and the most important limitation before judging readability. Record disagreement, ties, cases opened and any evidence errors. A smoother draft that changes a fact or omits a consequential limitation fails.

Pause expansion when routing repeatedly selects the wrong case, the revisions copy example details, or the reader gains no useful understanding. Repair or combine overlapping entries first. Beyond 40, use batches of at most five tied to observed gaps, with a review after each batch. Stop at the last useful addition.

## Progress

| Stage | Accepted cases | Evidence available | Next decision |
|---|---:|---|---|
| Initial library | 9 | [Selector](references/writing-cases/index.md) and [repository checks](tests/test_project_sync.py) | Map the nine decisions and their nearest alternatives. |
| Step 1 complete | 9 | [Nine decisions and five comparisons](#step-1-decision-map) | Do fresh sessions choose the relevant example for each writing task and skip cases for the grammar edit? |
| Step 2 complete | 9 | [Three independent runs](tests/writing-cases/step-02-baseline.md). Only the caption used a case. Its description of panel A depends on an implicit comparison. | Which primary source illustrates the difference between an inconclusive result and equivalence? |
| Step 3 complete | 9 | [One candidate verified](tests/writing-cases/step-03-candidate.md). The interval includes both losses and gains. | How should the writer answer a direct question about improvement without implying equivalence? |
| Step 4 complete | 10 | [Inconclusive result](references/writing-cases/inconclusive-result.md) added after [source verification](tests/writing-cases/step-03-candidate.md). Behavioral testing is pending. | Can the agent distinguish uncertainty about one difference from a choice about which outcome to emphasize? |
| Step 5 complete | 10 | [Six fresh sessions](tests/writing-cases/step-05-evaluation.md). The original and expanded libraries both supported a correct interpretation. | Does a subgroup reversal warrant a separate case about what belongs in the abstract? |
| Passage editing | 10 | [Step 5 replay and analysis boundary check](tests/writing-cases/passage-context.md). Short edits can use the selector directly. | Keep the same small reading path when adding the next case. |
| Compact entry point | 10 | [Second replay](tests/writing-cases/passage-context.md#compact-entry-point-replay). The same five routes now read 61.1% fewer file tokens. | Verify the second pilot candidate before drafting. |
