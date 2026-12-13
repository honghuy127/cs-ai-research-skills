# When “better” has two meanings

[ZeSTA, Table 3](https://www.isca-archive.org/interspeech_2026/choi26b_interspeech.pdf#page=3) motivates a training decision with a tension in personalized speech synthesis.

**Flat draft**

> Synthetic augmentation had mixed effects on quality. We therefore introduced domain conditioning.

**Illustrative revision**

> On LibriTTS, adding synthetic speech from Fish-Speech to the 10% real-data condition reduced word error rate from 12.520% to 10.348%. Yet the speaker embedding similarity score fell from 0.818 to 0.765. Could the model use the additional speech while keeping the two sources distinguishable during training?

**Why it works.** Both numbers fall. One change favors intelligibility under the recognition metric, while the other signals a loss of speaker similarity under the embedding metric. The question gives the reader a reason to inspect both outcomes when judging the proposed method.

**Try it.** Replace “quality” with the exact judgments or quantities measured. Identify who rated what, which reference they heard and whether aggregation is by utterance, speaker or system. If similarity came only from an embedding score, describe that score and leave perceived resemblance open. Check whether both effects hold under the same comparison before calling them a tradeoff.
