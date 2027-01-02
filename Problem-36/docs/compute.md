## Compute used

Status 2027-01-02T02:06Z.

| Quantity | Value |
|---|---|
| hardware | 2 x NVIDIA A100-SXM4-40GB, 16 CPU cores |
| GPU-hours occupied (two GPUs) | 89.3 (about 10 before 10:21 UTC on 31 Dec, sum of the recorded wall times of the runs; then 79.1 from one utilisation sample per GPU and minute) |
| mean GPU utilisation since 10:21 UTC | 86 % (88 % of the samples above 50 %) |
| CPU-hours (all processes of the container) | 176.4 |
| Levenberg-Marquardt iterations of one design (staged searches, runs with a state file) | 582 million |
| SQP iterations of one design in the batched descents (`deep.py`) | 12.4 million |

| Throughput (one A100, FP64, 399 variables) | Value |
|---|---|
| exploration engine (`lm_engine3.py`), full exploration fidelity (nq 128, 20 x 48 points on a half period), batch 256, free GPU | 4,004 design-iterations/s |
| the same, coarse fidelity | 6,548 design-iterations/s |
| staged searches as run (mixed fidelity, with all bookkeeping; mean of every run `stage_*`) | 3,200 to 5,100 design-iterations/s |
| batched SQP engine (`deep.py`: nq 144, 20 x 40 points, all limits as constraints), batch 64 / 128 / 256, free GPU | 509 / 729 / 765 design-iterations/s |
| the same in the searches, with bookkeeping and the exact finisher beside it (mean of every process of the runs gr_a, hop_b, hop_c) | 450 to 570 design-iterations/s |
| exact polisher (`polish7.py`), 8 processes on one GPU | 26 design-iterations/s |

Largest staged runs (million iterations; children started):

| Run | Million iterations | Starts |
|---|---|---|
| stage_a | 41.0 | 322,879 |
| stage_f | 37.1 | 337,533 |
| stage_r | 33.5 | 269,504 |
| stage_g | 26.9 | 232,630 |
| pool_r | 26.7 | 200,057 |
| ban_d | 26.2 | 185,622 |
| unl_s | 20.5 | 137,675 |
| stage_d | 19.2 | 347,052 |

Runs at the deep level (batched descents; finished descents):

| Run | Million iterations | Descents |
|---|---|---|
| gr_a | 2.71 | 15,884 |
| hop_c | 2.25 | 16,004 |
| hop_b | 1.49 | 11,159 |
| deep_b | 1.48 | 3,350 |
| deep_d | 1.16 | 3,350 |
| gh_a | 0.53 | 6,312 |
| deep_c | 0.44 | 1,016 |
| deep_e | 0.44 | 2,365 |
| rc_a | 0.37 | 2,893 |
| deep_a | 0.28 | 3,331 |
| rc_b | 0.24 | 1,289 |
| hop_t | 0.13 | 1,180 |


Searches in the two landscapes in which the coil-coil limit acts only for some of the pairs (1 Jan, from 10:26 UTC):

| Start designs | Designs | Million iterations |
|---|---|---|
| coils exchanged between known minima, systematic list (`runs/sq_cross*`) | 168,616 | 56.3 |
| changed copies of known minima (`runs/ss_hop*`, `runs/sq_hop*`) | 468,198 | 112.1 |
| two coils of a known minimum with two random ones (`runs/sq_mix*`) | 1,731,510 | 158.0 |
| random designs (`runs/ss_skel*`, `runs/ss_cal*`) | 1,268,622 | 84.9 |
| batched descents of the survivors, of the archives and of the closed designs (`runs/sm_*`, `runs/sp_*`) | 20,835 | 5.1 |
