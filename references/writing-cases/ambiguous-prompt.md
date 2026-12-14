# Which object did the point select?

[Segment Anything, p. 2](https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf#page=2) allows a valid mask for one plausible object when the prompt admits several.

**Invented figure discussion**

> The point lies on a wheel of the bicycle. Both the wheel and the bicycle contain the point. The prediction outlines the wheel, while the reference outlines the bicycle. Their disagreement concerns which object to segment before it concerns where to draw the boundary.

**Why it works.** A poor overlap score could reflect a different choice of object. A reader can inspect that choice separately from the contour. A point alone cannot tell us which object the user wanted.

**Try it.** Name the plausible objects and the task’s acceptance rule. If the instructions require the entire bicycle, acknowledge the miss. If several outputs are admissible, distinguish the score against one reference from validity under the task.
