# What changes between neighboring datasets?

[Abadi et al., Definition 1 and preceding paragraph](https://arxiv.org/pdf/1607.00133#page=2) specify an adjacency relation for their image experiments. The unit of the guarantee depends on that choice.

**Invented revision**

> We compare training sets that differ by the presence of one labeled photograph. A photographer can contribute several images. Removing that photographer’s entire collection can therefore change many entries, so the stated single-image bound does not directly cover that comparison.

**Why it works.** A concrete deletion exposes a mismatch that the phrase “private training” hides. The reader can identify exactly which change the analysis covers.

**Try it.** Describe the smallest permitted change in the paper’s own terms. Does the headline claim refer to an image, a visit, a device or a person? Before moving between units, look for an argument and bounds at the proposed unit. Preserve any stated parameters and assumptions.
