# Six pictures

Open Six-Pictures.html in a browser. Each measured dot has a page ID and value on hover. The six SVGs are editable vectors. The PNG copies are 1,800 pixels wide. All layouts use the same blue for right answers and orange for wrong answers. In Plate 3 the small orange squares count choices of the lookalike. Grey includes every other choice.

## Scope

1. The original 96 four-record lookups per reader, one dot for each forward answer. The horizontal axis counts how many of the 24 permutations agree with that answer. The two readers saw the same pages. All 96 are included per reader, including replies that changed under reversal.
2. The original 48 held-out lookup pages, now historical. The second reading combines two Qwens in three wordings, both record orders. Each reply gets weight gap / (1 + gap), using the distance between the two highest logits. The horizontal axis is the fraction of weight disagreeing with the original SmolLM2 answer. These results do not establish performance on other tasks.
3. Rain, page 4 from the First Flip follow-up. Name and digit are shown as columns. The duplicate moved from the first sentence to just before the question. This one page changes from right to wrong. Across all 96 the two counts are marginal totals for the lookalike, so their difference is a net change. See data/Rain.json for all prompts and first tokens, matched by page.
4. The Meno construction. The four halves of unit squares give a square of area two. Each side has length √2.
5. For radius R = ½ the rolling distance at angle t is Rt. The point on the rim traces x = R(t − sin t), y = R(1 − cos t) above the ground. A full turn covers π along the straight line.
6. The sphere and the opened side of its circumscribing cylinder are to scale. A spherical zone of height h has area 2πrh. For example, at latitude u a thin strip has radius r cos u, meridional length r du and vertical height r cos u du. Its area is 2πr times this height. The same holds on adding the strips. The caps of the cylinder are excluded.

## Rebuild

Run `bash render.sh` followed by `python bind.py` in this folder. Requires Python 3, Inkscape and common system fonts including Liberation and DejaVu. The binder checks the colored coordinates against all 240 input records and verifies each paired Rain prompt has the same sentences. Nothing is uploaded or published.
