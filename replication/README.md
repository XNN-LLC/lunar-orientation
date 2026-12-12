# Check the examples in the preprint

Run the following command from the top of this repository with Python 3. No third-party packages or network access are required.

```sh
python replication/verify_extended.py
```

Expected output

```text
Passed: 142 corrected records, four grid summaries, two 13-noon blocks, three mass offsets.
```

## What you can test

| File | What it contains |
|---|---|
| [corrections.csv](corrections.csv) | 71 projection errors in DE440s and 71 in DE430. Each set spans 70 distinct error dates. The two sets share 67 series–date pairs. |
| [grids.csv](grids.csv) | Separate counts for the 00, 06, 12 and 18 hour TDB grids in DE441 after the radial solar adjustment. |
| [evidence.json](evidence.json) | The records checked by [verify_extended.py](verify_extended.py), including the two blocks, measurement units, assumptions and mass estimates. |
| [initial.zip](initial.zip) | The original experiment. Extract it to a separate directory and follow its own README. Its calibrated joint rule and the single-row projection in Table 10 are different tests. |
| [README.txt](README.txt) | Original notes packaged with the data on xnn.ch. |

## Reproduce a vote by hand

In the first entry of `local_blocks` in [evidence.json](evidence.json), the time is noon TDB on Julian day 6696849. The table covers that day and the following twelve noons.

1. Multiply each `raw` sign by its `polarity`. The sum of the thirteen products is **+11**.
2. Leave out the first day. The remaining twelve votes sum to **+12**.
3. In either calculation the majority is positive. Multiply each polarity by +1. The first sign changes from −1 to +1. All twelve others stay the same.

The two examples illustrate Proposition 8. The rate bound links the days. Deciding which of two possible sign sequences is correct still requires a majority of correct initial signs in each block.

## Scope and provenance

These six original files match the contents of [data.zip on xnn.ch](https://xnn.ch/research/lunar-orientation/data.zip). The release preserves the ZIP itself. The standard-library check tests the supplied extracts and aggregate arithmetic. A full rerun requires the JPL kernels and the extended calculation. See Sections 11 and 12 of the [preprint](../paper.pdf) or contact [main@xnn.ch](mailto:main@xnn.ch).

[Public file hashes](https://xnn.ch/research/lunar-orientation/checksums.txt) · [Repository file hashes](../SHA256SUMS) · [Back to the paper](../README.md)

