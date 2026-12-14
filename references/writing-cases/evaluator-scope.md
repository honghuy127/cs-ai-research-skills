# Did the task succeed, or did the checks pass?

[SWE-bench, §7](https://arxiv.org/pdf/2310.06770#page=10) discusses what execution tests can miss. Its [breakdown of patch outcomes](https://arxiv.org/pdf/2310.06770#page=27) distinguishes fixing targeted failures from preserving previously passing tests.

**Invented example**

> The patch passed the new test for exporting a one-page report. A previously passing test for multipage reports failed. The export regression kept the patch from meeting the benchmark’s requirement to pass both sets of tests.

**Why it works.** The first sentence reports real progress within the example. The second explains the failing score. Even a clean run would establish only the behavior checked by that suite.

**Try it.** State what the user wanted, what the evaluator observed and which condition determined the verdict. If a check never ran, distinguish missing evidence from a failed check. Name a gap in coverage without claiming a failure occurred there.
