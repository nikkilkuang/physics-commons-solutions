**In short.** Could another arrangement of the coils do better? The question is decided in relaxed landscapes, in which some of the coils may pass through each other. Every design that meets all limits flows down to some minimum there (it lies in the *basin* of that minimum); so only a basin with a minimum below 1.186e-10, the value of the submitted design, can hold a better design. Two such landscapes were searched with 3.6 million designs (random ones, changed copies of known minima, coils exchanged between known minima, half known and half random ones), and 20,835 batched descents followed the survivors and all earlier results. All minima found below 1.186e-10 lie close together (descriptor distance at most 0.07) and are counted as one basin, that of the submitted design; the lowest minimum found outside it is 1.24e-10. With all limits on, this basin splits into several linking patterns of the coils; six of them reach 1.186e-10 to 1.408e-10, the others stay at 2.3e-9 or more. The submitted design has the best pattern, and basin hopping with 28,343 changed copies found nothing below it. These are random searches: evidence, not a proof. The details follow in the order of the work.

Terms: log is the natural logarithm. A *ghost minimum* is a minimum found without the coil-coil limit, a *family* a group of similar ghost minima. For the *descriptor distance* of two designs every coil is described by its length, the absolute values of the three coordinates of its centroid and its radius of gyration; the distance is the largest difference of any of these numbers (in m) for the best assignment of the coils. Designs within 0.07 of the submitted one (or of its minimum in a relaxed landscape) are counted as its basin.

**All classes of coils, limit off and limit on** (`code/ghostramp.py`). The start list held 28,206 different designs of 33 classes: the best ones of every clan of all earlier runs, in the order of F. The survey was stopped after 11,083 descents without the coil-coil limit (18 classes), when new minima had become rare: 161 came from the first 500 designs, 13 from the last 7,700. 193 different ghost minima lie below log J = -22.95 (J = 1.08e-10, just below the submitted design); they were closed in 4,801 ways. A class is named by the turns of its four coils around the plasma and around the machine axis.

| Class | Ghost minima below -22.95 | Lowest J, limit off | Lowest J, limit on |
|---|---|---|---|
| 1,1 + 1,1 + 0,0 + 0,0 | 175 | 4.33e-11 | 1.1878e-10 |
| 1,1 + 0,1 + 0,0 + 0,0 | 18 | 8.60e-11 | above 1.38e-10 |

23 classes had got fewer than 64 descents, 15 of them none. Their up to 96 best designs were followed later without any cut (`code/class_survey.py`, 1,435 descents of 500 iterations): the lowest value is log J = -22.41 (class 1,1 + 0,2 + 0,0 + 0,0), far from the -22.95 that is needed. Table of all classes: `docs/classes.md`.

**Fresh random designs and closings of all ghost families** (`code/stream.py`, `code/fo.sh`, `code/thd.sh`, `code/patient.py`, `code/family_table.py`). Ghost minima that look alike form a family; 26 families lie below log J = -22.95. 663,410 fresh random designs (no earlier result used) went through a fast filter without the coil-coil limit; 96 of them reached values below -22.95, and none of these fell into a family that was not known before. Every family was then brought to the full limits: by 82,877 random openings (crossings led past each other on random sides, random displacements up to 7 cm; the 1,522 most promising ones were followed; most of them were recognised as known designs after 30 iterations, so the 76 best ones, up to six per family, were made again from their seeds and followed to convergence with `code/reopen.py`), by 208 patient closings (limit raised slowly over 400 iterations, then 1,100 iterations at the full limit, no threshold) and by the systematic closings of `code/twin_closings.py` and `code/enum_closings.py` (see "Method", 6).

The good fresh designs were made again from their seeds to see where they end (`code/fresh_hits.py`): 101 of them are below -22.95 after 300 iterations, in 16 of the 26 families (column "Fresh hits"). The other 10 families were reached only by the evolution runs, so further rare families may exist.

| Family | Class | Ghost minima | Fresh hits | J, limit off | J, limit between small coils only | Best J at the full limits | Best J outside the basin of the submitted design |
|---|---|---|---|---|---|---|---|
| 1 | 1,1 + 1,1 + 0,0 + 0,0 | 77 | 23 | 4.31e-11 | 9.60e-11 | 1.20e-10 (S) | 1.58e-10 |
| 2 | 1,1 + 1,1 + 0,0 + 0,0 | 34 | 2 | 4.38e-11 | 9.54e-11 | 1.19e-10 (S) | 1.53e-10 |
| 3 | 1,1 + 1,1 + 0,0 + 0,0 | 50 | 15 | 4.46e-11 | 1.26e-10 | 1.51e-10 | 1.51e-10 |
| 4 | 1,1 + 1,1 + 0,0 + 0,0 | 17 | 0 | 5.30e-11 | 2.24e-10 | 2.79e-10 | 2.79e-10 |
| 5 | 1,1 + 1,1 + 0,0 + 0,0 | 30 | 1 | 5.46e-11 | 9.54e-11 | 1.19e-10 (S) | 1.60e-10 |
| 6 | 1,1 + 1,1 + 0,0 + 0,0 | 73 | 6 | 5.94e-11 | 9.56e-11 | 1.19e-10 (S) | 2.22e-10 |
| 7 | 1,1 + 1,1 + 0,0 + 0,0 | 14 | 2 | 6.38e-11 | 4.10e-10 | 4.36e-10 | 4.36e-10 |
| 8 | 1,1 + 1,1 + 0,0 + 0,0 | 7 | 0 | 6.58e-11 | 1.49e-10 | 1.19e-10 (S) | 4.12e-10 |
| 9 | 1,1 + 1,1 + 0,0 + 0,0 | 3 | 0 | 6.90e-11 | 3.61e-10 | 3.79e-10 | 3.79e-10 |
| 10 | 1,1 + 1,1 + 0,0 + 0,0 | 8 | 1 | 7.09e-11 | 2.76e-10 | 3.47e-10 | 3.47e-10 |
| 11 | 1,1 + 1,1 + 0,0 + 0,0 | 16 | 0 | 7.46e-11 | 9.54e-11 | 1.20e-10 (S) | 1.52e-10 |
| 12 | 1,1 + 1,1 + 0,0 + 0,0 | 8 | 1 | 7.57e-11 | 2.14e-10 | 1.24e-10 (S) | 1.58e-10 |
| 13 | 1,1 + 1,1 + 0,0 + 0,0 | 25 | 7 | 7.74e-11 | 2.19e-10 | 2.53e-10 | 2.53e-10 |
| 14 | 1,1 + 1,1 + 0,0 + 0,0 | 1 | 0 | 7.77e-11 | 3.92e-10 | 3.93e-10 | 3.93e-10 |
| 15 | 1,1 + 1,1 + 0,0 + 0,0 | 13 | 11 | 7.81e-11 | 3.34e-10 | 3.34e-10 | 3.34e-10 |
| 16 | 1,1 + 1,1 + 0,0 + 0,0 | 2 | 0 | 8.18e-11 | 9.59e-11 | 1.90e-10 (S) | 2.10e-10 |
| 17 | 1,1 + 1,1 + 0,0 + 0,0 | 28 | 6 | 8.20e-11 | 1.68e-10 | 1.88e-10 | 1.88e-10 |
| 18 | 1,1 + 1,1 + 0,0 + 0,0 | 12 | 11 | 8.33e-11 | 2.84e-10 | 3.15e-10 | 3.15e-10 |
| 19 | 1,1 + 1,1 + 0,0 + 0,0 | 4 | 0 | 8.41e-11 | 1.51e-10 | 1.20e-10 (S) | 1.58e-10 |
| 20 | 1,1 + 0,1 + 0,0 + 0,0 | 7 | 4 | 8.60e-11 | 1.61e-10 | 2.02e-10 | 2.02e-10 |
| 21 | 1,1 + 1,1 + 0,0 + 0,0 | 7 | 8 | 8.86e-11 | 2.17e-10 | 2.17e-10 | 2.17e-10 |
| 22 | 1,1 + 0,1 + 0,0 + 0,0 | 10 | 1 | 9.17e-11 | 5.17e-10 | 2.02e-10 | 2.02e-10 |
| 23 | 1,1 + 1,1 + 0,0 + 0,0 | 9 | 2 | 9.56e-11 | 2.21e-10 | 2.53e-10 | 2.53e-10 |
| 24 | 1,1 + 1,1 + 0,0 + 0,0 | 1 | 0 | 1.05e-10 | 1.49e-10 | 1.19e-10 (S) | 1.70e-10 |
| 25 | 1,1 + 0,1 + 0,0 + 0,0 | 1 | 0 | 1.05e-10 | not possible | none | none |
| 26 | 1,1 + 1,1 + 0,0 + 0,0 | 3 | 0 | 1.07e-10 | 2.84e-10 | 3.12e-10 | 3.12e-10 |
| 27 | 1,1 + 0,1 + 0,0 + 0,0 | 1 | - | 9.35e-11 | 3.32e-10 | 4.15e-10 | 4.15e-10 |

All values at the full limits belong to converged, stored end designs. (S): the best design of families 1, 2, 5, 6, 8, 11, 12, 16, 19, 24 lies in the basin of the submitted design (1.186e-10 after the long descents; the closings here are shorter). The best of the other families are family 3 with 1.51e-10 and family 17 with 1.88e-10. No closing of family 25 met all limits with J below 2e-9. The first survey found 193 of the ghost minima in the third column, later runs the others; family 27 was found last, by the search for families that are not on the list (`code/novelty2.sh`), after the "fresh hits" had been counted.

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

**Systematic scan of all combinations of coil types** (`code/knots.py`, `code/fod.sh`). The older class lists used typical coil lengths and left out combinations that only fit with compact coils. All 771 combinations whose shortest possible length is below 24.1 m (up to four turns around the plasma, up to three around the axis, both senses) were sampled with 253,183 random designs without the coil-coil limit. Turns around the machine axis can change freely in this search, turns around the plasma cannot; the table is therefore sorted by the latter.

| Turns of the four coils around the plasma | Combinations | Random designs | Lowest log J in the filter (limit off) |
|---|---|---|---|
| 1 + 0 + 0 + 0 | 55 | 23,798 | -21.8 |
| 1 + 1 + 0 + 0 | 88 | 30,378 | -21.7 |
| 2 + 0 + 0 + 0 | 39 | 16,391 | -20.3 |
| 1 + 1 + 1 + 0 | 73 | 21,685 | -20.0 |
| 2 + 1 + 0 + 0 | 89 | 31,856 | -19.3 |
| 1 + 1 + 1 + 1 | 33 | 8,442 | -19.2 |
| 3 + 2 + 0 + 0 | 14 | 4,941 | above -18.5 |
| 2 + 1 + 1 + 0 | 81 | 24,423 | above -18.5 |
| 2 + 2 + 1 + 0 | 35 | 11,105 | above -18.5 |
| 4 + 1 + 0 + 0 | 14 | 4,371 | above -18.5 |
| 4 + 1 + 1 + 0 | 9 | 2,366 | above -18.5 |
| 3 + 1 + 1 + 0 | 28 | 8,059 | above -18.5 |
| 3 + 1 + 0 + 0 | 36 | 12,484 | above -18.5 |
| 2 + 2 + 0 + 0 | 28 | 11,147 | above -18.5 |
| 3 + 0 + 0 + 0 | 20 | 8,660 | above -18.5 |
| 3 + 3 + 1 + 1 | 1 | 130 | above -18.5 |
| 2 + 2 + 2 + 0 | 7 | 2,175 | above -18.5 |
| 3 + 3 + 1 + 0 | 2 | 331 | above -18.5 |
| 2 + 1 + 1 + 1 | 37 | 9,289 | above -18.5 |
| 3 + 2 + 1 + 0 | 13 | 3,452 | above -18.5 |
| 3 + 2 + 1 + 1 | 6 | 1,282 | above -18.5 |
| 4 + 0 + 0 + 0 | 11 | 4,412 | above -18.5 |
| 3 + 1 + 1 + 1 | 12 | 2,950 | above -18.5 |
| 2 + 2 + 2 + 1 | 5 | 1,066 | above -18.5 |
| 4 + 2 + 1 + 1 | 1 | 137 | above -18.5 |
| 2 + 2 + 1 + 1 | 18 | 4,527 | above -18.5 |
| 4 + 2 + 1 + 0 | 2 | 386 | above -18.5 |
| 4 + 2 + 0 + 0 | 3 | 739 | above -18.5 |
| 4 + 1 + 1 + 1 | 4 | 916 | above -18.5 |
| 3 + 3 + 0 + 0 | 3 | 693 | above -18.5 |
| 3 + 2 + 2 + 1 | 1 | 110 | above -18.5 |
| 3 + 2 + 2 + 0 | 2 | 360 | above -18.5 |
| 2 + 2 + 2 + 2 | 1 | 122 | above -18.5 |

4 designs of the scan were followed with `deep.py`; 0 fell into a new ghost minimum below -22.86. This scan only judges how the designs start: 98 % of them were dropped within 200 iterations. In the leading group 1 + 1 + 0 + 0 it stayed 2 in log J above minima that are known there (-23.86), so it shows which combinations start well, not that the others cannot compete.

**Classes by the turns around the plasma, with sign** (`code/signed_table.py`, `code/evo13.py`). Without the coil-coil limit a descent can change everything except the number of turns of each coil around the plasma, counted with its sense of current. Until 7 h on 1 Jan designs in which one coil runs against the others were rare: 5,295 of 185,042 archived designs, mostly by chance or from two leagues of `runs/stage_a`; then such classes got searches of their own (`runs/stage_n`, `runs/stage_q`). The table counts all archived designs of the staged searches without the limit. To compete, a class has to come below log J = -22.95.

| Turns of the four coils | Archived designs | Lowest log J (limit off) |
|---|---|---|
| 1, 1, 0, 0 | 61,386 | -23.84 |
| 1, 0, 0, 0 | 102,342 | -23.14 |
| 2, 0, 0, 0 | 24,851 | -21.74 |
| 1, 1, 0, -1 | 13,815 | -21.55 |
| 2, 0, 0, -1 | 5,101 | -21.11 |
| 1, 1, 1, 0 | 22,275 | -20.75 |
| 1, 1, -1, -1 | 625 | -20.27 |
| 2, 1, 0, 0 | 10,961 | -20.01 |
| 1, 1, 1, 1 | 1,971 | -19.97 |
| 2, 1, 0, -1 | 670 | -19.71 |
| 1, 1, 1, -1 | 1,164 | -19.71 |
| 2, 1, 1, 0 | 2,534 | -19.15 |
| 2, 1, 1, 1 | 2,968 | -18.91 |
| 2, 1, 1, -1 | 504 | -18.40 |
| 3, 1, 1, 1 | 2,858 | -17.66 |
| 2, 2, 1, 1 | 1,028 | -17.62 |
| 3, 0, 0, 0 | 1,074 | -17.57 |
| 3, 1, 1, 0 | 791 | -17.31 |
| 2, 2, 1, 0 | 744 | -17.15 |
| 2, 2, 0, 0 | 669 | -16.68 |
| 3, 0, 0, -1 | 35 | -16.16 |

Classes with fewer than 20 archived designs (1) are left out; the best value there is -13.34. The class (1, 0, 0, -1) cannot satisfy the 2 MA rule with any allowed currents: one coil would have to carry less than 0.3315 of the current of the other, the current box allows 0.3333 (lowest value without regard to this rule: -22.81).

**Other tests at the deep level**

| Test | Result |
|---|---|
| descents of all 3,350 archived designs of the two leading classes (`runs/deep_d`) | two giant coils: best J = 1.1860e-10; one giant and one modular coil: 1.3289e-10 |
| basin hopping from the deep minima of the leading family (`runs/hop_*`) | 28,343 children, 524 new minima, none below the best start minimum (log J = -22.8553) |
| long descents with the exact polisher, every class on its own (`runs/race_b`, `code/race_classes.py`) | two giant coils 1.188e-10; giant + modular coil 1.328e-10; coil with two turns around the axis 1.790e-10; giant coil + ring 1.874e-10; one giant coil 2.275e-10; no coil around plasma and axis 4.718e-10 (linked as well: `docs/unlinked.md`) |
| leading family from random starts (`code/recapture_class.py`, three runs without any earlier design; their generators make the coil types of this family often) | reached by 65 independent clans; an earlier run with unmodelled generators only (`runs/ghost_a`, seed 9801) reached it within 25 minutes |

This is evidence, not a proof of optimality: all lists come from random searches, and a family that none of the start designs belongs to would not be noticed.
