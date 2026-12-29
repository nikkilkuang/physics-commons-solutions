# Review round 2: what was done about each point

The three reports are `round2_D.md` (B0, B1a, B1b, B2, B4, outcome table), `round2_E.md` (B5-B9, B.R, map, consistency) and `round2_F.md` (B3).
They refer to the third draft of `section11/carryover.md` (2026-12-29 03:09 UTC). Totals: 0 FATAL, 0 GAP, 7 MINOR, 18 COSMETIC (one MINOR
point, the orientation at the poles, was found by two reviewers). No verdict was refuted. Every point was compared with `proof.md` and
re-derived before anything was changed. All points are correct, and all were applied in the fourth draft.

## Reviewer D

| Finding | What was done |
|---|---|
| D1 MINOR: at one of the two poles of each sigma_i an orientation preserving chart maps onto the fourth quarter plane, not the first | Lemma B.1 allows both quarter planes and says "orientation preserving"; Lemma B.3(b) and the proof adapted. No argument depends on the quarter plane. |
| D2 COSMETIC: the bound of z_bar is not "false" but has no meaning if z_bar is multivalued | "fails as stated" in carryover.md, README.md, short_version.md, status.json |
| D3 COSMETIC: (F5) in [A 13.4] is in the map but not in the text | added after the outcome table and in "Used in" of B2, with the direct argument |
| D4 COSMETIC: the edges that form sigma are not glued | corrected (remark after (B0.4)) |
| D5 COSMETIC: Lemma B.7 at Gamma needs that w is smooth with dw != 0 | half a sentence added |
| D6 COSMETIC: wrong reason for the oblique conormal direction | corrected (f need not be constant on sigma) |
| D7 COSMETIC: d m = abs(d z_hat) on Gamma, where z_hat is not defined | written with Im h |

The reviewer's end-to-end test of (11.4) on a surface that is not a disc was repeated and adopted: `section11/checks/check_mass_formula_annulus.py`.

## Reviewer E

| Finding | What was done |
|---|---|
| 1 MINOR: B8 says that Lemma 6.3 and Proposition 11.4 use no bound of rho_bar; both use N <= 3M, i.e. (N1), which rests on rho_bar <= 4R | both sentences corrected; "Used in" of B1a and the map extended |
| 2 MINOR: the table of B8 is incomplete | a table with the conditions on every parameter was added |
| 3 MINOR: Montel's theorem and the gluing of W^{1,2} functions are missing in B.R | added |
| 4 MINOR: README, three of the "seven worst seeds" are in no saved run | the random test was run for the seeds 140-419 as well and its outputs are saved; eight more cases were refined; README corrected |
| 5 MINOR: README does not say that the discrete solutions are negative near the core | correct and more serious than I had noticed: for the largest amplitudes the negative part does not become small on the finest grid. The worst case on the finer grid is -31 percent of the maximum (seed 118, amplitude 10^1.5, as the reviewer says). The script now prints the smallest value for every set, README lists it, and README says what the test supports (statements about r >= R in the resolved cases) and what it does not. Five more cases were refined at amplitude 10^0.5; there the negative part goes down. A new set with amplitudes up to 1 (seeds 0-139): 68 of the 70 cases of type q + df^2 are resolved, no violation in any case, smallest value above -0.3 percent of the maximum. |
| COSMETIC 1 (B0.2 at the poles), 4 ((F5)), 7 (wording for the insertion into proof.md), 8 (inferred, not computed) | corrected in carryover.md |
| COSMETIC 2, 3, 5, 6 | corrected in README.md |

## Reviewer F

| Finding | What was done |
|---|---|
| F1 MINOR: orientation at the poles | see D1 |
| F2 COSMETIC: kappa R^2 <= 1 missing in one sentence of B3 | added |
| F3 COSMETIC: proof of B.6' (b), the kappa term has the factor d^2 | corrected |
| F4 COSMETIC: docstring of check_wormhole.py, "a larger amplitude T does not help" | corrected; the same remark in plan.md, obstruction note 8, too |
| F5 COSMETIC: two numbers under "Checks" are in no output in checks/ | the reviewer's own program was adopted as `section11/checks/check_b6_direct.py`; all numbers quoted in carryover.md now come from outputs in `section11/checks/` |

## Not found by the reviewers, found while the review was running

* [A 9.2(a)] also repeats Part I, on a disc with cone points; new item 4 in B9.
* B.R did not say which sources had been opened. Now it does; seven more statements were compared with a source.
