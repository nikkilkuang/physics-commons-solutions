# Review N_1: part N (numerical evidence for λ≠0) and the sentences that refer to it

Start: Thu Dec 31 09:39:14 UTC 2026. End: Thu Dec 31 10:41:15 UTC 2026 (both from `date -u`). Fresh context.

**Versions read (md5), all below `scratch/n22/stage/`:** `solution/parts/N_numerics.md` de1e7554d2c969072967050771df13f9; `solution/parts/00_header.md` 598124e730d4aff5a3581608f079884b; `solution/parts/F_global_rings.md` de873cfb56b3596d5e182e9899f0bc99; `solution/parts/99_reproduce.md` d412a4d7ed3417506a091e33830fb2f5; `README.md` eaec3459978bd8cc895d48610a435b95; `solution/novelty.md` d52be6a40dd73c2c00085003168180c5; `solution/code/README_codes.md` 551c6640959b56a6d21af59b0f5d208a; `numN_flow.py` 9236a7d85e3d594ddd787a853ce148b2; `numN_eval.py` 43b3b7359dd0f8b1b52d9f7708c29a5c; `numN_large.py` 9e03cabf79731e18c42cbd03d90e86ee; `numN_scan.py` 111d43b1ab08faa8774cdfb9180e171e; `numN_scan.txt` 24fe35ed388d4a487582e7bfde225511; `numN_start.json` 0ef17d9d08de63922c7691a307abdf14; `thmF_noreflection.py` 396acc4d79babc62397e9fb0a38e0deb. None of them was changed. Files of the referee: `scratch/n22/review_N/` (own programs in `own/`).

## 1. Verdict

**Correct after minor fixes.** The main numerical statement is confirmed with code that shares nothing with `numN_eval.py` and `residual`: for λ=1.75 and λ=1.2 the computed solutions with zero dipole charge satisfy the 5D equations up to a locally AdS5 boundary and have no closed timelike curves, and for |λ|=1 the computed one has them. But several accuracy figures in N.4 are not what the published command prints, the region next to the boundary was not tested although the text says "at all points", N.6 ends with a conclusion that is stronger than the computation, and the sentences about this review were written before it existed.

## 2. Issues

### Must fix

1. **N.4, table and the paragraph below it: residuals and 4|dz|²/|Λ| of (b) and (c) are not the output of the published command.** N.1 says that the numbers are the output of `code/numN_*.py`. For `report L175a.pkl::224`, `L175b.pkl::336`, `L12.pkl::288` one gets ((a) and (c) run by the referee, all three also in the output of the authors' own repetition, with the same values):

   | | text | printed by `report` | referee, summation without poles |
   |---|---|---|---|
   | (a) 4\|dz\|²/\|Λ\| | 0.9999 to 1.0002 | 0.9999 to 1.0001 | 0.99997 to 1.00010 |
   | (a) residual at 0.98 min r_∞ | 3·10⁻⁵ | 2·10⁻⁵ | 1.0·10⁻⁵ |
   | (b) 4\|dz\|²/\|Λ\| | 0.9983 to 1.0010 | 0.9984 to **1.0030** | 0.9999 to 1.0006 |
   | (b) residual at 0.8, 0.9, 0.98 | 2·10⁻⁶, 5·10⁻⁵, 2·10⁻⁴ | 1·10⁻⁶, **3·10⁻⁴**, **1·10⁻³** (0.95: 2·10⁻³) | 1.4·10⁻⁶, 3.6·10⁻⁶, 4.3·10⁻⁶ |
   | (c) 4\|dz\|²/\|Λ\| | 0.9997 to 1.0014 | 0.9995 to 1.0005 | 0.998 to 1.0002 |
   | (c) residual at 0.98 | 7·10⁻³ | **8·10⁻¹** (0.95: 8·10⁻⁵) | 8.9·10⁻⁶ |

   The last column uses the same series, so the series are fine and the large values come from the Padé approximants of the high degrees (isolated poles close to the evaluation points are the likely reason; then the printed maximum is also sensitive to small changes of the series, and the table was presumably made with an earlier run). All other entries of the table are reproduced, up to the last digits of |Λ|Γ(0) (issue 14 and section 3). *Correction:* print the values of the final run, and either say "for r>0.9 min r_∞ the residual printed by `report` is dominated by errors of the Padé approximants; with a summation that has no poles, r=4Rw/(1−w)², it is ≤10⁻⁵ at seven latitudes for r=0.98 min r_∞ and ≤10⁻⁴ at 138 to 192 random points with r<min r_∞, in all four cases", or replace the summation in `report` by this one (series in w, R=1.9, 1.6, 1.5 for (a), (b), (c), R=1.0 for N.5; `own/ref.py`, `own/dbl.py`). The same remark explains issue 11.

2. **N.2 (i), N.4 "D is positive and the (t,t) entry is negative at all points", table in N.1 "S¹ spacelike everywhere": the region min r_∞<r<r_∞(x) was not tested.** `report` evaluates the residual (11 latitudes) and the signs at nine radii r≤0.98 min r_∞ and then the signs on the boundary curve itself. But r_∞(x) runs from 21.3 to 28.4. This is the region where the method is weakest: the Legendre coefficients are integrals over all latitudes and are continued past the radius at which z=0 at the first latitude, where the fields are in general not analytic (at a general locally AdS5 boundary there are terms z⁴ ln z in g and z² ln z in A). *Correction:* say which points were tested, and add a test in coordinates r/r_∞(x). The referee's test may be quoted: 1500 latitudes times 251 values of r/r_∞(x) between 0.002 and 0.9995: z>0, D²>0, (t,t) entry <0 and G₁₁/(1−x²)>0 for all four solutions, and s>0, det(φ¹,φ²)/(1−x²)>0 for (a), (b), (c) (smallest s: 0.027, 0.026, 0.021, next to the horizon); residual of the 5D equations between min r_∞ and r_∞(x), down to z≈0.0015: ≤5·10⁻⁵, 1.0·10⁻⁴, 1.8·10⁻⁴ for (a), (b), (c) and ≤1.2·10⁻⁵ for N.5. So the claim is right, only its support is missing. In N.4 write "at all points that were tested (…)".

3. **N.6, "So none of these solutions is regular up to an AdS5 end with a spacelike S¹."** This is a statement about the solutions; the scan shows only that the sums stop. For the positive amplitude they stop in 84 cases because the highest resolved degrees become of order one and in 79 cases because the Padé approximants differ by more than 1 % (negative amplitude: 55 and 108); in 44 of the 79 cases the highest degrees were still below 10⁻². The sentence in brackets that follows, the table in N.1 and README.md say it correctly. *Proposal:* "So for none of these horizons did the computation reach an AdS5 end with a spacelike S¹. (The sums stop because the highest resolved degrees become of order one (84 and 55 cases for the two signs) or because the Padé approximants disagree (79 and 108); this is not a proof that the solution is singular.)" What can be added in support: the referee recomputed three horizons with N=240 instead of 104 (λ=0.05, 0.5, 0.9), and the breakdown radius changes little or not at all (section 3.2).

4. **00_header, "Status of the claims", and README.md, "Reviews": "All twenty reports end with 'correct after minor fixes', and all changes they asked for are made", "checked by one more reader (`review_N_1.md`)".** These sentences were written before this report existed. They may stand only when the changes are really made; and the reader should learn that the check of part N was a check of a sample (section 4 says what was not checked). *Proposal:* "The numerical part N and the changes in the other parts that refer to it were checked by one more referee, partly with independent programs (`review_N_1.md`, which lists what was not checked)."

### Should fix

5. **N.6, `e0.32_6`: "z=0 is reached first at r≈17.7 near x=0.11 … and s<0 already at r=6".** `profile` prints 17 latitudes, and none of them is the first zero. With the referee's summation of the series N=260, M=80 the first zero is at **r=16.61, x=0.098** (the same for three choices of degrees and R; the class `Sol` of `numN_eval.py`, evaluated on a finer grid, agrees: z/z(0)=0.0011 at r=16.55 and −0.0007 at r=16.65, both at x=0.0985), and min_x s is −0.021 at r=4, −0.129 at r=5, −0.230 at r=6. *Proposal:* "z=0 is reached first at r≈16.6 near x=0.10 … and s<0 already at r=4".

6. **Coverage of the scan (N.1 table, N.6, header bullet).** "163 horizons, |λ|=0, …, 1, meridian between 0.2 and 31" hides that the medium-size S² were computed for some couplings only. Meridians in units |Λ|^{−1/2} (the AdS radius is 2 in these units, since |Λ|=4/L²): λ=0: 0.56–11.7; 0.05: 0.79–10.7; 0.1: 0.78–5.4; 0.3: 0.65–1.9; 0.5: 0.48–1.2; 0.9: 0.22–0.43; 1: 2.55–30.6. So for λ=0.3, 0.5, 0.9 only S² with a meridian shorter than the AdS radius were computed, for λ=1 none with a shorter one, and for |λ|>1 no small or medium S² at all, so nothing is known about how large the S² has to be for a regular solution. Say this in N.6. In the header bullet the words "and for smaller S² the summation of the solution breaks down before a boundary is reached" can be read as a statement about λ=1.75 and 1.2, too. *Proposal:* "and for smaller S² (163 horizons, all with |λ|≤1) the summation …; smaller S² with |λ|>1 were not computed." In the header table "no regular solution found for |λ|=1" can be completed by "and for the values |λ|<1 of the scan".

7. **Header bullet: global AdS5 is not mentioned, and "can leave them" is too strong.** N.7 (3) says that convergence is not known. *Proposal:* "… so a smooth solution with only U(1)² symmetry *may* leave them", and at the end of the bullet: "In all these solutions both axes reach the boundary: they are not rings in global AdS5, for which part N changes nothing." (README.md, item 6, and the last sentence of N.4 are fine in this respect. In item 6 "or break down before a boundary" should be "or their summation breaks down before a boundary".)

8. **N.1, first paragraph: "Corollary F1 (III) and part 2 of Theorem G exclude near-horizon geometries that have no non-gauge mode of integer order."** The exclusion is Theorem F, part 2, and it needs (R1), (R2) and a conformal metric of class C³; F1 (III) and Theorem G, part 2, are the cases in which its hypothesis is known to hold. *Proposal:* "with only U(1)² symmetry, Theorem F, part 2 (under (R1), (R2), conformal metric of class C³), excludes near-horizon geometries all of whose modes of integer order are gauge modes; Corollary F1 (III) and Theorem G, part 2, give examples."

9. **N.4: the resolution tests are not the same for the three solutions.** (a): only the number of degrees and M were varied, at the same N; (b): N=400 and 480; (c): no test is reported. Say so. The referee recomputed (c) with N=440, N_p=378, M=80 (summation without poles, degrees <256): r_∞ 21.289–28.357, s at the boundary 0.3680 (minimum) and 7.566 (pole), all minima of s as in the table. This can be quoted as the missing test.

10. **N.4, (a), "changes the minimum of s at the boundary by less than 10⁻³":** true (0.4746; degrees <320: 0.4747; M=70: 0.4746), but the command listed in part 99 (`boundary`) prints nine latitudes and not the minimum. List `report` instead.

11. **N.4, (b) with N=400: "at the boundary N=400 is not sufficient for (b) (degrees <256: minimum of s about 0.43)".** The 0.43 is what `boundary` prints (0.4331 at x=0), but it is again an artefact of the Padé approximants. The same series, degrees <256, summed without poles gives min s=0.466 and 11.005 at the pole, to be compared with 0.4657 and 11.002 for N=480. So the two resolutions agree at the boundary, too, to about 10⁻³, which is a better result than the one claimed. Only "all degrees: no usable result" is confirmed. *Proposal:* "at the boundary the Padé sums for N=400 are not usable (…); a summation without poles gives the same minimum as N=480 to 10⁻³."

12. **N.3, "for example for λ=0.9, 0.95, 1, 1.2, 1.5, 1.75, 3 (`numN_large.py LAM V0 n`), with meridians of length 45 to 107":** V₀ and n are not given, so this cannot be repeated. The referee's trials (V₀, n; meridians): λ=0.95 (−7, 16; 72.33 for both phases), 1.05 (−7, 16; 71.5, 71.6), 1.2 (−5, 12; 53.5, 53.7), 1.5 (−7, 16; 71.1, 71.2, and −7, 10; 43.9 twice), 1.75 (−7, 24; 107.0, 107.1), 3 (−7, 16; 71.1, 71.2, and −5, 10; 44.3, 44.5) converge; λ=0.9 (−7, 16) converges for phase − only (73.75; phase + stops with "Newton failed"); λ=0.88 (−7, 16) gave no result within 60 s. So the statement on existence is confirmed for 0.95≤λ≤3. Give the list of V₀ and n, mention that Newton's method does not converge for every choice, and replace "for every |λ|>√3/2" by "for every |λ|>√3/2, although we did not test values below 0.9".

13. **Stability is not mentioned.** The throat AdS2×ℝ³ of the extremal brane has, for |λ|>1.003, helical modes that depend only on the coordinate along the meridian and have complex exponents: with N=n(n+1), c=4λ/√6 and wave number k (units Γ=1) the referee finds (`own/helix.py`) N²−N(2k²±ck+2)+k²(k²±ck)=0, so N<−1/4 for 1.26<k/|Λ|^{1/2}<2.99 at λ=1.2 and for 0.90<k/|Λ|^{1/2}<4.75 at λ=1.75, and for no k at |λ|=1. This is the known instability towards spatially modulated phases (Nakamura, Ooguri, Park, arXiv:0911.0679; quoted from memory, to be opened before it is cited). The meridians of (a), (b), (c) are long enough for many such modes. This does not touch the existence question, but a reader should be told that exactly the solutions without closed timelike curves are probably unstable. *Proposal*, end of N.4: "For |λ|>1.003 the throat of the extremal brane is unstable against helical modes [reference], so these solutions are presumably not stable; we did not study this."

14. **99_reproduce.** (i) The list of scripts that need python-flint lacks `numN_flow.py`, `numN_eval.py`, `numN_scan.py run`. (ii) "Every check must report True / OK / PASS / PROVED" and the sentence after it, which lists the scripts that print numbers, do not mention `numN_*.py`. Add: "`numN_*.py` print the numbers of part N; the last digits, and the residuals for r>0.9 min r_∞, can differ" (see issue 1; in the repetition `numN_large.py` prints |Λ|Γ(0)=0.32973258 and 0.32982457 instead of …56 and …55).

### Suggestions

15. *The coefficient 1/8 in (N4) can be derived.* Extremal brane with ρ_h=L=1: ds²=−f(dt+wx̃dy)²+dρ²/f+ρ²(dx̃²+dy²+dz²)+2h dz(dt+wx̃dy), A=A_t(dt+wx̃dy)+Bx̃dy+a dz, to first order in w, B, h, a. With h=h₁(ρ−1)+… a solution that is regular at ρ=1 needs w=−√2 h₁/(4λ), B=√3 h₁/(4λ). With h₁=12k_z, x=12√12 k_z x̃, F=12 this gives (wx̃)²=x²/(8λ²F), which is the second term of (N4) (`own/n4.py`). Then "read off, not derived" can be dropped.
16. *(N3) has a first integral*: with V=ln F̃, Q̂Q̂'V'−Q̂²V'²−4yQ̂−Q̂²/F̃−8aQ̂^{1/2}=0. At x=0 it gives y=−(e^{−V₀}+8a)/4, so there is only one free constant, and F̃''=1−4aF̃Q̂^{−3/2} (`own/n3.py`).
17. *N.1/N.6, "in all examples there is one mode of order exactly n=1".* The scan does not record the eigenvalue σ. The referee computed it for all 163 horizons at the resolution of the scan: |σ|≤6.0·10⁻⁸ (`e0.38_1`), and it decreases fast with N (`b0.05_27`: 1.2·10⁻²² for N=104, 4.8·10⁻⁴⁸ for N=240; `b0.5_2`: 9.7·10⁻²⁵ and 1.7·10⁻⁵²). The value 4.8·10⁻⁴⁸ is stronger evidence than the 10⁻¹⁹ in N.7 (2) and could be quoted there.
18. *`numN_eval.py`, `causal`.* D² is clipped from below, so for D²≤0 the program prints s=−10¹⁴⁶ or similar (in `numN_scan.txt`: `b0_32`, `b0_36`, `e0.42_2` for the positive, `b0_36`, `e0.254_0`, `e0.25_0`, `e0.262_3`, `e0.28_3`, `e0.29_3` for the negative amplitude). Print "D²≤0" instead and mention it in N.6.
19. *N.7 (3).* The near-resonant degrees at order m are L≈m/κ≈39m for the large horizons, so for m≥9 (a), m≥11 (b), m≥12 (c) they are above N_p: the numerics contains no information on the small divisors of higher orders. This is worth a sentence, because it makes gap (3) larger than it sounds.
20. *N.2, uniqueness.* "fixed by the near-horizon geometry and by the sign of the amplitude" holds up to the tilt t→t+cφ², which is a gauge mode of order 1 (F.1).
21. *N.5, last sentence:* "for every |λ|=1 horizon with a large S²" → "for every reflection symmetric zero-dipole horizon with |λ|=1 and a large S²".
22. *novelty.md*, row on arXiv:2211.01385: "needs λ≠0" → "needs |λ|>√3/2 (N.3)".
23. *N.2:* state that X'>0 on [−1,1] (minimum 0.14 for the four large horizons), and that `horizon` prints (N2) with the opposite sign. *N.4:* give the non-degeneracy of z²G at the boundary, which is needed for "asymptotically locally AdS5" and is printed by `report` ((a): min G₁₁/(1−x²)=9.2·10⁻³, det(φ¹,φ²)/(1−x²)≥8.35·10⁻⁶, D/r≥1.2·10⁻³). *N.6:* `thmF_noreflection.py zd` also prints a residual of the 5D equations of 6·10⁻⁴ (N=96) and 3·10⁻³ (N=112) in coordinate components; mention it, since it grows with N.
24. *Header, "Conjectured: nothing is claimed":* N.3 and N.5 contain expectations ("one expects a spacelike S¹ only for |λ|>1", "the same is to be expected for every …"). Add "(part N contains expectations, marked as such)".

## 3. What was checked and how

### 3.1 Published commands, run in a copy of `solution/code` (NPROC=6 or 5, OMP_NUM_THREADS=1)

"Repetition" means the output of the authors' own repetition of all commands of part 99, which was running at the same time; the referee only read it.

| command | obtained | text |
|---|---|---|
| `numN_flow.py L175a 400 344 80 L175a.pkl` (346 s) | σ=1.5·10⁻²¹ | ≤10⁻¹⁹ (N.7) |
| `numN_flow.py L1 400 344 80 L1.pkl` (415 s) | σ=−9.1·10⁻²⁰ | ≤10⁻¹⁹ |
| `report L175a.pkl::224` | r_∞ 21.3367–28.1627; min s 0.0435 0.0623 0.1032 0.1919 0.2844 0.3783 0.4254, boundary 0.4746, pole 12.811; κ 3·10⁻⁶; residual 1·10⁻⁵ at 0.9 | same |
| `report L175a.pkl::320`, `L175a.pkl:70:224` | min s at the boundary 0.4747, 0.4746 | change <10⁻³ |
| `report L1.pkl::192` | r_∞ 21.9144–27.9168; 1.0000–1.0001; min s 0.0248 0.0340 0.0348 −0.0485 −0.1504 −0.2196 −0.2497, boundary −0.2996 at x=0.963; residual ≤7·10⁻⁶ | same (≤8·10⁻⁶) |
| `report L12.pkl::288` (series of the repetition) | r_∞ 21.2891–28.3549; all min s as in the table; pole 7.566; residual 6·10⁻⁶ at 0.9, 8·10⁻¹ at 0.98 | issue 1 |
| repetition, `report L175b.pkl::336` | r_∞ 21.3204–28.0846; all min s as in the table; pole 11.006 | issue 1 |
| repetition, `report L175b_400.pkl::344` | residual 5·10⁻⁵, 1·10⁻³, 2·10⁻², 3·10⁻¹ at 0.4, 0.6, 0.8, 0.9; min s 0.1884, 0.2792, 0.3698 (N=480: 0.1891, 0.2803, 0.3728) | same; "agree to 1 %": yes |
| repetition, `boundary L1_300.pkl::192` against `L1.pkl::192` | largest differences 9·10⁻⁵ in s, 2·10⁻⁴ in r_∞, 5·10⁻⁵ in A | "about 10⁻⁴": yes |
| `horizon`, `leading` (four series) | spread of (N2) ≤10⁻¹⁶; first term of (N2) varies by 5 %; window means differ from (N4) by ≤0.024 | 10⁻¹⁵; "several per cent"; <0.025 |
| `numN_large.py avg` | F̃(1)=0.2425…0.4994<1/2 | same |
| `numN_scan.py table numN_scan.txt` | 163 horizons, 18/11/10/10/11/11/92; smallest maximum of z/z(0) 0.393 (`e0.32_6`), next 0.558 | same |
| `numN_scan.py run 3 … b0.3_12 e0.35_1 b0_10 e0.3_0 b0.5_10 e0.42_2` | five lines identical to `numN_scan.txt`, the sixth differs only in the digits of issue 18 | – |
| `thmF_noreflection.py zd` | \|Λ\|Γ=0.27272356, 0.30000000, 0.08495188 at x=−1, 0, 1; periods 1.74546122 twice; singular values 2.0·10⁻¹², 3.7·10⁻¹², 6.3·10⁻⁶ | same |
| `numN_flow.py e0.32_6 260 222 80`, `profile … 3 6 12 17.7 20` | z/z(0)=−0.002 at r=17.7, x=0.114; min s −0.230 at r=6 | issue 5 |

The repetition needed about 47 minutes, so "about an hour" in part 99 is right.

### 3.2 Independent code (`own/ref.py`, `own/dbl.py`)

It reads only the Taylor coefficients of the series. The fields are re-expanded in w, r=4Rw/(1−w)² (plane cut along r<−R; the nearest singular point of (a) is at r≈−2.4), and summed as polynomials in w and in Legendre polynomials, without Padé approximants. (R must be chosen with care: for N.5 R=1.9 fails, because the noise in the orders above 60 is amplified; R=1.0 works.) The metric and A are then functions of (r,ξ); Riemann tensor (Landau–Lifshitz formula) and d⋆F by central differences with step 10⁻²⁰ in 420-bit arithmetic; both signs of the orientation were tried, and only the one of D.1 solves the equations (the other gives 0.03–0.5).

| | (a) | (b) | (c) | N.5 |
|---|---|---|---|---|
| r_∞ | 21.335–28.166 | 21.318–28.085 | 21.289–28.357 | 21.914–27.918 |
| 4\|dz\|²/\|Λ\| | 0.99997–1.00010 | 0.99990–1.00065 | 0.9982–1.0002 | 0.99999–1.00004 |
| s at the boundary: minimum; pole | 0.4746; 12.811 | 0.4657; 11.002 | 0.3680; 7.566 | −0.2996 at x=0.963; 0.679 |
| residual/\|Λ\| at 0.98 min r_∞, seven latitudes | 1.0·10⁻⁵ | 4.3·10⁻⁶ | 8.9·10⁻⁶ | 8.2·10⁻⁶ |
| residual at random points, r<min r_∞ (number) | 9.5·10⁻⁶ (187) | 6.3·10⁻⁵ (138) | 6.0·10⁻⁶ (138) | 1.0·10⁻⁴ (192) |
| residual at random points, min r_∞<r<r_∞(x) (number) | 4.0·10⁻⁵ (48) | 8.6·10⁻⁵ (30) | 1.8·10⁻⁴ (37) | 1.2·10⁻⁵ (39) |
| residual above the maxima of r_∞(x), z down to 0.0015 | 5.1·10⁻⁵ | 1.0·10⁻⁴ | 1.2·10⁻⁵ | 1.4·10⁻⁶ |
| surface gravity on the axis, rel. change up to the boundary | 1·10⁻⁵ | 2·10⁻⁴ | 4·10⁻⁴ | 3·10⁻⁴ |

The largest residuals at random points are at the pole and on narrow maxima. The values of min_x s at the radii of the table agree with the text to 10⁻⁴. Signs in the whole exterior: issue 2. (The series used for (b), for (c) and for (b) with N=400 were computed by the authors' repetition; the referee read copies of them.) Case (c) was in addition computed by the referee at another resolution, N=440, N_p=378, M=80 (329 s), degrees <256: r_∞ 21.2893–28.3572, 4|dz|²/|Λ| 0.9994–1.0001, s at the boundary 0.3680 and 7.566, minima of s at the seven radii 0.0344 0.0490 0.0806 0.1492 0.2210 0.2939 0.3305, residual 1.1·10⁻⁵ at 0.9 and 2.0·10⁻⁵ at 0.98 min r_∞, all signs in the exterior as in issue 2. The authors' `report` gives for the same series 0.9996–1.0004, 0.3680, 7.566, and as residual 6·10⁻⁶ at 0.8 but 3·10⁻⁴, 9·10⁻⁴, 2·10⁻⁴ at 0.9, 0.95, 0.98 min r_∞: again the errors of the Padé approximants (issue 1).

*Small and medium horizons.* σ for all 163 (`own` driver around `numN_flow.py … 1`, files `sig/*.txt`): |σ|≤6.0·10⁻⁸, spread of (N2) ≤2.7·10⁻⁵. Finer series, N=240, N_p=206: `b0.05_27` (M=80): `scan` gives nearly the same breakdown radius (r_c=5.05; N=104: 5.46). `b0.5_2` (M=70): for every choice of M, R and degrees the referee's sums give z/z(0)=0.537–0.735 at r=0.23 (`numN_scan.txt`: 0.541–0.731) and diverge between r=0.25 and 0.27; the largest coefficient of order m grows like 3.9^m for N=104 and N=240. `b0.9_2` (M=70): z/z(0)=0.41–0.69 at r=0.36 (`numN_scan.txt`: 0.419–0.688 at r=0.358), divergence between r=0.38 and 0.42 for every choice. This supports N.6: in these three cases the breakdown is not an effect of the resolution. At order m the largest coefficients have degrees between m/2 and m, i.e. close to or below the near-resonant degree m/κ (κ≈1 here), so an effect of small divisors cannot be excluded.

### 3.3 Formulas and logic

* (N2): rederived symbolically (`own/n2.py`), including g_{rψ} and g_{vr}(0): correct, sufficient, and no condition in higher orders. The gauge condition for A as well.
* Causality paragraph: correct. The argument for ∂₂+c∂_t is complete: at each point the set of c with positive norm is an interval because the (t,t) entry is negative, and an intersection of intervals that is invariant under c→−c contains 0 if it is not empty. Two consequences that are used silently hold as well: the Killing fields span a timelike direction ((R2) of F.1), so every point outside r=0 can be joined to the boundary by future and past directed timelike curves, and r=0 is an event horizon.
* The closed form r=24(1−w)/(1+w), w²=3u/(1+2u), and the factor 12√3: derived by hand, correct.
* (N3): rederived by averaging over the waves (`own/n3.py`): correct. (N4): both terms derived (issue 15), limits for V₀→−∞ correct. |λ|>√3/2 and the statements on F̃(1): correct within the numerics.
* arXiv:2211.01385: y₊^c=(1/2√2)√((ℓ−2)(ℓ+4)) is equivalent to ℓ(ℓ+2)=8(1+y²); section 5 contains the non-rotationally invariant near-horizon geometries: the citation is correct.
* Theorems: N.4 does not contradict anything proved. Theorem A is λ=0; Theorem E needs SO(3)×U(1); in Theorem F, part 2, the hypothesis "only gauge modes" fails because of the even mode n=1; part 1 and F.6 need a regular ring (R3), and here both axes are infinite; part 2 of Theorem G is about families with dipole charge.
* Meridian lengths of the four large and of the 163 horizons, recomputed: 71.12, 71.20, 71.25, 71.74; 0.217 to 30.57; `e0.32_6` 26.71: as in the text.

### 3.4 Sentences outside part N

Read against part N: header (table, bullet, "What is not settled", "Status", order of the parts), F.7 (b), README.md (item 6, "Not answered", methods, files, limitations, reviews), novelty.md (two new rows, search terms, conclusion), README_codes.md, 99_reproduce.md. `solution.md` contains all parts verbatim. That part N is numerical and not used in any proof is said in every place; that rings in global AdS5 remain open is said in the header under "What is not settled", in README.md and at the end of N.4, but not in the header bullet (issue 7). F.7 (b), README_codes.md and the cell of the header table say what part N supports, not more.

## 4. What was not checked

* The derivation of the ten equations in the head of `numN_flow.py` was not followed line by line; what was tested is that the resulting fields solve the 5D equations.
* The kernel at n=1 of the horizon without reflection symmetry (N.6) was computed with the authors' program only.
* Of the scan, 6 of 163 lines were repeated and 3 horizons recomputed with N=240; the others were only read. No independent program for the near-horizon geometries or for the series was written: an error common to all series would have to pass the 5D test.
* The solutions with the other sign of the amplitude (N.4) were only read in the output of `scan` (r=2.11, 2.11, 2.33).
* The literature search of novelty.md was not repeated; arXiv:2406.17489 was not opened. Parts A–J were read only as far as needed for the comparison.
* Error bounds: there are none, neither in the text nor here.

## 5. An incident

At 09:57:34 UTC the referee stopped a process with SIGSTOP by a pattern that was too broad; it also hit one process of the authors' repetition (`numN_flow.py L12 520 …`). It was continued with SIGCONT about 40 seconds later and finished normally ("exit 0 after 490 s"); its result agrees with the text. Only the time of this one run is affected.
