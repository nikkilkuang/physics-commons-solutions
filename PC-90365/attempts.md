# Complete attempt log

Generated from `trials.jsonl` (one JSON record per trial, with all settings). All metrics are background-only: held-out train background (HO) and generic
perturbations of it. **No signal event and no test-background event was ever evaluated.** J values of different suite versions (v1-v7, see plan.md section 8) are not comparable.
J_LOGO: equal class weights, exponent 1 (as computed at training time, not the final score); J_all: the same with all classes. CE: validation cross-entropy (only comparable for the same classes).
Methods without synthetic classes have J_LOGO = J_all. Seeds >= 1000 are trials; seeds 1-3 are the final settings.
Stored numbers: for trials the parameters of the PyTorch network (autoencoders with their input scaling); the exported ONNX file of the same network holds a little more (constants of the features). For complete trainings and students the count of `check.py` on the ONNX file.

## Trained and evaluated configurations

| time (UTC) | suite | id | family | seed | CE / loss | J_LOGO | J_all | stored numbers | train wall [s] | threads |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-30 08:28 | v1 | A-pilot_ae-1001 | A | 1001 |  | -7.534 | -7.534 | 4517 | 24 | 16 |
| 12-30 08:28 | v1 | A-pilot_ae-1002 | A | 1002 |  | -7.590 | -7.590 | 4517 | 20 | 16 |
| 12-30 08:29 | v1 | A-pilot_ae-1003 | A | 1003 |  | -7.806 | -7.806 | 4517 | 20 | 16 |
| 12-30 08:29 | v1 | A-pilot_ae_wide-1001 | A | 1001 |  | -7.505 | -7.505 | 7619 | 24 | 16 |
| 12-30 08:29 | v1 | A-example_ae-1001 | A | 1001 |  | -9.780 | -9.780 | 2050 | 28 | 16 |
| 12-30 08:30 | v1 | A-st-0 | A | 0 |  | -10.895 | -10.895 | 0 | 1 | 16 |
| 12-30 08:34 | v1 | C1-t0 | C | 1000 | 0.7870 | -3.916 | -3.387 | 47784 | 86 | 8 |
| 12-30 08:40 | v1 | C1-t1 | C | 1000 | 0.7873 | -4.111 | -3.571 | 47784 | 154 | 4 |
| 12-30 08:54 | v1 | C1-lr1 | C | 1000 | 0.7683 | -3.394 | -2.777 | 47784 | 755 | 4 |
| 12-30 08:54 | v1 | C1-a | C | 1000 | 0.7532 | -3.184 | -2.540 | 47784 | 753 | 4 |
| 12-30 09:02 | v2 | A-pilot_ae-1001 | A | 1001 |  | -7.727 | -7.727 | 4517 | 58 | 16 |
| 12-30 09:03 | v2 | A-pilot_ae-1002 | A | 1002 |  | -7.753 | -7.753 | 4517 | 46 | 16 |
| 12-30 09:04 | v2 | A-pilot_ae-1003 | A | 1003 |  | -8.049 | -8.049 | 4517 | 50 | 16 |
| 12-30 09:06 | v2 | A-pilot_ae_wide-1001 | A | 1001 |  | -7.596 | -7.596 | 7619 | 99 | 16 |
| 12-30 09:06 | v2 | C1-wide | C | 1000 | 0.7463 | -3.373 | -2.935 | 175432 | 1328 | 4 |
| 12-30 09:07 | v2 | A-example_ae-1001 | A | 1001 |  | -9.461 | -9.461 | 2050 | 80 | 16 |
| 12-30 09:07 | v2 | A-st-0 | A | 0 |  | -10.246 | -10.246 | 0 | 1 | 16 |
| 12-30 09:16 | v2 | C1v2-a | C | 1000 | 0.6570 | -3.227 | -2.681 | 47784 | 822 | 4 |
| 12-30 09:23 | v2 | C1v2-w | C | 1000 | 0.6488 | -3.074 | -2.503 | 175432 | 1241 | 4 |
| 12-30 09:28 | v2 | B-unif | B | 1000 | 0.0105 | -4.337 | -4.337 | 47394 | 2841 | 4 |
| 12-30 09:37 | v2 | C2v2-a | C | 1000 | 0.6346 | -3.316 | -2.667 | 88360 | 2023 | 4 |
| 12-30 09:57 | v2 | C1v2-w-s1001 | C | 1001 | 0.6471 | -3.127 | -2.581 | 175432 | 808 | 4 |
| 12-30 09:59 | v2 | C1v2-w-s1002 | C | 1002 | 0.6478 | -3.060 | -2.472 | 175432 | 905 | 4 |
| 12-30 09:59 | v2 | D1v2-w | D | 1000 | 0.5979 | -3.053 | -2.581 | 175561 | 959 | 4 |
| 12-30 10:18 | v2 | C1v2-comp | C | 1000 | 0.7691 | -4.599 | -4.037 | 109512 | 617 | 4 |
| 12-30 10:21 | v2 | C1v2-noclean | C | 1000 | 0.6239 | -1.097 | -0.985 | 175432 | 858 | 4 |
| 12-30 10:24 | v2 | C1v2-chain | C | 1000 | 0.9194 | -3.246 | -2.506 | 176206 | 990 | 4 |
| 12-30 10:40 | v3 | C1v3-comp | C | 1000 | 0.7673 | -4.711 | -4.182 | 109512 | 657 | 4 |
| 12-30 10:53 | v3 | A-pilot_ae-1001 | A | 1001 |  | -7.335 | -7.335 | 4517 | 35 | 16 |
| 12-30 10:53 | v3 | A-pilot_ae-1002 | A | 1002 |  | -7.379 | -7.379 | 4517 | 23 | 16 |
| 12-30 10:54 | v3 | A-pilot_ae-1003 | A | 1003 |  | -7.639 | -7.639 | 4517 | 23 | 16 |
| 12-30 10:54 | v3 | A-pilot_ae_wide-1001 | A | 1001 |  | -7.289 | -7.289 | 7619 | 32 | 16 |
| 12-30 10:55 | v3 | A-example_ae-1001 | A | 1001 |  | -9.494 | -9.494 | 2050 | 33 | 16 |
| 12-30 10:55 | v3 | A-st-0 | A | 0 |  | -9.802 | -9.802 | 0 | 1 | 16 |
| 12-30 10:55 | v3 | C1v3-noclean | C | 1000 | 0.6345 | -2.224 | -1.879 | 175432 | 843 | 4 |
| 12-30 10:56 | v3 | C1v3-w | C | 1000 | 0.6423 | -3.266 | -2.736 | 175432 | 897 | 4 |
| 12-30 10:57 | v3 | D1v3-w | D | 1000 | 0.5918 | -3.041 | -2.602 | 175561 | 956 | 4 |
| 12-30 11:20 | v3 | C1v3-w-s1001 | C | 1001 | 0.6409 | -3.193 | -2.659 | 175432 | 1061 | 4 |
| 12-30 11:23 | v3 | D1v3-w-s1001 | D | 1001 | 0.5898 | -3.096 | -2.638 | 175561 | 1230 | 4 |
| 12-30 11:30 | v3 | C2v3 | C | 1000 | 0.6289 | -3.317 | -2.631 | 88360 | 1835 | 4 |
| 12-30 11:34 | v3 | C1v3-w-long | C | 1000 | 0.6373 | -3.232 | -2.672 | 175432 | 2228 | 4 |
| 12-30 11:36 | v3 | D1v3-w-s1002 | D | 1002 | 0.5922 | -2.976 | -2.518 | 175561 | 889 | 4 |
| 12-30 11:37 | v3 | C1v3-w-s1002 | C | 1002 | 0.6427 | -3.274 | -2.684 | 175432 | 802 | 4 |
| 12-30 12:00 | v3 | D1v3-w-xOVERLAY | D | 1000 | 0.6298 | -2.992 | -2.574 | 175303 | 706 | 4 |
| 12-30 12:01 | v3 | B-V3 | B | 1000 | 0.0152 | -3.343 | -3.343 | 174658 | 4091 | 4 |
| 12-30 12:01 | v3 | D1v3-w-xADD | D | 1000 | 0.4557 | -3.381 | -2.662 | 175174 | 758 | 4 |
| 12-30 12:18 | v3 | D1v3-w-xSWAP | D | 1000 | 0.4443 | -3.119 | -2.736 | 175432 | 1003 | 4 |
| 12-30 12:20 | v3 | C1v3-chain | C | 1000 | 0.9154 | -3.400 | -2.693 | 176206 | 1069 | 4 |
| 12-30 12:21 | v3 | D1v3-w-xSCRAMBLE | D | 1000 | 0.4959 | -2.991 | -2.640 | 175432 | 1112 | 4 |
| 12-30 12:33 | v3 | S10k-a | D-student | 1000 | 0.1160 |  | -2.668 | 9826 | 511 | 4 |
| 12-30 12:45 | v3 | D1v3-w-nostrat | D | 1000 | 0.5916 | -3.048 | -2.596 | 175561 | 762 | 4 |
| 12-30 12:45 | v3 | D1v3-w-half | D | 1000 | 0.5921 | -3.170 | -2.724 | 175561 | 790 | 4 |
| 12-30 12:49 | v3 | S10k-c | D-student | 1000 | 0.1104 |  | -2.669 | 9086 | 483 | 4 |
| 12-30 12:57 | v3 | S10k-d | D-student | 1000 | 0.1202 |  | -2.612 | 9470 | 469 | 4 |
| 12-30 12:59 | v3 | D1v3-w-quarter | D | 1000 | 0.5924 | -3.225 | -2.810 | 175561 | 803 | 4 |
| 12-30 13:05 | v3 | S10k-e | D-student | 1000 | 0.1089 |  | -2.719 | 9438 | 488 | 4 |
| 12-30 13:18 | v3 | S10k-b | D-student | 1000 | 0.0884 |  | -2.650 | 9826 | 770 | 4 |
| 12-30 13:21 | v3 | S10k-f | D-student | 1000 | 0.1147 |  | -2.738 | 9198 | 518 | 4 |
| 12-30 13:33 | v3 | S10k-g | D-student | 1000 | 0.1186 |  | -2.634 | 9282 | 699 | 4 |
| 12-30 13:37 | v3 | S10k-i | D-student | 1000 | 0.0932 |  | -2.609 | 9658 | 898 | 4 |
| 12-30 13:38 | v3 | S10k-h | D-student | 1000 | 0.0971 |  | -2.649 | 9470 | 951 | 4 |
| 12-30 14:03 | v4 | A-pilot_ae-1001 | A | 1001 |  | -7.673 | -7.673 | 4517 | 30 | 16 |
| 12-30 14:04 | v4 | A-pilot_ae-1002 | A | 1002 |  | -7.882 | -7.882 | 4517 | 22 | 16 |
| 12-30 14:04 | v4 | A-pilot_ae-1003 | A | 1003 |  | -7.929 | -7.929 | 4517 | 19 | 16 |
| 12-30 14:05 | v4 | A-pilot_ae_wide-1001 | A | 1001 |  | -7.653 | -7.653 | 7619 | 38 | 16 |
| 12-30 14:05 | v4 | A-example_ae-1001 | A | 1001 |  | -9.661 | -9.661 | 2050 | 37 | 16 |
| 12-30 14:06 | v4 | A-st-0 | A | 0 |  | -9.996 | -9.996 | 0 | 1 | 16 |
| 12-30 14:18 | v4 | C1v4-w-s1000 | C | 1000 | 0.6481 | -3.323 | -2.812 | 175432 | 835 | 4 |
| 12-30 14:18 | v4 | D1v4-w-s1001 | D | 1001 | 0.5966 | -3.195 | -2.822 | 175561 | 901 | 4 |
| 12-30 14:19 | v4 | D1v4-w-s1002 | D | 1002 | 0.5972 | -3.176 | -2.800 | 175561 | 953 | 4 |
| 12-30 14:20 | v4 | D1v4-w-s1000 | D | 1000 | 0.5978 | -3.095 | -2.729 | 175561 | 975 | 4 |
| 12-30 14:34 | v4 | C1v4-w-s1001 | C | 1001 | 0.6468 | -3.185 | -2.729 | 175432 | 877 | 4 |
| 12-30 14:34 | v4 | C1v4-w-s1002 | C | 1002 | 0.6471 | -3.301 | -2.844 | 175432 | 864 | 4 |
| 12-30 15:34 | v4 | B-V4 | B | 1000 | 0.0170 | -3.474 | -3.474 | 174658 | 4450 | 4 |
| 12-30 16:04 | v5 | D1v5-w-s1000 | D | 1000 | 0.5984 | -3.093 | -2.737 | 175561 | 817 | 4 |
| 12-30 16:04 | v5 | D1v5-w-s1001 | D | 1001 | 0.5986 | -3.078 | -2.671 | 175561 | 817 | 4 |
| 12-30 16:12 | v5 | A-pilot_ae-1001 | A | 1001 |  | -7.551 | -7.551 | 4517 | 20 | 16 |
| 12-30 16:13 | v5 | A-pilot_ae-1002 | A | 1002 |  | -7.613 | -7.613 | 4517 | 21 | 16 |
| 12-30 16:13 | v5 | A-pilot_ae-1003 | A | 1003 |  | -7.862 | -7.862 | 4517 | 20 | 16 |
| 12-30 16:14 | v5 | A-pilot_ae_wide-1001 | A | 1001 |  | -7.476 | -7.476 | 7619 | 26 | 16 |
| 12-30 16:14 | v5 | A-example_ae-1001 | A | 1001 |  | -9.680 | -9.680 | 2050 | 27 | 16 |
| 12-30 16:14 | v5 | A-st-0 | A | 0 |  | -9.995 | -9.995 | 0 | 1 | 16 |
| 12-30 16:20 | v5 | C1v5-w-s1000 | C | 1000 | 0.6487 | -3.348 | -2.895 | 175432 | 860 | 4 |
| 12-30 16:21 | v5 | D1v5-w-s1002 | D | 1002 | 0.5984 | -3.100 | -2.705 | 175561 | 941 | 4 |
| 12-30 16:34 | v5-fresh | D1v5-fresh-s1000 | D-check | 1000 | 0.6002 | -3.032 | -2.676 | 175561 | 949 | 4 |
| 12-30 16:35 | v5 | C1v5-w-s1001 | C | 1001 | 0.6485 | -3.343 | -2.883 | 175432 | 852 | 4 |
| 12-30 16:37 | v5 | C1v5-w-s1002 | C | 1002 | 0.6484 | -3.213 | -2.719 | 175432 | 880 | 4 |
| 12-30 16:50 | v5-fresh | D1v5-fresh-s1001 | D-check | 1001 | 0.5986 | -3.173 | -2.778 | 175561 | 922 | 4 |
| 12-30 17:45 | v5 | B-V5 | B | 1000 | 0.0176 | -3.246 | -3.246 | 174658 | 4095 | 4 |
| 12-30 17:59 | v5 | S10k5-i-logo | D-student | 1000 | 0.0813 | -3.135 | -2.708 | 9658 | 831 | 4 |
| 12-30 19:21 | v5-fresh | D1v5-fresh-s1002 | D-check | 1002 | 0.5986 | -3.117 | -2.729 | 175561 | 1076 | 4 |
| 12-30 20:55 | v6 | D1v6-w-s1001 | D | 1001 | 0.5098 | -2.805 | -2.444 | 175561 | 807 | 4 |
| 12-30 20:59 | v6 | D1v6-w-s1002 | D | 1002 | 0.5123 | -2.888 | -2.449 | 175561 | 968 | 4 |
| 12-30 21:00 | v6 | D1v6-w-s1000 | D | 1000 | 0.5132 | -2.709 | -2.291 | 175561 | 1064 | 4 |
| 12-30 21:15 | v6 | C1v6-w-s1000 | C | 1000 | 0.5547 | -3.116 | -2.572 | 175432 | 921 | 4 |
| 12-30 21:17 | v6 | C1v6-w-s1001 | C | 1001 | 0.5519 | -2.922 | -2.431 | 175432 | 946 | 4 |
| 12-30 21:24 | v6 | A-pilot_ae-1001 | A | 1001 |  | -7.355 | -7.355 | 4517 | 24 | 16 |
| 12-30 21:25 | v6 | A-pilot_ae-1002 | A | 1002 |  | -7.314 | -7.314 | 4517 | 21 | 16 |
| 12-30 21:25 | v6 | A-pilot_ae-1003 | A | 1003 |  | -7.708 | -7.708 | 4517 | 21 | 16 |
| 12-30 21:26 | v6 | A-pilot_ae_wide-1001 | A | 1001 |  | -7.221 | -7.221 | 7619 | 27 | 16 |
| 12-30 21:26 | v6 | C1v6-w-s1002 | C | 1002 | 0.5533 | -3.039 | -2.495 | 175432 | 826 | 4 |
| 12-30 21:26 | v6 | A-example_ae-1001 | A | 1001 |  | -9.301 | -9.301 | 2050 | 28 | 16 |
| 12-30 21:26 | v6 | A-st-0 | A | 0 |  | -9.646 | -9.646 | 0 | 1 | 16 |
| 12-30 21:52 | v6 | B-V6 | B | 1000 | 0.0171 | -3.089 | -3.089 | 174658 | 4228 | 4 |
| 12-31 00:34 | v7 | D1v7-w-s1001 | D | 1001 | 0.5095 | -3.120 | -2.668 | 175561 | 1071 | 4 |
| 12-31 00:36 | v7 | D1v7-w-s1002 | D | 1002 | 0.5092 | -2.899 | -2.457 | 175561 | 1152 | 4 |
| 12-31 00:37 | v7 | D1v7-w-s1000 | D | 1000 | 0.5118 | -2.945 | -2.515 | 175561 | 1224 | 4 |
| 12-31 00:44 | v7 | A-pilot_ae-1001 | A | 1001 |  | -7.261 | -7.261 | 4517 | 27 | 16 |
| 12-31 00:44 | v7 | A-pilot_ae-1002 | A | 1002 |  | -7.348 | -7.348 | 4517 | 23 | 16 |
| 12-31 00:45 | v7 | A-pilot_ae-1003 | A | 1003 |  | -7.553 | -7.553 | 4517 | 23 | 16 |
| 12-31 00:46 | v7 | A-pilot_ae_wide-1001 | A | 1001 |  | -7.211 | -7.211 | 7619 | 31 | 16 |
| 12-31 00:46 | v7 | A-example_ae-1001 | A | 1001 |  | -9.436 | -9.436 | 2050 | 34 | 16 |
| 12-31 00:46 | v7 | A-st-0 | A | 0 |  | -9.832 | -9.832 | 0 | 1 | 16 |
| 12-31 00:52 | v7 | C1v7-w-s1000 | C | 1000 | 0.5535 | -2.993 | -2.488 | 175432 | 937 | 4 |
| 12-31 00:54 | v7 | C1v7-w-s1001 | C | 1001 | 0.5508 | -3.166 | -2.685 | 175432 | 978 | 4 |
| 12-31 00:55 | v7 | C1v7-w-s1002 | C | 1002 | 0.5506 | -3.081 | -2.503 | 175432 | 985 | 4 |
| 12-31 01:23 | v7 | B-V7 | B | 1000 | 0.0171 | -3.216 | -3.216 | 174658 | 4009 | 4 |
| 12-31 05:30 | v7-fresh | D1v7-fresh-s1000 | D-check | 1000 | 0.5113 | -2.863 | -2.502 | 175561 | 3619 | 4 |
| 12-31 05:38 | v7-fresh | D1v7-fresh-s1001 | D-check | 1001 | 0.5098 | -2.845 | -2.433 | 175561 | 2769 | 4 |
| 12-31 05:53 | v7-fresh | D1v7-fresh-s1002 | D-check | 1002 | 0.5080 | -2.911 | -2.464 | 175561 | 1258 | 4 |
| 12-31 04:55 | v7 | S10k7-i-logo | D-student | 1000 | 0.0859 | -2.923 | -2.361 | 9658 | 2463 | 4 |

## Complete final trainings (train.py, both tracks)

| id | generator | commit | J_LOGO (its own final score) | J_all | stored numbers | wall, both tracks up to here [s] | peak RSS [GB] | threads | note |
|---|---|---|---|---|---|---|---|---|---|
| rehearsal-seed1000-open | v3 | unknown |  |  | 708025 | 3509 | 11.53 | 4 | first complete run of train.py (generator v3, track open only): timing and memory, not evaluated |
| rehearsal-seed1-open | v4 | bbc8758 |  |  | 708049 | 3034 | 12.61 | 4 | timing rehearsal with generator v4, not evaluated |
| rehearsal-seed1-budget10k | v4 | bbc8758 |  |  | 9658 | 3783 | 12.61 | 4 | timing rehearsal with generator v4, not evaluated |
| v5-final-seed1-open | v5 | 39ccaeb | -3.014 | -2.615 | 708049 | 3135 | 12.56 | 4 | final setting of generator v5 (class-equal weights), superseded by v6 after the audit |
| v5-final-seed1-budget10k | v5 | 39ccaeb |  | -2.746 | 9658 | 3810 | 12.56 | 4 | final setting of generator v5 (class-equal weights), superseded by v6 after the audit |
| v5-final-seed2-open | v5 | 39ccaeb | -3.050 | -2.624 | 708049 | 3130 | 12.52 | 4 | final setting of generator v5 (class-equal weights), superseded by v6 after the audit |
| v5-final-seed2-budget10k | v5 | 39ccaeb |  | -2.785 | 9658 | 3956 | 12.52 | 4 | final setting of generator v5 (class-equal weights), superseded by v6 after the audit |
| v5-final-seed3-open | v5 | 39ccaeb | -2.986 | -2.575 | 708049 | 4424 | 11.16 | 4 | final setting of generator v5 (class-equal weights), superseded by v6 after the audit |
| v5-final-seed3-budget10k | v5 | 39ccaeb |  | -2.689 | 9658 | 5326 | 11.16 | 4 | final setting of generator v5 (class-equal weights), superseded by v6 after the audit |
| v5-final-seed1-repeat-open | v5 | 39ccaeb |  |  | 708049 | 4996 | 11.21 | 4 | second clean training of seed 1 with generator v5: bit-identical, therefore not evaluated again; superseded |
| v5-final-seed1-repeat-budget10k | v5 | 39ccaeb |  |  | 9658 | 5790 | 11.21 | 4 | second clean training of seed 1 with generator v5: bit-identical, therefore not evaluated again; superseded |
| v5-final-seed1-avx2-open | v5 | 39ccaeb | -3.005 | -2.572 | 708049 | 4208 | 11.18 | 4 | generator v5, seed 1 with AVX2 instead of AVX-512 kernels; superseded |
| v5-final-seed1-avx2-budget10k | v5 | 39ccaeb |  | -2.680 | 9658 | 4894 | 11.18 | 4 | generator v5, seed 1 with AVX2 instead of AVX-512 kernels; superseded |
| v6-final-seed1-open | v6 | 6cfa194 | -2.615 | -2.051 | 708057 | 3662 | 12.78 | 4 | final setting (group-equal weights) with generator v6, superseded by v7 after a review |
| v6-final-seed1-budget10k | v6 | 6cfa194 |  | -2.186 | 9658 | 4741 | 12.78 | 4 | final setting (group-equal weights) with generator v6, superseded by v7 after a review |
| v6-final-seed2-open | v6 | 6cfa194 | -2.652 | -2.094 | 708057 | 3645 | 12.73 | 4 | final setting (group-equal weights) with generator v6, superseded by v7 after a review |
| v6-final-seed2-budget10k | v6 | 6cfa194 |  | -2.232 | 9658 | 4702 | 12.73 | 4 | final setting (group-equal weights) with generator v6, superseded by v7 after a review |
| v6-final-seed3-open | v6 | 6cfa194 | -2.634 | -2.079 | 708057 | 3865 | 12.51 | 4 | final setting (group-equal weights) with generator v6, superseded by v7 after a review |
| v6-final-seed3-budget10k | v6 | 6cfa194 |  | -2.229 | 9658 | 4870 | 12.51 | 4 | final setting (group-equal weights) with generator v6, superseded by v7 after a review |
| v6-final-seed1-repeat-open | v6 | 6cfa194 |  |  | 708057 | 4484 | 12.84 | 4 | second clean training of seed 1 with generator v6; superseded |
| final-seed1-open | v7 | 89e2fce | -2.806 | -2.208 | 708057 | 4092 | 12.68 | 4 | final setting, submitted |
| final-seed1-budget10k | v7 | 89e2fce |  | -2.375 | 9658 | 5131 | 12.68 | 4 | final setting, submitted |
| final-seed2-open | v7 | 89e2fce | -2.835 | -2.235 | 708057 | 4458 | 12.69 | 4 | final setting |
| final-seed2-budget10k | v7 | 89e2fce |  | -2.347 | 9658 | 5790 | 12.69 | 4 | final setting |
| final-seed3-open | v7 | 89e2fce | -2.877 | -2.298 | 708057 | 4436 | 12.84 | 4 | final setting |
| final-seed3-budget10k | v7 | 89e2fce |  | -2.409 | 9658 | 5694 | 12.84 | 4 | final setting |
| final-seed1-repeat-open | v7 | 89e2fce |  |  | 708057 | 6595 | 11.42 | 4 | second clean training of seed 1 (final/reproducibility.json): bit-identical, therefore not evaluated again; slow because the host was overloaded and other jobs shared the 16 cores |
| final-seed1-repeat-budget10k | v7 | 89e2fce |  |  | 9658 | 9369 | 11.42 | 4 | second clean training of seed 1 (final/reproducibility.json): bit-identical, therefore not evaluated again; slow because the host was overloaded and other jobs shared the 16 cores |
| final-seed1-avx2-open | v7 | 89e2fce | -2.873 | -2.269 | 708057 | 6012 | 11.41 | 4 | seed 1 with AVX2 instead of AVX-512 kernels: emulates a retraining on another CPU type; not submitted |
| final-seed1-avx2-budget10k | v7 | 89e2fce |  | -2.447 | 9658 | 7255 | 11.41 | 4 | seed 1 with AVX2 instead of AVX-512 kernels: emulates a retraining on another CPU type; not submitted |
| final-seed1-idle-open | v7 | 89e2fce |  |  | 708057 | 5114 | 11.42 | 4 | timing run: third clean training of seed 1, at most one other 4-thread job of mine beside it, host shared with other users (final/idle_timing.json); bit-identical to seed 1, not evaluated again |
| final-seed1-idle-budget10k | v7 | 89e2fce |  |  | 9658 | 6229 | 11.42 | 4 | timing run: third clean training of seed 1, at most one other 4-thread job of mine beside it, host shared with other users (final/idle_timing.json); bit-identical to seed 1, not evaluated again |

## Validation with held-out SM categories (not used for selection)

Every run trains the recipe with one network (175,561 parameters, 8,000 steps, seed 1000, 4 threads) and the pilot autoencoder (4,517) without the category. Efficiency in % for real held-out background events of a category that was removed from training (threshold from the other held-out events).

| id | generator | category events in HO | score | at 1e-5 | at 1e-4 | at 1e-3 |
|---|---|---|---|---|---|---|
| LOCO-Z | v3 | 64170 | D a=0.5 | 0.8368 ± 0.3324 | 36.4594 ± 1.6456 | 88.6598 ± 0.2218 |
| LOCO-Z | v3 | 64170 | D a=1 | 0.6374 ± 0.3436 | 34.2341 ± 2.0646 | 87.918 ± 0.2323 |
| LOCO-Z | v3 | 64170 | perturbation classes only a=0.5 | 0.8774 ± 0.3478 | 36.782 ± 1.7034 | 88.691 ± 0.2234 |
| LOCO-Z | v3 | 64170 | structureless class only | 0.0904 ± 0.023 | 4.7468 ± 0.8408 | 73.2071 ± 0.4892 |
| LOCO-Z | v3 | 64170 | pilot AE | 0.0031 ± 0.0021 | 0.014 ± 0.0051 | 0.1667 ± 0.0167 |
| LOCO-Z | v3 | 64170 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0002 | 0.1075 ± 0.0127 |
| LOCO-EMU | v3 | 5945 | D a=0.5 | 35.7948 ± 5.5146 | 87.3675 ± 1.0586 | 98.9571 ± 0.1321 |
| LOCO-EMU | v3 | 5945 | D a=1 | 34.4659 ± 5.5109 | 88.1413 ± 0.9779 | 98.9907 ± 0.1443 |
| LOCO-EMU | v3 | 5945 | perturbation classes only a=0.5 | 35.963 ± 5.0652 | 87.0311 ± 1.0832 | 98.9571 ± 0.125 |
| LOCO-EMU | v3 | 5945 | structureless class only | 15.5088 ± 3.5674 | 51.6905 ± 1.3011 | 90.513 ± 0.3726 |
| LOCO-EMU | v3 | 5945 | pilot AE | 0.0 ± 0.0113 | 0.0505 ± 0.0313 | 0.5046 ± 0.0888 |
| LOCO-EMU | v3 | 5945 | pT sum | 0.0 ± 0.0 | 0.0841 ± 0.0373 | 0.8747 ± 0.1223 |
| LOCO-3L | v3 | 491 | D a=0.5 | 45.8248 ± 4.729 | 81.4664 ± 1.9016 | 97.556 ± 0.6371 |
| LOCO-3L | v3 | 491 | D a=1 | 42.3625 ± 4.5963 | 82.6884 ± 2.0071 | 97.556 ± 0.7318 |
| LOCO-3L | v3 | 491 | perturbation classes only a=0.5 | 46.6395 ± 5.2848 | 80.4481 ± 2.0306 | 97.1487 ± 0.7875 |
| LOCO-3L | v3 | 491 | structureless class only | 16.9043 ± 4.0819 | 60.2851 ± 2.6575 | 92.8717 ± 1.1807 |
| LOCO-3L | v3 | 491 | pilot AE | 0.0 ± 0.0 | 0.2037 ± 0.1793 | 17.1079 ± 1.8057 |
| LOCO-3L | v3 | 491 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| LOCO-6J | v3 | 11223 | D a=0.5 | 30.3662 ± 2.3815 | 66.0786 ± 1.2705 | 94.9835 ± 0.2118 |
| LOCO-6J | v3 | 11223 | D a=1 | 31.7295 ± 2.4765 | 65.7222 ± 1.475 | 95.4469 ± 0.2314 |
| LOCO-6J | v3 | 11223 | perturbation classes only a=0.5 | 29.5197 ± 2.3291 | 66.1321 ± 1.2594 | 95.0013 ± 0.2528 |
| LOCO-6J | v3 | 11223 | structureless class only | 15.985 ± 1.3534 | 30.1078 ± 0.7449 | 56.1169 ± 0.539 |
| LOCO-6J | v3 | 11223 | pilot AE | 25.0735 ± 2.1606 | 44.1771 ± 1.6367 | 99.8753 ± 0.1103 |
| LOCO-6J | v3 | 11223 | pT sum | 0.1604 ± 0.0539 | 1.684 ± 0.1523 | 10.621 ± 0.3363 |
| LOCO-COLL | v3 | 42178 | D a=0.5 | 19.1901 ± 2.4396 | 34.9898 ± 0.5813 | 47.7951 ± 0.2679 |
| LOCO-COLL | v3 | 42178 | D a=1 | 16.4209 ± 2.5172 | 34.1552 ± 0.4632 | 47.4442 ± 0.2586 |
| LOCO-COLL | v3 | 42178 | perturbation classes only a=0.5 | 19.1142 ± 2.4922 | 35.0325 ± 0.5237 | 47.9231 ± 0.2532 |
| LOCO-COLL | v3 | 42178 | structureless class only | 3.1154 ± 0.47 | 16.0036 ± 0.6679 | 36.4787 ± 0.305 |
| LOCO-COLL | v3 | 42178 | pilot AE | 0.1683 ± 0.0245 | 0.2252 ± 0.0237 | 2.48 ± 0.0817 |
| LOCO-COLL | v3 | 42178 | pT sum | 0.0047 ± 0.0033 | 0.0664 ± 0.015 | 0.8962 ± 0.0501 |
| LOCO4-EMU | v4 | 5945 | D a=0.5 | 48.5114 ± 4.8569 | 88.3768 ± 0.5783 | 93.2212 ± 0.3421 |
| LOCO4-EMU | v4 | 5945 | D a=1 | 52.4138 ± 4.4014 | 88.6291 ± 0.5877 | 93.2885 ± 0.3334 |
| LOCO4-EMU | v4 | 5945 | perturbation classes only a=0.5 | 48.9319 ± 4.4097 | 88.1077 ± 0.6794 | 93.1539 ± 0.3264 |
| LOCO4-EMU | v4 | 5945 | structureless class only | 8.1077 ± 3.6274 | 60.5719 ± 1.8466 | 90.2775 ± 0.3905 |
| LOCO4-EMU | v4 | 5945 | pilot AE | 0.0 ± 0.0115 | 0.0505 ± 0.0288 | 0.5046 ± 0.0949 |
| LOCO4-EMU | v4 | 5945 | pT sum | 0.0 ± 0.0 | 0.0841 ± 0.0359 | 0.8747 ± 0.1206 |
| LOCO4-3L | v4 | 491 | D a=0.5 | 46.8432 ± 3.7248 | 82.0774 ± 2.2218 | 96.1303 ± 0.8064 |
| LOCO4-3L | v4 | 491 | D a=1 | 45.8248 ± 4.1741 | 82.4847 ± 1.9161 | 96.1303 ± 0.8792 |
| LOCO4-3L | v4 | 491 | perturbation classes only a=0.5 | 45.6212 ± 3.6366 | 81.4664 ± 2.337 | 95.9267 ± 0.874 |
| LOCO4-3L | v4 | 491 | structureless class only | 12.6273 ± 3.1022 | 61.7108 ± 2.7667 | 93.89 ± 1.0593 |
| LOCO4-3L | v4 | 491 | pilot AE | 0.0 ± 0.0 | 0.2037 ± 0.1908 | 17.1079 ± 1.8412 |
| LOCO4-3L | v4 | 491 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| LOCO4-6J | v4 | 11223 | D a=0.5 | 39.9537 ± 2.3641 | 69.5447 ± 1.347 | 96.623 ± 0.198 |
| LOCO4-6J | v4 | 11223 | D a=1 | 39.3121 ± 2.589 | 68.5824 ± 1.4018 | 96.9616 ± 0.191 |
| LOCO4-6J | v4 | 11223 | perturbation classes only a=0.5 | 39.3834 ± 2.5289 | 69.8565 ± 1.4458 | 96.7299 ± 0.1994 |
| LOCO4-6J | v4 | 11223 | structureless class only | 20.1016 ± 1.0605 | 35.2669 ± 0.7732 | 55.9476 ± 0.5242 |
| LOCO4-6J | v4 | 11223 | pilot AE | 25.0735 ± 2.1651 | 44.1771 ± 1.5769 | 99.8753 ± 0.1188 |
| LOCO4-6J | v4 | 11223 | pT sum | 0.1604 ± 0.0528 | 1.684 ± 0.1516 | 10.621 ± 0.3695 |
| LOCO4-COLL | v4 | 42178 | D a=0.5 | 0.0119 ± 0.0062 | 0.0782 ± 0.0162 | 0.3058 ± 0.027 |
| LOCO4-COLL | v4 | 42178 | D a=1 | 0.0237 ± 0.0092 | 0.1138 ± 0.0175 | 0.3936 ± 0.0306 |
| LOCO4-COLL | v4 | 42178 | perturbation classes only a=0.5 | 0.0024 ± 0.0027 | 0.019 ± 0.007 | 0.1162 ± 0.0165 |
| LOCO4-COLL | v4 | 42178 | structureless class only | 0.1589 ± 0.0307 | 0.8369 ± 0.0582 | 5.6167 ± 0.1534 |
| LOCO4-COLL | v4 | 42178 | pilot AE | 0.1683 ± 0.0232 | 0.2252 ± 0.0236 | 2.48 ± 0.0858 |
| LOCO4-COLL | v4 | 42178 | pT sum | 0.0047 ± 0.0033 | 0.0664 ± 0.0146 | 0.8962 ± 0.0531 |
| LOCO4-Z | v4 | 64170 | D a=0.5 | 0.7371 ± 0.3688 | 22.4497 ± 2.2323 | 86.9783 ± 0.3318 |
| LOCO4-Z | v4 | 64170 | D a=1 | 0.3724 ± 0.2928 | 18.7518 ± 1.7872 | 85.4013 ± 0.3674 |
| LOCO4-Z | v4 | 64170 | perturbation classes only a=0.5 | 0.9054 ± 0.3882 | 22.6804 ± 2.2494 | 86.9908 ± 0.3634 |
| LOCO4-Z | v4 | 64170 | structureless class only | 0.0514 ± 0.0177 | 1.4991 ± 0.2122 | 51.8311 ± 1.1619 |
| LOCO4-Z | v4 | 64170 | pilot AE | 0.0031 ± 0.0022 | 0.014 ± 0.0048 | 0.1667 ± 0.0182 |
| LOCO4-Z | v4 | 64170 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.1075 ± 0.0137 |
| LOCO5-COLL | v5 | 42178 | D a=0.5 | 0.1826 ± 0.0514 | 2.1883 ± 0.1467 | 16.831 ± 0.3448 |
| LOCO5-COLL | v5 | 42178 | D a=1 | 0.1873 ± 0.0532 | 2.2168 ± 0.165 | 17.8316 ± 0.3333 |
| LOCO5-COLL | v5 | 42178 | perturbation classes only a=0.5 | 0.192 ± 0.0558 | 2.2121 ± 0.148 | 17.1677 ± 0.3597 |
| LOCO5-COLL | v5 | 42178 | structureless class only | 0.1067 ± 0.0203 | 0.78 ± 0.0638 | 7.1601 ± 0.1829 |
| LOCO5-COLL | v5 | 42178 | pilot AE | 0.1683 ± 0.0223 | 0.2252 ± 0.0243 | 2.48 ± 0.0796 |
| LOCO5-COLL | v5 | 42178 | pT sum | 0.0047 ± 0.0036 | 0.0664 ± 0.0141 | 0.8962 ± 0.0511 |
| LOCO5-EMU | v5 | 5945 | D a=0.5 | 44.508 ± 3.684 | 84.3398 ± 0.8992 | 96.0303 ± 0.2342 |
| LOCO5-EMU | v5 | 5945 | D a=1 | 48.9655 ± 3.3027 | 85.3827 ± 0.8419 | 95.8957 ± 0.2582 |
| LOCO5-EMU | v5 | 5945 | perturbation classes only a=0.5 | 43.381 ± 3.6383 | 84.6089 ± 0.9631 | 96.0135 ± 0.2563 |
| LOCO5-EMU | v5 | 5945 | structureless class only | 12.5315 ± 2.0542 | 50.2271 ± 1.2852 | 87.2666 ± 0.4762 |
| LOCO5-EMU | v5 | 5945 | pilot AE | 0.0 ± 0.0119 | 0.0505 ± 0.0288 | 0.5046 ± 0.0949 |
| LOCO5-EMU | v5 | 5945 | pT sum | 0.0 ± 0.0 | 0.0841 ± 0.0359 | 0.8747 ± 0.1206 |
| LOCO5-3L | v5 | 491 | D a=0.5 | 35.4379 ± 3.7049 | 75.5601 ± 2.2982 | 97.556 ± 0.6897 |
| LOCO5-3L | v5 | 491 | D a=1 | 38.0855 ± 4.1168 | 76.9857 ± 2.3753 | 97.7597 ± 0.7368 |
| LOCO5-3L | v5 | 491 | perturbation classes only a=0.5 | 36.4562 ± 3.7383 | 72.0978 ± 2.2613 | 97.3523 ± 0.7032 |
| LOCO5-3L | v5 | 491 | structureless class only | 10.998 ± 3.43 | 52.7495 ± 2.7451 | 92.4644 ± 1.1534 |
| LOCO5-3L | v5 | 491 | pilot AE | 0.0 ± 0.0 | 0.2037 ± 0.2146 | 17.1079 ± 1.6862 |
| LOCO5-3L | v5 | 491 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| LOCO5-6J | v5 | 11223 | D a=0.5 | 32.8344 ± 1.5333 | 62.8709 ± 1.3711 | 94.8944 ± 0.2508 |
| LOCO5-6J | v5 | 11223 | D a=1 | 32.7898 ± 1.8323 | 62.5501 ± 1.3984 | 95.1528 ± 0.2364 |
| LOCO5-6J | v5 | 11223 | perturbation classes only a=0.5 | 32.7898 ± 1.6431 | 63.5481 ± 1.439 | 94.9835 ± 0.2292 |
| LOCO5-6J | v5 | 11223 | structureless class only | 18.6848 ± 1.4083 | 31.9701 ± 0.6656 | 53.4438 ± 0.5246 |
| LOCO5-6J | v5 | 11223 | pilot AE | 25.0735 ± 2.1293 | 44.1771 ± 1.5769 | 99.8753 ± 0.1188 |
| LOCO5-6J | v5 | 11223 | pT sum | 0.1604 ± 0.0528 | 1.684 ± 0.1516 | 10.621 ± 0.3695 |
| LOCO5-Z | v5 | 64170 | D a=0.5 | 0.6343 ± 0.3565 | 31.9791 ± 1.8946 | 88.1643 ± 0.2898 |
| LOCO5-Z | v5 | 64170 | D a=1 | 0.2525 ± 0.2703 | 29.4608 ± 2.3775 | 87.1482 ± 0.284 |
| LOCO5-Z | v5 | 64170 | perturbation classes only a=0.5 | 0.7044 ± 0.3791 | 33.2274 ± 1.9806 | 88.1331 ± 0.2707 |
| LOCO5-Z | v5 | 64170 | structureless class only | 0.0904 ± 0.0187 | 1.8467 ± 0.2406 | 66.0994 ± 0.8942 |
| LOCO5-Z | v5 | 64170 | pilot AE | 0.0031 ± 0.0022 | 0.014 ± 0.0049 | 0.1667 ± 0.0168 |
| LOCO5-Z | v5 | 64170 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.1075 ± 0.013 |
| LOCO5-HMET | v5 | 14845 | D a=0.5 | 32.7989 ± 1.433 | 42.6406 ± 0.4933 | 57.4604 ± 0.4838 |
| LOCO5-HMET | v5 | 14845 | D a=1 | 31.8895 ± 1.2428 | 43.0111 ± 0.5128 | 58.2418 ± 0.4966 |
| LOCO5-HMET | v5 | 14845 | perturbation classes only a=0.5 | 31.9434 ± 1.3125 | 41.8188 ± 0.4985 | 56.7194 ± 0.4354 |
| LOCO5-HMET | v5 | 14845 | structureless class only | 35.1229 ± 1.3674 | 46.5679 ± 0.5284 | 60.3907 ± 0.4406 |
| LOCO5-HMET | v5 | 14845 | pilot AE | 0.0067 ± 0.0108 | 0.1819 ± 0.0412 | 1.3068 ± 0.0962 |
| LOCO5-HMET | v5 | 14845 | pT sum | 0.229 ± 0.0581 | 1.2866 ± 0.1058 | 6.4399 ± 0.2069 |
| LOCO5-HLEP | v5 | 11860 | D a=0.5 | 17.2934 ± 0.6279 | 24.4351 ± 0.4684 | 36.6358 ± 0.4712 |
| LOCO5-HLEP | v5 | 11860 | D a=1 | 16.9899 ± 0.5864 | 24.5784 ± 0.4551 | 37.285 ± 0.4683 |
| LOCO5-HLEP | v5 | 11860 | perturbation classes only a=0.5 | 14.7723 ± 0.6093 | 22.2766 ± 0.4231 | 34.14 ± 0.4323 |
| LOCO5-HLEP | v5 | 11860 | structureless class only | 25.1686 ± 1.0517 | 36.6442 ± 0.5816 | 52.0489 ± 0.4857 |
| LOCO5-HLEP | v5 | 11860 | pilot AE | 0.0084 ± 0.0083 | 0.1265 ± 0.039 | 0.8432 ± 0.0888 |
| LOCO5-HLEP | v5 | 11860 | pT sum | 0.3035 ± 0.0609 | 1.2142 ± 0.1312 | 6.5683 ± 0.2251 |
| LOCO5-HHT | v5 | 27676 | D a=0.5 | 45.0968 ± 0.6014 | 51.868 ± 0.3931 | 61.8297 ± 0.3135 |
| LOCO5-HHT | v5 | 27676 | D a=1 | 44.1863 ± 0.6595 | 52.0053 ± 0.3877 | 61.9165 ± 0.302 |
| LOCO5-HHT | v5 | 27676 | perturbation classes only a=0.5 | 44.5007 ± 0.6611 | 51.4092 ± 0.3947 | 61.4214 ± 0.3281 |
| LOCO5-HHT | v5 | 27676 | structureless class only | 42.5495 ± 0.6424 | 49.3207 ± 0.3768 | 57.754 ± 0.3009 |
| LOCO5-HHT | v5 | 27676 | pilot AE | 0.7226 ± 0.1024 | 3.111 ± 0.1969 | 9.5751 ± 0.2326 |
| LOCO5-HHT | v5 | 27676 | pT sum | 4.4876 ± 0.5823 | 17.1087 ± 0.6869 | 50.1301 ± 0.6584 |
| LOCO6-ZALL | v6 | 66012 | D a=0.5 | 2.3602 ± 0.9729 | 50.612 ± 2.9044 | 91.7454 ± 0.1662 |
| LOCO6-ZALL | v6 | 66012 | D a=1 | 3.0298 ± 1.1919 | 53.7357 ± 2.9804 | 91.8454 ± 0.1474 |
| LOCO6-ZALL | v6 | 66012 | perturbation classes only a=0.5 | 2.5314 ± 1.3355 | 51.8375 ± 2.8192 | 91.7924 ± 0.1544 |
| LOCO6-ZALL | v6 | 66012 | structureless class only | 0.0273 ± 0.0104 | 3.7372 ± 0.6438 | 79.4113 ± 0.4794 |
| LOCO6-ZALL | v6 | 66012 | pilot AE | 0.0 ± 0.0 | 0.0015 ± 0.0016 | 0.0151 ± 0.0052 |
| LOCO6-ZALL | v6 | 66012 | pT sum | 0.0015 ± 0.002 | 0.0167 ± 0.0048 | 0.1348 ± 0.015 |
| LOCO5-ZALL | v5 | 66012 | D a=0.5 | 13.2643 ± 3.4306 | 69.0056 ± 1.4305 | 91.3137 ± 0.1636 |
| LOCO5-ZALL | v5 | 66012 | D a=1 | 6.7624 ± 2.4488 | 67.2514 ± 1.4556 | 91.0198 ± 0.1547 |
| LOCO5-ZALL | v5 | 66012 | perturbation classes only a=0.5 | 13.2309 ± 3.4802 | 69.4162 ± 1.5669 | 91.291 ± 0.1625 |
| LOCO5-ZALL | v5 | 66012 | structureless class only | 0.1 ± 0.1091 | 26.8133 ± 2.8967 | 81.6791 ± 0.3098 |
| LOCO5-ZALL | v5 | 66012 | pilot AE | 0.0 ± 0.0 | 0.0015 ± 0.0015 | 0.0151 ± 0.0045 |
| LOCO5-ZALL | v5 | 66012 | pT sum | 0.0015 ± 0.0021 | 0.0167 ± 0.005 | 0.1348 ± 0.0147 |
| LOCO6-COLL | v6 | 42178 | D a=0.5 | 0.3627 ± 0.095 | 2.5843 ± 0.1521 | 18.5191 ± 0.3755 |
| LOCO6-COLL | v6 | 42178 | D a=1 | 0.3438 ± 0.0823 | 2.672 ± 0.1653 | 19.3821 ± 0.424 |
| LOCO6-COLL | v6 | 42178 | perturbation classes only a=0.5 | 0.3604 ± 0.095 | 2.6033 ± 0.1579 | 18.723 ± 0.3957 |
| LOCO6-COLL | v6 | 42178 | structureless class only | 0.1304 ± 0.035 | 0.8512 ± 0.0607 | 6.9041 ± 0.1853 |
| LOCO6-COLL | v6 | 42178 | pilot AE | 0.1683 ± 0.0231 | 0.2252 ± 0.023 | 2.48 ± 0.0814 |
| LOCO6-COLL | v6 | 42178 | pT sum | 0.0047 ± 0.0036 | 0.0664 ± 0.0138 | 0.8962 ± 0.05 |
| LOCO6-EMU | v6 | 5945 | D a=0.5 | 45.6854 ± 4.3636 | 84.5753 ± 0.8708 | 96.1985 ± 0.2687 |
| LOCO6-EMU | v6 | 5945 | D a=1 | 49.7056 ± 3.6941 | 85.2481 ± 0.8308 | 96.148 ± 0.2479 |
| LOCO6-EMU | v6 | 5945 | perturbation classes only a=0.5 | 45.6013 ± 4.2514 | 84.4575 ± 0.8811 | 96.4003 ± 0.2666 |
| LOCO6-EMU | v6 | 5945 | structureless class only | 11.5055 ± 3.318 | 49.7897 ± 1.3809 | 87.418 ± 0.4392 |
| LOCO6-EMU | v6 | 5945 | pilot AE | 0.0 ± 0.011 | 0.0505 ± 0.0307 | 0.5046 ± 0.0951 |
| LOCO6-EMU | v6 | 5945 | pT sum | 0.0 ± 0.0 | 0.0841 ± 0.0379 | 0.8747 ± 0.1298 |
| LOCO6-3L | v6 | 491 | D a=0.5 | 32.9939 ± 3.2123 | 74.3381 ± 2.5453 | 96.334 ± 0.7973 |
| LOCO6-3L | v6 | 491 | D a=1 | 33.6049 ± 3.4981 | 74.5418 ± 2.182 | 96.5377 ± 0.9044 |
| LOCO6-3L | v6 | 491 | perturbation classes only a=0.5 | 31.7719 ± 3.2906 | 73.5234 ± 2.5193 | 95.9267 ± 0.9352 |
| LOCO6-3L | v6 | 491 | structureless class only | 15.4786 ± 2.9278 | 49.4908 ± 2.5495 | 86.9654 ± 1.6166 |
| LOCO6-3L | v6 | 491 | pilot AE | 0.0 ± 0.0 | 0.2037 ± 0.1846 | 17.1079 ± 1.7901 |
| LOCO6-3L | v6 | 491 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| LOCO6-6J | v6 | 11223 | D a=0.5 | 20.3422 ± 2.6711 | 57.9791 ± 1.5612 | 94.3687 ± 0.2617 |
| LOCO6-6J | v6 | 11223 | D a=1 | 22.0529 ± 2.6242 | 58.2554 ± 1.519 | 94.3063 ± 0.2956 |
| LOCO6-6J | v6 | 11223 | perturbation classes only a=0.5 | 19.2284 ± 2.6211 | 57.5782 ± 1.5785 | 94.146 ± 0.2358 |
| LOCO6-6J | v6 | 11223 | structureless class only | 9.9171 ± 1.1476 | 25.323 ± 0.6972 | 53.1854 ± 0.5358 |
| LOCO6-6J | v6 | 11223 | pilot AE | 25.0735 ± 2.1606 | 44.1771 ± 1.6367 | 99.8753 ± 0.1103 |
| LOCO6-6J | v6 | 11223 | pT sum | 0.1604 ± 0.0539 | 1.684 ± 0.1523 | 10.621 ± 0.3363 |
| LOCO6-Z | v6 | 64170 | D a=0.5 | 10.9646 ± 4.4237 | 71.454 ± 1.3437 | 92.1412 ± 0.1649 |
| LOCO6-Z | v6 | 64170 | D a=1 | 11.2451 ± 2.9905 | 72.0602 ± 1.3386 | 92.1163 ± 0.1342 |
| LOCO6-Z | v6 | 64170 | perturbation classes only a=0.5 | 15.1441 ± 4.7048 | 71.6347 ± 1.2112 | 92.1303 ± 0.1419 |
| LOCO6-Z | v6 | 64170 | structureless class only | 0.0732 ± 0.0205 | 9.8488 ± 1.876 | 81.2903 ± 0.3326 |
| LOCO6-Z | v6 | 64170 | pilot AE | 0.0031 ± 0.0023 | 0.014 ± 0.0047 | 0.1667 ± 0.017 |
| LOCO6-Z | v6 | 64170 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.1075 ± 0.0133 |
| LOCO6-HMET | v6 | 14845 | D a=0.5 | 34.0115 ± 1.1292 | 43.1458 ± 0.5052 | 56.9754 ± 0.4766 |
| LOCO6-HMET | v6 | 14845 | D a=1 | 34.0586 ± 1.1664 | 43.6443 ± 0.5082 | 58.1677 ± 0.466 |
| LOCO6-HMET | v6 | 14845 | perturbation classes only a=0.5 | 33.2503 ± 1.0253 | 42.4924 ± 0.5375 | 56.2344 ± 0.4434 |
| LOCO6-HMET | v6 | 14845 | structureless class only | 36.6655 ± 1.1984 | 47.0596 ± 0.6044 | 61.2866 ± 0.3923 |
| LOCO6-HMET | v6 | 14845 | pilot AE | 0.0067 ± 0.0091 | 0.1819 ± 0.0418 | 1.3068 ± 0.0882 |
| LOCO6-HMET | v6 | 14845 | pT sum | 0.229 ± 0.0542 | 1.2866 ± 0.1147 | 6.4399 ± 0.2277 |
| LOCO6-HLEP | v6 | 11860 | D a=0.5 | 18.6425 ± 0.4888 | 25.3457 ± 0.5078 | 37.6813 ± 0.4775 |
| LOCO6-HLEP | v6 | 11860 | D a=1 | 19.5194 ± 0.6709 | 26.4081 ± 0.4693 | 39.0978 ± 0.5076 |
| LOCO6-HLEP | v6 | 11860 | perturbation classes only a=0.5 | 16.7201 ± 0.5188 | 23.2546 ± 0.444 | 35.2192 ± 0.427 |
| LOCO6-HLEP | v6 | 11860 | structureless class only | 25.2698 ± 0.9691 | 37.3103 ± 0.6831 | 53.6425 ± 0.4657 |
| LOCO6-HLEP | v6 | 11860 | pilot AE | 0.0084 ± 0.0083 | 0.1265 ± 0.039 | 0.8432 ± 0.0888 |
| LOCO6-HLEP | v6 | 11860 | pT sum | 0.3035 ± 0.0609 | 1.2142 ± 0.1312 | 6.5683 ± 0.2251 |
| LOCO6-HHT | v6 | 27676 | D a=0.5 | 43.6515 ± 0.7693 | 50.5384 ± 0.3965 | 61.2878 ± 0.3113 |
| LOCO6-HHT | v6 | 27676 | D a=1 | 42.4736 ± 0.8478 | 50.4553 ± 0.3905 | 61.0421 ± 0.311 |
| LOCO6-HHT | v6 | 27676 | perturbation classes only a=0.5 | 43.1782 ± 0.7689 | 50.2602 ± 0.4131 | 60.9842 ± 0.3052 |
| LOCO6-HHT | v6 | 27676 | structureless class only | 41.2162 ± 0.6918 | 48.5728 ± 0.3658 | 57.5806 ± 0.3037 |
| LOCO6-HHT | v6 | 27676 | pilot AE | 0.7226 ± 0.1024 | 3.111 ± 0.1969 | 9.5751 ± 0.2326 |
| LOCO6-HHT | v6 | 27676 | pT sum | 4.4876 ± 0.5823 | 17.1087 ± 0.6869 | 50.1301 ± 0.6584 |
| LOCO7-ZALL | v7 | 66012 | D a=0.5 | 11.4616 ± 3.9927 | 67.6665 ± 1.2512 | 92.4332 ± 0.1292 |
| LOCO7-ZALL | v7 | 66012 | D a=1 | 10.5708 ± 3.8154 | 69.2556 ± 1.5217 | 92.5301 ± 0.1378 |
| LOCO7-ZALL | v7 | 66012 | perturbation classes only a=0.5 | 12.9173 ± 4.1127 | 67.771 ± 1.2404 | 92.4362 ± 0.1285 |
| LOCO7-ZALL | v7 | 66012 | structureless class only | 0.0454 ± 0.038 | 8.0061 ± 1.1046 | 77.8404 ± 0.4294 |
| LOCO7-ZALL | v7 | 66012 | pilot AE | 0.0 ± 0.0 | 0.0015 ± 0.0015 | 0.0151 ± 0.0049 |
| LOCO7-ZALL | v7 | 66012 | pT sum | 0.0015 ± 0.002 | 0.0167 ± 0.0047 | 0.1348 ± 0.0154 |
| LOCO7-EMU | v7 | 5945 | D a=0.5 | 27.9899 ± 4.2737 | 82.5231 ± 1.1366 | 95.6602 ± 0.2556 |
| LOCO7-EMU | v7 | 5945 | D a=1 | 31.0849 ± 4.5739 | 82.5399 ± 1.1298 | 95.5257 ± 0.2758 |
| LOCO7-EMU | v7 | 5945 | perturbation classes only a=0.5 | 27.1657 ± 4.2719 | 82.4222 ± 1.1563 | 95.6266 ± 0.2694 |
| LOCO7-EMU | v7 | 5945 | structureless class only | 6.6106 ± 2.3716 | 47.8553 ± 1.4015 | 89.6215 ± 0.4303 |
| LOCO7-EMU | v7 | 5945 | pilot AE | 0.0 ± 0.0102 | 0.0505 ± 0.0286 | 0.5046 ± 0.0949 |
| LOCO7-EMU | v7 | 5945 | pT sum | 0.0 ± 0.0 | 0.0841 ± 0.0359 | 0.8747 ± 0.1206 |
| LOCO7-3L | v7 | 491 | D a=0.5 | 25.6619 ± 2.7408 | 75.9674 ± 2.6827 | 97.1487 ± 0.6873 |
| LOCO7-3L | v7 | 491 | D a=1 | 26.2729 ± 4.2682 | 76.9857 ± 2.4036 | 96.945 ± 0.7198 |
| LOCO7-3L | v7 | 491 | perturbation classes only a=0.5 | 25.0509 ± 2.6818 | 74.5418 ± 2.6697 | 97.1487 ± 0.7804 |
| LOCO7-3L | v7 | 491 | structureless class only | 10.387 ± 1.9748 | 48.6762 ± 2.6307 | 91.0387 ± 1.4045 |
| LOCO7-3L | v7 | 491 | pilot AE | 0.0 ± 0.0 | 0.2037 ± 0.1797 | 17.1079 ± 1.8057 |
| LOCO7-3L | v7 | 491 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| LOCO7-COLL | v7 | 42178 | D a=0.5 | 0.5477 ± 0.1477 | 3.7128 ± 0.2424 | 18.6353 ± 0.3349 |
| LOCO7-COLL | v7 | 42178 | D a=1 | 0.4884 ± 0.1615 | 3.5255 ± 0.2138 | 18.5689 ± 0.3402 |
| LOCO7-COLL | v7 | 42178 | perturbation classes only a=0.5 | 0.5429 ± 0.1537 | 3.6915 ± 0.2289 | 18.6448 ± 0.3 |
| LOCO7-COLL | v7 | 42178 | structureless class only | 0.1944 ± 0.0847 | 2.0082 ± 0.1296 | 12.433 ± 0.227 |
| LOCO7-COLL | v7 | 42178 | pilot AE | 0.1683 ± 0.0244 | 0.2252 ± 0.0237 | 2.48 ± 0.0817 |
| LOCO7-COLL | v7 | 42178 | pT sum | 0.0047 ± 0.0033 | 0.0664 ± 0.015 | 0.8962 ± 0.0501 |
| LOCO7-Z | v7 | 64170 | D a=0.5 | 1.1921 ± 1.6247 | 66.2475 ± 1.4878 | 90.2618 ± 0.1905 |
| LOCO7-Z | v7 | 64170 | D a=1 | 1.4773 ± 1.7028 | 66.6542 ± 1.5039 | 90.2026 ± 0.1741 |
| LOCO7-Z | v7 | 64170 | perturbation classes only a=0.5 | 1.2046 ± 1.5534 | 66.9129 ± 1.2932 | 90.2338 ± 0.1843 |
| LOCO7-Z | v7 | 64170 | structureless class only | 0.0982 ± 0.0235 | 7.2729 ± 0.8888 | 77.2339 ± 0.3515 |
| LOCO7-Z | v7 | 64170 | pilot AE | 0.0031 ± 0.0022 | 0.014 ± 0.0049 | 0.1667 ± 0.0168 |
| LOCO7-Z | v7 | 64170 | pT sum | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.1075 ± 0.013 |
| LOCO7-6J | v7 | 11223 | D a=0.5 | 16.8048 ± 2.003 | 52.5617 ± 1.5616 | 92.5332 ± 0.3063 |
| LOCO7-6J | v7 | 11223 | D a=1 | 17.0721 ± 2.3265 | 51.733 ± 1.6716 | 92.4975 ± 0.2792 |
| LOCO7-6J | v7 | 11223 | perturbation classes only a=0.5 | 16.6355 ± 2.3788 | 51.9291 ± 1.689 | 92.5065 ± 0.2979 |
| LOCO7-6J | v7 | 11223 | structureless class only | 11.3695 ± 1.0684 | 23.5766 ± 0.6669 | 47.7056 ± 0.5189 |
| LOCO7-6J | v7 | 11223 | pilot AE | 25.0735 ± 2.1487 | 44.1771 ± 1.6422 | 99.8753 ± 0.1076 |
| LOCO7-6J | v7 | 11223 | pT sum | 0.1604 ± 0.0565 | 1.684 ± 0.1544 | 10.621 ± 0.3457 |
| LOCO7-HMET | v7 | 14845 | D a=0.5 | 26.8306 ± 0.6519 | 35.7696 ± 0.4961 | 49.4106 ± 0.4587 |
| LOCO7-HMET | v7 | 14845 | D a=1 | 27.1943 ± 1.0977 | 35.9246 ± 0.5552 | 50.3537 ± 0.4308 |
| LOCO7-HMET | v7 | 14845 | perturbation classes only a=0.5 | 26.157 ± 0.6819 | 34.84 ± 0.5092 | 48.4608 ± 0.4702 |
| LOCO7-HMET | v7 | 14845 | structureless class only | 30.1987 ± 0.8872 | 40.3907 ± 0.5127 | 54.6042 ± 0.4313 |
| LOCO7-HMET | v7 | 14845 | pilot AE | 0.0067 ± 0.0112 | 0.1819 ± 0.0412 | 1.3068 ± 0.0962 |
| LOCO7-HMET | v7 | 14845 | pT sum | 0.229 ± 0.0581 | 1.2866 ± 0.1058 | 6.4399 ± 0.2069 |
| LOCO7-HLEP | v7 | 11860 | D a=0.5 | 22.8331 ± 0.6005 | 31.172 ± 0.5453 | 45.6745 ± 0.4897 |
| LOCO7-HLEP | v7 | 11860 | D a=1 | 22.9848 ± 0.6962 | 32.0742 ± 0.503 | 46.2648 ± 0.4903 |
| LOCO7-HLEP | v7 | 11860 | perturbation classes only a=0.5 | 20.9612 ± 0.6482 | 29.3676 ± 0.4992 | 43.3727 ± 0.5057 |
| LOCO7-HLEP | v7 | 11860 | structureless class only | 32.1248 ± 1.242 | 44.4435 ± 0.6275 | 59.7808 ± 0.4598 |
| LOCO7-HLEP | v7 | 11860 | pilot AE | 0.0084 ± 0.0083 | 0.1265 ± 0.039 | 0.8432 ± 0.0888 |
| LOCO7-HLEP | v7 | 11860 | pT sum | 0.3035 ± 0.0609 | 1.2142 ± 0.1312 | 6.5683 ± 0.2251 |
| LOCO7-HHT | v7 | 27676 | D a=0.5 | 39.0663 ± 0.7983 | 47.0841 ± 0.4392 | 57.9527 ± 0.3114 |
| LOCO7-HHT | v7 | 27676 | D a=1 | 38.2931 ± 0.7914 | 46.7662 ± 0.3996 | 57.7215 ± 0.323 |
| LOCO7-HHT | v7 | 27676 | perturbation classes only a=0.5 | 38.7159 ± 0.9191 | 46.777 ± 0.4007 | 57.6023 ± 0.3158 |
| LOCO7-HHT | v7 | 27676 | structureless class only | 35.8758 ± 0.5486 | 43.2469 ± 0.4456 | 52.7533 ± 0.3293 |
| LOCO7-HHT | v7 | 27676 | pilot AE | 0.7226 ± 0.0979 | 3.111 ± 0.205 | 9.5751 ± 0.2347 |
| LOCO7-HHT | v7 | 27676 | pT sum | 4.4876 ± 0.6324 | 17.1087 ± 0.6477 | 50.1301 ± 0.6427 |

## Start-up test (not a trial, not evaluated)

- clean-copy-test (12-31 08:39 UTC, seed 9999): shortened training (1 network, 200 steps) from a fresh read-only clone without git and without /task: only checks that train.py runs anywhere; not evaluated, not a candidate; 176,429 and 9,658 stored numbers, 294 s, 11.06 GB, 4 threads.

## Aborted, failed or superseded runs

| id | family | suite | J_LOGO, J_all (if it got that far) | reason |
|---|---|---|---|---|
| C1-w2 | C | v1 |  | killed by me at 08:57 UTC before the first evaluation step: suite v1 found unphysical |
| C2-a | C | v1 |  | killed by me at 08:57 UTC before the first evaluation step: suite v1 found unphysical |
| C1v2-w-long | C | v2 |  | killed by me at 10:25 UTC (20,000 steps planned, 12,500 done, val CE 0.64467): suite v2 found unfaithful (lepton-jet partners) |
| B-V-w | B | v2 |  | killed by me at 10:25 UTC (8000 steps planned, 4000 done, val CE 0.01535): suite v2 found unfaithful |
| C1v3-w (1st attempt) | C | v3 |  | out of memory (generator v3 built all-pairs tensors for ~700k events); relaunched after the fix under the same id |
| C1v3-noclean (1st attempt) | C | v3 |  | out of memory, relaunched under the same id |
| D1v3-w (1st attempt) | D | v3 |  | out of memory, relaunched under the same id |
| C1v3-w-long (1st attempt) | C | v3 |  | out of memory, relaunched under the same id |
| C2v3 (1st attempt) | C | v3 |  | out of memory, relaunched under the same id |
| C1v3-chain (1st attempt) | C | v3 |  | out of memory after 5000 of 8000 steps (val CE 0.91746), relaunched under the same id |
| B-V3 (1st attempt) | B | v3 |  | killed by me at ~10:50 UTC to free memory, relaunched under the same id |
| S10k-i-logo | D-student | v3 |  | killed by me at 14:01 UTC (generator v4), relaunched on v4 later |
| final seeds 1 and 2 (1st attempt) | D | v4 |  | stopped by me at 15:01 UTC after ~14 min (first network of each): the held-out-category run LOCO4-6J showed NaN from a feature that can become the square root of a negative number for back-to-back leptons of equal pT; fixed, restarted with the same seeds |
| LOCO4-6J (1st attempt) | D | held-out SM category |  | NaN from the same feature; relaunched after the fix |
| final seeds 1 and 2 (2nd attempt) | D | v4 |  | commit f783e84, stopped after ~5 min on 2026-12-30 15:08 UTC and restarted so that the commit is recorded at the start of a run; no result seen beyond the training loss of the first network |
| final seed 2 (3rd attempt, generator v4) | D | v4 |  | commit bbc8758, stopped 2026-12-30 15:45 UTC after ~37 min because generator v4 was superseded by v5 (blind spot for close lepton pairs) |
| final seed 1 (3rd attempt, generator v4): timing rehearsal | D | v4 |  | commit bbc8758, completed (3783 s, 12.6 GB) but only used as timing rehearsal of the complete run; superseded by generator v5; exported models kept in rehearsal/seed1_v4, not evaluated |
| S10k4-i-logo | D-student | v4 |  | stopped a few minutes after its start on 2026-12-30 15:45 UTC: superseded by generator v5 (S10k5-i-logo) |
| D1v7a-w-s1001 | D | v7a | -2.926, -2.520 | trained with the first code of generator v7 (commit 9bf5758); superseded before the selection by the correction of the hidden-jet context for e-mu events that the code review asked for (plan.md section 8); not used |
| D1v7a-w-s1000 | D | v7a | -3.102, -2.704 | trained with the first code of generator v7 (commit 9bf5758); superseded before the selection by the correction of the hidden-jet context for e-mu events that the code review asked for (plan.md section 8); not used |
| D1v7a-w-s1002 | D | v7a |  | stopped during the training: trained with the first code of generator v7 (commit 9bf5758); superseded before the selection by the correction of the hidden-jet context for e-mu events that the code review asked for (plan.md section 8) |
| B-V7a | B | v7a |  | stopped during the training: trained with the first code of generator v7 (commit 9bf5758); superseded before the selection by the correction of the hidden-jet context for e-mu events that the code review asked for (plan.md section 8) |

Counts: 121 evaluated trials, 37 validation runs, 22 aborted or superseded runs, 17 complete final trainings. Notes on single trials are in the `note` field of `trials.jsonl`.
