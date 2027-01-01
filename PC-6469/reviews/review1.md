> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 1 ([labels removed]): referee report on solution.md, Sections 1-5 and 7

Written 2026-12-31T13:30:25Z (last edit 2026-12-31T13:33:07Z) by a fresh-context referee (subagent, no part in the work).

**Reviewed.** `solution/solution.md` (241 lines, md5 28b25fe1…, file time 12:36) and the six scripts it refers to
(`gg_entropy.py`, `check_kerr_ads_ring_potential.py`, `check_thin_ring.py`, `check_thin_bounds.py`, `scan_thin_saturn.py`,
`digitize_1412.py`). `er_ring.py`, `first_ring.py`, `ringgeom.py`, `ringpath.py`, `ringsolve.py`, `test_ringgeom.py` appeared during the
review, belong to the unwritten Section 6 and were **not** reviewed. I did not read log.md, plan.md, status.json or scratch.
All mathematics was redone with my own scripts (`<tmp>/ref1/my/`, not permanent; copy them if you want to keep them). "l. n" = line n of solution.md.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Lemma 1 (a), (b), (c) | **Holds after a stated fix**: correct for non-fold members with T_I>0, given (G1)-(G4). Fix the reason given for (G1) (I8). The *turning-point paragraph* that follows it is **not established** as a proof (I2). |
| Lemma 2 | **Holds.** |
| Prop. 3 | **Holds after a stated fix**: two facts used silently must be stated (I11); I verified both. |
| Prop. 4 | **Holds** as an inequality between leading-order formulas. As a statement about black rings it **holds after a stated fix**: restrict to ε ≲ 0.1 (I1). |
| Prop. 5 | **Holds after a stated fix**: correct at leading order for circular rings in a rotation plane. The last clause ("no local maximum") fails to follow at folds, which exist inside the thin regime (I2); the scope must be stated or extended (I4). |
| Prop. 6 | **Holds after a stated fix** (one line, I12). |
| Remark at the end of 5.2 | **False as stated** in the rank-4 region (I5). |

No fatal error found. In the regime where the thin-ring expansion is really controlled the conclusions of Secs. 4 and 5 stand.

## 1. Issues, in order of severity

### I1 - must fix - the range ε ≤ 1/3 (rings) and ε ≤ 0.3 (Saturns) is not controlled
*Where:* Prop. 4 and its table (l. 152-174), 4.3 (l. 176-194), table of 5.2 (l. 224-230).

*What is wrong.* Section 4.3 discusses the margin only for ε ≤ 0.1, but Prop. 4, both tables and l. 174 ("no ring Grey Galaxy wins where the
expansion is controlled") go to ε = 1/3 and 0.3 without saying where control ends. For Saturns there is no error discussion at all.

*(a) Factor needed to reverse the conclusion:*

| ε | 0.1 | 0.2 | 0.3 | 1/3 |
|---|---|---|---|---|
| ring: S*_K/S_ring | 3.9 | 2.17 | 1.44 | 1.30 |
| Saturn: 1+(worst gain) | 3.75 | 1.88 | 1.25 | 1.125 |

*(b) Actual size of the corrections, from published data* (my digitisation; calibration on exact Kerr curves):
* M=10 (1412.5680, Fig. 9), A_num/A_leading at the same (M,J):
  1.235, 1.241, 1.273, 1.305, 1.335 at ε = 0.124, 0.146, 0.170, 0.189, 0.205 (R = 1.91 … 1.66). Linear extrapolation to ε=1/3 gives 1.54-1.63 > 1.30.
* κ=5 (1412.5680, Fig. 8), Φ_num/Φ_leading at the same (κ,Ω): 0.891, 0.857, 0.820, 0.745 at ε = 0.095, 0.144, 0.192, 0.299 (R = 0.91 … 0.24).
* Exact flat ring at the same (M,J): ε = ν/(1+ν)³ and A/A_leading = (1+ν)√(1−ν²): 1.140 at ε=0.1, 1.198 at 0.124, 1.299 at the cusp.
  So "coefficient 1" in l. 193 is the coefficient in ν. In ε one has ν = ε+3ε²+…, with radius of convergence 4/27.

*(c) Existence.* With ε read off from (M,J), as a microcanonical comparison does, ε = 1/(8j²) ≤ 4/27 = 0.148 in flat space: beyond that there is no ring.
For R→∞, 1412.5680 (pp. 2-3) finds thin rings only for κ>2, i.e. leading-order r₀ = 1/(2√3 κ) < 0.144, and says (Sec. 4) "we have not found any evidence that long rings
which are both thin and large exist". The maxima quoted for ε = 0.2 and 1/3 are the R→∞ limit, (4/√3)r₀ = 0.462 and 0.770 (they sit at the grid edge R=10³), i.e. κ = 1.44 and
0.87, where the actual rings are membrane-like. If they tend to the same membrane as the small Kerr-AdS₅ hole, as the paper says, then S/S*_K → 4κ/(4+κ²) = 0.95 and 0.73 (H1 below).
So at ε=0.2, R→∞ the leading-order number is off by a factor of about 2, almost the 2.17 needed to reverse it.

*(d) Saturns.* ε does not measure the back-reaction on the central hole. The worst cases for ε ≥ 0.1 sit at the edge of the box, a→−1, x→∞. There I get in closed form
(R→∞, λ = 2m/(x(1+a)²) fixed): |K|² = (1−2λ)/3, gain = [9s/8+3/(8s)]/(2√3 r₀) − 1 with s=√(1−2λ), minimum at λ=1/3:

    min gain = 3/(8 r₀) − 1 = 2.75, 0.875, 0.25 at r₀ = 0.1, 0.2, 0.3   (your table; it changes sign at r₀ = 0.375).

At that corner M_r/E_c is 10¹³-10²⁷ (r₊ = 0.01…30, 1−|a| = 10⁻³, 10⁻⁵), so the ring is not a test body for the hole, and nothing bounds the hole's response.

*Fix.* (i) State the physical claim for ε ≤ 0.1, where the margin 3.9/3.75 stands against measured corrections of 11-24 %. Keep larger ε only as "property of the
formulas". (ii) For long rings add the ε-independent bound: Φ>0 and Ω>1 give δ = TS+(Ω−1)J+Φ > TS, hence with (3.1), if J ≥ Ĵ(δ),

    S/S*_K < (2/κ) √(1+π/(2δ)),   which tends to 2/κ < 1 for all long thin rings (κ>2).

Its input is numerical (1412.5680 shows Φ at κ=5 and says "qualitatively the same" at other T). (iii) For Saturns add an estimate of the hole's response, or cut the corner |a|→1 out of the claim.

### I2 - must fix - the turning-point paragraph is an argument, not a proof, and more rests on it than the text says
*Where:* l. 99-102 (under the heading "Transfer lemma [P]"), used in l. 108-109 and in the last clause of Prop. 5 (l. 211).

*Why it matters.* For rings with Ω>1 everywhere, transfer of ε(1,1) to the gas raises S until the family ends at its fold J_min(M). So the maximum of "ring + gas" at fixed q
can only sit at the fold (or at a limit point of the family), exactly where (c) is not available. "A component with |Ω_i|>1 is never a local maximum" (l. 102) is then carried by this paragraph alone.

*Folds also exist in the thin Saturn family.* At a fixed hole, M_r/J_r (independent of r₀) has a maximum along the equilibrium curve in every case I tried, also with your own `saturns()`:
x/r₊² = 4.182 (static hole, flat limit, exact), 4.03 (r₊=0.1, a=b=0), 6.08 (r₊=1, a=b=0), 2.96 (r₊=0.3, a=b=0.09, i.e. Ω_c=(1,1)), 3.16 (r₊=1, a=0.5, b=0.3), 4.87 (r₊=2, a=0.9, b=0).
There no ring with charges (M_r−ε, J_r−ε) exists at fixed hole, so Prop. 5's last clause does not follow from Lemma 1(c).

*What the paragraph assumes without proof.* (1) Gao-Wald treat stationary electrovac holes with ADM charges; only the abstract page is in `sources/`. (2) The area theorem needs cosmic censorship, while
rings have further instabilities (Gregory-Laflamme along the ring: 0806.1954, below (2.18); 1503.00721, abstract, gives numerical evidence that the whole flat family is unstable). (3) (G4) defines "local maximum" without saying over which states;
the argument needs non-stationary ones.

*Fix.* (i) Relabel it "physical argument" and list the assumptions. The natural reference is Green-Hollands-Ishibashi-Wald, arXiv:1512.02644 (ref. [13] of 2305.08922): open it before citing.
(ii) Thin rings do not need it. Say so in 4.1: d ln(M/J₁)/dx = −(1+7x+9x²)/[x(1+x)(1+3x)(2+3x)] < 0 with x=R², and ∂(M,J₁,J₂)/∂(R,µ,χ) = −12π³µ³R³√(1+R²)(1+7R²+9R⁴)/√(1+3R²) ≠ 0,
so the family has no fold and (c) applies directly. (iii) Thin Saturns: at a fold use exchange with the *hole* along r₀ → (1−ε)r₀, which stays in the family. For |Ω_{c,i}| ≤ 1 and T_r ≥ T_c

    ΔS/ε = (M_r−Ω_{c,1}J_r)/T_c − (M_r−Ω_rJ_r)/T_r > 0,  because M_r−Ω_{c,1}J_r > M_r−Ω_rJ_r = 2F_r > 0.

(χ=0; for χ>0 the J_{2r} terms are O(r₀²).) This covers every ring hotter than the hole, in particular r₀→0 (checked: positive for all 52541 scan Saturns with |Ω_{c,i}| ≤ 1 and T_r ≥ T_c). If some |Ω_{c,i}|>1, apply (c) to the hole: the Kerr family has no folds (I11). (iv) For fat rings say explicitly that (A) at the fold is a physical argument and that the safe statement is (B).

### I3 - must fix - Ω>1 has no error control
*Where:* 4.1 (l. 149), 4.3, Prop. 5. Section 4.3 controls δ and S but not Ω₁, although Ω₁−1 ≈ 1/(3R²) → 0, so a relative O(ε) correction to Ω could naively flip the sign at large R.

*Fix (short, and it closes the point).* For |Ω| ≤ 1 the force imbalance is of order one, not small:

    no hole:    d ln[(−det h)|K|²]/d ln x = 1 + x/(1+x) + (1−Ω²)x/|K|² ≥ 1;       hole:  (x−x₊) d ln[(−det h)|K|²]/dx ≥ 1   (q′>0, |K|² non-decreasing).

O(ε) corrections cannot balance it. Equivalently (Ω²−1)R² = (1+2R²)/(2+3R²) lies in [1/2, 2/3], and by the argument of 4.3 it changes only by a relative O(ε), uniformly in R.

### I4 - must fix - scope: "no thin ring", "no thin Saturn" is shown only for circles in a rotation plane
*Where:* 4.1, Prop. 5, Prop. 6. Not covered by the text: helical or tilted rings, rings off the plane θ=π/2, several rings.

*Fix.* The argument for *arbitrary* closed strings in AdS₅ with |Ω_i| ≤ 1 (z→λz raises the integrand pointwise) is already in `check_thin_ring.py`, l. 25-32. I rederived it and it is correct; put it in the text. For a hole I tested
d ln[(−det h)|K|²]/d ln r > 0 at |Ω_i| ≤ 1 for 7·10⁵ orbits of c₁∂_φ₁+c₂∂_φ₂ at arbitrary (r,θ) around random Kerr-AdS₅ holes; the 3113 numerically delicate points were redone with 50 digits, no violation. So Prop. 5 extends [N].
For entropies I solved the equilibrium equations for 45721 helical strings φ_i=n_iσ in AdS₅ (n_i ≤ 5): all have max|Ω_i|>1, and max S/S*_K = 0.135, 0.257, 0.462, 0.693 at ε = 0.03, 0.1, 0.2, 0.3 (ε = r₀/min(1, curvature radius, distance between strands)), the same as for planar rings.

*Caution about arXiv:1012.5081.* Do not rely on its helical rings here. It sets Ω_i=n_iΩ and varies one scalar. In AdS₅ the two radial equations are then incompatible for n₁≠n₂ (their difference forces |K|²=Ω²Σn_i²R_i², and what remains is
1/(1+ΣR_i²)+1/|K|²=0). Its charges for n₁≠n₂ also fail the first law (residual up to 0.21), and its own constraint n ≥ 2N−1 leaves one plane in D=5. Equilibria need Ω₁/n₁ ≠ Ω₂/n₂ and are then time-periodic rather than stationary.

### I5 - must fix - the closing remark of 5.2 is false in the rank-4 region
*Where:* l. 232-233, "The sup over thin Saturns is S*_K itself".
A thin ring in the plane 1 replaces only the J₁ gas: J_{2r} = O(r₀²) → 0 in the stated limit.
*Counterexample:* q=(E,J₁,J₂)=(11,5,5), δ=1, rank 4, S*_K=2.941. Every Kerr-AdS₅ hole with |J₂|=5 has δ ≥ 1.89 (the minimum is the extremal hole with J₁=0, since |Ω₁|>1 along the extremal family), so in the stated limit **no** single-ring thin Saturn has these charges.
Second example: q=(37.5,30,5): the best "hole + J₁-carrier" reaches 0.867 S*_K.
*Fix.* Restrict to the rank-0 and rank-2 regions, or use two rings in orthogonal planes. Nothing else depends on it.

### I6 - must fix - numbers in Sec. 3 are not those of the code
*Where:* l. 122-123: "649 holes with Ω₁>1", "4·10⁵ holes for each of 60 charges". `gg_entropy.py` as it stands prints **250** holes and uses **300000** holes and **150** charges (max S_found/S* = 0.998924, 0 violations).
*Fix.* Quote the script's output.

### I7 - must fix - citations and attribution
* l. 38: the one-ω scaling is eq. **(3.11)** of 2305.08922, not (3.12)-(3.15) (those are the argument TΔS=ΔE−ωΔJ). It is derived there for AdS₄; for rank 2 in AdS₅ cite 2412.06904 (Secs. 1.1, 1.3, footnote 40) or derive it.
* l. 33: (4.1)-(4.2) of 2412.06904 are for one *scalar* primary. The gas of pure gravity is gravitons. E ≥ |J₁|+|J₂| still holds (E−|J₁|−|J₂| ≥ 2 for the stress-tensor multiplet), but say so.
* l. 49: "more area than Kerr-AdS₅ near maximal J" is not (2.24), which is only the ring area. The comparison is in Sec. 3.1, below (3.10), for d ≥ 6; for d=5 the statement is J_max(M)<M, (3.8), and Fig. 1.
* **Missing credit.** That these rings should be superradiantly unstable because Ω>1 is already said in 0806.1954 (below (2.18)) and 1412.5680 (Sec. 1). Say what Lemma 1 adds: the entropy statement and the gas cone.
* l. 55, (iii): the paper plots Φ for κ=5 only and calls other temperatures "qualitatively the same". Quote it that way.

### I8 - must fix (small) - the justification of (G1) contradicts (G2)
*Where:* l. 75-76, "add quanta with J=0 for the rest". An O(1/G) energy in J=0 quanta sits at r~1 and back-reacts at order one, against (G2). *Fix:* use pairs (m,−m) with large |m|, which sit at large radius.
Also say that (G2) excludes condensates at finite radius (black resonators, hairy holes and rings), so the lemma does not compare with those. No result changes, since the optimal g lies on ∂C.

### I9 - must fix (small) - sign in 4.3
*Where:* l. 181-183. With ℓ_z = L·z as defined, ℓ_z<0 (−0.986, −0.592, −0.577 at R² = 10⁻⁴, 1, 10⁴), and the printed formula gives δ/(2πDµ) = 2.479, 2.257, 2.500 instead of 1.493, 1.419, 1.500. *Fix:* ℓ_z = −L·z. The code is right, and so is the range [1.55, 1.67].

### Minor
* **I10, extremal components.** Lemma 1 needs T_I>0. χ=1 rings, T_c=0 holes and Saturns with common T=0 are left out. The √ε argument of Prop. 3 covers them, and the proof of Prop. 5 works at T_c=0 (q(x₊)=0, q increasing). Say so.
* **I11, Prop. 3.** The proof uses that (S,J₁,J₂) are global coordinates on the family (I checked: d ln S/d ln r at fixed J_i/S is positive) and that C_J>0 as T→0, needed for the +√ε (min S∂_ST|_J = 7·10⁻³ > 0 over 2·10⁴ extremal holes). State both.
* **I12, Prop. 6.** Continuity of S*_K is asserted, not shown. One line avoids it: pick g with S_K(q_c−g) > S_c and use the hole q_c+q_r−g. Also say that "small r₀" depends on hole and ring radius (not uniform), and give the proposition a label ([M; inequality P]).
* **I13, scan of 5.2.** Say that the worst cases are limits at the box edge (give 3/(8r₀)−1), that "distance to the hole" is the coordinate expression (√x−r₊)/√(1+x), and that the evolution search has χ=0. The code silently drops equilibria with δ ≤ 0 or lost precision and maps NaN to 10⁹.
  I found two dropped near-corotating equilibria (r₊=0.0014, a=0.99991 and r₊=0.0015, a=0.99677) with 60 digits; both satisfy the inequality by a wide margin. Seeds depend on the number of processes, so state the call that made the table.
* **I14, definitions.** S_X(q) is multivalued for Saturns (define it as a sup). "Interior point of the family" is undefined (exclude folds and T=0). "a_S²" (l. 137) reads as a square. The multi-component first law in AdS is asserted; hep-th/0702111 is a vacuum Komar argument, so point to a covariant-phase-space derivation.
  State the order of limits: R and the hole fixed, G→0 first, gas at r ~ G^(−1/4) or G^(−1/6). In Prop. 5, spin-orbit coupling of the S² spin to the hole's frame dragging is O(ε): one sentence.
* **I15, "uniform in R".** The argument of 4.3 is good (I checked L², L·M′, and that the string's proper acceleration tends to 2), but it is a heuristic. My comparison supports it for R ≤ 1.9: at equal ε the correction is 0.85-1.2 times that of the exact flat ring, with no growth like εR². Call it "expected", not shown.

## 2. Heads-up for Section 6 (not an error in Secs. 1-5)
**H1.** The bound 0.61 at M=10 (l. 69) is not representative of other masses. At the fold the ratio is 1/(2√2)=0.354 for M→0 and 0.608 at M=10. For κ<2 and Ω→1 the small Kerr-AdS₅ hole (b=0, a→1, r→κ/2) has S/S*_K → 4κ/(4+κ²)
(checked numerically: 0.7647 at κ=0.93, 0.9600 at κ=1.5, 0.9987 at κ=1.9). 1412.5680 says membrane-like rings tend to the same solution, so their ratio should tend to the same value. The margin closes as κ→2⁻, and from the other side the bound of I1 gives 2/κ → 1.
Both limits stay below 1, which supports your conclusion, but S_ring<S*_K cannot be settled near (κ,Ω)=(2,1) by numerics with a fixed margin. It needs this limit analytically.

## 3. What I checked and found correct

| Item | How |
|---|---|
| 1.1, 1.2: charges, first law, Ω₁−1, (1.1), (1.2) | own computer algebra; first law identically 0; E−J₁−J₂ = πm(3+a+b−ab)/(4Ξ_aΞ_b(1+a)(1+b)) |
| **Factor 1/4 in (2.35) of 2412.06904: the typo is real** | with J=πa²/(4(1−a)³), dE/dJ = 3(1+a)²/(2a(a+2)) = their (2.41); with the printed J it is 4 times smaller and violates E>2J at large a; the appendix of 2305.08922 agrees with the 1/4 |
| Equation numbers of 2412.06904 and 0806.1954 used in Secs. 1-4 | read in the local copies; correct except as in I7. The uniqueness statement (l. 121) is proved in Sec. 3 of 2412.06904 |
| Lemma 1 (a)-(c), Lemma 2 | redone by hand |
| Prop. 3, (3.1), monotonicity and convexity of 𝒮 | by hand; S*_K solver tested against constrained optimisation at 46 charges in all three phases (never exceeded, 6·10⁻¹⁰) |
| (1.3), (4.1), charges with χ, "P does not depend on χ" | derived from the action and by integrating T^ab; Kerr string G_loc = µ/2 |
| Prop. 4 (i)-(iii), constants 2.29, 6.31, 1.22, 0.77, 0.94, table | by hand and numerically |
| 5.1: −det h, \|K\|², q, frame dragging | own metric code in the frame non-rotating at infinity, exact; extremising (−det h)\|K\|² equals K^r_ab T^ab=0 (residual ≤ 10⁻²⁴). Counter-rotation, Ω_c>1 and either sign of b are covered |
| 5.2: scan | reproduced (87334 equilibria, none failed); 120 equilibria recomputed with 60 digits; repeated with proper distance instead of coordinate distance (84030 equilibria per ε, minima 6.43, 2.76, 0.88, 0.25); with χ and sign of J₂ (nothing lower); r₊ from 10⁻⁶ to 10⁵ (nothing lower) |
| 1.5: statements (i), (ii), (iv), digitised table | re-digitised independently; max 0.6078 at the points, 0.6093 on the interpolated curves |
| Sec. 7: one-line descriptions of 2611.20701, 2307.03011, 2512.07825, 2606.30794, 2606.30797, and of 2412.06904 on rings | abstracts and keyword search only; consistent |

## 4. Labels and claims
[C] and [N] are used honestly. [P] is right for Lemmas 1, 2 and Prop. 3, wrong for the turning-point paragraph (I2). [M] is right at small ε and too generous at ε ≥ 0.15 (I1). Sections 1-5 do **not** decide fat or membrane-like rings:
M=10 is one mass (H1), and doubly spinning fat rings have no published construction. l. 174 and l. 211 should not be quoted without "thin, ε ≲ 0.1".

## 5. Not checked
The search counts and completeness of Sec. 7 (no network). The full texts of the papers in the last row of the table in Sec. 3. The response of the hole to the ring at second order. The solver scripts for Section 6. Whether 1512.02644 covers non-spherical horizons.

*Process note.* Four of my runs exceeded the requested minute: one stopped by its timeout at 120 s, one that ran for more than 170 s in the background, one stopped at 100 s, one of 77 s. [Sentence removed: it describes a process listing of the run's tool environment.]
