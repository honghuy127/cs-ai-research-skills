# Why leave this question unanswered?

[SQuAD 2.0, Figure 1 and §2](https://aclanthology.org/P18-2124.pdf#page=1) illustrates how a passage can offer a plausible answer of the right type while withholding the requested information.

**Invented example**

> The passage says the museum opened in 1982. When did construction begin? The year looks promising, but it dates the opening. The passage gives no start date for construction, so a reader restricted to this passage should abstain.

**Why it works.** A single change of event separates the tempting span from the requested fact. The evidence gap is local to this passage. Another source might supply the date.

**Try it.** Name the entity, relation and any time restriction in the question. Which part does the candidate actually support? Check the full permitted context before declaring the answer absent. If the evidence is present and the system missed it, describe that error separately.
