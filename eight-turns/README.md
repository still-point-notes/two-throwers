# Eight turns: the recorded answers and how to recount them

This folder holds what two small AI models (Qwen2 Instruct, 0.5B and 1.5B) answered when each of 200 short, made-up questions was asked eight turned ways, and what the same question gave when it was simply repeated.

**To recount:** install Python 3, open this folder and run these. Nothing else is needed, and no model is run.

    python recount.py
    python random_turns.py
    python matched.py

The results we got are beside them, in the files ending `-out.txt`.

- `recount.py` works out the right answer to every question from its own text, then counts the votes.
- `random_turns.py` counts the turned questions when they had the same randomness as the repeats.
- `matched.py` compares the two ways when each gives the same number of answers. These are averages worked out from the recorded odds.

The random replies were drawn at temperature 0.8 from the odds the model gave its first word. The model itself wasn't run eight separate times.

**In the tables:** FIND is the 80 questions about finding a word or number on the page. COMPARE is the 120 about which amount is more. A "tie" is an even split, and "unread" means a reply wasn't one of the two names.

An outside AI ran the test and recorded the answers. We wrote these three scripts and did not run the models again. No outside expert has reviewed this.

Scripts, questions and recorded answers: CC0 1.0. The models have their own licence and are not included.
