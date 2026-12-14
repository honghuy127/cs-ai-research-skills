# Did the transcript change, or did the scoring rule change?

[Whisper, Appendix D.1 and Figure 8](https://proceedings.mlr.press/v202/radford23a/radford23a.pdf#page=18) examine how text normalization affects measured word error rates.

**Invented scoring example**

> The reference reads “we need two chairs” and the decoder produced “we need 2 chairs”. Literal word comparison counts one substitution. Converting number words and digits to a common form on both sides removes that mismatch. The decoder output is unchanged.

**Why it works.** Readers can verify the scoring difference one word at a time. The change concerns two representations of the same quantity in this example. It supplies no evidence of improved recognition.

**Try it.** Show one transformation that matters to the reported metric. Say which strings underwent it and whether every system used the same procedure. Check that an apparent formatting change preserves meaning before dismissing a discrepancy.
