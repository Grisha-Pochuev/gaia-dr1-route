# Three Shorter Tours for the Gaia DR1 Traveling Salesman Benchmark

**Grisha Pochuev** · December 2026 · Technical report for review  
[https://github.com/Grisha-Pochuev](https://github.com/Grisha-Pochuev) · [https://t.me/let_people_dance](https://t.me/let_people_dance)  
[n_854@mail.ru](mailto:n_854@mail.ru)

## Abstract
We report three distinct Hamiltonian cycles for the University of Waterloo’s `gaia2079471` instance. Each is **2.7 parsecs shorter** than the published reference: **28,884,349.7 parsecs** versus **28,884,352.4 parsecs**, under the benchmark’s distance rule. They differ by 174–342 undirected edge replacements pairwise, so they are not rotations or reversals of the same tour. The full vertex orders are provided separately as uncompressed text. Direct scoring with exact integer arithmetic and a second check using squared-distance inequalities agree on each tour and the Waterloo control. The result is a feasible upper bound, not a proof of optimality.

## Introduction: search campaign and compute budget

The GitHub Actions campaign comprised **321 catalogued workflow runs** between **7 September and 17 December 2026 UTC** [6]. This counts workflow run IDs, not individual jobs: it includes pilots, solver comparisons, synthetic or infrastructure checks, failed runs and cancellations. Local work and other computing services are not counted. Across these IDs, GitHub returned **4,908 job records**; **4,904** had both a runner assignment and a usable start/end interval; the remaining four jobs were skipped without a runner.

| How time is counted | Observed amount |
|---|---:|
| Sum of runner-job durations, including parallel jobs | **15,854 runner-hours** |
| Sum of first-to-last job spans per workflow attempt | 877 hours |
| Clock time with at least one recorded job active | 849 hours |
| Nominal capacity of jobs on identified standard runners | **63,416 vCPU-hours** |

The runner-hour sum includes setup and artifact handling but excludes queues before job start. The second row does not double-count parallel jobs within an attempt, but can count concurrent attempts separately and includes gaps inside an attempt. The third row merges overlapping runner intervals across the entire campaign. Capacity is runner time multiplied by the documented number of virtual CPUs for its runner label [7]. It is **not measured process CPU time** or billed usage. Whole-campaign CPU utilization was not available.

The search evolved from local windows to connectivity-aware recombination of several tours.

### Search chronology

In September we built banks of alternative tours. In October we tested Lin–Kernighan-style local search, then switched to regional genetic search with edge-assembly crossover (EAX) and combined compatible changes from separate windows. The staged search reached **28,884,351.8 parsecs** in October. November experiments varied which parts could move and compared window sizes. Enlarging matched 80,000-point windows to 150,000 points did not, on its own, produce a shorter tour in those comparisons. Continued search brought the incumbent to 28,884,349.8 parsecs, then shaved off another 0.1 parsec in an 80,000-point window.

Once strict improvements stalled, we experimented with graphs on the endpoints of retained paths, choosing connections jointly rather than optimizing isolated windows. A lower-cost selection of edges was discarded if it formed several disconnected cycles. One Actions run combined 19 equal-cost tours; a later 20-model sweep admitted all three tours in this report and added new links. Neither lowered the incumbent. The exact checks and negative results in those models do not exclude improvements elsewhere in the full instance.

## 1. Instance and objective
The benchmark is a symmetric, three-dimensional traveling salesman problem derived from Gaia DR1/TGAS and supplemented with HYG/Hipparcos entries [1, 2]. Waterloo publishes 2,079,471 indexed positions, including two entries for the Sun. The vertex identifiers, not the coordinate triples, define the permutation: coincident positions are separate visits, and their edge may cost zero. For an ordering p₁,…,pₙ, close the tour with pₙ₊₁ = p₁. Round the Euclidean length of each edge to the nearest 0.1 parsec, then sum those lengths, including the closing edge. Rounding only the total would produce a different objective.

| Tour | Length (parsecs) |
|---|---:|
| Waterloo reference | 28,884,352.4 |
| Previous project incumbent (m26) | 28,884,349.8 |
| A, B and C, each | **28,884,349.7** |
| Saving versus Waterloo | **2.7** |

The reference was not merely copied from the challenge page: its published permutation was scored on the same coordinate file as the three released tours. This report concerns the discrete benchmark, not measurement accuracy or the distance of a physical trip.

## 2. How the shorter tours were obtained
### Local windows and recombination
The search started from the Waterloo tour. The point set makes whole-instance branching expensive, so much of the experimental search opened selected windows and held the remainder of the route fixed. Retained outside paths must still be traversed, even when their endpoints are reconnected in a different order or orientation. Early experiments used Lin–Kernighan-style local search [3] and later genetic search with edge-assembly crossover (EAX) [4] in windows, followed by full-tour checks. EAX takes compatible alternating sets of edges from two tours; an exchange can preserve degree two without preserving connectivity. The workflow therefore treated recombination as candidate generation, not certification.

The archived October runs include a compatible combination of two local changes giving 28,884,352.1 parsecs. Subsequent window searches and recombination reached 28,884,349.8 parsecs. In one important merge, the locally selected edge changes initially produced two cycles; reconnecting them without increasing the score gave a feasible tour. Adding two local savings without checking their joint reconnection would not have justified that result.

### The final 0.1 parsec: tour A
The archived B74/o137 run was a continuation in an 80,000-point window. The confirmed cycle improved the previous full incumbent from 28,884,349.8 to 28,884,349.7 parsecs. Its edge-set difference from the archived m26 contains 338 deletions and 338 insertions touching 659 vertices; these numbers describe the difference between the saved full tours, not the length of one internal solver move. The route was reconstructed from that difference and rechecked as a complete permutation. A is the primary submission candidate in this package.

### Two equal-length alternatives
**Tour B** isolates a useful part of the final historical change. Partition the deleted and inserted edges by connected component in their common vertex set. The archive found 54 such groups. Replaying one 162-replacement group on m26 is sufficient to obtain the same score as A. The published B was reconstructed using the archived signed difference from A and checked against the archived undirected-edge fingerprint. This explains the final 0.1-parsec improvement in hindsight. B does not save another 0.1 parsec beyond A, and the analysis does not imply that every improving route needs 162 replacements.

**Tour C** comes from a separate reinsertion experiment using a different starting cycle of the same score. It combines two open path segments, choosing their order and orientation, and inserts the resulting path at a host edge while retaining other previously selected paths. Two archived trial inputs led to the same stored binary route; they are counted once. Its raw binary fingerprint matched the archived replay log before conversion to text.

## 3. Distinctness and post-improvement searches
Let E(T) be the set of unordered edges of a cycle T. The distance between two cycles in the following tables is the number of edges present in the first but absent from the second. The counts are symmetric because both cycles have the same number of edges. Taking the full symmetric difference would double the entries. Rotating or reversing an ordering has distance zero.

| Released tour | Replacements versus Waterloo | Replacements versus m26 |
|---|---:|---:|
| A | 2,539 | 338 |
| B | 2,363 | 162 |
| C | 2,686 | 504 |

| Compared tours | Undirected replacements |
|---|---:|
| A and B | 176 |
| A and C | 174 |
| B and C | 342 |

The equal-score alternatives illustrate why a search can keep exploring after reaching a numerical plateau: different edges expose different candidate exchanges. They do not, by themselves, imply any further reduction. The private research log records other equal-cost candidates, including many variants from small local exchanges. This release contains the three full tours reconstructed and individually reverified here; it is not a census of all ties or a claim that only three such cycles exist.

### What did not improve the upper bound
The project compared matched search windows of 80,000 and 150,000 points, tried recombining changes across several regions, and branched exactly on selected sets of cut endpoints while retaining fixed paths. The larger windows did not deliver a shorter full tour in the matched tests. Exact exclusions apply only to the specified candidate edges and fixed paths, not to the complete graph.

One rejected candidate appeared 0.8 parsec shorter than the incumbent but had three disconnected cycles. When the large cycle’s vertex order was fixed, re-inserting the nine vertices from the two smaller cycles added at least 34.0 parsecs in the tested model, versus a budget of 28.9 parsecs for tying the incumbent. The reconstructed tour measured 28,884,354.8 parsecs, or 5.1 parsecs longer than the incumbent. Different repairs are not ruled out; the example explains why a score attached to a cycle cover is not evidence of a shorter tour.

## 4. Verification and data availability
Each plain-text route has 2,079,471 lines, one integer ID per line. The text starts at vertex 1 and uses the direction with the smaller of its two neighbors first. There are no headers or repeated closing IDs. The verifier rejects duplicates, out-of-range IDs and missing vertices. Only a permutation interpreted with its closing edge is scored. Each file is 15,524,664 bytes (about 14.8 MiB) and can be inspected without decompressing anything.

After conversion to parsecs, the official coordinates can be represented exactly as multiples of 0.0000001 parsec. Let Q be the squared separation in that integer representation, and set S = 1,000,000. The rounded edge length in parsecs is 0.1 × [(isqrt(4Q) + S) // (2S)], where // is integer division. A second implementation independently reads and validates the permutation, proposes each rounded edge length 0.1w parsecs, and checks exact bounds: max(0, 2w−1)²S² ≤ 4Q < (2w+1)²S². These bounds prove that every proposed rounded edge cost is correct, even at a rounding boundary. Both methods agree on the controls and all three routes.

Download Waterloo’s XYZ file [1], put it next to the plain-text tour files and run:

    python3 verify-pc.py gaia2079471.xyz.txt.gz gaia2079471.288843497.A.tour.txt

The verifier reports `parsecs=28884349.7`.

Repeat with suffixes B and C. The route files, verifier, result table and SHA-256 manifest are separate downloads. `route-metadata.json` gives the full text hashes and an orientation-invariant fingerprint of each edge set. The public verifier reproduces the result without rerunning the original heuristic search. The coordinates are deliberately linked to their official source rather than copied into the deposit.

## 5. Limits of the result
All three tours establish the same upper bound. Even a decisive local test leaves the global question open. The Waterloo challenge page [5] reports a certified lower bound of 28,884,137.8 parsecs. That leaves a gap of 211.9 parsecs between its lower bound and the upper bound reported here. That gap neither proves that another reduction exists nor rules one out. This report does not claim a global optimum or independent acceptance of a challenge submission.

## References
1. University of Waterloo, [Gaia DR1 data and computing distances](https://www.math.uwaterloo.ca/tsp/star/gaia1_data.html).
2. T. L. Astraatmadja and C. A. L. Bailer-Jones, [Estimating Distances from Parallaxes. III. Distances of Two Million Stars in the Gaia DR1 Catalogue](https://doi.org/10.3847/1538-4357/833/1/119), *The Astrophysical Journal* 833, 119 (2016).
3. K. Helsgaun, [An effective implementation of the Lin–Kernighan traveling salesman heuristic](https://doi.org/10.1016/S0377-2217(99)00284-2), *European Journal of Operational Research* 126, 106–130 (2000).
4. Y. Nagata and S. Kobayashi, [A Powerful Genetic Algorithm Using Edge Assembly Crossover for the Traveling Salesman Problem](https://doi.org/10.1287/ijoc.1120.0506), *INFORMS Journal on Computing* 25, 346–363 (2013).
5. University of Waterloo, [Gaia DR1 challenge, reference score and lower bound](https://www.math.uwaterloo.ca/tsp/star/gaia1_challenge.html).

6. Pochuev, [Gaia DR1 GitHub Actions run catalogue](https://github.com/Grisha-Pochuev/gaia-dr1-route/blob/main/RUN_CATALOG.md); [public Actions history](https://github.com/Grisha-Pochuev/discrete-math-workspace/actions).
7. GitHub, [standard GitHub-hosted runner specifications for public repositories](https://docs.github.com/en/actions/reference/runners/github-hosted-runners#standard-github-hosted-runners-for-public-repositories).
