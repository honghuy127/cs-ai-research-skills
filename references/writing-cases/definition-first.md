# Can the reader answer the opening question yet?

These editorial examples use the training annotations in [Natural Questions, Figure 2 and §§3.2–3.3](https://aclanthology.org/Q19-1026.pdf#page=4).

**A puzzle with a missing rule**

> In the training set, 49% of examples had a long answer and 36% had a short answer. What percentage had at least one answer?

**Illustrative revision**

> Annotators first mark the part of a Wikipedia page that answers the question. Only after marking this long answer can they add a short answer, such as a name or a yes/no response. Of all training examples, 49% had a long answer and 36% had both.

**Why it works.** “Long” and “short” sound like alternative lengths of a single response. The percentages alone cannot tell readers how much the groups overlap. The annotation rule explains why every example with a short answer already counts toward the 49%.

**Try it.** Hide the definition. Could two reasonable conventions give different answers from the same observations? If so, state the rule that settles the question. If the example already supplies the decisive clue, let readers try it first.
