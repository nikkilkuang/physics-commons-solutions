**Limit on between the small coils only** (`code/semi.py`, `code/semi_minima.py`). Without any limit the small coils lie on top of each other, and opening this contact costs a factor of 2 in every family; the crossings of the giant coils cost much less. Therefore the 27 families were followed once more with the coil-coil limit acting between coils that link neither the plasma nor the machine axis (images included), all other pairs free: 805 descents from all their ghost minima, the small coils moved apart to six sides. A design at the full limits always lies above a minimum of this landscape, so a family needs a value below 1.186e-10 here to compete. Minima found:

| J, limit between small coils only | Families that lead there |
|---|---|
| 0.95e-10 | 1, 2, 5, 6, 11, 16 |
| 1.24e-10 | 2, 3, 5 |
| 1.49e-10 | 8, 11, 24 |
| 1.51e-10 | 1, 19 |
| 1.59e-10 | 11 |
| 1.61e-10 | 20 |
| 1.66e-10 | 1, 19 |
| 1.68e-10 | 17 |
| 1.73e-10 | 11 |
| 1.80e-10 | 8, 11, 24 |

These descents miss minima: some families have designs at the full limits (table above) that are better than their value here. Therefore the same was done from every design that ever converged at the full limits (`code/semi_pool.py`, `code/semi_deep.py`): 36,499 end designs of all deep runs, 1,235 different ones with J below 4.2e-10 followed. They end in 91 minima; the lowest are

| J, limit between small coils only | Designs that lead there | Best J of them at the full limits |
|---|---|---|
| 0.95e-10 | 104 | 1.19e-10 |
| 1.26e-10 | 73 | 1.51e-10 |
| 1.49e-10 | 75 | 1.89e-10 |
| 1.51e-10 | 14 | 1.58e-10 |
| 1.55e-10 | 5 | 2.20e-10 |
| 1.57e-10 | 1 | 2.12e-10 |
| 1.60e-10 | 32 | 2.10e-10 |
| 1.67e-10 | 4 | 2.33e-10 |

Only the first is low enough to compete with the submitted design, and the submitted design lies in its basin. So does the best design with other coil types (one giant and one modular coil, 1.33e-10): when coils may pass through each other, the number of their turns around the machine axis can change.

Its four crossings closed slowly with all 16 combinations of sides (`code/semi_close.py`, 96 closings; A: coil 2 with its own image, B and C: the closer and the wider one of the two crossings of coil 1 with coil 2 or its image, D: coil 1 with its own image):

| Crossings led past on the other side | J at the full limits |
|---|---|
| A | 1.192e-10 |
| none | 1.197e-10 |
| C | 1.223e-10 |
| B | 1.224e-10 |
| B + C | 1.318e-10 |
| A + C | 1.330e-10 |
| A + B | 1.330e-10 |
| A + B + C | 1.408e-10 |
| the other 8 (D among them) | 2.3e-9 or more |

Below 1.186e-10 17 variants of this minimum are known (4 groups by the wider criterion, distance 0.06, of the counts below), all within a descriptor distance of 0.07 of the lowest one. Each was closed with all 16 combinations of sides (`code/semi_low.py`, `code/semi_close.py`, 272 closings, the six best of each continued to 3,500 iterations). The best closings of 16 of them end between 1.1860e-10 and 1.192e-10 in the batched engine (the submitted design has 1.1859e-10 there), 4 of them within 0.05 % of the submitted design and none below it; the last one ends at 1.241e-10.

Sorted by how the coils are linked (`code/linktype.py`), all closings below 2.07e-10 show 6 different linking patterns, and every one of them was reached from all 17 variants. Their lowest values: 1.186e-10, 1.197e-10, 1.223e-10, 1.319e-10, 1.330e-10, 1.408e-10. The first is the pattern of the submitted design. The other eight combinations, those with crossing D on the other side, are poor local minima: 128 of these closings continued for 2,500 iterations without any threshold (`code/close_more.py`) stay at 2.3e-9 or more.

The low values of the designs with rings around the axis cannot be used. There the rings and the large loops pass through each other at 5 to 13 places (basin of the submitted design: 4), and this is expensive to undo: 10 low minima with rings (1.24e-10 to 1.64e-10) were closed in 736 ways (`runs/th_calib/semi_close_ring.npz`, `semi_close_ring1.npz`); 9 of them end at 9.71e-10 or more at the full limits, one reaches 2.03e-10. In the other kinds the crossings cost a factor of 1.05 to 1.4.

Search for further minima of this landscape. The exploration engine judges new designs here (20 iterations at a time, a falling limit at every age), the survivors are followed with the batched SQP engine (14,031 descents in all, `code/semi_stream.py`, `code/hop_loop.sh`, `code/semi_deep.py`); besides, 78,054 designs of all archives were screened and one evolution run was made (`code/semi_screen.py`, `code/evo14.py`).

| Start designs | Number | Arrived in a known minimum during the scan | Passed all limits (the different ones of them were followed) |
|---|---|---|---|
| random designs of any kind (`founders.py`) | 4,224 | - | 0 |
| random designs with two large loops around the plasma (`skeleton.py`) | 1,112,415 | 412 | 2,215 |
| random designs, wider mixture: one to three large loops, rings, coils with two turns | 151,983 | 5 | 78 |
| changed copies of known minima (`semi_hop.py`) | 278,196 | 72,503 | 10,991 |

Below 1.69e-10 38 different minima are known; the scans reached 37 of them, 761 times in all, 7 of them only once. The lowest minimum for every combination of coil types, without the basin of the submitted design (minima within a descriptor distance of 0.07 of its lowest one):

| Coils | Minima below 2.1e-10 | Lowest J, limit between small coils only |
|---|---|---|
| 1 large loop around plasma and axis, 1 ring around the axis, 2 small loops | 54 | 1.24e-10 |
| 2 large loops around plasma and axis, 2 small loops | 52 | 1.24e-10 |
| 1 large loop around plasma and axis, 2 rings around the axis, 1 small loop | 37 | 1.29e-10 |
| 1 loop with two turns around the axis, 3 small loops | 126 | 1.79e-10 |
| 1 large loop around plasma and axis, 1 coil around the plasma only, 2 small loops | 4 | 1.91e-10 |

None of them is below 1.186e-10, the value of the submitted design, so none of these basins can hold a better design.

For designs with two large and two small loops the three ways of searching can be compared (`code/recapture.py`): below 1.69e-10 19 minima are known; 17 were reached from the evolution runs and archives, 10 from random designs (all 10 of them known from the first), 18 from changed copies (16 of them known). Below 2.07e-10 the numbers are 56; 53; 23 (23); 52 (49). The random designs are the only independent sample: every minimum they reached was known before. A capture-recapture estimate from the archives and the changed copies gives 19 and 56 minima in all; since the copies start from known minima, these are lower estimates. So the minima that are easy to reach are known; some with small basins may be missing.

A tighter variant of the same idea (`FREE=plasma`): only coils that go around the plasma may pass through each other, rings and small loops keep their distance from all coils. The basin of the submitted design has the same minimum there. All 1,235 converged closed designs and 190,002 changed copies of the minima they lead to were followed (6,804 batched descents, with those named next). Then the coils of the known minima were exchanged systematically: the two large loops of one minimum with the two small ones of another, 97,902 of the 240,590 ordered pairs of 491 minima, those with the lowest sum of their values first (`code/semi_cross.py`); and one large loop of a minimum with a large loop of another, 70,714 of 494,208 designs. Half known, half random designs followed: the two small loops of a known minimum with two new random large loops (810,421 designs), the two large loops of a known minimum with new random small ones (65,094 designs), and the small loops of the eight lowest minima with random large loops of a much wider range of shapes (855,995 designs; `code/semi_mix.py`). The 1,512 different designs of these searches that passed all limits of the filter were followed with the batched SQP engine; 1,020 ended below 2.07e-10, 6 of them in one minimum that can be called new (1.71e-10; the nearest known minima differ by 0.04 in the descriptors and 0.11 in log J), all others in minima that the other searches know. The searches with two random large loops are a further sample for the completeness of the list (`code/recapture2.py`): below 1.69e-10 they reached 16 of the 21 minima known from all other searches, 1836 times in all, and no unknown one; below 2.07e-10 35 of 65 and no unknown (the one just named is counted as a variant of a known one here), which gives an estimate of 21 and 65 minima in all. Two coils of every such design come from a known minimum, so these are lower estimates, too. Two evolution runs from random starts searched this landscape with all known minima on the tabu list (`code/evo15.py`, `code/semi_loop2.sh`; 17 million iterations, 130,047 designs); of their 2,121 best designs, followed in the same way, 54 ended below 2.07e-10, all of them in minima that were known before. In the first round of one of them (refusal radius 0.15) five clans with random start designs ran to below 2.07e-10 next to the minimum of the submitted design before they were refused. The lowest minimum for every combination of coil types, without the basin of the submitted design (minima within a descriptor distance of 0.07 of its lowest one):

| Coils | Minima below 4.2e-10 | Lowest J |
|---|---|---|
| 2 large loops around plasma and axis, 2 small loops | 231 | 1.25e-10 |
| 1 loop with two turns around the axis, 3 small loops | 176 | 1.79e-10 |
| 1 large loop around plasma and axis, 1 ring around the axis, 2 small loops | 72 | 1.87e-10 |
| 1 large loop around plasma and axis, 3 small loops | 73 | 2.28e-10 |
| 1 large loop around plasma and axis, 1 coil around the plasma only, 2 small loops | 21 | 2.29e-10 |
| 1 loop with two turns around the axis, 1 ring around the axis, 2 small loops | 2 | 3.82e-10 |

Again nothing else comes below 1.186e-10.
