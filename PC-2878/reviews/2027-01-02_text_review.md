> **Header note (added for the submission).** This is the report of a referee of the hand-written part of the run: a
> subagent of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by
> the run; it is not an independent review. The report is unchanged below the line, except that the container path of
> the run folder is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was
> written; what it asked for was done by the run afterwards, as `../log.md` records. Its working folder
> (`reviews/scratch_*/`) is not included; its session record is in `../trace/subagents/` (see `README.md` in this
> folder). Folders and files of the run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level
> `independent/`, `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

> Note by the author (2027-01-02, 01:25 UTC): this report was written as `2027-01-02_sonnet_text.md` and renamed. The agent had been started with the model name "sonnet", which in this environment leads to Claude Opus 5.6, the model of the author; so this is not a review by another model. The report itself is unchanged below.

# Review of the hand-written part of `solution/solution.md` (sections 0-9 and 13)

**Model:** my instructions state: "Opus 5.6", exact model ID `us.anthropic.claude-opus-5-6`. The file name and the scratch folder contain the word "sonnet"; these names were given in the task. This review was not written by a Sonnet model.
**Start:** 2027-01-02 01:07:23 UTC. **End:** see last line (both from `date -u`).

Theorem 4 was taken as given. I did not open other files in `reviews/`, nor `log.md`, `plan.md`, `README.md`, `status.json`, `archive/`. I did not read the programs or sections 10-12 (one search for the word "star-shaped" also showed me one line of section 11).
My scripts are in `reviews/scratch_sonnet_text/`. All start from my own differentiation of (1.1), not from the author's code.

## Summary

I found no error and no gap that would invalidate Theorem 1. There are three remarks on wording (W1-W3); none needs a new idea.

| point | verdict |
|---|---|
| 1. Section 2, Proposition 2 | correct (W1) |
| 2. Section 4, W_* and the reduction to (E),(T),(O),(I),(A) | correct (W2) |
| 3. Section 1 | correct (W3) |
| 4. Section 3 | correct |
| 5. Section 6, Lemma 5 and neck criterion | correct |
| 6. Section 7 | correct |
| 7. Section 8, acceptance rules as the text states them | correct |
| 8. Section 9 | correct |

I read the text before I derived the steps, because of the time limit. So the derivations are my own calculations, but they were not made blind.

## 1. Section 2, Proposition 2 - correct
*Derived by hand.* gamma and B are disjoint (uniqueness for the ODE; X has no zero on L because lambda(X)>0). arg W_* gives a homomorphism H_1(L minus B)=Z -> 2 pi Z whose value on a meridian is +-2 pi (rank two), so the change along gamma is 2 pi eps lk(gamma,B), also for multiply covered gamma. beta*S is a real function on L and returns to its value. G>0 gives eps*lk>=1; F>0 gives omega A(gamma) > 2 pi n >= n omega A(B). Strictness comes from F>0 alone, so omega A(B)<=2 pi is enough. Symmetry of gamma is not used; collision points are ordinary points of L. Covers of B are excluded by "different from B as a set" and have action m A(B).
Orientation: dlambda on {theta=const} is (1/2)(dR/du_2) du_1^du_2, and implicit differentiation of (1.3) gives dR/du_2 = 2(kbar-u_2)/(4(kbar-u_2)-8b_phi') > 0, so eps=+1.
*Tested numerically* (`closed.py`, `newton.py`, `vec.py`, `selfx.py`), mu = 0.001, 0.01, 0.3, 0.5, 0.7, 0.9, mostly close to the critical energy. I computed the linking number independently, as a Gauss integral after a stereographic projection that respects the orientation lambda^dlambda. In `closed.py` and `newton.py` I compared it with the winding of W_*: equal, with sign +1, in every case. Every orbit found satisfies A(gamma)>lk*A(B); the smallest ratio A/(lk A(B)) was 1.254.
The orbit that section 0 mentions for mu=0.7, C=3.925 (retrograde, once around in the q-plane, with self-crossings) exists in my computation: lk=7, A=8.852 A(B), in agreement with (a).
*Limit of this test:* it is weak for non-symmetric orbits. Newton searches on a return map, without any symmetry assumption (`vec.py`, `vec2.py`, 4 parameter pairs), converged often (785 times in `vec2.py`, all confirmed by a second, more accurate integration), but only to B, its covers and 6 other distinct orbits, all of them symmetric. I found no non-symmetric closed orbit. For such orbits the claim rests on the proof alone.

## 2. Section 4 - correct
*Derived by hand.* In the annulus |u_B/u|<0.1, so the principal power is defined and not zero. u exists wherever |u|<t_2 k; near Z=0 |u| tends to infinity, so W_*=w+ikZ there. For |u|<=t_1 k the only zero is u=u_B, with derivative Z != 0 in u (rank two). (4.1): arg W_* = arg(Zu)+sigma f, so X arg W_* = (1-sigma)X arg(Zu)+sigma X arg W_g+f X sigma with X sigma = sigma' Re(Xu/u). Hence F >= min(F_W,F_g)-m and G >= min(G_W,G_g)-m in the annulus. Cases:
- Z=0 and |u|>=0.6k: (O). Points with Im u>=k have |u|>=k and are here; the variables (x,phi,psi) of (O) do not need Lemma 1(b).
- 0.3k<=|u|<=0.6k: (A). On the two boundary circles sigma=1 and sigma=0, and (A) includes them.
- |u|<=0.3k: (I). Near B positivity at each point is enough, because gamma keeps a positive distance from B.

(I) also gives lambda(X)>0 on B. Reflection: K invariant, lambda -> -lambda, X -> -X, u -> -conj(u), W_g -> -conj(W_g) by (E); the functions are invariant.
*Tested numerically* (`sample.py`): (2.1) itself, with the full W_* and a cut-off of slope 1.05/ln 2, computed only from the field of (1.1), at 20000 points for each of 9 parameter pairs (with many points near collision, near L_1 and in the annulus). All values positive; smallest G/(omega Lambda) 0.51, smallest F/(omega Lambda)*k^3/12 0.67. Close to B (`nearB.py`, distance 1e-5 k): smallest F_g/(8p^2) 0.305, smallest (4/k)G_g 0.794.

## 3. Section 1 - correct
*Derived by hand:* translation and Levi-Civita steps, (1.1), (1.2), (1.3), (1.4), Lemma 1(a),(b),(c) including b>=(3/2)(1+2c)^{1/3}, k>4 and x^2<=12+16R/k<16, all of (1.5), (1.6), and the linear map at the end of 1.1 (factor 1/4, orientation preserved). D in (0,1) and p in (0,1/4) for all parameters, so the closed box contains them. mu in (0,1) covers both components, because either primary may be called the one of mass mu.
*Tested numerically* (`ident.py`, 60 random points and parameters, 40 digits): (1.1) against (1.3); (1.2), (1.5), (1.6), k>4, x<4.
*Only read:* that the function K of arXiv:2407.19159 becomes (mu/8) times K here.

## 4. Section 3 (and the scaled forms of section 5) - correct
*Derived by hand:* (3.1)-(3.5) and lambda = R(k-u_2)ds-(1/2)R du_1. In (3.5), -Omega(u)+k/2-(1/4)Im(u+u_B) = (k-2R)/4-(1/4)Im u_B, and Omega(u)-Omega(u_B) gives the last term with the stated sign. The limit t->0 in direction chi is Im(e^{-i chi}(d_chi N-u_B' d_chi Omega)), which is the angular speed of the linearised flow modulo X.
*Tested numerically:* (3.1)-(3.4) to 1e-38; (3.5) against the chain rule to 4e-12 and against a difference quotient of arg W_g along the flow to 4e-10 (both divided by k); lambda on random tangent vectors to 1e-10. (5.1)-(5.4), (5.7), (5.9) to 1e-34; (5.5), (5.6) to 1e-10; (5.8) to 1e-7 (difference quotients); (5.10) and the identity for L to 1e-14. The bound -0.35 g for the Q_2 term: by hand -0.3211 g, smallest value seen -0.311 g.

## 5. Section 6 - correct
*Derived by hand:* q=-R b_phi'; -q'(rho)=g_phi/rho; y^2/8 < integral of q/rho over [R,R_L]; q(R)^2 >= 2 m_g times this integral > m_g y^2/4. This needs only q>0 on (0,R_L) and b_phi(R_L)<Gamma/2, both from Lemma 1(a). Neck criterion: R(y^2+v_2^2) and (1/2)beta R y^2|u|^2 have the good sign in F_W; in G_W they are bounded by 2Ry^2 and kept. The case y=0 is right, since q>0 and A,A'>0. Rules 1 and 2 cover the region; the collision values 8p^2(1/2-(3/4)P) and 1-16P are right.
*Tested numerically:* (6.1), (6.2), Lambda and XS to 1e-37; Lemma 5 at random points (largest (1/2)sqrt(m_g) y/q = 0.958 < 1); both conditions of the criterion at L_1 with C=C_{L_1} hold with room for mu from 1e-6 to 1-1e-6.

## 6. Section 7 - correct
*Derived by hand:* (7.1); e^{i nu pi/2} = -e^{-i eta}, which gives (7.2) exactly; reversibility with u(0), u(pi/2) in iR gives period pi. The last run shows that f is defined and continuous on [alpha_-,alpha_+], so the intermediate value theorem applies for each parameter separately; the zero need not be unique. (7.3) follows from (3.1) and 0=(2/k^2)*(loop integral of du_1); "right side <= 24P^2=delta" is exactly (T).
*Tested numerically:* (7.1) to 1e-14; (7.2) for 9 pairs (parameter, alpha) to 10 digits; the orbit B of the full field closes to 4e-12 after theta -> theta-2 pi; its action agrees with (7.3) in all printed digits for 7 parameter pairs; omega T_B/(2 pi) was between 0.9942 and 0.9991.

## 7. Section 8 - the rules stated in the text prove (I) and (A)
*Derived by hand:* t<=0.7 covers |u|<=0.6k. The segment from u_B to u stays in Im u<k, so Lemma 1(b) applies and the quotients are means of the derivatives (5.8). Boxes inside |u|<t_1 k prove (I). Boxes that meet |u|=t_1 k satisfy the stronger third rule and prove (I) and (A) for their points. Boxes that meet |u|=t_2 k use the third rule too; boxes beyond belong to (O). Boxes that contain t=0 give a positive lower bound for the limits in (I). Cost: |f|<=arcsin(zeta)<=zeta/sqrt(1-zeta^2), m/(8p^2)=(k^3/8)*1.5149*|f|*|Re Xu/(ku)| and k^3 zeta=|b_B|/|uhat|; the factor 32P for G is right.
*Tested numerically* (`nearB.py`): the cost bound holds at 1800 random points of the annulus.
*Not checked:* whether the programs implement these rules.

## 8. Section 9 - correct
*Derived by hand:* 0<Delta arg zeta-2 pi<omega T_B<=2 pi; I^2=J^2=-1, IJ=-JI, ker lambda_p = span(p,Jp,IJp), dlambda(e_1,e_2)=|p|^2; delta u(e_1)=-2k(1+i uhat_B-(1/2)uhat_B'), winding 0. A loop of orientation-preserving maps with winding 0 lifts to an increasing map that commutes with +2 pi and is the same at both ends, so the open interval (2 pi,4 pi) is preserved. No positive real eigenvalue, so B is non-degenerate; the rotation number in (1,2) gives index 3. The step with the polar decomposition is right too (trace<2; the positive factor turns a direction by less than pi/2).
*Tested numerically* (`idx.py`): in the frame e_1,e_2 the linearised flow turns all vectors by 1.67 to 1.97 full turns, for 5 parameter pairs.
*Only read:* the convention "index = 2 floor(rot)+1" and Proposition 2.15 of arXiv:2407.19159.

## Remarks on wording (none affects Theorem 1)
* **W1**, Proposition 2: "then every closed orbit $\gamma\ne B$ satisfies ..." should be "different from B as a set", as in Theorem 1(a); for a cover of B the linking number with B is not defined. Also, "$\phi$ ... is differentiable along the flow" should be "continuously differentiable along the flow", because X phi is integrated. Both hold in the application.
* **W2**, section 4, Symmetry: "$\Lambda$, $XS$, $X\arg(Zu)$ and (by (E)) $X\arg W_g$ are invariant. So it is enough ..." omits the cost m, which (A) needs as well. It is invariant: u_B/u -> conj(u_B/u) and Xu/u -> -conj(Xu/u), so |f| and |Re(Xu/u)| do not change.
* **W3**, sections 0 and 9: "$\mathcal L\cong S^3$" and "as $\mathcal L$ is star-shaped" are used in sections 0-9 without proof or reference (section 11 cites a lemma). A proof is two lines and could be added: 8 Lambda is the radial derivative of K and is positive on L; K=-4 at the origin; on every ray K becomes positive before R=R_L (for Z=0: for large |w|). So every ray meets L exactly once, and transversally.

## Not checked
Theorem 4, all programs, logs and the numbers in the table of section 8; the literature (no network): the statements attributed to arXiv:2612.30195, 2407.19159, 2612.41346, 1010.2140, 2506.17867, 1201.2032, 1510.07248 and the history in section 0; whether Theorem 1 is the exact wording asked in PC-2878; sections 10-12.

**End:** 2027-01-02 01:24:51 UTC.
