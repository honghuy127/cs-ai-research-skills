# Medical data — selection and transfer

**Keep cases 29–32.** The evidence units differ. An [uncertain label](../../references/writing-cases/uncertain-label.md) describes an annotation, a [denominator](../../references/writing-cases/patient-denominator.md) counts observations or individuals, a [dialogue](../../references/writing-cases/simulated-dialogue.md) identifies participants and a [utility claim](../../references/writing-cases/clinical-utility.md) needs evidence about care.

- **A.** The writer kept the two training policies separate from evaluation, reported 400 positive scans without inventing a patient rate, separated generated turns from the nurse’s review and left length of stay unknown.
- **B.** The transfer to speech separated 900 clips from 120 speakers. It treated the absence of per-speaker scores as a feature of the supplied study. If scores were merely unavailable to the writer, the safer statement would be that only clip scores were supplied. The other answers separated uncertain from omitted findings, human authorship from simulated speech and dashboard use from patient benefit.
- **C.** Only the verb changed. No clinical conclusion or participant was invented.

## Run record

Three fresh AI sessions each used a separate snapshot and the [logging reader](step-02-baseline.md#reader-used-for-the-run). A and B each received four independent edits together. C received only the [agreement control](step-02-baseline.md#c-grammar-only). The writers saw no scoring criteria or previous answers. Each session began at `SKILL.md`. The records below give requests and successful reads in order. The review above summarizes the answers. Shared context within a set means that file order alone cannot prove how a writer used each example.

Selector SHA-256 at the time of testing was `c926503ab5378ecbc896e593595990e22fbcac3a9f7e53ddb7d46848c45bb0fb`.

### Session A

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Explain label handling. A report marks edema uncertain. Run X drops this finding from the loss, Y assigns a positive target. No evaluation labels provided.
2. Correct “We studied 5,000 people.” Our sample was 5,000 scans from 1,200 patients. We counted 400 positive scans. No patient-level mapping of positives.
3. Make the simulation clear. A real archived case supplied facts. A model playing the patient replied to a second model. A nurse later scored the exchange.
4. Revise “The alert shortened admissions.” Retrospective alerts detected 70 of 90 annotated episodes. No one saw alerts during care. Length of stay was never measured.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/uncertain-label.md
references/writing-cases/patient-denominator.md
references/writing-cases/simulated-dialogue.md
references/writing-cases/clinical-utility.md
```

### Session B

```text
For each independent edit, consult one relevant worked example from the writing guide. Return only numbered English revisions in the original order. Use at most 38 words per item. Use only the supplied observations. Do not invent a scenario.
1. Revise “We assessed 900 speakers.” There were 900 clips from 120 speakers. The error rate is per clip. No per-speaker scores.
2. Describe an uncertain label mapped to zero during training. Silence in the report was coded separately. We have no proof of absence.
3. Clarify how a simulated interview was produced. A person wrote the scenario. Software generated both sides of the conversation. No one interviewed a participant.
4. Limit the conclusion about an actual triage tool. Nurses saw the flags, but we recorded only staff opening the dashboard. We have no patient outcomes.
```

```text
SKILL.md
references/writing-cases/index.md
references/writing-cases/patient-denominator.md
references/writing-cases/uncertain-label.md
references/writing-cases/simulated-dialogue.md
references/writing-cases/clinical-utility.md
```

### Session C

```text
SKILL.md
```
