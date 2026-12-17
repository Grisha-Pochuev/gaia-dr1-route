# Reading the Gaia DR1 route models

[Download the offline interactive model](gaia-route-3d.html) and open it locally in a browser. Select **A, B or C**, then choose **Compare**, **Before** (Waterloo) or **After** (the chosen route). Drag to orbit, scroll or use +/− to zoom. Start with **Group 2**, where the six original positions are easy to see. Select **All changes** for the overview, or hover on an affected vertex to read its original index and coordinates.

The downloadable viewer also embeds the entire catalogue in the published Waterloo traversal order. **Public Route (Waterloo)** draws the full closed reference cycle with WebGL. **All Stars** enables the full point cloud; in the default point quality it may sample background points during movement. The colored difference links remain selected when you move or zoom, and their counter distinguishes links in frame from links outside the current view. The full rendering is for the public reference only; A/B/C show their differences from it. Compact display coordinates can differ by up to about 0.0081 pc per axis; exact edge scoring and changed-edge endpoint data are unaffected.

The optional color-coded, solid-geometry glTF models are [the six-star example](gaia-route-A-detail.glb) and [the largest net-saving group](gaia-route-largest-saving.glb). Both groups are identical in A, B and C. A native 3D viewer or Blender can open these `.glb` files. Under their scene nodes, hide **Waterloo only - removed** or **Alternatives A B C - added** to switch views. The coordinate scale is one scene unit per parsec, not per metre; tube thickness and point marker sizes are illustrative. GLB stores the vertices translated and rotated into its y-up convention, with the original origin recorded in metadata. It does not include the entire tour.

## Numerical inventory

| Route | Removed / added links, each | Touched vertices | Changed links before → after (pc) | Connected groups | Groups that save (pc) | Groups that add (pc) | Net difference (pc) |
|:---|---:|---:|---:|---:|---:|---:|---:|
| A | 2,539 | 4,915 | 23,823.6 → 23,820.9 | 366 | −17.4 | +14.7 | **−2.7** |
| B | 2,363 | 4,572 | 21,114.1 → 21,111.4 | 313 | −17.0 | +14.3 | **−2.7** |
| C | 2,686 | 5,191 | 25,092.4 → 25,089.7 | 416 | −23.7 | +21.0 | **−2.7** |

**Six-star example (Group 2):** 88.1 → 84.8 pc, saving 3.3 pc. This is one part of the accounting, not another 3.3 pc beyond the full-route saving.

| Waterloo removed edge | Length (pc) | Added edge | Length (pc) |
|:---|---:|:---|---:|
| 1750057 — 1750118 | 25.5 | 1750057 — 1750190 | 31.7 |
| 1750190 — 1750386 | 31.9 | 1750118 — 1750417 | 23.3 |
| 1750411 — 1750417 | 30.7 | 1750386 — 1750411 | 29.8 |

**Largest net-saving group (Group 1):** 202 removed links and 202 added links, 392 touched vertices, 1,981.2 → 1,975.4 pc (**−5.8 pc**). Other groups introduce both gains and losses; summing all of them yields exactly −2.7 pc for each complete tour.

Each link is unordered, including closing links. Removed and added edges are the two directed set differences on unordered vertex pairs. The groups are connected components of their union on the touched vertices, recomputed separately for each route. A group need not be a single solver move or independently preserve one full Hamiltonian cycle. No stars moved. Identical links cancel in the score difference; the model shows all changes but only a deterministic sample of shared links in the overview and nearby shared links in a zoomed group. Shared gray links are not a full rendering of the 2,079,471-link tour.

## Reproduce

Inputs are the [official coordinates](https://www.math.uwaterloo.ca/tsp/star/data/gaia2079471.xyz.txt.gz), the published **28,884,352.4 pc** reference tour linked on Waterloo's [challenge page](https://www.math.uwaterloo.ca/tsp/star/gaia1_challenge.html), and the three repository tour TXT files. The reference and the coordinates may be plain or gzip-compressed.

Run from the repository root with Python 3.11+ and NumPy:

```sh
python build-route-model.py gaia2079471.xyz.txt.gz waterloo.tour.txt.gz . model-output --verify-baseline
```

The generator validates the four full permutations, uses the exact Waterloo rounding rule per edge (integer square root, 0.1 pc), independently recomputes the reference cost with the flag above, and verifies each of the three −2.7 pc deltas. It emits the self-contained viewer, both GLB models, and a machine-readable `route-changes.json` with catalog vertex IDs, original integer XYZ values, and edge costs in tenths of a parsec. This generator reproduces the comparison geometry. The newer all-stars and full-Waterloo viewer embeds the same comparison geometry plus a compact point cloud; the released HTML opens offline without a library download or network connection. To independently score each complete tour, also run [verify-pc.py](verify-pc.py) with the original coordinates and the corresponding TXT.

The viewer does not claim the tours are globally optimal or that the challenge organizers have accepted a submission.
