# The shape of a question and its answer

*A short note. No outside expert has reviewed it.*

## The picture

```text
        Q ------------- D      the height of language
       /               /
      /               /
     0 ------------- A         the floor
```

- **0** is the start.
- **Q** is the question, in human words. It never moves.
- **A** is a first dart at the bare answer, with the words stripped away. It lands on the floor and may shift a little.
- **D** is the answer, back in human words.

You can reach D two ways. Go from 0 to Q and throw, or go from 0 to A and translate up. Either way you land on the same corner: D = Q + A.

## What is proved

These are facts about the geometry, for any Q and A. They are [checked in Lean](proof/Shape.lean).

1. The angle at D equals the angle at 0.
2. The angles at Q and A are equal. Each is a straight angle minus the angle at 0.
3. If A is on the floor, D is at exactly the height of Q.
4. The point halfway between Q and A, carried on as far again from 0, is D.
5. If A moves, D moves by the same step.
6. Suppose 0, Q and A are not on one line. Look out from Q in the direction of the dart. D is the only place ahead where the angle equals the angle at 0.

So once Q and A are set, only one place ahead closes the shape.

## Why there are two throwers

The shape closes for any dart, including a bad one, so closing it doesn't show that the dart was good. That takes a second throw that doesn't know about the first. One player works up from A. The other throws from Q. If they land together, that is evidence. If they don't, there is something to look for.

The geometry is proved. Using it for questions and chatbots is a way of working that the picture suggests, and it has to earn its place by trying it. The first try is in the [front page](README.md): when the two players matched, they were right 12 times out of 12, while player two alone was right 32 times out of 40.

## How to use it

1. Keep the question fixed.
2. Have one player answer it as worded.
3. Have another strip it to its bare bones, solve that, and carry the result back into the question's words. Use a different model if you can.
4. If they match, that is a good sign.
5. If they don't, tell each one what the other's answer depended on, without giving the answer, and throw again.

## Open questions

- Which kinds of question have a clean floor to land on?
- What makes two throwers different enough that their agreement means something?
- What is the best thing to send by radio?

Released under [CC0 1.0](LICENSE).
