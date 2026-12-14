# Who sees the result?

[Bonawitz et al., §4, p. 5 of the PDF](https://acmccs.github.io/papers/p1175-bonawitzA.pdf#page=5) describe secure aggregation in terms of what the server can learn about the contributing clients.

**Vague draft**

> The system keeps the training data private.

**Illustrative revision**

> Each participating device contributes a vector. Under the protocol’s assumptions, the server learns the sum over the contributing devices. The protocol gives the server no additional information about individual vectors beyond what that sum reveals.

**Why it works.** Naming the recipient and the released quantity gives readers a precise question to ask about the sum itself. A useful aggregate can still support inferences.

**Try it.** Write one sentence per observer whose view matters. Separate what they supply, what they receive and what they might infer with other information. If the study covers only one observer, keep the claim within that view.
