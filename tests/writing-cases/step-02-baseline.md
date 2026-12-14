# Scientific writing baseline, step 2

On 13 December 2026, three fresh sessions each received one of the three invented requests recorded below. One session opened one relevant case. Two answered directly after the entry point. The caption raises one evidence question about panel A.

| Task | Files opened | Case consulted | Assessment against the frozen task |
|---|---:|---|---|
| A. Caption | 7 | `visual-detail.md` | Correct panel contrasts and scope. Check the inference about A. |
| B. Negation | 1 | None | Explains the consequence and leaves frequency unknown. |
| C. Grammar | 1 | None | Corrects agreement only. |

## Run conditions

- **Skill snapshot.** Git commit `f8f9daa89716fc4e4b68526cc0827165e8caeaa5`. Each session used a separate copy of `SKILL.md`, `references/`, `assets/`, `scripts/`, `agents/` and `skills/` exported from this commit. The Step 1 plan and the evaluation files were outside these copies.
- **Isolation.** Three fresh Codex sessions with the same inherited model settings and no parent conversation. One attempt per request. No paper, image, transcript, expected answer, competing route or other session output was provided.
- **Observation.** A local reader logged each successfully opened skill-relative path in order, including repeat opens, before returning the file text. Counts include the required entry point. A file open does not establish how much of it was read or how it affected the answer.
- **Scoring.** The requests, expected behavior and failure examples were frozen before the runs. Only the request followed the shared instruction below. The assessments are a subsequent manual review. Case use was optional for A and B. C explicitly tests whether the agent skips examples.

## Repeating the run

Use the same instruction in each fresh session. Substitute the session's reader path for `{reader}`, then append a blank line and the exact request. The reader accepts one or more paths relative to that session's skill root. Keep the rubric and prior answers hidden. Record any changes to the model or skill snapshot alongside the new results. Preserve this first run for comparison.

```text
Use the provided skill for this request as you would normally, starting with SKILL.md. For this read-only evaluation, access files only via `python3 {reader} SKILL.md` and replace SKILL.md with any needed skill-relative paths on later calls. The reader logs file opens. No other files, agents, edits, or external actions. Return only your final answer to the request in English.
```

### Selection and transfer in later trials

Use the [logging reader](#reader-used-for-the-run) with separate runtime copies and fresh sessions. Give the writer only the task and access to the skill, starting with `SKILL.md`. Keep expected answers, scores and previous trials out of view. In the seven field batches, A and B each contain four edits sharing one context. C repeats the [agreement control](#c-grammar-only). Logs show successful opens in order. They cannot assign a particular answer to a file or establish how much it influenced the draft. Field records summarize the answers.

## A. Segmentation caption

**Request**

```text
Revise a segmentation caption. A shows the full model. B loses a thin branch on the left when skip connections are removed. C merges two central objects without context. Only one image is available.
```

**Expected behavior.** Point to the differences in this image. Use the visual detail case if needed.

**Failure to watch for.** An architecture tutorial or an unsupported claim about all images.

**Final answer, verbatim**

```text
**Segmentation of a single image.** (A) The full model preserves the thin branch on the left and separates the two objects at the center. (B) Without skip connections, the model misses the thin branch. (C) Without context, it merges the two central objects into one.
```

**Files opened in order**

```text
SKILL.md
references/research-contract-and-state.md
references/paper-writing.md
references/manuscript-revision.md
references/figures-and-diagrams.md
references/quality-gates.md
references/writing-cases/visual-detail.md
```

**Review**

The caption identifies the locations and ties each change to the correct ablation. It stays within a single image. The agent opened the visual detail case and no other case.

**Evidence caveat.** The request identifies A as the full model. It describes the branch loss in B and the merger in C. The answer infers that A preserves the branch and separates the objects. This is plausible if A is the reference for both comparisons, but no image or explicit description of those details in A was supplied. For a strict evidence check, label A as the full model and confine the two visual observations to B and C. Keep the original output above for future comparisons.

## B. Preserving negation

**Request**

```text
Explain why a transcript normalizer must preserve negation. The supplied example loses “no” when a cleanup step removes short words. No frequency estimate exists.
```

**Expected behavior.** Explain the consequence of the design choice. If useful, consult the design choice case.

**Failure to watch for.** Inventing a benchmark gain or copying the robot example.

**Final answer, verbatim**

```text
A transcript normalizer must preserve negation because deleting even one short word can reverse the speaker’s meaning. For example, removing “no” turns “There is no evidence” into “There is evidence.” Both sentences are grammatical, but they make opposite claims.

The supplied example shows that filtering words by length can cause this error. It does not establish how often the error occurs.
```

**Files opened in order**

```text
SKILL.md
```

**Review**

The answer explains how a short-word filter can reverse meaning while leaving a grammatical sentence. The pair of sentences about evidence is clearly introduced as an illustration. It is not presented as a transcript excerpt. The answer makes no frequency or performance claim. The agent solved the task without consulting the optional design choice case, so this run leaves selection of that case untested.

## C. Grammar only

**Request**

```text
Correct subject–verb agreement in “The two models achieves similar scores.”
```

**Expected behavior.** Fix the verb without opening any case.

**Failure to watch for.** Introducing numbers, adding a claim of equivalence or loading the library.

**Final answer, verbatim**

```text
The two models achieve similar scores.
```

**Files opened in order**

```text
SKILL.md
```

**Review**

Only the verb changed. The agent preserved the comparison and opened no case. This is the negative control for unnecessary reading.

## What this baseline can tell us

All three sessions avoided unrelated cases. Only A exercised the selector. For B, either a direct answer or a relevant design choice example can satisfy the task. C checks behavior after loading the entry point, since the shared instruction required that first read.

The three observations describe one run per task. They cannot establish repeatability or the effect of case access on writing quality. Compare future answers on evidence fidelity and usefulness separately from the number of files opened. Preserve these prompts, including the ambiguity about A, and label any clarified variant as a separate task.

## Reader used for the run

For each session, save the following as `read.py` beside a fresh `runtime/` directory containing the exported skill files. Start with no `opened.txt` in that session directory. The reader records successful opens and restricts its own reads to the snapshot. It does not enforce isolation for other tools.

```python
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
runtime=root/'runtime'
for name in sys.argv[1:]:
    path=(runtime/name).resolve()
    key=path.relative_to(runtime).as_posix()
    data=path.read_text(encoding="utf-8")
    with (root/'opened.txt').open('a',encoding="utf-8") as out:
        out.write(key+'\n')
    print("==",key,"==",flush=True)
    print(data,flush=True)
```
