# Two Throwers

**Ask a chatbot twice, from two different places, and see whether the answers meet.**

Open the page on a phone or computer: **https://still-point-notes.github.io/two-throwers/**

- **[Ask a question](https://still-point-notes.github.io/two-throwers/).** It writes two prompts for you to paste into any two chatbots, and a follow-up for each if they disagree.
- **[Check the wording](https://still-point-notes.github.io/two-throwers/check-the-wording.html).** For a message, policy or contract. Two readers look for the words that settle a yes or no question.
- **[Three Shots](https://still-point-notes.github.io/two-throwers/three-shots.html).** A toy that shows the idea with one square garden.

There's nothing to install and no sign-in. Nothing you type leaves the page until you paste it somewhere yourself. You can also download the files and use them offline.

## New: turn the question

In [a second small test](eight-turns/FINDING.md), we asked a question in eight turned versions, where each turn should flip the answer. On simple finding questions, that caught wrong answers that asking eight times let through. It didn't help with comparing amounts.

[Which way to ask?](which-way/) tried letting one correction choose between two ways of asking. It lost to asking the same good question every time.

[After the turn](after-the-turn/) asked a small model twice, with the order turned round, and sent its narrowest steady wins to a larger model for a second look.

[Six pictures](six-pictures/) is a first look at two small models on a lookup task, beside three pieces of old geometry.

[Reader checks](reader-checks/) is the fresh test that followed: which checks find a small model's mistakes, two that worked and several that didn't.

[Nine points](nine-points/) is a short silent film of a small model's answers moving on an enneagram and the sefirot. It's a picture, not a finding.

## Why two places?

The first player stands at your question and answers it as worded. The second strips the question to its bare bones, solves that, and carries the result back into your words.

Those two routes make the sides of a leaning square. [The one-page paper](PAPER.md) explains the shape. Its geometry is [proved in Lean](proof/Shape.lean), and this repository rechecks the proof on every push.

## What happened when a small model played

We gave 40 made-up word problems to Qwen3 4B, running on an ordinary laptop. Player one had to answer at once, with no working. Player two had a calculator.

| | Right |
|---|---|
| Player one alone | 12 of 40 |
| Player two alone | 32 of 40 |
| **When the two matched** | **12 of 12** |
| Player two, when they didn't match | 20 of 28 |

Carrying the bare result back into the question's words mattered: the bare sums alone were right 24 times, and 32 after that step.

Asking player one twice: those two answers matched 13 times, and 11 were right. That's too close to 12 of 12 to say which check is better.

Telling the players only how far apart they were didn't help. They matched once in 28 tries, on a wrong answer. So the pages send each player *the thing the other's answer depended on* instead. We haven't tested that version yet.

This is one small model on one set of sums. Two players can still share a mistake, so check anything important against something outside the chat. The [rule, program and every answer](game) are here.

## Credit and license

One person came up with the idea and the shape. AI assistants helped with the proof, the pages and the text. Everything here is released under [CC0 1.0](LICENSE). Use it however you like.
