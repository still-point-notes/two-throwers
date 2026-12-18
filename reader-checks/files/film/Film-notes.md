# Through Zero

A silent film in nine scenes · 2 minutes 42 seconds

Source — The person's star, centre and inward-turn images and a film request. The measurements reuse the original lookup archives as named in the pictures brief. The film is separate from the pictures release. The geometry is a model and the final scenes are symbolic.

| Start | Scene | How it was made |
|---|---|---|
| 0:00 | Star | Interlaced cube corners of even and odd parity give each tetrahedron. Their eight common half-space constraints reduce to the unit ball in the sum of absolute coordinates. Its vertices are the six signed coordinate unit vectors. The projection looks along the (1,1,1) diagonal. |
| 0:16 | Crossing zero | Align that diagonal to z. Set w to zero and rotate in the z,w plane. The projected depth scales by cos θ and the hidden coordinate by sin θ. At a quarter turn the projection is planar. The solid remains intact in four dimensions. |
| 0:34 | Field | The regular 24-cell uses eight signed unit vectors and sixteen sign choices of (½,½,½,½). Intersect every octahedral facet with a moving hyperplane of fixed fourth coordinate. The next diagram switches to the graph of cell centres. Its 6 / 12 / 6 groups are layers of this graph. They are distinct from the sliding section. |
| 0:53 | Pulse | Let A be the adjacency matrix and P = A/8. The simple average evolves by P. The wave shown follows u(t+1) = 2u(t) − u(t−1) + (P − I)u(t)/4, with identical initial and previous unit impulses on one cell. This explicit reconstruction gives 0.81651167 in the far layer at step ten. The signed wave is not a probability. The coefficient was chosen to reproduce the example in the brief. Many choices are possible. |
| 1:12 | Blind spot | The nine working sites give 48 independent measurements over six times. Move two middle sensors and the rank falls to 46. Removing the nine sensors AND their nine antipodes leaves the six shown, in two triangles or a hexagon. The alternating hexagon has adjacency eigenvalue −2. Its moving highlight traces the support of a standing pattern. |
| 1:33 | Two moves | j ↦ j+1 and j ↦ −j on twelve positions generate exactly 24 distinct functions, all j ↦ ±j+k. The equal number of cells is a separate count. |
| 1:47 | Measurements | First plot from qwen-orders.csv, 96 lookups. Second from fresh-receiver.csv, 48 prior lookups. Position follows the score, with vertical stacking. The two-step addition check had too few right answers for a strong general verdict. |
| 2:12 | Three temples | The star, field and inward view are the person's interpretation. The wording associated with Exodus 25:8 is an inward reading. The diagram is not a reconstruction of historical buildings. |
| 2:28 | Closing | A schematic heartbeat, a shared mistake, a crucible and a figure with the star at its chest. These are images for the ideas. |

Run `python build.py` for HTML. The Python code verifies cell incidences, cross-layer links, observation ranks for the exact rule in the movie, signed weights and the number of ring actions. To render MP4, install Python Playwright, a compatible Chromium binary and FFmpeg with libx264. Set CHROMIUM to the absolute binary path, then run `python render.py video`. The standalone HTML has no network or package dependencies.
