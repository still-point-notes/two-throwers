# Can one correction tell you how to ask?

No, not in this test. Asking the same good question every time did better.

We wanted two small AI models to find the smaller of two numbers. One trick worked well on both: ask which number is **bigger**, then take the other one. It got 174 of 192 right. Asking for the smaller number directly got 119.

Then we tried something cleverer. We took two other ways of asking, one that suited each model. One was "What is max(87, 86)?" The other was "Sort 87 and 86 from largest to smallest," keeping only the first number. Both then take the other number. Could a single correction show which one to use, without knowing which model was answering?

| How we asked | Right, out of 192 |
|---|---:|
| Always ask for the bigger, take the other | 174 |
| Pick between the two others, knowing the model | 158 |
| Pick between them after one correction | 134 |
| Pick between them with a coin | 124 |

That's 48 pairs, in both orders, on both models.

On the smaller model the correction picked the better way. On the larger one we never got a correction we could use: in 24 tries, the two ways never gave two different answers from the pair. There we counted a coin toss, half of each.

**Where the difference was hiding.** We only used a correction when the two ways gave different answers from the pair. On the larger model, that threw away nearly everything that told the two ways apart. In the final round, when both gave an answer from the pair and the answers differed, they split 4 to 4. The whole gap came from times when only one of them gave a usable answer. So keep three things apart: the two ways agree, they disagree, or one of them gave no usable answer.

We noticed afterwards that in the larger model's 24 tries, all 17 unusable replies came from the same way of asking, the max one. Asked for the max of 36 and 32, its answer began with 48. They may have been a clue by themselves. We haven't tested that.

**What this doesn't show.** The plain "bigger" question was already the best for both models in the first round, so there was little for a correction to add. Whether one could help when no single question is best is still open.

It's two sizes of one model family and made-up questions. To compare two numbers, use a calculator. An outside AI ran the test, and we rescored all 2,354 recorded replies.

**[Look through the answers yourself](files/Which-Way.html)**, or run [`recount.py`](files/recount.py) beside it.

CC0: take it, use it, change it.
