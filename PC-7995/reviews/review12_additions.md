# Review 12: the late additions to Section 8

State checked: `solution/solution.md` with sha256 96c1d6ca0f0f… (identical to `versions/solution_v13_2039Z.md`), with the scripts, data, `README.md`, `status.json` and `reviews/README.md` as of 20:48 UTC on 2026-12-31.

**Overall result.** The additions are correct: the argument about gains and losses of energy (item 3) holds step by step, and all quoted numbers follow from the scripts, which I reran with the same results. No theorem and no proof is affected. Two sentences about the runs should be corrected: the reason given for the lower minimum of ε in the finer runs is not the right one, and the comparison of D does not say that D(0) is common to both codes. The other points are trivial or are updates that become due with this report.

## 1. Radial periods

Correct up to rounding. My own computation (quadrature for 882 orbits, five of them confirmed by integrating the orbit) gives 335.5M to 880.4M for δ=10⁻⁴. The largest period belongs to L=L₀ and E=E^δ, and the lower end is the limit of small oscillations at the bottom of the well for L₀. `check_period.py` stops at a slightly larger amplitude and finds 335.7M, hence "336". "3 to 9 radial periods" is right (3.4 to 8.9), also for the run heavy (3.7 to 9.1) and the run small (3.4 to 8.9).

## 2. Test of (4.7) along trajectories

The script tests what the text says, and the numbers follow from the output. I evaluated Π, 𝓔, 𝓕, β and the right side of (4.7) with my own code along the same trajectories, for four of the six cases, and got the same deviations (2.03·10⁻⁵, 1.00·10⁻⁵, 3.24·10⁻⁵, 4.33·10⁻⁷). The test is sensitive: if any one of the four terms on the right side or of the two parts of β is left out, the deviation is at least 0.004 of the largest change of ln ε, instead of at most 3·10⁻⁴. "Halved" is right (factors 2.0 and 2.0 for η=0.11M, 1.85 for η=0.36M). "The largest change of ln ε" is the maximum over all 24 particles.

## 3. Gains and losses to first order in η

Every statement is correct.

* *Jump at one meeting.* It follows from (3.5), with the sign as stated (checked symbolically).
* *Largest gain.* 2η/(r−2M) ≤ 4η/M for one meeting is right.
* *Bound for a loss.* The chain of (in)equalities is right. The supremum over all L>12M² and 0<c₁≤M/4 is 1.7747 η/M. It is reached in the limit L→∞ with c₁=M/4 and r=r_b, and it grows monotonically with L and with c₁. For the example shell it is 1.565 η/M.
* *Between two losses.* After a loss the shell is inside the particle, so the next meeting is a gain. With ũ>u and u<0 this gain is at least (1−u²)η/(r−2M), and this quantity increases as the particle falls. So the gain outweighs the loss before it.
* *Conclusion for every distribution.* It follows by linearity.

I also searched with a method of my own: 20 falling particles with L/M² between 12.0001 and 10⁶, 3000 shell geodesics for each, and about 400 time offsets for each geodesic. The largest loss came within 0.03 % of the bound at r_b (for the particles that start with w=−100, equal to all printed digits), and no loss and no gain exceeded its bound. In the full nonlinear shell system, a packet built for a large loss gives a change of ln ε of −1.27η, −1.36η, −1.38η for η=10⁻³, 10⁻⁴, 10⁻⁵ (L=15M², bound 1.406η). This agrees with the first-order statement.

The numbers of the script (12 particles, 4000 and 27 shells, 1.77, 4.00, 116 shells, 2·10⁻⁶) agree with its output.

## 4. Second code

The outputs of all four cases were reproduced exactly.

* *Formula for D(t) in the docstring.* It agrees with (6.6c), provided no foreign matter is at r>r_b at t=0; this holds in all four cases. My own evaluation of (6.6c), with the Casimir function integrated numerically, differs from the script only by a constant. This constant comes from D(0): the script takes D(0) from the complete set of initial particles, not from the sample (point 2 below).
* *Case beam.* It uses the same random numbers and weights as `run_tests.py`, and D(0)=0 is right because the beam starts inside r_b.
* *Differences.* My recount from the raw snapshots gives at most 0.0058 for the three curves. For D the largest difference is 0.706 % (beam). The restriction to t≥60M hides nothing: at t=0, 20M and 40M the differences are smaller.
* *No particle came back* out of r<r_b; the snapshots confirm this.

## 5. Test of the resolution

I repeated all three fine runs. The output is the same except for the run times, and the csv files agree to 1.4·10⁻¹⁴. The quoted numbers are right. Changes from the coarse to the fine run (N_lost at t=1000M):

| case | min N_well/N_g | min m_J/M^δ | N_lost/N_g | min ε at r_b |
|---|---|---|---|---|
| kick | −0.0004 | −0.0003 | −0.00003 | −0.00115 |
| bigkick | −0.0030 | −0.0011 | −0.0009 | −0.00119 |
| heavy | −0.0005 | −0.0018 | −0.0002 | −0.00108 |

All minima lie between t=580M and t=800M. The reason given for the last column is not right (point 1 below).

## 6. README.md, status.json, reviews/README.md

The statements about the additions, about review 11 and about the final version are correct. The seven corrections of review 11 have all been made. The list of differences between version 12 and the final text agrees with my own comparison of the two files. The run times given in `README.md` for the scripts I ran are about right (the fine runs took 1.1 to 1.6 min, the second code half a minute). One explanation is incomplete (point 5), and the sentences "not reviewed again" are out of date with this report (point 3).

## Points to correct, more important first

1. **`solution/solution.md`, line 656** ("because the finer sample contains particles closer to the top of the barrier, E⁰+g=0.9845"). For kick and bigkick both samples contain lost particles within 10⁻⁴ of the top of their *own* barrier. What changes is the smallest L in the sample. For kick and bigkick it is 15.162 in the coarse sample, with barrier height Ψ_L(s_L)=0.98700, and 15.085 in the fine one, with height 0.98583. The smallest ε found are 0.98698 and 0.98583 (kick), 0.98698 and 0.98579 (bigkick). In heavy the smallest L are 15.153 and 15.080, with heights 0.98687 and 0.98575 (computed with M=1), and the smallest ε are 0.98643 and 0.98535, about 4·10⁻⁴ below them.
   Proposed: "… and the smallest $\varepsilon$ at $r_b$ decreases by at most $0.0012$, because the smallest $L$ in the finer sample is closer to $L_0=15$ ($15.085$ instead of $15.162$ for kick and bigkick), where the barrier is lower; for $L=L_0$ its top is $E^0+g=0.9845$."
2. **`solution/solution.md`, line 656** ("and for $t\ge60M$ the values of $D$ by at most $0.7\%$ of the largest one"). The text should say that D(0) is the same number in both codes by construction, so that only the change of D is compared. With D(0) taken from the sample itself, the largest difference over all output times would be 2.0 % for kick and 0.85 % for bigkick.
   Proposed: "… and the values of $D$ by at most $0.7\%$ of the largest one, where $D(0)$ is computed from the complete set of initial particles in both cases and only the change of $D$ comes from the sample."
3. **`README.md`, line 3; `status.json`, line 5; `reviews/README.md`, lines 20–25** (update, not an error). The additions have now been reviewed. Proposed for README: "The additions to Section 8 that came after that check were reviewed separately and are correct, apart from small corrections (`reviews/review12_additions.md`)." `status.json` needs the same change, and the table in `reviews/README.md` needs a row for this report. If `solution.md` is changed, line 25 there must name the new final text.
4. **`solution/solution.md`, line 639** (trivial). "from $336M$ to $880M$" should be "from $335M$ to $880M$" (335.5 to 880.4).
5. **`reviews/README.md`, line 25** (trivial). The change from the Schwarzschild field to the field of the shell explains only the upper end of the corrected range (889M to 880M). It does not explain the lower end (341M to 336M), because in the Schwarzschild field the smallest period is 336.0M. Proposed: "(`check_period.py` now uses the field of the shell instead of the Schwarzschild field, and includes orbits close to the bottom of the well)".

## What I did not check

* The proofs. I used Sections 1 to 6 only for the definitions and for (3.5), (3.6), (4.2), (4.7) and (6.6c).
* That `shell_code.py` is an unchanged copy of the referee's file and was written independently of `evolve.py`; the files that could show this are not among those named in the brief.
* The statement in `status.json` that the numbers of Section 8 were recomputed with separate programs; it refers to `log.md`.
* The parts of `README.md`, `status.json` and `reviews/README.md` that do not concern the additions, review 11 or the final version.
* `grs_shell.py` and `quiet_shell`, which both codes share; I used them as they are.
* The evolution runs to t=3000M were not repeated, and the second code was run only with the stored sample and time step.
* A bound for the terms of second order in η in item 3. The text does not claim one.

I listed the names of the files in `scratch` and `scratch/final`, but read nothing there, nor `log.md` or `plan.md`. My scripts are in `scratch/review_P/own/`, the outputs of the reruns in `scratch/review_P/rerun/`.
