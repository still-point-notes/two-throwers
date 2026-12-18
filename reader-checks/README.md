# Reader checks

The fresh test that [Six pictures](../six-pictures/) said was under way. Small AI models read made-up pages, and we asked which checks find their mistakes. Two checks worked. Several ideas didn't, and they're here too, with what each one cost.

**[Open the reader checks](files/kit/Reader-Checks.html)**. It works offline: click any dot to see the page, the reply and the reordered replies.

The readers: Qwen2 0.5B and 1.5B, and SmolLM2 360M. Every page is synthetic: a few made-up names with a code each, then a question.

## What worked

Both point attention at where a reader is unsure before doing anything about it. They differ in who does the pointing.

- **The shuffle: a reader checks itself.** 269 of small Qwen's answers had already held up when the page was read backwards, and 34 of them were still wrong. We asked each of those pages in all 24 orders of its lines and reviewed the 53 answers that held up least. That caught 26 of the 34 mistakes in 53 reviews. Reviewing the 53 the model was least sure of caught 10, and 53 picked at random would catch about 6.7.
  *Cost:* 960 readings to screen 480 pages forwards and backwards, then 22 more for each of the 269 steady pages: 6,878 readings for 26 catches, where plain answering takes one reading a page.
- **Selective repair: the other readers point.** On 48 fresh pages, the two Qwens flagged nine of SmolLM2's answers, and all nine were wrong. Asking just those nine again with the question moved to the other end of the page fixed six and broke none. Doing that to all 48 fixed 12 but broke 10 (18 right went to 20). So the gain comes from choosing which pages to touch.
  *Cost:* 48 first readings, 576 by the other readers and 9 re-asks: 633 readings, about 13 a page, to take SmolLM2 from 18 right to 24. **Small Qwen alone got 34 right with 48 readings.** As a way to get answers right, this route loses. It's worth having only as a way to study the weaker reader.

## What didn't

- **Sums.** Asked for the sum of two codes directly, the models got 4 of 144. Reading each code separately and adding them gave 59 of 144. But a plain name parser solves every page without any model, so this says little.
- **Personal layouts.** Choosing each model's own best layout from practice pages didn't hold up on fresh pages: the larger Qwen went the other way, and giving each model its own layout did no better than asking everyone with the question last.
- **Averaging the two orders.** The Babylonian step, averaging what the forward and the reversed page support, gave small Qwen 30 of 51 where the two orders disagreed, against 27 forward and 24 reversed. A small gain. On SmolLM2 it changed nothing (36 of 72).
- **Feeding the answer back.** Telling small Qwen its own first answer as a hint lowered it from 40 to 38 of 72.

## What it doesn't show

Three small models, one kind of made-up page, and samples that overlap, so the counts shouldn't be added up as separate trials. Moving the question changes its order, wording and distance all at once, so it can't tell us why the layout matters. Nothing here shows a physical, spiritual or historical mechanism. No outside expert has reviewed it.

## Who was there before us

That where a line sits on the page changes a model's answer is well known; for example Liu and others, 2023, "Lost in the Middle". So is checking a model's answers across reorderings and rewordings. What's ours is these pages, these counts, and the failures.

## Check it yourself

An outside AI ran the tests and built the pages. We counted both headlines again ourselves from the replies: 269 steady answers, 34 wrong, 26 caught in 53 reviews against 10 and 6.7; nine flagged, six fixed, none broken. In the 53-review cut several pages tie, and how ties are broken could move the 26 slightly.

The [kit](files/kit/) has every prompt, reply and score, the plans as they were written before each run, and scripts that rebuild the tables without the models. kit/README.md says how. The plans are kept exactly as written, so their hashes stay true. In them, "the owner" is the person who asked and "the log-keeper" is one of the AI assistants, and codes like "X338" are earlier working labels. We only took a private label and a date off the report's header.

The [film](files/film/Through-Zero.html), *Through Zero*, is a silent nine-scene piece made alongside, also as an [MP4](files/film/Through-Zero.mp4). It's a picture of the ideas, not evidence: its geometry is a model and its last scenes are symbolic. Film-notes.md says how each scene was made. Its build.py needs a helper we've left out, so rebuilding the film from source won't run as it is; the film itself is complete.

`07-Steady` in [files](files/) is a picture of the 269 steady answers.

CC0: take it, use it, change it.
