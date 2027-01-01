# Working notes (not polished)

## A. Why multiplicative dressing cannot work (suggested route)
If M0 is PIE and B(s,t) entire symmetric with B(m_i^2,t)=polynomial, then on D the zeros of B(.,t) have bounded
speed, so their number is constant = deg B(.,m_i^2) =: d < infinity for t in D (open set, non-polar).
Scarcity theorem for analytic multifunctions (Aupetit; Slodkowski; Ransford) / Lelong-Gruman type theorem:
#zeros finite on a non-polar set => finite for all t outside a closed discrete set, B = P(s,t) e^{H}, P polynomial in s
with entire coefficients; crossing => P polynomial in both. So zero functions of B are algebraic: assumptions 1,2 hold for them.
=> counterexample has to be non-factorised (additive), e.g. sum of two amplitudes with the SAME poles.

## B. Asymptotic mechanism for a counterexample
For fixed t, M(s,t) ~ b1(t)(-s)^{j1(t)} + b2(t)(-s)^{j2(t)}*(oscillating) as s->+infinity.
On D the first dominates; where Re j1 = Re j2 (outside D) infinitely many zeros escape to s=infinity / branch points become dense.
Need: second term has poles at ALL s=n with comparable residue (else zeros move fast near integers: V + const fails),
and slopes of the zero lines in the region t in D large, s<0 (where V is exponentially small) must be finite
(V + eps*(psi(1-s)+psi(1-t)) fails: zero lines t=const).

Candidate: E(s,t) = int_0^1 z^{-s}(1-z)^{-t} Phi(z) dz, Phi(z)=Phi(1-z), Phi analytic near [0,1], singular at z_c=exp(+-i pi/3)
(|z_c|=|1-z_c|=1). Poles s=1,2,3..; residue of -E at s=n: R_n(t)=[z^{n-1}] (1-z)^{-t} Phi(z), polynomial of degree n-1.
Large n: R_n(t) ~ Phi(1) n^{t-1}/Gamma(t) + c n^{-k-1} cos(pi(n-t)/3+phi)   for Phi=(1-z+z^2)^k.
Zero lines: s+t = integer (first term), 2s+t = 3k+c for t<-k, s in D  and s+2t=3k+c for s<-k, t in D : bounded slopes.
Exchange line Re t=-k: branch points accumulate on the whole line => Assumption 1 violated (if PIE holds on D).
Assumption 2: kill the power term at t0: M=(s-t0)(t-t0)V + eps*E2 with E2(s,t0) ~ exp(-(pi/3)|Im s|) in the upper half plane
=> t-t0 ~ C exp(i pi s/3): logarithmic branch point f ~ (3/(i pi)) log(t-t0) -> infinity.

## C. Exact structure for the rational kernel (key formulas; to be verified numerically)
I(s,t) = int_0^1 z^{-s}(1-z)^{-t} dz/(1-z+z^2) = sum_k Gamma(k+1-s)Gamma(k+1-t)/Gamma(2k+2-s-t)
B(s,t) = int_0^infty x^{-s}(1+x)^{-t} dx/(1+x+x^2)   (Re s<1, Re(s+t)>-1)
Contour closing in the upper half z-plane (pole z_c=e^{i pi/3}):
   I + e^{-i pi s} B(s,t) + e^{i pi t} B(t,s) = (2pi/sqrt3) e^{-i pi (s-t)/3}
=> sin(pi t) I(s,t) = (2pi/sqrt3) sin(pi(s+2t)/3) - sin(pi(s+t)) B(s,t)        (*)
   sin(pi s) I(s,t) = (2pi/sqrt3) sin(pi(2s+t)/3) - sin(pi(s+t)) B(t,s)
Main amplitude V1 = Gamma(1-s)Gamma(1-t)/Gamma(1-s-t):  sin(pi t) V1 = sin(pi(s+t)) B1(s,t),
   B1 = Gamma(1-s)Gamma(s+t)/Gamma(t) = t int_0^infty x^{-s}(1+x)^{-1-t}dx.   Residue of V1 at s=n: (t)_n/(n-1)! > 0 for t>0.
CANDIDATE  M_eps = V1 - eps*I, eps>0 small. Residue at s=n: (t)_n/(n-1)! + eps [z^{n-1}] (1-z)^{-t}/(1-z+z^2).
   Zero equation for t in D, Re s<1:  sin(pi(s+t)) [B1+eps B](s,t) = eps (2pi/sqrt3) sin(pi(s+2t)/3).
   Exchange line for t: |B1(t,s)| ~ Gamma(1-t) s^t ~ eps  => Re t = 0 (outside D = nbhd of [1,inf)).
Fixed angle: s=-sigma t, log B1 = t[sigma log sigma+(1-sigma)log(1-sigma)]; exponent S(sigma)=that + i pi(2 sigma-1)/3;
   critical point sigma_c=e^{-i pi/3} has S(sigma_c)=0 and both numerator and denominator of ds/dt vanish there => speed stays bounded.
Perturbations that are O(delta) relative to max(B1*|sin|, eps*|sin|) on the cross keep PIE: room for Assumption 2 construction
   (Borel-type sum making M(s,t0) decay faster than any power in S while leading coefficient (t-t0)).

## D. Better kernel ("Option B"): Phi(z)=1/((1+z)(2-z)) = 1/(2+z(1-z)), poles z=-1 (|z|=1,|1-z|=2) and z=2
M(s,t) = V1 - eps*J,  V1=Gamma(1-s)Gamma(1-t)/Gamma(1-w), w=s+t,
J(s,t)=int_0^1 z^{-s}(1-z)^{-t}dz/((1+z)(2-z)) = (1/2) sum_k (-1/2)^k Gamma(k+1-s)Gamma(k+1-t)/Gamma(2k+2-w).
Exact:  sin(pi t) J = (pi/3)2^{-s} - (pi/3)2^{-t}cos(pi w) - sin(pi w) PV int_0^inf x^{-s}(1+x)^{-t}dx/((1-x)(2+x)).
N = M/(Gamma(1-s)Gamma(1-t)) = X1(1+eps rho_-) - X2 (1 - 2^{s-t}e^{i pi w}),   Im w>=0,
   X1=1/Gamma(1-w), X2=(eps/3)Gamma(t)2^{-s}/Gamma(1-s), rho_- = B'_-/B1 ENTIRE in s, B'_- = contour below x=1.
X2 has no zeros for Re s<=0 -> only one lattice (w=k). zeta:=log(X2/A), A=X1/(1-e^{2 pi i w}); d_s zeta ~ log(z*/2), d_t zeta ~ log(z*-1), z*=s/w.
Critical point only at s=-2t; exchange curve Re S=0 inside |w|<t, from s=0 to s=-2t. On |w|=t: Re S = 2 sin^2(psi)[log sin psi+(pi/2-psi)cot psi]>=0.
Uniform smallness of rho_- (|w|<=t) and of J/V1 (|w|>=t) from REAL-axis + semicircle estimates and the maximum principle:
  s>0: vertical line int u^{-s}(1-u)^{-t}Phi(u)du; -t<s<0: positive x-integral (PV at x=1); s<-t: vertical line in zeta=1/z (pole 1/2); |w|=t: z=1+e^{2 i theta}.
Zero-free lines Im zeta = pi(2k+1) (since Re(1-e^{2 pi i w})>=0 for Im w>=0) => each strip carries exactly 2 zeros for all t.
Exchange for t outside D, s->+inf: sin(pi(s+t)) C(t)s^t = 1, C(t)=3 Gamma(1-t)2^t/(pi eps): branch points at C(t)s^t=+-1.

## E. BREAKTHROUGH (13:55 UTC): exact Euler integrals make the PIE proof short; one explicit amplitude violates BOTH assumptions
(E1) rho_-(s,t) = (1/3)[ int_0^1 (1-v)^{t-1}(1-2v)^{s-1}dv + (1/2) int_0^1 (1-v)^{t-1}(1-v/2)^{s-1}dv ], first integral along the arc 1-2v=e^{i phi}, 0<=phi<=pi (|1-2v|=1, |1-v|=cos(phi/2)).
     => |rho_-| <= C t^{-1/2}, |d_s rho_-|,|d_t rho_-| <= C/t for ALL s with Im s>=0 (-c), Re s>=-2t. (one-line bounds)
(E2) P=J/V1 = (1/3)[ int_0^1 (1-v)^{-w}(1+v)^{s-1}dv + int_0^1 (1-v)^{-w}(1+v)^{t-1}dv ], Re w<1 => no zeros for Re w <= -(t-1).
(E3) N*pi/Gamma(w) = sin(pi w)(1+eps rho_-) - (eps/3)B(s,t) sin(pi s)[2^{-s}-2^{-t}e^{i pi w}] (B = Beta fn; |B(s,t)|<=B(Re s,Re t)) => for Re s>=x0 zeros sit at w=k+small.
(E4) zeros with Re s<=x0: (3/eps) G E = 1, G=2^s Gamma(1-s)/(Gamma(t)Gamma(1-w)), E=(1+eps rho_-)/(1-q). Compactness proof with chi=(1-s)/t -> chi_inf: cases generic / inf / 1 / 0 / 2. Collisions: near s=0, w=k: Lambert normal form omega e^omega = beta.
(E5) A2-example:  M = (s-t0)(t-t0)[V1 - eps J] + delta [f(s)+f(t)-f(t0)],  t0=-1/2, f(s)=int_0^1 z^{-s} e^{-z/(1-z)} dz = Gamma(1-s)U(1-s,0,1) = sum kappa_n/(n-s), kappa_n=[z^{n-1}]e^{-z/(1-z)}.
     M(s,t0)=delta f(s) ~ delta sqrt(pi e)(-s)^{-3/4} e^{-2 sqrt(-s)} flat => t-t0 ~ -delta f(s)/((s-t0)V1): f_0(t) ~ -(1/4) log^2(t-t0): isolated infinite-order branch point on the physical sheet
     (real zero f_0 = t0+O(delta) on D, runs to -inf as t decreases to t0). delta-term negligible against J (J ~ 2^{-s}/sin(pi t)) => PIE kept.

## F. Refinement for Assumption 2 (14:10 UTC): exponent beta=7/2 makes the log branch point ISOLATED
With f=int z^{-s} e^{-z/(1-z)}: |t-t0| ~ |zeta|^{-5/2} e^{-2 Re zeta} (s=-zeta^2): on a fixed circle the tract is left after finitely many turns and other branch points (zeros near s=+n) accumulate at t0.
Fix: f_beta(s)=int_0^1 z^{-s}(1-z)^{-beta} e^{-z/(1-z)}dz ~ sqrt(pi e) zeta^{beta-3/2} e^{-2 zeta}; near s>0: sin(pi s) f ~ sqrt(pi e) s^{beta/2-3/4} sin(pi s - 2 sqrt s + phi).
 - isolation at t0 needs f >= J-term near s=+n:  beta/2-3/4 >= 1;   PIE on D (t->inf, s=O(1)) needs f(t) <= t:  beta/2-3/4 <= 1.   => beta = 7/2 (borderline, fine for delta << eps).
FINAL AMPLITUDES (eps=1/4, delta=1/100):
 M_I  = V - eps J                                                      (Assumption 1 fails on the whole line Re t=0)
 M_II = (s+1/2)(t+1/2)(V-eps J) + delta [f(s)+f(t)-f(-1/2)], beta=7/2   (Assumption 2 fails: isolated log branch point at t=-1/2 on the physical sheet)
Physical sheet: for t in (-1/2,1) exactly one zero s=f_0(t)<-1/2 (monotonicity: (-s-1/2)V(1-eps P) decreasing in s, f increasing), f_0 -> -inf as t-> -1/2+.
PIE proof: zeros with Re s<=1/2: G(1+eps rho)=(eps/3)(1-q~), q~ = q + (3 delta/(pi eps)) 2^s sin(pi t)[f(s)+f(t)-f(-1/2)]/((s+1/2)(t+1/2)).

## G. Proof skeleton (14:30 UTC) - to be written out in solution/solution.md
PIE (t in D={Re t>1/2,|Im t|<1/4}), by contradiction with sequences of zeros:
 R1 Re s>=1/4: N pi/Gamma(w) = sin(pi w)+o(e^{pi|Im w|}) => f' -> -1.   R3 Re w<=-(Re t-1): N=X1(1-eps P), P=O(t^{-1/2}): no zeros.
 R2 Re s<=1/2, Re w>=-(Re t-1): (3/eps) G E=1; chi=(1-s)/t -> {inf: |G|->inf; (0,2) real: |G|->0; nonreal: f' -> -log(chi-1)/log(2(chi-1)/chi); 1: |G|->0; 2: A=2t+u, log G=1/2 log(t/pi)-u^2/4t => |u|->inf, f'->-2;
    0: psi(1-w)=psi(w)+pi cot(pi w): f'=-(1+o(1))/(1+omega(1+o(1))), omega=log(2t)(w-k); omega->-1: Lambert form, sqrt branch point, |f'|<=1+C(log t * dist)^{-1/2}}.
 compact t: |s| large => R1; |s| bounded => Weierstrass polynomial lemma |f'|<=C r^{-(1-1/m)}.
A1: s->+inf, t near iR: sin(pi w)=A(t)s^{-t}(1+O(s^{-1/2})), A=(eps pi/3)2^{-t}/Gamma(1-t). branch pts at A n^{-t}=(-1)^n.
A2: s=-zeta^2: 2 zeta-(1-2 tau) log zeta = -log tau + log(delta sqrt(pi e)/Gamma(3/2-tau)) + o(1): contraction => half plane Re log tau<log rho parametrises the tract: universal covering.
Factorisation: PIE without accumulation => pole spacing bounded above and below => zero counting O(R), genus 1; under "finitely many f_n branch in each compact of D": B~_n=b_n exp(s/c_n - a_n(t)), A_n=1.
