[![Which end holds the Moon? Earth and one lunar position lie on a line through the barycenter. A dashed circle marks the other possible position.](figures/axis.png)](https://xnn.ch/research/lunar-orientation/)

# Recovering the Orientation of the Earth–Moon Pair from Barycentric Acceleration

**Gleb Stepanov** · XNN LLC · XNN Research Paper 001 · Preprint v2 · 12 December 2026

**[Try the interactive experiment](https://xnn.ch/research/lunar-orientation/)** · [Read the paper](paper.pdf) · [Visual guide](guide.pdf) · [Download the data](https://github.com/XNN-LLC/lunar-orientation/releases/download/v2/data.zip) · [Cite](citation.bib)

Imagine you know the distance between Earth and the Moon and the line they lie on. You also know how their common center of mass accelerates. **Can you tell which end of the line the Moon occupies?**

In the idealized problem the answer is yes. Reverse both bodies about their common center. The leading correction to the Sun’s pull stays the same, but a smaller term changes sign. The challenge is to preserve that small signal when estimating the masses and subtracting other forces.

## What a second date changes

A single measurement can eliminate an unknown mass coefficient through projection. The projection also discards part of the signal that distinguishes the two orientations. A second measurement can supply the coefficient instead. Its geometry matters.

| JPL ephemeris | Rows | Projection alone | Previous row | Best earlier geometry | Fixed J2000 |
|:--|--:|--:|--:|--:|--:|
| DE440s | 7,416 | 71 | 82 | **0** | **0** |
| DE430 | 7,416 | 71 | 77 | **0** | **0** |

The last four columns count wrong orientations. Simply using the preceding row made the result worse in both tests. Choosing an earlier date by geometry or using a fixed measurement at J2000 corrected all 71 errors in each test without introducing new ones. Each set covers 7,255 distinct dates. The paper develops these rules after examining the original schedules.

[Inspect the corrected rows](https://xnn.ch/research/lunar-orientation/#recovery) · [Open the table](replication/corrections.csv) · [Compare the rules in the paper](paper.pdf)

## One wrong sign, thirteen noons

The first decision on 1 April in the year 13623 is wrong in this DE441 example. Carry it forward and all thirteen decisions are wrong. Can the other twelve days settle the first one?

[![DE441 at noon TDB, April 1–13 in year 13623. The first vote is negative, the next twelve are positive. Voting changes the first sign to positive.](figures/thirteen-noons.png)](https://xnn.ch/research/lunar-orientation/#voting)

Multiply each initial sign by its axis polarity. This puts all thirteen votes in the same frame. Twelve are positive. Multiply the majority sign by each polarity to recover the orientation for that date. [Omit the first vote and try again](https://xnn.ch/research/lunar-orientation/#voting).

The rule links consecutive days when crossing the reference plane would require the signed elevation to change by more than **20° per TDB day**. The study chose this limit retrospectively. Recovery requires that limit to hold and a correct majority in every linked block. Later dates can revise earlier decisions.

## How far does the result extend?

- **Exact result.** For two fixed, unequal positive point masses with a given barycenter, line and separation, the two orientations give distinct barycentric accelerations in the inverse-square field of one known point source, provided both configurations avoid the source. Theorem 1 proves this at finite separation.
- **Numerical result.** Across four DE441 daily grids, after a retrospective radial solar adjustment, projection missed 472,785 signs and the fixed J2000 rule missed 11. Voting separately for each method within each grid reproduced all **44,400,120** reference signs with no ties.
- **Scope.** Each fitted ephemeris supplies both the inputs and the reference signs. The four grids sample the same trajectory. These tests measure retrospective reconstruction within the model. Independent observations would be a separate test.

[Explore the four grids](https://xnn.ch/research/lunar-orientation/#grids) · [Inspect the mass estimate](https://xnn.ch/research/lunar-orientation/#mass) · [Run the original experiment](https://xnn.ch/research/lunar-orientation/#experiment)

## Check the published examples

Download the [repository snapshot](https://github.com/XNN-LLC/lunar-orientation/archive/refs/tags/v2.zip), extract it, and run this from the extracted directory with Python 3.

```sh
python replication/verify_extended.py
```

The check uses the Python standard library. It verifies 142 corrected records, four grid summaries, two 13-noon examples and three mass offsets. The [replication notes](replication/) distinguish these checks from a full rerun. The original JPL kernels and the 44 million input rows are outside this archive.

## Citation and correspondence

Gleb Stepanov (2026). *Recovering the Orientation of the Earth–Moon Pair from Barycentric Acceleration*. XNN LLC, XNN Research Paper 001, preprint v2. [Permanent article page](https://xnn.ch/research/lunar-orientation/)

[BibTeX](citation.bib) · [Citation metadata](CITATION.cff) · [Version 2 release](https://github.com/XNN-LLC/lunar-orientation/releases/tag/v2) · [Earlier edition](https://xnn.ch/research/lunar-orientation/v1/)

For a discrepancy, [open an issue](https://github.com/XNN-LLC/lunar-orientation/issues/new) with the ephemeris, date, time scale and rule you used. For extended replication materials, contact [main@xnn.ch](mailto:main@xnn.ch).

© 2026 XNN LLC. [Rights and attribution](RIGHTS.md)

