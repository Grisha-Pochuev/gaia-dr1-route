# Gaia DR1 · Three shorter traveling-salesman tours

Three verified closed tours, each **28,884,349.7 parsecs** long under the Waterloo metric. They are **2.7 parsecs shorter** than the [published reference](https://www.math.uwaterloo.ca/tsp/star/gaia1_challenge.html) and each visits all **2,079,471** vertex IDs. This is a feasible upper bound, not a proof of optimality.

| Material | File |
|---|---|
| Technical report | [PDF](Gaia-DR1-Pochuev.pdf) · [Markdown](manuscript.md) |
| Plain-text tours | [A](gaia2079471.288843497.A.tour.txt) · [B](gaia2079471.288843497.B.tour.txt) · [C](gaia2079471.288843497.C.tour.txt) |
| Verification | [Python verifier](verify-pc.py) · [Route metadata](route-metadata.json) · [SHA-256](SHA256SUMS) |
| 321 public Actions runs | [Catalogue](RUN_CATALOG.md) · [CSV](RUN_CATALOG.csv) |
| Compute accounting | [Summary](COMPUTE_SUMMARY.json) · [Individual job timings](JOB_TIMINGS.csv) |

## Verify
Download Waterloo's [published XYZ coordinates](https://www.math.uwaterloo.ca/tsp/star/data/gaia2079471.xyz.txt.gz), then run:

```sh
python3 verify-pc.py gaia2079471.xyz.txt.gz gaia2079471.288843497.A.tour.txt --expect-parsecs 28884349.7
```

Grisha Pochuev  
https://github.com/Grisha-Pochuev  
https://t.me/let_people_dance  
n_854@mail.ru
