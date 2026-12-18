# After the turn: the kit

Open After-the-Turn.html in a browser to replay it offline. Results.md gives the main counts. The scripts and original material are CC0 1.0. Models and runtimes are separate and are not bundled.

## Question

Can a guide tell which of its commitments deserve a second look? Here two distinct two-digit numbers have a cheap, exact ground truth. In actual use, compare integers directly. The exercise tests a review strategy under conditions where we can score every decision.

We ran local quantized Qwen2 Instruct models at 0.5B and 1.5B, with frozen weights, cleared cache between batches, separate sequences, and two greedy tokens. Each pair was asked in both orders. On one wording the model was asked which number is bigger. On the other it was asked which is higher. Both require the larger number. This choice avoids relabelling a spoken answer. An answer must exactly name an offered number twice, unchanged when the order is reversed. Otherwise it is held. Quiet errors are commitments to the wrong number in both orders.

A prior guess was deliberately supplied on some calls. “Self-zeroing” here means hiding the earlier guess and starting a fresh context. It is an engineering analogy. Every prompt had a fresh context, so the experiment only tests the text supplied in the prompt. It cannot establish a change in a mental state. A right hint includes the label and cannot be used to claim a better autonomous system. The 00 control adds the same words and has the same length as the true and false hints. It is also a number, so its effect should be examined.

## What went in

| Recording | Unique pairs in that step | Prompts |
|---|---:|---:|
| Small, two wordings, 96 practice and 192 test | 288 | 1,152 |
| Same small, three added hints, 96 of the test items | 96 reused | 576 |
| Same small, exact repeats | 16 reused | 32 |
| Larger, blind, bigger on the 192 test pairs | 192 reused | 384 |
| Same small, blind, bigger without collecting layer signals | 96 reused | 192 |
| Same small, repeat the margin test | 192 fresh | 384 |
| Larger, reproduction of relay test | 192 reused | 384 |
| **Distinct new pairs and total calls** | **480** | **3,104** |

The 480 are distinct after ignoring order. They exclude the 256 pairs in earlier.json, previous.json and current.json. This checks those three prior comparison manifests. No broader claim about other projects or model pretraining is implied. Four equal strata test numbers with the same tens digit, the same units digit, conflicting digit orders, or matching digit orders. We randomly chose which number appeared first and then ran the reverse. Test IDs 97–192 are the core and 193–288 the remainder. New replication IDs begin at 289. There are no test examples in the fit.

## Reading the pulse

For an accepted pair, look at the first digit that distinguishes the options. Both outputs must have the right common prefix if there is one. The difference of the two offered digit logits measures how far the winner beat the other choice at this position, in that context. This is raw score evidence, not a probability of correctness. We test the weaker of the two leads and their mean. Rank accepted pairs within one batch and wording. Check the lowest fifth, rounded down. Ranking uses only the two leads and ID for ties. The primary comparison uses a uniform sample without replacement of the same size, whose expected yield is budget × wrong ÷ accepted. In recount.json randomTail is the exact one-sided hypergeometric tail for that audit given the fixed batch. It does not model future error rates. The streaming version in the repeat freezes the last margin flagged by the original batch and includes ties.

At the input to that digit, the layer signal is one minus cosine similarity between the final-position residual vectors for the two orders, recorded after each of the 24 blocks. Only accepted pairs enter risk fitting and auditing. Changes subtract the first selected layer from every later selected layer. The bookmark adds that first level back as a feature. A ridge linear model predicts an error indicator, with a separate practice mean and scale for each feature and unpenalized intercept. The penalty of 10 applies to every standardized slope. Algebraically the bookmark plus changes and raw levels carry identical information. The penalty treats those coordinates differently. The secondary ranking measure averages over all error/right pairs, with half credit for ties. Three bigger errors among the accepted practice cases provide little signal for fitting nine or more parameters.

The assignment of cells to blocks is arbitrary, drawn in advance from a fixed seed. The two layouts share seven sensors. The other 100 permutations repeat this comparison on the same records. There is no validated correspondence between a cell in the graph and a layer in Qwen. Every layer still ran. These are tests of this specific choice of measurements, with no causal intervention.

The larger model read every test pair independently. The relay is a replay that selects a subset of those answers, with no label or old guess in either reader's prompt. When asked, the large reader replaces the small answer even if it holds. The third condition also refers the weakest fifth of small commitments. This is a batch policy. No estimates of actual end-to-end speedup or inference energy are made. The combined route makes more total prompts than large alone. With equal prompt costs within each size and no overhead it would cost less only if one small prompt costs under 246/384 of a large prompt in the first batch.

## Geometry is a separate experiment

The model uses the same known 24-cell adjacency and chosen wave rule as the earlier checker. W(t+1) = (I + A/8)W(t) − W(t−1), with 48 unknown starting values. Read from t = 0 with no other inputs. With changes alone a uniform offset is invisible. One saved value means the measured initial value at a sensor, with the same noise as every other reading. This differs from a noiseless external reference.

For raw readings with independent, equal-variance zero-mean noise, the least-squares root mean square error per starting component divided by the noise standard deviation is the square root of the mean inverse squared singular value of the observation matrix. To retain only differences at one sensor, subtract its time average from its measurement rows. This projects out the constant direction at that sensor. It keeps the same information as subtracting its first sample while accounting for the shared noise it introduces. Retaining the first sample restores the raw rows for that sensor. noise.py computes these factors and checks selected ones with 10,000 Gaussian draws. All estimates refer to starting states, with no regularization or prior on the field.

The initial all-layout scan assumed every placement would work by seven snapshots. A rank check failed. The follow-up in layout_noise.py groups all 24,576 placements into 73 orbits using signed coordinate permutations. These relabel the graph, preserve the measurements up to relabelling, and preserve independent equal-variance noise. It checks exact ranks with integers and uses floating point for noise factors. six.py compares the 84 choices of six preserved levels on each of the eight equivalent end-covering layouts, varying the observation window. These counts are related by symmetry and do not constitute independent samples. This comparison was exploratory.

## Recount the saved evidence

Use Python 3.12 and NumPy, with assertions enabled. Set OPENBLAS_NUM_THREADS to 1 for the small matrix operations. From a working copy of this folder run

```sh
sha256sum -c SHA256SUMS
python score.py
python relay.py
python recount.py
python replay_both.py
python noise.py
python layout_noise.py
python six.py
python build.py
```

score.py needs only the exact replies and derived cosine readings. It writes outcomes.csv, risks-B.csv, risks-H.csv and results.json. Higher values in the risk columns get reviewed first. The columns weak and mean are negative margins. The word outcomes use raw text. recount.py independently scores spoken numbers from the two digit token IDs, checks every held-out referral and the ranked lists, and scores the additional run. The raw prompt records are answers.jsonl, large15.jsonl replicate.jsonl and again15.jsonl. They include the prompt, token IDs, and the two token strings. Small runs also include logits for digits 0 through 9. Layer traces for reproduction are represented by probes.json containing each 24-number cosine trace, including repeats. The large intermediate arrays are omitted. To recompute those 24 distances from activations, rerun the matching local model. All 24 layer readings in the report can be rescored without it.

## Optional fresh inference

Use only the matching Linux CPU backend, llama-cpp-python 0.3.38, NumPy 2.5.5 and the GGUF files with the exact hashes in Design.py and second.py. The layer collector uses backend-specific internals. Slight differences in libraries or hardware may change outputs. In a NEW directory copy only the Python, plan files, page.txt, three exclusion manifests, pairs.json and the plan.sha256 file. Never resume over the supplied outputs. Set SMALL and LARGE to the paths to local model files, and run

```sh
export OPENBLAS_NUM_THREADS=1
python record.py "$SMALL"
python score.py --extract
python second.py large 15 "$LARGE"
python relay.py
python replicate.py "$SMALL"
python recount.py
python second_repeat.py again 15 "$LARGE"
python replay_both.py
```

Plan.md preceded the first recording. Second.md was added during that recording before scoring. Replication.md came after the first test scores. Second-repeat.md was added after scoring the small-model repeat but before the second larger recording. The two larger runs were collected in full and held out of the guide score. The .sha256 lists record the local definitions for each phase. No external timestamp or third-party preregistration is claimed. SHA256SUMS covers the finished bundle. No results from this follow-up were incorporated into the frozen release.
