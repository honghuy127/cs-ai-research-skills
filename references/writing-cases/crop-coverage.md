# What did the crop leave out?

[U-Net, Figure 2](https://arxiv.org/pdf/1505.04597#page=3) distinguishes the region supplied to a network from the region it predicts and addresses missing context at image borders. That distinction suggests a check on the extent of a visual claim.

**Invented example**

> The center inset shows separate outlines for the two touching cells. In the full prediction, the outline of a third cell ends at the left tile boundary even though the cell continues across it.

**Why it works.** The inset supports a local observation. Restoring the full view changes the claim that the whole image was segmented cleanly. The location of the break alone cannot identify its cause.

**Try it.** Compare the region discussed, the region displayed and the region evaluated. If an omitted area changes the conclusion, show it or narrow the sentence. If the full frame is unavailable, keep the observation local and leave behavior elsewhere open.
