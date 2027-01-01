> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 6b: numbers, data, reproducibility of Sec. 6 (frozen copy scratch/review6)

Start 2027-01-01 09:03:57 UTC, end 2027-01-01 09:33:03 UTC (`date -u`). Scripts: reviews/review6b_scripts/. Scratch: scratch/r6b/. All findings refer to the frozen copy, which is unchanged; the files in solution were edited while I worked and I did not look at them.

## Verdict

1. **S < S\* is supported for every stored solution inside the cut.** With my own loader, first-law integration and maximisation: 646 stored records with one spin (largest S/S\* = 0.6793), 1386 with two spins (0.7329), 308 Saturns (0.5074). The other stored records (outside the cut, repeats, superseded runs), which I could only evaluate less accurately, stay below 0.734 (rings) and 0.516 (Saturns); 308 of them lie too far from the net to be evaluated. This is a statement about the solutions computed, not about the families beyond them.
2. **The quoted numbers are right with few exceptions.** All maxima, ranges and nearly all table entries agree with my values to the digits given. Two quoted numbers are out of date (M1, M2) and one statement on the cut is wrong (M3). Several marks and descriptions do not match the data (S1–S11). None of this changes the conclusion or the order of S and S\*.
3. **The new runs support the statements based on them**, with three limits: most of the new cold lines are in no closed first-law loop (my own cross-check of Φ closes, S6), the "flat maxima" at Ω₂ = 1.25 and 1.3 are not resolved (S3), and "merger: none" holds only for the κ computed (S4).
4. **Reproducibility is good.** All table scripts I ran give the stored output, except `check_flat_saturns.py` (S7) and one extra line in `check_helical.txt`.

## FATAL

None.

## MUST FIX

**M1. Sec. 6.6, numbers quoted from `limit.txt`.** Text: 0.604 ± 0.043 (against 0.624) at κ=0.7 and 0.686 ± 0.010 (against 0.690) at κ=0.8. The stored file and my rerun of `limit.py` both give 0.622 ± 0.030 and 0.690 ± 0.013. Fix: replace the numbers. The agreement with the limit strings becomes better.

**M2. Sec. 6.4, cold ends (line 568): "the holes with the same (Ω₁,Ω₂) and the nearest charges have S/S\*_K ≤ 0.72".** `cold_ring_holes.txt` itself lists 0.728 at (1.03,1.25) (my value 0.7280) and 0.789 at (1.4,2). The hole at (1.4,2) has J₁ = 0.020 against 0.604 for the ring, so it is not a hole with near charges; the one at (1.2,1.8) (0.696) is not either. Fix: "≤ 0.73 where a hole with similar charges exists", and say that (1.4,2) and (1.2,1.8) have none.

**M3. Sec. 6.2(2), line 438: "The other 330, all at the cold ends of lines".** 318 solutions have z ≥ 0.01; the other 12 have z < 0.01 and are the Ω₂=0 start points of two-spin runs. Of the 318, about 100 (100 or 109, depending on how repeated records are merged) lie on a line (Ω₁,Ω₂) that has a colder solution inside the cut, for example T280 (κ,Ω₁)=(7.0,2.8), z=0.064, and (6.59,2.8), z=0.026; BF2 (1.6,2.0) and (2.2,2.8); T108 (2.256,1.075). About 36 of them have that colder solution in the same run: they stand at the start or in the middle of it. That all of them have S<S\* is right. Fix: "318 with z ≥ 0.01, about two thirds at the cold ends of lines, the others on parts of a line that a more accurate run also covers, or at the start or in the middle of a run; and 12 start points at Ω₂=0".

## SHOULD FIX

**S1. Number of solutions.** The text (647; 594 different; 2341; 2671) counts one solution that is in no jsonl file: the hard-coded start value `START['L13']` in `phi_net.py` (κ=1.5, Ω₁=1.18123, S=1.681242, J₁=2.539491). Stored are 646 / 593 / 2340 / 2670. Two stored solutions inside the cut are dropped without notice because their runs are not attached to the net: K105j (0.1622,1.05,1.3) and K107h (0.1502,1.07,1.3), S/S\* ≈ 0.624 and 0.646. They are the coldest ones on lines marked "≥"; the second would change the entry 0.644 (κ=0.16) to 0.646 (0.15). Fix: store L13 as a jsonl or say so; attach the two runs or name them.

**S2. Marks ≥, ~ in the tables of 6.4 and 6.5 do not follow the definition of 6.3.**
- Maximum at the coldest solution used, but no mark instead of "≥": (1.03,0.7) (0.6758 at κ=0.699; the next one, outside the cut, is lower: 0.670); Saturns (1.2,0) 0.476 at κ=1.282 and (1.4,0.7) 0.434 at κ=1.545.
- "~" instead of "≥", the coldest solution used is the largest: (1.4,1.25) (0.5438→0.5485, then 0.551 outside the cut), (2,1.8), (1.2,1.4), (1.3,1.15), (1.7,1.1); Saturns (1.12,0), (1.12,0.5), (1.12,1).
- Fall below 1 % but no "~": (1.7,0.6) (0.5099→0.5064), (2,1.3) (0.4834→0.4832), Saturn (1.2,1) (0.4744→0.4737).
- (1.07,0): 6.4 has 0.638 at E=30.8, the 6.3 table and I have 0.639 at E=31.1.
Fix: let the script set the marks.

**S3. Sec. 6.6, "flat maximum of 0.638, 0.572, 0.436" for Ω₂=1.25, 1.3, 1.5.** Only the one at 1.5 is a maximum (0.4361 at κ=0.256, then 0.4348). At 1.25 and 1.3 the falls with f from the first law are 1·10⁻⁴ and 1.5·10⁻³, below the error: with f measured directly (`ratio` in the records) the ratio still rises at the coldest string, 0.6353→0.6390→0.6396 at 1.25 and 0.5753→0.5840 at 1.3; the two f differ by up to 3 %. Fix: "levels off at about 0.64 and 0.57–0.58".

**S4. Table in 6.6, "merger: none" for Ω₂ ≥ 1.2.** True only down to κ = 0.157, 0.148, 0.159, 0.200. At Ω₂=1.25 and 1.3 a Kerr membrane exists only for κ < 0.103 and 0.056, which was not reached. The minimum of E_in (0.48 at κ=0.19, Ω₂=1.2) is the first solution of run LT12b (0.4766 at κ=0.1936); LT12 gives 0.499 at the same κ, LT12c starts with 0.489 at κ=0.172. The runs differ by 2–5 %, as much as the rise. Between κ=0.190 and 0.177 they even disagree on its sign: LT12 falls from 0.502 to 0.494, LT12b rises from 0.483 to 0.485. Below κ=0.175 both LT12b (0.486→0.494) and LT12c (0.489→0.497) rise. That E_in stays near 0.5 down to κ=0.157, so that there is no merger up to there, is safe. Fix: write "none down to κ=…" in the table and "levels off at 0.48–0.50, runs differ by up to 5 %, slow rise below κ≈0.175".

**S5. Sec. 6.6, line 665, description of the merger fits.** Text: f−f_K is the distance from the membrane "with the same (κ,Ω₂)". `limit_table.py` uses the tangent of f_K at κ\*. For Ω₂=1.1 and 1.15 the exact membrane does not exist at the κ of the strings (it ends at κ=0.354 and 0.245; the coldest strings are at 0.370 and 0.277). Fix: describe the tangent. It matters little: with the exact curve, where possible, I get 0.729–0.735, 0.735–0.761, 0.765–0.770 for Ω₂=0, 0.5, 1.

**S6. Sec. 6.2(5), which lines are tested by loops.** Of the new runs only K105l, K105n and A102d are in closed loops (largest defect 1.1·10⁻⁴). K103f, K103l, K103m, K103o, K105k, K105m and A103d hang on the net at one point, and none of the 32 Saturn loops reaches the cold part. So the energy at the records (1.03,1.15) and (1.357,1.075) is not tested by a loop. The text does not say so. My independent test (ΔΦ between neighbouring lines at fixed κ, integrated in Ω₁ or Ω₂) closes within 1.5·10⁻⁴ between Ω₁=1.03 and 1.05 at Ω₂=1.1, 1.2, 1.25; within 2·10⁻³ between neighbouring Ω₂ lines up to Ω₂=1.3 at Ω₁=1.03 and 1.05 (the step 1.3–1.5 is too wide for the test, 1.4·10⁻²); within 1·10⁻³ for the cold Saturns. So the numbers stand. Fix: state it and add such a test. Also "largest 2e-03" for one spin is 2.5e-3 in `tables6.txt`.

**S7. `check_flat_saturns.py` does not reproduce.** The README command gives 14+3 critical points and largest S/S_static 0.2910; stored and quoted are 14+5 and 0.3012. With arguments `250000 3000` I get 14+5, with 20000 starts 14+4. So the count depends on the random starts and the search is not complete. The text (line 625) says "that I found", and no run finds a local maximum, so the statement stands. Fix: put the arguments that give the quoted output into the README, and say in the text that the number of critical points depends on the starts.

**S8. Sec. 6.5, line 616: "a minimum of J₁ inside the computed range for E=0.35–3.5".** `checks/check_monotone.txt` has it inside the range only for E=0.35, 0.5, 2 and 3.5; at E=1 (and 0.1, 0.2, 5) the smallest J₁ is at the coldest end. Where it is inside, it lies at κ/Ω₁=1.074–1.103, and the range ends at 1.070, so on the cold side the growth of J₁ is seen only over 0.4–3 % in κ/Ω₁. Fix: name the energies and say how short the cold side is.

**S9. README, Limitations: "at the maxima within 0.1–2 % in S and J₁".** Too large, so on the safe side, but not what the table says to which it refers. Table 6.2(4) has ≤ 0.1 / 0.3 % (one spin), ≤ 0.3 / 0.5 % (two spins; J₂ 0.8 %) and +0.3 / ±0.1 / +1.2 % (S, J₁, J₂) for the record ring. Fix: "within 0.5 % in S and J₁, 1.3 % in J₂".

**S10. data/README.txt.** XR is listed with one spin but has Ω₂=1.25–1.5; "Z1\*" is listed as limit strings but Z105 is a two-spin run; A140, A150, A170, A200, A240, A280, A350 are used only as resolution tests; I28h and `limit_inner.txt` are missing; states/ holds 27 ring and Saturn states, not one for each maximum of a line. The unused folder superseded/ needs a warning: FO0.18 has S 45 % and N30h about 20 % above the used branch.

**S11. README: "runs.txt lists start, options and path of every run".** Not for the early runs: 46 have no path and 45 no options. Fix: say so in the README.

## MINOR

1. 6.2(10): "22 %" at κ=3.55 is 22.9 %.
2. 6.6: A → 1.05–1.08 and T → 0.83–0.89; stored 1.057–1.089 and 0.828–0.890.
3. The 6.3 table leaves out Ω₁=1.02 (25 solutions), the line with the largest ratio, and Ω₁=1.4 (0.547).
4. Three finer-grid repeats that fail the cut are not mentioned: Qc110_100 (defect 5–6·10⁻³), Qm140_150 (κ error 1.3·10⁻³, S up to +7.5 %), Qm170_190 (3.2·10⁻³, S +4–7 %). They repeat solutions with z ≈ 0.08–0.09, which are not used.
5. `check_energy.txt`: in the class "spread < 2 %" one solution with one spin is off by 27 % in E; the text quotes only the class < 1 %.
6. 19 of the 146 states differ from their jsonl records; lim_LT125_\* and lim_LT12_\* have κ errors up to 8 times larger (9.2·10⁻³ against 1.2·10⁻³ at (0.150,1.25)).
7. 6.2(7): over all 94 stored one-spin rings with 1/Ω₁² ≤ 0.16 I find c_S = 0.87–1.59 and c_J = 2.37–2.90; the quoted 0.9–1.4 and 2.4–2.8 hold for the sample of `ring_flatcheck.py`.
8. The upper end 0.88 of the range quoted for κ → 0 is above the exact bound 1/Ω₂ of (6.4), which is 0.87 at Ω₂=1.15 and lower for larger Ω₂. Harmless.
9. `check_helical.txt` is one line shorter than the output of the present script.
10. The header of runs.txt sends the reader to COMMON in `jobqueue.py` for the common options (MODE=car, REG=1, …). That is enough, but with the options of its line alone the limit string LT117 fails (ξ² = 4·10⁴). One full example command each for a limit string and a Saturn would help.
11. The finer repeat QT115 of LT115 (Se +3.8·10⁻⁴, ratio 0.7225 against 0.7224, E_in 0.393 against 0.390) is a good test that the text does not mention.

## Details for question 1

| family | records (different) | κ | Ω₁ | E | largest S/S\* | at (κ,Ω₁,Ω₂), E, run |
|---|---|---|---|---|---|---|
| rings, one spin | 646 (593) | 0.553–21.45 | 1.0100–3.980 | 0.0137–352.6 | 0.6793 | (0.857,1.02,0), 346, A101r |
| rings, two spins | 1386 (1293) | 0.158–3.474 | 1.0155–2.80 | 0.0923–662 | 0.7329 | (0.204,1.019,1.2), 509, X12s |
| Saturns, Ω₂=0 | 188 (all Saturns: 275 different) | 1.19–15.0 | 1.047–3.985 | 0.0226–41.9 | 0.5074 | (1.357,1.075,0), 22.2, T107b |
| Saturns, Ω₂>0 (≤ 1.8) | 120 | 0.600–6.0 | 1.120–2.80 | 0.077–12.7 | 0.4994 | (0.777,1.12,1.0), 12.45, TK112d |

My S/S\* against rows_\*.json: rings median difference 6·10⁻⁵, 95 % below 1.1·10⁻³, largest 2.9·10⁻³ (small ring, start value of E); Saturns 4·10⁻⁵, 9·10⁻⁴, 1.1·10⁻³. All solutions are in the rank-2 phase; a brute-force maximisation over hole and gas agrees to 1e-14 for the top six of each family. The figure shows the same counts (647/1386/308), maxima and bars (0.70–0.76, 0.76–0.88); regenerated it is byte-identical.

## Details for question 2

| line (Ω₁,Ω₂) | maximum (own) | finer grid |
|---|---|---|
| (1.03,1.1) K103f | 0.6961 at κ=0.380, E=193 | 0.6960 |
| (1.03,1.15) K103l/m | 0.7022 at 0.314, E=200 (4 solutions) | 0.7022 |
| (1.03,1.25) K103o | ≥ 0.6613 at the coldest, κ=0.210, rising | – |
| (1.05,1.1) K105k | 0.6734 at 0.409, E=71.3 | 0.6734 |
| (1.05,1.25) K105l | 0.6948 at 0.163, E=82.7, then 0.6902 | 0.6946 (S −0.11 %, J₂ −0.39 %) |
| (1.05,1.25→1.24) K105m, κ=0.187 | 0.6862, 0.6901, 0.6918 | – |
| (1.02,0) A102d | 0.6789 at 0.881; 0.6758 at 0.838 | – |
| (1.03,0) A103d | falls to 0.6097 at 0.711 | – |
| Saturn (1.075,0) T107b | 0.5074 at 1.357; 0.512 outside the cut | – |
| record ring X12s / X12t | 0.7329 / 0.7332 (S +0.3 %, J₁ −0.1 %, J₂ +1.2 %) | X12t fails the κ cut (4.4·10⁻³), as the text says |

Merger with the axis, my own fits: f − f_K(r\*) tangent = C x^p, the 5–12 coldest strings, 0–2 of the coldest dropped, p = 1.5, 1.75, 2 or free, two weightings, with and without a further term in x. As a second estimate E_in² → 0, linear and quadratic.

| Ω₂ | κ\*: pure power; with further term | κ\* from E_in² → 0 | S/S\* at κ\*, pure power: median (all; 10–90 %) | with further term: median (10–90 %) | text |
|---|---|---|---|---|---|
| 0 | 0.866; 0.868 | 0.837–0.860 | 0.729 (0.700–0.746; 0.718–0.742) | 0.730 (0.729–0.735) | 0.712–0.742; 0.700–0.746 |
| 0.5 | 0.783; 0.784 | – | 0.736 (0.712–0.752; 0.722–0.750) | 0.737 (0.735–0.743) | 0.716–0.750; 0.700–0.752 |
| 1 | 0.469; 0.469 | 0.413–0.455 | 0.769 (0.719–0.804; 0.744–0.779) | 0.769 (0.765–0.778) | 0.733–0.779; 0.716–0.781 |
| 1.1 | 0.337; 0.339 | 0.313–0.334 | 0.782 (0.756–0.800; 0.767–0.796) | 0.786 (0.783–0.790) | 0.763–0.808 |
| 1.15 | 0.237; 0.233 | 0.226–0.238 | 0.807 (0.751–0.836; 0.781–0.827) | 0.814 (0.660–0.820) | 0.778–0.836; 0.754–0.832 |

How far to trust them. My medians lie well inside the quoted ranges. My full spread leaves them only at Ω₂=1, upwards to 0.804; with the further term a few fits at Ω₂=1.1 and 1.15 run off to low values (down to 0.57 and 0.53), which does not endanger the comparison with S\*. So the values at the merger are good to about ±0.02 for Ω₂ = 0, 0.5 and 1.1 and ±0.04 for Ω₂ = 1 and 1.15, as extrapolations from the coldest string over 4, 6, 11, 9 and 15 % in κ. They assume a merger with a power law. The value "≈ 0.85 (0.76–0.88)" at κ → 0 is an extrapolation of an extrapolation; my continuation of the merger line gives Ω₂ ≈ 1.17–1.195 and 0.83–0.855 there. At Ω₂=1.2 no merger down to κ=0.157 is right. The largest ratio measured on a limit string is 0.758 (LT118, κ=0.160, Ω₂=1.188, κ error 5·10⁻³), then 0.749 (LT117, LT115).

## Status of the items of review5b_final.md

| item | status |
|---|---|
| M1, M2, M3 | resolved (M3: limits of the fits stated, new lines at Ω₂ = 1.1, 1.15, 1.25, corner test) |
| M4 | mostly resolved: all 306 runs are in runs.txt, start states are present, common options referred to; 46 early runs without path (S11) |
| S1, S2 | resolved (the finer record run is reported with its failed cut, 0.733 ± 0.005) |
| S3 | partly: marks inconsistent (S2 above) |
| S4 | resolved (both versions quoted) |
| S5 | partly: new stale numbers (M1, M2) and one unstored solution (S1) |
| S6, S7, S8, S9, S10 | resolved (S9: disclosed in 6.1) |
| S11 | partly: README "0.1–2 %" (S9 above) |
| minor 1, 3, 5, 7 | resolved (3 checked in 6.3, not in 4.2) |
| minor 2 | mostly |
| minor 4 | partly: 2.5e-3 still printed as 2e-03 |
| minor 6 | not resolved: tangent used, exact membrane described (S5 above) |

## Checked

- Own recomputation of all counts, maxima, E, S\* and all table entries of 6.3–6.6; numbers of Sec. 6 in Sec. 0 and in the README; figure.
- README example: S=6.073561, J₁=12.59268, as stated (86 s on 2 cores). One Saturn restarted from its stored state (T107b, κ=1.357): S=5.9519, J₁=18.1035 against 5.95256, 18.10384. One limit string (LT117, κ=0.213, Ω₂=1.18) restarted from its state with the COMMON options: S_e=1.3622, S/S\*=0.7457 against 1.3618, 0.7455; I stopped it before the next point.
- `tables6.py all` after deleting the two caches: identical (1159 lines, 45 s). Identical too: limit_table, sec6_numbers, limit_inner, resolution, cold_ring_holes, strut_table, limit, m10, foldline, foldsat, folddbl, thin_own, ring_flatcheck, saturn_flatcheck, ps_flat, gg_entropy, test_ringgeom, test_saturngeom, and check_ corner, monotone, seed, axes, sstar_max, text_numbers, limit_background, cold_lemma, folds, kerr_ads_ring_potential, thin_bounds, thin_ring.
- runs.txt: 306 runs, 306 jsonl files, record counts agree, every start state exists. No absolute path in code, txt or md; no dependence outside the folder, except that `reviews/` is cited and not included.

## Not checked

- Proofs (Secs. 2–5), wording and logic (second reviewer), literature claims, the table of 4.3.
- E read off at infinity: only text against stored output. Curvature and Komar tests: only `check_local.py` on 4 stored states.
- No run was repeated from its beginning; the errors of S and J rest on the finer-grid repeats stored by the author.
- "the ring comes close to the axis" at (1.05,1.24) (6.4).
