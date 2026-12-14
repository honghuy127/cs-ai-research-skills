# Does disagreement change the answer?

[Natural Questions, p. 460](https://aclanthology.org/Q19-1026.pdf#page=8) describes variation in which passage annotators select and where they place the boundaries of a short answer.

**Invented example**

> Asked where the ferry docks, two annotators selected “at Pier Seven” and “Pier Seven” from the same sentence. They agreed on the destination. The annotation guide accepts either boundary, although exact comparison to the shorter string would reject the longer one.

**Why it works.** The reader can inspect the difference and see why the guide and a scoring implementation might disagree. A second valid span need not imply a second interpretation.

**Try it.** Identify what varies across answers. Check allowable variants, references and normalization before calling one response wrong. If the answers describe different destinations, a boundary explanation no longer suffices. Report unresolved disagreement when there is no adjudication rule.
