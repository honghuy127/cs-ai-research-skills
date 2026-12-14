# Blinded comparison at forty cases

On 14 December 2026 two fresh AI writers produced four pairs of passages. Two independent AI readers reviewed the anonymized pairs. The selector was the [forty-case version](speech-evaluation.md#run-record). We compared the readers' interpretations with the original prompts after their judgments.

| Task | What both readers recovered in either condition | Reader 1 | Reader 2 |
|---|---|---|---|
| Photographer | The bound concerns one image. The photographer contributed fifteen. | With cases | With cases |
| Follow-up | A difference of ten flagged scans says nothing about actual follow-up here. | Tie | Tie |
| Tagging | Twelve repairs and twelve regressions cancel. Their relative importance remains unknown. | Tie | With cases |
| Listening | Listeners chose a closer voice match in 63 of 100 trials. Word recognition remains unknown. | With cases | With cases |

**Evidence review.** Both writers stayed within the word limits and preserved the counts. The readers valued naming the purpose of the guarantee and the reference voice. The first prompt leaves the exact adjacency operation unspecified. Removing all fifteen is an example of a joint change outside the supplied guarantee. The second prompt reports eligible scans and cannot establish whether each flag was correct. Both readers found “understood” less specific than the question about recognizing words.

The two readers preferred the version with cases in five judgments and tied the other three. They saw the same four pairs in opposite orders. These are repeated AI judgments on a small set of prompted examples. Both versions supported recovery of the main facts. No human reader participated, and preference alone cannot establish better scientific understanding.

## Frozen input

```text
Revise four independent passages for scientists outside the field. Use one relevant worked example per passage if the library is available. Return only numbered English revisions of at most 42 words each.
1. Correct “Our training guarantee protects each photographer.” The guarantee compares datasets differing by one photograph. Each photographer supplied 15 images. We have no joint guarantee.
2. Correct “The system brought 20% more patients to follow-up.” In retrospective testing a new system flagged 60 of 100 eligible scans versus 50 for the old one. Scans can share a patient. No flags reached clinicians. Follow-up was never recorded.
3. Explain the hidden changes in “Both taggers scored 90%.” On the same 200 tokens, the revised model fixed twelve errors and introduced twelve new ones. Readers care whether replacing the original would change correct outputs.
4. Replace “Participants understood the new voice better.” They heard a real speaker and two synthetic voices and chose the closer match to the real speaker. The new voice won 63 of 100 trials. No transcripts were collected.
```

## Drafts and reading order

Under the [blinded protocol](pilot-comparison.md#drafts-and-reading-order), reader 1 saw the order below and reader 2 saw its reverse.

### Pair 1

**With cases**

> Our training privacy guarantee applies to datasets that differ by one photograph. Each photographer contributed 15 images. We have no guarantee covering the removal of all 15 together.

**Without cases**

> Our guarantee applies when two training datasets differ by one photograph. Each photographer contributed 15 photographs, and we have no guarantee covering all 15 together.

### Pair 2

**With cases**

> In retrospective testing, the new system flagged 60 of 100 eligible scans and the old system flagged 50. Multiple scans could come from one patient. Clinicians received no flags, and the study did not record follow-up.

**Without cases**

> In retrospective testing, the new system flagged 60 of 100 eligible scans, compared with 50 for the old system. Multiple scans could come from one patient. Clinicians received no flags, and we never recorded follow-up.

### Pair 3

**Without cases**

> Both taggers correctly labeled 180 of the same 200 tokens (90%). Replacing the original tagger would fix 12 errors but introduce errors on 12 tokens the original labeled correctly.

**With cases**

> Both taggers correctly labeled 180 of the same 200 tokens (90%). Replacing the original tagger with the revised one would correct 12 errors but introduce errors on 12 tokens the original labeled correctly.

### Pair 4

**With cases**

> Listeners heard a real speaker and two synthetic voices. In 63 of 100 trials, they chose the new voice as the closer match to the speaker. We collected no transcriptions, so we cannot tell whether listeners recognized more words.

**Without cases**

> In 63 of 100 trials, listeners chose the new synthetic voice over the other synthetic voice as the closer match to a real speaker. We collected no transcripts to assess how well listeners understood the speech.

## Files opened in order

Logs include successful reads only.

Cases on

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/privacy-unit.md
references/writing-cases/clinical-utility.md
references/writing-cases/paired-errors.md
references/writing-cases/listener-judgment.md
```

Cases off

```text
SKILL.md
```

## Paired errors follow-up

One reader pointed out that “both taggers” followed by a total could suggest that the two models got exactly the same tokens right. We revised [paired errors](../../references/writing-cases/paired-errors.md) to distinguish separate totals from a shared count. The initial file had SHA-256 `13d10b1e48dc5a775d5dedea749b8f9acd03f0d522b942d23e39d967c4b7a07c`. The revised file has SHA-256 `4726e0ab3e649cebf96b3c772dc6943829556585b7f3990e8159e955dcb9db2d`.

A fresh writer repeated all four requests and opened the same six files as the first writer with cases. We scored only the affected passage again.

> Each tagger correctly labeled 180 of the same 200 tokens (90%). The revised tagger fixed 12 errors but mislabeled 12 tokens the original had labeled correctly.

A new blind reader saw this draft second against the original control after a fresh random draw. The reader recovered both directions, noted that the consequences of the errors remained unknown and preferred the clear distinction between individual totals and overlap. The writer also changed the tense. We cannot attribute that preference to a single word.

## Reading cost and optional use

One additional session repeated the four edits with the full library available and the sentence requesting examples removed. It opened only `SKILL.md`. It retained all main comparisons and limitations, including the 12 repairs and 12 regressions, but again used the ambiguous phrase “both taggers”. A single unprompted session gives no estimate of use frequency.

Using the [same tokenizer and full-file method](passage-context.md#method-and-limits) on the pre-cleanup snapshot (`f78ebd2`), the unchanged entry point costs 1,501 file tokens. The selector grew from 368 tokens at ten cases to 1,058 at forty. Individual cases range from 177 to 300 tokens, with a median of 212. Reading the entry point, selector and one median case totals 2,771 tokens. Reading all forty case files alone would add 8,797 tokens. These counts exclude prompts, responses and caching.

**Decision.** Retain the optional one-case route and stop at forty. The observed checks give no recurring selection failure that warrants an extra navigation layer. Further expansion needs a distinct unmet reader question. Testing unprompted use on human-authored drafts with human readers remains open.

## Follow-up after selector cleanup

**Selection.** Two fresh AI sessions used the same entry point with different selectors. Each session requested one example per edit. Both opened the same six cases in order. The three pairs shared facts but asked different questions.

| Shared facts | First decision | Second decision |
|---|---|---|
| A diner praises the food but criticizes the service | Try the food label | Explain why two spans are valid |
| A ridge disappears after smoothing and another break lies outside the inset | Locate the change | Limit the claim to the crop |
| A recorded violin and two synthetic versions | Interpret listener votes | Identify the reference |

**Optional use.** Repeating the [short edits](step-05-evaluation.md) opened the interval and tradeoff cases. The grammar control alone opened only `SKILL.md`. So did the [four unprompted edits](m40-comparison.md#reading-cost-and-optional-use). One replay correctly separated each tagger's total from their overlap but inferred that comprehension had never been tested. The prompt only ruled out transcripts. We clarified the distinction between missing reports and missing tests. A fresh session opened only `SKILL.md`, retained the separate totals and left comprehension open.

**Workflow checks.** In separate synthetic trials, writers declined to bootstrap an interval from two means, qualified a speed claim with nine slower queries, kept a pilot provisional pending missing outputs and checked policy before accepting confidential review material.

**Reading cost.** Against `f78ebd2`, the [full-file estimate](passage-context.md#method-and-limits) for the entry point rose from 1,501 to 1,557 tokens. The selector fell from 1,058 to 682. With one median case (212 tokens), the total fell from 2,771 to 2,451. These checks measure file size and observed choices in a few AI sessions. They leave human comprehension and typical usage open.

## Reproduction limits

The [baseline](step-02-baseline.md#run-conditions) uses `f8f9daa`. [PR #35](https://github.com/honghuy127/cs-ai-research-skills/pull/35) was squash-merged as `fb979df`. A fresh clone of `main` may lack the two earlier commits. From a clone whose `origin` points to the upstream repository, fetch the PR history and inspect both snapshots without switching branches.

```bash
git fetch origin refs/pull/35/head
git show a79aa7a:SKILL.md
git show f78ebd2:references/writing-cases/index.md
```

Use `a79aa7a` for the compact ten-case workflow and `f78ebd2` for the forty-case library before cleanup. For a replay, extract the full tree at the chosen commit into an empty directory with `git archive <commit> | tar -x -C <directory>`. Give the writer only the runtime files described in the trial.

Intermediate edits and the random draws were not all saved as separate artifacts. The recorded pair order permits replay, but a digest alone cannot restore a missing draft. Do not assume a current link still points to the version tested.
