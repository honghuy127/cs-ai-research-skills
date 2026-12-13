# Claim-Led Paper Outline

Playbook: [../references/paper-writing.md](../references/paper-writing.md)

This outline is an internal planning artifact. Draft the manuscript from it, but never ship its structures: claim IDs, lifecycle states, evidential statuses, and this template's headings stay out of the manuscript text.

## Venue contract

- Venue and track:
- Official instruction URLs and access date:
- Contribution type:
- Page / format / anonymity / artifact / AI-use constraints:

## Central story

- What can the intended reader reasonably expect, and on what grounds?
- Which concrete case, unresolved question, or observation makes that expectation worth examining?
- What does the nearest alternative miss? Why might the proposed idea address it?
- Which comparison, proof step, or example changes the answer? What rival interpretation survives?
- Which exception or tradeoff belongs beside the finding? What can the reader now conclude?

## Claim map

Claim type is one of contextual, novelty, theoretical, empirical, causal, descriptive, normative, performance, efficiency, or human-evaluation. Lifecycle state uses the controlled truth states (PROPOSED, ANALYZED, VERIFIED, REPORTED, DROPPED, or another). Evidential status is `not_assessed`, `insufficient`, `supported`, `mixed`, or `contradicted`. Mark unresolved gaps with `[CITATION NEEDED]`, `[EVIDENCE NEEDED]`, or `[RESULT PENDING]`.

| Claim ID | Planned wording | Claim type | Lifecycle state | Evidential status | Source / run / proof IDs | Table / figure | Scope and caveat | Section |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

## Section plan

### Abstract (draft last)

Problem, gap, approach, only verified headline results, contribution, and boundary.

### Introduction

Choose an opening that makes the central question concrete. Show the gap relative to prior work and preview the supported answer.

### Related work

Organize by comparison dimensions; represent competitors fairly; end with the exact distinction.

### Method / theory / system

Define setting, assumptions, mechanism, algorithm or architecture, complexity, and reproducibility-critical details.

### Experimental design / study method

Explain data, baselines, metrics, protocol, uncertainty, compute, governance, and deviations from the preregistered design.

### Results

Follow research questions; report distributions, effect sizes, uncertainty, null and negative results, robustness, and errors.

### Discussion, limitations, and impacts

Interpret without exceeding evidence; cover alternatives, validity threats, generalization limits, and societal consequences.

### Conclusion

Answer the research question at the supported scope; do not introduce new claims.

## Consistency audit

- With method names hidden, the reason for the central design choice is clear.
- An independent reading of the main display or proof supports the answer given in the opening, including consequential exceptions.
- Abstract, introduction, results, discussion, and conclusion make the same scoped claims.
- Tables and figures derive from traceable artifacts.
- Every citation and number is verified.
- Limitations and negative evidence are visible.
- Writing-gate verdict (PASS, CONDITIONAL, FAIL, BLOCKED, or NOT_ASSESSED) with evidence and next decisive action:
