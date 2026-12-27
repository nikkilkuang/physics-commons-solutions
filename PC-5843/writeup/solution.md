# Exterior uniqueness from supersymmetric horizon measurements in five-dimensional gauged supergravity

## Result and scope

**Complete exteriors at fixed horizon data.** Fix \(d_+=3\sqrt3\,g\), and set \(\mathcal A=g^3|\mathcal H|/(3\sqrt3\,\pi^2)\). In minimal gauged supergravity and in STU with unit scalars at the peak, all but at most countably many areas have a complete classification under the conformal and causal hypotheses below. For \(0<\mathcal A<1/36\) exactly one standard CCLP exterior has those data. For \(\mathcal A>1/36\) exactly two inequivalent standard CCLP exteriors have them. In the global sense these are all possible solutions at each such area, including in the full STU theory. The same conclusion with a scalar-dependent transition and upper endpoint holds at any fixed \(e>4u-h^2\). Two-torus criteria at specified rational measurements complement this generic exhaustion. [Model counts and proof](#the-complete-model-count-at-almost-every-area)

**Partial resolution.** The full symmetry-free classification remains open. At the critical electric peak \(d_+=3\sqrt3\,g\), a pair of horizon measurements forces a two-torus of rotations on the entire exterior for every positive dyadic normalized area, and much more generally for almost every rational area in the precise counting sense below. This holds in minimal gauged supergravity and in full STU with unit scalar values at the peak. The domain of outer communications is connected and globally hyperbolic with its smooth timelike conformal boundary. The conformal end is the round global-AdS₅ Einstein cylinder with source-free fields and vacuum-limit scalars. The future horizon has a smooth compact connected cross-section. Its topology, its covering degree, a rotational action, a strictly timelike exterior and a separable base are all left free. Here \(d_+\) is the maximum of \(\sqrt{-g_{vv}^{\rm NH}}/r\) in affine Gaussian-null near-horizon coordinates with \(g_{vr}=1\). In STU this is the common maximum of the magnitude of the normal electric coefficient of \(F^i/X^i\). [Global hypotheses](supporting_derivations.md#26-the-supersymmetric-time-flow-at-a-standard-conformal-end) · [Critical peak theorem](#202-a-sharp-denominator-threshold-for-deducing-the-second-rotation)

Write \(\mathcal A=g^3|\mathcal H|/(3\sqrt3\,\pi^2)=n/m>0\) in lowest terms. Two exterior rotations follow if \(m\le87\), or if the product of the prime powers in \(m\) at primes \(p\equiv1,3\bmod8\) is at most nine. For areas in any fixed bounded positive interval separated from zero and denominators \(m\le H\), at most \(O_\epsilon(H^{2/5+\epsilon})\) distinct areas can evade the symmetry criterion, out of order \(H^2\). The exponent \(2/5\) is sharp already for smooth one-rotation collars on the sphere. Denominator 88 is the first with an inhomogeneous rational horizon direction. At \(\mathcal A=3/88\) such a collar first departs from the model at dilation order 441. Its nonzero germ cannot have a standard completion. None of these exceptions is a counterexample to global uniqueness. At every other fixed positive peak and scalar triple, Siegel's theorem gives local finiteness away from zero of the potentially exceptional dyadic ratios on the inhomogeneous branch, with normalization \(g^3|\mathcal H|/(\pi^2\sqrt e)\), \(e=d_+^2/g^2\). [Prime exclusions and sharp counting bound](#203-which-prime-denominators-force-toricity-and-how-often-the-test-can-fail) · [General finiteness](#201-only-finitely-many-exceptional-dyadic-areas-above-a-positive-cutoff)

The denominator test can also be solved exactly whenever \(m\) has at most one odd prime divisor. The only sphere-cover areas with an inhomogeneous rational canonical direction in this class are \(3/88\) and \(5/1944\). In particular **every prime-power physical denominator forces two exterior rotations**, including every positive integer area. [Exhaustive proof](#all-denominators-with-at-most-one-odd-prime)

An example with three distinct horizon scalars also forces exterior rotations. Use \(d_+=6g\) and \(|\mathcal H|=\pi^2/(5g^3)\) in either of the following two theories. [Precise theorem, §200](#200-electric-peak-and-physical-area-force-two-exterior-rotations-at-explicit-rational-data)

| Theory and peak scalars | Forced by the measured area and peak | Reference ambiguity |
| --- | --- | --- |
| Minimal gauged supergravity | Three-sphere horizon, two compatible exterior rotations | Two regular CCLP references with different irrational horizon directions |
| Gauged STU with \(1/X^i=(1/2,1,2)\) up to permutation | Three-sphere horizon, two compatible exterior rotations | Two regular KLR references with different irrational horizon directions |

For the local calculation, write \(e=d_+^2/g^2,\ V=g^3|\mathcal H|/\pi^2,\ h=\sum_iX^i,\ u=\sum_i1/X^i\). On an inhomogeneous horizon the smooth cut has a spherical cover with affine roots \(0<L<S\). Its area and peak give \(e=4(u+L+S)-(h-LS)^2,\ V_c=\sqrt e/[S(S-L)]\), where \(V_c=dV\) for covering degree \(d\). At fixed \(V_c,e\) put \(\sigma=\sqrt e/V_c\). Eliminating \(L\) gives the quintic (1089). In both examples a sharp bound first forces \(d=1\), and the corresponding quintic has two physical roots and is irreducible modulo 17. A rational rotation direction would instead give \(S\) degree at most four. The closure of the canonical angular flow is therefore a two-torus. The coupled constraint, horizon continuation and exterior propagation of §§22,80,82 extend its action over the spacetime. At these exact data separability and exhaustion by the two examples remain open. [Intrinsic algebra, degree certificates and direct metric controls](#an-irreducible-quintic-tests-the-angular-action) · [Horizon-to-exterior symmetry proof](supporting_derivations.md#82-a-global-rotation-at-every-regular-spherical-horizon)

**Sharp area and full exterior classification at saturation.** In minimal theory there is a finite upper bound on \(V\) at fixed \(e\) exactly when \(e>27\). For \(0<e\le27\) regular standard black holes realize every positive area. In STU the corresponding threshold is \(4u+8s_h-4/s_h^2\), where \(s_h^3-hs_h=2,\ s_h>0\). For every fixed triple and for all but at most countably many supercritical peaks, equality in the sharp bound determines one complete CCLP or KLR exterior, including strict timelikeness and separability. The intrinsic inequality and sharpness at every peak have a proof independent of the exterior continuation. [Theorem 198 and proof](#198-a-sharp-horizon-area-bound-forces-exterior-rotations) · [Independent verification of the sharp curve](check_peak_area_bound.py)

![Sharp area in minimal supergravity and the two candidate black holes at fixed peak and area](peak_area_bound.png)

**Generic exteriors with two measurements fixed.** On every inhomogeneous STU slice fixing two of the three quantities \(R,e,V\), the data which can support a non-KLR exterior have Hausdorff dimension at most one on the two-dimensional parameter surface. Here \(R\) is the primitive direction of the canonical angular field on the sphere cover. Fixing \(R\) and the peak scalars instead leaves only countably many potentially exceptional peaks, also in minimal theory. In the reference families the ambiguity of \(R,e,X^i\) is at most three, with three distinct regular CCLP black holes at \(R=-128,e=27\). A further area measurement distinguishes the three in every such ambiguity. [Fixed pairs and arithmetic exclusions](#197-exterior-uniqueness-with-any-two-of-direction-electric-maximum-and-area-prescribed) · [Three-model inverse](#193-how-many-exteriors-share-a-horizon-rotation-and-an-electric-maximum) · [Model count figure](rotation_electric_count.png)

At negative rational directions smooth, exactly supersymmetric collars with only one rotation can agree with the model through any prescribed finite order. At fixed peak and direction they occur on a dense set of dimension one in the scalar plane. Their explicit continuations carry a nonzero Maxwell source at infinity. The global reconstruction argument rules out an alternative source-free completion of those particular germs. Determining all possible exteriors at exceptional data, and the general nonspherical branch, remains open. [Sharp local obstruction](#196-a-sharp-local-obstruction-at-fixed-rotation-electric-maximum-and-area) · [Algebraic-area examples and completion obstruction](#199-which-fixed-area-data-can-lose-a-rotation-on-a-smooth-collar)

## Geometric input and notation

The near-horizon classification is an input to the inverse. In minimal theory the supersymmetry conditions give the intrinsic symmetries and the local metrics. In physical STU the 2026 horizon result gives the second intrinsic rotation on the nontrivial canonical branch. The compact divergence argument and the polar regularity argument in the supporting derivations handle the branch condition and the varying-scalar zero-electric alternative. These are statements on the cut. The known spacetime uniqueness theorem with a toric separable base uses stronger hypotheses than the cut classification. [Minimal classification, §§3–4 and Appendix C](https://arxiv.org/abs/1306.0017) · [Second horizon rotation](https://arxiv.org/abs/2608.22509) · [Compact reduction and polar obstruction](supporting_derivations.md#1-integrating-the-intrinsic-horizon-equations) · [Purely magnetic cuts](supporting_derivations.md#87-the-angular-symmetry-at-a-zero-electric-horizon) · [Separable uniqueness theorem](https://arxiv.org/abs/2311.06124)

Here is the local input used throughout the proof. On the inhomogeneous branch, after scaling the affine coordinate to make \(\sigma(0)=1\) at the event, choose \(s=0\) there and use coupling units \(g=1\). Write \(u_i=1/X^i(0)>0\), \(\prod_i u_i=1\), and set
\[
 H(s)=\prod_i(s+u_i),\qquad \sigma=H^{1/3},\qquad
 P(s)=H(s)-\frac m4(s+\tau)^2-\frac{k^2}{m},\qquad E_s=4P/\sigma .
\]
The scalar profiles are \(X^i(s)=\sigma/(s+u_i)\). The electric strength is \(d(s)=|k|/\sigma^2\). The signed electric convention takes \(k>0\). In angular coordinates \((y,z)\), with \(Y=\partial_y\),
\[
 \gamma=\frac{ds^2}{E_s}+G_{ij}\,dy^i dy^j,\qquad
 G=\begin{pmatrix} m\sigma-k^2/\sigma^2 & -k(s+\tau)/\sigma^2\\
             -k(s+\tau)/\sigma^2 &4\sigma/m-(s+\tau)^2/\sigma^2\end{pmatrix},
 \qquad h_{\rm NH}=Y^\flat/\sigma-d\log\sigma .
\]
Here \(m>0\) and \(\det G=E_s\). The smallest two of the three distinct ordered roots of \(P\) enclose the physical interval, where all scalar factors are positive. Simple endpoint roots are smooth axes in the primitive angles on the spherical cover. These constants fix the metric, scalars and Maxwell curvatures in the Gaussian-null near-horizon solution. Each admissible triple of distinct roots and scalar offsets is realized by a regular standard KLR reference. In the homogeneous case write \(h=\sum X^i, u=\sum1/X^i, Y_0=h^2-4u\). The cut Ricci eigenvalues are \(e/2,e/2+Y_0,e/2+Y_0\), where \(e=d^2\) in coupling units. The fiber curvature has magnitude \(d\) and the base curvature is \(e+Y_0\). These parameters and the scalar triple determine the metric and near-horizon fields on the complete cover, including the zero-electric products. [Intrinsic fields and root range](supporting_derivations.md#1-integrating-the-intrinsic-horizon-equations) · [Homogeneous branches](supporting_derivations.md#84-a-rotation-from-the-electric-horizon-field-or-the-topology-alone) · [Global realizations of the interval](supporting_derivations.md#each-retained-root-gives-a-regular-global-ads-model) · [Published STU metrics](https://arxiv.org/abs/0708.3695)

For the global corollary the comparison has three distinct steps. Once the intrinsic parameters are recovered, on the spherical cover the first transverse difference from a radially scaled reference must solve the homogeneous angular equations. At \(e=8\) the equal-field size is \(C=(e+9)/(e-3)=17/5\). The finite gravitational divisor test (214)–(215) has right side 1152 and no positive-degree solutions. The traceless STU test is empty there as well. The sole monopole is a change of radial scale. Induction identifies all stationary Gaussian-null jets. The smooth comparison then gives a model collar, and the causal covering argument forces the standard positive-scale exterior and its angular periods. These are analytic arguments with their proofs in the supporting derivations. The invariant inversion and the sharp competing black holes below require only the intrinsic classification and the regular explicit solutions. [Transverse equations and finite tests](supporting_derivations.md#41-finite-horizon-data-at-every-homogeneous-minimal-size) · [Checking the size](check_homogeneous_sizes.py) · [Smooth continuation](supporting_derivations.md#22-smooth-continuation-from-spherical-horizon-jets) · [Conformal hypotheses](supporting_derivations.md#26-the-supersymmetric-time-flow-at-a-standard-conformal-end) · [Causal covering](supporting_derivations.md#27-global-identification-without-a-compact-spatial-quotient)

The numbering continues the [supporting derivations](supporting_derivations.md). Sections 186–191 give the curvature inverses. Section 192 proves the fixed-direction exterior comparison and constructs its sourced one-rotation collars. Sections 193–194 give the sharp model count and its dependence on the scalar values. Sections 195–197 prove the fixed-measurement dimension bounds. Sections 198–200 give the sharp area inequality, the collar obstruction and the quintic symmetry tests. Sections 201–203 give the integral-area finiteness theorem, the first rational denominator allowing a local exception, and sharp counting bounds over all possible quotient degrees.

## 186. An unmarked spacetime curvature measurement identifies a black hole in both theories

**Theorem 186.** Fix \(g>0\). Take one event on a smooth compact connected supersymmetric future horizon in minimal gauged supergravity or physical STU. Denote the five-dimensional metric by \(g_5\) and set \(T=g^{-2}\operatorname{Ric}_5^\sharp\). Suppose the multiset of its eigenvalues has the form
\[
       (n,n,a,b,b),\qquad n\le a\le b,\qquad n+a+b=-12.                      \tag{1002}
\]
Every minimal horizon satisfies this test at every event. In STU it is **equivalent at any one event to intrinsic minimality of the whole cut**: all three horizon scalars are one and the near-horizon gauge curvatures coincide. The exterior can still carry a traceless deformation at exceptional data. The condition permits coincident eigenvalues in the displayed pattern.

If \(n<a\), compute from spacetime curvature alone
\[
 \Pi_N=\frac{(T-aI)(T-bI)}{(n-a)(n-b)},\quad
 S^{\mu\rho}=(I-\Pi_N)^\mu{}_{\nu} g_5^{\nu\rho},\quad
 r=g^{-2} S^{\mu\rho}S^{\nu\sigma}\mathcal R_{\mu\nu\rho\sigma},             \tag{1003}
\]
with the Riemann convention that AdS has negative sectional curvature. These eigenvalues and this one algebraic contraction determine **every continuous near-horizon parameter on the cover**, as well as the measured orbit in the inhomogeneous case. The same is true at \(n=a\) directly from (1002). Thus, in minimal theory the five-dimensional algebraic Riemann tensor at **any one horizon event**, up to a Lorentz isometry of the tangent space, always suffices. It requires no supplied horizon generator, cut plane, tensor derivative, rotation, matter field, or topological label. The assertion extends to all intrinsically minimal data in STU, with (1002) identifying that class from the measurement itself.

For example, take the following entirely spacetime measurements at one event, in either theory:
\[
    \operatorname{spec}(T)=(-25/2,-25/2,-1/2,1,1),\qquad r\le6.               \tag{1004}
\]
Under the conformal-domain and causal hypotheses of §26 the whole exterior is the Gutowski–Reall black hole with \(gR_0=2/\sqrt5\), in the orientation and electric conventions of the reference. Both rotations, exterior timelikeness and base and Maxwell separability follow. At \(gR_0=2\) there is an analogous test, given below. More generally the same exterior conclusions at the parameters reconstructed here hold with the exceptional sets of §§173,183,185. The local algebraic assertions, the necessity of more than Ricci alone, and the identification of intrinsic STU minimality have proofs independent of the horizon-to-exterior continuation.

### What the five-dimensional Ricci eigenvalues see

Use smooth stationary Gaussian-null coordinates centered on the cut with the event at \(v=r_{\rm aff}=0\). The near-horizon dilation \((v,r_{\rm aff})\mapsto(v/\epsilon,\epsilon r_{\rm aff})\) fixes this event. Its pullbacks converge with all fixed derivatives to the near-horizon fields. Every continuous scalar contraction of finite metric jets at the event is therefore exactly its near-horizon value. In particular this applies to the characteristic polynomial of \(T\), to (1003) for its fixed distinct denominators, and to traces of powers of \(T\). Individual transverse tensor components can change. In the near-horizon metric, the dilation at the event splits the null normal two-plane from the spatial cut. The two null directions have one common Ricci eigenvalue, and the two second fundamental forms of the spatial cut have zero product in its Gauss equation. In particular the tangential Riemann tensor restricts to the intrinsic Riemann tensor. Equivalently, the null second fundamental form of the Killing generator vanishes on the actual horizon.

Here and in the next two paragraphs express squared field strengths in physical units. Put \(u=\sum_i1/X^i\), write \(d\) for the common magnitude of the normal electric coefficient of \(F^i/X^i\), \(B_i=\star_\gamma(\widetilde F^i/X^i)\) for the three magnetic one-forms, and \(B_\Sigma=\sum_i|B_i|^2\). On the limiting horizon the physical STU Einstein equation gives the normal eigenvalue and the three-dimensional spatial Ricci endomorphism as
\[
 \begin{split}
 A_0&=-4g^2u/3-(B_\Sigma-3d^2)/6,\qquad g^2 n=A_0-3d^2/2,\\
 \operatorname{Ric}^{\sharp}_{5,\mathrm{sp}}&=(A_0+B_\Sigma/2)I+
 \tfrac12\sum_i\left[(d\log X^i)^\sharp\otimes d\log X^i-B_i^\sharp\otimes B_i\right].
 \end{split}                                                               \tag{1005}
\]
The normal plane has one timelike direction. Its electric stress has the negative sign in the first row. The spatial magnetic stress of one species is \(|B_i|^2 I-B_i^\sharp\otimes B_i\). These facts, the kinetic coefficient \(Q_{ii}=1/[2(X^i)^2]\) and the scalar potential give (1005) in mostly-plus signature. In particular each spatial eigenvalue is at least \(g^2 n+3d^2/2\). [STU Einstein equation, §2](https://arxiv.org/abs/hep-th/0401129) · [Horizon fields and gauging, §§2,4](https://arxiv.org/abs/0708.3695)

On the principal region of a genuinely varying-scalar cut all scalar gradients are parallel to the interval normal. Their squared norms have strictly positive sum: the functions in (3) have distinct offsets, and the logarithmic derivatives of two distinct factors differ wherever \(dx\ne0\). All \(B_i\) are tangent to the angular orbit by (9). Thus (1005) has a **strictly largest, simple** eigenvalue in the interval-normal direction. The compact classification and smooth polar obstruction in §§1,84,87 leave no varying-scalar zero-electric compact cut. This proves that the two largest eigenvalues in (1002) exclude every principal event on the varying-scalar branch. The argument only needs the torus on the horizon.

On an axis or a homogeneous cut all scalar gradients vanish at the event and all \(B_i\) are on the same line. At an axis this also follows from invariance under the plane rotation fixing the event. On the homogeneous compact branches it is the distinguished fiber line, including on the purely magnetic products. At a principal point with intrinsically minimal matter the three magnetic forms coincide and the same calculation applies. The sorted eigenvalues in these cases satisfy
\[
 g^2a=A_0,\qquad g^2 b=A_0+B_\Sigma/2,\qquad
 n+a+b=-4u,\quad d^2/g^2=2(a-n)/3.                                         \tag{1006}
\]
This includes \(B_\Sigma=0\) and \(d=0\), with the corresponding multiplicities. Since \(X^i>0,\ \prod X^i=1\), equality \(u=3\) is attained only when every scalar is one. At a single event of the interval branch such equality would make the three constants in (3) equal, so the data are minimal everywhere. If the scalars are constant the horizon flux equation in (9), or its homogeneous expression before (937), likewise makes all three field strengths equal. Conversely every intrinsically minimal cut satisfies (1006) with \(u=3\). This proves the recognition test, without reading the electromagnetic field or prescribing exterior minimality.

At \(d>0\), the least eigenvalue on the limiting geometry is strictly separated from the spatial ones. The polynomial in (1003) is exactly the normal projector there, even in the case \(a=b\). Hence \(r=R_\gamma/g^2\) by the Gauss equation and dilation. This also proves (1003) on the original spacetime if its Ricci map has transverse components invisible in its characteristic polynomial: the scalar expression is evaluated by the smooth limit, not by assuming diagonalizability of the physical metric jet. Measuring the ordinary cut scalar instead gives the identical inverse if a cut is already marked. All measurements can be expressed using a finite number of spacetime scalar polynomial invariants and real arithmetic. For example the coefficients of the Ricci characteristic polynomial are traces of its powers, and (1003) expands into contractions of Riemann with powers of that same Ricci map.

### The reconstruction and its equality case

On an intrinsically minimal cut write \(N\) for the magnetic one-form of the minimal classification, normalized by \(F=-\sqrt3( dv\wedge d(r_{\rm aff}d)+\star_\gamma N)/2\) in the near-horizon metric, up to the fixed electric orientation. The normalized STU species each have magnetic norm \(|N|\). By (1006)
\[
  e=d^2/g^2=2(a-n)/3,\qquad \beta^2=|N|^2/g^2=2(b-a)/3,\qquad
  D=(a-n)/6,\quad W=(b-n)/6 .                                                \tag{1007}
\]
For an inhomogeneous cut these are exactly \(D,W\) in (994). The first identity with (994) follows from \(d^2=4g^2\delta/x^4\). For the second use the integrated minimal horizon equation \(|N|^2+d^2=\nu_1 d^{3/2}\). In the notation of Appendix C of the minimal classification, multiplying its expression for \(\nu_1\) by \(\Delta_0^{3/2}\) gives \(4g^2\Delta_0^2/C^2+C^2\alpha_0^2=4g^2s_3\), because \(C^2=4g^2s_1,\ \alpha_0=s_2/(2s_1),\ \Delta_0^2=4g^2\delta\). Substitution of \(d=\Delta_0/x^2\) gives \(d^2+|N|^2=4g^2s_3/x^3\). The equations also hold when \(N\) vanishes at one event. [Minimal first integrals and Appendix C](https://arxiv.org/abs/1306.0017)

At \(n=a\) the compact minimal zero-electric cut is the product covered by \(\mathbb R\times\mathbb H^2\) of §87, with \(|N|=g\). At \(n<a\) define
\[
      V=6W-D-3-r/2,\qquad U=(D+V^2/4)/W,\qquad
      L(z)=z^3-Uz^2+Vz-W .                                                   \tag{1008}
\]
On the inhomogeneous branch this is precisely (994), by the scalar formula (951). The three distinct roots give the scaled parameters and measured orbit as in (996), allowing the measured coordinate one to coincide with either of the two smaller roots. On the homogeneous minimal branch \(\beta=1\) and \(r=3e/2-6\). Equations (1007)–(1008) then give \(L(z)=(z-1)^2(z-W)\), with \(W=(e+1)/4\). Conversely a multiple root is impossible for a regular compact inhomogeneous cut. This test distinguishes every multiplicity, including the triple root at the Nil transition. The homogeneous sphere, Nil or negative-base cover is fixed by \(e\). The inverse specifies the signed electric convention and permits permutations of the two angular axes.

There is a one-sided version. On the inhomogeneous branch the orbit polynomial at the measured event is nonnegative, and (994) gives \(4WP=4(W-D)-(V-2W)^2\). It follows that
\[
       |r-(3e/2+2\beta^2-6)|\le2\beta .                                    \tag{1009}
\]
The homogeneous branch also satisfies this bound. In particular, at matching five-dimensional Ricci eigenvalues of a homogeneous minimal reference one has \(\beta=1\), so \(r\ge3e/2-6\). An observed upper bound at that threshold forces equality, \(V=2W+1\), and the double root in (1008). At (1004) this gives \(e=8\). At the alternate spectrum \((-17/2,-17/2,-5/2,-1,-1)\) and \(r\le0\) it gives \(e=4\). Both sizes satisfy the explicit angular exclusions in §§41,183–184. The smooth collar and causal comparison there apply in the **full STU theory** even when only the intrinsic data have reduced to minimal. The cover results leave any physical quotient unmeasured until this global comparison.

### Why the spacetime Ricci tensor alone is insufficient

For every homogeneous spherical minimal reference \(e>3\) there is a continuum of regular unequal-spin CCLP black holes with the very same algebraic five-dimensional Ricci tensor at a principal horizon point, up to Lorentz isometry. Fix \(D=e/4,\ W=(e+1)/4>1\). Use \(V=2W+1+\epsilon\) in (1008), \(U=(D+V^2/4)/W\). At zero displacement the roots are the homogeneous double root and \(W\). For small \(\epsilon<0\), \(L(1)=[1-(1+\epsilon)^2]/(4W)>0\). Also \(L(0)<0\), \(L((1+W)/2)<0\) by continuity, and \(L\) is monic. This gives a principal physical interval with all three roots positive and distinct and \(D>0\). These are regular global black holes by (950) and the root realization (918)–(921). Different sufficiently small displacements give different models: \(d=2g\sqrt D\) is fixed at the measured event, the lapse strength \(d(x)\) decreases strictly along each individual inhomogeneous interval, and the measured scalar curvature varies strictly with \(\epsilon\).

The five-dimensional minimal Maxwell endomorphism in each example has, on the limiting geometry, eigenvalues of type \((\pm d,\pm i|N|,0)\) times the common normalization \(\sqrt3/2\). Both \(d,|N|\) are positive. Its characteristic polynomial at the actual horizon agrees by dilation and has distinct complex roots. The real electric two-plane is Lorentzian and the magnetic two-plane spacelike: the two nonzero real eigenvectors of the skew map are null and pair nontrivially by nondegeneracy and orthogonality to the other eigenvectors. The Einstein equation makes Ricci scalar on each of these two planes and on the remaining line. Consequently the complete Ricci bilinear forms, including their signatures on the eigenspaces, agree, not just their characteristic polynomials. At \(e=8,\ \epsilon=-1/10\) an exact competitor has \((U,V,W)=(929/225,27/5,9/4)\) and \(r=31/5\), strictly above the limiting value 6. Its cubic has signs \(-,+,-,+\) at \(0,1,13/8,4\).

The checker differentiates the **full regular Gutowski–Reall spacetime metric** at the horizon and obtains exactly the eigenvalues in (1004) and \(r=6\). It recovers two inhomogeneous triples from the five-dimensional metric, also after changing freely chosen higher transverse coefficients so that an actual Riemann component changes. A separate computation on a three-distinct-scalar STU metric reproduces its spacetime Ricci tensor from independent gauge potentials and the scalar gradients, and confirms the strictly largest radial eigenvalue. A December query on algebraic classification, curvature characterization and scalar polynomial invariants of horizons returned zero records. [Exact five-dimensional checks](check_ambient_ricci_inverse.py) · [Original Gutowski–Reall metric, §4](https://arxiv.org/abs/hep-th/0401042) · [Archived arXiv query](../sources/search_ambient_ricci_dec25.xml)


## 187. A sharp spacetime curvature ambiguity at an STU horizon axis

**Theorem 187.** Let \(S\) be a smooth compact connected supersymmetric horizon cut in physical STU with the standard equal gauging. Suppose the **largest eigenvalue of the five-dimensional Ricci endomorphism is repeated** at one event. At that event the five-dimensional algebraic curvature leaves at most two possibilities for the continuous lifted horizon data. If it leaves two, a single additional scalar \(|\nabla_\gamma\mathrm{Ric}_\gamma|^2\) distinguishes them. This scalar itself can be recovered from the spacetime curvature and its first covariant derivative when the electric field is nonzero, without a marked cut or a matter measurement. When the electric field is zero, the five Ricci eigenvalues already suffice. Use the electric and orientation conventions of §186 and allow permutations of the matter species.

The twofold bound is sharp even if **every scalar polynomial contraction of the five-dimensional Riemann tensor with the metric** is measured. Two regular unequal-spin KLR black holes with three distinct scalars have identical values of all these algebraic invariants at a pole. Their near-horizon limits have exactly the same entire Riemann tensor at those events under a linear isometry. Their physical exteriors have different lifted horizon data. The construction and the ambiguity bound concern one event. Section 188 covers the complementary branch with a simple largest Ricci eigenvalue.

### Recovering the scalar potential, polar roots and scalar values

Use dimensionless units \(g=1\), or rescale the spacetime metric by \(g^2\) before using the formulas. By (1005) repeated largest eigenvalue leaves an intrinsically minimal cut, a homogeneous cut, or an axis of a genuinely varying cut. The first alternative is identified and reconstructed by Theorem 186. In the remaining cases the Ricci spectrum is \((n,n,a,b,b)\), \(n\le a\le b\). Equations (1005)–(1006) give
\[
        u=\sum_i1/X^i=-(n+a+b)/4,\qquad e=d^2=2(a-n)/3.                    \tag{1010}
\]
At \(e=0\) the compact cut is a locally homogeneous product by §87. Write \(h=\sum X^i\). The magnetic vectors are \((h-2X^i)Z\) for a unit \(Z\), so \(B_\Sigma=3h^2-8u\) and \(n=-h^2/2\). Thus even there the Ricci spectrum gives \(h,u\) and the three positive roots of \(z^3-hz^2+uz-1\), the unordered matter scalars. The product cut and magnetic fields on its cover follow from the homogeneous solution. In (1010) quintuple coincidence would require vanishing electric field and all three normalized magnetic fields zero, inconsistent with positivity of \(h\).

Suppose \(e>0\). In the near-horizon limit the polynomial projector (1003) gives the three-dimensional spatial subspace. Contract Riemann on that space to obtain the eigenvalues \((v,c,c)\) of the cut Ricci tensor. Use \(v=c\) at complete isotropy. These are invariants of the actual spacetime curvature jet: contract all free indices with the spatial projector before computing traces, as in (1003). Set \(p=LS'\) for the two displaced roots on an axis in (969) and \(p=0\) in the homogeneous case. In both cases the cut data give exactly
\[
       j=hp=3(e/2-v)/2,\qquad w=h^2+p^2=c-e/2+4u .                          \tag{1011}
\]
Consequently \(h^2\) is one of the two roots of \(z^2-wz+j^2\). Take \(h>0,\ p=j/h\) and keep only positive physical scalar triples given by the preceding cubic. If \(p=0\), the data are homogeneous. For \(p\ne0\), the root sum in the displaced coordinate is \(T=[e+(h-p)^2]/4-u\). Recover \(L,S'\) from \(s^2-Ts+p\). Require the regular ordered physical interval at that axis and positivity of all factors there. This reconstructs the reference as in §§172,185. Positive electric strengths, all signs of \(p\), repeated scalars and an isotropic Ricci tensor on the cut are allowed.

For two distinct candidates the unordered pair \(\{h^2,p^2\}\) is interchanged. At an axis the squared cut Ricci derivative from (989) is
\[
             e(p^2-h^2+4u)^2 .
                                                                            \tag{1012}
\]
The value at \((h,p)\) minus the exchanged candidate is \(16ue(p^2-h^2)\ne0\). A homogeneous candidate \(p=0\) has no exchange with positive \(h\). These facts prove the stated upper bound and the inverse.

To see that the derivative in (1012) can be recovered from spacetime alone, again use the near-horizon dilation. In the limiting Gaussian-null metric the submanifold \(v=r_{\rm aff}=0\) is totally geodesic: both derivatives \(\partial_v\gamma\) and \(\partial_{r_{\rm aff}}\gamma\) vanish. Covariant differentiation of tangential tensors along it agrees with the projected ambient covariant differentiation. Project all five slots of \(\nabla\mathcal R\) spatially, contract to get \(\nabla_\gamma\mathrm{Ric}_\gamma\), and take its squared norm. Its contraction has the same value before taking the limit. The spatial projector is separated from the normal eigenvalue for \(e>0\). Thus higher transverse coefficients of the physical spacetime never enter this measurement. The inhomogeneous and homogeneous exterior comparisons at the recovered parameters apply as in §§163,173 with their stated exceptional sets.

### Two different regular black holes with identical algebraic scalar invariants

Take two different positive scalar triples, of product one, with the same reciprocal sum \(u\) and different sums \(h_1,h_2\). At a lower axis prescribe \((h,p)=(h_1,h_2)\) for the first model and \((h,p)=(h_2,h_1)\) for the second. Choose one \(T>2\sqrt{\max(h_1,h_2)}\) large enough for \(e=4(u+T)-(h_1-h_2)^2>0\). Both other roots are distinct and positive, and each scalar factor is positive over the physical interval. Equations (918)–(921) therefore give regular global-AdS KLR black holes for both choices. At their lower axes \(d^2=e\), \(h_{\rm NH}\cdot Z=h-p\) and \(B_i=(h-p-2X^i)Z\). In particular \(B_\Sigma=3(h^2+p^2)-2hp-8u\). All spacetime and cut Ricci eigenvalues agree under the exchange, with their distinguished cut axes matched.

It remains to check the parts of spacetime Riemann independent of those two Ricci tensors. The exact dilation at the event of the near-horizon limit leaves only components with balanced numbers of the two null indices \(v,r\), together with the wholly spatial components. The spatial curvature is determined by the three-dimensional Ricci tensor. In a normalized null frame the other independent blocks are determined by
\[
 \mathcal R_{vrvr}=e+(h-p)^2/4,\qquad
 |(dh_{\rm NH})_{12}|=\sqrt e\,|h+p|,\qquad
 \mathcal R_{vrAB}=\pm(dh_{\rm NH})_{AB}/2 .                                \tag{1013}
\]
Here 1 and 2 span the two-plane normal to the polar circle in the cut. The symmetric part of \(\mathcal R_{vArB}\) follows by tracing spacetime Riemann to its spatial Ricci block and subtracting the cut Ricci tensor. Its antisymmetric part is fixed by \(\mathcal R_{vrAB}\) through the first Bianchi identity. At the axis both Ricci tensors respect the same plane and line. A reflection of a normal spatial axis, if needed, identifies the sign in the two-form.

For the second formula of (1013), in the normalized angular basis of (987) use positive electric magnitude \(k=\sqrt e\) and \(c_0=e/4\). The angular Killing vector \(Y=\partial_y\) of (7) has components \((k,-(h-p))\) in that basis. Indeed before rotation the defining vector is \((k/\sqrt m,\sqrt m(s+\tau)/2)\) and \(Y\) has components \((\sqrt m,0)\). At zero that defining vector is unit and \(m\tau/2=h-p\). Differentiating the collapsing coefficient of \(h_{\rm NH}=Y^\flat/\sigma-d\log\sigma\) at zero gives \(kp+(h-p)\sqrt{c_0}=k(h+p)/2\). Passing to the radial and collapsing angular unit vectors at the axis multiplies its magnitude by two, as after (988). The remaining equalities in (1013) follow by differentiating the Gaussian-null metric, as for (897).

Thus all nonzero Riemann blocks of the two near-horizon limits agree up to a linear isometry. Smooth dilation proves equality of every algebraic scalar polynomial curvature invariant at the two original horizon events, even if some transverse components of the two physical curvature tensors differ. The distinction is witnessed by (1012), and different scalar triples at the invariant lower endpoint already distinguish the two exteriors.

For an exact example take the reciprocals \(1/X^i\) at the two lower axes to be
\[
       (1/2,1,2),\qquad
       (3/4,(33-\sqrt{321})/24,(33+\sqrt{321})/24),\qquad T=5 .
                                                                            \tag{1014}
\]
Here \(u=7/2,\ (h_1,h_2)=(7/2,163/48)\) and \(e=78311/2304\). The verifier transforms the original Gram and Gaussian-null metric to a regular Cartesian two-jet at each axis. All 100 entries of the five-dimensional curvature matrices on bivectors agree exactly. An independent calculation in the published primitive angles gives different limits of the squared cut Ricci derivatives, approximately 5995.7923443974 and 7363.02947878928 in units \(g^6\). The distinction itself follows from the exact nonzero difference in (1012). [Cartesian tensors and independent polar limits](check_stu_polar_spacetime.py) · [Primitive KLR metric](https://arxiv.org/abs/2311.06124)


## 188. One spacetime curvature jet determines every lifted STU horizon

**Theorem 188.** In five-dimensional physical STU gauged supergravity, fix \(g>0\) and a smooth compact connected supersymmetric horizon cut. The Lorentzian metric, its Riemann tensor and its **first covariant derivative of Riemann at any one horizon event** determine the continuous near-horizon solution on the universal cover, up to angular isometry, matter-species permutation and the simultaneous electric and orientation conventions. No cut plane, null generator, electromagnetic measurement, rotational Killing vector or field derivative is supplied. In the inhomogeneous case the measurement also locates the principal orbit or axis containing the event. In minimal theory the undifferentiated five-dimensional Riemann tensor always suffices by §186. For STU, the explicit twins in §187 show why undifferentiated **scalar polynomial curvature invariants** cannot give a universal reconstruction. The twins have the same algebraic Riemann tensor in their near-horizon limits. No assertion about equivalence of their uncontracted physical Riemann tensors is needed.

The open part addressed here is uniqueness from intrinsic data without incoming symmetry assumptions. At a spherical cut the result specifies a single regular CCLP or KLR reference on the cover. For a future horizon and the standard smooth end and globally hyperbolic conformal domain of §26, this reference is the *whole exterior* at the nonexceptional data of §§163,173. In particular, at each fixed triple of normalized inhomogeneous scalar offsets from (957), only countably many admissible third roots can permit a different exterior. At (1004) the whole exterior is determined in both theories without measuring any curvature derivative. Exceptional exteriors, arbitrary angular quotients and the general existence question for nonspherical horizons remain separate global issues.

### Reading tensors in the near-horizon limit

Work with \(g=1\) by using the metric in coupling units. The largest five-dimensional Ricci eigenvalue is repeated on precisely the branches already handled in §§186–187; on the genuinely varying principal region it is simple by (1005). It suffices to treat this last case. The normal Ricci eigenvalue \(n\) is the least, occurs twice, and is separated from the spatial spectrum by at least \(3d^2/2>0\). All statements in this proof about eigenvalues refer to the mixed Ricci map. Let \(\nu\) be either unit vector in its simple largest eigendirection of eigenvalue \(z\). On the limiting geometry this is the radial line of the cut. Write \(O\) for the two-dimensional orbit tangent space inside the spatial three-plane orthogonal to \(\nu\). All products, transposes and norms on \(O\) use its Euclidean metric. Write \(D=\nabla^\gamma\) for the cut connection in this section.

The following quantities are measurable from the stated *spacetime* jet. Use \(R^5_{\rm sp}\) for the restriction of spacetime Ricci to the spatial plane and \(R^\gamma\) for its intrinsic Ricci, obtained by tracing the spatially projected Riemann tensor. Regard their difference as a symmetric endomorphism and denote its orbit block by \(A\), its \(\nu\nu\) component by \(A_{\nu\nu}\). The cut shape operator is \(B(X)=D_X\nu\) on \(O\). It is read from the derivative of the largest Ricci eigenline: for \(X\in O\),
\[
 B(X)=(zI-R^5_O)^{-1}\operatorname{pr}_O
                   [ (\nabla_X\operatorname{Ric}^\sharp_5)\nu ] .             \tag{1015}
\]
Indeed differentiating the eigenvector equation along the cut and projecting onto \(O\) proves the identity. The limiting cut is totally geodesic. The signed unit radial vector is geodesic for the metric (7). Its orthogonal orbit planes are parallel along any radial geodesic, as are their spatial complements. Consequently the orbit-covariant radial derivative \(\dot A=D_\nu A\) is read by projecting \(\nabla_\nu\mathrm{Ric}_5\) and subtracting the orbit block of the corresponding spatial trace of \(\nabla_\nu\mathcal R\). The Riccati equation for parallel level sets gives \(\dot B=-B^2-\mathcal R^\gamma_{\nu\cdot\nu\cdot}\).

Let \(K_N\) be the sectional curvature of the normal Lorentzian two-plane. In normalized complementary null normals let \(\omega\) denote the orbit vector obtained by raising the second slot of the spatial one-form \(2\mathcal R_{vr\nu\cdot}\). Only \(\omega\omega^t\) will be used, so the sign of the normal-plane area form is immaterial. By direct differentiation of the limiting Gaussian-null metric or the curvature of its normal connection, \(\omega=\pm(dh_{\rm NH})(\nu,\cdot)^\sharp\). All these readings are algebraic functions of the metric, \(\mathcal R\) and \(\nabla\mathcal R\).

For clarity about computing them in the actual spacetime, one may select the normal spectral projector as a polynomial in its Ricci map. Choose a polynomial congruent to one modulo \((t-n)^5\) and zero modulo \((t-c)^5\) for every distinct spatial eigenvalue \(c\). Such polynomials exist by ordinary polynomial division at distinct roots. They give the genuine generalized-eigenspace projector independently of any Jordan blocks. The projector onto the largest eigenline is obtained similarly. On the limiting tensor these give the stated orthogonal splitting. The projectors and their subspaces are continuous along a convergent near-horizon dilation: all Ricci eigenvalues are fixed on that orbit of frames. The spatial metric is positive on the range of its projector also before the limit, by continuity and nondegeneracy. All scalar contractions calculated using these projectors, the metric curvature jet and a normal-plane area form taken twice are unchanged in the limit. Equivalently the spatial tensors on the physical jet in any orthonormal spatial frame have the same joint orthogonal orbit as their limiting values. To see the latter choose frames varying continuously near the limit; the changes between them and the dilation of any one physical spatial frame lie in the compact group \(O(3)\). A subsequence converges in that group. The unbounded boosts on the normal plane cancel in its sectional curvature and area-form products. This justifies applying the following invariant calculations directly to an unmarked physical jet.

### Recovering the derivative of the scalar cubic

In (7) let \(Y=\partial_y\) and \(\sigma=H^{1/3}\). Put \(t=\nu(\log\sigma)\), which is nonzero on the open interval, and set \(y=Y/\sigma\) as an orbit vector for this paragraph. The Gaussian-null Einstein geometry or direct Ricci calculation gives the identities
\[
 \begin{split}
 R^5_{\rm sp}-R^\gamma&=D_{(i}(h_{\rm NH})_{j)}-(h_{\rm NH})_i(h_{\rm NH})_j/2
       =-\frac{Y^\flat Y^\flat}{2\sigma^2}-\frac{2}{\sqrt\sigma}D^2\sqrt\sigma,\\
 A&=-yy^t/2-tB,\qquad A_{\nu\nu}=-\dot t-t^2/2,\qquad
 \omega\omega^t=(2B-tI)yy^t(2B-tI).
 \end{split}                                                               \tag{1016}
\]
The middle equality uses \(h_{\rm NH}=Y^\flat/\sigma-d\log\sigma\) and the Killing equation for \(Y\). The Hessian of a radial function on the orbit is its unit radial derivative times \(B\). Also \([\nu,Y]=0\), hence \(D_\nu Y=BY\) and \(d(Y^\flat/\sigma)(\nu,\cdot)^\sharp=(2B-tI)y\). These computations require no knowledge of \(Y\) in taking the measurements.

The eigenvalues \(k_1<k_2\) of \(B\) are distinct. In the normalized Gram form \(G=\sigma I-\sigma^{-2}ww^t\) of (957)–(958), the vector \(w\) is affine and \(\det(w,w')\ne0\) by the positive electric discriminant. In the ordinary basis diagonalizing \(ww^t\) at the measured point, \(G\) is diagonal while \(G'\) has a nonzero off-diagonal term. Thus \(G'\) cannot be a multiple of \(G\), establishing the assertion for the geometric shape operator.

We prove uniqueness of the signed \(t\) for the chosen \(\nu\), including two degeneracies of the inversion. In an orthonormal eigenbasis of \(B\), first suppose \(A_{12}\ne0\). Equate the measured off-diagonal entry in the last identity (1016) to \(-2A_{12}(2k_1-t)(2k_2-t)\). This is a quadratic equation for \(t\). Retain solutions with \(M=-2(A+tB)\) positive of rank one and with the full measured \(\omega\omega^t=(2B-tI)M(2B-tI)\). Here positive of rank one means positive semidefinite and nonzero. Both diagonal entries of \(M\) are positive, because its off-diagonal entry is nonzero. If two values \(t,t'\) survived then \(t+t'=2(k_1+k_2)\). The diagonal equations for the two values, using \(M'=M-2(t'-t)B\), would give
\[
   (k_2-k_1)M_{11}=k_1(2k_2-t)^2,\qquad
   (k_1-k_2)M_{22}=k_2(2k_1-t)^2 .                                         \tag{1017}
\]
The first forces \(k_1>0\) and the second \(k_2<0\), contradicting their order. This does not assume \(B\) invertible or \(\omega\) nonzero.

If \(A_{12}=0\), the nonzero \(Y\) is a principal direction of the shape operator by (1016). In a parallel orbit frame at the event, \(D_\nu y=(B-tI)y\). Thus differentiating (1016) at that event gives \(\dot A_{12}=-t\dot B_{12}\). We claim \(\dot B_{12}\ne0\). In the original angular basis of (7) the ratio of Gram entries is
\[
     \frac{G(Y,\partial_z)}{G(Y,Y)}
                 =-\frac{k(x-x_0)}{mH-k^2} .                                \tag{1018}
\]
Its derivative vanishes precisely when \(Y\) is a principal direction, since \(2B\) is the unit radial derivative of the orbit metric with one index raised. The denominator is positive and \(k\ne0\). The numerator controlling the derivative is \(mH-k^2-m(x-x_0)H'\). At its zero one has \(x-x_0>0\) and its own derivative is \(-m(x-x_0)H''\ne0\), since \(H\) is a product of three positive unit-slope factors. The same simple zero holds in proper radial distance. More explicitly use the orthonormal frame along the interval given by normalizing \(Y\) and the orthogonal part of \(\partial_z\). The mixed entry of \(B\) is a smooth nonzero factor times the derivative of (1018). At the event this frame is parallel in the radial direction, because \(D_\nu Y=BY\) is collinear with \(Y\); the other unit frame vector is then also parallel there. This proves \(\dot B_{12}\ne0\), so the data give \(t=-\dot A_{12}/\dot B_{12}\). This step includes the case in which the other shape eigenvalue is zero. It uses only the first curvature derivative for \(\dot A\), since \(\dot B\) has already been read from undifferentiated cut curvature. [Degenerate and nonsingular shape tests](check_stu_spacetime_jet.py)

### Determining the fields and the orbit roots

Choose the sign of \(\nu\) so that the recovered \(t>0\). Normalize the affine coordinate at the event as in (898), with \(s=0,\ \sigma(0)=1,\ H(s)=1+hs+us^2+s^3\), \(h=\sum X^i\), \(u=\sum1/X^i\). Let \(p_0=P(0)>0\). The remaining unknowns are computed explicitly:
\[
 \begin{split}
 M&=-2(A+tB),\qquad d^2=-K_N-(t^2+\operatorname{tr}M)/4,\qquad
 m=d^2+\operatorname{tr}M,\\
 q&=\tfrac38(5t^2/2-t\operatorname{tr}B-A_{\nu\nu}),\qquad
 u=(6t^2-3d^2-4n-2z)/8-q,\\
 p_0&=q/u,\qquad h=3t/(2\sqrt{p_0}),\qquad
 m\tau=2h(1-p_0/3)-2\sqrt{p_0}\operatorname{tr}B .
 \end{split}                                                               \tag{1019}
\]
To verify the first row use \(K_N=-d^2-|h_{\rm NH}|^2/4\) from (897) and \(|Y|^2=m-d^2\) at \(\sigma=1\). In the unit radial variable \(\dot s=2\sqrt{p_0}\) at the event, and \(\ddot s=\dot s\operatorname{tr}B\) since \(\dot s^2=4\det G\) in the normalized angular basis. The logarithmic derivative of \(\sigma\) with respect to \(s\) is \(h/3\), and its second logarithmic derivative is \(-(h^2-2u)/3\) at zero. Hence \(t^2=4p_0h^2/9\) and \(\dot t=-3t^2+8p_0u/3+t\operatorname{tr}B\). This proves \(q=p_0u\) in (1019).

The sum of the squared physical scalar gradients is \(4p_0\sum_i(h/3-X^i)^2=6t^2-8p_0u\). Equation (1005) gives \(n=-4u/3-B_\Sigma/6-d^2\), and the radial eigenvalue obeys \(2(z-n)=3d^2+B_\Sigma+6t^2-8p_0u\). Eliminating \(B_\Sigma\) proves the formula for \(u\). Finally \(P(s)=H(s)-m(s+\tau)^2/4-d^2/m\). Differentiating \(\dot s^2=4P/\sigma\) in \(s\) and using \(\ddot s=\dot s\operatorname{tr}B\) gives the last equation of (1019). Every division is by a nonzero physical quantity.

The positive roots of \(X^3-hX^2+uX-1\) are the scalar values. Their reciprocals, the cubic \(P\), and the normalized event \(s=0\) supply the entire lifted intrinsic solution by (898)–(901). For locally spherical data (918)–(921) give the unique regular global-AdS reference with these continuous parameters. The angular equations and smooth causal continuation impose the separate restrictions on when the actual exterior must equal this reference. The proof of the local inverse reaches no conclusion about completion to the AdS boundary for the exceptional cases.

The exact verifier takes **third derivatives of the five-dimensional metric** and reconstructs all six outputs \((h,u,m,\tau,d^2,p_0)\) with either radial orientation. The four cases include two equal and three distinct scalar values, opposite signs of the shape determinant, a principal-direction event with two nonzero shape curvatures, and a principal-direction event with one zero curvature. In the last case the outputs are \((111/10,111/10,24642/175,5/111,12321/175,3/7)\). No numerical matrix-rank threshold enters the derivation or these four checks. [Independent metric-jet computation, degeneracy tests and coefficient checks](check_stu_spacetime_jet.py) · [Published near-horizon fields](https://arxiv.org/abs/0708.3695) · [Fixed-profile exterior comparison](supporting_derivations.md#173-exterior-uniqueness-at-every-fixed-normalized-electric-profile)

## 189. Exactly what scalar polynomial curvature invariants determine at the horizon

**Theorem 189.** Consider two horizon events in the same theory at the same coupling, with the compactness and smoothness hypotheses above. Write \(k=0\) in minimal theory and \(k=1\) in physical STU. The following statements are equivalent.

1. All complete metric contractions of products of the five-dimensional curvature tensors \(\mathcal R,\ldots,\nabla^k\mathcal R\) agree at the two events.
2. The lifted continuous near-horizon data agree, including the measured orbit, up to angular isometry, matter-species permutation and the electric and orientation conventions of Theorem 188.
3. All such scalar polynomial curvature invariants agree through **every** finite derivative order at those events.

A finite set of contractions suffices in statement 1. The differential order one in STU is sharp, even among standard global-AdS black holes, by (1014). Thus these scalar observations completely recover the horizon data needed for the exterior comparison. They also give a precise obstruction to a purely local approach to the remaining problem: if two regular exteriors can complete the same horizon data, increasing the derivative order of *scalar polynomial measurements at the horizon* cannot distinguish them.

### Constructive reduction to scalar polynomial measurements

In minimal theory the eigenvalues in (1002) are obtained from traces of powers of the Ricci map through degree five. The polynomial projector in (1003) shows that the extra number \(r\) is a combination of scalar polynomial contractions with coefficients depending only on those eigenvalues. Equations (1007)–(1008) complete the reconstruction. On the STU branches with repeated largest Ricci eigenvalue the same reasoning applies to the projected cut Ricci eigenvalues and to the squared norm in (1012). The zero-electric case uses only the spacetime Ricci eigenvalues.

On the remaining principal branch the order-one curvature contractions already permit a consistent choice of radial sign. Indeed, give the projected spatial metric the contravariant tensor \(Q^{ab}\), obtained by raising the second index of its projector as in (1003). At the near-horizon event the spatial vector
\[
             v^a=-Q^{ab}Q^{ik}Q^{jl}\nabla_b\mathcal R_{ijkl}                \tag{1020}
\]
is the negative gradient of the cut scalar curvature, since the limiting cut is totally geodesic. This points in the direction of increasing affine coordinate and is nowhere zero between the two axes by the strict curvature derivative in (958)–(959). Thus \(\nu=v/|v|\) is a covariant algebraic expression in the measured jets and their eigenvalues. Alternatively, on a rank-one eigenline, products of any two expressions linear in a unit eigenvector use only its projector. A list of scalar expressions odd in that unit vector is recovered, up to simultaneous sign, from their pairwise products. The final output (1019) is invariant under this change of choice before orienting \(t>0\). [Strict nonvanishing of the gradient](supporting_derivations.md#scalar-curvature-on-the-physical-interval)

The orbit endomorphisms \(A,B,\dot A,\dot B,W_0=\omega\omega^t\) now use tensor products, contractions, and inverses with positive spectral gaps. An inverse on either of the two finite-dimensional blocks can be expressed by its characteristic polynomial there. The squared normal area form in \(W_0\) is a difference of products of two normal projectors, up to the Lorentz sign. Let \(L_i\) be the two spectral projectors of \(B\) in the orbit plane, obtained from its trace, determinant and distinct ordered eigenvalues. For symmetric endomorphisms \(F,J\) of that plane,
\[
    \operatorname{tr}(L_1 F L_2 J)=F_{12}J_{12},\qquad
    \det(2B-tI)=-\frac{\operatorname{tr}(L_1 W_0 L_2 A)}
                              {2\operatorname{tr}(L_1 A L_2 A)}
                         \quad(A_{12}\ne0).                                  \tag{1021}
\]
The first identity follows in any orthonormal eigenbasis. The second follows from (1016). The two candidate roots are filtered using the trace and determinant of \(M\), and the squared norm of the difference of the two sides of the last equation of (1016). At \(A_{12}=0\) the formula \(-\dot A_{12}/\dot B_{12}\) instead uses (1021)'s first identity with \((F,J)=(\dot A,\dot B)\) and \((\dot B,\dot B)\). All these tests use ordinary scalar contractions and real arithmetic. The positivity used for the norm test is on the orbit plane. This proves implication 1 to 2 by the actual inversions (1010)–(1019), including the aligned degeneracy. The formulas involve only a finite list of operations on bounded-size tensors. Expanding the polynomial projectors and clearing their nonzero scalar denominators requires finitely many underlying scalar polynomial contractions. There are finitely many eigenvalue multiplicity cases.

For 2 to 3, pull back both metrics by their near-horizon dilations fixing the two events. Every fully contracted scalar is invariant under each pullback. Smooth convergence of the Gaussian-null coefficients gives convergence of any prescribed finite curvature jet to the jet of the lifted near-horizon solution. The corresponding scalar polynomial therefore has the same value as on that limit. Equality of those lifted metrics at the corresponding marked geometries gives equality of all the polynomials, order by order. Implication 3 to 1 is immediate. No conclusion about equality of uncontracted transverse jets of the actual metrics follows from this dilation argument.

### A local obstruction and a check without a marked frame

The full Gutowski–Reall black hole and its exact near-horizon solution give an example of the distinction between scalar measurements and extension beyond the horizon. At every horizon event all the scalar invariants in statement 3 agree. On the homogeneous near-horizon solution the spacetime scalar curvature is constant: dilation, stationary invariance and transitivity on the cut give constancy on its outer collar. On the full \(g=1, R_0=2/\sqrt5\) black hole the derivative of that ambient scalar in the regular areal-radius coordinate of the original solution, evaluated at \(R=R_0\), is \(19\sqrt5/2\). The corresponding derivative on the exact near-horizon geometry is zero. Thus the two metrics are already inequivalent on any collar. The first has the required round AdS end. The exact near-horizon solution illustrates a local ambiguity, with no claim of a second admissible global completion. The nonmodel supersymmetric one-rotation collars in the supporting derivations give a related local obstruction to recovering both spacetime rotations from the scalar data alone. [Original regular GR metric, §4](https://arxiv.org/abs/hep-th/0401042) · [One-rotation collars](supporting_derivations.md#49-a-convergent-one-rotation-stu-horizon-collar)

An independent adversarial calculation supplies only the raw five-dimensional metric, Riemann tensor and its covariant derivative to a frame-independent reconstruction. It changes the otherwise unrestricted transverse Taylor coefficients and applies twelve nonsingular basis changes mixing all five directions in two STU examples. One example has a zero shape eigenvalue. Extracting the normal eigenvalue from the trace of its generalized eigenspace is essential: a timelike diagonal component of a block with a nilpotent part varies under a boost. The largest observed relative-to-\(1+|\text{target}|\) error among the six recovered parameters was below \(4\times10^{-9}\) in double precision. The exact symbolic tests in §188 check the hard degeneracies independently. The same verifier evaluates six curvature contractions on the full GR metric and its near-horizon limit, and independently differentiates the full metric for the two distinct areal-radius derivatives above. These numerical comparisons check the implementation. The equivalence and the sharp derivative orders follow from the finite algebraic reconstruction and dilation. [Trace reductions, raw-frame reconstruction and GR comparison](check_horizon_scalar_invariants.py)


## 190. An algebraic inverse on every principal STU orbit and its sharpness

**Theorem 190.** Fix the coupling and a smooth compact connected supersymmetric horizon cut in physical STU. Order the five eigenvalues of the dimensionless spacetime Ricci endomorphism at the measured event as
\[
                          n,n,a,b,z,\qquad n\le a\le b\le z .
\]
The spectrum gives the scalar potential parameter \(u=\sum_i1/X^i\), the squared electric strength \(e\), the total squared magnetic field \(B_\Sigma\) of (1005), and the sum of squared scalar gradients on the cut. If \(e>0\), two further **algebraic** readings suffice on every principal orbit. They are the sectional curvature of the normal Ricci two-plane and the squared norm of its curvature two-form on the spatial three-plane. They determine the lifted near-horizon solution and the measured orbit, even if the rotational directions, the horizon generator and all matter fields are unmarked. All readings can be computed from finitely many scalar polynomial contractions of the undifferentiated five-dimensional Riemann tensor. At a homogeneous horizon they give a unique answer as well. With the same measurements the only possible twofold ambiguity lies at an axis of a nonminimal inhomogeneous horizon. It is exactly the feasible exchange of (1011), and one spatial contraction of \(\nabla\mathcal R\) as in (1012) always resolves it.

Beyond the Ricci spectrum the count of **two further continuous real scalar readings on principal orbits is optimal**. There exists a circle of pairwise inequivalent regular, global-AdS KLR black holes with three distinct scalar values, marked at principal events having exactly the same five Ricci eigenvalues. Every single continuous real measurement takes an equal value on at least two members. This lower bound concerns a fixed measurement prescription and does not depend on its differential order.

### Quantities read from the Ricci spectrum

Use the metric in coupling units \(g=1\). In the affine coordinate of (898) write \(h=\sum_i X^i\), \(p=P(0)\) and \(q=m\tau/2\). Take \(p=0\) on the homogeneous branch. Reserve \(h_{\rm NH}\) for the Gaussian-null one-form. At a principal event set \(Y=\partial_y\), \(T=k\partial_z-\tau\partial_y\). At a polar event take their limiting values. At a homogeneous event take \(Y=hZ,\ T=-2Z\) for the distinguished unit vector \(Z\). From (8)–(9) and (900) one has
\[
 \begin{split}
 &0\le p<1,\qquad |Y|^2=m-e,\qquad Y\cdot T=-2q,\qquad |T|^2=4(1-p),\
 &|Y\wedge T|^2=4ep,\qquad B_i^\sharp=Y+X^i T,\qquad
 j=p(h^2/3-u),\qquad \sum_i |d\log X^i|^2=8j .
 \end{split}                                                               \tag{1022}
\]
For the last identity the scalar derivative in the unit affine direction is \(2\sqrt p(h/3-X^i)\). The quantities referring to angular coordinates in (1022) are only used to prove the inverse. The measured data are scalars. On a homogeneous horizon the relations concerning \(m,q\) use the continuous double-root parametrization, \(m=e+h^2,\ q=h\). The homogeneous magnetic product is included at \(e=0\).

Put \(A_0=n+3e/2\). The eigenvalues of the magnetic quadratic form \(\sum_i B_i\otimes B_i\) on the orbit plane have sum \(B_\Sigma\) and product \(24ej\). To see the product, factor the form using the columns \(Y,T\). Its coefficient matrix has first row \((3,h)\) and second row \((h,h^2-2u)\). Its determinant is \(6(h^2/3-u)\), which multiplies the squared area in (1022). By (1005), \(a-A_0,b-A_0\) are the two half-eigenvalues of this form in reverse order, as an unordered pair. The radial direction has eigenvalue \(z=A_0+B_\Sigma/2+4j\). At an axis, on a homogeneous cut or in the equal-field case the repeated largest eigenvalue permits these same identities with \(j=0\). This follows directly from the rank-one magnetic form, including its zero limit.

Writing \(\alpha=A_0-n\) gives \((a-n-\alpha)(b-n-\alpha)=6ej=\alpha(z-a-b+A_0)\). The quadratic and linear terms in \(\alpha\) on the two sides cancel except for \((z-n)\alpha\). Substituting the trace into (1005) now gives the four readouts
\[
 e=\frac{2(a-n)(b-n)}{3(z-n)},\qquad u=-\frac{n+a+b}{4},\qquad
 B_\Sigma=2(a+b-2A_0),\qquad j=\frac{z-a-b+A_0}{4}.                       \tag{1023}
\]
The denominator \(z-n\) is positive. Otherwise (1005) would require zero electric field, zero magnetic fields and constant scalars. The compact zero-electric products have \(B_i=(h-2X^i)Z\), and three such fields cannot all vanish since \(\sum X^i=h>0\). For \(e=0\) equation (1010) gives \(h=\sqrt{-2n}\) and the inverse is complete.

### Two algebraic contractions

For \(e>0\) the least eigenvalue is separated from the three spacelike ones. The projector onto its generalized eigenspace in the *actual* metric can be computed without diagonalizability. For the Ricci map \(L\) let \(C(t)=(t-a)(t-b)(t-z)\). Then
\[
 P_N=\frac{C(L)}{C(n)}
      \left[I-\frac{C'(n)}{C(n)}(L-nI)\right],\qquad
 N^{ab}=(P_N)^a{}_c g_5^{cb},\qquad Q^{ab}=g_5^{ab}-N^{ab}.                \tag{1024}
\]
The polynomial equals one modulo \((t-n)^2\) and zero modulo \(C(t)\). This proves the projector formula by Cayley–Hamilton. Orthogonality follows from self-adjointness. Smooth dilation gives the Lorentz and Euclidean signatures of its range and complement. In particular, if the shorter polynomial in (1003) has a nilpotent remainder in the actual metric, its scalar contraction there still equals the result of using (1024), by the same dilation.

Define two real scalar readings, with all indices five-dimensional,
\[
 K_N=\tfrac12N^{ac}N^{bd}\mathcal R_{abcd},\qquad
 J=-N^{ac}N^{bd}Q^{ik}Q^{jl}\mathcal R_{abij}\mathcal R_{cdkl},\qquad
 D=-4(K_N+e).                                                               \tag{1025}
\]
In the near-horizon limit \(D=|h_{\rm NH}|^2\) by (897), and \(J=|dh_{\rm NH}|^2\) with the two-form norm \(|F|^2=F_{ij}F^{ij}/2\). Indeed \(2\mathcal R_{vr ij}=\pm(dh_{\rm NH})_{ij}\) in a normalized null frame. The two copies of the Lorentzian area form contract to \(-(N^{ac}N^{bd}-N^{ad}N^{bc})\), giving the sign in (1025). These scalars are unchanged by near-horizon dilation in the original metric. Traces of powers of Ricci give its unordered roots, and expansion of (1024) shows that a finite set of polynomial scalar contractions supplies (1025).

Write \(t=2\sqrt p\,h/3\). The three identities needed from the Gaussian-null fields are
\[
 D=|Y|^2+t^2,\qquad J/e=|Y+hT|^2,\qquad
 B_\Sigma=3|Y|^2-4hq+4(1-p)(h^2-2u).                                      \tag{1026}
\]
For the middle identity, use the intrinsic spinor equation \(\star dh_{\rm NH}=d\alpha+\alpha(h_{\rm NH}-6\Phi Z)\), where here \(\alpha\) is the signed electric field, \(\alpha^2=e\) at the event. In the normalization (900), \(d\alpha/\alpha=2\Phi P^\flat\), \(h_{\rm NH}=Y^\flat+\Phi P^\flat\), \(2Z=P-T\) and \(3\Phi=h\). This gives \(\star dh_{\rm NH}/\alpha=(Y+hT)^\flat\) in that orientation. It can also be checked by differentiating the metric one-form in (8) on the principal interval. In fact \(dh_{\rm NH}(\nu,\cdot)\) pairs with \((Y,T)\) as \((2\sqrt p\,eh,-2\sqrt p\,e)\) for the increasing unit affine normal \(\nu\). Inverting the two-vector Gram matrix in (1022) gives precisely the stated squared norm. Continuity treats both axes. On a homogeneous horizon \(d\alpha=0\), \(h_{\rm NH}=h Z\) gives the same result. [Horizon flux and curl equations](https://arxiv.org/abs/2608.22509) · [Original affine horizon metric](https://arxiv.org/abs/0708.3695)

Subtracting the last two relations in (1026) gives \(J/e-B_\Sigma=-2|Y|^2+8(1-p)u\). Since \(t^2=4(pu+j)/3\),
\[
             p=\frac{3}{16u}\left(B_\Sigma-J/e-2D+8u+8j/3\right).           \tag{1027}
\]
This scalar directly detects a principal orbit of a nonhomogeneous cut, including an intrinsically minimal one. In particular at such an orbit there is no ambiguity:
\[
 \begin{split}
 h&=\sqrt{3(u+j/p)},\qquad y_2=D-4ph^2/9,\qquad m=e+y_2,\\
 q&=\frac{3y_2+4(1-p)(h^2-2u)-B_\Sigma}{4h},\qquad \tau=2q/m .
 \end{split}                                                               \tag{1028}
\]
The positive roots of \(Z^3-hZ^2+uZ-1\) are the measured scalar values. Their reciprocals, \(m,\tau,e\) and (898) determine the near-horizon fields throughout the lifted interval. This proof uses neither a simple *orbital* eigenvalue nor a nonsingular shape operator.

If \(p=0\), let \(b_0=P'(0)\) at an axis, and put \(b_0=0\) on the homogeneous branch. Then \(q=h-b_0\), \(D=(h-b_0)^2\), and
\[
          hb_0=(B_\Sigma-3D+8u)/4,\qquad h^2+b_0^2=D+2hb_0 .               \tag{1029}
\]
These are exactly the data in (1011). At \(b_0=0\) only the homogeneous candidate is regular. At a genuine axis the two possibilities come from exchanging \(h\) and \(|b_0|\), with the sign of their product fixed, and then checking the positive scalar roots and the physical orbit interval. Both feasible candidates give identical values of every undifferentiated scalar curvature invariant. Indeed their cut and spacetime Ricci blocks agree and (1013) agrees, up to reflection in the polar plane, since it involves only \((h-b_0)^2\) and \((h+b_0)^2\). The balanced Riemann blocks listed in §187 exhaust the limiting tensors. The squared derivative (1012) separates the two candidates whenever they are distinct. The pair (1014) supplies a physical example.

### Why one further scalar cannot always suffice

Fix \(e>0, u>3, j>0\), and vary \(p\) and \(q\) while setting \(h=\sqrt{3(u+j/p)}\). Define \(v=p/(1-p)\) and \(w=q-2h(1-p)/3\). Using \(m(1-p)=e+q^2\) in (1026) gives
\[
               B_\Sigma=3(1+v)w^2+3ev+8j/v,\qquad v>0.                     \tag{1030}
\]
Conversely \((v,w)\) determines \(p,h,q,m,\tau\) at these fixed \(e,u,j\). Equation (1005), the trace and determinant used in (1023), then show that every point at any fixed \(B_\Sigma\) has the same Ricci spectrum. At its unique minimum in (1030), \(v_*=\sqrt{8j/(3e)}\), \(w=0\). Each strictly larger level is a smooth embedded circle. For example set \(b=B_\Sigma\), \(d=\sqrt{b^2-96ej}\) and use
\[
          v=\frac{b+d\cos\theta}{6e},\qquad
          w=\frac{d\sin\theta}{6\sqrt{ev(1+v)}} .                            \tag{1031}
\]
These circles shrink uniformly to the minimum as \(d\downarrow0\).

To exhibit a *physical* circle, start at
\[
 (1/X^1,1/X^2,1/X^3)=(1/2,1,2),\quad p=1/25,\quad e=896/25,\quad
 j=7/300,\quad q=56/25,\quad m=1064/25 .                                   \tag{1032}
\]
Here \(u=h=7/2,\ v_*=1/24,\ B_{\Sigma,*}=224/25\). The orbit cubic is
\(P(s)=p+(h-q)s+(u-m/4)s^2+s^3\). It is strictly negative at \(-1/2\), positive at zero, and has \(P(1)=-121/25\). Being monic, it has three distinct ordered roots, and the physical interval between the first two lies entirely where the affine scalar factors are positive. The positive scalar roots are also simple. These are strict open conditions, so every point on every sufficiently small circle (1031) is regular. In particular \(P(-\min_i1/X^i)<0\), the three scalar roots remain positive, and the roots bracketing the measured point stay distinct. Translating the first root to zero and applying the primitive period and regularity formulas (918)–(921) gives an actual KLR black hole with smooth future horizon and standard round global-AdS end at every point. [Regular global realization](supporting_derivations.md#each-retained-root-gives-a-regular-global-ads-model) · [KLR solution](https://arxiv.org/abs/hep-th/0601156)

The two measurements (1025) distinguish the marked data on this circle by the inverse just proved. Moreover the electric strength \(e/\sigma(s)^4\) is strictly decreasing along each member's interval since \(H'(s)>0\) there. Thus one member cannot occur twice with different event orbits at the same electric strength. The circle consists of inequivalent black holes up to the stated field permutations and angular isometries. The coefficients of their fields depend smoothly on the circle, with the three scalar roots ordered. A continuous injection of a circle into the real line is impossible: its image would be a compact interval, and deleting an interior point disconnects that interval while deleting one circle point leaves a connected set. This proves the sharp lower bound, including for a single continuous real measurement involving higher jets of these explicit exteriors.

The verifier computes (1025) from the complete raw five-dimensional curvature form on bivectors. It uses an exact rational change of all five axes and changes higher transverse metric coefficients so the normal Ricci block has a nonzero nilpotent part. It also tests the repeated orbital eigenvalue at (1032), a zero shape eigenvalue, two equal scalar species, three equal species, both types of polar root, and the original full Gutowski–Reall spacetime. The circle is proved by (1030)–(1032) and open regularity. A separate numerical evaluation on it solves both cubics and recomputes the Ricci spectrum using the three magnetic vectors and scalar gradients. [Exact and numerical checks](check_stu_algebraic_orbits.py)


## 191. The full algebraic Riemann tensor distinguishes all regular KLR black holes

**Theorem 191.** Within the regular global-AdS CCLP and KLR families, at fixed theory and coupling, the Lorentzian metric and its undifferentiated Riemann tensor at **any one horizon event** determine the black hole and its measured orbit, up to the identifications in Theorem 188. At a nonminimal STU axis the normal Ricci block of the completed KLR spacetime has a nonzero nilpotent part. A scalar defined on that algebraic stratum by (1033) distinguishes every distinct pair surviving the polynomial measurements in §190. In particular the two black holes (1014) have inequivalent full spacetime Riemann tensors at their lower axes, although all scalar polynomial contractions of those tensors agree there. This conclusion uses the full physical KLR metric at the axis. Its explicit value need not hold for a hypothetical exterior with different first transverse data.

### An intrinsic reading of the physical tensor

Work in coupling units. Only an ambiguous inhomogeneous axis needs an additional calculation. By §§187,190 its spacetime Ricci spectrum is \((n,n,a,b,b)\) with \(a-n=3e/2>0\) and \(b>a\). Indeed the three magnetic components \((h-b_0-2X^i)Z\) cannot all vanish when the species are not all equal. At the axis the repeated spatial eigenspace is the rotating polar plane. Its orthogonal complement \(E\) is tangent to the three-dimensional fixed set of the collapsing circle. The latter is totally geodesic since geodesics with fixed initial data are fixed by its isometries. Let \(R^E\) denote the Ricci bilinear form obtained by tracing the restriction of spacetime Riemann to \(E\). It is the Ricci tensor of this three-dimensional metric at the point.

Within \(E\), let \(t'\) be either unit vector on the simple \(a\)-eigenline of the actual Ricci tensor. Its orthogonal complement in \(E\) is the Lorentzian generalized \(n\)-eigenspace. We will prove that this plane has a single null *eigenline*. Take any nonzero \(l'\) on the other null line of the same plane. Define
\[
       \mathcal C=\frac{[R^E(l',t')]^2}{\operatorname{Ric}_5(l',l')}.          \tag{1033}
\]
Sign and normalization cancel. Both subspaces, the null lines and the two traces are determined solely by the unmarked Lorentz orbit of spacetime Riemann. The denominator will be strictly positive. The definition involves choosing the line opposite a nonzero Ricci Jordan direction. It has no continuous extension from the physical tensor to its boost limit by this formula.

### Computing the reading using the complete black hole

Put the measured pole at affine coordinate zero and let \(L,S\) be its two other orbit roots. Here \(S>\max(0,L)\), \(L>0\) at a lower pole and \(L<0\) at an upper pole. Write \(b_0=LS,\ M=u+L+S,\ k=(h-b_0)/2\). The electric square is \(e=4(M-k^2)>0\). The coordinate \(s\) in the next calculation is an **exterior radial coordinate** along the fixed set. Let \(U_i=1/X^i\) at the pole and \(\sigma(s)=\prod_i(s+U_i)^{1/3}\), so \(\sigma'(0)=h/3\).

For a check starting in the published coordinates use Appendix B of the separable STU paper. Label the angles so the pole has \(\vartheta=0\), allow either order of the two spins, and put \(a=S/M,\ b=(S-L)/M,\ K_i=3(U_i-u/3)/M\). The published squared radial variable is \(s/M\); take \(\phi^2=bM\chi\) on the fixed set. Its angular one-form \(d\psi+\cos\vartheta\,d\phi\) restricts to \(2M\,d\chi\). Along the axis, the lapse is \(s/\sigma\), the scalar profiles are \(X^i(s)=\sigma/(U_i+s)\), and the physical angular metric and time cross term are
\[
 \begin{split}
 V(s)&=s^2+(u+L)s+k,\qquad
 C(s)=g_{\chi\chi}=\sigma(M+s)-V(s)^2/\sigma^2,\\
 A(s)&=g_{t\chi}=-sV(s)/\sigma^2,\qquad
 g_{ss}=\sigma/[4s^2(M+s)],\quad g_{tt}=-s^2/\sigma^2 .
 \end{split}                                                                \tag{1034}
\]
Indeed \(\Delta_2=u/M\) there, \(c_1=(3h-u^2)/M^2\), and \(-M^2\Delta_3/6=k\) follows from \(M-u=L+S\). These give \(s\omega_\chi=V(s)\) directly. Up to constants the gauge potential components along \(t,\chi\) are \(s/(s+U_i),\ V(s)/(s+U_i)-s\). The fixed-set functions are smooth in ingoing coordinates: the radial change in time and angle can set \(g_{ss}=g_{s\chi}=0\), retaining \(A,C,g_{tt}\). The resulting positive \(g_{vs}\) satisfies \(g_{vs}^2=g_{ss}^{\rm old}(-g_{tt}+A^2/C)=1/(4C)\). Thus \(d/d\lambda=2\sqrt C\,d/ds\) is the affine radial derivative and \(C(0)=e/4\). This transformation in the fixed set suffices for the tensor computation, since its geodesics are spacetime geodesics. [Full KLR metric and fields, Appendix B](https://arxiv.org/abs/2311.06124) · [Original regular future extension](https://arxiv.org/abs/hep-th/0601156)

At the event take the null vectors \(K=\partial_v, l=\partial_\lambda\) with \(K\cdot l=1\) and the unit fiber vector \(t=\partial_\chi/\sqrt{C(0)}\). Write \(d=\sqrt e\). The three normalized Maxwell fields have \(F^i(l,K)/X^i=d\), and their \(l,t\) entries and scalar derivatives are
\[
 b_i=F^i(l,t)/X^i=2(u+L-k X^i-U_i),\qquad
 c_i=d\log X^i(l)=d(h/3-X^i).                                               \tag{1035}
\]
Here \(d\log X^i(l)\) on the left denotes the differential. Components with a single polar-plane index vanish by rotation invariance. For the physical STU Einstein tensor in (1005)'s normalization, \(\operatorname{Ric}_5(l,l)=\sum_i(b_i^2+c_i^2)/2\), \(\operatorname{Ric}_5(l,t)=-d\sum_i b_i/2\), and \(\operatorname{Ric}_5(K,l)=n\). Set \(\bar b=\sum_i b_i/3\), \(\beta=-\bar b/d\). Then \(t'=t+\beta K\) is the \(a\)-eigenvector and \(l'=l-\beta t-\beta^2K/2\) is its orthogonal null complement paired with \(K\). Consequently
\[
 \begin{split}
 \mu:=\operatorname{Ric}_5(l',l')
   &=\tfrac12\sum_i[(b_i-\bar b)^2+c_i^2]\\
   &=4\{M(h^2/3-u)+k(3-hu/3)+u^2/3-h\}>0 .                                \tag{1036}
 \end{split}
\]
At a nonminimal pole at least one \(c_i\ne0\). This gives the asserted nonzero nilpotent part, single null eigenline \(\mathbb RK\), and allowed choice of \(l'\) in (1033). The three sums used to expand (1036) are the variances \(2(h^2/3-u),\ 2(u^2/3-h)\) and the centered cross product \(3-hu/3\).

One short three-dimensional curvature calculation completes the formula. In the ingoing metric \(2dv\,d\lambda-f^2dv^2+2A\,dv\,d\chi+C\,d\chi^2\), let dots denote \(\lambda\)-derivatives. At the pole direct Christoffel contraction gives
\[
 R^E(t,t)-R^E(K,l)=e,\qquad
 R^E(l,t)=\frac{2C\ddot A-\dot A\dot C}{4C^{3/2}}=d A''(0).                \tag{1037}
\]
The double prime on the right is in \(s\). For example \(R^E(t,t)=-\dot A^2/(2C)\) and \(R^E(K,l)=-\dot A^2/(2C)-\dot f^2\). Because \(R^E(K,K)=R^E(K,t)=0\), (1034)–(1037) give
\[
       R^E(l',t')=d A''(0)-\beta e=\tfrac{2d}{3}(hk-u),\qquad
       \mathcal C=\frac{4e(hk-u)^2}{9\mu}.                                  \tag{1038}
\]
In particular the choice of the other endpoint \(L\) has cancelled except through \(M\).

### Every feasible polar exchange is separated

Suppose the two candidates have scalar sums \(x>y\), common reciprocal sum \(u\) and common \(e\). Their signed root products are respectively \(\epsilon y\) and \(\epsilon x\), where \(\epsilon=1\) for lower axes and \(-1\) for upper axes. Write \(k=(x-\epsilon y)/2\) and \(l=-\epsilon k\). Both have the same \(M=e/4+k^2\). Define
\[
 F(x,k)=M(x^2/3-u)+k(3-xu/3)+u^2/3-x,\qquad
 P=\frac{F(x,k)(yl-u)^2-F(y,l)(xk-u)^2}{x-y}.                              \tag{1039}
\]
We show \(P>0\). By the positive denominators in (1036), this says that the model with the **larger** scalar sum has the **smaller** value of (1033). The apparent denominator in (1039) divides exactly. Its derivative in \(M\) is
\[
       \partial_M P=\frac{u(x+y)}{12}(3x^2-2\epsilon xy+3y^2-8u)>0.
\]
Indeed \(x^2,y^2\ge3u\) and \(3x^2-2xy+3y^2=2(x^2+y^2)+(x-y)^2\). For a lower axis \(M>u\), and in either case \(M>k^2\).

Here is a finite rational certificate for the remaining polynomial inequality. It specifies the polynomials by substitution to avoid listing their coefficients. Put \(t=\sqrt u\), \(\delta=x-y\); throughout the physical cone \(t\ge\sqrt3>5/3\) and \(y\ge\sqrt3\,t>5t/3\). In (1039) evaluate at the indicated lower bound of \(M\), write \(u=t^2,\ x=y+\delta\), and perform the substitution in the table. For the first row multiply by \((1+c)^{\deg_\delta P}\) to clear the denominator, taking the degree after the indicated evaluation at \(M=u\). In every row then put \(y=5t/3+b,\ t=5/3+a\).

| Case | Value of \(M\) | Substitution | Number of monomials | Constant coefficient |
| --- | --- | --- | --- | --- |
| \(\epsilon=1,\ 0\le\delta<2t\) | \(u\) | \(\delta=2tc/(1+c)\) | 130 | \(4124375/177147\) |
| \(\epsilon=1,\ \delta\ge2t\) | \(k^2\) | \(\delta=2t+c\) | 88 | \(59440000/177147\) |
| \(\epsilon=-1\) | \(k^2\) | \(\delta=c\) | 98 | \(443120000/1594323\) |

Every nonzero coefficient is positive by direct expansion over the rationals, reproduced in the verifier's function `certify_ordering`. Since \(a,b,c\ge0\) and the constants are positive, (1039) is strictly positive in all three cases. This argument avoids division by \(hk-u\), allowing a zero reading. For (1014) the exact values in the order displayed there are
\[
         \mathcal C_1=31776176159/4192985088,\qquad
         \mathcal C_2=22480366714439/1611810275328 .                          \tag{1040}
\]
Thus the polynomial ambiguity at a smooth physical horizon is resolved by the full algebraic curvature tensor within the KLR family. At every other event the result follows from §190 or §186. Within these families the observed lifted spherical horizon selects the entire standard positive-scale exterior by the explicit parameter map (901), independently of the smooth continuation theorems for unknown exteriors.

An independent computation differentiates all five directions' metric components of the full published KLR spacetime using its two variable coordinates before either limit. At small positive radius and a small positive polar angle it contracts the actual five-dimensional Riemann tensor, with no use of the gauge fields or Einstein equation. The radial null frame is normalized by the metric and then corrected by the measured mixed Ricci component. On the lower pair (1014) and a second pair at upper poles, direct results at two successive radii approach (1036) and (1038). These numerical comparisons check the full-spacetime cancellations. The strict inequality and the values (1040) follow from the exact calculations. [Metric jets, three rational sign certificates and full five-dimensional control](check_stu_polar_cartan.py)


## 192. Exterior uniqueness at every prescribed horizon rotation slope

**Theorem 192.** Consider minimal gauged supergravity or physical STU at fixed coupling. Assume a smooth compact connected supersymmetric future horizon and the smooth source-free round global-AdS end and connected globally hyperbolic conformal domain of §26. Suppose the intrinsic electric strength is nonconstant. It is positive and the horizon is locally spherical by §§1,84. At its electric maximum fix the unordered three positive scalar values with product one, all one in the minimal theory. On the spherical cover also fix the direction of the canonical angular field of the horizon in its two primitive angular coordinates. This is horizon data. An observer can recover it from the lifted horizon solution. It prescribes no angular action on the exterior.

In the primitive convention below the direction is \([R:1]\), with \(R>1\), \(R<-1\), or \(R=\infty\). **For every such direction and every such scalar triple**, at most countably many values of the remaining shape parameter \(t\) can admit an exterior different from the regular CCLP or KLR black hole. At every other admissible \(t\) the known black hole is the entire exterior, with an actual three-sphere horizon, two compatible rotations, strict timelikeness of the supersymmetric generator, and separable base and gauge fields. This includes each rational slope, where taking the closure of the canonical angular flow supplies only one circle. On the prescribed slice, the horizon parameter must be constant on every connected family consisting entirely of nonmodel exteriors, provided it varies continuously on that family.

For each **negative rational** slope and every fixed triple, there is also a dense countable subset of the admissible \(t\) at which a smooth supersymmetric outer collar with only one compatible rotation actually exists. At each such parameter the collar can agree with the model through any prescribed finite transverse order. The explicit deformations continue to exteriors with a nonzero boundary Maxwell source. Whether a symmetry-breaking collar can instead have a standard global-AdS completion at any exceptional parameter remains open.

### The entire prescribed slice has a common-spin limit

Work in coupling units and move the lower affine root to zero. Write \(U_i=1/X^i>0,\ h=\sum_i X^i,\ u=\sum_i U_i\) there. The other roots are \(0<L<S\). The shape parameter is \(t=L/S\), between zero and one. It is invariant under the normalization of the affine coordinate. The regular spherical near-horizon data and the two dimensionless spins and charge offsets of the reference are
\[
 M=u+L+S,\quad e=4M-(h-LS)^2,\quad
 a=S/M,\quad b=(S-L)/M,\quad k_i=(3U_i-u)/M .                              \tag{1041}
\]
The smooth compact branch has \(e>0\), and each such point is realized by the standard-end black hole by (918)–(921). The primitives and their signs here are those of the two complex coordinates in (34), with the first circle collapsing at the lower root. The canonical direction comes from \(k_{\rm ang}^\flat=\Gamma h_{\rm NH}+d\Gamma\) in the \(\mathrm{AdS}_2\) fibration. In these angles (475) gives
\[
      R=\frac{S(h+2uL+2L^2+LS)}{(S-L)(h-LS)} .                              \tag{1042}
\]
When \(h>LS\), the numerator exceeds the positive denominator. When \(h<LS\), it exceeds its absolute value as well, since their difference in that case is \((2S-L)h+2uLS+3L^2 S>0\). The remaining case is the projective direction at infinity. In particular \(R=\pm1\) does not occur for distinct affine roots in this marking.

For finite \(R\), solving (1042) amounts to finding the positive root of
\[
 [1+2t+R(1-t)]L^2+2ut L-ht[R(1-t)-1]=0,\qquad S=L/t .                     \tag{1043}
\]
For \(R>1\) the coefficient of \(L^2\) is positive and the constant must be negative, which gives \(0<t<1-1/R\). For \(R=-r<-1\) the constant is positive and the leading coefficient must be negative, which gives \(0<t<(r-1)/(r+2)\). In either interval exactly one positive simple root exists and depends real analytically on \(t\). At \(R=\infty\), use \(L=\sqrt{ht}\) and the interval \(0<t<1\). Keep the physical points \(e>0\). Even across a possible gap in this inequality the two spins in (1041) remain positive, with the angular coefficients below regular. The analytic operator comparison can run on the full displayed interval.

At \(t\downarrow0\), \(LS=L^2/t\) tends to \(h(R-1)/(R+1)>0\), or to \(h\) at infinity. This follows by setting \(L=\sqrt t\,v\) in (1043) and taking its nonzero simple limiting root. Thus \(M\to\infty,\ L=O(1/M)\) and an actual physical tail has \(e>0\). Put \(\epsilon=u/M,\ A=1-\epsilon,\ t_i=U_i/u\). Then
\[
 a=A-L/M,\qquad b=A-2L/M,\qquad
 k_i=3\epsilon(t_i-1/3),\qquad t_i>0,\quad \sum t_i=1 .                     \tag{1044}
\]
The unequal-spin correction to the common-spin coefficients is \(O(\epsilon^2)\). The weighted angular calculation that follows is important at rational \(R\), where nonconstant Fourier characters can be invariant under the recovered circle.

### Transverse equations with a nonzero angular weight

We state the comparison used from the supporting derivations. In stationary Gaussian-null coordinates the first difference at an integer dilation order \(n\ge1\) satisfies the coupled linearized equations at the exact near-horizon solution. Lower orders have already been matched to a signed radial scale of the model. The angular field in (1042) preserves the Taylor coefficients in one choice of cut by §82. One way to see the frequency restriction is the radial variation identity (469)–(471). On a nonzero frequency \(i\lambda\) for this field, the imaginary part of the constrained linearized Einstein–Maxwell–scalar equations is \(-(n+1/2)\lambda\) times the positive free kinetic norm (468). The trace obstruction at order one is removed by solving (472) for a single change of cut. Hence a surviving character is invariant under this field, and its exponent in the untwisted timelike cone is real, namely \(n\). This use of the field equations concerns the unknown solution, including its matter. [Derivation of the frequency identity and cut choice](supporting_derivations.md#82-a-global-rotation-at-every-regular-spherical-horizon)

Let \((d_1,d_2)\in\mathbb Z^2\) be a primitive-angle Fourier character, with any integer multiples allowed. Write \(q=(ad_1+bd_2)/2\), \(m=(d_1+d_2)/2\). We will bound the angular system at the **real exponent** for each character separately. This is sufficient even if a character fails the rotation-invariance condition on part of a parameter curve. Away from \(n,n+1\in\{q,-q\}\), the Cartan integrations of §§18,61–62 remove the complex-structure variation and give scalar potentials of weights \(n+1,n\) for the Kähler form and the two centered magnetic fields. Concretely the two complex Euler derivatives act by multiples of \(n\pm q\) on the complex-structure and magnetic variations and of \(n+1\pm q\) on the Kähler variation. Cartan contraction and \(\bar\partial\)-closedness first give its coordinate gauge. Applying the conjugate contractions to the closed \((1,1)\) forms gives the scalar potentials. The degree-\(n\) necessary square angular system on these potentials is (339)–(342) evaluated at \(T=n^2\). Its metric and magnetic leading parts have orders eight and four. At \(n=1\) in the trivial character the known radial scale and its matching scalar row are removed by (247)–(248). [Weighted horizon potentials and full angular equations](supporting_derivations.md#61-a-two-end-linear-rigidity-theorem-for-every-toric-cclp-and-klr-background) · [Scale normalization](supporting_derivations.md#46-global-stu-uniqueness-at-generic-charges-for-every-fixed-spin-pair)

For precision about the functional setting, take the fixed character on the fixed primitive three-sphere in \(H^8\oplus H^4\oplus H^4\), with target three copies of \(L^2\); take the indicated codimension-one restriction and projection when required. On this space the horizontal angular operator is the ordinary scalar Laplacian with positive sign on the link, minus the fixed squared Reeb charge \(q^2\). Thus its powers have the usual elliptic orders. In primitive angles the link metric (101) and its inverse extend smoothly over both solid tori for all \(a,b>0\). For example its transverse polar part in \(\vartheta\) has coefficient \(1/\Delta_1\) and its collapsing square has the matching leading coefficient times \(\vartheta^2\). The tensorial Kähler and Maxwell equations on this cone are real analytic in these parameters and \(k_i\), including at \(a=b=1\). Their coefficients may be read off before reduction to the singular angular coordinate \(\eta\). The principal diagonal operators are \(L^4/48,L^2,L^2\), with \(L\) the horizontal operator. The map from the metric input to the magnetic rows has order at most four and is compact on the stated domain. Removing it gives a triangular Fredholm operator with bounded other off-diagonal entries. Equivalently one can replace the horizontal operator by the full elliptic link Laplacian in these highest terms since they differ by a constant at each fixed character. The index is zero, first by the diagonal powers on the compact smooth sphere and then by the triangular and lower-order perturbations. Complexifying the real parameter in a neighbourhood of any point preserves this Fredholm property. These facts justify using operator-norm perturbation and a finite Schur complement. They do not require an analytically extended spacetime.

### Inverting the common-spin limit on every character

Take the common-spin comparison in (1044) with \(a=b=A\) and the same \(k_i\). On the sphere harmonic of spin \(j\) one has \(q=Am\), \(L=A[j(j+1)-m^2]\), \(|m|\le j\). The left and right weights select the allowed \(j\), which can be half integral. At \(A=1\) the two Maxwell entries are \(\prod_{i=0}^1[(j+i)^2-n^2]\) and the gravitational entry is \(\prod_{i=-1}^2[(j+i)^2-n^2]/48\). This follows by substituting in (379)–(381), and in particular no half-integral \(j\) is singular. When \(n=1,j=0\), the removed gravitational input is the radial scale. Only the degrees \(j=n-2,n-1,n,n+1\) need a calculation on the flat kernel, retaining nonnegative allowed degrees.

Multiply the Maxwell rows by \(-1/2\). The first derivative in \(\epsilon=1-A\) from the flat kernel to its cokernel is symmetric in these blocks. For \(j=n-2,n+1\) the gravitational derivatives are, respectively,
\[
 \tfrac12 n(n-1)(2n-3)(m^2+n^2-n),\qquad
 -\tfrac12 n(n+1)(2n+3)(m^2+n^2+n) .                                       \tag{1045}
\]
They are nonzero whenever the corresponding degree occurs. For the two central degrees let \(N=n^2,\ z_i=t_i-1/3\), and let \(T_0\) be the compression of \(\operatorname{diag}(t_i)\) to the traceless species plane. On \(j=n-1\) take the negative of the derivative block and on \(j=n\) take the derivative itself. In the order metric, then two species, their entries are as follows:
\[
\begin{array}{c|cc}
 & j=n-1 & j=n\\ \hline
 \text{metric}&
 [N(n-1)^2(6n+5)+m^2(n-1)(6n^2+n+2)]/18&
 [N(n+1)^2(6n-5)+m^2(n+1)(6n^2-n+2)]/18\\
 \text{mixed column}&(N-m^2)(n-1)z/3&(N-m^2)(n+1)z/3\\
 \text{species}&N[(n-1)I+T_0]+m^2(nI-T_0)&
                   N[(n+1)I-T_0]+m^2(nI+T_0).
\end{array}                                                                  \tag{1046}
\]
A direct way to reproduce (1045)–(1046) uses \(v=L+q^2-N,\ P=q^2-N,\ S_0=1+2A\). Differentiate the quartic (381) divided by 48 for the gravitational row. In the Maxwell diagonal differentiate \(v^2+S_0P/3-q^2\) and the term \(-4P\Pi\operatorname{diag}(k_i/6)\), where \(\Pi\) is projection to the traceless plane. The mixed entry before multiplying by \(k_i/6\) is proportional to \(B=P^2+(1-2L)P-3(L^2-q^2)\). At the two central degrees its values are \(4(N-m^2)(n-1)\) and \(-4(N-m^2)(n+1)\). The quadratic charge correction to the gravitational row vanishes to first order. [Original multipliers on an arbitrary charged harmonic](supporting_derivations.md#66-the-hopf-rotation-at-every-regular-homogeneous-stu-horizon) · [Symbolic differentiation and independent cone recurrence](check_prescribed_rotation.py)

Both central blocks in (1046) are positive definite. At \(m=0\) one has \(0<T_0\le2I/3\) and \(|z|^2<2/3\), since the \(t_i\) are strictly positive and sum to one. The first operator bound follows from \(|v_i|^2\le 2|v|^2/3\) on the traceless plane. After scaling the metric variable by \(1/(n-1)\) or \(1/(n+1)\), and dividing by \(N\), the metric entries at \(m=0\) are \((6n+5)/18\) and \((6n-5)/18\), with mixed entry \(z/3\). In the first case \(n\ge2\) gives a species block at least \(I\); at \(n=1\) keep only the positive \(T_0\). In the second case it is at least \(4I/3\), so its Schur correction is strictly below \(1/18\). At \(|m|>0\) the mixed entries are their neutral values times \(1-m^2/N\in[0,1]\). Reducing just those entries gives a convex combination of the positive definite neutral matrix and its positive block diagonal. Every added diagonal term in (1046) is positive semidefinite. This proves invertibility of the derivative on the entire finite flat kernel for each character.

On the complementary harmonic subspace the flat inverse is bounded in the indicated Sobolev norms. For large \(j\) this follows at once from its scalar degree-eight and degree-four multipliers. The common-spin family preserves each harmonic eigenspace. For fixed \(n,d_1,d_2\), its inverse therefore costs at most \(C/\epsilon\) near the flat endpoint, by the finite-dimensional Schur complement with its invertible first derivative. Equation (1044) makes the unequal-spin correction \(O(\epsilon^2)\) in the same operator norm. Its product with the inverse tends to zero. In particular the true angular system is invertible at some interior point of the analytic parameter interval for every order and character. No uniformity in either index has been used. The proof works just as well with an \(o(\epsilon)\) correction to common-spin data of (1044).

### From the angular test to the outer spacetime

At each order and character, noninvertibility on the parameter interval is discrete. Locally split off the finite kernel and cokernel of the analytic Fredholm family and invert the complement. An accumulation of zeros of the remaining square determinant forces it to vanish identically by analytic continuation along the interval, contradicting the endpoint just proved. Also the exceptional Cartan divisors have discrete zero sets unless they are permanently absent. In fact
\[
               q=m-m\epsilon+O(\epsilon^2).
\]
For \(m\ne0\) this is nonconstant. If \(m=0\) it tends to zero, so cannot be identically \(\pm n\) or \(\pm(n+1)\). After the potentials vanish, the only independent variation of the time curvature is the real part of a holomorphic two-form on the punctured cone. In the global complex coordinates (34) it extends through the puncture, and its monomials have two strictly positive torus weights, or two strictly negative ones under conjugation. For positive weights their radial weight is \(q=(ad_1+bd_2)/2\) and their stationary dilation order is \(q+1\), as in (116). At each fixed order this is again an excluded discrete equality, since \(m\ne0\). A residual exact change of the time one-form is a stationary coordinate change. [Time-curvature reconstruction and holomorphic weights](supporting_derivations.md#23-dense-exceptional-parameters-with-exact-deformations)

There are countably many integer orders and characters. Off their combined exceptional set, compare to the signed-scale model at successive orders. All circle-noninvariant parts vanish by (471). All potentially invariant parts, including the nonzero characters allowed at a rational slope, vanish by the angular inversion and time-curvature argument above. Account for the single radial scale at order one, and remove the remaining first-order coordinate freedom in one true choice of Gaussian-null cut. Higher-order pure gauge coefficients vanish in this fixed chart by (93). The jets agree on the spherical cover. The smooth two-solution comparison of §22 then makes the fields equal on an outer collar. The causal developing and covering argument of §§26–27 propagates this to the entire connected exterior and selects the regular positive scale and primitive identifications. These last steps use the smooth standard end and the stated global causal hypotheses. The connected-family assertion follows because a connected subset of a countable set of real parameters is a point. [Smooth identification from coincident Gaussian-null data](supporting_derivations.md#22-smooth-continuation-from-spherical-horizon-jets) · [Conformal-domain hypotheses](supporting_derivations.md#26-the-supersymmetric-time-flow-at-a-standard-conformal-end) · [Global causal continuation](supporting_derivations.md#27-global-identification-without-a-compact-spatial-quotient)

### A dense obstruction to deducing a second rotation from a smooth collar

Fix \(R=-J/I<-1\) in lowest terms, \(I,J>0\). The holomorphic weight \((I,J)\) has zero canonical drift. Along the curve (1043), \(D=(Ia+Jb)/2=(I+J)(1-\epsilon)/2+O(\epsilon^2)\) is nonconstant real analytic. Consequently the points with \(D\in\mathbb Q\) form a countable dense set on every open physical interval. Any such point admits a positive integer multiple \((I',J')\) for which the corresponding \(D'\) is an integer at least two. The modification (116) of the stationary time one-form by a small multiple of
\[
               \operatorname{Re}(z_1^{I'}z_2^{J'-1}dz_2/I')
\]
then has exactly zero angular logarithmic phase in the future ingoing chart and radial factor \((4\rho/(1+4\rho))^{D'}\). Its derivative is the real part of a holomorphic two-form, an allowed homogeneous solution of the timelike reconstruction for fixed base and fixed magnetic data. The smoothness and causality calculations (114)–(118) apply, since they only use zero phase, integral weight and strict parameter regularity. Larger multiples give arbitrarily late first nonmodel dilation order \(D'+1\). A torus rotation preserving the modified time curvature must annihilate the character \((I',J')\). The unequal-spin base has only the two compatible local angular translations, as shown in §§10,23. Exactly one compatible rotation survives in these examples. Their boundary Maxwell helicity in STU normalization is \(2\pi^2\varepsilon^2(I'-1)!(J'-1)!/(I'+J')!>0\) at amplitude \(\varepsilon\ne0\), so the standard source-free end fails. [Exact nonlinear fields and boundary source calculation](supporting_derivations.md#23-dense-exceptional-parameters-with-exact-deformations)

For instance take lower reciprocals \((1/2,1,2)\), \(L=1,\ S=7\). One obtains \((a,b)=(14/23,12/23),\ e=135/4,\ R=-13/2\). The weight \((2,13)\) has \(D=4\), first nonmodel order five, and helicity \(\pi^2\varepsilon^2/1365\). Both the countable-exception uniqueness theorem and the dense set of local failures concern this fixed rational direction and this fixed scalar triple.

### A fixed point-data corollary, including ambiguous axes

At any principal orbit fix instead the four reconstructed dimensionless data \(u,h,p,q_0\) in (1027)–(1028), where \(q_0=m_{\rm mass}\tau/2\) is the shift parameter, not a Fourier weight. Then **at most countably many** admissible electric squares \(e\) at that event can have an exterior different from the identified reference. The same assertion holds at every inhomogeneous axis for fixed \(u,h,b_0\), including \(h=b_0\). To prove it, at a principal event vary \(M=(e+q_0^2)/(4(1-p))\); the orbit polynomial is exactly
\[
              p+(h-q_0)s+(u-M)s^2+s^3 .                                      \tag{1047}
\]
The requirement that it be negative at some positive \(s\) defines an upper ray of \(M\), since it is strictly decreasing in \(M\) at each such \(s\). It is negative at \(-\min U_i\) by (898) and positive at zero. These signs give precisely the regular simple-root interval. As \(M\to\infty\) its two small roots are \(s_{1,2}=\mp\sqrt{p/M}+(h-q_0)/(2M)+O(M^{-3/2})\); its third is \(M-u+O(M^{-1})\). This follows by substitution in (1047), or the simple-root theorem after scaling \(s\) by \(\sqrt M\). The formulas \(a=(s_3-s_1)/M,\ b=(s_3-s_2)/M\) therefore differ from \(1-u/M\) by \(O(M^{-3/2})\). The ratios of centered charge parameters in (1044) are still exact. These errors are \(o(\epsilon)\), so the same all-character inverse and discrete-exception proof applies. For \(m=0\) the Fourier charge tends to zero, and for \(m\ne0\) its linear term is still \(-m\epsilon\).

At an axis choose its other endpoint \(L\) signed, and the third root \(S>\max(0,L)\) as in §191. Now \(LS=b_0\ne0\), so \(L=b_0/S\) and \(M=u+L+S\). The physical tail is connected: when \(b_0>0\) require \(S>\sqrt{b_0}\), and when \(b_0<0\) require \(L>-\min U_i\); also require \(e=4M-(h-b_0)^2>0\). In both cases \(M\) is strictly increasing in the allowed \(S\). The two spin corrections in (1044) are \(O(M^{-2})\) at either pole, using the axis relabeling of §191 at an upper pole. This proves the axial assertion by the same argument, including when the canonical rotation has a fixed polar circle throughout the slice. If the polynomial measurements admit two distinct polar candidates, take the union of their two countable exceptional sets in \(e\). Outside this union both possible completions are the regular KLR black holes, and the full uncontracted Riemann tensor selects the unique complete exterior by (1033)–(1039).

A December arXiv query combining supersymmetric black holes or gauged supergravity with horizon and uniqueness terms returned two papers. One classifies toric, exterior-timelike black holes with a CKY tensor. The other treats thermodynamic topology in a two-charge STU family. Neither gives the fixed rational-direction exterior result. [December abstracts and exact query](../sources/search_prescribed_rotation_dec25.xml) · [CKY paper](https://arxiv.org/abs/2612.21238) · [Symbolic and independent numerical checks](check_prescribed_rotation.py)


## 193. How many exteriors share a horizon rotation and an electric maximum

**Theorem 193.** Take the inhomogeneous horizon in Theorem 192. Fix its canonical angular direction \([R:1]\) on the spherical cover and the three positive scalar values \(X^i\) at its electric maximum, with \(\prod_iX^i=1\). In minimal supergravity these values are automatically one. The first primitive angle collapses at the electric maximum, with the phase orientations of (1042). Write \(d_+\) and \(d_-\) for the maximum and minimum electric strength, \(e=d_+^2/g^2\), \(h=\sum_iX^i\), and \(u=\sum_i1/X^i\).

* **For every admissible direction, including each rational direction**, at most countably many values of \(e\) can admit an exterior outside the regular CCLP or KLR family under the conformal and causal hypotheses of §26. At every other \(e\), the following count gives the exact number of exteriors. The same count holds for lifted horizon data and regular model black holes at **every** \(e\), independently of the exterior comparison.
* For \(R>1\) there is one reference when \(e>\max(0,4u-h^2)\). For \(R=\infty\) there is one when \(e>4(u+2\sqrt h)\). These are the precise ranges on the nonconstant-electric branch. For \(R<-1\) every \(e>0\) occurs and there are **at most three** references. For every scalar triple there is a critical \(R_\dagger<-1\). For \(R_\dagger\le R<-1\) the count is always one. For each \(R<R_\dagger\) precisely one open interval of electric squares gives three. Its two endpoints give two each, and all other positive electric squares give one. Equations (1050)–(1054) determine the critical direction and both endpoints.
* At every finite \(R\), a single additional local measurement can also replace the absolute electric strength. The cut Laplacian of \(\log(\Delta/g)\) at the maximum, with the prescribed \(X^i\) and direction, identifies a **unique** lifted horizon. At \(R<-1\) the electric contrast \(d_+/d_-\) alone does this as well. Each gives a unique complete exterior away from at most countably many of its values on the prescribed slice. At a prescribed electric square and scalar triple there are likewise at most countably many exceptional *directions*.
* In the minimal theory, \(-94.670<R_\dagger<-94.669\). For example \(R=-128,\ e=27\) gives three distinct regular CCLP exteriors. In STU the lower reciprocal scalars \((1/2,1,2)\), \(R=-512,\ e=119/4\) likewise give three distinct regular KLR exteriors. The counts are sharp among the known black holes at these particular rational measurements. The countable-exception argument does not establish the absence of an additional nonmodel exterior at either particular measurement.

### A quadratic reconstruction from the relative electric Laplacian

Translate the lower root to zero as in (915). Let \(0<L<S\) be the other roots. The increasing scalar polynomial \(H(s)=1+hs+us^2+s^3\) gives \(\Delta(s)=d_+H(s)^{-2/3}\), \(0\le s\le L\). Write
\[
 p=LS,\qquad J=L+S,\qquad \delta=S-L=\sqrt{J^2-4p}.
\]
Equations (1041)–(1042) are equivalently
\[
 e=4(u+J)-(h-p)^2,\qquad
 (2R-1)(h-p)\sqrt{J^2-4p}=(h+3p)J+4up .                                    \tag{1048}
\]
The last equality follows by replacing \(2S\) with \(J+\delta\) and \(2L\) with \(J-\delta\) in the slope numerator. At infinity use \(p=h\). Every \(p>0,\ J>2\sqrt p\) with \(e>0\) yields regular ordered roots \((J\mp\delta)/2\), the horizon and a standard-end black hole by (918)–(921). Those formulas give positive scalars throughout the exterior, the regular future extension and a global time function. [Horizon metric and fields, §2.3](https://arxiv.org/abs/2311.06124) · [Primitive periods and regularity of all reconstructed exteriors](supporting_derivations.md#each-retained-root-gives-a-regular-global-ads-model)

At the maximum the cut Laplacian is particularly simple. The volume density in the affine and angular coordinates is constant and \(\gamma^{ss}=4g^2s(s-L)(s-S)/H^{1/3}\). Evaluate \(\partial_s(\gamma^{ss}\partial_s\log\Delta)\) at zero by continuity from the principal orbits. Thus
\[
 p=-\frac{3}{8g^2h}\,\left.\operatorname{div}_\gamma\nabla_\gamma
                         \log(\Delta/g)\right|_{\max}.                       \tag{1049}
\]
At fixed \(p\), the right side of (1048) divided by \(\sqrt{J^2-4p}\) decreases strictly from infinity to \(h+3p\) as \(J\) increases from \(2\sqrt p\). Its derivative is \(-4p(h+3p+uJ)/(J^2-4p)^{3/2}\). There is precisely one root if \((2R-1)(h-p)>h+3p\), before the final \(e>0\) check. Squaring gives a quadratic in \(J\) with positive leading coefficient and negative constant. This proves the polar inverse, including rational slopes. Once \(J,p\) are known, (1041) supplies both spin parameters and the three charge offsets. Distinct values of \(p\) at the same measurements always distinguish black holes by the intrinsic observable (1049).

For \(R>1\) use \(t=L/S\). In (1042) the slope at fixed \(t\) is
\[
 R=\frac{h+2u\sqrt{pt}+(1+2t)p}{(1-t)(h-p)},\qquad 0<p<h .
\]
It increases strictly in either \(t\) or \(p\). Hence \(p\) decreases along the fixed-\(R\) curve. Its endpoints from (1043) are \(h(R-1)/(R+1)\) at \(t=0\) and \(0\) at \(t=1-1/R\), approached as limits. The sum \(J=\sqrt p(\sqrt t+1/\sqrt t)\) decreases strictly, diverging at the first end and tending to zero at the second. In (1048) both \(4J\) and \(-(h-p)^2\) decrease strictly. This proves the positive-direction count and range. At \(R=\infty\), \(J>2\sqrt h\) is unrestricted and \(e=4(u+J)\).

### Counting the opposite-sign directions

Take \(R<-1\). Define \(B=1-2R>3,\ w=p-h>0\) and \(c=e/4-u\). At fixed \(e\) retain only \(J>2\sqrt{h+w}\). Equation (1048) becomes a single real function equation
\[
 \begin{split}
 J&=c+w^2/4,\qquad D=J^2-4(h+w),\qquad N=(3w+4h)J+4u(h+w),\\
 B&=F(w,c):=\frac{N}{w\sqrt D}.                                               \tag{1050}
 \end{split}
\]
Thus a sextic \(B^2 w^2 D-N^2=0\), together with \(w>0,\ J>2\sqrt{h+w}\), is an exact inverse at every measurement. In particular these inequalities remove any negative-\(J\) roots introduced by squaring. The last allowed interval in \(w\) extends to infinity, where \(F\to3\) from above. At its lower end \(F\to+\infty\) if \(D\to0\) or \(w\to0\). At least one solution exists.

The domain is determined by the strictly convex \(G=J-2\sqrt{h+w}\), with \(G'(0)<0\), \(G''=1/2+1/[2(h+w)^{3/2}]\). Define
\[
 c_0=2\sqrt h,\qquad w_0\sqrt{h+w_0}=2,\qquad
 c_1=2\sqrt{h+w_0}-w_0^2/4>c_0 .                                            \tag{1051}
\]
The unique minimum of \(G\) is at \(w_0>0\). For \(c\le c_0\) the physical domain is a single upper interval. At its lower endpoint \(J=2\sqrt{h+w}\) and \(G'>0\), so \(J-w(h+w)<0\) there. The latter expression is \(c-hw-3w^2/4\), strictly decreasing, and it gives the sign of \(\partial_w[(h+w)/J^2]\) throughout the interval. Consequently both positive factors in
\[
 F=\big[3+4h/w+4u(1+h/w)/J\big]\,[1-4(h+w)/J^2]^{-1/2}
\]
decrease strictly. There is one solution for every \(B>3\), including at \(c=c_0\).

It remains to examine \(c>c_0\), so \(J,N>0\). The sign of \(\partial_w F\) on the physical domain is the sign of \(K=2D(wN_w-N)-wND_w\). It is a polynomial in \(w\) with coefficients, in descending order from degree six to degree zero,
\[
 \begin{split}
 &-h/8,\quad -u,\quad -3[h(c+u)+6]/2,\quad -4(cu+4h),\\
 &-2(3c^2h+4chu-6c+4h^2-8u),\quad 48h(c+u),\quad
                   -8h(c+u)(c^2-4h).                                       \tag{1052}
 \end{split}
\]
The derivative \(K_w\) has exactly one positive zero, which is simple. Its descending coefficient list has precisely one sign change even if its linear coefficient is zero, and its constant is positive and leading coefficient negative. Descartes' rule of signs and the intermediate value theorem apply. Thus \(K\) rises and then falls, with a unique maximum. It is negative at both endpoints \(w=0,+\infty\).

As \(c\) increases through \(c\ge c_0\), this maximum decreases strictly to a negative value and then to minus infinity. Indeed
\[
 K_c=-\tfrac32h w^4-4uw^3-(12hc+8hu-12)w^2
                  +48hw-8h(3c^2+2cu-4h).                                    \tag{1053}
\]
Here \(h,u\ge3\) by positivity and unit product of the scalars. The quadratic coefficient in absolute value is at least \(12h\), so the quadratic and linear terms together are at most \(48h\). The last term is at most \(-64h^2\), and its bound tends to minus infinity as \(c\to\infty\). This gives a uniform negative upper bound for \(K_c\). The unique positive maximizer varies continuously by simplicity of the root of \(K_w\).

At \(c=c_1\) the domain omits exactly \(w_0\). There \(D=D'=0,\ D''>0\), where primes denote \(w\)-derivatives. Hence \(K(w_0,c_1)=0\) and \(K_w(w_0,c_1)=-w_0 N D''<0\). In particular the maximum of \(K\) is still positive. There is therefore exactly one \(c_\dagger>c_1\) and one \(w_\dagger>0\) such that
\[
 K(w_\dagger,c_\dagger)=K_w(w_\dagger,c_\dagger)=0,\qquad
 B_\dagger=F(w_\dagger,c_\dagger),\qquad R_\dagger=(1-B_\dagger)/2 .         \tag{1054}
\]
Here \(D>0\). For \(c\ge c_\dagger\), \(F\) decreases strictly from infinity to three, even at equality where its derivative has a single zero.

For \(c_0<c<c_1\) there are two physical \(w\)-intervals with a gap between them. At the two gap edges \(D'\) is negative and positive respectively. The identity \(K=-wND'\) there makes \(K\) positive at the first edge and negative at the second. Its two positive zeros must therefore be one on the first physical interval and one inside the gap. On the first interval \(F\) has one minimum, denoted \(B_-(c)\), and tends to infinity at both ends. On the final interval it decreases strictly. At \(c=c_1\) the zero inside the gap reaches \(w_0\). The sign of \(K_w(w_0,c_1)\) gives the same count on the two sides of that excluded point. For \(c_1<c<c_\dagger\) all \(w>0\) are allowed. The two roots of \(K\) give a local minimum \(B_-(c)\) and a strictly larger local maximum \(B_+(c)\), in that order. This proves the upper bound of three, including at the boundaries of the physical domain.

Each of the extremal values \(B_\pm(c)\) decreases strictly on its indicated domain. In fact
\[
 \partial_c F=-\frac{4(h+w)(3w+4h+uJ)}{w D^{3/2}}<0 .
\]
The roots of \(K\) used here are simple, so the derivative of each extremal value equals this partial derivative. When \(c\downarrow c_0\), the first physical interval shrinks to zero and \(B_-(c)\to\infty\). When \(c\downarrow c_1\) from above, the larger root of \(K\) tends to \(w_0\), giving \(B_+(c)\to\infty\). As \(c\uparrow c_\dagger\) both reach \(B_\dagger\). The smaller root and its minimum pass smoothly across \(c_1\). Thus each \(B>B_\dagger\) determines one \(c_-(B)\in(c_0,c_\dagger)\) with \(B_-(c_-)=B\) and one \(c_+(B)\in(c_1,c_\dagger)\) with \(B_+(c_+)=B\). Since \(B_+>B_-\) where both exist, \(c_-<c_+\). Exactly the interval \(4(u+c_-)<e<4(u+c_+)\) gives three. If \(3<B\le B_\dagger\), every \(e>0\) gives one. In particular the exact open range of electric squares that admit three references at *some* negative rational direction is \(4(u+c_0)<e<4(u+c_\dagger)\). Each interior electric square admits an open interval of such real directions, which contains rational directions.

### Exact controls, the electric contrast and the exterior statement

For the minimal theory \(h=u=3\), one finds \(w_0=1,\ c_1=15/4\). At \(e=27\) the physical inverse reduces to
\[
 F(w,15/4)=\frac{3(w^3+4w^2+31w+108)}
                      {w|w-1|\sqrt{w^2+2w+33}} .                             \tag{1055}
\]
It diverges at \(0,1^-,1^+\), tends to three at infinity, and at \(w=1/2\) equals \(2991/\sqrt{137}<257\). This gives one root in each of \((0,1/2),(1/2,1),(1,\infty)\) for \(B=257\), hence exactly three for \(R=-128\). Their electric Laplacians (1049) are different. For the unequal STU example in the statement, \(h=u=7/2,\ c=63/16\). At \(0\) one has \(D>0\), at \(1/2\) one has \(D=0,\ D'<0\), and at \(1/4\) direct rational substitution gives \(F^2<1025^2\) with \(D>0\). This gives two left-interval roots and the third root on the upper interval, with three distinct horizon scalar profiles.

The minimal critical electric square \(e_\dagger=4(3+c_\dagger)\) is the unique root greater than 27 of
\[
 e^7-6e^6-723e^5+5076e^4-30024e^3+18684e^2+1296e+324=0 .                    \tag{1056}
\]
Indeed \(\operatorname{Res}_w(K,K_w)\) at \(c=e/4-3\) is \(-177147e^5/32\) times the displayed polynomial. Sturm counting and rational interval evaluation of \(K_w\) and \(N^2-B^2w^2D\) give \(27.186336<e_\dagger<27.186337\) and \(-94.670<R_\dagger<-94.669\). The program includes the rational boxes and the polynomial coefficient bounds. It also locates the same critical point independently by differentiating the angular direction and electric strength in the published squared spin coordinates \((a,b)\). The measured direction is obtained by raising the angular part of the physical near-horizon one-form with the full angular metric at a principal orbit. This checks its primitive marking independently of (1048). [Exact certificates, real-root isolation and independent field computations](check_rotation_electric_inverse.py) · [Published primitive-angle fields](https://arxiv.org/abs/2311.06124)

For either theory the electric contrast gives \(L\) from \((d_+/d_-)^{3/2}=H(L)\) by strict monotonicity. At a finite slope (1042) becomes the quadratic
\[
 (R+1)L S^2-\big[(R-1)h-2uL+(R-2)L^2\big]S+RhL=0 .                         \tag{1057}
\]
At \(S=L\) its value is \(L(h+2uL+3L^2)>0\). For \(R<-1\) its values at zero and at plus infinity are negative, so precisely one root exceeds \(L\). Retain it if \(e>0\). At \(R=\infty\) use \(S=h/L\) and check \(S>L\). The two-candidate bound from (1057) for \(R>1\) is sharp. In minimal theory the two regular pairs \(L=1/4,\ S=2\) and \(L=1/4,\ S=41/39\) both give \(R=82/35\) and \(d_+/d_-=25/16\). Their respective electric squares are \(59/4\) and \(236375/24336\).

Finally the countable exceptional set of shapes from Theorem 192 has a countable image under any of the scalar measurements just used. At a value outside this image every candidate extends only to its regular CCLP or KLR exterior. Conversely each candidate gives such an exterior by direct construction. For the fixed-\(e\) assertion, apply §171 at the electric maximum, where \(\nabla_\gamma\Delta=0\). It leaves at most countably many exceptional Laplacians. Each gives one \(p\) by (1049), then one \(J\) by the first equation of (1048), hence one projective direction. These two countability statements use the exterior angular equations and smooth and global continuation. The inverse, the exact multiplicity diagram, and the examples of distinct regular black holes use only the intrinsic data and explicit models. The threefold ambiguity is an ambiguity of the specified measurements within the standard family. [Fixed-electric-square comparison](supporting_derivations.md#171-a-single-electric-laplacian-determines-the-exterior-on-every-fixed-first-derivative-slice) · [Fixed-direction comparison](#192-exterior-uniqueness-at-every-prescribed-horizon-rotation-slope)

A further post-cutoff arXiv search returned seven papers, including the toric, exterior-timelike CKY theorem, a study of geodesics in the three-charge solution, and a separation of perturbations about an explicit rotating black hole. The retrieved abstracts contain neither an unrestricted classification nor a count of exteriors from the rotation direction and electric maximum. [December abstracts](../sources/search_rotation_electric_inverse_dec25.xml) · [Exact query](../sources/search_rotation_electric_inverse_dec25.url) · [December CKY theorem](https://arxiv.org/abs/2612.21238)


## 194. The minimal critical rotation bounds every STU scalar triple

**Theorem 194.** With the scalar values at the electric maximum prescribed, the critical negative rotation direction of (1054) is **strictly more negative for every nonminimal STU triple** than its value for the minimal theory. In particular every admissible negative integer direction from \(-2\) through \(-94\) gives exactly one lifted near-horizon reference for each positive electric maximum, in either theory. For each integer direction \(-95,-96,\ldots\), both the minimal theory and an open set of triples with three distinct STU scalars have an interval of electric maxima with three regular models. The count gives the complete exteriors away from the countable exceptional set of §192 at each fixed direction and triple.

More precisely, \(1-2R_\dagger\) increases strictly when \(h=\sum X^i\) and \(v=u/\sqrt h=(\sum1/X^i)/\sqrt h\) both increase weakly and at least one increases strictly. It tends to infinity when \(h\) tends to infinity anywhere in the physical scalar domain. On every nonconstant ray \(1/X^i=\exp(\lambda y_i)\) with \(\sum y_i=0,\ \lambda\ge0\), it increases continuously from the minimal value to infinity. Thus at any fixed \(R<R_{\dagger,\min}\) each such ray has exactly one threshold in \(\lambda\). Below it some open interval of peaks has three models. At it and above it all peaks have just one. This describes how varying the matter fields affects the sharp ambiguity even with \(R\) fixed.

### A real parameter with an ordered derivative

Retain \(B=1-2R>3,\ w=LS-h>0\) from §193. Set \(z=h/w,\ y=J/(2\sqrt{h+w})>1\). The physical equation (1050) is equivalent to
\[
 B\sqrt{y^2-1}=A y+C,\qquad A=3+4z,\quad C=2v\sqrt{z(1+z)},\qquad
                         0<z<(B-3)/4 .                                      \tag{1058}
\]
For every such \(z\) the positive root is \(y=(AC+B\sqrt{D+C^2})/D\), \(D=B^2-A^2>0\). It exceeds one and hence satisfies the unsquared equation. Defining \(f(z,v)=\sqrt{(1+z)/z}\,y\), the electric square on this fixed direction obeys
\[
 \frac{e/4-u}{2\sqrt h}=f(z,v)-\frac{h^{3/2}}{8z^2},\qquad
 \frac{1}{8\sqrt h}\frac{de}{dz}=f_z(z,v)+\frac{h^{3/2}}{4z^3}.              \tag{1059}
\]
The left endpoint has \(e\to-\infty\), the right endpoint \(e\to+\infty\). As always we retain \(e>0\). By (1050)–(1054), any zero or negative sign of the derivative in (1059) occurs with \(c>2\sqrt h\) and thus \(e>0\). Indeed \(F_c<0\), and the sign of \(de/dz\) at fixed \(B\) is the opposite of the sign of \(F_w\) at fixed \(c\), since \(w=h/z\). For \(c\le2\sqrt h\) the proof of §193 gave \(F_w<0\).

The mixed derivative \(f_{zv}\) is positive throughout this interval. Differentiate the explicit positive root to obtain
\[
 f_v=\frac{2(1+z)}{D}\left(A+\frac{B C}{\sqrt{D+C^2}}\right).                \tag{1060}
\]
Here \(A,C\) increase with \(z\), \(D\) decreases, and \(C/\sqrt{D+C^2}\) has strictly positive derivative \((D C_z+4AC)/(D+C^2)^{3/2}\). All factors in (1060) are positive. Consequently the right side of (1059) increases pointwise with either \(h\) or \(v\) while the other is fixed.

At a prescribed \(B\), a three-model interval exists exactly when the derivative in (1059) is negative somewhere. At its critical \(B=B_\dagger(h,u)\) the derivative is everywhere nonnegative and zero at one interior point. These facts follow either from (1054) or the two simple extrema of the electric curve in §193. Increasing \(h,v\) as described therefore excludes a three-model interval at every \(B\) up to and including the old critical value. Equality of the two critical values is also impossible because the new derivative is strictly positive there. The arithmetic-geometric mean gives \(h\ge3\) and \(u^2\ge3h\), with either equality only at the all-one triple. This proves the sharp universal ordering and the integer statements. The strict three-model inequalities persist under small perturbations of the equal triple.

For the divergence as \(h\to\infty\), keep \(B\) fixed. On its fixed \(z\)-interval the function \(-4z^3 f_z(z,\sqrt3)\) is bounded above. At zero the explicit formula gives \(f=B z^{-1/2}/\sqrt{B^2-9}+O(1)\), with a convergent series in \(\sqrt z\) after removing the leading power. At the other endpoint the positive numerator of \(y\) has a nonzero limit while \(D\) tends to zero linearly, so \(f_z\to+\infty\). On the middle compact intervals \(f\) is smooth. Now \(v\ge\sqrt3\) and \(f_{zv}>0\) make (1059) strictly positive for every \(z\) once \(h^{3/2}\) exceeds that finite upper bound. The critical \(B\) must eventually exceed each fixed \(B>3\).

At the critical point \(K_c<0\) and \(K_{ww}<0\), the latter because the positive root of \(K_w\) in §193 is simple and is a maximum. The two equations (1054) therefore give real-analytic dependence on \(h,u\) by the implicit function theorem. To check the ordering along logarithmic scalar rays, put \(t_i=\exp(\lambda y_i)/u\). Then \(v^2=2/(1-\sum_i t_i^2)\). The derivative of \(\sum t_i^2\) is twice the covariance of \(t_i\) and \(y_i\) in the probability weights \(t_i\). This covariance is positive for \(\lambda>0\), since its double-sum formula is a sum of \(t_i t_j(t_i-t_j)(y_i-y_j)/2\) with at least one strictly positive term. Also \(h=\sum_i e^{-\lambda y_i}\) has positive second derivative, zero first derivative at zero, and tends to infinity. The ray assertion follows.

A quantitative consequence concerns the electric width between the two folds. Put the width equal to zero when there is no three-model interval. Equations (1059) and the root count give
\[
 \frac{e_{\rm high}-e_{\rm low}}{8\sqrt h}
   =\int_0^{(B-3)/4}\left[-f_z(z,v)-\frac{h^{3/2}}{4z^3}\right]_+ dz .       \tag{1061}
\]
Indeed the interval of negative derivative is bounded by the local maximum and minimum of \(e(z)\), and there is only one such interval. The normalized width decreases strictly under the stated ordering whenever the smaller triple has positive width, until it is zero. As an example, for reciprocal scalars \((1/2,1,2)\) rational interval arithmetic gives \(-132<R_\dagger<-131\). At \(R=-128\) there is only one reference at every positive peak for this triple, while the equal triple at the same direction admits three at \(e=27\). [Exact sign checks, threshold certificate and independent numerical integrals](check_stu_rotation_threshold.py)


## 195. Exterior uniqueness with both the horizon rotation and electric maximum prescribed

**Theorem 195.** Work in physical STU with the inhomogeneous horizon, primitive-angle marking, smooth standard global-AdS end and globally hyperbolic conformal domain of §192. Fix **any admissible canonical rotation direction \(R\) and any positive electric maximum \(e=d_+^2/g^2\) simultaneously**. This includes every finite rational direction and the direction at infinity. In the two-dimensional space of positive scalar triples at the maximum, of product one, the subset which can admit a nonmodel exterior has **Hausdorff dimension at most one**. Off this subset the one, two or three regular black holes in §193 are the complete list. The result remains informative at a prescribed pair \((R,e)\) which other genericity results could exclude altogether.

There is a quantitative restriction after also prescribing the area. Write \(V=g^3|\mathcal H|/\pi^2\) for the dimensionless physical horizon area. For each \(e>0\) there is a single countable set of positive values, all algebraic over \(\mathbb Q(e)\), outside which the following holds **for every direction \(R\)**. At fixed \(R,e,V\), only countably many scalar triples can admit an exterior outside KLR. In particular **every \(V\) transcendental over \(\mathbb Q(e)\) passes the area test**. A finite horizon quotient is allowed at the outset. A nonexceptional exterior is the unquotiented KLR solution, with both rotations, timelikeness and separability. The algebraicity here bounds the possible exceptional *areas*. After fixing an area that passes the test, the further countable set of scalar triples is obtained by real-analytic angular tests.

There is also a result with one scalar ratio prescribed in place of the area. Order the three reciprocals \(1/X^i\) at the maximum and fix the ratio of the two largest, including equality. For **every finite positive slope** and every prescribed \(e\), at most countably many admissible values of the remaining scalar parameter can have a nonmodel exterior. For **every finite negative slope** this holds on the entire part of that scalar slice satisfying either \(R>R_\dagger(h,u)\) from (1054) or \(e\le4(u+2\sqrt h)\). In particular it holds for the full slice at all negative integer slopes from \(-2\) to \(-94\), or at any \(R<-1\) when \(e\le12+8\sqrt3\). For each other finite negative direction and peak it still holds for all sufficiently large values of the two largest reciprocals on that ratio. The unrestricted area and dimension statements above include the three-reference range and the infinite slope.

### Two coordinates at prescribed direction and peak

Put \(M_0=e/4,\ v=h-LS,\ t=L/S\) in the normalized root convention of (1041). For a finite slope, \(v>0\) at \(R>1\) and \(v<0\) at \(R<-1\). Equation (1048), after substituting \(u=(e+v^2)/4-L-S,\ h=LS+v\), gives
\[
 \frac{R-1}{L}-\frac R S=\frac{e+v^2}{2v},\qquad
 M=\frac{e+v^2}{4},\qquad h=LS+v,\qquad u=M-L-S .                           \tag{1062}
\]
Take \(s_0=\sqrt{S(S-L)}>0\) and \(A_0=s_0/M_0\). In terms of the area \(V_{\rm cov}\) in the same units on the spherical cover, (918) yields
\[
 V_{\rm cov}=\frac{16}{e^{3/2}A_0^2},\qquad
 S=\frac{s_0}{\sqrt{1-t}},\quad L=tS,\qquad
 \left(\frac{R-1}{t}-R\right)\sqrt{1-t}=s_0\,\frac{v^2+e}{2v}.               \tag{1063}
\]
For \(R>1\) the left side decreases strictly from infinity to zero on \(0<t<1-1/R\). For \(R=-r<-1\) its absolute value is \(((r+1)/t-r)\sqrt{1-t}\), again strictly decreasing from infinity to zero on \(0<t<1\). Both derivatives are strictly negative by differentiation of the two positive decreasing factors. Hence \((s_0,v)\) are global real-analytic coordinates on these *formal parameter surfaces*, with \(s_0>0\) and \(v\) ranging over the indicated half-line. Both spins \(a=S/M,\ b=(S-L)/M\) are positive. Physical data form the part where \(U_i=1/X^i\) are three positive roots of \(x^3-ux^2+hx-1\) and \(0<b<a<1\). The inequalities and equations of §172 then give precisely the regular references. The construction uses the ordinary real parameter domains for geometry. Only the angular coefficients are continued outside them.

As \(v\to0\) at fixed \(s_0\), (1063) gives \(L=2(R-1)v/e+O(v^2)\). For example multiply the last equation by \(tv\) and apply the simple-root theorem at \(t=v=0\). Thus \(a,b\to A_0,\ h\to0,\ u\to M_0-s_0\). At the opposite end \(|v|\to\infty\), \(t\to0,\ S\to s_0,\ a,b\to0\). At \(R=\infty\) take \(v=0,\ M=M_0,\ h=LS,\ u=M_0-L-S\) and use \((s_0,t)\), \(0<t<1\), with the same first two formulas of (1063) for the roots. The limit \(t\to0\) has the identical common-spin data. In this last case the parameter along a fixed-area curve can also be measured as \(h=s_0^2t/(1-t)\).

### An algebraic exceptional-area test common to all directions

Use the normalized angular operators of §192 separately at each order \(n\ge1\) and primitive character \((d_1,d_2)\). In a complex neighbourhood of any positive pair of spins their coefficients are analytic on the fixed Sobolev spaces there, and their Fredholm index is zero. The centered charges \(k_i=(3U_i-u)/M\) enter analytically even when the cubic has complex roots. A permutation of the roots is a constant species permutation on both sides of the linear system, preserving invertibility. For the moment take \(A_0>0\) with \(A_0\ne1\) and with three distinct roots at the common-spin endpoint. The excluded discriminant is \(-4[M_0(1-A_0)]^3-27=0\), so it adds only algebraic values of \(A_0\) over \(\mathbb Q(e)\).

At that endpoint temporarily call the common spin \(A\), and \(c_i=k_i/6\). With \(\sum_i U_i=M_0(1-A),\ \sum_{i<j}U_iU_j=0,\ \prod_iU_i=1\), direct expansion gives
\[
 \sum_i c_i^2=(1-A)^2/6,\qquad
 \sum_i c_i^3=(1-A)^3/36+3/(8M_0^3).                                        \tag{1064}
\]
On the degree-\(j\) harmonic put \(m=(d_1+d_2)/2,\ J_j=j(j+1),\ N=n^2,\ q=Am,\ \ell=A(J_j-m^2)\). The determinant \(D_{n,j,m}(A)\), normalized as in (380), is a polynomial in \(A\) over \(\mathbb Q(e)\). This follows by substituting (1064) in (380)–(381). Here \(j,m\) can be half-integral and \(|m|\le j\). Its coefficients at \(A=0\) give an explicit test that it is not identically zero:
\[
 \begin{split}
 D_{n,j,m}(0)
   &=N^3(N-1)^2\,[N(N-1)^2-4/M_0^3],\\
 D'_{n,j,m}(0)\big|_{\,4/M_0^3=N(N-1)^2}
   &=4N^4(N-1)^3(-3J_j+3m^2-1),\\
 D_{1,j,m}(A)&=-16(J_j-m^2)^2 A^2/M_0^3+O(A^3).                             \tag{1065}
 \end{split}
\]
The second row handles every possible positive tuned peak at \(n\ge2\), including peaks too small for the infinite slope to have physical data. The third handles \(n=1,j>0\). These are evaluations of harmonic polynomials at zero. No Fredholm operator or metric at zero spin is used. The physical plane wave and curvature recurrence giving (380) are in §§61,66. The verifier also obtains these coefficients from the independent eight-dimensional characteristic matrix (383). [Exact charged angular blocks](supporting_derivations.md#66-the-hopf-rotation-at-every-regular-homogeneous-stu-horizon) · [Fixed-area algebra and matrix controls](check_fixed_rotation_electric.py)

Discard the positive roots \(A_0\) of the nonzero polynomials (1065), meaning the polynomials \(D_{n,j,m}(A)\) defined by (380), at every allowed order and harmonic except \(n=1,j=0\). Together with the two elementary exclusions above this is a countable set contained in the algebraic closure of \(\mathbb Q(e)\) and independent of \(R\). At a remaining common spin each fixed-character map is invertible except for the monopole treated next. Indeed it splits in the spherical harmonics. Ellipticity and index zero make absence of all harmonic kernels sufficient. The same argument gives a bounded inverse on the complementary harmonics when the monopole is retained.

At \(n=1,j=0\) the character is trivial. The constant gravitational input and its output have already been removed as the radial scale in (247)–(248). The two constant magnetic inputs have a genuine singular block at the formal endpoint, for every \(A_0\). To resolve it on the actual area curve, compress the Maxwell rows onto the constants in the common-spin angular measure. Denote by \(\Pi\) the projection onto the traceless species plane, and set \(T_U=\Pi\operatorname{diag}(U_i)|_{\sum x_i=0}\). On a constant the operator \(L_{\rm ang}\) in (245) vanishes. The angular average of \(C_0=(1-G'')/3\) is \((1+a+b)/3\) because the measure on invariant functions is a constant multiple of \(d\eta\). It follows from (245) that the exact mean magnetic block and its determinant are
\[
 \mathcal M_{\rm av}=\frac2M(T_U+L I/2),\qquad
 \det\mathcal M_{\rm av}
  =\frac4{M^2}\left[\frac{h+Lu}{3}+\frac{L^2}{4}\right]
  =\frac4{3M^2}(v+LM-L^2/4) .                                               \tag{1066}
\]
Here \(\operatorname{tr}T_U=2u/3,\ \det T_U=h/3\). At \(L=0\) the block has one simple zero since \(u=M_0(1-A_0)\ne0\). The other harmonics decouple there, and their complement is invertible. The couplings to and from this complement are \(O(L)\) in operator norm, so its correction to the two-by-two Schur complement is \(O(L^2)\). Consequently the first derivative of the reduced determinant is that of (1066). At a finite slope it is \(4(R+1)/[3M_0(R-1)]\) with respect to \(L\). At infinity it is \(4/(3M_0)\). Both are nonzero. This proves actual injectivity somewhere along the area curve for each order and character, including this singular monopole.

### Continuation along the area curve and dimension of the exception

For fixed \(A_0\) outside the stated countable set, the root discriminant on each signed \(v\)-curve, or on the \(t\)-curve at infinity, is analytic and nonzero at its common-spin endpoint. Its real zeros are discrete. Across each such point continue the *parameters of the angular operator* on a small complex detour avoiding the discriminant, so its three roots remain locally analytic. On any compact real subinterval only finitely many detours are needed. Positivity of both real spins allows them to be taken in Fredholm neighbourhoods of the original intervals. At the other end of a detour any change of labeling is just a permutation. A finite-dimensional kernel reduction therefore gives discrete noninvertibility on every regular real interval: an interval of zeros would continue through the chain to contradict invertibility near the common-spin endpoint. One may include every real discriminant point among the exceptions for this curve. This argument establishes no analytic extension of a physical black hole across any of these points.

The Cartan divisors used in §192 are also discrete on each such curve. At finite \(R\), \(q=(ad_1+bd_2)/2\to0\) as \(|v|\to\infty\), so it cannot be identically \(\pm n,\pm(n+1)\). For the positive-weight time-curvature monomials the condition \(q=n-1\) is likewise discrete when \(n>1\), and \(q>0\) excludes \(n=1\). Complex conjugation gives the negative-weight version. At \(R=\infty\), \(q=A_0[d_1/\sqrt{1-t}+d_2\sqrt{1-t}]/2\) is nonconstant for every nontrivial character. These forms depend only on the positive spins and continue across the charge discriminant. Taking the countable union over orders and characters, the horizon comparison, smooth collar equality and global model identification are now exactly as in §192. Thus on each fixed-area curve outside the arithmetic exclusion there are at most countably many remaining exceptional parameters. Each parameter determines one unordered scalar triple from the cubic. For a physical area \(V\), allow \(V_{\rm cov}=d_{\rm cov}V\) for every positive integer covering degree. By (1063) the union of the additional possible exceptional areas is still countable and algebraic over \(\mathbb Q(e)\). [Horizon jets to a smooth collar](supporting_derivations.md#22-smooth-continuation-from-spherical-horizon-jets) · [Covering degree and positive exterior scale](supporting_derivations.md#27-global-identification-without-a-compact-spatial-quotient)

To obtain the dimension bound, use the real two-dimensional coordinates \((s_0,v)\), or \((s_0,t)\) at infinity. Away from the charge discriminant the local finite-dimensional reductions for each order and character have analytic determinants in both variables. None can vanish on an open set: such a set would contain an interval in an area curve outside the countable exclusion just proved. The discriminant and the Cartan and time divisors used here also have empty interior by the same argument. Every zero of a nonidentically-zero real-analytic function in two variables lies on a locally regular zero curve of one of its derivatives. Choose one fewer derivative than a nonvanishing derivative of least order at the point and apply the implicit function theorem. For a complex determinant a nonidentically-zero real or imaginary part suffices. Second countability and the countably many orders and modes bound the entire exceptional locus by a countable union of analytic arcs and points. The excluded area lines themselves can be added to this bound. The map to \((h,u)\) is real-analytic and locally Lipschitz by (1062)–(1063), so the image has Hausdorff dimension at most one. On the distinct-scalar chamber the inverse root map from \((h,u)\) is locally analytic and selecting the order fixes the permutation. Repeated scalars lie on finitely many further smooth curves. This proves the dimension assertion in ordinary logarithmic coordinates for the scalar fields. It also shows that, except at countably many fixed values of a ratio of two ordered scalars, the exceptional triples on each ratio curve form at most a countable set. A nonconstant analytic ratio has discrete level sets on each parametrized arc, and only countably many arcs can carry a constant ratio.

### Every prescribed scalar ratio on a physical large-scalar tail

Here is the additional result for each specified ratio, including ratios which that last arc argument might exclude. For \(\alpha\ge1\) and \(s^3\ge\alpha\) write the ordered reciprocals as \((\alpha s,s/\alpha,s^{-2})\), and put \(k=\alpha+\alpha^{-1}\). Thus \(h=s^2+k/s,\ u=ks+s^{-2}\). At any fixed finite \(R,e\), on the tail \(s\to\infty\) there is a regular branch with \(P=LS/h\to P_0=(R-1)/(R+1)>0\). To check this including the scale of the errors, define \(J=e/4-u+h^2(1-P)^2/4\). Equation (1048) divided by \(hJ\) reads
\[
 (2R-1)(1-P)\sqrt{1-4hP/J^2}=1+3P+4uP/J .                                  \tag{1067}
\]
In \(1/s\) near zero both sides are analytic near \(P_0\). Indeed \(J/h^2\to(1-P_0)^2/4>0\). The limiting equation has derivative \(-2(R+1)\ne0\) after moving the right side to the left. The simple-root theorem gives \(P=P_0+O(s^{-3})\) and a genuine physical tail with \(J>2\sqrt{hP}\). The regular root formulas now yield \(S\asymp s^4,\ L=O(s^{-2}),\ M\asymp s^4,\ \epsilon=u/M\asymp s^{-3}\). Both spins differ from \(1-\epsilon\) by \(O(\epsilon^2)\) as in (1044). The fractions \(U_i/u\) differ by \(O(\epsilon)\) from \((\alpha/k,\alpha^{-1}/k,0)\).

The projected derivative (1045)–(1046) at that limiting triple is still invertible for every character. The compression of \(\operatorname{diag}(t_1,t_2,0)\) on the traceless species plane is positive definite whenever \(t_1,t_2>0\), with determinant \(t_1t_2/3\). Also \(\lvert t-\mathbf1/3\rvert^2<2/3\). These were the only strict inequalities required in the two central degrees. The operator with equal spins \(1-\epsilon\) and these limiting fractions has inverse cost \(O(1/\epsilon)\) for each fixed order and character. The true unequal-spin operator differs from it by \(O(\epsilon^2)\), including the error in the centered charges. The Cartan and time weights satisfy \(q=m-m\epsilon+O(\epsilon^2)\). Thus on every connected real-analytic branch of this scalar-ratio slice reaching this tail the discrete-exception proof of §192 applies. This calculation works also for \(\alpha=1\), since the reciprocal scalars on the ray are explicitly labeled analytic functions.

For \(R>1\) the root at fixed peak is unique and simple by the strict derivatives in §193. Its existence condition \(e>4u-h^2\) cuts out a connected upper interval in \(s\). In detail \(4u-h^2=-s^4+2ks-(k^2-4)/s^2\). The negative derivative has the sign of \(2y^2-ky-(k^2-4)\) for \(y=s^3\ge\alpha\). This polynomial is increasing there and at \(y=\alpha\) equals \(1-\alpha^{-2}\ge0\). For \(R<-1\), both \(u,h\) increase on this ordered ray. So does \(u/\sqrt h\): the normalized fractions are \((\alpha,\alpha^{-1},x)/(k+x)\) with \(x=s^{-3}\le\alpha^{-1}\), and the derivative of their squared norm sum in \(x\) has the sign of \(kx-(\alpha^2+\alpha^{-2})\le0\). The identity following (1060) proves the claim. By §194, once \(R>R_\dagger(h,u)\) it remains so out to infinity. Likewise \(e\le4(u+2\sqrt h)\) persists. In either region the unique root has \(F_w<0\), by §193, and depends real-analytically on \(s\). Their union is a connected upper interval, with a possible first endpoint adding at most one exception. The threshold \(e\le12+8\sqrt3\) uses \(u,h\ge3\). This proves the prescribed-ratio statements without a genericity restriction on the ratio itself.

The post-cutoff query for gauged supergravity, supersymmetric black holes and near-horizon geometries returned the toric CKY uniqueness theorem and two analyses of particle or geodesic motion on explicit metrics. It located no fixed-direction and fixed-peak theorem of this kind. [December records](../sources/search_fixed_direction_electric_dec25.xml) · [Exact query](../sources/search_fixed_direction_electric_dec25.url) · [Independent fixed-peak verifications](check_fixed_rotation_electric.py)


## 196. A sharp local obstruction at fixed rotation, electric maximum and area

**Theorem 196.** In STU fix any negative rational canonical direction \(R=-J/I<-1\), where \(0<I<J\) are coprime positive integers, and any electric maximum \(e=d_+^2/g^2>0\). In the two-dimensional space of horizon scalar values at the maximum, the set allowing a smooth supersymmetric outer collar with only one compatible rotation on the spherical cover has **Hausdorff dimension exactly one and is dense**. It contains analytic arcs in every open scalar neighbourhood. The exhibited collars can agree with a regular KLR model through any prescribed finite transverse order. Their explicit continuations have a nonzero boundary Maxwell source. The dimension lower bound concerns collars. Only the upper bound of §195 applies to possible nonmodel exteriors with a standard end.

The construction also holds at fixed sphere-cover area. On **every** nonempty open physical interval on the area curve (1063), a dense countable subset admits these collars, with the direction, peak and area all unchanged. This includes areas transcendental over \(\mathbb Q(e)\), where Theorem 195 bounds the possible nonmodel **standard-ended** scalar triples by a countable set. One fully specified such area has \(R=-13/2,\ e=135/4\) and the exact expression (1070) below.

### Identifying a physical resonance directly from the horizon fields

Let \(v=h-p<0,\ p=LS\). From (1062), the radial weight of the primitive holomorphic character annihilating this rotation is simply
\[
 D=\frac{Ia+Jb}{2}=\frac{(I+J)S-JL}{2M}=-\frac{I p}{v}
                    =\frac{I p}{p-h}>I .                                     \tag{1068}
\]
Thus the relative polar electric Laplacian (1049) and the scalar sum \(h\) measure the weight. At fixed area \(s_0^2=S(S-L)\), \(D\) is analytic in \(v\) throughout the negative half-line. As \(v\to0^-\) its limit is \((I+J)A_0/2>0\) by the spin expression, and as \(v\to-\infty\) it tends to zero. The second limit may be outside the physical scalar domain. It proves that the analytic function cannot be constant on any open physical subinterval. The inverse image of the positive rationals is therefore countable and dense on each such interval.

If \(D\) is rational, take a positive multiple \(k(I,J)\) with \(kD\) integral and at least two. The deformation (116) by the real part of a holomorphic primitive of that character is an exact timelike supersymmetric solution on the outer collar. Its angular logarithmic phase is zero in future ingoing coordinates and \(kD\) is its positive integer radial power. The perturbed fields extend through the axes and future horizon; their first nonmodel dilation order is \(kD+1\). Varying the multiple at the **same** datum gives agreement to any prescribed finite order. The unequal-spin base has only two compatible angular translations, and preservation of the nonzero time curvature leaves their one-dimensional subalgebra of kernel weight \((I,J)\). Equation (118) gives a nonzero boundary helicity on the explicit continuation. Conversely, in the fixed model base, scalar and basic magnetic sector of §24, any nonzero smooth holomorphic time-curvature germ must have a positive integer multiple of this weight, and hence \(D\) must be rational. [Nonlinear fields and future extension](supporting_derivations.md#23-dense-exceptional-parameters-with-exact-deformations) · [Necessity for fixed basic data](supporting_derivations.md#24-all-smooth-reconstructions-with-the-model-base-and-magnetic-data)

At every physical parameter outside the angular exceptional set in §195, comparison of the jets and §22 give a signed-scale model on the lifted collar. Those two steps need only the smooth horizon, so a collar with just one compatible rotation lies in the dimension-at-most-one set proved there. For the converse bound and density, take any open set of distinct ordered scalar triples. Each is attained at the specified \(R,e\) by §193. Its inverse image contains a nonempty open physical set in \((s_0,v)\) by the simple positive scalar roots and the strict spacetime regularity inequalities. The analytic map from these two variables to \((h,u)\) has finite fibers, at most three by §193. It must have rank two on a dense open portion, since an open subset of smaller maximum rank would have positive-dimensional fibers by the constant rank theorem. The derivative \(D_v\ne0\) also holds on a dense open portion, by the fixed-area nonconstancy. On a patch satisfying both conditions, nearby regular rational levels of \(D\) supply analytic arcs, carried diffeomorphically into the scalar plane. This proves the lower bound and density. Neighbourhoods of a repeated-scalar triple contain distinct triples, so the density includes the chamber boundaries.

There is a useful arithmetic obstruction in the fixed basic sector. At fixed \(e,h\) and rational \(D>I\), (1068) gives
\[
 p=\frac{D h}{D-I},\quad v=-\frac{I h}{D-I},\quad M=(e+v^2)/4,\qquad
 (I+J)S^2-2MD\,S-Jp=0,\quad L=p/S .                                        \tag{1069}
\]
This quadratic has exactly one positive root. Once regularity is checked, its \(u=M-L-S\) selects the unordered scalar triple. In particular \(V_{\rm cov}/\sqrt e=1/(S^2-p)\) is algebraic of degree at most two over the field \(\mathbb Q(e,h)\) for every nonzero smooth deformation in this sector. The same degree bound holds for a physical finite quotient's normalized area after division by its integer degree. This obstruction to the holomorphic deformation leaves other transverse equations at exceptional data open.

### An exact one-rotation collar at a transcendental area

Let \(\xi=\sum_{j=1}^{\infty}10^{-j!}\), so \(0<\xi<1\). It is transcendental: the \(n\)-th rational truncation has denominator \(q_n=10^{n!}\) and error below \(2q_n^{-(n+1)}\). For an integer polynomial of degree \(d\) vanishing at \(\xi\), its nonzero values at these distinct truncations would have magnitude at least \(q_n^{-d}\) but at most a fixed multiple of that error. A nonzero polynomial cannot vanish at infinitely many truncations. Fix \(I=2,\ J=13,\ e=135/4,\ D=4\) and define
\[
 \begin{split}
 v&=-7/2-10^{-6}\xi,\qquad p=-2v,\qquad h=-v,\qquad M=(e+v^2)/4,\\
 S&=\frac{8M+\sqrt{64M^2+780p}}{30},\qquad
 L=p/S,\qquad u=M-L-S,\qquad V_{\rm cov}=\frac{\sqrt e}{S^2-p}.
 \end{split}                                                                 \tag{1070}
\]
Equations (1062), (1068) give exactly the specified \(R,e,D\). To check regularity over the whole interval \(-7/2-10^{-6}\le v\le-7/2\), bracket the positive root of \(15S^2-8MS-13p\) between \(6.999\) and \(7.001\) by direct substitution. Then \(0.999<L<1.001,\ 3.498<u<3.503,\ 3.5\le h\le3.500001\). The cubic \(x^3-u x^2+hx-1\) has respective signs \(-,+,+,-,-,+\) at \(2/5,3/5,9/10,11/10,19/10,21/10\). Its three positive distinct roots supply the reciprocal scalars. The physical interval has \(0<L<S\) and \(e>0\), giving a regular standard KLR reference by (920)–(921). Its deformed one-rotation continuations instead have boundary Maxwell helicity \(\pi^2\varepsilon^2/1365\) for this first character.

If \(A=S^2-p\) were algebraic, (1069) would imply
\[
 [(I+J)A+Ip]^2=4M^2D^2(A+p).
\]
On putting \(p=-Dv/I,\ M=(e+v^2)/4\), the difference is a polynomial in \(v\) over the algebraic numbers with nonzero degree-five coefficient \(D^3/(4I)\). This contradicts the transcendence of \(v\). Thus the specific area in (1070) is transcendental over \(\mathbb Q(e)\). The fixed-area curve through it has an open physical interval because the scalar roots are simple and positive. Theorem 195 applies at this very area, although infinitely many smooth symmetry-breaking collar germs exist at the displayed member. The explicit deformations fail the source-free boundary condition, and exhaustion of the physical exteriors at that particular scalar triple remains unresolved. [Exact inequalities and an independent primitive-metric calculation](check_fixed_area_collars.py)


## 197. Exterior uniqueness with any two of direction, electric maximum and area prescribed

**Theorem 197.** In the setting of Theorem 195, fix **any two** of the three quantities \(R,\ e=d_+^2/g^2,\ V=g^3|\mathcal H|/\pi^2\). The direction \(R\) uses the primitive marking on the sphere cover. The area \(V\) is measured on the physical cut. For each such pair the inhomogeneous STU horizon data admitting a non-KLR exterior lie in a set of Hausdorff dimension at most one on the two-dimensional parameter surface. This includes each prescribed area, even when the other fixed measurement is an algebraically related electric peak. Sections 192 and 195 give the case \((R,e)\). In each case the parameter surface refers to regular lifted horizon data, with the permissible finite quotients included by a countable union. The bound also holds for the resulting exceptional *measurements*, for example the remaining one of \(R,e,V\) together with the three scalar values at the peak. At the other data both exterior rotations, strict timelikeness and separability follow.

Several one-dimensional consequences give arithmetic tests that do not require knowing the zeros of an infinite-dimensional angular operator.

* For each \(e>0\), the area exclusions in §195 satisfy \([\mathbb Q(e,V^2):\mathbb Q(e)]\le16\). For each \(V>0\), the electric peak exclusions satisfy \([\mathbb Q(V,e):\mathbb Q(V)]\le48\). The exclusions in either direction form a countable set independent of \(R\). If either degree exceeds the indicated bound, including a transcendental extension, at most countably many scalar triples can admit a nonmodel exterior at the prescribed \(R,e,V\).
* Fix any \(e,V>0\), allowing both to be rational. Outside at most countably many directions there are at most countably many exceptional lifted horizon data at each direction. A second measurable quantity \(v\), given by (1075), has a stronger test. The values of \(v\) to exclude form a countable set of algebraic degree at most 128 over \(\mathbb Q(e,V)\). For every other \(v\), at most countably many lifted horizon data on the fixed \(e,V,v\) slice can have a nonmodel exterior. At finite covering degree \(d\) the degree bound for \(v\) is 32 over the slightly larger field \(\mathbb Q(e,s_0)\), where \(s_0^2=\sqrt e/(dV)\).

These are bounds on possible exceptional values. An algebraic degree below a cutoff does not imply existence of a second exterior.

### The common-spin determinant with both scalar invariants free

At equal formal spins \(a=b=A>0\), the normalized root data have \(L=0,\ S=AM,\ u=M(1-A)\). Write \(h=\sum_{i<j}U_iU_j,\ u=\sum_i U_i\) with \(U_1U_2U_3=1\). Only the angular operator needs these formal data to vary beyond the physical range. The two charge invariants in (380) are
\[
 x=h/M^2,\qquad z=M^{-3},\qquad
 r_c=(1-A)^2/6-x/2,\qquad h_c=(1-A)^3/36-(1-A)x/8+3z/8 .                 \tag{1071}
\]
Indeed \(c_i=(U_i-u/3)/(2M)\). Taking their second and third power sums gives (1071).

Put \(N=n^2,\ k=m^2,\ l=j(j+1)-m^2\) for the angular representation in §195. Substitute \(q=Am,\ \ell=Al\) and (1071) in (380)–(381). The determinant polynomial has the form \(D=C(A)+x X(A)+x^2Y(A)+z Z(A)\). The respective degrees in \(A\) are bounded by \(16,11,6,10\), independent of the order and harmonic. For \(n\ge2\), \(D(0,0,0)=N^4(N-1)^4\ne0\). At \(n=1\), multiplication gives
\[
 \begin{split}
 C(A)&=16l^2(l^2-2l-4k)A^4+O(A^5),\\
 X(A)&=16l(4k-2l^2+l)A^3+O(A^4),\\
 Y(A)&=16(l^2-k)A^2+O(A^3),\qquad
 Z(A)=-16l^2 A^2+O(A^3).
 \end{split}                                                                \tag{1072}
\]
When \(m=0,j=1\) one has \(l=2\) and \(C(A)\) is identically zero. The coefficient program substitutes (1071) directly in the quartic and also compares the asymptotic values with the independent eight-by-eight angular matrix (383). [Angular determinant and underlying matrix](supporting_derivations.md#66-the-hopf-rotation-at-every-regular-homogeneous-stu-horizon) · [Reproducible polynomial and matrix calculations](check_paired_horizon_measurements.py)

For \(j>0\) one has \(l>0\). The only allowed harmonic with \(l^2-2l-4k=0\) is \(j=1,m=0\). For integer \(j,m\), the two integers \(l-1-2m,\ l-1+2m\) have product one, hence are equal, giving \(m=0,l=2\). For both \(j,m\) half-integral and nonintegral, \(2(l-1)\) is odd and \(4m\) even. Their difference of squares cannot equal four. The removed gravitational scale and the remaining magnetic constant at \(n=1,j=0\) are handled separately below.

### Prescribing the area and rotation

Use the formal endpoint on the fixed-\(R,e\) area curves of (1062)–(1063), including the curve for \(R=\infty\). Set \(V_c=dV\), the volume on the cover. At this endpoint \(h=x=0,\ M=e/4\), and
\[
 V_c=\frac{16}{e^{3/2}A^2},\qquad z=\frac{V_c^2 A^4}{4},\qquad
                             e^3=\frac{256}{V_c^2 A^4}.                       \tag{1073}
\]
For each *fixed* \(V_c\), the polynomial \(C(A)+(V_c^2/4)A^4Z(A)\) has degree at most 16 over \(\mathbb Q(V_c)\). At \(n\ge2\) its constant is nonzero. At \(n=1,j>0\) the first line of (1072) has a nonzero fourth-degree coefficient except in the neutral dipole. For that harmonic \(C=0\) and the sixth-degree coefficient is \(-4l^2 V_c^2\ne0\). This proves nonidentity for every given cover area. The elementary exclusions used in §195 are \(A=1\) and the vanishing of \(16(1-A)^3+27V_c^2 A^4\), also bounded in degree. At the remaining endpoints the magnetic constant at order one lifts by the nonzero derivative (1066), on *every* fixed direction including infinity. Thus the necessary exclusions in \(A\) are countable, all of degree at most 16. Equation (1073) gives degree at most 48 in \(e\) over \(\mathbb Q(V)\). Conversely, holding \(e\) fixed gives degree at most 16 in \(A\) over \(\mathbb Q(e)\) by (1065) and (1071). Since \(V_c^2=256/(e^3A^4)\), the same bound holds in \(V^2\). Multiplication by a positive integer degree \(d\) preserves both base fields in these bounds.

For a prescribed \(R,V_c\) the two real coordinates in (1062)–(1063) are now \(e>0\) and \(v\) on its signed half-line, or \(e,t\) at \(R=\infty\). They are analytic by strict monotonicity in (1063). At every \(e\) outside the countable exclusion the discrete-exception proof of §195 applies to its entire curve. The closed angular exceptional loci come locally from real-analytic determinants in two variables away from the charge discriminant. None contains an open patch, since such a patch intersects a nonexcluded \(e\)-curve in an interval. The same holds for the scalar discriminant and elementary frequency equations. As in §195 their zero sets are contained in countably many smooth analytic arcs and points. The countably many excluded \(e\)-curves may themselves be included in this cover. This proves the claimed dimension bound at each prescribed \(R,V\), irrespective of the area.

### Prescribing the electric peak and area with the direction free

This pair requires an independent nonidentity argument because (1073) now fixes a single \(A\) at the endpoint used previously. Fix \(V_c=dV\), \(\sigma=\sqrt e/V_c\), and \(s_0=\sqrt{\sigma}>0\). There is a rectangular formal parameter surface \(v\in\mathbb R,\ 0<t<1\), with
\[
 \begin{split}
 S=s_0/\sqrt{1-t},\quad L=tS,\quad p=LS=S^2-\sigma,\quad
 M=(e+v^2)/4,\quad h=p+v,\quad u=M-L-S,\\
 a=S/M,\quad b=(S-L)/M,\qquad
                       [R:1]=[\,vS+2Mp:v(S-L)\,].
 \end{split}                                                                \tag{1074}
\]
On the physical part these formulas follow from (1041), (1062) and the volume formula. Conversely simple positive scalar roots and the regular inequalities give a regular KLR reference by (918)–(921). The projective expression is regular also at \(v=0\), where \(p>0\). Each value of \(v\) used here has a direct horizon interpretation. With the divergence-of-gradient Laplacian and \(h=\sum_i X^i\) at the peak one has
\[
         v=h-p=h+\frac{3}{8g^2h}
                 \left.\operatorname{div}_{\gamma}\nabla_\gamma
                                      \log(\Delta/g)\right|_{\max}.           \tag{1075}
\]
This only uses (1049).

At \(t=0\) the two formal spins now coincide at \(A=s_0/M\) and \(h=v\). The cubic discriminant there is
\[
 -4b_0(v^2/4+b_0)^2+v^3/2+18b_0v-27,\qquad b_0=e/4-s_0.
\]
It is nonidentically zero even if \(b_0=0\). Substituting \(A=s_0/M,\ x=v/M^2,\ z=M^{-3}\) in \(D\) and clearing \(M^{16}\) gives a polynomial in \(v\) of degree at most 32 over \(\mathbb Q(e,s_0)\). Indeed each term \(A^k x^i z^j\) contributes a constant times \(v^i M^{16-k-2i-3j}\) and both exponents are bounded as stated by the four degrees above.

To see that the polynomial is nonzero for every \(e,s_0>0\), take \(y=1/v\to0^+\). The exact expressions are \(A=4s_0y^2/(1+ey^2),\ x=16y^3/(1+ey^2)^2,\ z=64y^6/(1+ey^2)^3\). For \(n\ge2\) the determinant has a nonzero constant limit. At \(n=1,j>0\), the \(A^4\) term gives the first nonzero coefficient except in the neutral dipole. In that dipole \(C=0,\ X(A)=-192 A^3+O(A^4)\). Thus
\[
  D=-192A^3x+O(y^{10})\quad (n=j=1,\ m=0),\qquad
                    \det\mathcal M_{\rm av}=\frac{4v}{3M^2}
                    \quad(n=1,\ j=0,\ t=0).                                 \tag{1076}
\]
The first term in the first formula has order nine in \(y\). The second formula follows by (1066) with \(L=0,h=v\), after removal of the radial scale. These evaluations are of finite polynomials. No inverse on a singular zero-spin link is required.

Exclude all positive-order harmonic polynomial zeros in \(v\), the discriminant zeros and \(v=0\). The resulting countable set has degree at most 32 over \(\mathbb Q(e,s_0)\). Since \(s_0^4=e/(dV)^2\), its degree over \(\mathbb Q(e,V)\) is at most 128, uniformly over \(d\). At every other \(v\) the fixed-character elliptic angular maps are invertible on the common-spin link, including the reduced order-one monopole. Along the whole \(0<t<1\) curve the two spins stay positive. The charge-root discriminant is analytic, with discrete zeros, and the small complex continuations around them used in §195 apply. Moreover \(q=\frac{s_0}{2M}[d_1/\sqrt{1-t}+d_2\sqrt{1-t}]\) is nonconstant for every nontrivial character \((d_1,d_2)\). Thus each Cartan or time-curvature divisor is discrete or empty. Every first transverse difference from the signed-scale model is excluded away from a countable set of \(t\). Sections 22 and 27 give the smooth and global comparisons, respectively. [Angular Fredholm domain and jet comparison](#transverse-equations-with-a-nonzero-angular-weight) · [Smooth continuation](supporting_derivations.md#22-smooth-continuation-from-spherical-horizon-jets) · [Global continuation](supporting_derivations.md#27-global-identification-without-a-compact-spatial-quotient)

The two-dimensional real-analytic zero-set argument used for \((R,V_c)\) now applies to \((v,t)\) at *each* prescribed \(e,V_c\). To count exceptional directions one may cover each zero set by countably many analytic arcs as in §195. The projective map (1074) is analytic. On each arc it is either constant or has discrete level sets. After omitting the countably many constant values, each direction therefore meets the possible exceptional locus in at most countably many points. In passing to actual measurements, on simple positive scalar roots the parameter-to-data maps are locally analytic. At a double root the other simple root is analytic across the discriminant, and the double root there equals \((u-U_{\rm simple})/2\). At a triple root all reciprocals are one. These local formulas show the dimension bounds in measured coordinates, including repeated scalars. Taking the countable union over the positive covering degrees finishes the proof.

The December search for supersymmetric black holes with horizon data, horizon area or uniqueness returned one CKY theorem under toricity and exterior timelikeness, one paper on geodesics and one on four-dimensional thermodynamic topology. The abstracts contained no result for every fixed measurement pair. [December abstracts](../sources/search_fixed_area_peak_inverse_dec25.xml) · [Exact arXiv query](../sources/search_fixed_area_peak_inverse_dec25.url)


## 198. A sharp horizon area bound forces exterior rotations

**Theorem 198.** Fix \(g>0\) and a smooth compact connected supersymmetric future horizon in minimal gauged supergravity or physical STU. Give its squared peak electric strength \(e=d_+^2/g^2>0\) and the scalar values \(X^i\) at that peak. Write \(h=\sum_iX^i,\ u=\sum_i1/X^i\). In minimal theory \(h=u=3\). Let \(s_h\) be the unique positive solution of \(s_h^3-hs_h-2=0\), and put
\[
                         e_{\rm crit}=4u+8s_h-4/s_h^2.                       \tag{1077}
\]
For \(e>e_{\rm crit}\) there is a sharp finite upper bound \(V_*(e,h,u)\) on the **physical** area \(V=g^3|\mathcal H|/\pi^2\), given by (1080). Equality forces a three-sphere cut with one particular inhomogeneous near-horizon geometry. For \(0<e\le e_{\rm crit}\), **every positive physical area** occurs already among the regular inhomogeneous global-AdS reference black holes at the prescribed scalars and peak. These assertions use the intrinsic horizon classification and the explicit reference metrics. They hold without an exterior rotational, causal-completion or separability hypothesis.

In minimal theory the transition is **exactly \(e_{\rm crit}=27\)**. In STU \(e_{\rm crit}\ge27\), with equality precisely at the unit scalar triple. If the scalars are left free in STU, every fixed positive peak admits arbitrarily large areas. In both theories and on every specified scalar triple, for **all but at most countably many \(e>e_{\rm crit}\)** equality in the bound identifies the *entire exterior* as the regular model under the conformal-domain and causal hypotheses of §26. This gives strict exterior timelikeness, two rotations and separability. There are also individual arithmetic tests for the two exterior rotations. With \(F=\mathbb Q(h,u)\), at saturation they follow whenever \(e\) has degree greater than six over \(F\), including transcendental \(e\). In minimal theory degree greater than three suffices. The two rotations follow also at the rational measurements **\(e=28\) in minimal theory** and **\(e=32\) in STU with reciprocal scalars \((1/2,1,2)\)** when their respective area bounds are saturated. At these last two examples the proof of toricity does not establish separability or complete exterior uniqueness.

A related inverse concerns all inhomogeneous horizons. At fixed \(e\), scalar triple and sphere-cover area, there are at most two possible lifted horizons and regular reference black holes, and their intrinsic rotation directions always distinguish them. The bound of two is attained. Thus a single area measurement separates the three inequivalent regular black holes that can otherwise have identical peak, direction and scalars in §193.

### Reduction to a one-variable maximum

First take a nonconstant electric strength. With \(p=LS,\ J=L+S,\ 0<L<S\) as in (1048), the direct intrinsic formulas give \(e=4(u+J)-(h-p)^2,\ V_c=\sqrt e/[S(S-L)]\). Here \(V_c=dV\) is the dimensionless sphere-cover area. Given \(e,V_c\), put \(\sigma=\sqrt e/V_c\). Necessarily \(S>\sqrt{\sigma},\ L=S-\sigma/S,\ p=S^2-\sigma\). The entire inverse is the real equation
\[
             e=F_\sigma(S)=4u+8S-4\sigma/S-(S^2-\sigma-h)^2,\quad
                               S>\sqrt{\sigma}.                              \tag{1078}
\]
Every such root supplies the full cut and a regular CCLP or KLR black hole with a standard end. In particular no further horizon regularity inequality discards a root after \(e>0\) and \(0<L<S\) have been imposed. The explicit reconstruction gives two positive spins below one, positive scalars, a regular future horizon and a global exterior time function. [Primitive horizon metric and fields, §2.3](https://arxiv.org/abs/2311.06124) · [Realization and exterior regularity, §172](supporting_derivations.md#each-retained-root-gives-a-regular-global-ads-model)

Write \(w=S^2-\sigma-h\). The derivative of \(F_\sigma\) is \(8+4\sigma/S^2-4Sw\). It is positive for \(w\le0\) and strictly decreasing for \(w\ge0\), with derivative \(-8\sigma/S^3-4(2S^2+w)\). As \(S\to\infty\) it tends to minus infinity. Hence for each \(\sigma\ge0\) there is just one strict interior maximizer \(S_*(\sigma)\), with \(w>0\) and strictly negative second derivative. For \(\sigma>0\), the limiting value at the excluded left endpoint is \(F_{\rm left}=4u+4\sqrt{\sigma}-h^2\). Denote the maximum by \(E(\sigma)\). If \(F_{\rm left}<e<E(\sigma)\) there are two roots, if \(e>E(\sigma)\) there are none, and in the remaining cases with \(e>0\) there is one. The same root count includes \(e=F_{\rm left}\) because the endpoint is excluded.

At the maximum, \(w=2/S+\sigma/S^3\). Implicit differentiation gives
\[
          E'(\sigma)=-4/S_*+2w=2\sigma/S_*^3,\qquad E(0)=e_{\rm crit}.        \tag{1079}
\]
At zero the stationarity equation reduces to \(S^3-hS=2\), with \(S>\sqrt h\). The cubic has only this one positive root since its negative values for \(0<S\le\sqrt h\) are less than two in \(S^3-hS\). The maximum grows to infinity, since \(F_{\rm left}\to\infty\). Thus \(E\) is continuous and strictly increasing on \([0,\infty)\), and for \(e>e_{\rm crit}\) the smallest possible \(\sigma\) is the positive solution of \(E(\sigma_*)=e\). For \(e\le e_{\rm crit}\) every \(\sigma>0\) is admissible. Solving the stationarity equation for \(\sigma\) gives an explicit parametrization of the sharp curve,
\[
 \begin{split}
 S>s_h,\qquad
 w=\frac{3S^2-h}{S^3+1},\quad L=\frac{S(hS+3)}{S^3+1},\quad
 \sigma_*=\frac{S^2(S^3-hS-2)}{S^3+1},\\
 e=4(u+L+S)-w^2,\qquad
                    V_*(e,h,u)=\frac{\sqrt e}{\sigma_*}.                     \tag{1080}
 \end{split}
\]
Every \(S>s_h\) gives \(\sigma_*>0,\ S>\sqrt{\sigma_*}\) and the unique critical point of \(F_{\sigma_*}\). Conversely each positive \(\sigma\) gives exactly this point. This and (1079) establish the uniqueness of \(S\) at fixed supercritical \(e\). As \(e\downarrow e_{\rm crit}\), \(E(\sigma)=e_{\rm crit}+\sigma^2/s_h^3+O(\sigma^3)\) by (1079) and the implicit function theorem. In particular the divergence of \(V_*\) has leading term \(\sqrt{e_{\rm crit}}/[s_h^{3/2}\sqrt{e-e_{\rm crit}}]\). At large \(e\), (1080) gives \(V_*\sim16e^{-3/2}\).

For completeness this upper bound applies even if the electric distribution or the topology is unspecified. A positive constant electric magnitude at a compact horizon gives homogeneous data by §§1,84. The transverse base curvature in coupling units is \(e+h^2-4u\). At \(e>e_{\rm crit}\) this is strictly positive, giving the Berger sphere cover. Its volume is \(16\sqrt e/(e+h^2-4u)^2\). Equivalently this is the excluded left endpoint of (1078), at \(\sigma=[(e+h^2-4u)/4]^2\). The strict interior maximum exceeds the left endpoint at every \(\sigma\). Thus at supercritical \(e\) the homogeneous volume is strictly smaller than \(V_*\). Every allowable finite quotient divides the cover area by its degree. The known unquotiented black hole attains \(V_*\), so physical equality forces \(d=1\). In fact \(V>V_*/2\) forces \(d=1\). Finally \(h,u\ge3\), \(s_h\) grows strictly with \(h\), and \(8s-4/s^2\) grows strictly with \(s>0\). These facts give the minimal threshold and the STU statement with unconstrained scalars. [Compact positive-electric alternatives](supporting_derivations.md#84-a-rotation-from-the-electric-horizon-field-or-the-topology-alone) · [Homogeneous volume and base curvature](supporting_derivations.md#182-sharp-area-at-fixed-maximum-curvature-and-identification-of-the-exterior)

### The area resolves every reference ambiguity at fixed rotation

If two roots of (1078) give opposite signs of \(w\), their canonical directions have opposite signs in (1042). Only at \(w=0\) is the direction infinite. At positive finite direction there is a single root for the specified \(R,e,h,u\) already by §193. It remains to distinguish \(0<w_x<w_y\) at \(x<y\), with \(w_x=x^2-b,\ w_y=y^2-b,\ b=\sigma+h\). The common value of \(e\) yields
\[
             (x+y)(w_x+w_y)=8+4\sigma/(xy)<12,\qquad
                         w_xw_y<9/b .                                       \tag{1081}
\]
For the last inequality use \(x,y>\sqrt b\) and the arithmetic-geometric mean. Equation (1062) gives, at either root,
\[
 \sigma R(S)=-3S^2-2uS+2\sigma-4h-\frac{2h(uS+\sigma+2h)}{S^2-b}.
\]
The divided difference \(\sigma[R(y)-R(x)]/(y-x)\) is precisely
\[
 -3(x+y)-2u+\frac{2h}{w_xw_y}
              [u(xy+b)+(\sigma+2h)(x+y)] .                                  \tag{1082}
\]
It is strictly positive. Indeed \(h,b\ge3,\ w_xw_y<9/b\le3\), so \(h(xy+b)>w_xw_y\) and \(2h(\sigma+2h)>3w_xw_y\). This proves the separation. For sharpness set \(h=u=3,\ \sigma=1,\ e=27\), or \(V_c=3\sqrt3\). The differences \(F_\sigma(S)-27\) at \(S=2,9/4,5/2\) are \(-1,215/2304,-133/80\). Both distinct physical roots have \(w>0\). The primitive metric gives their directions approximately \(-154.909\) and \(-104.528\). This example is an ambiguity between two regular CCLP black holes. For *every* given \(e\) and scalar triple, at most countably many sphere-cover areas can admit a nonmodel standard exterior. Indeed the countably many exceptional Laplacians of §171 give countably many \(p\) by (1049), and each \(p,e\) fixes \(J\) by (1048), hence fixes the area. Allowing physical finite quotients takes a further countable union. [Fixed-peak angular comparison](supporting_derivations.md#171-a-single-electric-laplacian-determines-the-exterior-on-every-fixed-first-derivative-slice)

### The complete model count at almost every area

**Corollary of Theorems 171 and 198.** Fix the positive electric peak \(e\) and the peak scalars, and suppose \(e>4u-h^2\). Write \(T=V/\sqrt e\) for the *physical* normalized area and \(T_h=16/(e+h^2-4u)^2\). Under the smooth, source-free conformal and causal hypotheses of §26, outside an at most countable set of \(T\)'s the following is the complete list of exteriors, up to the orientation, species and axis conventions already specified.

- For \(0<T<T_h\), there is exactly **one** regular CCLP or KLR exterior.
- For \(T_h<T<T_{\max}\), there are exactly **two** distinct regular CCLP or KLR exteriors. Here \(T_{\max}=\infty\) for \(e\le e_{\rm crit}\) and \(T_{\max}=V_*/\sqrt e\) for \(e>e_{\rm crit}\). There are no black holes above a finite \(T_{\max}\), including exceptional measurements.

To prove the exhaustiveness, at a nonconstant maximum the electric gradient vanishes. By §171 and (1049), only countably many values of \(p=LS\) can then support a nonmodel exterior at the chosen \(e,h,u\). Equation (1048) fixes \(J=L+S=e/4-u+(h-p)^2/4\) for each of them. Thus the positive ordered roots, hence the cover area, have only countably many exceptions. Passing to physical area adds only the positive integers \(d\) in \(T=T_{\rm cover}/d\). The positive-curvature hypothesis puts any homogeneous cover at the *single* area \(T_h\), also giving only countably many candidate quotient areas. At every other area the smooth global comparison identifies the entire ordinary unquotiented model. This last step is why one sets \(d=1\) when counting the known exteriors, despite allowing every degree when excluding unknown ones. [Angular invertibility and extension](supporting_derivations.md#171-a-single-electric-laplacian-determines-the-exterior-on-every-fixed-first-derivative-slice) · [Global model and period identification](supporting_derivations.md#27-global-identification-without-a-compact-spatial-quotient)

For \(0<T<T_{\max}\) the strict maximum of (1078) exceeds \(e\). Its excluded left-end value is \(4u+4/\sqrt T-h^2\), equal to \(e\) exactly at \(T_h\). The strict increase and decrease on the two sides of the maximum give respectively one allowed root below \(T_h\) and two above it. Every root gives a regular reference. The direction separation in (1081)–(1082), or the reconstructed inequivalent ordered roots, distinguishes the two. In particular at \(e=27,\ h=u=3\) the transition is **\(T_h=1/36\)** with \(T_{\max}=\infty\). At \(T_h\) itself a homogeneous Gutowski–Reall model and one inhomogeneous CCLP reference exist. Generic exhaustiveness does not decide whether an additional exterior exists at that individual value. Equations (1096)–(1106) give effective symmetry conclusions at rational data which the countability statement alone cannot settle. [Direct Sturm counts and metric checks](check_peak_area_bound.py)

### What equality forces in the exterior

Hold an arbitrary scalar triple fixed and follow the equality curve \(S>s_h\). It is connected and real analytic. At \(S\to\infty\) it has \(M=u+L+S\to\infty,\ L=O(1/M)\) and \(e>0\). Its two spins are exactly \(1-(u+L)/M,\ 1-(u+2L)/M\). Its charges are exactly \((3U_i-u)/M\) with \(U_i=1/X^i\) fixed. Thus it approaches the common-spin comparison (1044) to error \(O(M^{-2})\), and (1045)–(1046) give an invertible point for the normalized angular equations at *each* order and fixed character. The Cartan and reconstruction weights satisfy \(q=m-mu/M+O(M^{-2})\) as in §192. The weights for holomorphic time curvature have \(m>0\) on the positive branch. For \(m=0\) the Cartan weight tends to zero and cannot equal a fixed nonzero exceptional order identically. Analytic Fredholm continuation along \(S>s_h\) therefore leaves a countable union of discrete sets. Section 82 supplies the restriction to zero frequency for the canonical rotation at a putative first jet discrepancy at each physical datum, including when its direction changes along this curve. The smooth jet comparison and the standard-end covering then give precisely the model exterior. Since \(e\) is strictly increasing on the sharp curve, this proves the countable-exception assertion at saturation. A regular family which attains the bound throughout at fixed scalars and uses \(e\) as a continuous interval coordinate consists entirely of the known black holes, including its exceptional members, by closedness in the metric, field and regular-collar topology of §27. [Common-spin inverse for all angular characters](#inverting-the-common-spin-limit-on-every-character) · [Closedness of the model family](supporting_derivations.md#continuity-at-exceptional-horizon-parameters)

Toricity alone admits the stronger arithmetic test. At saturation substitute (1080) in \(R=(S-2M(h+w)/w)/(S-L)\), where \(M=u+L+S\). This is a nonconstant rational function of \(S\) over \(F\). Its numerator and denominator can be taken of degrees six and five, respectively, and \(R\sim-2hS/3\) as \(S\to\infty\). In minimal theory it reduces to
\[
                R=-\frac{2S^3+S^2+3S+1}{(S-2)(S-1)} .                       \tag{1083}
\]
Both formulas are finite for \(S>s_h\). A rational \(R\) forces the degree of \(S\) over \(F\) to be at most six, or three in the minimal case. As \(e\in F(S)\) this bounds its degree too. At any irrational projective direction the closure of the canonical rotation on the sphere cover is the full two-torus. Section 82 proves that this closure acts by compatible rotations of the exterior under the stated causal and conformal assumptions. The physical cut here is already known to be a three-sphere.

For \(h=u=3,\ e=28\), clearing the electric equation (1080) and cancelling \((S-1)(S+1)^2\) gives the quartic in the first row below. For the reciprocal STU triple \((1/2,1,2)\) and \(e=32\) the primitive equation is the second row,
\[
 \begin{split}
 4S^4-20S^3+36S^2-41S+25&=0,\\
 16S^7-72S^6+56S^5+44S^4-144S^3+140S^2+64S-121&=0 .                        \tag{1084}
 \end{split}
\]
The first polynomial has a root in \((2,4)\), the second in \((11/5,4)\) with \(11/5>s_h\) for \(h=7/2\). Each interval contains the unique physical root by (1079)–(1080). The quartic is irreducible modulo 13 and the septic modulo 7. The verifier uses modular powering of \(S\), checking \(S^{p^d}=S\) modulo the polynomial of degree \(d\) and the coprimality of \(S^{p^{d/q}}-S\) for each prime \(q\mid d\). Hence the physical roots have degrees four and seven, exceeding their rational-direction bounds. The two areas determined by (1080) are approximately \(1.307561\) and \(0.784876\), in the dimensionless units of the statement. An independent stationary-area solve in the original two squared spins used the published five-dimensional horizon fields and the determinant of the angular metric in primitive periods. It recovered both areas and both irrational slopes and tested smaller areas on both sides of each extremum at fixed peak. The exact upper bounds, irrationality and global symmetry assertions use the proof above. [Verifier and independent metric calculation](check_peak_area_bound.py) · [Canonical angular action on the exterior](supporting_derivations.md#82-a-global-rotation-at-every-regular-spherical-horizon) · [Recent horizon and area search](../sources/search_fixed_area_peak_inverse_dec25.xml)


## 199. Which fixed-area data can lose a rotation on a smooth collar

**Theorem 199.** Fix \(e>0\) and a sphere-cover area \(V_c>0\) on the regular inhomogeneous STU parameter surface (1074). On every open physical patch with \(R<-1\), smooth one-rotation collars preserving the model Kähler metric, scalar fields and basic magnetic fields exist on a **countable dense** set of horizon data. In that fixed reconstruction sector their parameters obey a degree-five polynomial over \(\mathbb Q(e,\sqrt e/V_c)\). If the pair \(e,V_c\) passes the area or peak test of §197, the set of horizon data allowing *any* smooth one-rotation collar is at most countable on the entire surface, with the same density on its negative-direction part. This gives an upper bound of zero for the Hausdorff dimension of data that can have a standard-ended exterior with only one rotation in this case. The exhibited collars themselves have no smooth source-free standard completion. Their horizon data also occur on ordinary KLR black holes.

A different slice keeps a negative rational \(R\) and \(V_c>0\) fixed, allowing \(e\) to vary. Wherever there is a nonempty open physical patch, its data admitting smooth one-rotation collars are dense and have dimension exactly one. There are explicit algebraic \(e,R,V_c\) passing the area test of §197 at which such collar germs exist, as well as the transcendental-area example (1070).

### Two rational numbers determine finitely many collar parameters

Put \(\sigma=\sqrt e/V_c\). On the negative-direction branch define \(H=-p/v>1\), with \(p=LS,\ v=h-p\). For \(R=-J/I<-1\) in lowest terms the primitive holomorphic weight in (1068) is \(D=IH\). By (119) there is a nonzero smooth deformation in the stated reconstruction sector exactly when \(R\) and \(H\) are rational. Positivity and integrality of the required radial order follow on taking a multiple of \((I,J)\). Increasing that multiple makes the collar agree with the model through any prescribed finite order. In the coordinates (1074),
\[
 H=-\frac{S^2-\sigma}{v},\qquad
 R=\frac{S^2-2MHS}{\sigma},\qquad
 [\,\sigma(1-R)-Hv\,]^2
           =\frac{H^2}{4}(e+v^2)^2(\sigma-Hv).                              \tag{1085}
\]
The last equation follows by substitution of \(S^2=\sigma-Hv\). Moved to its left side it is a polynomial of degree five in \(v\), with leading coefficient \(H^3/4\ne0\). For each fixed \(R,H\) it has at most five real parameters, with \(S=\sqrt{\sigma-Hv}\) fixed by each and the unsquared relation still required. Thus the analytic map \((S,v)\mapsto(R,H)\) has finite fibers on this open branch and has rank two on a dense open subset. If the rank were at most one throughout an open set, the constant rank theorem at a point of maximal rank there would give a positive-dimensional fiber. Every open physical patch therefore contains a neighbourhood mapped diffeomorphically onto an open range of \((R,H)\). Rational pairs in that range give the required density. Countability follows from the quintic for all rational pairs. When \(\sigma\) corresponds to an unknown finite quotient one takes the countable union with \(\sigma=\sqrt e/(dV)\). The density assertion uses a sphere-cover collar.

Outside the arithmetic exclusion, §195 and §197 give a countable union of exceptional parameters on each specified \(R,e,V_c\) curve, already at the stage of the smooth horizon comparison. For irrational \(R\) the closure argument of §82 independently recovers the full angular torus on the collar. Thus a collar with only one rotation requires one of countably many directions, including the projective direction at infinity. Summing the countable bounds gives the asserted conclusion at fixed \(e,V_c\). At fixed negative rational \(R,V_c\), (1068) instead varies nontrivially on *every* fixed-\(e\) analytic curve by the two different limits in §196. Its \(v\)-derivative is therefore nonzero on a dense open subset of the \((e,v)\) plane. Rational level curves there give analytic arcs of one-rotation examples. The one-dimensional upper bound for general smooth collars follows at the angular and smooth-collar stages of §197. All these bounds count horizon *data*. Each resonant datum can support infinitely many distinct collar germs.

### Algebraic areas which pass the fixed-area test

In (1070) replace \(\xi\) by \(2^{-1/P}\) for any prime \(P>16\), for instance \(P=17\). Keep all the other formulas and coefficients. The same six rational signs in §196 prove regularity over the whole interval containing these values. The construction has \(e=135/4,\ R=-13/2,\ H=2\) and \(D=4\). Now \([\mathbb Q(v):\mathbb Q]=P\) by the Eisenstein polynomial \(T^P-2\) for the reciprocal of \(2^{-1/P}\). All the displayed parameters, including the area, are algebraic. By (1085),
\[
 [\mathbb Q(\sigma,v):\mathbb Q(\sigma)]\le5,\qquad
 [\mathbb Q(\sigma):\mathbb Q(V_c^2)]\le2,\qquad
                         P\mid[\mathbb Q(V_c^2):\mathbb Q].                 \tag{1086}
\]
Here \(\sigma^2=e/V_c^2\). The divisibility follows from the tower law because \(\mathbb Q(\sigma,v)\) contains \(\mathbb Q(v)\) and \(P>5\). Hence the degree exceeds 16 and the area passes the test at *any* direction. Its explicit one-rotation collar at \(R=-13/2\) has helicity \(\pi^2\varepsilon^2/1365\) for each STU species when the primitive monomial is used, by (118). This gives algebraic areas of unbounded degree with the stated properties. [Exact interval and primitive-metric test](check_peak_area_collars.py)

The source at infinity in the explicit continuation is intrinsic to this obstruction. Suppose a particular nonzero collar germ constructed here had a smooth source-free standard completion under §26. On its open positive timelike collar the Kähler metric and form agree with those of the reference, as do all three scalar profiles and the lapse. Section 33 continues the positive-scale KLR base under precisely the conformal and causal hypotheses. On that same patch the inverse electric potentials satisfy \(x\sum_i\lambda_i/(fX^i)=\mathrm{constant}\) for \(\lambda=(1,1,-2)\), since each \(1/(fX^i)=(12x+\Delta_2+k_i)/(12x)\). This centered relation satisfies §34 even when the constant is zero, because the three nonzero coefficients impose more than the exceptional assertion of equality of one species pair. That theorem forces the complete KLR model, contradicting the verified single compatible rotation on the collar. Thus any hypothetical extra standard exterior at these horizon *data* would require another germ. [Base continuation](supporting_derivations.md#33-a-model-patch-anywhere-in-the-exterior) · [Scalar relation and global helicity argument](supporting_derivations.md#34-one-linear-relation-among-the-stu-scalar-profiles)


## 200. Electric peak and physical area force two exterior rotations at explicit rational data

**Theorem 200.** Let a regular supersymmetric black hole have a smooth compact connected future horizon and the smooth round, source-free conformal end and causal domain of §26. Take either minimal gauged supergravity, or physical STU with the unordered reciprocal scalars at the electric peak equal to \((1/2,1,2)\). Suppose its only additional measured data are
\[
           d_+=6g,\qquad |\mathcal H|=\frac{\pi^2}{5g^3}.                     \tag{1087}
\]
Then its horizon is a three-sphere and **its entire exterior admits two commuting compatible rotational circles**. No rotation direction, cut topology, exterior timelikeness or separability needs to be assumed. At these measurements each of the two theories has two distinct regular model black holes. The conclusion about the rotations applies to *every* exterior satisfying the measurements. Exhaustion by the two references remains open at these exact data. By §83 the exterior also has analytic stationary charts, including at any possible interior zero of the spinor scalar, since a member of the three-dimensional Killing span is timelike locally at each interior point.

There are two extensions to every choice of scalar triple. Write \(F=\mathbb Q(h,u)\). On any nonconstant-electric horizon, either of the inequalities
\[
 [F(e,V^2):F(e)]>6,\qquad [F(V^2,e):F(V^2)]>9                             \tag{1088}
\]
forces both global rotations, including when the indicated degree is infinite. At **every** fixed \(e>e_{\rm crit}\) and every scalar triple, a dense set of *rational* values of \(\sqrt e/V\) forces both rotations, without prescribing the covering degree or rotation direction. More precisely, for each rational \(z_0>\sigma_*(e)\), among \(\sqrt e/V=z_0+1/m,\ 1\le m\le H\), at most \(O(\sqrt H\log(2+H))\) choices can fail this conclusion. The constant is allowed to depend on \(z_0,e\) and the scalar triple. All these data admit regular references. If the sphere-cover area \(V_c\) can be measured instead, the rational density and counting statements hold for *every* \(e>0\) on each open admissible interval, with no supercriticality requirement. The arithmetic input used for this quantitative statement is the one-parameter Hilbert irreducibility estimate recalled by Castillo and Dietmann. The exact examples (1087) and the degree test (1088) are elementary. [Hilbert specialization estimate, introduction](https://arxiv.org/abs/1602.00314)

### An irreducible quintic tests the angular action

For squared peak \(e\) and cover area \(V_c=dV\), put \(\sigma=\sqrt e/V_c\). Equation (1078) becomes
\[
 P(S,\sigma)=S(S^2-h-\sigma)^2+(e-4u)S-8S^2+4\sigma=0,\qquad S>\sqrt{\sigma}.
                                                                            \tag{1089}
\]
If the monic quintic in \(S\) is irreducible over a real field containing its coefficients and \(h,u,e,\sigma\), then every admissible root has degree five over that field. Were the direction finite and rational, (1082) and the preceding formula for \(\sigma R(S)\) would instead give a polynomial in \(S\) of degree four with nonzero leading coefficient \(-3\), once multiplied by \(S^2-\sigma-h\) and arranged with \(\sigma R\) on the right. At the infinite direction \(S^2=\sigma+h\). This proves irrationality for every root of an irreducible physical quintic.

Under the hypotheses stated, the closure of the canonical angular flow on the spherical cover gives compatible spacetime isometries by §82. At irrational slope that closure is the full torus. To see the role of the cover, the ordered polar orbits are distinguished by the different extremal electric strengths. A covering transformation preserving the marked generator fixes the canonical field. Its linear action on the two-torus lattice must therefore fix a vector of irrational slope and is the identity. Thus the two angular directions descend, with the appropriate period lattice. Section 80 continues the periodic Killing germs through the causal domain. These steps use the bosonic field equations, smooth comparison at the horizon and the smooth standard end. The fact that the measured direction is irrational uses only horizon algebra. [Rotation from the constrained horizon equations](supporting_derivations.md#82-a-global-rotation-at-every-regular-spherical-horizon) · [Propagation across null points](supporting_derivations.md#80-smooth-continuation-of-a-spacetime-symmetry-through-interior-null-points) · [Timelike Killing span](supporting_derivations.md#83-a-timelike-killing-combination-at-every-point-of-a-toric-exterior)

At (1087), \(e=36,\ V=1/5\). The possible covering degrees are restricted before applying this test. In (1080) take \(S=5\) for \(h=u=3\). It gives \(\sigma_*=150/7>15\) at \(e=1692/49<36\). Take \(S=9/2\) for \(h=u=7/2\), giving \(\sigma_*=47547/2948>15\) at \(e=19161544/543169<36\). Both test points satisfy \(S>s_h\). Since \(E\) increases, at \(e=36\) the sharp cap in each case is strictly below \(6/15=2/5\). A quotient of degree at least two at the measured physical area would exceed it on the cover. The homogeneous volume \(96/(36+h^2-4u)^2\) is strictly less than \(1/5\) for either triple. Thus \(d=1,\ \sigma=30\) and the horizon is inhomogeneous.

For the minimal and unequal-scalar cases, respectively, the primitive area quintics are
\[
 \begin{split}
 S^5-66S^3-8S^2+1113S+120&=0,\\
 4S^5-268S^3-32S^2+4577S+480&=0.                                           \tag{1090}
 \end{split}
\]
Both are irreducible modulo 17, by the Frobenius and gcd certificate used after (1084). In each case \(F_{\rm left}<36\) and \(F_{30}(\sqrt{30+h})>36\). Thus (1078) has two physical roots, on opposite sides of \(w=0\), giving distinct regular black holes. Direct inversion of the angular metric gives slopes approximately \(13.7624,-9.5744\) for the minimal references and \(6.1642,-9.0098\) for the unequal-scalar references. The irrationality certificate applies to all four roots without rounding. The same modular certificate holds whenever the rational parameters \(e,\sqrt e/V,h,u\), with denominators prime to 17, are congruent to the corresponding example modulo 17 and \(d=1\). The strict volume, two-root and homogeneous-exclusion tests persist on an open real neighbourhood of each example. In particular taking rational \(\sqrt e\equiv6\) and \(\sqrt e/V\equiv30\bmod17\) there gives dense rational choices of peak and area at each specified scalar triple. Rationals of a given residue are dense, for example by taking denominators tending to infinity prime to 17 and rounding the numerator to the prescribed residue class. [Exact quintics, modular checks and independent primitive-metric directions](check_area_forced_torus.py)

### Degree bounds before choosing a direction

Suppose first \(R\) is finite rational. At fixed \(e,h,u,R\), (1048) with \(v=h-p\) or \(w=p-h\) gives a nonzero polynomial of degree at most six for \(p\) over \(F(e)\). Its leading coefficient, up to a fixed nonzero factor, is \((2R-1)^2-9\), nonzero except at \(R=2,-1\). At \(R=2\) it is still nonzero: evaluate the squared relation at \(p=h\), where its unsquared right side is \(4h(e/4)\ne0\) since \(J=e/4-u\) there. This last test works at all finite directions. Then \(J=e/4-u+(h-p)^2/4\), and the unsquared equation gives \(\delta=S-L=[(h+3p)J+4up]/[(2R-1)(h-p)]\). Thus \(S,\delta,V_c^2=e/(S\delta)^2\) belong to \(F(e,p)\). At \(R=\infty\) one has \(p=h\), so the degree in \(V_c^2\) is at most two. This proves the first implication of (1088) because \(V_c=dV\) with integer \(d\).

In the reverse order put \(W=V_c^2\). Rational finite \(R\) gives the two equations
\[
 \begin{split}
 A(p,S)&=(R-2)p^2-[(R+1)S^2+2uS+Rh]p+(R-1)hS^2=0,\\
 B(p,S)&=WS(S^2-p)^2-4S(u+S)-4p+S(h-p)^2=0.                                \tag{1091}
 \end{split}
\]
They follow directly from (1041), (1062) and \(V_c=\sqrt e/(S^2-p)\). The determinant of the four-by-four Sylvester matrix in \(p\) has a factor \(S\) and degree ten in \(S\), with leading coefficient \(W[(R+1)^2+9W]>0\). These three polynomial identities follow by multiplication, including at \(R=2\) using the same padded quadratic rows. Since \(S>0\), its degree over \(F(W)\) is at most nine. Unless the common root \(p\) has degree two over \(F(W,S)\), \(e=W(S^2-p)^2\) is already in that field. In the quadratic case both polynomials have the same quadratic factor over \(F(W,S)\), so the Sylvester matrix has nullity at least two. All cofactors vanish and \(S\) is a double zero of its determinant, still after its division by \(S\). The square of the minimal polynomial of \(S\) over \(F(W)\) divides that degree-nine polynomial. The joint degree of \(S,p\) is therefore at most eight in this case. The first row cannot vanish identically as a polynomial in \(p\) at a physical \(S\), since \(R\ne1\) and its constant is nonzero. At \(R=\infty\), simply substitute \(p=h\) in the second row for a polynomial of degree five. This proves the second implication of (1088).

### Rational measurements on every fixed electric-peak slice

Fix any \(e>0\) and any allowed \(h,u\), possibly transcendental. Treat \(\sigma\) as an indeterminate. The quadratic (1089) in \(\sigma\) has discriminant
\[
                       16[\,S^3+(u-e/4)S^2+hS+1\,].                          \tag{1092}
\]
It cannot be a square of a rational function of \(S\) because its order at infinity is odd. The quadratic is primitive in \(\sigma\), since its leading coefficient is \(S\) and its linear coefficient has value four at \(S=0\). Hence (1089) is irreducible even over \(\mathbb C[S,\sigma]\), by Gauss's lemma. It is monic in \(S\), giving an irreducible quintic in \(S\) over \(K(\sigma)\) for \(K=\mathbb Q(e,h,u)\). This works also when (1092) has a repeated root. At any prescribed integer \(d>0\), the substitution \(\sigma=(z_0+1/m)/d\) preserves the rational function field and the irreducible degree five.

Here are details on using rational integer specializations even for arbitrary real fixed data. The field \(K\) is finitely generated over \(\mathbb Q\). Choose a transcendence basis \(\mathbf t\), put \(K_0=\mathbb Q(\mathbf t)\), and write \(K=K_0(\alpha)\) of finite degree \(b\). Adjoin the indeterminate \(m\) and a root \(S\) of the substituted quintic. The resulting simple separable extension of \(K_0(m)\) has degree \(5b\), generated by \(\alpha+cS\) for some rational \(c\ne0\) by the primitive element theorem. Clear denominators and take primitive part in its minimal polynomial to obtain one irreducible integer polynomial in \(W,\mathbf t,m\), of degree \(5b\) in \(W\). The rational-expression identity obtained by inserting \(W=\alpha+cS\) holds modulo the original quintic. It continues to hold for every root of each specialized quintic except at finitely many integer poles or degree drops, since finitely many denominators in \(m\) were cleared over the field \(K\).

The one-parameter Hilbert estimate for irreducible integer polynomials with remaining variables \(W,\mathbf t\) bounds the integers \(1\le m\le H\) for which this polynomial becomes reducible over \(\mathbb Q\) by \(O(\sqrt H\log(2+H))\). We use the estimate for \(J_f(H)\) stated in the introduction of Castillo and Dietmann. At any other specialization its degree \(5b\) in \(W\) and irreducibility persist over \(K_0\) by Gauss's lemma and algebraic independence of \(\mathbf t\). Thus for any specialized root \(S_m\), the field \(K_0(\alpha,S_m)\) has degree at least \(5b\) and \(S_m\) has degree five over \(K\). In particular the specialized quintic is irreducible, so (1089) certifies toricity there. This argument applies separately for each of any finite number of covering degrees. [Castillo and Dietmann, multivariate specialization estimate](https://arxiv.org/abs/1602.00314)

For \(e>e_{\rm crit}\) and the specified physical areas \(V_m=\sqrt e/(z_0+1/m)\), only finitely many degrees \(d\le V_*(z_0+1)/\sqrt e\) need testing, uniformly in \(m\). Each homogeneous possibility has fixed cover area and gives at most one \(m\) for each such degree. Summing the finite exceptional counts proves the physical assertion. For known sphere-cover area use \(d=1\) throughout, including at subcritical peak. Choosing a rational \(z_0\) inside any open admissible interval gives the density statement. The field-degree and integer-specialization criteria control the two rotational symmetries. The angular Fredholm tests in §§195–198 address the remaining separability and full-exterior assertions.


## 201. Only finitely many exceptional dyadic areas above a positive cutoff

**Theorem 201.** Fix an arbitrary squared electric peak \(e>0\) and positive STU scalar triple at the peak. Write \(\mathcal A=V/\sqrt e\). In either theory, on the compact **nonconstant-electric** branch, among the positive dyadic rational values of \(\mathcal A\) above any given lower cutoff only **finitely many** can admit a standard exterior without two compatible rotations. This includes subcritical peaks where the sphere-cover area and the degree of a possible quotient have no upper bound from the measurements. More precisely, the potentially exceptional dyadic physical areas lie in a finite union of sequences \(a_i\,2^{-k},\ k\ge0\), with positive dyadic \(a_i\). Among positive integer \(\mathcal A\) the possible exceptions are finite without any cutoff.

The same local finiteness holds for \(\mathcal A\) in the ring of integers of a fixed real-embedded number field with denominators at a fixed finite set of places. On the sphere cover the exception in that ring is finite, even towards zero. These conclusions also allow constant electric strength if \(e>4u-h^2\), the positive-curvature homogeneous range. Everything is at the one prescribed \(e\) and scalar triple, which may themselves be transcendental. The general finiteness result gives no effective list. Section 202 gives a finite arithmetic test and a sharp explicit threshold at a particular peak. The only assertion about the full exterior used here is that an irrational direction on the cut forces two exterior rotations. [Horizon rotation comparison](supporting_derivations.md#82-a-global-rotation-at-every-regular-spherical-horizon) · [Siegel's theorem in the form used below](https://arxiv.org/abs/0907.2097)

### A rational inverse over the field of measured coefficients

Let \(K\) be the chosen number field inside \(\mathbb R\), and let \(F=K(e,h,u)\). On the absolutely irreducible curve (1089), \(F(\sigma,S)\) has prime degree five over \(F(\sigma)\), by (1092). The finite direction \(R\), as a rational function on the curve, cannot belong to \(F(\sigma)\). Indeed the formula before (1082) would then be a nonzero polynomial of degree four for \(S\), since its leading term after clearing \(S^2-\sigma-h\) is \(-3S^4\). Therefore \(F(\sigma,R)=F(\sigma,S)\). Expanding \(S\) in the basis \(1,R,\ldots,R^4\) of this extension gives
\[
       S=\frac{\sum_{k=0}^4 c_k(\sigma)R^k}{D(\sigma)},\qquad
                     c_k,D\in F[\sigma],\quad D\not\equiv0 .                 \tag{1093}
\]
The identity holds at finite physical directions apart from finitely many \(\sigma\): clear any further denominators in \(\sigma\) used in reduction modulo the monic quintic. The direction formula has no pole at a finite physical direction. At \(R=\infty\), \(p=h,\ J=e/4-u\) already fix the other roots, giving at most one additional regular area.

### At least three poles of the area on the curve

Let \(T=1/\sigma=\mathcal A_c\) and \(Z=TS\). Substitution in the quintic gives an absolutely irreducible affine plane model monic in \(Z\),
\[
 Z^5-2T(hT+1)Z^3-8T^3Z^2+
  T^2[(hT+1)^2+(e-4u)T^2]Z+4T^4=0 .                                        \tag{1094}
\]
It agrees birationally with (1089) on \(T\ne0\), and the displayed equation has no factor \(T\). To count its points at infinity, the fiber \(\sigma=0\) has \(S=0\) and the zeros of
\[
                    Q(S)=(S^2-h)^2-8S+e-4u .
\]
The quartic has at least three distinct complex roots. A pair of double roots would make it \((S^2-a^2)^2\) because its cubic coefficient is zero, contradicting its linear coefficient. A triple root forces \(3S^2=h,\ S^3-hS=2\), hence \(S^3=-1\). For real \(h>0\) these equalities require \(S=-1,\ h=3\). Then all scalars are one, \(u=3\) and \(Q(-1)=e>0\). This also excludes a quadruple root.

Each distinct root of \(Q\) supplies at least one place on the normalization with \(T=\infty\). At nonzero \(S\) this can also be seen from the double cover
\[
 Y^2=S^3+(u-e/4)S^2+hS+1,\qquad
                   \sigma=(S^3-hS-2+2Y)/S .                                \tag{1095}
\]
Choose \(Y=(2+hS-S^3)/2\) at the root. Local square roots of the cubic give a branch, allowing \(S-S_0\) to be a square of a local parameter if necessary. At \(S=0\) the branch with \(Y=1+(h/2)S+O(S^2)\) gives \(\sigma=0\). Distinct limiting values of \(S=Z/T\) give distinct places. Thus (1094) has at least three geometric points at infinity, even when the cubic in (1095) has a multiple root.

If \(e,h,u\) are algebraic, enlarge \(K\) to the number field \(F\). For each finite rational rotation coming from a cover area \(T\) in the indicated ring of \(S\)-integers, (1093) gives \(S\in F\) away from the finite excluded values. Enlarge the set of allowed places in \(F\) to include denominators of the coefficients and all places above those allowed in \(K\). Then \(T\) is integral outside this set and the monic equation (1094) makes \(Z=TS\) integral there as well. The affine form of Siegel's theorem gives only finitely many such \((T,Z)\), since there are at least three geometric places at infinity. This uses the statement for an affine curve in the introduction of Alvanos, Bilu and Poulakis. [Opened statement and definition of points at infinity](https://arxiv.org/abs/0907.2097)

### Specializing arbitrary real coefficients and allowing all covering degrees

For arbitrary \(e,h,u\) the following specialization reduces the argument to the same number-field theorem. Form a finitely generated \(K\)-algebra in \(\mathbb C\) containing \(e,h,u\), all coefficients of \(c_k,D\) in (1093), and the inverse of one nonzero coefficient of \(D\). Include three distinct roots of \(Q\) and the inverse of the product of their pairwise differences. There is a homomorphism of this ring, fixing \(K\), to a finite extension \(K'\) of \(K\). Indeed the quotient by any maximal ideal is a field finitely generated as a \(K\)-algebra. Taking a transcendence basis from its generators and clearing a single common denominator makes it integral over a polynomial ring localized at one element. If the integral extension is a field, the smaller ring must be a field, by the monic equation for the inverse of a nonzero element. A positive-dimensional polynomial ring with one element inverted misses the inverse of some linear polynomial. The transcendence basis is thus empty and the residue extension is finite.

This specialization preserves a nonzero polynomial \(D'\) and three distinct roots of \(Q'\), where primes denote specialized coefficients. The odd cubic degree in (1092) persists, so the specialized curve remains absolutely irreducible. For a finite rational direction \(r\) and any one of the original values \(\sigma\in K\) outside the finitely many inverse exceptions, insert the right side of (1093) in (1089) and multiply by \(D(\sigma)^5\). The resulting equality is an equality **in the finitely generated ring**, because \(r,\sigma\in K\). The same specialization therefore works for all these measured pairs at once. Apart from the finitely many zeros of \(D'\), it gives a \(K'\)-root \(S'\) of the specialized quintic at the *same* \(\sigma\). Thus \(T=1/\sigma\) and \(Z'=TS'\) again form integral points on (1094) after a fixed enlargement of the allowed places. The three distinct roots retained under specialization give the same three poles by (1095). Siegel's finiteness now bounds the original \(T\)'s without any restriction on the real measurement field.

Finally \(T=d\mathcal A\) for the unknown positive integer covering degree. The chosen ring is closed under multiplication by \(d\). Each exceptional physical \(\mathcal A\) has the form \(T/d\) for one of the finitely many positive cover values just obtained. Above a positive lower cutoff this permits only finitely many \(d\). In the dyadic case the odd part of \(d\) must divide the numerator of the dyadic number \(T\) in lowest terms, giving the finite unions stated above. For a positive-curvature homogeneous cut the single cover value \(T=16/(e+h^2-4u)^2\) may be added to this argument. It requires no assumption about its rotation extension. The proof controls the possibility of losing the second rotation. Establishing separability at every one of these measurements remains open. [Algebraic controls, including singular cubics](check_integral_area_torus.py) · [Recent arithmetic-area search](../sources/search_integral_peak_areas_dec25.xml)


## 202. A sharp denominator threshold for deducing the second rotation

**Theorem 202.** In minimal gauged supergravity fix \(d_+=3\sqrt3\,g\), the critical peak of Theorem 198. The same conclusions hold in full STU if all three scalar fields equal one at the peak. Impose the smooth source-free conformal and causal hypotheses of §26. If the **physical** area satisfies
\[
   \mathcal A=\frac{g^3|\mathcal H|}{3\sqrt3\,\pi^2}
       =\frac{n}{m}>0,\qquad \gcd(n,m)=1,\qquad m\le87 ,                    \tag{1096}
\]
the whole exterior admits two commuting compatible rotations. Every positive integer \(\mathcal A\) qualifies, with no upper limit on the area and no prescribed horizon topology. More generally every positive rational \(\mathcal A>8\sqrt{2m}/3\) qualifies. There is a finite decision test at *every* rational \(\mathcal A\), even though its covering degree is not specified and the area bound at this peak is infinite.

The first reduced physical denominator admitting a rational canonical direction on an **inhomogeneous** cover is **exactly 88**. At \(\mathcal A=3/88\) there exist smooth supersymmetric one-rotation collars whose first difference from CCLP is at order 441, or at arbitrarily higher orders. Their particular nonzero germs have no source-free standard completion. This sharpness concerns smooth local data and the rationality of the canonical flow. No one-rotation standard exterior is constructed. At each positive integer \(\mathcal A\) two distinct regular CCLP black holes share the measurements by (1078), since \(0<\sigma=1/\mathcal A\le1,\ F_{\rm left}<27<E(\sigma)\). Exhaustion by those two models at each integer is open. There is complete classification along any regular continuous family at fixed peak and peak scalars whose physical area varies on every open subinterval. In the normalized metric, field and collar topology of §27, the conclusion after (1082) makes model members dense in this family, since no interval of areas is countable. Closedness then makes every member a model, including at the indicated integers.

### Rationality on the singular electric curve

Use first the inhomogeneous cut. At \(h=u=3,\ e=27\) the right side of (1095) is \((S-2)^2(S+1/4)\). The possibility \(S=2\) has \(Y=0,\sigma=0\), excluded for a positive finite area. Put \(q=2Y/(S-2)\). The normalized real curve has
\[
 \begin{split}
 S&=(q^2-1)/4,\qquad
 \sigma=\frac{(q-3)(q+1)(q+3)(q^2-2q+9)}{16(q-1)},\\
 R&=-\frac{(q+1)(q^5-10q^4+46q^3-216q^2+585q-918)}
  {(q-3)(q+3)(q^2-2q+9)(q^2-q-8)} .                                       \tag{1097}
 \end{split}
\]
The equations follow by substituting in (1095) and the expression before (1082). A physical point has \(S>0\) and \(\sigma>0\). We now show that **at every positive rational \(\sigma\)** the direction is finite, and that rational \(R\) implies rational \(q\), including the exceptional specializations a generic field-basis inverse might miss.

Write \(A(q)\) for the numerator of \(\sigma\) in (1097) and \(B(q),C(q)\) for the signed numerator and denominator of \(R\) there. Form the primitive part \(P(r,z)\) in \(r\) of
\(\operatorname{Res}_q(A(q)-16z(q-1),rC(q)-B(q))\), choosing the sign so its \(r^5\) coefficient is \(z^4(16z^2-33z-99)\). The discarded content is the constant \(2^{29}\). At positive rational \(z\) the leading term is nonzero because the quadratic discriminant is \(225\cdot33\). In particular no recovered direction is infinite. The discriminant in \(r\) is
\[
 -228509902503936\,z^{14}(z^2+27)(16z^3+207z^2+1404z+1944)\,J(z)^2,         \tag{1098}
\]
where the primitive integer \(J\) has degree 13 and leading coefficient 1024. For a short reproducible certificate, its coefficients from highest degree to constant modulo 17 are
\[
                    (4,0,7,1,2,11,7,9,0,16,9,12,5,11).                       \tag{1099}
\]
Evaluation at every residue modulo 17 is nonzero, and the leading coefficient is nonzero there. A rational zero of \(J\) in coprime numerator and denominator would yield a projective zero modulo 17. Thus (1098) never vanishes at a positive rational \(z\). The five roots of \(A(q)-16z(q-1)\) consequently have five different finite \(R\)'s. Any rational \(R\) fixes its unique \(q\) under all rational conjugations, so \(q\in\mathbb Q\). The program builds (1098) from the two small rational functions, tests all 18 projective residues and repeats the recovery at several numerical physical points. [Resultant and field checks](check_critical_peak_area_torus.py)

### A finite test independent of the covering degree

Write a possible rational \(q=a/b\) in lowest terms with \(b>0\) and set \(k=a-b,\ Q_0=k^2+8b^2\). Then the sphere-cover area ratio is
\[
 T=\frac1{\sigma}=
 \frac{16k b^4}{(a-3b)(a+b)(a+3b)Q_0}.
                                                                            \tag{1100}
\]
If \(\mathcal A=n/m\) is prescribed in lowest terms, \(T=d\mathcal A\) has reduced denominator \(D\mid m\). Since \(Q_0\) is coprime to \(b\) and \(\gcd(Q_0,k)=\gcd(8,k)\le8\), (1100) forces \(Q_0\mid128D\). In particular \(b\le4\sqrt m,\ |k|\le\sqrt{128m}\). Enumerate that finite rectangle, requiring \(\gcd(k,b)=1\), \(Q_0\mid128m\), and nonzero denominator in (1100). Keep \(T>0,\ S>0,\ S^2>1/T,\ T/\mathcal A\in\mathbb Z_{>0}\). This finds every possible rational-direction lifted horizon and covering degree at the physical measurements. The degree test alone makes no claim of existence of a given quotient as a standard exterior.

There is a useful uniform size bound. For real \(q\), \(16|q-1|/[(q-1)^2+8]\le2\sqrt2\). Of the distances to the three integers \(-3,-1,3\), the middle one is at least one and the largest at least three. Away from the poles the smallest is at least \(1/b\). Hence \(T\le2\sqrt2\, b/3\le8\sqrt{2m}/3\), proving the additional exclusion.

For the denominator certificate one can use one rectangle for all \(D\le88\), namely \(1\le b\le37,\ |k|\le106,\ k^2+8b^2\le11264\). For each coprime pair compute the fraction (1100), restrict to positive physical roots, and test its reduced denominator. The entire list with \(D\le88\) is
\[
                  (a,b,T,S)=(-5,1,3/88,6).                                   \tag{1101}
\]
The verifier uses both this rectangle and an independent enumeration of the divisors of \(128D\) and their representations as \(k^2+8b^2\). Both enumerate with integers and rational fractions. In particular no \(d\) can hide a smaller physical denominator, since \(D\mid m\). The admissible \(m=88\) reference on the unquotiented sphere has \(L=10/9,\ M=91/9,\ (a_{\rm spin},b_{\rm spin})=(54/91,44/91)\) and \(R=-1523/242\). Its positive primitive character \((242,1523)\) has zero angular drift and radial weight \(440\). The deformation (116) is smooth and actually has just one compatible rotation. Its field variation first appears at dilation order \(440+1\). A multiple of the character makes it arbitrarily later. [Exact collar and boundary obstruction](#199-which-fixed-area-data-can-lose-a-rotation-on-a-smooth-collar)

If the horizon electric strength is constant at these same measurements, the locally homogeneous positive-curvature cut has \(C=(e+9)/(e-3)=3/2\) in (69). At this size the gravitational right side of (214) is 27. Its two admissible integer divisor pairs give only \(n^2=0,28/9,4/7\), excluding every positive integer order. The traceless STU requirement \(c(c+2b)/3\) square, for \(C=c/b=3/2\) in lowest terms, fails because its value is 7. The scale-normalized comparison therefore identifies the complete Gutowski–Reall exterior. This treats the homogeneous alternative even if the observed ratio is a small fraction. All other compact positive-electric data with unit scalars at their maximum are intrinsically minimal by §§1,84,186. For the remaining inhomogeneous data outside the finite test the direction is irrational, so the same smooth symmetry extension as §200 gives the exterior torus. [Homogeneous divisor test and exterior comparison](supporting_derivations.md#41-finite-horizon-data-at-every-homogeneous-minimal-size) · [Intrinsic minimality](#186-an-unmarked-spacetime-curvature-measurement-identifies-a-black-hole-in-both-theories) · [December integral-area and symmetry search](../sources/search_integral_peak_areas_dec25.xml)


## 203. Which prime denominators force toricity and how often the test can fail

**Theorem 203.** Use the hypotheses and physical normalization of Theorem 202. In minimal gauged supergravity the peak is \(d_+=3\sqrt3\,g\). In STU require also \(X^1=X^2=X^3=1\) at the peak. For a positive rational normalized area \(\mathcal A=n/m\) in lowest terms define
\[
              M(m)=\prod_{\substack{p^\nu\parallel m\\p\equiv1,3\pmod8}}p^\nu .
                                                                            \tag{1102}
\]
The following measurements force two commuting rotations of the exterior.

- Every \(\mathcal A\) with \(M(m)\le9\) qualifies. This includes **every positive dyadic area**, however small, as well as every denominator supported on \(2\) and primes congruent to \(5,7\bmod8\).
- At \(M(m)=11\) the only candidates for failure are \(\mathcal A=3/(88d)\) for a positive integer \(d\). In particular the only candidates with reduced denominator exactly 88 are \(1/88\) and \(3/88\).
- **Every prime-power denominator forces both rotations.** More generally, if the reduced denominator has at most one odd prime divisor, the only possible inhomogeneous rational-direction cover ratios are \(3/88\) and \(5/1944\). Both occur on regular sphere horizons and on smooth one-rotation collars. A physical area in this class can evade the criterion only by being one of these two ratios divided by a positive integer.

There is also an asymptotically sharp count. For \(\alpha>0,\ H\ge2\), let \(E_\alpha(H)\) consist of **distinct** rational physical area ratios \(\mathcal A\ge\alpha\) of reduced denominator at most \(H\) for which (1097) allows an **inhomogeneous rational canonical direction** on a spherical cover of some positive integer degree. Allow all arithmetically compatible degrees, even if a proposed quotient fails to have a standard black-hole filling. For each open bounded interval \(I\subset(\alpha,\infty)\) and each \(\epsilon>0\) there are constants such that, for large \(H\),
\[
 c_I H^{2/5}\ \le\ \#(E_\alpha(H)\cap I)\ \le\ \#E_\alpha(H)
                         \ \le\ C_{\alpha,\epsilon}H^{2/5+\epsilon}.          \tag{1103}
\]
Every measured area in the lower bound is attained on a smooth sphere by a regular standard CCLP black hole and also by an exact smooth supersymmetric **local** collar having only one compatible rotation. The latter statement uses the fixed-base construction (116). The nonzero collar germs in this construction have no source-free standard completion. Every rational physical area in \(I\) outside \(E_\alpha(H)\), with denominator at most \(H\), forces both rotations on the whole exterior by §§80,82,202. The number of reduced fractions in \(I\) through denominator \(H\) is of order \(H^2\), so the proportion left open by the criterion is \(O_{I,\epsilon}(H^{-8/5+\epsilon})\). These are bounds on symmetry detection. The lower bound counts no genuinely one-rotation standard exterior. [Smooth rotation extension](supporting_derivations.md#82-a-global-rotation-at-every-regular-spherical-horizon) · [Collar construction and boundary obstruction](#199-which-fixed-area-data-can-lose-a-rotation-on-a-smooth-collar)

### The denominator before and after a possible quotient

The collision certificate (1098)–(1099) makes the rational parameterization exhaustive at every positive rational cover area. For \(q=a/b\) with \(b>0,\ \gcd(a,b)=1\), set \(k=a-b,\ Q=k^2+8b^2\). Write \(T=N/D>0\) for (1100) in lowest terms. Before reduction its numerator and denominator, in absolute value, are
\[
       N_0=16|k|b^4,\qquad D_0=|(k-2b)(k+2b)(k+4b)|\,Q.                   \tag{1104}
\]
Zero numerators or denominators fall outside the physical interval. The common divisor divides 128. Indeed \(b\) is coprime to \(D_0\), and an odd prime dividing \(k\) divides none of its four factors. For odd \(k\) the whole denominator is odd. For \(v_2(k)=1,2\) the power of two dividing the numerator is \(2^5,2^6\) respectively, since \(b\) is odd. For \(8\mid k\) the four denominator valuations are exactly \(1,1,2,3\). In particular \(D\ge D_0/128\). Every odd factor of \(Q\), with its multiplicity, survives in \(D\).

Such an odd prime \(p\mid Q\) makes \(-2\) a square modulo \(p\), by dividing the congruence by \((2b)^2\). Necessarily \(p\equiv1,3\bmod8\). To see this directly, multiply the signed least residues of \(-2j\bmod p\), \(1\le j\le(p-1)/2\). Their absolute values permute that half interval and exactly \(\lfloor p/4\rfloor\) have negative sign. After cancellation this gives \((-2)^{(p-1)/2}=(-1)^{\lfloor p/4\rfloor}\bmod p\), which must be one for a square. The odd part of \(Q\) exceeds one. For odd \(k\) it is \(Q\ge9\). For \(k=2s\) with \(s\) odd it is \(s^2+2b^2\ge3\), and for \(k=4s\ne0\) it is \(2s^2+b^2\ge3\). In all three cases \(Q\) is at most eight times its odd part.

Since \(T=d\mathcal A\), \(D\mid m\). Thus the odd part of \(Q\) divides \(M(m)\), giving \(8b^2\le Q\le8M(m)\). This proves the prime exclusion directly when \(M=1\). The only other possible \(M\le11\) are \(3,9,11\). Enumerate \(1\le b\le\lfloor\sqrt M\rfloor\), \(0<|k|\le\lfloor\sqrt{8M}\rfloor\), retaining primitive pairs with the odd part of \(Q\) dividing \(M\). At \(M=3\) none is physical. At \(M=9\) the only physical cover ratio is \(1/135\), whose denominator requires \(3^3\mid m\). At \(M=11\) the only physical ratio is \(3/88\). In every case the test for a positive physical root is just \(S=(q^2-1)/4>0,\ 0<1/T<S^2\). At \(m=88\), \(3/(88d)=n/88\) requires \(nd=3\). Constant electric horizons are already covered by the homogeneous calculation at the end of §202, independently of this arithmetic. [Two finite enumerations](check_critical_area_count.py)

### All denominators with at most one odd prime

Suppose \(m=2^i P^j\) with \(P\) an odd prime and \(i,j\ge0\). The factor \(Q\) must have a nontrivial odd part, so \(j>0\) and its odd part is a power of \(P\). Since nothing odd cancels in (1104), the odd part of each linear factor is also a power of \(P\), possibly one. Formula (1097) gives the precise physical range
\[
                    q<-3\quad\hbox{or}\quad 3<q<5 .
\]
Indeed \(S>0\) requires \(|q|>1\), then the sign of \(\sigma\) is that of \(q^2-9\), and \(L=-4(q-5)/(q-1)^2>0\) gives the last endpoint. In both ranges \(|k+2b|=|a+b|>2b\).

If \(k\) is odd or \(4\mid k\), the power of two in \(k+2b\) is at most two. Thus \(P\mid k+2b\). Reduction of \(Q\) modulo \(P\) gives \(P\mid12b^2\), hence \(P=3\) and \(k\equiv b\bmod3\). The two factors \(k-2b,k+4b\) are consequently signed powers of two. For odd \(k\) they must both have magnitude one, impossible since their difference is \(6b\). For \(4\mid k\), \(b\) is odd and \(|k-2b|=2\). The physical range then requires \(q=3+2/b\) with \(b>1\). The factors \(k+2b=2(2b+1)\) and \(k+4b=2(3b+1)\) give \(2b+1=3^s,\ s\ge1\), and \(3^{s+1}-1=2(3b+1)\) a power of two. For odd \(s+1\) this number is two modulo eight and exceeds two. For even \(s+1\) the two positive factors \(3^{(s+1)/2}\pm1\) would be powers of two differing by two. They must be two and four, forcing \(s=1,b=1\). This excludes both parities.

It remains to take \(k=2t\) with \(t,b\) odd. If \(P\ne3\), none of the three linear factors is divisible by \(P\), since substituting \(k=2b,-2b,-4b\bmod P\) gives \(12b^2,12b^2,24b^2\bmod P\) in \(Q\). All three factors are signed powers of two. In particular \(|k+4b|=2\). The physical range forces \(q=-3-2/b,\ k=-4b-2\). Now \(b+1\) and \(3b+1=3(b+1)-2\) are powers of two. If \(4\mid b+1\) the second is two modulo four and greater than two. Thus \(b=1,\ q=-5\), giving \(T=3/88,\ P=11\).

For \(P=3\), write \(Q/4=t^2+2b^2=3^s\). At \(s=1\), \(|t|=b=1\) gives only excluded endpoints or \(S=0\). At \(s\ge2\), any linear factor divisible by three has 3-adic valuation **exactly one**. Indeed if it were divisible by nine, substitution in \(Q\bmod9\) would give \(12b^2\) or \(24b^2\), nonzero since \(3\nmid b\). Therefore \(|k+4b|\in\{2,6\}\), using its 2-adic valuation one. With \(c=|k+4b|\) the physical range forces \(q=-3-c/b\). At \(c=2\) only \(k+2b\) is divisible by three, so \(b+1=3\cdot2^v,\ v\ge1\), and \(3b+1=9\cdot2^v-2\) is a power of two. This requires \(v=1,b=5\), yet \(Q=684=4\cdot9\cdot19\). At \(c=6\) the factor \(k-2b=-6(b+1)\) has odd part three and \(k+2b=-2(b+3)\) has odd part one. Thus \(b+1,b+3\) are powers of two differing by two, giving \(b=1,\ q=-9,\ T=5/1944\). Here \(1944=2^3 3^5\).

Both retained parameters are on the physical negative branch. At \(q=-9\) the ordered roots are \(L=14/25,\ S=20\). The spin pair is \((500/589,486/589)\), the slope is \(-842/369\), and the primitive perpendicular character \((369,842)\) has radial weight \(504\). The exact local deformation first differs at dilation order \(505\). For \(q=-5\) the corresponding order is \(441\) by §202. The reduced cover denominator divides the physical denominator, and neither 88 nor 1944 divides a prime power. This proves the prime-power claim for arbitrarily large exponents and completes the classification for at most one odd denominator prime. [Independent cubic and weight checks](check_critical_area_count.py)

### Counting the rational measurements with the covering degree free

If \(T=d n/m=N/D\), coprimality gives \(n\mid N\) and \(D\mid m\). Conversely these two divisibilities imply \(T/(n/m)\) is a positive integer. For each fixed \(T\), \(m\le H\) and \(\mathcal A\ge\alpha\), there are therefore at most
\[
                 \tau(N)\min\{H/D,\ T/\alpha\}                               \tag{1105}
\]
physical ratios to count, where \(\tau\) counts positive divisors. Indeed fix \(n\mid N\) and write \(m=Dl\), so \(l\le n/(\alpha D)\). This accounts for all covering degrees, even those sharing large factors with \(N\).

The cover ratio as a real function of \(q\) tends to zero as \(|q|\to\infty\). Thus \(T\ge\alpha\) bounds \(|a|/b\) by a constant depending only on \(\alpha\). Put \(j=\min\{|a-3b|,|a+b|,|a+3b|\}\). This is a positive integer. The other two distances are at least \(b\) and \(3b\) respectively, because the closest two pole locations are \(2b\) apart and the two extreme pole locations are \(6b\) apart. Since \(Q\ge8b^2\), (1104) gives \(D\ge 3jb^4/16,\ N\le C_\alpha b^5,\ T\le C'_\alpha b/j\). For fixed \(b,j\) there are at most six possible \(a\)'s, and \(j\le C''_\alpha b\).

For any \(\delta>0\), \(\tau(N)\ll_\delta N^\delta\). Indeed for sufficiently large primes \(p\) and all positive \(v\), \(v+1\le2^v\le p^{v\delta}\). The finitely many smaller primes contribute at most the finite product of the suprema of \((v+1)p^{-v\delta}\). Summing (1105) first over \(j\), the harmonic sum and divisor factor can accordingly be bounded by \(C_{\alpha,\eta}b^\eta\) for any \(\eta>0\). Hence
\[
       \# E_\alpha(H)\ \ll_{\alpha,\eta}\
             \sum_{b\ge1} b^\eta \min\{b,H/b^4\}
                   \ \ll_\eta\ H^{(2+\eta)/5},\qquad 0<\eta<3 .             \tag{1106}
\]
Splitting at \(b=H^{1/5}\) gives the last inequality. This proves the uniform upper bound even when the area has no upper cutoff.

### Realization of the counting exponent

On \(q<-3\), (1097) gives \(T>0,\ S=(q^2-1)/4>0\), and \(L=S-1/(TS)=-4(q-5)/(q-1)^2>0\). Thus \(0<L<S\). The continuous area \(T\) tends to zero at \(-\infty\) and diverges at \(-3^-\). Choose a compact \(q\)-interval of positive length mapped inside \(I\). A fixed two-dimensional rectangle in the \((a,b)\) plane, away from \(b=0\), can be chosen with \(b>0\) and \(a/b\) in this interval. Dilating it by \(B\) gives at least \(c B^2\) primitive integer pairs for all sufficiently large \(B\). Indeed the union bound for pairs sharing an integer factor \(l\ge2\) gives at most the rectangle area times \(B^2\sum_{l\ge2}l^{-2}+O(B\log B)\), by counting multiples in its two sides, with \(l=O(B)\). Here \(\sum_{l\ge2}l^{-2}\le3/4\). This argument in a rectangle in the \((n,m)\) plane also gives the stated \(H^2\) lower bound on all reduced fractions in \(I\).

Each of these distinct \(q\)'s gives a fraction \(T\) of denominator at most \(C B^5\) by (1104). Each \(T\) has at most five preimages by (1097). Take \(B=(H/C)^{1/5}\) and covering degree one. This proves the lower bound in (1103). The corresponding horizon parameters are regular by (1078). To verify the collar assertion, \(p=LS\) satisfies \(p-3=-(q^2-q-8)/(q-1)>0\) on this interval. The rotation slope is rational and negative, since its sign is the sign of \(3-p\) in \(R=[S(3-p)+2(3+L+S)p]/[(S-L)(3-p)]\). The two spin parameters \(S/(3+L+S),(S-L)/(3+L+S)\) are positive rational numbers. The positive primitive character perpendicular to this rational slope therefore has positive rational radial weight. A positive integer multiple has integer weight and supplies exactly the one-rotation deformation (116). The boundary obstruction for this nonzero germ is §199. Thus the exponent in (1103) is sharp for the horizon-direction obstruction even if one also requires an actual smooth one-rotation collar on the sphere. Whether any such area supports a distinct standard exterior remains open. [Direct rational checks and finite-height cross-check](check_critical_area_count.py) · [December search on rigidity and area](../sources/search_critical_rotation_counts_dec25.xml)
