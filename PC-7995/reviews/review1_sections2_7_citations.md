# Referee report C: Section 2, Section 7, citations

Version reviewed: `solution/solution.md`, 70225 bytes, file time 2026-12-31 15:25:24 UTC,
sha256 `ffb62c919a2e1b552c8a312abc6576df7c1e5985bf1a253909410128257d73d0`. "L387" means line 387 of that version.
(The file was edited while I was reading. My two snapshots differ only in L457 and L463, both in Section 9; earlier edits that I noticed
were also in Section 9. I re-read the whole version named above before writing this report.)
I did not read the other referee reports.

Short names: RRS = gr-qc/9306020, D = gr-qc/0403032, DR = gr-qc/0411075, GRS = arXiv:2204.10620.

Severity: *fatal* = a main statement is false or unproved without a new idea; *serious* = a step is not justified as written
and the text must change; *minor* = wrong or imprecise statement that does not affect the main results; *cosmetic* = wording or missing detail.

---

## (a) Verdicts

| Part | Verdict |
|---|---|
| (1) Section 2, global existence | **Correct.** RRS says what is claimed, all hypotheses hold, the restart argument and the momentum remark are right. Only cosmetic additions suggested. |
| (2) Section 7, Theorem C | **Gap, closable in a few lines.** One hypothesis of the cited theorem of D is omitted (problem 1, serious). As written, Theorem C is not proved for slices that contain trapped spheres and have two ends or an inner boundary, which is its main use. The statement survives; a repair is given. All other steps are correct or need minor repair. |
| (3) Citations and quotes | **Correct after minor repair.** Everything cited from GRS, including the whole Appendix, is right. Three statements about other papers need correction (problems 8-10). |

No fatal problem was found.

*Status note.* While I was finishing, a rewritten Section 7 appeared as a draft in `scratch/sec7_final.md`
(sha256 `91ae0819...2da793`). It is not part of the version reviewed here, and I read it through only once; this is not a review of it.
It works with the part of the slice outside the outermost marginally trapped sphere and uses only DR, not D, so problem 1 does not arise there,
and problems 2, 3, 4 and 6 also appear to be addressed. It contains new arguments (the region below the slice in its Lemma 7.1(c),
its Lemma 7.4, the functional in its Theorem C(B)) that need their own review before it replaces the present text.

---

## (b) Problems

### Section 7

**1. SERIOUS. D's assumption A-tilde' is quoted without its condition 1-2m/r > 0 on S.**
*Where:* L387 (Section 7.2, "an ingoing null inner boundary Gamma (assumption A-tilde' of D, which covers data with two ends)"), used in the proof of Theorem C, L412.
*Source:* D, Section "Remarks": "In A', let Gamma now be assumed to be an ingoing null segment, let the condition r=0 on Gamma be dropped, while let the condition 1-2m/r>0 on S be added." D also says that positivity of m in R then has to be assumed on Gamma. For two ends D *truncates*: S is "a connected piece of the quotient of one of the ends, so that [1-2m/r>0] holds", p is its end point, and Gamma is the ingoing null curve from p.
*Why it matters:* the section is about slices that cross the horizon. If such an S contains a trapped or marginally trapped sphere, A-tilde' fails on S, and D's Theorem 1 and Lemma 3 are not available by citation. This is the generic two-ended case. It is also the case of arXiv:2609.13394, named in the final remark: by Remark 1.7 there the sphere R=m/4 is trapped on every slice s in [0,T_f], including the initial one. On a slice through a bifurcation sphere even "d_u r<0 on S" (also assumed at L387) fails at that sphere and beyond it. With a regular centre (A') there is no such condition and the citation is fine.
*Repair (recommended; it also settles problems 3 and 4 for these data).* Add a version of Theorem C whose hypotheses concern only the data outside the outermost marginally trapped sphere:

> Let S contain a sphere with d_v r <= 0. Let s_0=(u_0,v_0) be the outermost one and S' the part of S outside s_0, and let d_u r<0 on S'. Nothing else is assumed about S inside s_0 (centre, second end, inner boundary, any amount of matter); only, if S has an inner boundary, it lies strictly inside s_0. In Theorem C replace S∪Gamma by S' everywhere, and take F(L) as the supremum over the data on S'.

Proof of the additional part:
 (i) d_v r(s_0)=0 and S' ⊂ R, so 1-2m/r>0 on S'. By D's equation d_v(Omega^-2 d_v r) <= 0, d_v r <= 0 at all (u_0,v), v>v_0.
 (ii) For p=(u_p,v_p) in S' let S_p be the part of S from p outwards and Gamma_p the ingoing null ray from p. The pair satisfies A-tilde' including the omitted condition; this is D's own construction. For p close to s_0 the point (u_0,v_p) lies in the development and on Gamma_p, and it is trapped or marginally trapped by (i). So A∪T is non-empty in J^+(Gamma_p∪S_p), and D's Theorem 1 and Lemma 3 apply; the extension principle there needs the sentence from problem 2. (m>0 on the needed part of Gamma_p: d_u m<=0 in R, and m=r/2 at the first point of Gamma_p in A.)
 (iii) By (i) no point (u_0,v) with v>v_0 is in R, so U-tilde <= u_0. Along S, u decreases outwards, so S∩{u<U-tilde} ⊂ S'. Hence for q in gamma_b the past boundary of J^-(q)∩J^+(S) lies on S', and Lemmas 7.1, 7.2 hold with S' in place of S∪Gamma. (With an inner boundary at u=u_in>u_0, the set {u<=u_0}∩J^+(S) lies in the domain of dependence of S, so nothing has to be prescribed at the boundary.)
 (iv) m is nondecreasing outwards on S' and m(s_0)=r(s_0)/2. So the hypothesis m >= m_* follows from the simple condition r(s_0) >= 1.98M.
Keep the present version, with the condition 1-2m/r>0 added, for data without a trapped sphere on S.
(Alternative: D's proofs of Prop. 1, Theorem 1 and Lemmas 1-3 do not use the omitted condition as far as I can see. One could say so, but then this must be argued, not cited.)
I checked the repair by hand and on two Schwarzschild slices in Kruskal coordinates (`check_repair.py`). It has not been refereed by anyone else.

**2. MINOR. DR's theorem is stated for a smaller class of data than it is used for.**
*Where:* L412, "The extension principle Sigma T' of D holds for EV by Dafermos-Rendall (Theorem 1)".
*Why:* DR, Section 2, assume "there do not exist closed antitrapped surfaces in the data", and their Section 3 describes the quotient with a centre. With two ends the spheres near the other end are antitrapped with respect to the chosen outward direction, so such data are outside the statement.
*Repair:* one sentence. DR's proof works in a diamond D=[u_1,u_2]x[v_1,v_2]\{(u_2,v_2)} ⊂ R∪A and uses only d_u r<0 there, the bounds r(u_2,v_1)<=r<=r(u_1,v_2), m(u_2,v_1)<=m<=m(u_1,v_2), and smoothness and compact support of f on the two past edges. Centre and number of ends do not enter. (I checked this in their Sections 8 and 11.) Massive particles (g(X,X)=-1) and compactly supported data are exactly their setting.

**3. MINOR. Hypotheses on Gamma are conditions on the solution, not on the data.**
*Where:* L389, L398, L408, L410. If Gamma is a null curve inside the development, "m >= m_* on Gamma", "particles that start on Gamma" and "F over all data" cannot be read off from data on S, although Theorem C is presented as a statement about data on S.
*Repair:* repair of problem 1, or say explicitly that data on S∪Gamma are prescribed.

**4. MINOR. F(L) is the supremum over all data, which is unnecessarily strong and does not fit the message of the section.**
*Where:* L410, and L414 ("a perturbation may put matter anywhere, also on and behind the horizon"). With this F, matter behind the horizon must also have small phase-space density. In the case of a regular centre, matter of mass about M has collapsed, so smallness of F forces that matter to be very dilute in phase space. This restricts data that cannot influence the exterior.
*Repair:* (N3) is needed only for particles that are at some time in {r>=r_b}. By Lemma 7.1 these start on S∩{r>=r_b} or belong to the set that defines omega_0. Take the supremum over these.

**5. MINOR. "All statements and proofs of Sections 4.3-6 remain valid word for word" (L381) is overstated.**
The replacement (7.1) works everywhere for Theorems A and B; the audit is in the table below. But the following need different words, or are not covered:
 - Lemma 4.1(b), (4.2) and the "Consequence" at L177 are used in 4.4 and 5 but lie outside the quoted range. They hold only while r>=r_b; "then moves inward for ever" must become "until it reaches r_b".
 - L337-338 uses the integral of C(f^g,L) "over the whole phase space" and an integral over {r<=r_b}. The chart covers only r>=r_b. Write it as a sum over good particles labelled by their initial data (the flow preserves dz and f), restricted to the lost ones.
 - (4.4) must be replaced by m(t,r_b)-M_- >= In_{r_b}(t).
 - Section 6.6 (Corollary 1.3) is part of "Section 6" but uses "f_0=0 for r<=r_b, so m(r_b)-M' <= C eps" (L359), which has no counterpart in (7.1). An analogue holds if |M_b-M|+omega_0 <= C eps is assumed. State it, or exclude 6.6.

**6. MINOR. The sentence after Theorem C (L414) is inaccurate.** It says that "only the (small) energy of the initially outgoing matter between the horizon and r_b enters the estimates". M_b (through |M_--M|), the lower bound m_* and F also enter.

**7. MINOR (already disclosed in Section 10, item 4). The final remark (L416) is a sketch, but L30 says that "data on other slices ... are treated in Section 7".**
Cauchy stability is not proved there, and the norm is not named. The shell is in general not smooth, while 7.2 assumes smooth solutions; for l<0 it is even unbounded, so sup-norm closeness is impossible. "Close" should mean: M_b, M_ADM, omega_0, F and D(0) are close.
*Repair:* at L30 say that slices which are polar for r>=r_b are treated in Section 7 and others are only discussed in a remark.

### Citations

**8. MINOR. arXiv:2305.02098: wrong section number.** L454 places the quote in Section 9. It is at lines 4112-4117 of the source, in **Section 8** ("Numerical observations, conjectures, and open problems", starts at line 4001). Section 9 starts at line 4156. The wording is exact and the omission "[...]" is fair.

**9. MINOR. arXiv:0803.1775 (Schulze), Theorem 6.1: two hypotheses omitted.** L459. The theorem begins "Assume that the minimizer f_0 is unique in F_M", and perturbations are taken in F_M, i.e. with the *same mass*. For L_0>0 uniqueness is not proved (Remark (c) there: "at least numerically the minimizer seems to be unique"). Add both. The comparison is then more favourable to the present Theorem B, which needs neither.

**10. MINOR. arXiv:2612.29428: the implication is reversed.** L457 says the paper shows "that small isotropic static solutions ... are minimisers". Its main theorem shows that *a minimiser* (from an earlier existence theorem, with an obstacle rho<=sigma_0, for 0<k<3/2 and small compactness beta) *is* an isotropic static solution. It does not show that given static solutions are minimisers. The two quotations in the same bullet are verbatim.

### Cosmetic

**11.** L99, L103 (Section 2): uniqueness for the full problem is claimed but not argued. Two lines suffice: any C^1 solution with compact support has conserved M_ADM, so its restriction to W(T,r_1) solves the exterior problem with the same m_infinity and is unique by RRS Theorem 3.1; inside r_1+t there is no matter by finite speed. Then iterate.
**12.** L103: say why the pieces fit together at t_k. The first exterior solution exists beyond d/4 and the matter is still strictly away from the inner boundary there (|dr/dt|<1), so the glued solution extends a little beyond t_1 and coincides with the next one by uniqueness. The gluing in r is smooth because it takes place in an open vacuum region.
**13.** L103: f=0 has no r_min; exclude it as trivial.
**14.** L412: say why the slices end at spacelike infinity with mu -> 0. They leave the support of the matter at finite r, and by Birkhoff they are Schwarzschild slices t=const from there on.
**15.** L408-412: say (a) that m >= m_* on S∩{r>=r_b} follows from monotonicity of m, and (b) that for a regular centre the hypothesis m >= m_* excludes the centre from J^-(gamma_b), because m=0 there.
**16.** Lemma 7.2, optional simplification: with E=-g(p,K), K the Kodama vector,
 dE/dtau = 4 pi r ∫ f~ (<v><v~>-w w~)(w~<v>-w<v~>) dv~/<v~>.
 Each factor is a Lorentz invariant of the pair (p,p~) and the kernel is antisymmetric. This makes the appeal to local polar charts unnecessary (`check_kodama.py`).
**17.** L80, "(Phi4) contains GRS's linearly stable family": correct if GRS's condition d_E phi<0 on the support is meant for all small delta. For a single delta it gives monotonicity only on the range of 1-E/E^delta attained by that shell, which can be smaller than [0,alpha_*].
**18.** L463: "The task sheet mentions two Zenodo records ... listed by OpenAlex". I find neither word in `task.md`, `log.md` or `plan.md`. Give the source or delete the sentence.
**19.** L461: arXiv:1006.2248 says its method "was first introduced in" an earlier paper of the same author ([A1] there); credit that too. The phrase "curl identity" is not in 1006.2248, which speaks of Green's formula in the plane.

---

## Audit of the replacements (7.1)

All uses of M', {r<r_b}, Lemma 4.1/4.2, (3.3), (3.7) in Sections 4-6. The line list was produced by grep, the judgement by hand.
"ok" = works literally with M' -> M_- = M_b - omega.

| Lines | Use | Result |
|---|---|---|
| 162 | standing assumption on M', eta | ok |
| 164, (4.1) | M' <= m <= M'+eta; 4 pi ∫ s^2 rho <= eta | ok: M_- <= m <= M_ADM <= M_-+eta on r>=r_b, integral over s>=r_b |
| 169-175, Lemma 4.1, (4.2) | m >= M'; r<=r_b via (4.3) | (4.2) ok, needs only m >= M_- on r_b<=r<=a_L; the part r<=r_b is not available and not needed (problem 5) |
| 177 | "moves inward for ever" | until r_b (problem 5) |
| 181-186, Lemma 4.2, (4.4) | matter inside r_b | replaced by (N2) and Lemma 7.2 |
| 197-222, Lemma 4.3 | (3.3) for r~>r(t); (4.1); F | ok: only radii > r(t) >= r_b enter, and M_ADM-m(t,r(t)) <= M_ADM-M_- <= eta |
| 226-238, Lemma 4.4 | Lemma 4.1, (4.2), m <= M'+eta | ok while r>=r_b, which is all that is used |
| 244-246 | the shell itself | not affected |
| 248-253 | states 1-4; "crossed exactly once" | ok with "lost" = has crossed inward |
| 255-260, (5.1), (5.2) | (3.3), Lemma 4.2 | ok: M_ADM-M_- = [m(t,r_b)-M_-] + ∬_{r>r_b} eps f, and the bracket is >= In |
| 262 | limsup set never lost | ok ("lost" is permanent by definition) |
| 287-301, Lemma 6.2, (6.5), (6.5') | masses for r>=r_b; |Delta| <= |M'-M|+eta+M^delta | ok |
| 315-330, Lemma 6.3 | Lemma 4.4 | ok |
| 334 | omega <= m(r_b)-M' | replaced by omega_0 |
| 337-339 | whole phase space, {r<=r_b} | works after rewording (problem 5) |
| 341 | (3.7) | ok |
| 347-353 | rough and final bound | ok |
| 357-363, Corollary 1.3 | f_0=0 for r<=r_b | not covered (problem 5) |

---

## (c) What was checked, and how

### Part 1 (read RRS Sections 1-4 in the source; arguments re-derived by hand)
- RRS Theorem 3.1: C^1, compactly supported, spherically symmetric data >=0 on |x|>=r_1; m_inf - ∫_{|x|>=r} <r/2; ∫_{|x|>=r_1} < m_inf; then a unique regular solution on some W(T,r_1). Theorem 3.2: if T<infinity is maximal, P is unbounded. The paragraph after it: the solution is global. Quoted correctly.
- Hypotheses for m_inf=M_ADM: the first is 2m(r)<r; the second is M_ADM-M'<M_ADM, true since M'>0.
- Matter stays in r>=r_1+t for t<=d/4 (equality case computed); m=M' at the inner boundary; formula for mu in the vacuum part; regularity across the gluing.
- All hypotheses hold again at t_k; lower bound for r_min(t)-2M'; the steps sum to infinity.
- Momentum remark: every step by hand. The pointwise inequalities for w>0 and w<0 were also tested at 400000 random points: no violation (`check_sec2_remark.py`).

### Part 2 (D and DR read in the source)
- D: A', B', Gamma', Delta', E', Sigma T', A-tilde', Propositions 1 and 2, Theorem 1 with proof, Lemmas 1-3 with proofs, Remarks. The attributions at L387 and L412 are correct except for problem 1. The sign conventions agree (d_u ingoing, 1-2m/r = -4 Omega^-2 d_u r d_v r). Counters in D and DR are global by type, so "Proposition 1", "Theorem 1", "Lemma 3" are the right numbers.
- DR: data assumptions, Theorem 1, energy estimates, end of proof, applications.
- (7.2): re-derived by hand and with sympy in two independent ways, from (1.1)-(1.3) in polar coordinates and from DR's null equations (uv, uu, vv components). Both residuals are 0. At dr/dtau=0 the matter term is N^2 T(e_1,e_1) (`check_72.py`).
- (3.5): residual 0 in polar form and antisymmetric (`check_35.py`). Covariant form: antisymmetric, and dE/dtau<=0 for all 100000 random pairs in R with r increasing for the first particle and not for the second (`check_kodama.py`).
- Lemma 7.1: sign argument, including the case dr/dtau=0 at the start, L=0, and motion outside R. Correct. Particles can leave the outgoing set but not enter it.
- Lemma 7.2: the bookkeeping is valid on J^-(q)∩J^+(S∪Gamma). Energy lost through the boundary of J^-(q), or when a particle stops moving outward, is positive because K is timelike in R. The exchange inside the outgoing set cancels at each spacetime point.
- Theorem C: r is monotone on S∩{u<U-tilde}; gamma_b is connected, timelike, and takes all v up to V; the integral curves of grad r stay in compact sets at bounded r, hence reach r=infinity; they do not cross S or gamma_b and cover {r>=r_b}∩{u<U-tilde}∩J^+(S); T_max=infinity is justified (it needs |dr/dt|<=1, i.e. mu+lambda<=0 and m>=0, both available).

### Part 3
- LaTeX numbers were rebuilt with my own script `texnum.py`. For GRS it agrees with `scratch/eqnum.py` on all 112 labelled equations and with `thmnum.py` on all 55 theorem-like items. The two unlabelled equations used (2.12, 2.14) were checked by position.
- GRS: every number cited in Sections 1, 2, 6, 9 and every formula in the Appendix compared with the source: (1.4), (1.7)-(1.10), (1.15), (1.18), (1.19), (2.1), (2.3), (2.4), (2.6)-(2.20), Lemmas 2.1, 2.2, Prop. 2.3, Theorems 1.2, 7.1, conditions (Phi1), (Phi3), (S3). All correct. The misprint reported in the Appendix (8 pi/r instead of 2/r in lambda^delta) is real (source line 556). "suggests" is quoted correctly.
- Correct: 2609.13394 (Theorem 1.4, T_f, gauge, no control after T_f: Remark 1.7); 2411.05124; 2612.26846 (quote verbatim); 2305.02098 eq. (5.3) (number and meaning); 0803.1775 theorem number, and the statement that the matter stays outside a fixed ball for all time (Theorem 2.1 there); 1006.2248 section number.
- Physics Commons #2442, #11133, #7230, #2362, #8911, #2777, #2829, #4226, #2441: the descriptions agree with the saved issue texts.

### Not checked
- Theorems A and B themselves. I read Sections 3-6 only to follow the uses listed in the audit.
- RRS, D and DR were read, not re-derived; in particular not DR's C^1 and C^2 estimates.
- The numerical results of Section 8, including "14 digits" at L452.
- `PROOF.md` of #2442: only searched for the statements made about it, not read as a whole.
- Numbers were compared with the LaTeX sources, not with compiled or published versions.
- The literature search was not repeated; no network was used. The counts in the saved search results agree with `log.md`.

### Scripts
All in `scratch/review_C/`, single core. The first version of `check_72.py` ran 94 s, above the one-minute limit; the slow part was moved to `check_35.py`, and every script now takes a few seconds at most.
Two temporary files that I created in `/tmp` (outside my directory) were removed again; nothing else outside `review_C` was touched except this report.
