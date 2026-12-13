# Let the reader make one labeling decision

[CheckList, p. 4](https://aclanthology.org/2020.acl-main.442.pdf#page=4) tests sentiment when opinions change over time. The example below is invented for explanation. It has no associated model prediction.

**Flat draft**

> Our test evaluates the ability to handle changes in sentiment over time.

**Illustrative revision**

> “I loved the café last year. These days I dread going back.” How does the reviewer feel about the café now? Both sentences express a clear opinion. The word “now” determines which one should supply the label.

**Why it works.** The reader can make a prediction before learning the rule. The time reference makes the difference between overall sentiment and present sentiment concrete.

**Try it.** Identify two plausible readings and the part of the task definition that separates them. Check the actual annotation guide before implying one answer is required. If multiple labels are valid, explain how evaluation handles them. For an observed error, replace the illustration with a permitted example and its verified output. Keep a constructed example clearly labeled.
