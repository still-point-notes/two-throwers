# Six pictures

A first look, drawn from tests that are still going on. Three pictures show what two small AI models did on a simple lookup task. Three are old geometry, drawn exactly.

**[Open the six pictures](files/Six-Pictures.html)**. It works offline. Hover over a dot to see its page and value.

**A fresh test on 480 new pages is under way. These first results may not hold.**

## What they show

The task: a short page lists a few names with a code each, sometimes with a lookalike name such as Mia and Miah, and the model is asked for one person's code. Two small models read the same 96 pages: Qwen2 0.5B and SmolLM2 360M.

1. **The shuffle.** We asked each page again with its lines in all 24 orders. Qwen got 75 of 96 right and SmolLM2 44. On Qwen, most wrong answers held up in fewer of the 24 orders than the right ones did. On SmolLM2 the right and wrong answers overlapped more.
2. **The second reader.** On 48 other pages, SmolLM2 got 22 right and 26 wrong. The picture shows how far two Qwen models, asked three ways in both orders, disagreed with each of its answers.
3. **The last record.** On one page, moving a duplicate of the lookalike name from the top to just before the question changes SmolLM2's answer from right to wrong. Across all 96 pages it gave the lookalike's code 53 times with the duplicate first, and 95 times with it last. Where a line sits pulls the answer, but it isn't a rule that the last one wins.
4. **The diagonal.** Four halves of unit squares make a square of area 2, so its side is √2. This is the square in Plato's *Meno*.
5. **One full turn.** A point on the rim of a circle one unit across traces an arch as the circle rolls. One full turn covers π.
6. **Equal bands.** Bands of equal height on a sphere have the same area as the matching bands on the cylinder around it. That's Archimedes, *On the Sphere and Cylinder*.

## Who was there before us

That where a line sits on the page changes a model's answer is well known; for example Liu and others, 2023, "Lost in the Middle". So is checking answers across reorderings. What's ours is only these pages and these counts.

## What it doesn't show

Two small models, one kind of made-up page, 96 pages and 48 pages. We haven't run the models again. Pictures 1 to 3 describe these pages only. Pictures 4 to 6 are known mathematics, drawn to scale.

An outside AI ran the tests and drew the pictures. We counted the measured numbers above again from the data files beside the pictures, and they match. The names on the pages are made up. No outside expert has reviewed it.

The [files](files/) folder has every picture as SVG and PNG, the data and the drawing scripts.

CC0: take it, use it, change it.
