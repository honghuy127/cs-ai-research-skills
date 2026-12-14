# Which subgroup belongs in the abstract?

Suppose a translation abstract has room for the overall result and one subgroup. These editorial examples compare mean BLEU scores for zero-shot Whisper and Maestro using [Radford et al., Table 3 and §3.5](https://proceedings.mlr.press/v202/radford23a/radford23a.pdf#page=7).

**Where was the gain largest?**

> For speech translation into English on CoVoST 2, Whisper led Maestro by 3.9 BLEU points overall and by 6.8 points in the low-resource group.

**Does the overall ranking hold across resource groups?**

> For speech translation into English on CoVoST 2, Whisper led Maestro by 3.9 BLEU points overall. Maestro led by 2.0 points for high-resource languages.

**Why it works.** The largest gain matters to readers studying low-resource translation. For a broader claim, the high-resource result changes what readers can conclude. Naming Maestro as the subject of the second sentence makes the reversal easy to follow.

**Try it.** Remove the subgroup result. Would a reader apply the headline finding to a group where the other system leads? If so, cut a repeated win first. Name both systems and keep the metric fixed. When you have only observed rates, say which system had the lower rate in each setting. Explaining what caused the difference requires further evidence.
