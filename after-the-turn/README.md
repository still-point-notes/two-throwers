# After the turn: which answers deserve a second look?

Ask a small AI model the same question twice, with the order turned round. If it gives the same answer both times, keep it. Most of those steady answers are right. A few are steadily wrong. Can you tell which ones to check, without knowing the answers?

Here, mostly yes, on one simple task.

The task was to say which of two numbers is bigger. We asked a very small model (Qwen2 0.5B) first and kept its steady answers. Then we looked at how narrowly the winning number had beaten the other one inside the model, and sent the narrowest wins, plus every unsteady answer, to a larger model (Qwen2 1.5B) for a second look.

| Over 384 pairs (two batches of 192), each asked both ways round | Right | Wrong | No steady answer |
|---|---:|---:|---:|
| Small model alone | 282 | 12 | 90 |
| Large model alone | 368 | 0 | 16 |
| **Small first, narrowest wins to the large one (the rule we planned first)** | **370** | **1** | **13** |
| Small first, using a second measure we'd also planned | 370 | 0 | 14 |

The narrowest fifth of the small model's steady answers held 11 of its 12 steady mistakes. The second measure caught all 12. Checking the same number of answers at random would catch about 2.4.

**What that buys.** Pairing did about as well as the large model alone, using 296 large-model calls instead of 768. We didn't measure time or energy, and pairing makes more calls in total, so it isn't shown to be cheaper.

**An earlier guess got in the way.** Before any of this, we tried showing the small model a guess in the prompt. A true guess removed its wrong answers but made it hold back far more often. A false one led it astray. Reading fresh gave the most right answers.

## What it doesn't show

- 12 mistakes is a small count.
- It works with the word "bigger". Asking which is "higher", the same check caught only 14 of 50 mistakes in the first batch.
- We added the second run with the large model after seeing how the small model's margins came out.
- The page also tries reading signals from inside the model, including at nine points laid out on a geometric pattern. Those did no better than ordinary layers.
- To compare two numbers, use a calculator. We used a task where every answer can be checked.

## Who was there before us

From memory, and not re-read for this page: using the gap between the top two answer scores to decide what to check is an old idea (margin-based uncertainty sampling, and selective prediction). So is sending only the doubtful cases to a bigger model (model cascades, such as FrugalGPT by Chen, Zaharia and Zou, 2023). Asking in both orders and keeping only answers that don't change is close to the answer-order checks others use. A model following a guess it's shown is known too (anchoring, sycophancy). What we add is one small, fully scored case where every answer can be checked. If you know where this exact combination has been done, please tell us.

## Check it yourself

**[Open the replay](files/After-the-Turn.html)**. It works offline and makes no calls.

An outside AI planned and ran the test, and built the replay and the [kit](files/). We recounted the main numbers above from the recorded replies with our own script, and they match. We didn't recount the "higher" figure, the layer comparisons or the noise rankings. No outside expert has reviewed it.

Notes on the files: `Plan.md` is kept exactly as written before the replies were opened, and `plan.sha256` holds its hash. That's why its first line still carries the test's working label. One analysis script, `pulse_check.py`, is held back, so the lines that name it in `plan.sha256` won't check. We edited the page's headline to lead with the rule planned first, and refreshed `SHA256SUMS` for the files we changed.

CC0: take it, use it, change it.
