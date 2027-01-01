## N. Numerical evidence: λ≠0, locally AdS5 ends, only U(1)² symmetry

*This part is numerical. Nothing in it is proved, no theorem in the other parts uses it, and none is changed by it.* The numbers below are the output of `code/numN_*.py` (commands at the end of N.2).

### N.1 The question and the result

For locally AdS5 ends Theorem A settles λ=0. For λ≠0, Theorem E excludes solutions with SO(3)×U(1) symmetry. With only U(1)² symmetry, part 2 of Theorem F (under (R1), (R2) and with a conformal metric of class C³) excludes near-horizon geometries all of whose modes of integer order are gauge modes; Corollary F1 (III) and part 2 of Theorem G give examples. The near-horizon geometries with zero dipole charge (part B) are not of this kind: in all examples there is one mode of order exactly n=1 that is not a gauge mode, and for reflection symmetric horizons it is even (F.5). So a smooth solution may leave such a horizon. If no other exponent is an integer, the Taylor series of the solution at the horizon is fixed, up to gauge transformations (among them the tilt t→t+cφ², which is also of order 1), by the near-horizon geometry and by the sign of the amplitude of this mode (its size can be absorbed in r→cr, t→t/c), and by Proposition F2 there is at most one smooth solution for each sign. Where does it end? We computed it for reflection symmetric horizons of zero dipole charge:

| near-horizon geometry | \|λ\| | the smooth solution |
|---|---|---|
| S² large compared with the AdS radius | 1.75 (two horizons), 1.2 (one) | reaches a locally AdS5 end; S¹ spacelike everywhere, no closed timelike curves (N.4) |
| S² large | 1 (one) | reaches a locally AdS5 end; closed timelike curves near this end (N.5) |
| S² of small or medium size (163 horizons; sizes for every λ in N.6) | 0, 0.05, 0.1, 0.3, 0.5, 0.9, 1 | no solution found that is regular up to an AdS5 end: the summation breaks down before (N.6) |

So for some λ≠0 the numerics contradict the conjecture for locally AdS5 ends. In minimal gauged supergravity (|λ|=1) they do not: there we found no solution that reaches an AdS5 end without closed timelike curves.

### N.2 Method

*Equations.* Let ∂₁ vanish at the poles x=±1, y=(t,φ¹,φ²), and

    g = e^{2ν}(dr²/r²+dx²/Q(x)) + G_ab dy^a dy^b ,     A = A_a dy^a ,                                   (N1)

where Q is the function Q of the near-horizon geometry (B1)–(B4). In this conformal gauge the field equations are ten second-order equations for G_ab, A_a, ν with the principal part (r∂_r)²+Q∂_x² (the flat Laplacian in ln r and χ=∫dx/√Q), and two constraints; they are written out in the head of `numN_flow.py`. With G_tt=r²a, G_{tφ}=r(…), A_t=r(…) all functions are power series in r with coefficients that are smooth on the S². Order 0 is the near-horizon geometry, order 1 the mode n=1, and each further order is a linear equation.
The coefficients are polynomials of degree <N_p in a variable ξ, x=X(ξ), with X a fixed odd polynomial, X'>0 on [−1,1], that makes the waves of N.3 equally long; the equations are evaluated at N Gauss–Legendre nodes and projected on the degrees <N_p (420-bit arithmetic, orders up to M). The constraints are not imposed, only checked. r is normalised such that the mean (over ξ) of ∂_r ln det(G_{φφ}) is 1 at r=0.

*The horizon is smooth.* Write G_{tφ^i}=rT_i, G_{φ^iφ^j}=γ_ij, lower indices 0, 1 for the orders in r, and let k be the rotation vector of the near-horizon geometry (T_{0i}=γ_{0ij}k^j). In the coordinates v=t−p(r), ψ^i=φ^i−q^i(r), with p'=p₂/r²+p₁/r, q^i'=−k^ip₂/r and constants p₁, p₂, the components of g are power series in r with smooth coefficients, and g_vr≠0 at r=0, if and only if p₂²=−e^{2ν₀}/(a₀−k^ik^jγ_{0ij}) and

    [ 2ν₁e^{2ν₀}+p₂²(a₁−2k^iT_{1i}+k^ik^jγ_{1ij}) ] / (a₀−k^ik^jγ_{0ij})   does not depend on x                 (N2)

(coefficients of 1/r² and 1/r in g_rr); higher orders give no condition. For A only the coefficient of 1/r in A_r has to be constant. In all solutions of N.4 and N.5 these functions are constant to 10⁻¹⁵ (`numN_eval.py horizon`, which prints (N2) with the opposite sign), although the single terms of (N2) vary by several per cent. So r=0 is a degenerate Killing horizon at which the fields are smooth in x and analytic in r as long as the series converge.

*Summation.* The coefficients of z=e^{−ν}, z²G_ab and A_a with respect to the Legendre polynomials in ξ are power series in r that converge for |r|≲2 (the nearest singular points are at negative r). They are expanded again in w, r=4Rw/(1−w)², which maps the unit disc to the plane cut along r<−R, and summed as polynomials in w; R between 1 and 1.9. (This summation is due to the referee of this part, who programmed it independently; we adopted it.) The scan of N.6 uses instead the median of eight Padé approximants in r. For the solutions of N.4 and N.5 both summations give the same values up to 0.8 min r_∞; closer to the boundary isolated poles of the approximants spoil the derivatives. The conformal boundary is the curve r=r_∞(x) on which z=0. There the metric is asymptotically locally AdS5 if z²G is non-degenerate and |dz|²=|Λ|/4 with respect to z²g.

*Causality.* Let f=G₂₂−G₁₂²/G₁₁ be the norm of the part of ∂₂ orthogonal to ∂₁, −D² the determinant of the (t,φ²) block orthogonal to ∂₁, and s=rf/D. s is conformally invariant, and s=(F/Γ)^{1/2} at r=0. Since g^{tt}=−f/D², t is a time function where s>0 and D>0, and then there are no closed causal curves; if s<0 somewhere, the tori of (φ¹,φ²) contain closed timelike curves. One could also close the circle along ∂₂+c∂_t: this does not change the near-horizon geometry, but the norm away from it. For solutions with the reflection (x,φ²)→(−x,−φ²) this does not help if the (t,t) entry of the block is negative, as it is in N.4 and N.5: then the
values of c for which the norm is positive form an interval at every point, the intersection of these intervals is symmetric under c→−c, and so it contains c=0 if it is not empty.

*Tests.* (i) The sums are inserted into the full five-dimensional Einstein and Maxwell equations with an independent routine (`residual` in `thmF_modes.py`), at 11 latitudes, for fixed r up to 0.98 min r_∞ and for fixed r/r_∞(x) up to 0.995; "residual" below is the largest component in an orthonormal frame, divided by |Λ|. (ii) Different N, N_p, M and numbers of summed degrees. (iii) 4|dz|²/|Λ|=1 at z=0. (iv) The surface gravity of ∂₁ must be constant along the axes (no conical singularity). The signs of z, D², the (t,t) entry, G₁₁, det(φ¹,φ²) and s are checked at 1540 latitudes times 189 values of r/r_∞(x) between 0.002 and 0.9995, and on the boundary curve itself at 600 latitudes. (v) For the extremal Reissner–Nordström–AdS5 brane the coordinate r of (N1) is known in closed form, r=24(1−η)/(1+η), η²=3u/(1+2u), u=(ρ_h/ρ)²; so r_∞=24. The curves r_∞(x) found below oscillate about 24.5.

*Commands* (from `code/`; NPROC is the number of processes, the times are for 9 processes): `numN_flow.py NAME N Np M FILE` computes the series, with the names and resolutions `L175a 400 344 80`, `L175b 480 412 76`, `L12 520 446 80` (cases (a), (b), (c) of N.4) and `L1 400 344 80` (N.5), 4 to 8 minutes each; `numN_eval.py report FILE::DEG:R` and `numN_eval.py outside FILE::DEG:R` print the numbers of N.4 and N.5, DEG=224, 336, 288, 192 (summed degrees), R=1.9, 1.6, 1.5, 1, together 2 to 3 minutes for each solution (without `:R`: Padé approximants); `boundary`, `leading`, `horizon`, `profile` and `scan` are further modes of the same program. `numN_large.py` (seconds) gives the horizons of N.3, `numN_scan.py` (40 minutes with 13 processes) the scan of N.6. The near-horizon data (start values for Newton's method) are in `numN_start.json`.

### N.3 Horizons with a large S²

If the S² is large, the near-horizon geometry is locally close to AdS2×ℝ³ (|Λ|Γ=1/3), the throat of the extremal Reissner–Nordström–AdS5 brane. Expanding (B1)–(B4) about it we found that the S² cannot be slowly varying everywhere: a weak static modulation with many waves is needed, Γ=1+u (in units Γ=1), −(Qu')'=(2/3)u, i.e. −∇²u=2|Λ|u. This static mode is known: for AdS2×S³ the scaling dimension of a harmonic of degree ℓ vanishes at ℓ(ℓ+2)=8(1+r₊²/L²), so −∇²u=(8/L²)u=2|Λ|u for a large S³, and near-horizon geometries AdS2×(deformed S³) that branch off at such modes were found numerically by Horowitz, Kolanowski and Santos (arXiv:2211.01385, their formula for y₊^c and section 5).
With n waves on the meridian the averages over the waves obey at leading order, with Q=q₀Q̂, F=βF̃, β=1−3/(4λ²), q₀→0,

    Q̂''=8y+3Q̂/F̃+8aQ̂^{−1/2},    (Q̂(ln F̃)')'=4y+2Q̂/F̃+4aQ̂^{−1/2},    Q̂(0)=1, Q̂(±1)=0, F̃ regular at ±1,       (N3)

with constants y and a>0 (a measures the mean square of u), and q₀=2/(3μ_n), where μ_n is the eigenvalue of −(Q̂φ')'=μφ with n waves. This derivation is formal; (N3) is used only for starting values and for orientation. F>0 needs |λ|>√3/2. For every V₀=ln F̃(0) in [−9,−1] that we tried (N3) has a solution; F̃(1)<1/2, and F̃(1)→1/2, F̃(x)→x²/2 (x≠0) for V₀→−∞ (`numN_large.py avg`). From these starting values Newton's method converges to solutions of the full equations (B1)–(B4) (`numN_large.py LAM V0 n`, with n waves and both phases of the modulation) for V₀=−7, n=16 and λ=0.95, 1, 1.05, 1.2, 1.5, 1.75, 3, and also for (λ; V₀, n)=(1.2; −5, 12), (1.5; −7, 10), (1.75; −7, 24), (3; −5, 10), with meridians of length 44 to 107 in units of |Λ|^{−1/2}; for λ=0.9, V₀=−7, n=16 it converges for one of the two phases only. So zero-dipole horizons with a large S² seem to exist for every |λ|>√3/2, although we have no example below 0.9.

*The S¹ far from the horizon.* At leading order the solution outside such a horizon is the brane with slowly varying parameters. This gives

    s(r_∞)/s(0) = 12√3 · [1−x²/(8λ²F)] = 12√3 · [1−x²/(2(4λ²−3)F̃)] .                                 (N4)

(The second term comes from the rotation relative to the horizon. We read off its coefficient 1/8 from the numerical mode of order 1; the referee derived it from the linearised field equations about the brane, `review_N_1.md`, issue 15.) For V₀→−∞ the bracket tends to 1−1/(4λ²−3) for x≠0: positive for |λ|>1, zero for |λ|=1, negative for |λ|<1. For |λ|=1 it is negative at the poles for every V₀, because F̃(1)<1/2, and the modulation, whose amplitude decreases only like n^{−1/2}, makes s oscillate about it. So one expects a spacelike S¹ only for |λ|>1. The solutions below agree with (N4): averaged over windows of one wave, both sides of (N4) divided by 12√3 differ by less than 0.025 (`numN_eval.py leading`).

### N.4 |λ|>1: a locally AdS5 end without closed timelike curves

| | (a) λ=1.75 | (b) λ=1.75 | (c) λ=1.2 |
|---|---|---|---|
| \|Λ\|Γ(0); Φ(±1) for Γ(0)=1 | 0.32973256; 0.70835755 | 0.34148160; 0.69603905 | 0.32974735; 0.70835164 |
| waves; phase at the poles; meridian·\|Λ\|^{1/2} | 16; −; 71.12 | 16; +; 71.20 | 16; −; 71.25 |
| N, N_p, M; degrees summed; R | 400, 344, 80; <224; 1.9 | 480, 412, 76; <336; 1.6 | 520, 446, 80; <288; 1.5 |
| r_∞(x) between | 21.337 and 28.163 | 21.320 and 28.085 | 21.289 and 28.355 |
| 4\|dz\|²/\|Λ\| at z=0 | 0.9999 to 1.0001 | 0.9999 to 1.0006 | 0.9983 to 1.0002 |
| residual, r≤0.98 min r_∞ ; 0.5≤r/r_∞(x)≤0.995 | 1·10⁻⁵ ; 5·10⁻⁵ | 4·10⁻⁶ ; 1·10⁻⁵ | 1·10⁻⁵ ; 1·10⁻⁴ |
| surface gravity on the axis, rel. change, r≤0.98 min r_∞ | 5·10⁻⁶ | 3·10⁻⁵ | 1·10⁻⁵ |
| min_x s at r/min r_∞ = 0.05, 0.1, 0.2, 0.4 | 0.0435, 0.0623, 0.1032, 0.1919 | 0.0427, 0.0613, 0.1017, 0.1891 | 0.0344, 0.0490, 0.0806, 0.1492 |
| min_x s at r/min r_∞ = 0.6, 0.8, 0.9 | 0.2844, 0.3783, 0.4254 | 0.2803, 0.3728, 0.4193 | 0.2210, 0.2939, 0.3305 |
| s at the boundary: minimum ; pole | 0.4746 ; 12.81 | 0.4658 ; 11.00 | 0.3680 ; 7.57 |
| smallest s on the grid of N.2 (at r/r_∞(x)=0.002) | 0.027 | 0.026 | 0.021 |
| z²G at z=0: min G₁₁/(1−x²) ; min det(φ¹,φ²)/(1−x²) ; min D/r | 9.2·10⁻³ ; 8.3·10⁻⁶ ; 1.2·10⁻³ | 9.7·10⁻³ ; 8.1·10⁻⁶ ; 1.2·10⁻³ | 1.4·10⁻² ; 8.0·10⁻⁶ ; 9.6·10⁻⁴ |
| second resolution: N, N_p, M; degrees summed | 440, 378, 80; <256 | 400, 344, 80; <256 | 440, 378, 80; <256 |
| … residual at 0.98 min r_∞; s at the boundary: minimum ; pole | 2·10⁻⁶; 0.4746 ; 12.81 | 8·10⁻⁴; 0.4661 ; 11.00 | 2·10⁻⁵; 0.3680 ; 7.57 |

On the grid of N.2 and on the boundary curve z>0 (z=0 on the curve), D²>0, G₁₁>0 and the (t,t) entry is negative, so the Killing fields span a timelike direction; and s>0 and det(φ¹,φ²)>0. The minima of s at the seven radii of the table are the same for the second resolution, to all digits given. For (a), summing the degrees <320 or using only M=70 orders does not change the minimum of s at the boundary by more than 10⁻⁴. The highest degrees carry the truncation error, which the small divisors n−n_L of the near-integer exponents amplify. It decreases fast with N, but the N that is needed depends on the horizon: for (b) the residual at r/min r_∞=0.4, 0.6, 0.8, 0.9, 0.98 is 7·10⁻⁷, 2·10⁻⁵, 2·10⁻⁴, 3·10⁻⁴, 8·10⁻⁴ with N=400 and 4·10⁻⁹, 6·10⁻⁸, 1·10⁻⁶, 4·10⁻⁶, 4·10⁻⁶ with N=480. (With Padé approximants instead of the series in w the residuals are the same up to 0.8 min r_∞ and then grow, for (c) to between 0.05 and 0.8 at 0.98 min r_∞ (two runs; this value depends on rounding errors); the minima of s in the table change by at most 10⁻⁴.) With the other sign of the amplitude the S² shrinks away from the horizon and the sums break down at |r|=2.1 to 2.4.

*Independent check.* The referee of this part read only the Taylor coefficients, summed them with own programs and inserted the result into the five-dimensional equations with an own routine (finite differences in 420-bit arithmetic): residuals ≤2·10⁻⁴ at 168 to 235 random points outside the horizon for each of the four solutions of N.4 and N.5, and the same values of s (`review_N_1.md`, section 3.2).

*Stability* was not studied. The extremal Reissner–Nordström–AdS5 brane is unstable if the Chern–Simons coupling is sufficiently large, against helical modes with non-zero wave number (Nakamura, Ooguri and Park, arXiv:0911.0679, abstract read); for its throat AdS2×ℝ³ the referee finds complex exponents for |λ|>1.003. So (a), (b) and (c) are presumably unstable. This does not affect their existence.

So these are, numerically, smooth extremal black holes with horizon S¹×S², zero dipole charge, only U(1)² symmetry, and a conformal boundary ℝ×S¹×S² whose metric depends on the latitude, for λ≠0. They are not rings in global AdS5: both axes reach the boundary.

### N.5 |λ|=1: closed timelike curves

Horizon with 16 waves, |Λ|Γ(0)=0.32982455, Φ(±1)=0.70831159, meridian 71.74 |Λ|^{−1/2}; N=400, N_p=344, M=80, degrees <192, R=1. The solution reaches the boundary, r_∞ between 21.914 and 27.917, 4|dz|²/|Λ| between 1.0000 and 1.0001, residual ≤2·10⁻⁶ for r≤0.995 r_∞(x). But min_x s=0.0248, 0.0340, 0.0348, −0.0485, −0.1504, −0.2196, −0.2497 at the radii of the table above, and −0.2996 at the boundary (at x=0.963). With N=300, M=70 the boundary data at nine latitudes are the same to about 10⁻⁴ (`numN_eval.py boundary`). s/(12√3 s(0)), averaged over eight windows in latitude from the equator to the pole, is 0.905, 0.469, 0.158, 0.041, 0.006, −0.002, −0.003, 0.006, and (N4) gives 0.882, 0.447, 0.143, 0.029, −0.004, −0.013, −0.014, −0.011;
around these averages s oscillates with an amplitude of about 0.04. So there are closed timelike curves near the boundary, and by (N4) the same is to be expected for every reflection symmetric zero-dipole horizon with |λ|=1 and a large S², however large.

### N.6 Horizons with an S² of small or medium size, |λ|≤1

*Scan* (`numN_scan.py`; output in `numN_scan.txt`). 163 reflection symmetric zero-dipole horizons, λ=0 (18), 0.05 (11), 0.1 (10), 0.3 (10), 0.5 (11), 0.9 (11), 1 (92), |Λ|Γ(0) between 0.0035 and 0.44; N=104 to 200, 56 to 64 orders; both signs of the amplitude. The length of the meridian in units of |Λ|^{−1/2} (the AdS radius is 2) lies between 0.56 and 11.7 for λ=0, 0.79 and 10.7 for 0.05, 0.78 and 5.4 for 0.1, 0.65 and 1.9 for 0.3, 0.48 and 1.2 for 0.5, 0.22 and 0.43 for 0.9, 2.6 and 31 for 1. So for λ=0.3, 0.5, 0.9 only an S² with a meridian shorter than the AdS radius was tried, for λ=1 none with a shorter one, and for |λ|>1 no small or medium S² at all: we do not know how large the S² has to be for the behaviour of N.4. r was increased until the coefficients of the highest resolved degrees became of order one (the growing part of degree L is proportional to r^{κL}, κ=π/(2χ(1)), so this signals a singularity) or the Padé approximants differed by more than 1 %. For every horizon and both signs this happened before z vanished at any latitude. At the last radius before that the largest value of z/z(0) on the meridian, which would have to decrease to 0 at an AdS5 end, was ≥0.55
with one exception, 0.39, for |λ|=1, |Λ|Γ(0)=0.32, meridian 26.7 |Λ|^{−1/2} (six waves; `e0.32_6`). This solution was recomputed with N=260, M=80 (`numN_eval.py profile`): z=0 is reached first at r≈16.6 near x=0.10, but not at all latitudes within the range r≲20 of the sums, and s<0 already at r=4. So for none of these horizons did the computation reach an AdS5 end with a spacelike S¹. The sums stop because the highest resolved degrees become of order one (84 and 55 cases for the two signs) or because the Padé approximants disagree (79 and 108 cases); this is not a proof that the solution is singular. The referee repeated three horizons (λ=0.05, 0.5, 0.9) with N=240 and found nearly the same radii of breakdown (`review_N_1.md`, section 3.2). (At the last radius D² is not positive somewhere in 3 and 6 cases; `numN_scan.txt` then shows a very large negative s.)

*No reflection symmetry.* For |λ|=1 there are also zero-dipole horizons without reflection symmetry; `thmF_noreflection.py zd` computes one with |Λ|Γ=0.27272, 0.30000, 0.08495 at x=−1, 0, 1 and equal periods of ∂₁ at the two poles. Its kernel at n=1 with Γ^{1/2}S₁=const (F.5) is two-dimensional (singular values ≤4·10⁻¹², the next one 6·10⁻⁶): the tilt and one mode that is not a gauge mode. (The residual of the five-dimensional equations is 5·10⁻⁷ for this example, N=96; so it is less accurate than the others.) So Theorem F, part 1 (a), gives no obstruction to a ring in global AdS5 with this throat, and (b) does not apply. We do not know where the smooth solutions that leave such horizons end.

### N.7 What is missing for a proof

For a proof that the solutions of N.4 exist one would need: (1) the near-horizon geometry with error bounds (the method of Theorem B2 should apply); (2) that the mode of order n=1 is exact (numerically the eigenvalue that has to vanish is ≤10⁻¹⁹ for the horizons of N.4 and N.5; the referee finds ≤6·10⁻⁸ for all horizons of N.6 at the resolution of the scan, and 5·10⁻⁴⁸ for one of them with N=240); (3) a smooth solution with the computed Taylor series: numerically the series converge for |r|≲2, but in every order the divisors n−n_L occur, and there is no lower bound for them (at order n they are smallest for degrees L≈n/κ≈39n, which exceed N_p for n≥9 to 12, so the numerics contains no information about the small divisors of higher orders); (4) control of the solution from there up to the conformal boundary. We have none of these, so the statement for λ≠0 remains numerical evidence.
