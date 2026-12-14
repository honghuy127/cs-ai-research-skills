# What does the new variable buy us?

[Ho et al., §3.2, equations 11–12](https://arxiv.org/pdf/2006.11239#page=4) express the reverse diffusion mean in terms of a noise estimate.

**An abrupt transition**

> We now parameterize the mean with a noise predictor.

**Illustrative revision**

> To make a noisy training image, we draw the noise ourselves. That gives us a target for each training example. Given the noisy image and the time step, the network estimates the noise we added. We can then compute the mean of the reverse step from that estimate and the known schedule.

**Why it works.** The reader learns why the new target is available at training time and how the prediction serves the original task at sampling time.

**Try it.** Trace a single example into the new representation and back to the quantity the method needs. Where does the extra information come from? Check separately whether the loss weights changed. A change of variables alone cannot establish an empirical advantage.
