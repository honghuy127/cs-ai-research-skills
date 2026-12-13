# Scientific writing case library plan

This is a work queue for maintainers. Agents drafting papers enter through the [case selector](references/paper-writing.md#choose-a-writing-case-when-needed). They can use the skill without reading this plan, opening a paper or having a local copy of the research collection.

## Starting point and goal

Nine cases cover seven fields. Their starting questions concern design choices, behavior sequences, rival explanations, user intent, visual details, data sources, labeling decisions, quality dimensions and result emphasis. The initial caption and grammar checks tested routing. They did not establish an improvement in writing quality.

Aim for about 40 distinct decisions. Consider up to 60 only if recurring writing problems remain uncovered. Keep a smaller library when several examples teach the same decision. Count accepted cases after deduplication. A second paper illustrating the same lesson can strengthen the existing case.

**Next session.** Start with step 1. Complete one numbered step or one case at a time. Record the result and the next open question here, then stop. Each batch below is a queue of independent candidates.

## First five sessions

- [ ] **1. Map the nine existing cases.** For each, record the reader's question, the evidence needed, the closest competing case and one situation where the advice fails. Start by separating a design rationale from an ablation caption. Finish with one sentence explaining when to choose each member of a confusing pair.
- [ ] **2. Establish a baseline.** Save three small, invented tasks with frozen evidence and expected behavior. Use the examples below. Run them in fresh contexts with the current guide. Keep the outputs and files opened for comparison. Keep evaluation material outside the runtime references.
- [ ] **3. Verify one candidate.** Start with a null result. Find a primary paper reporting an uncertain comparison, check the exact version and page, and identify the quantity and interval that limit the conclusion. Record why the existing tradeoff case cannot answer this question. Reject the candidate if that distinction fails.
- [ ] **4. Draft the first new case.** Follow the single-case procedure below. Link it from the selector only after verifying the source. Add an example where a direct answer is preferable to a dramatic opening.
- [ ] **5. Test the first addition.** Compare a null-result task with a nearby tradeoff task and an unrelated grammar task. Confirm that the new case helps explain uncertainty without claiming equivalence. Fix ambiguous routing before expanding.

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
| Pilot | 1. Interpret an inconclusive interval. 2. Keep a subgroup reversal visible in an abstract. 3. Decide when a direct definition beats a puzzle. | Try a negative example, a comparison and a counterexample. |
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
5. **Test selection and transfer.** Add one link under the reader's question. Try a direct match, a nearby alternative and an unrelated edit in fresh contexts. Record the files opened, unsupported additions and whether the answer addresses the question. If the case fails, revise the selector or the example and repeat the failed task.
6. **Review and integrate.** Run the [repository checks](README.md#testing). Inspect the diff for copied prose, evidence changes and unrelated files. Update the progress entry with the case link, test outcome and next decision. Keep the runtime instructions independent of the development log.

## Evaluation and stopping rules

At the pilot and again near 20 and 40 accepted cases, compare drafts from the same frozen input with case access enabled and disabled. Keep the model, instructions and evidence fixed apart from case access. Hide the condition and randomize the order for the reader. Ask the reader to restate the finding, the decisive comparison and the most important limitation before judging readability. Record disagreement, ties, cases opened and any evidence errors. A smoother draft that changes a fact or omits a consequential limitation fails.

Pause expansion when routing repeatedly selects the wrong case, the revisions copy example details, or the reader gains no useful understanding. Repair or combine overlapping entries first. Beyond 40, use batches of at most five tied to observed gaps, with a review after each batch. Stop at the last useful addition.

## Progress

| Stage | Accepted cases | Evidence available | Next decision |
|---|---:|---|---|
| Initial library | 9 | [Selector](references/paper-writing.md#choose-a-writing-case-when-needed) and [repository checks](tests/test_project_sync.py) | Map the nine decisions and their nearest alternatives. |
