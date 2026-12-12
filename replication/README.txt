XNN Research Paper 001 / Preprint v2 / 12 December 2026
Gleb Stepanov, XNN LLC   |   main@xnn.ch
https://xnn.ch/research/lunar-orientation/

Run python verify_extended.py in this directory with Python 3. The script
checks 142 corrected records, the overlap by series and date, the sums
of the published grid counts and the three mass offsets. It recomputes
the two 13-noon votes, including the result with the target omitted.

evidence.json contains the selected records, units and assumptions.
corrections.csv lists only projection errors. The previous column is the
answer with the previous row. The online column uses the best earlier
geometry. Centered differences still use velocities on both sides of
each target. The pair column uses the fixed J2000 measurement.
grids.csv records counts by TDB hour after the radial adjustment.
In local_blocks, raw * polarity gives a vote for the side of the plane.
Multiply its block majority by each polarity to obtain output.
The four recorded sign digests are shared by both voted methods and
the corresponding reference sequence, one per daily grid.

For the original experiment, extract initial.zip into an empty folder.
Follow its README. Its 7,416 rows include repeated dates. The original
calibrated joint rule and the single-row projection are distinct tests.

These extracts check the reported examples and arithmetic. The 44,400,120
input rows, original JPL kernels and full extended calculation are outside
this download. For replication materials contact main@xnn.ch. See sections
11 and 12 of the preprint for the protocol, assumptions and limitations.

Copyright 2026 XNN LLC. Original notices in initial.zip remain in force.
