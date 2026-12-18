# Turn the question

**We asked a small AI model to find things on a page, 80 new questions.** Asked the same question eight times, with the most common answer taken, it got 14 wrong. Asked eight turned versions, with each reply turned back and counted, it got none wrong. It also got more right: 65 against 55.

The repeats had some randomness in them, so that the model could vary its answer. The turned versions used its single most likely answer. When we gave the turned versions the same randomness, they got 66 right and 2 wrong, so turning still came out ahead.

**What "turned" means.** To turn a question, we change one thing that should flip the answer: we ask for the other item, swap the two items, or swap the two store names. If the AI is really reading, its answer flips too. Do two of those at once and the answer should come back. Here is one of the questions:

> School store: sells hats
> Gray store: sells bells
> Which store sells hats now?

The answer is School. The model said Gray, and when we repeated the question eight times, Gray won 8 to 0. Then we asked all eight turned versions. Wherever the right answer had flipped, we flipped the model's reply back before counting. School won 6 to 2.

We picked this example because it shows the turning at work. Most questions were easier than this.

- **It sometimes declines to answer.** When the turned replies split evenly, we count that as "not sure". That happened on 15 of the 80. Repeating the same question gave no clear answer on 11.
- **It doesn't win just by answering less.** If both ways use the same randomness and give the same number of answers, the small model gets about 66 of 67 right by turning and 52 of 67 by repeating. The larger one gets about 74 of 74 and 67 of 74. These are averages worked out from the odds the model gave each reply.
- **You don't need an AI for questions this simple.** An ordinary text search can do it. We used them because we could check every answer.
- **It worked for finding a word or number on the page, and not for comparing.** On 120 questions about which amount is bigger, the small model's vote was split on 111. On the nine it decided, it was wrong eight times. So a split is a good warning, but a win isn't proof.
- **It's a small test.** We used two sizes of one family of models, and questions we made up ourselves. The larger one got 75 of 80 right and none wrong. Both models saw the same 80 questions. None wrong here doesn't mean it's never wrong.

An outside AI ran the test. We recounted it from the recorded answers with [our own script](README.md). We did not run the model again, and no outside expert has reviewed it.

## Who was there before us

Others have shown that models can carry more than they say (Orgad and others, 2024; Gekhman and others, 2025). Burns and others (2022) used a statement and its opposite to find what a model holds inside. Others have corrected a model's lean toward one answer, with labelled examples (Bhatt and Ivanova, 2026) and without them (batch calibration, Zhou and others, 2024; PriDe, Zheng and others, 2024, which shuffles the order of the answers). We know the last two only from how Bhatt and Ivanova describe them.

What we haven't found is this combination: many turned versions of one question, where the right answer flips in ways you know beforehand, with each reply turned back and counted. If you know where it's been done, please tell us.
