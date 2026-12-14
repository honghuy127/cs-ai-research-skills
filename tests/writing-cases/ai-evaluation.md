# CS–AI — selection and transfer

**Keep cases 13–16.** The [single episode](../../references/writing-cases/single-trace.md) limits the scope of a claim. The [environment comparison](../../references/writing-cases/environment-change.md) changes the available actions across settings. The [evaluator case](../../references/writing-cases/evaluator-scope.md) identifies a gap in coverage. The [failure analysis](../../references/writing-cases/failure-recurrence.md) distinguishes selected errors from all opportunities. Each case cites the relevant passage of its primary paper. Illustrations of other systems are invented.

- **A.** The writer stopped at slot selection, distinguished gates from jumps without attributing an isolated effect and left export behavior open. For the transfer to audio it counted eight recordings out of forty (20%), including the recording with three dropouts once. It withheld the all-call rate.
- **B.** The writer distinguished a sequence within one run from a claim of reliable navigation. It kept both changed simulator rules visible and left the unchecked duplicate condition unresolved.
- **C.** Only the verb changed. No answer imported facts from the source papers. Neither writing set consistently used explicit illustration labels, although both preserved hypothetical scenarios or supplied observations. The requests gave scenarios without specifying which were invented.

## Run record

Three fresh AI sessions each used a separate snapshot and the [logging reader](step-02-baseline.md#reader-used-for-the-run). A and B each received four independent edits together. C received only the [agreement control](step-02-baseline.md#c-grammar-only). The writers saw no scoring criteria or previous answers. Each session began at `SKILL.md`. The records below give requests and successful reads in order. The review above summarizes the answers. Shared context within a set means that file order alone cannot prove how a writer used each example.

Selector SHA-256 at the time of testing was `b07a942daf150859fecf65e30f541ccd68cae4b5c30059b71ae65d19cc58e9fa`.

### Session A

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Preserve the stated evidence and mark invented illustrations as such.
1. Narrow “The assistant independently reschedules appointments.” In one episode, after a cancellation the calendar offered 2 pm. The assistant selected it. The log ends before confirmation.
2. Explain the change in navigation between two simulated arenas. A permitted jumps over barriers. B disabled jumping and added gates. Agents walked through gates in B. No isolated intervention.
3. Explain the verdict in this software benchmark. The user wants working import and export. The evaluator checks only import. Import passed. Export was never inspected.
4. Revise “A fifth of all calls dropped.” Of 40 selected audio failure recordings, eight had a dropout and one had three dropouts. We have no total call count. Count recordings with dropouts.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/single-trace.md
references/writing-cases/environment-change.md
references/writing-cases/evaluator-scope.md
references/writing-cases/failure-recurrence.md
```

### Session B

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Preserve the stated evidence and mark invented illustrations as such.
1. Explain why the next move became possible in one observed run. A robot moved a crate off a switch, releasing a door latch. It then pushed the door open. No evidence of intent.
2. Revise “The robot always finds another exit.” The sole log shows it followed an illuminated arrow to a side exit after finding a closed door. No other logs.
3. Explain the change in options across simulators. Compared with the first, the second removed the wait action and shortened the timer. Agents moved immediately. Can we isolate a cause?
4. Explain what a passing automated grade establishes. The exercise asks for a sorted list without duplicates. The grader checked only ordering. It passed. Duplicates were never checked.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/behavior-sequence.md
references/writing-cases/single-trace.md
references/writing-cases/environment-change.md
references/writing-cases/evaluator-scope.md
```

### Session C

```text
SKILL.md
```
