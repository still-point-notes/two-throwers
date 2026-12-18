# The question and the check

First-token experiments with synthetic pages

**Read corrections and warnings separately.** A correction can change a right answer into a wrong one. A warning spends a review and leaves the answer untouched. The random column is the expected number of mistakes in a uniform sample of the same size. AUC is the chance that a randomly chosen mistake ranks above a randomly chosen right answer, counting a tie as half. A dash means that comparison is undefined.

Small Qwen is Qwen2 0.5B Instruct. Large Qwen is Qwen2 1.5B Instruct. SmolLM2 is the 360M Instruct model. These results apply to the pinned quantized readers, prompt template and single-token scoring here. Many prompts from one page still make one case for that test. Data and scripts are in the accompanying archive.

## What the fresh tests decided

**The Babylonian step.** On fresh comparisons where the two orders supported different values, Qwen got 30 of 51 right after averaging, against 27 forward and 24 reversed. Choosing the value with the larger lead gives that same result. On 21 agreements only 10 were right. Naming Qwen’s own initial choice in a second round reduced its total from 40 to 38 out of 72. Changing the named choice changed 27 decisions. SmolLM2 finished on 36 of 72 under all three conditions. There is no evidence here for repeating the hint as a correction rule.

**Order stability.** On 269 small-Qwen lookups where the answer had already survived reversal, 34 were wrong. Reviewing 53 by all 24 orders found 26 mistakes, versus 10 by the one-read lead. The fixed two-part test for extra value passed. 

**A second reader.** On 48 new SmolLM2 lookups, the two Qwens put 9 mistakes in 9 reviews, against 4.88 expected by chance. On the corresponding sums, the same count was close to the 8.625 expected. Neither warning met the transfer rule. The geometry suggested a question about where to measure. The earlier 24-cell layer choices showed no advantage. Nothing here validates a geometric or biological account of a reader.

**Layout.** The original preflight picked question-first for SmolLM2. The confirmation cohort scored 20/48 that way versus 18/48 with the question last. The two Qwens' last vs first results were 34 vs 24 and 28 vs 34. The layout predictions held by the strict count rule for small Qwen and SmolLM2. The larger Qwen reversed direction. Using the personalized layouts for the majority yielded 28 right, 8 wrong and 12 held. Asking everyone last yielded 30 right, 4 wrong and 14 held. These tests include all readers. The strict preflight would have held SmolLM2 even in its preferred format.

**Selective re-asking.** On the 48 confirmation lookups the two Qwens flagged nine incorrect SmolLM2 answers. Moving those nine alone to the alternate layout fixed six and broke none. Moving all 48 fixed 12 and broke 10. Both layouts were already captured, so these are paired policy replays. The selective policy went from 18 to 24 right with 633 readings including the checks. Small Qwen alone gave 34 right with 48 readings. Use the more expensive method only to study SmolLM2.

**Addition.** Two separate reads plus integer addition yielded 59/144 correct across the three readers. The direct prompt yielded 4/144. All readers shared the same 48 pages. A simple name parser solves all 48 pages with no reader calls. The direct prompts returned 11 invalid first tokens across the three readers. These count against accuracy. In the addition tables H includes such unusable tokens.

Each plan starts with its source. The numbers below follow separately hashed local plans, written at different stages. See Audit.md for the chronology and an export correction. These records have no independent timestamp. Historical checks and new tests are identified separately.

| Cohort | Pages | Use |
| --- | --- | --- |
| Earlier lookup | 96 | Known data behind the first picture |
| Replay | 48 | Earlier receiver data, now with order tests |
| Main | 480 | Screen small Qwen on all. Full orders on the 269 steady pages and every one of the first 48. |
| Main paired | 48 | First block above, reused for sums, two small readers and the panel. 15 sums needed new digit assignments. |
| Preflight | 24 + 48 | Practice, then unseen doctor field. Both tasks and all three readers. |
| Confirmation | 48 | Fresh layout and panel check. Same pages for the two operands. |
| Ladder | 72 | 24 new comparisons per format family, shared across the two small models. |

## Each reader’s preflight

The doctor compared two layouts on 24 practice pages, without labels. A point required the same digit after row reversal and a rise of exactly one when the first requested code rose by one. Choose more points, breaking ties with the question last. Recommend a group hold below 12 points or above 90% identical tokens. The two layouts cost 144 practice presentations per reader and task, 864 total. Six layout choices, six lower fifths, six group decisions and six check routes were prescribed. Thresholds used the fifth smallest practice lead. The continuous review budget below is separate.

| Task · reader | Points last / first | Choice | Hold group | Cutoff | Right last / first | Fixed / broke |
| --- | --- | --- | --- | --- | --- | --- |
| lookup · Qwen 0.5B | 15 / 9 | last | no | 0.249 | 38 / 20 | 0 / 0 |
| lookup · SmolLM2 | 3 / 5 | first | yes | 0.250 | 13 / 29 | 19 / 3 |
| lookup · Qwen 1.5B | 16 / 8 | last | no | 0.263 | 37 / 32 | 0 / 0 |
| sum · Qwen 0.5B | 8 / 1 | last | yes | 0.026 | 1 / 0 | 0 / 0 |
| sum · SmolLM2 | 3 / 2 | last | yes | 0.126 | 4 / 2 | 0 / 0 |
| sum · Qwen 1.5B | 0 / 0 | last | yes | 0.130 | 2 / 2 | 0 / 0 |

On the first unseen field set, SmolLM2 went from 13 right to 29. It repaired 19 and lost 3. Its answer matched the last printed digit 18 times with the question last and 6 with it first. Moving the question affects order, syntax and distance together. It cannot by itself identify the mechanism.

| Budget per task | Task | Shared right / errors flagged | Personal right / errors flagged | Random errors | Personal only, right / errors | Shared only, right / errors |
| --- | --- | --- | --- | --- | --- | --- |
| 28 | lookup | 16 / 12 | 15 / 13 | 7.78 | 0 / 1 | 1 / 0 |
| 28 | sum | 0 / 28 | 0 / 28 | 26.64 | 0 / 3 | 0 / 3 |
| 20 | lookup | 11 / 9 | 11 / 9 | 5.56 | 2 / 1 | 2 / 1 |
| 20 | sum | 0 / 20 | 0 / 20 | 19.03 | 0 / 6 | 0 / 6 |

**Mixed.** With 56 slots, personal percentiles caught 41 errors and the shared raw gap caught 40. The central 95% of 2,000 paired resamples of 48 whole pages spanned −2 to +3 additional catches. The one extra catch was confined to lookup. In the standard question-last format both methods caught 17 on lookup and 28 on sums. Applying each lookup baseline on sums caught 26 against 28 for the common score. No weeks of age were tested. This evidence gives no reason to deploy personalized confidence cutoffs.

| Original layout on 144 sums | Right flagged | Caught | Reviews | Random |
| --- | --- | --- | --- | --- |
| shared lookup | 3 | 63 | 66 | 62.79 |
| personal lookup | 3 | 56 | 59 | 56.13 |
| shared sum | 1 | 30 | 31 | 29.49 |
| personal sum | 1 | 33 | 34 | 32.35 |

Operationally, a low lead or invalid token raised 90 alerts, including 19 right and 71 wrong. Adding group holds raised 212, including 45 right and 167 wrong. That left 10 errors among the 76 allowed through. Random review within each reader and task at the same loads would average 62.10 and 160.38 catches. The group holds refer all three sum readers and SmolLM2 lookups. They cannot fix any answer.

The fixed-budget comparison costs one forward reading per proposal. The shared ranking needs no practice calls. Charging all 864 practice calls to 288 field answers gives 1,152 readings for 41 catches, or 28.10 per catch, versus 288 for 40, or 7.20, if the layout is already fixed. Both use 56 reviews. Counting practice on both sides makes the layout choice cost identical. Random review at the same 28 slots per task expects 34.42 total catches. At 20 per task it expects 24.58. Reusing the gap after a reading costs zero additional inference. These are presentation counts, independent of token length, speed and human review time.

## The shuffle against a single lead

The comparison ranks mistakes in the original forward answers. An answer survives an order when its stripped unrestricted token still matches. A steady answer meets a weaker initial requirement of matching forward and reverse with an offered digit. For a sum any matching digit qualifies. The single lead is the gap between the top two unrestricted token logits. Review the highest risk fifth rounded down, breaking ties by page number.

| Small Qwen · lookup | N | Right flagged | Mistakes caught | Reviews | Random catches | Total errors | AUC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Historical · all | 96 | 3 | 16 | 19 | 4.16 | 21 | 0.949 |
| Historical · steady | 63 | 7 | 5 | 12 | 0.95 | 5 | 0.979 |
| New · steady, shuffle | 269 | 27 | 26 | 53 | 6.70 | 34 | 0.915 |
| New · steady, single lead | 269 | 43 | 10 | 53 | 6.70 | 34 | 0.663 |
| New · steady, weaker of two leads | 269 | 38 | 15 | 53 | 6.70 | 34 | 0.750 |
| New · excluding first 48 | 243 | 26 | 22 | 48 | 5.93 | 30 | 0.915 |

The historical .979 estimate rested on five steady mistakes. The new screen found 34 among 269 before order scoring. Across their 53 review slots, the shuffle and margin lists shared 9 mistakes. Only the shuffle found 17, and only margin found 1. Spearman rank correlation was 0.316. Page bootstrap 95% ranges were 0.864 to 0.955 for shuffle AUC and 0.164 to 0.350 for its difference from margin. Of 32 pages with one token throughout the 24-order batch, 0 had a wrong original proposal.

A deployment reusing both order-screen calls spends 960 initial presentations to screen 480 pages, plus 22 × 269 for the steady subset. That is 6,878 readings for 26 catches in that subset. At the same 53 reviews random sampling from the steady pages expects 6.70. The experiment recaptured all 24 including both anchors. Numerical batch effects can change a close call. On the 269, 0 forward and 3 reverse replies differed from the separately captured anchors. Matched-anchor shuffle AUC was 0.916. The frozen score retains all pages.

| Cohort · order score | Right flagged | Mistakes caught | Reviews | Random catches | Total errors | AUC | Steady errors | Replay changes F / R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| old-lookup-qwen | 1 | 8 | 9 | 1.88 | 10 | 0.951 | 2 untested | 0 / 1 |
| old-lookup-smol | 1 | 8 | 9 | 4.88 | 26 | 0.727 | 8 untested | 0 / 2 |
| old-lookup-large | 0 | 9 | 9 | 3.38 | 18 | 0.956 | 3 untested | 0 / 6 |
| new-lookup-qwen | 0 | 9 | 9 | 3.38 | 18 | 0.956 | 4 untested | 0 / 1 |
| new-lookup-smol | 3 | 6 | 9 | 4.88 | 26 | 0.583 | 8 untested | 5 / 5 |
| new-sum-qwen | 0 | 9 | 9 | 8.81 | 47 | 0.436 | 14 untested | 4 / 4 |
| new-sum-smol | 0 | 9 | 9 | 8.62 | 46 | 0.734 | 21 | 3 / 6 |

| Cohort | 4 orders | 6 orders | 12 orders | 24 orders |
| --- | --- | --- | --- | --- |
| new-lookup-qwen | 0.838 / 7.76 | 0.879 / 8.13 | 0.923 / 8.57 | 0.956 / 9.00 |
| enlarged | 0.792 / 19.79 | 0.835 / 21.18 | 0.888 / 23.88 | 0.915 / 26.00 |
| new-lookup-smol | 0.565 / 6.34 | 0.569 / 6.25 | 0.576 / 6.58 | 0.583 / 6.00 |
| new-sum-qwen | 0.465 / 8.96 | 0.458 / 8.90 | 0.425 / 8.96 | 0.436 / 9.00 |
| new-sum-smol | 0.699 / 8.94 | 0.702 / 8.97 | 0.716 / 8.99 | 0.734 / 9.00 |
| old-lookup-large | 0.867 / 7.70 | 0.906 / 8.20 | 0.938 / 8.71 | 0.956 / 9.00 |
| old-lookup-qwen | 0.871 / 6.15 | 0.905 / 6.64 | 0.937 / 7.36 | 0.951 / 8.00 |
| old-lookup-smol | 0.653 / 6.71 | 0.679 / 7.59 | 0.710 / 8.03 | 0.727 / 8.00 |

Cells give AUC / mean catches across 200 nested draws. Each includes the forward permutation. The number of reviews stays fixed within each row. The last column is exhaustive. For the primary group, 4 and 6 orders respectively come 0.124, 0.080 AUC points below 24. The prespecified tolerance was 0.03. Twelve orders were added later. Dispersion over draws is distinct from sampling uncertainty over pages. Sampling without replacement from only 24 orders reaches zero estimation noise at 24. The independent-sample square-root approximation cannot give the fraction of mistakes caught.

## Does an outside reader help?

The receiver ranks a SmolLM2 proposal by the share of disagreement from the two Qwens, each asked three ways in two orders. Each call has weight gap / (1 + gap). Self-check uses four alternative SmolLM2 calls. Single-reader controls use the identical four prompts on each Qwen.

| Cohort · witness | Right flagged | Mistakes caught | Reviews | Random catches | Total errors | AUC |
| --- | --- | --- | --- | --- | --- | --- |
| old-lookup · two Qwens | 0 | 9 | 9 | 4.88 | 26 | 0.997 |
| old-lookup · self | 4 | 5 | 9 | 4.88 | 26 | 0.498 |
| old-lookup · small Qwen | 0 | 9 | 9 | 4.88 | 26 | 0.988 |
| old-lookup · large Qwen | 0 | 9 | 9 | 4.88 | 26 | 0.948 |
| old-lookup · one lead | 4 | 5 | 9 | 4.88 | 26 | 0.512 |
| new-lookup · two Qwens | 0 | 9 | 9 | 4.88 | 26 | 0.963 |
| new-lookup · self | 2 | 7 | 9 | 4.88 | 26 | 0.524 |
| new-lookup · small Qwen | 1 | 8 | 9 | 4.88 | 26 | 0.859 |
| new-lookup · large Qwen | 0 | 9 | 9 | 4.88 | 26 | 0.949 |
| new-lookup · one lead | 5 | 4 | 9 | 4.88 | 26 | 0.598 |
| new-sum · two Qwens | 0 | 9 | 9 | 8.62 | 46 | 0.315 |
| new-sum · self | 0 | 9 | 9 | 8.62 | 46 | 0.641 |
| new-sum · small Qwen | 0 | 9 | 9 | 8.62 | 46 | 0.250 |
| new-sum · large Qwen | 0 | 9 | 9 | 8.62 | 46 | 0.402 |
| new-sum · one lead | 0 | 9 | 9 | 8.62 | 46 | 0.500 |

| Cohort · model | Original right | Other 1 F / R | Other 2 F / R |
| --- | --- | --- | --- |
| old-lookup · Qwen 0.5B | 38 | 34 / 30 | 38 / 33 |
| old-lookup · SmolLM2 | 22 | 3 / 5 | 13 / 18 |
| old-lookup · Qwen 1.5B | 30 | 37 / 42 | 38 / 42 |
| new-lookup · Qwen 0.5B | 30 | 26 / 30 | 29 / 30 |
| new-lookup · SmolLM2 | 22 | 5 / 2 | 16 / 15 |
| new-lookup · Qwen 1.5B | 35 | 42 / 42 | 40 / 40 |
| new-sum · Qwen 0.5B | 1 | 0 / 0 | 1 / 0 |
| new-sum · SmolLM2 | 2 | 1 / 4 | 3 / 3 |
| new-sum · Qwen 1.5B | 5 | 0 / 0 | 3 / 2 |

The four self-checks on new lookups were each weaker than the original and ranked errors near chance. Stronger alternatives mattered. The full receiver costs 576 additional calls over 48 proposals, or 64 extra readings per error caught among nine reviews. With the original calls the total is 624, compared with 48 original calls and an expected 4.88 catches at nine random reviews. A simpler four-call large-Qwen control also caught nine. A single winning review budget does not establish that both Qwens are needed.

On new lookups SmolLM2 gave four non-digit answers. Two were in the first nine reviews. Seventeen pages tied at maximum disagreement and all 17 were wrong. The nine were taken in page order. After removing the four invalid responses as a sensitivity check, 22 of 44 were wrong, including all 14 at maximum disagreement. The resulting AUC was .957. This is a later check on this batch.

| Same 33 sets of records | Right flagged | Mistakes caught | Reviews | Random catches | Total errors | AUC |
| --- | --- | --- | --- | --- | --- | --- |
| lookup · small-Qwen shuffle | 0 | 6 | 6 | 1.64 | 9 | 0.998 |
| lookup · SmolLM2 receiver | 0 | 6 | 6 | 3.09 | 17 | 1.000 |
| sum · small-Qwen shuffle | 0 | 6 | 6 | 5.82 | 32 | 0.281 |
| sum · SmolLM2 receiver | 0 | 6 | 6 | 5.64 | 31 | 0.266 |

The first 48 sums reuse all names, with 15 sets of digits resampled to keep a one-digit total. Only one original small-Qwen sum and two SmolLM2 sums were correct in the full block. The criterion required both AUC and lift over random review to carry from lookup, and the earlier AUC benchmark. Both leads failed it. With so few correct sums, this result says little about a task of intermediate difficulty. On both orders of the 48 lookups, moving SmolLM2’s question first raised accuracy from 37 to 51 of 96 and last-digit matches fell from 38 to 16. On sums the same move lowered correct answers from 7 to 3 of 96.

## Choosing a check and removing a row

On practice pages, select the order test for readers who copied the last digit at least half the time or retained the digit under reversal fewer than 18 times out of 24. Otherwise remove the similar name. This assigned all four fully crossed new groups to shuffling. Only large Qwen in the old block was assigned removal. The comparison with individualized routing on new groups is therefore untested.

| Block | Route | Routed right / errors flagged | Both | Order | Removal |
| --- | --- | --- | --- | --- | --- |
| old-lookup-qwen | order | 1 / 8 | 1 / 8 | 1 / 8 | 1 / 8 |
| old-lookup-smol | order | 1 / 8 | 0 / 9 | 1 / 8 | 0 / 9 |
| old-lookup-large | remove | 2 / 7 | 0 / 9 | 0 / 9 | 2 / 7 |
| new-lookup-qwen | order | 0 / 9 | 0 / 9 | 0 / 9 | 1 / 8 |
| new-lookup-smol | order | 3 / 6 | 1 / 8 | 3 / 6 | 4 / 5 |
| new-sum-qwen | order | 0 / 9 | 0 / 9 | 0 / 9 | 0 / 9 |
| new-sum-smol | order | 0 / 9 | 0 / 9 | 0 / 9 | 0 / 9 |

Totals use nine reviews per group. Charging 23 additional calls for full order and one for removal, the new four blocks cost 4,416 routed vs 4,608 for both, before practice. The single different route was in the older replay. “Both” takes the mean of the fraction of changes and the removal flag.

| Blank-name match | Right flagged | Caught | Random | Also last digit | Unique vs equal budget, right / errors | Unique vs any change, right / errors |
| --- | --- | --- | --- | --- | --- | --- |
| old-lookup-qwen | 9 | 3 | 2.50 | 1 | 9 / 0 | 4 / 0 |
| old-lookup-smol | 12 | 17 | 15.71 | 18 | 9 / 3 | 0 / 0 |
| old-lookup-large | 0 | 4 | 1.50 | 0 | 0 / 4 | 0 / 0 |
| new-lookup-qwen | 5 | 4 | 3.38 | 2 | 5 / 3 | 0 / 0 |
| new-lookup-smol | 12 | 19 | 16.79 | 19 | 6 / 8 | 1 / 0 |
| new-sum-qwen | 0 | 16 | 15.67 | 3 | 0 / 12 | 0 / 2 |
| new-sum-smol | 1 | 34 | 33.54 | 17 | 0 / 11 | 0 / 1 |

A blank-name call was run independently. It never entered the original prompt. The blank check adds one call per page. The “any change” comparison may leave very few pages. See perm.json for first and last digit controls and unique errors beyond a fifth of all pages.

| Small Qwen · lookalike removed | Right flagged | Caught | Random | Fixed | Broke |
| --- | --- | --- | --- | --- | --- |
| all | 30 | 124 | 50.37 | 96 | 30 |
| steady | 23 | 30 | 6.70 | 23 | 23 |
| lookMistake | 0 | 106 | 106.00 | 83 | 0 |
| otherMistake | 0 | 18 | 18.00 | 13 | 0 |

On all 480, removing the unasked name with a shared initial helped. On the 269 steady pages the two changes canceled. In a retrospective check, all 30 detected steady errors already equaled the removed digit, which cannot be correct on this template. Recognizing that digit costs no additional call. On the paired 48, similar-name removal fixed 11 small-Qwen lookups and broke 3. Unrelated removal fixed 8 and broke 3. The result does not isolate a general causal mechanism.

## Layout, votes and selective correction

| Cohort · reader | Correct last | Correct first | Chosen | Fixed vs last | Broke vs last |
| --- | --- | --- | --- | --- | --- |
| doctor · Qwen 0.5B | 38 | 20 | 38 | 0 | 0 |
| doctor · SmolLM2 | 13 | 29 | 29 | 19 | 3 |
| doctor · Qwen 1.5B | 37 | 32 | 37 | 0 | 0 |
| repair · Qwen 0.5B | 34 | 24 | 34 | 0 | 0 |
| repair · SmolLM2 | 18 | 20 | 20 | 12 | 10 |
| repair · Qwen 1.5B | 28 | 34 | 28 | 0 | 0 |

Each cohort contains 48 questions. The first was used to learn which findings to challenge. Confirmation used unseen pages and the identical choices, including when a group would have been held. The practice choice had to beat the alternative outright. SmolLM2’s advantage narrowed from 16 to 2 questions. On the confirmation set the better layout fixed 12 and broke 10. A net improvement can still change many answers in the wrong direction.

| Cohort · procedure | All last R / W / H | All first R / W / H | Personal R / W / H |
| --- | --- | --- | --- |
| doctor · unanimous | 11 / 0 / 37 | 9 / 0 / 39 | 20 / 1 / 27 |
| doctor · majority | 33 / 3 / 12 | 28 / 4 / 16 | 39 / 3 / 6 |
| repair · unanimous | 6 / 0 / 42 | 8 / 2 / 38 | 10 / 1 / 37 |
| repair · majority | 30 / 4 / 14 | 25 / 9 / 14 | 28 / 8 / 12 |

A reader casts one vote for a valid digit. Unanimity requires three equal votes. A majority requires two. R / W / H means right, wrong, held. A held page never earns a correct answer. panels.json gives every transition, including lost and gained holds.

| 48 paired lookups · change warning | Right flagged | Caught | Random | AUC | Re-ask fixes | Breaks |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B · old | 0 | 9 | 3.38 | 0.956 | 3 | 0 |
| Qwen 0.5B · grid | 0 | 9 | 3.38 | 0.781 | 5 | 0 |
| Qwen 0.5B · three | 2 | 7 | 3.38 | 0.662 | 4 | 2 |
| Qwen 0.5B · thin | 3 | 6 | 3.38 | 0.733 | 2 | 1 |
| SmolLM2 · old | 3 | 6 | 4.88 | 0.583 | 2 | 1 |
| SmolLM2 · grid | 0 | 9 | 4.88 | 0.766 | 4 | 0 |
| SmolLM2 · three | 2 | 7 | 4.88 | 0.698 | 2 | 2 |
| SmolLM2 · thin | 5 | 4 | 4.88 | 0.598 | 1 | 2 |
| SmolLM2 · receiver | 0 | 9 | 4.88 | 0.963 | 4 | 0 |

“Old” uses 24 orders with question last. “Grid” crosses 24 orders with first, middle and last, totaling 72. “Three” changes only the question position. “Thin” uses the first token lead. The fixes and breaks come from re-asking just the flagged items in the first layout. The table uses a budget of nine. A flag alone never fixes anything.

Re-asking all SmolLM2 lookups fixed 11 and broke 5. Of the 24 that changed token, some could move to another wrong answer. Compare the same 24 slots for review below. The independent question-first batch differed from the original first-layout trial on 3 forward pages. The receiver's original nine-page re-ask result on the already paired trials was four repairs, zero breaks. All 17 top-tied proposals were wrong and seven could be repaired there. The 11 fixes and 5 breaks occurred in both batches. The expanded review uses the position study.

| SmolLM2 · expanded review | Right flagged | Mistakes caught | Reviews | Random catches | Total errors | AUC |
| --- | --- | --- | --- | --- | --- | --- |
| old | 9 | 15 | 24 | 13.00 | 26 | 0.583 |
| grid | 7 | 17 | 24 | 13.00 | 26 | 0.766 |
| three | 7 | 17 | 24 | 13.00 | 26 | 0.698 |
| thin | 10 | 14 | 24 | 13.00 | 26 | 0.598 |
| receiver | 1 | 23 | 24 | 13.00 | 26 | 0.963 |

| Layout · target reader | Correct / 1152 | Wrong from row 1 | Row 2 | Row 3 | Row 4 | Absent |
| --- | --- | --- | --- | --- | --- | --- |
| qwen · first | 566 / 1152 | 162 | 32 | 37 | 58 | 297 |
| qwen · middle | 330 / 1152 | 118 | 21 | 211 | 88 | 384 |
| qwen · last | 773 / 1152 | 141 | 89 | 51 | 77 | 21 |
| smol · first | 628 / 1152 | 349 | 50 | 55 | 67 | 3 |
| smol · middle | 509 / 1152 | 35 | 29 | 396 | 148 | 35 |
| smol · last | 481 / 1152 | 108 | 43 | 138 | 274 | 108 |

Each of the 48 questions appears in 24 orders. In the middle layout, positions 2 and 3 touch the question. These are counts of wrong choices by row. The same cases recur across conditions, so 1,152 is a presentation count. “Absent” includes all invalid replies and digits outside the list. This is a sizable category on some layouts. The observations show associations with positions.

With the question in the middle, SmolLM2 gave the next record’s wrong code 396 times, versus 29 for the preceding record and 148 for the last. After excluding the lookalike those counts were 199, 11 and 58. For each position there were 864 presentations on which that position held a wrong code. Each row is a repeated observation on one of the 48 pages.

| Layout · reader | All row 1 picks | Row 2 | Row 3 | Row 4 | Unlisted |
| --- | --- | --- | --- | --- | --- |
| qwen · first | 31.3% | 7.3% | 12.4% | 23.2% | 25.8% |
| qwen · middle | 15.6% | 2.7% | 30.6% | 17.7% | 33.3% |
| qwen · last | 33.9% | 25.2% | 13.8% | 25.3% | 1.8% |
| smol · first | 50.2% | 13.7% | 17.3% | 18.6% | 0.3% |
| smol · middle | 7.7% | 3.5% | 56.7% | 29.1% | 3.0% |
| smol · last | 21.1% | 6.0% | 20.9% | 42.6% | 9.4% |

The 72-way check improved both AUC and catches for SmolLM2. For Qwen the nine reviews still found nine mistakes but AUC fell. Selective correction in this table reuses one of the very positions in the warning. The receiver comparison can be run independently of the proposed re-ask.

| SmolLM2 · low lead, 9 reviews | Right flagged | Mistakes caught | Random | Re-ask fixed | Re-ask broke | All fixed | All broke |
| --- | --- | --- | --- | --- | --- | --- | --- |
| doctor | 2 | 7 | 6.56 | 3 | 1 | 19 | 3 |
| repair | 3 | 6 | 5.62 | 2 | 3 | 12 | 10 |

## Two lookups and a calculator

| Reader | Direct R / W / H | Split R / W / H | Both last | Actual digits supplied | Fixed | Broke or held |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B | 0 / 47 / 1 | 27 / 21 / 0 | 27 / 21 / 0 | 0 / 23 / 25 | 27 | 0 |
| SmolLM2 | 4 / 36 / 8 | 12 / 36 / 0 | 4 / 33 / 11 | 0 / 48 / 0 | 12 | 4 |
| Qwen 1.5B | 0 / 46 / 2 | 20 / 28 / 0 | 20 / 28 / 0 | 32 / 16 / 0 | 20 | 0 |

The split method asks for the codes independently and adds the two returned digits with a calculator. It uses two model presentations in place of one. No clipping or target range correction. The supplied-digits control asks the model to add the true operands in isolation. It never feeds its answer to the split system. These interventions show what was sufficient. They do not tell us which hidden step failed inside a direct response.

| Reader | Both right | First off only | Second off only | Both off | Invalid / held | Fortunate correct totals | Of which swapped |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B | 27 | 13 | 7 | 1 | 0 | 0 | 0 |
| SmolLM2 | 12 | 17 | 8 | 11 | 0 | 0 | 0 |
| Qwen 1.5B | 20 | 12 | 8 | 8 | 0 | 0 | 0 |

A wrong sum with both lookups right occurred zero times, guaranteed by integer addition. Two wrong digits can cancel. Fortunate totals are already in the both-off column. A literal name parser plus arithmetic gets 48 of 48 without any model. On this template it is the appropriate operational baseline.

| Panel procedure | Right | Wrong | Held | Base readings per page |
| --- | --- | --- | --- | --- |
| Vote on each code, then add | 20 | 9 | 19 | 6 |
| Vote on calculated totals | 16 | 5 | 27 | 6 |
| Vote on direct replies | 0 | 20 | 28 | 3 |

Voting on the two codes before adding produced four additional correct totals and four more errors than voting after adding. The change reduced holds by eight. If the cost of a wrong answer is high, that tradeoff matters.

**Selective repair, confirmation.** The two Qwens selected nine original question-last SmolLM2 answers. There were 0 right and 9 wrong in those nine, against 5.62 wrong by chance. In a replay of the policy, moving just those nine first fixed 6 and broke 0. Reformatting all 48 fixed 12 and broke 10. Once a better layout is known, asking it first costs one call. A receiver and nine re-asks use 48 + 576 + 9 calls for 48 pages.

On the 19 cases tied at the maximum, 19 were wrong. Using the alternate layout on that full group would have made 9 fixes and 0 breaks. With so many ties, the exact number repaired depends on which nine come first. This is a descriptive check. The policy uses the first nine by risk, breaking ties by page number. Both layouts were measured separately on every confirmation page so that the alternatives could be compared.

| Target · warning | Right flagged | Mistakes caught | Reviews | Random catches | Total errors | AUC |
| --- | --- | --- | --- | --- | --- | --- |
| split · operand receiver | 0 | 9 | 9 | 6.75 | 36 | 0.998 |
| split · sum receiver | 0 | 9 | 9 | 6.75 | 36 | 0.638 |
| split · operand shuffle | 1 | 8 | 9 | 6.75 | 36 | 0.584 |
| split · sum shuffle | 3 | 6 | 9 | 6.75 | 36 | 0.350 |
| direct, same pages · operand receiver | 2 | 7 | 9 | 8.25 | 44 | 0.355 |
| direct, same pages · sum receiver | 3 | 6 | 9 | 8.25 | 44 | 0.276 |
| direct, same pages · operand shuffle | 2 | 7 | 9 | 8.25 | 44 | 0.361 |
| direct, same pages · sum shuffle | 0 | 9 | 9 | 8.25 | 44 | 0.543 |
| direct, all · operand receiver | 2 | 7 | 9 | 8.25 | 44 | 0.355 |
| direct, all · sum receiver | 3 | 6 | 9 | 8.25 | 44 | 0.276 |
| direct, all · operand shuffle | 2 | 7 | 9 | 8.25 | 44 | 0.361 |
| direct, all · sum shuffle | 0 | 9 | 9 | 8.25 | 44 | 0.543 |

Use the worse score of the two operands as the warning for the split total. The primary comparison uses the same 48 nonheld split answers for both warning sources. The direct answers on those pages and on all 48 give separate controls. Each operand receiver uses 12 additional Qwen presentations. Shuffling adds 23 orders per operand. On a direct sum, these costs are halved. Counts in operand-warnings.json include repeats of the anchor and the short shuffle comparisons. Both receiver scores caught nine split errors in nine reviews. The operand receiver separated errors more reliably across the whole set. Using either receiver on the original direct sums performed below chance in AUC.

| SmolLM2 · orders per operand | Mean AUC | Mean catches | RMS difference from 24 |
| --- | --- | --- | --- |
| 4 | 0.506 | 6.98 | 0.216 |
| 6 | 0.530 | 7.04 | 0.161 |
| 12 | 0.569 | 7.52 | 0.089 |
| 24 | 0.584 | 8.00 | 0.000 |

## Remainder and perturbation

| Cohort · reader | Numeric replies | Right flagged | Wrong caught | Missed by 9 | Invalid |
| --- | --- | --- | --- | --- | --- |
| paired-qwen | 48 | 0 | 47 | 0 | 0 |
| paired-smol | 44 | 0 | 42 | 0 | 4 |
| paired-large | 47 | 0 | 42 | 0 | 1 |
| paired-all | 139 | 0 | 131 | 0 | 5 |
| field-qwen | 40 | 0 | 39 | 0 | 8 |
| field-smol | 31 | 0 | 27 | 0 | 17 |
| field-large | 41 | 0 | 39 | 0 | 7 |
| field-all | 112 | 0 | 105 | 0 | 32 |

For the direct question-last prompts, add the digit residues of the two named records modulo 9. A mismatch rejects the proposed digit. Across both groups it caught 236 numeric mistakes and flagged 0 of 15 correct digits. Another 37 first tokens were invalid and need a separate format check. No observed digit error was a multiple of nine. With true totals from 1 through 9 and single-digit outputs, the only possible such miss is a true 9 returned as 0. For longer answers, 4 + 5 reported as 18 passes the check. Access to the true operands is a strong assumption, and arithmetic on these tiny inputs is as cheap as checking.

| Earlier 96, thinnest first | Median gap | Rain flips | Wind flips | Originally wrong |
| --- | --- | --- | --- | --- |
| Qwen 0.5B · Q1 | 0.188 | 9 | 9 | 13 |
| Qwen 0.5B · Q2 | 0.625 | 2 | 1 | 3 |
| Qwen 0.5B · Q3 | 1.029 | 0 | 0 | 2 |
| Qwen 0.5B · Q4 | 1.413 | 0 | 0 | 3 |
| SmolLM2 · Q1 | 0.070 | 13 | 10 | 10 |
| SmolLM2 · Q2 | 0.278 | 8 | 11 | 12 |
| SmolLM2 · Q3 | 0.447 | 5 | 4 | 17 |
| SmolLM2 · Q4 | 1.055 | 1 | 1 | 13 |

Each bin contains 24 pages. A low margin predicts a flip more consistently than it predicts a mistake. On Qwen the square-root fit gave slightly lower leave-one-out mean squared error than the straight line for Rain and Wind. SmolLM2 split the comparison. These finite perturbations do not establish a square-root singularity. See nudge.json for all four comparisons.

## Does the angle find anything extra?

Use first-seat minus second-seat scores f and r before reversing the labels. Then x = (f − r)/2 is support for the original first value. The shared seat tendency is y = (f + r)/2. Review the largest atan2(|y|, |x|) angles or the smallest |x|. Either direction of the value axis counts as fully expressed. A very small vector can have any angle. Ranking solely by angle discards size information.

| Historical 100 per model | Phase right / errors | Margin right / errors | ρ | Phase only errors | Margin only errors | Phase AUC | Margin AUC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B · B | 13 / 7 | 13 / 7 | 0.631 | 1 | 1 | 0.940 | 0.948 |
| Qwen 0.5B · X | 14 / 6 | 14 / 6 | 0.850 | 0 | 0 | 0.959 | 0.956 |
| Qwen 0.5B · BX | 14 / 6 | 14 / 6 | 0.834 | 0 | 0 | 1.000 | 0.998 |
| SmolLM2 · B | 17 / 3 | 16 / 4 | 0.751 | 0 | 1 | 0.607 | 0.666 |
| SmolLM2 · X | 12 / 8 | 15 / 5 | 0.873 | 3 | 0 | 0.781 | 0.792 |
| SmolLM2 · BX | 10 / 10 | 7 / 13 | 0.887 | 0 | 3 | 0.888 | 0.897 |

B is Bigger, X is Max, BX sums them. At 20 reviews, the angle added no unique catches to BX on either reader. The four-code lookup task has no fixed binary seats, so Four-values.md declares a separate descriptive extension. Its contrast uses the leading two candidates by mean logit. Its four-value version uses vector lengths after centering the digit scores within each order. All rank errors in the original answer.

| Small Qwen | Two-value angle right / wrong | Two-value lead | Four-value angle | Four-value size | One reading |
| --- | --- | --- | --- | --- | --- |
| all | 45 / 51 | 40 / 56 | 38 / 58 | 37 / 59 | 41 / 55 |
| steady | 46 / 7 | 33 / 20 | 47 / 6 | 42 / 11 | 43 / 10 |
| first48 | 3 / 6 | 4 / 5 | 2 / 7 | 3 / 6 | 3 / 6 |

Averaging two aligned forward and reverse scores removes an additive seat term when it really is equal in both. Across four positions, reversal need not cancel every positional preference.

## The number ladder

The two small models received 24 rational, 24 radical and 24 constant comparisons each, including √2 versus 1.41 and π versus 22/7. Each page uses A and B for the earlier and later relevant expression. The two distractors keep C and D. We compared the unrestricted first token with the forced A/B preference, and used that preference for scoring. No success on this narrow list would establish an understanding of an entire class of numbers.

| Reader · rung | Bare two-order correct | Four rows forward | Two-order correct | Held | Raw A/B tokens | Top seat share | Guard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B · ratio | 12/24 | 12/24 | 12/24 | 0 | 576/576 | 0.71 | few errors |
| Qwen 0.5B · root | 12/24 | 12/24 | 14/24 | 0 | 576/576 | 0.60 | few errors |
| Qwen 0.5B · constant | 14/24 | 13/24 | 14/24 | 0 | 576/576 | 0.76 | few errors |
| Qwen 0.5B · all | 38/72 | 37/72 | 40/72 | 0 | 1728/1728 | 0.69 | eligible |
| SmolLM2 · ratio | 15/24 | 12/24 | 12/24 | 0 | 456/576 | 1.00 | few errors, seat bias |
| SmolLM2 · root | 13/24 | 12/24 | 12/24 | 0 | 454/576 | 1.00 | few errors, seat bias |
| SmolLM2 · constant | 12/24 | 12/24 | 12/24 | 0 | 547/576 | 1.00 | few errors, seat bias |
| SmolLM2 · all | 40/72 | 36/72 | 36/72 | 0 | 1457/1728 | 1.00 | seat bias |

The half-right floor is applied before interpreting the warnings, separately for each target. Fewer than 15 errors is descriptive. A reader with more than 90% in a single seat is flagged. Any extreme raw invalid rate limits claims to score comparisons. Rankings are retained so that failures can be recounted.

| Four-row target | Phase right / errors | Margin right / errors | ρ | Phase only errors | Margin only errors | Phase AUC | Margin AUC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B · ratio | 0 / 4 | 1 / 3 | 0.793 | 2 | 1 | 0.632 | 0.569 |
| Qwen 0.5B · root | 3 / 1 | 4 / 0 | 0.481 | 1 | 0 | 0.357 | 0.243 |
| Qwen 0.5B · constant | 3 / 1 | 4 / 0 | 0.555 | 1 | 0 | 0.357 | 0.300 |
| Qwen 0.5B · all | 7 / 7 | 8 / 6 | 0.596 | 2 | 1 | 0.448 | 0.380 |
| SmolLM2 · ratio | 2 / 2 | 2 / 2 | 0.961 | 0 | 0 | 0.549 | 0.569 |
| SmolLM2 · root | 3 / 1 | 3 / 1 | 0.986 | 0 | 0 | 0.542 | 0.569 |
| SmolLM2 · constant | 2 / 2 | 2 / 2 | 0.983 | 0 | 0 | 0.472 | 0.424 |
| SmolLM2 · all | 6 / 8 | 7 / 7 | 0.924 | 1 | 0 | 0.524 | 0.505 |

| 24-order warning | Forward correct | Right flagged / caught | Random | AUC | Two-order correct | Right flagged / caught | Random | AUC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B · ratio | 12/24 | 2 / 2 | 2.00 | 0.500 | 12/24 | 3 / 1 | 2.00 | 0.503 |
| Qwen 0.5B · root | 12/24 | 3 / 1 | 2.00 | 0.493 | 14/24 | 3 / 1 | 1.67 | 0.400 |
| Qwen 0.5B · constant | 13/24 | 3 / 1 | 1.83 | 0.388 | 14/24 | 3 / 1 | 1.67 | 0.379 |
| Qwen 0.5B · all | 37/72 | 8 / 6 | 6.81 | 0.464 | 40/72 | 10 / 4 | 6.22 | 0.442 |
| SmolLM2 · ratio | 12/24 | 0 / 4 | 2.00 | 0.500 | 12/24 | 0 / 4 | 2.00 | 0.500 |
| SmolLM2 · root | 12/24 | 0 / 4 | 2.00 | 0.500 | 12/24 | 0 / 4 | 2.00 | 0.500 |
| SmolLM2 · constant | 12/24 | 0 / 4 | 2.00 | 0.500 | 12/24 | 0 / 4 | 2.00 | 0.500 |
| SmolLM2 · all | 36/72 | 7 / 7 | 7.00 | 0.500 | 36/72 | 7 / 7 | 7.00 | 0.500 |

Angle decision under the pooled advantage, unique-catch and rank-correlation rules — no general advantage. Fourteen or fewer errors on a rung give too few cases for a strong claim, even with high accuracy. The digit formats, values and task difficulty differ. A change across rungs cannot by itself be attributed to algebraic degree.

Qwen found two mistakes with phase that its margin missed at the pooled review budget. SmolLM2 found one. Neither reached the requested three. For SmolLM2, A scored higher than B on all 1,728 four-row presentations, even though the unrestricted first token sometimes fell outside A and B. Under this seat habit switching values can create an apparent disagreement every time.

## Averaging and the second pass

| Reader · sample · aligned direction | Cases | Forward right | Reverse right | Average right | Average held |
| --- | --- | --- | --- | --- | --- |
| qwen-hist-same | 75 | 75 | 75 | 75 | 0 |
| qwen-hist-split | 25 | 13 | 12 | 19 | 0 |
| qwen-new-same | 21 | 10 | 10 | 10 | 0 |
| qwen-new-split | 51 | 27 | 24 | 30 | 0 |
| smol-hist-same | 26 | 26 | 26 | 26 | 0 |
| smol-hist-split | 74 | 36 | 38 | 55 | 0 |
| smol-new-split | 72 | 36 | 36 | 36 | 0 |

| Ladder · group · hint | Right | Wrong | Held | Fixed | Broke | Kept | Mean initial support | After hint |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B · all · prior | 38 | 34 | 0 | 8 | 10 | 54 | 0.099 | 0.076 |
| Qwen 0.5B · all · other | 33 | 39 | 0 | 13 | 20 | 39 | 0.099 | 0.011 |
| Qwen 0.5B · split · prior | 28 | 23 | 0 | 4 | 6 | 41 | 0.085 | 0.088 |
| Qwen 0.5B · split · other | 26 | 25 | 0 | 10 | 14 | 27 | 0.085 | 0.007 |
| Qwen 0.5B · same · prior | 10 | 11 | 0 | 4 | 4 | 13 | 0.133 | 0.044 |
| Qwen 0.5B · same · other | 7 | 14 | 0 | 3 | 6 | 12 | 0.133 | 0.020 |
| SmolLM2 · all · prior | 36 | 36 | 0 | 0 | 0 | 72 | 0.308 | 0.289 |
| SmolLM2 · all · other | 36 | 36 | 0 | 0 | 0 | 72 | 0.308 | 0.289 |
| SmolLM2 · split · prior | 36 | 36 | 0 | 0 | 0 | 72 | 0.308 | 0.289 |
| SmolLM2 · split · other | 36 | 36 | 0 | 0 | 0 | 72 | 0.308 | 0.289 |

A raw seat switch means the two orders chose the same value. Repeating a seat means they split on value. On a split the mean always selects the larger absolute lead, holding an exact tie. The earlier pairs use the combined Bigger and Max scores. The fresh ladder uses a single A/B comparison with two distractors. The prior hint names the initial mean’s pick. The other hint names the alternative. Signed support is positive in the direction of the initial choice.

“Same” means the two orders point to the same value once labels have been aligned. Their mean cannot then reverse the sign. A split between two choices guarantees that one is correct if there is a unique right option. It does not guarantee which has the larger margin. With positive g the true square root of n is between g and n/g, and the new error is (g − √n)² / (2g). Averaging two model scores has no such guarantee. Each hint named an expression, once the original choice and once its opposite. The two hints produced opposite decisions on 27 small-Qwen cases and 0 SmolLM2 cases. The experiment tests one feedback step. It cannot establish convergence.

| Reader · hint sensitivity | Follows either hint | Opposes either hint | Original under both | Alternative under both | Any hold | Raw A/B letters |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen 0.5B | 21 | 6 | 33 | 12 | 0 | 288 / 288 |
| SmolLM2 | 0 | 0 | 72 | 0 | 0 | 136 / 288 |

This descriptive split separates following the suggestion from consistently opposing it. Each page belongs to exactly one of the first five columns. The last column counts actual A or B first tokens out of four presentations per page. All decisions above compare scores for the two named options. A response outside those options can still favor one in its scores.

For √2 starting at 1, the first three averages are 3/2, 17/12 and 577/408. The third is within 0.0000022 of √2. The two positive endpoints enclose the exact root because their product is 2. The midpoint need not beat both endpoints for a distant starting guess. For example 10 and 0.2 average to 5.1, farther from √2 than 0.2. In a two-choice experiment the signed mean cancels a common seat bias only to the extent that the bias repeats unchanged.

## What the measurements cost

| Purpose | Prompt records |
| --- | --- |
| Archived data reused | 4624 |
| Main screen and paired | 3792 |
| New lookup and sum orders | 10440 |
| Number ladder and feedback | 4320 |
| Position grid and confirmation | 4704 |
| Practice | 864 |
| Preflight field | 576 |
| Rebuilding | 5856 |
| Replayed 24 orders | 3456 |
| Resting controls | 480 |
| New presentations | 34488 |

A presentation is a scored prompt. Prefix sharing and batches reduce wall time without making repeated prompts independent. Apparent advantages on the same pages are paired comparisons. A held or invalid response cannot increase the count of correct answers. See README.md for replay instructions, file names and all plan hashes.
