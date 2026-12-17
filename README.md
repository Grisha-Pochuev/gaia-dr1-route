# Gaia DR1 · Three shorter traveling-salesman tours

Three verified closed tours, each **28,884,349.7 parsecs** long under the Waterloo metric. They are **2.7 parsecs shorter** than the [published reference](https://www.math.uwaterloo.ca/tsp/star/gaia1_challenge.html) and each visits all **2,079,471** vertex IDs. This is a feasible upper bound, not a proof of optimality.

## Compare the three tours in 3D

[**Download the interactive 3D model**](gaia-route-3d.html) (use **Download raw file** on GitHub), then open it in a browser. It runs offline in one file.

- **New Route A / B / C** switches between the three shorter tours without moving the camera.
- **Compare Links**, **Before** and **After** show changed links only. The viewer starts at a readable six-star example. Use **Group 2** to return to it; there, three replacements save 3.3 pc locally.
- **All Stars** displays the full 2,079,471-entry catalogue. On the full-field view, short changed links can overlap; zoom in to inspect them.
- **Public Route (Waterloo)** shows the full published reference cycle, including all 2,079,471 connections with WebGL. The full A/B/C tours are supplied as TXT below; their 3D views focus on the changes rather than drawing each full route.

| Verified route | Waterloo connections replaced | Stars incident to a changed connection | Removed → added length |
|---|---:|---:|---:|
| [A · TXT](gaia2079471.288843497.A.tour.txt) | 2,539 | 4,915 | 23,823.6 → 23,820.9 pc |
| [B · TXT](gaia2079471.288843497.B.tour.txt) | 2,363 | 4,572 | 21,114.1 → 21,111.4 pc |
| [C · TXT](gaia2079471.288843497.C.tour.txt) | 2,686 | 5,191 | 25,092.4 → 25,089.7 pc |

No star moved. Only its route connections changed. Common undirected edges cancel in the comparison, so each row accounts for the full **2.7 pc** saving at Waterloo's per-edge rounding. The three tours have the same total length but different edge sets.

The strongest connected group of changed edges saves **5.8 pc** in each variant; other groups together add **3.1 pc**, leaving **2.7 pc** net. A group is a connected component of the changed undirected edges, not a claim that it can be substituted on its own while keeping one complete tour.

- [Six-star detail (GLB)](gaia-route-A-detail.glb) · [Largest saving group (GLB)](gaia-route-largest-saving.glb). Both open in Blender and other glTF-compatible viewers.
- [Model methods and reproducibility](route-model-method.md).

## Research materials

| Material | File |
|---|---|
| Technical report | [PDF](Gaia-DR1-Pochuev.pdf) · [Markdown](manuscript.md) |
| Verification | [Python verifier](verify-pc.py) · [Route metadata](route-metadata.json) · [SHA-256](SHA256SUMS) |
| 321 public Actions runs | [Catalogue](RUN_CATALOG.md) · [CSV](RUN_CATALOG.csv) |
| Compute accounting | [Summary](COMPUTE_SUMMARY.json) · [Individual job timings](JOB_TIMINGS.csv) |

## Verify
Download Waterloo's [published XYZ coordinates](https://www.math.uwaterloo.ca/tsp/star/data/gaia2079471.xyz.txt.gz). Check the downloaded files with `sha256sum -c SHA256SUMS` and verify the lengths of all three tours:

```sh
for variant in A B C; do
  python3 verify-pc.py gaia2079471.xyz.txt.gz \
    "gaia2079471.288843497.${variant}.tour.txt" --expect-parsecs 28884349.7
done
```

Grisha Pochuev  
https://github.com/Grisha-Pochuev  
https://t.me/let_people_dance  
n_854@mail.ru
