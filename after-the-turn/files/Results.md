# When two steady answers are wrong

Two batches of 192 new number pairs were scored at the pair level. A quiet mistake means the model chose the same wrong number in both orders. We used the unmodified, two-token output for that decision.

## What changed when we hid the guess

On a subset of 96 identical test pairs with “bigger”, withholding the guess gave the most right commitments. A directly supplied correct answer gave the fewest wrong commitments but left 40 unresolved. All four conditions had zero invalid replies. Every hold was a disagreement.

| Small Qwen | Right | Wrong | Hold |
|---|---:|---:|---:|
| Blind | 75 | 3 | 18 |
| Extra line with 00 | 41 | 27 | 28 |
| True guess | 56 | 0 | 40 |
| False guess | 14 | 36 | 46 |

Eighteen blind successes became consistent failures under a false hint. Even 00 caused eleven such reversals. So changing the prompt itself matters. With all extra wording held the same, changing a right hint to a wrong one switched 13 pairs straight from right to wrong, with none in the reverse direction. The result concerns the extra line in this template. It does not establish that previous answers should always be hidden.

## What to review

| Small Qwen | Right | Wrong | Hold | Checks | Uniform expected | Weaker lead caught | Mean lead caught |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bigger, first test | 147 | 6 | 39 | 30 | 1.18 | 6 | 6 |
| Bigger, new repeat | 135 | 6 | 51 | 28 | 1.19 | 5 | 6 |
| Higher, first test | 68 | 50 | 74 | 23 | 9.75 | 14 | 14 |

The first two rows are disjoint. Of 294 accepted answers, reviewing 58 would include 11 of the 12 errors under the primary rule and all 12 under the secondary mean rule. This costs 47 and 46 checks on initially correct answers respectively. The fixed first-batch cutoff of 0.2078857421875 on the weaker margin marked 37 of 141 accepted answers in the repeat, all six errors included. It used nine more checks than the batch rule.

The means align evidence for the same answer across both orders. A fixed additive preference for the first position cancels algebraically in that mean. The test does not establish that every model uses an additive preference or that a small margin is a calibrated probability. The two wordings differ in their instructions as well as the key word. Only 12 quiet errors were observed across the two bigger batches. Neither rule certifies correctness.

## Did the geometry transfer?

Under the first batch budgets, the nine layer levels caught 1/6 on bigger and 13/50 on higher. Differences alone got 1 and 13. Adding the first level to those differences got 1 and 14. All 24 caught 3 and 16. Combining nine readings with the weaker margin got 6 and 18. This last improvement on higher is worth checking on a fresh batch if that wording is of interest. Practice fitted scores are weakly determined with only three errors on bigger.

For the original random assignment of cells to blocks, the two nine-point layouts caught 1 vs 0 on bigger and 13 vs 13 on higher. Across another 100 assignments they averaged 1.48 vs 1.41 and 13.50 vs 13.65. There is no consistent geometric advantage here. The model's order sensitivity and the 24-cell reconstruction are different measurements.

## The geometry under noise

Of the 24,576 nine-sensor placements, 21,120 first recover all 48 starting quantities in six raw snapshots or seven with changes plus a single saved level. Another 1,152 need eight either way. The remaining 2,304 need eight raw snapshots or nine with one saved level. These are exact ranks, with synchronized observations and the specified wave update.

For the earlier end-covering layout at seven snapshots, independent unit sensor noise produces expected reconstruction errors of 166.87 with one initial level, 29.53 with six end levels and 29.31 with all nine. These are root mean square errors per starting quantity. Large values mean a noisy inversion can be unreliable even with perfect exact rank. The six end cells are the best of the 84 six-reference choices at seven through nine snapshots. At ten they rank 45th. These results are exploratory. There is little reason to discard three available readings when storage is inexpensive.

## Independent second reader

All rows below are replays on the same two batches. Each cell gives right / wrong / held. The last column counts the larger prompts across both batches. All rows except large alone also use 768 small prompts.

| Route | Batch one | Batch two | Total | Larger calls |
|---|---|---|---|---:|
| Small alone | 147 / 6 / 39 | 135 / 6 / 51 | 282 / 12 / 90 | 0 |
| Refer only holds | 183 / 6 / 3 | 180 / 6 / 6 | 363 / 12 / 9 | 180 |
| Also refer weaker margin | 186 / 0 / 6 | 184 / 1 / 7 | 370 / 1 / 13 | 296 |
| Also refer mean margin | 186 / 0 / 6 | 184 / 0 / 8 | 370 / 0 / 14 | 296 |
| Also refer random, expected | 183.39 / 4.82 / 3.78 | 180.60 / 4.81 / 6.60 | 363.99 / 9.63 / 10.38 | 296 |
| Large alone | 185 / 0 / 7 | 183 / 0 / 9 | 368 / 0 / 16 | 768 |

The second reader made its own prediction without seeing the small model’s choice. A review is a chance to replace the smaller answer or hold. Flagging an error does not by itself guarantee a correction. The larger model also had the option to hold on answers that were initially right.

Batch one and two both used the primary weaker margin. The mean was a planned secondary comparison. The second large-model run was added after seeing the repeat’s small-model margins. This is a narrow, descriptive result on these templates, with no demonstrated speed or energy savings.
