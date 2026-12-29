# PC-5102 · Low-mode gauge stabilization of time-domain Lorenz-gauge perturbations on Kerr: a harmonic-chart gauge, the boost of the hole in m = 1, and recovery of the Lorenz-gauge field

*Part I is ours. Part II is the run's write-up, verbatim, on the critical path; all numbers of sections, theorems and equations are those of Part II.*

# Part I. The claim, its status and how it was checked

## I.1 Claim and conditions

**Claim type: full solution (construction).** The problem asks for a scheme, its regime, regular boundary behaviour and frequency-domain benchmarks, not for a proof of discrete stability; none is claimed.

**Result.**
- For Kerr with |a| < M, evolve h_ab in the linearised harmonic gauge of the Cook–Scheel harmonic chart (HCG). These are the Lorenz-gauge equations plus three lower-order terms, (2.2′).
- Gauge modes and constraint violations then obey decoupled scalar waves and decay (Sec. 2).
- The only growing solution is a boost of the hole: m = ±1, and for inclined orbits also the odd part of m = 0. Its velocity is P/M in closed form, where P is the momentum that the switch-on deposits (Theorems 2, 3).
- The boost is removed by a momentum-free switch-on, by subtraction, or by one projection (Sec. 5.2).
- Theorem 8 proves that everything else settles, for every bound geodesic, given two unrefereed preprints.
- One more wave equation gives the retarded Lorenz-gauge field, in the form LGc (Theorem 5).
- Its m = 0 part grows linearly at a rate c > 0 in closed form. A known homogeneous solution cancels the growth (Theorem 6, Corollary 12).
- Free evolutions reproduce published Kerr redshifts and the Lorenz-gauge F^r (Sec. 8.7).

**Conditions.**
1. *Preprints.*
   - Theorems 8, 5(b), 6(b), 6(d) and Corollary 12(b) use two results:
     - (B1), Theorem 8.1 of Häfner–Hintz–Vasy, arXiv:2506.21183;
     - (B2), **Remark** 13.22 of Hintz, arXiv:2606.28008.
   - Theorems 5(b), 6(d) and Corollary 12(b) also use (B5), Proposition 14.8 of the same preprint.
   - All three are unrefereed. (B2) is a remark; the preprint justifies it by the arguments of the proof of a theorem.
   - The other inputs are cited theorems (Sec. 4.6, "Results used"; Sec. 2.3). None is re-proved here.
2. *"Retarded Lorenz-gauge field" means the form LGc* (Sec. 6.1): the gauge condition ∇^b h̄_ab = 0, with the constraint propagated by the four scalar equations (2.3).
   - The usual form LG propagates the switch-on violation with the one-form wave operator, which by the run's Proposition 6 (not claimed or included here) leaves the hole with a wrong mass (end of Sec. 6.1).
3. *Orbits and spins.*
   - The theorems hold for |a| < M and every bound geodesic.
   - Excluded are orbits that approach an unstable circular or spherical orbit asymptotically.
   - The source is switched on smoothly in finite time, from zero data.
   - On resonant orbits every switch-on deposits momentum, so subtraction is needed there (end of Sec. 4.6).
4. *Numerics* are for circular equatorial orbits only:
   - r0 = 8M with a/M ∈ {0, ±0.6, ±0.8, 0.9};
   - r0 = 6M with a = 0.6M.
   
   All modes are evolved, m ≤ 24 (m ≤ 34 at a = 0.9M), with no boundary condition and no filter.
5. *Benchmark precision is the spread of the large-ℓ tail fits* (Sec. 7.5).
   - Δz: the 4- and 5-term fits from ℓ = 8 differ from the published values by 4·10⁻⁹ to 3·10⁻⁷ (Table 3). Other fits differ by up to 3·10⁻⁶ (3 terms) and 8·10⁻⁶ (5 terms from ℓ = 6).
   - F^r: the 5-term values lie within the published uncertainties, which are 4·10⁻⁷ to 1.1·10⁻⁶ relative. The four fits span −2.5·10⁻⁷ to +1.6·10⁻⁶.
6. *Discrete stability is tested, not proved* (I.3).

## I.2 Status of each step

Labels: **proved** (in the text), **given** cited theorems or preprints ((B1), (B2), and (B5) where named), **numerical**. No step of the claimed results is computer-assisted; computer algebra confirms some identities (C1–C10, Sec. 8.1).

| # | Statement | Status |
|---|---|---|
| 1 | (1.3) is a harmonic chart for (1.1). Its slices cross the horizon and reach 𝓘⁺, so no boundary condition is needed (Sec. 1) | proved; C2 |
| 2 | HCG (2.1)–(2.2′). Prop. 1: Υ^b[L_ξ g] = □ξ^b. Prop. 2: □Υ_b = −16π∇^aT_ab | proved |
| 3 | Corollary of Sec. 2.3: constraint violations, and gauge vectors with r ξ smooth at 𝓘⁺, decay for all m | given DRSR, arXiv:1402.7034 |
| 4 | Theorems 1, 2: no growing modes. Of the power-growing solutions only the three boosts remain (one Jordan block in m = ±1) | given AHW, arXiv:2207.12952 (HHV, arXiv:1906.00860, for a = 0) |
| 5 | Theorem 3: the final state in closed form; β = P/M; the flux term −(11/3)M²β (C5) | proved under (S), which Theorem 8 removes |
| 6 | Theorem 8, Proposition 5, Lemma 9: every m settles, on every bound geodesic, resonant or not | given preprints (B1, B2) and theorems (B3, B4) |
| 7 | Sec. 5.2: the three cures | for the HCG: given preprints (B1, B2), through Theorems 3 and 8; for LGc via Theorem 5(b); numerical in LG |
| 8 | Theorem 5(a): h + L_ξ g with □ξ = −H[h] is the retarded LGc field and is smooth at the horizon | proved |
| 9 | Theorem 5(b): the recovered field converges | given preprints (B1, B2, B5) |
| 10 | Lemma 12, Theorem 6(a): the rate is c = 2μ(𝓔 − ⟨dτ_p/dt⟩) > 0 on every bound orbit | closed form of c and c > 0: proved; C10 and 2·10⁵ random orbits. That c is the rate (6(a)) uses h^(0) from Theorem 8: given preprints (B1, B2) |
| 11 | Theorem 6(b), (d): the gauge vector grows linearly, like c τ ω, and nothing else grows | given preprints: (b) B1, B2; (d) B1, B2, B5 |
| 12 | Theorem 7, Corollary 12: κ₀ L_{ξ_B} g cancels the growth | Theorem 7: given AHW, with h^(0) from Theorem 8 (B1, B2); 12(a), 12(c): given AHW; 12(b): given preprints (B1, B2, B5) |
| 13 | Secs. 7.1–7.5 and 8.1–8.7: the scheme; m = 0 stationary to 1.03·10⁵M (Table 2); the m = 1 growth equals the closed form to 7.6·10⁻⁷–1.7·10⁻⁶; the cures; the recovery; the benchmarks | numerical |

**Not claimed:**
- Theorem 6(c), whose proof uses that of Theorem 4;
- the last sentence of Corollary 12(c), which refers to Corollary 10.

Equation (6.4c) is used for F^r only as the completion that the published tables use.

## I.3 Discrete stability: tested, not proved

The semi-discrete system (Secs. 7.1–7.3) has growing modes. Only the damping of the L-stable Radau IIA step removes them, and only for steps above a threshold.

**Unresolved radial grid modes.**
- In the five cases examined (Sec. 7.2):
  - HCG: Re λ ≤ 0.16/M at |Im λ| ≥ 55/M;
  - LG at a = 0: Re λ ≤ 0.33/M at |Im λ| ≥ 36/M.
- The run's supplement (Sec. S18, not included) reports such modes at a = 0.6M, m = 2, J ≤ 3 and J ≤ 4, growing at up to 0.14/M.
  - For J ≤ 3 the scheme grows for steps of 0.005M–0.05M, and does not grow for 0.1M or 0.5M.
  - The production step for m = 2 is 2.32M.
  - For m = 24 (step 0.19M) the supplement says the threshold "was not determined".
- Near the innermost stable orbit the step must exceed 0.21M. The runs use at least 0.3M (Sec. 8.2).

**Modes at the edge of the J truncation at high spin** (Sec. 7.2).
- Rates: +0.080/M at a = 0.9M, m = 34; 0.0002/M and 0.0034/M at |a| = 0.8M.
- The cure is the bound Δτ ≥ 24M/J_max. It was used at a = 0.9M for m ≥ 18.
- The runs at |a| = 0.8M, and those at a = 0.9M with m ≤ 17, were made without it. Where one of their modes can grow, they end after 500M–600M.

**Run lengths.**
- m = 0 was evolved to 1.03·10⁵M.
- The m ≥ 1 runs are short. At a = 0.6M, r0 = 8M they end at 3052M (m = 1), 1726M (m = 2) and 621M (m = 12); `verify/` prints these.
- Long runs at high spin are not shown.

**Support.** Every evolved mode agrees with the periodic solution of the same discrete equations (Sec. 8.7):
- to 1.1·10⁻¹² for m ≥ 2 at |a| ≤ 0.8M;
- to 10⁻⁹ or better for m ≥ 2 at a = 0.9M;
- to 10⁻¹⁰–3.3·10⁻⁹ for m = 1.

The constraint violation from the switch-on decays in the runs, but at high spin some stays on the horizon. For m = 1 it is 5·10⁻⁴ (|∂h| ≈ 10³) at |a| = 0.8M and 4·10⁻² (|∂h| ≈ 2·10⁴) at 0.9M. It is constant in time and falls exponentially with J (Sec. 8.3, not included).

## I.4 What is not claimed

None of the following is claimed or included:
- Theorem 4 (Sec. 5.1);
- the gauge drivers (Sec. 5.3, Secs. 12–14):
  - Theorems 11 and 13–16, Corollaries 17–19 and their lemmas;
  - the computer-assisted Theorem 14 and Lemmas 16, 19 and 21;
  - in the driver gauges the components of r h at 𝓘⁺ that are not tangential to the spheres can grow (the radiation does not contain them);
- Theorem 9, Corollary 10, and Propositions 6 and 9;
- eccentric and inclined orbits (Secs. 8.8, 8.9), for which the run has orbit averages only;
- the shift of the innermost stable orbit;
- the second code (Sec. 8.12).
  - It uses finite differences in (τ, r, θ) with a 2D puncture, and reaches only 5·10⁻⁴ in Δz.
  - All accurate numbers come from the first code, whose source is a δ function on an element boundary.

## I.5 Prior work

There is no other Commons submission on PC-5102. The closest is #12264 (PC-5103, the conditioning of frequency-domain Kerr Lorenz-gauge solves). Dolan–Barack (arXiv:1211.4586) found the low-mode growth and asked for a gauge that stabilises m = 1. Thornburg (arXiv:2606.27016) stabilised ℓ = m = 1 on Schwarzschild by projection. The zero modes were classified by HHV and AHW. The chart is that of Cook–Scheel (Phys. Rev. D 56, 4775 (1997)). Of that paper only the record and the abstract were read; the properties used here are checked directly (C2). The README lists all related work. **New here, if correct:**
- the HCG cure;
- the m = 1 growth as the recoil of the hole, in closed form on Kerr;
- the rate and removal of the m = 0 Lorenz-gauge growth for every bound orbit;
- time-domain Kerr Lorenz-gauge self-force with every mode evolved and no filter.

## I.6 How this was checked; where to look first

- **The run** (Claude Opus 5.6, 48 h) checked identities by computer algebra and in 40-digit arithmetic, and the theorems by evolutions. Its "referees", "separate agents" and "review rounds" were **subagents of the same model**, 35 in all.
- **Our deep review** (Claude Opus 5.5):
  - It re-derived the harmonic property of (1.3) with its own sympy script, Propositions 1 and 2, Theorem 5(a), c = 2μΩL and the a = 0 constant of Theorem 7.
  - It read Theorems 1–3, checked (B1), (B2) and (B5) in the TeX sources, and re-evolved four production modes; these were identical to the stored ones.
  - It did **not** re-derive Proposition 5 or Steps 3–5 of Sec. 4.6.
- **`verify/`** reruns the computer checks of rows 1, 2, 5, 7, 8, 10, 12 and 13 from an empty copy (`check_output.txt`). It does not repeat the m = 0 runs to 10⁵M. Its F^r comes from the periodic solutions; the evolved modes agree with them to 3.3·10⁻⁹ or better (Sec. 8.7).
- **Part II** was checked by script against the run's file. **An audit** (Claude Opus 5.5, fresh context) followed Lemma 3, Proposition 5, Lemma 9, Steps 3–5 of Sec. 4.6, Lemma 12, Theorem 6(a) and the proof that c > 0 step by step (the bounds "with derivatives" only in outline), re-checked (1.3), the functions of Sec. 4.2 and the bound in Proposition 5 with its own scripts, checked (B1)–(B5) in the sources, and re-ran `verify/` in a fresh environment.

**Look first at:**
1. Proposition 5, the compensation of the logarithm at infinity;
2. Lemma 3, the transfer of (B1);
3. Steps 3–5 of Sec. 4.6, namely (4.17), (4.19) and the absence of small divisors;
4. the use of the remark (B2);
5. Lemma 12 and c > 0;
6. I.3.

---

# Part II. The run's write-up: verbatim excerpts on the critical path

*This part copies, verbatim and in the original order, the sections of the run's `solution/solution.md` (448,288 bytes, 2,008 lines) on which the claimed results of Part I depend. The run's own section, theorem, lemma, equation and table numbers are kept. The excerpts are:*
- *Sections 1–4 (the chart, the gauge, mode stability, the boost and its final state, and the settling theorem with the cited results (B1)–(B5));*
- *Section 5.2 (the three cures);*
- *Sections 6.1–6.3 and 6.5 (the Lorenz-gauge recovery, the m = 0 growth and its cancellation);*
- *Sections 7.1–7.5 (the scheme, its three discretisation instabilities and their cures, and the regularisation);*
- *Sections 8.1–8.7 (the results for circular equatorial orbits and the benchmarks).*

*Editorial changes are only these (a script in our drafting files checks them against the run's file):*
- *Every omitted range is replaced by one line in square brackets that starts with "Omitted" and gives its line numbers in `solution.md`. There are 15 such ranges:*
  - *Section 0 and the table of symbols;*
  - *Sections 5.1, 5.3, 6.4, 6.6 and 7.6, and the proof of Theorem 6(c);*
  - *the moving puncture in Section 7.4;*
  - *Figures 1 and 2 (the image files are not included), and the paragraph "Constraint violation" of Section 8.3 (Part I, I.3, restates its high-spin part);*
  - *the list of further tests in Section 8.4, and paragraphs of Sections 8.5 and 8.6 on the gauge drivers, Proposition 6, Theorem 9 and Corollary 10;*
  - *everything from the end of Section 8.7 on.*
- *44 references to omitted material in the included text, among them the run's supplement, are tagged "[not included]" or, for a partial list, "[Sec. 5.1 not included]". There are 35 such edits.*
- *One sentence of Section 7.3 is extended, as our deep review asked: "There is no boundary condition, no artificial dissipation and no filter" now continues ", but stability relies on the damping of the L-stable integrator for unresolved modes (Sec. 7.2)."*

*Paths in this part are relative to the run's folder `solution/`. Of the run's scripts in `code/`, the 31 that the checks of the claimed results need are in `verify/code/` of this package, unchanged. The run's stored outputs of these checks (`data/out/<name>.txt`) are in `verify/expected/`, unchanged. Its other scripts, the supplement, the evolution data and the figures are not included.*

*"Independent" in this part means a separate method, code path or set of variables. It does not mean a separate person. The included text does not mention the run's subagents, which were of the same model as the run (Part I, I.6).*

# Low modes of metric perturbations on Kerr in the time domain: a gauge without secular gauge growth, the origin and removal of the m = 1 growth, and exact recovery of the Lorenz-gauge field

Physics Commons problem PC-005102. Units $G=c=1$, signature $(-,+,+,+)$, particle mass $\mu$. In all numerical
statements $M=1$ and $\mu=1$. "Lorenz gauge" means $\nabla^b\bar h_{ab}=0$, $\bar h_{ab}=h_{ab}-\tfrac12 g_{ab}\,g^{cd}h_{cd}$.

---

*[Omitted from this document: lines 8–105 of the run's `solution.md`, that is, Section 0, "The answer in brief" (the run's summary of all its results, with its main theorem and reading guide). Part I of this document replaces it; most of the results it lists are not claimed here.]*
## 1. Setting and notation

**Kerr metric**, ingoing coordinates $(v,r,\theta,\tilde\varphi)$, $\Sigma=r^2+a^2\cos^2\theta$, $\Delta=r^2-2Mr+a^2=(r-r_+)(r-r_-)$, $r_\pm=M\pm\sqrt{M^2-a^2}$, $|a|<M$:
$$g=-\Big(1-\frac{2Mr}{\Sigma}\Big)dv^2+2dv\,dr-2a\sin^2\!\theta\,dr\,d\tilde\varphi-\frac{4Mar\sin^2\!\theta}{\Sigma}dv\,d\tilde\varphi+\Sigma d\theta^2
+\frac{(r^2+a^2)^2-\Delta a^2\sin^2\!\theta}{\Sigma}\sin^2\!\theta\,d\tilde\varphi^2 .\tag{1.1}$$
$\sqrt{-g}=\Sigma\sin\theta$, and the scalar wave operator is
$$\Sigma\,\Box f=\partial_r(\Delta\partial_r f)+2(r^2+a^2)\partial_v\partial_rf+2r\,\partial_vf+2a\,\partial_r\partial_{\tilde\varphi}f+2a\,\partial_v\partial_{\tilde\varphi}f+a^2\sin^2\!\theta\,\partial_v^2f+\Delta_{S^2}f .\tag{1.2}$$

**Harmonic chart.** (logarithms of lengths are in units of $M$)
$$T=v-r-2M\ln(r-r_-),\qquad X+iY=(r-M+ia)\,e^{i\tilde\varphi}\sin\theta,\qquad Z=(r-M)\cos\theta .\tag{1.3}$$
Each of the four functions satisfies $\Box X^a=0$ (check C2). $(X,Y,Z)$ are oblate spheroidal coordinates with radius $r-M$, so the chart is regular for $r>M$,
in particular across the horizon $r=r_+>M$. All components $h_{ab}$, $\Gamma^a_{bc}$, $\partial_a$ without further comment refer to this chart; in it $g^{cd}\Gamma^a_{cd}=0$. At large $r$,
$g_{TT}=-1+\frac{2M}{r}$, $g_{ij}=(1+\frac{2M}{r})\delta_{ij}$, $g_{Ti}=O(r^{-2})$.
For complex components: $X^\pm=X\pm iY$, $\partial_\pm=\tfrac12(\partial_X\mp i\partial_Y)$; a component with $s_\pm$ indices of type $dX^\pm$ carries azimuthal number $\mu=m-(s_+-s_-)$ inside an $m$-mode.

**Slices.** $\tau=T-r-2M\ln r$ and $x=1/r\in[0,1/r_+]$. With $k(x)=2+2Mx\big(1+\tfrac1{1-r_-x}\big)$,
$$\Sigma\,g^{\tau\tau}=-2Mk\,(2M+r_+-a^2x)+a^2\sin^2\!\theta\le-8Mr_++a^2<0 ,\tag{1.4}$$
so the slices $\tau=$ const are spacelike, cross the future horizon and reach future null infinity ($\tau\to t-r_*$ up to a constant).
The principal part in $(\tau,x)$ is $x^2(1-r_+x)(1-r_-x)\,\partial_x^2$ plus $\partial_\tau\partial_x$ with coefficient $+2$ at $x=0$ and $-4M/r_+$ at $x=1/r_+$. Both ends are
characteristic and no characteristic enters the domain there. Hence **no boundary condition is imposed**: ingoing regularity at the
horizon is smoothness of $h_{ab}$ at $r=r_+$, and the outgoing condition is smoothness of $r\,h_{ab}$ at $x=0$.

**Regular fields.** $h$ is called *regular* if the components $h_{ab}$ in the chart (1.3) are smooth for $r\ge r_+$ away from the particle and
$O(r^{-1+\varepsilon})$ for every $\varepsilon>0$, at fixed $\tau$ and with all derivatives $r\partial_r,\partial_\theta,\partial_{\tilde\varphi},\partial_\tau$. (The $\varepsilon$ only allows for
logarithms such as $x\ln x$, which occur in boosts.) A *mode* is $h=e^{-i\sigma\tau}\hat h$ with $\hat h$ stationary and regular.

**Source.** $T^{ab}=\mu\int u^au^b\,\delta^4(x-x_p(\tau_p))(-g)^{-1/2}d\tau_p$ on a bound geodesic $x_p$ ($r$ stays between two radii outside the hole and oscillates between simple turning points, or is constant; orbits that approach an unstable circular or spherical orbit asymptotically are excluded throughout) with energy $\mathcal E=-u_T$ and angular momentum $L=u_{\tilde\varphi}$ per unit mass. The evolution starts from $h=0$ and the source is switched on,
$T\to\chi(\tau)T$, with $\chi$ smooth, $\chi=0$ early, $\chi=1$ late. A *circular* orbit is equatorial in this text unless its inclination is mentioned. (In the code $\chi=\frac12[1+{\rm erf}((\tau-\tau_0)/w)]$, truncated where it is $<10^{-16}$.) During the switch-on $T$ is not
conserved: $\nabla_a(\chi T^{ab})=T^{ab}\partial_a\chi$.

Sign conventions: $\delta R_{ab}[h]=-\tfrac12\Box h_{ab}-R_{acbd}h^{cd}+\nabla_{(a}\Upsilon^{\rm L}_{b)}$, where $\Upsilon^{\rm L}_b[h]\equiv\nabla^c\bar h_{cb}$ is the violation of the Lorenz gauge condition. $\mathsf G$ denotes trace reversal, $\mathsf GS_{ab}=S_{ab}-\frac12g_{ab}g^{cd}S_{cd}$.

*[Omitted from this document: lines 138–161 of the run's `solution.md`, that is, the table "Symbols that are used in several sections" (each symbol is defined where it first occurs; most rows concern the gauge drivers of Section 5.3). Not needed for the included text.]*

---

## 2. The gauge: gauge modes and constraint violations are scalar waves

### 2.1 Definition
$$\Upsilon_b[h]=\nabla^a\bar h_{ab}-H_b[h],\qquad H_b[h]=\Gamma_{b\,cd}h^{cd},\qquad \Gamma_{b\,cd}=g_{be}\Gamma^e_{cd}.\tag{2.1}$$
Three equivalent readings:

* $\Upsilon^b=\frac1{\sqrt{-g}}\partial_a(\sqrt{-g}\,\bar h^{ab})$, because $\nabla_a\bar h^{ab}=\frac1{\sqrt{-g}}\partial_a(\sqrt{-g}\bar h^{ab})+\Gamma^b_{ac}\bar h^{ac}$ and $g^{ac}\Gamma^b_{ac}=0$.
* $\Upsilon^b[h]=-\frac{d}{d\epsilon}\big(\Box_{g+\epsilon h}X^b\big)_{\epsilon=0}$: the background coordinates stay harmonic for the perturbed metric.
* Covariantly, $\Upsilon^b=\nabla_a\bar h^{ab}-C^b_{cd}h^{cd}$, where the tensor $C=\Gamma[g]-\Gamma[\eta]$ is the difference to the flat connection $\mathring\nabla$ of $\eta_{ab}dX^adX^b$,
  and $\partial_{(a}\Upsilon_{b)}=\mathring\nabla_{(a}\Upsilon_{b)}$. In this form the gauge can be used in a code based on any coordinates and any tetrad.

I call it the **harmonic-chart gauge (HCG)**. The evolution operator is
$$E_{ab}[h]=\delta R_{ab}[h]-\partial_{(a}\Upsilon_{b)}[h]=-\tfrac12\Box h_{ab}-R_{acbd}h^{cd}-\Gamma^c_{ab}\Upsilon^{\rm L}_c+\partial_{(a}H_{b)} .\tag{2.2}$$
Compared with the Lorenz-gauge equation $-\frac12\Box h_{ab}-R_{acbd}h^{cd}=8\pi\mathsf GT_{ab}$, only the last two, lower-order, terms are new; their
coefficients are smooth at the horizon and $O(r^{-2})\,\partial h$, $O(r^{-3})\,h$ at infinity.

In terms of the trace-reversed field, in which $m$-mode codes are usually written, the evolution equation is
$$\nabla^c\nabla_c\bar h_{ab}+2R_a{}^c{}_b{}^d\,\bar h_{cd}+2\,\Gamma^c_{ab}\Upsilon^{\rm L}_c-2\,\partial_{(a}H_{b)}+g_{ab}\,g^{cd}\partial_cH_d=-16\pi T_{ab},\qquad\Upsilon^{\rm L}_b=\nabla^c\bar h_{cb},\quad H_b=\Gamma_{b\,cd}\,\bar h^{cd}\tag{2.2'}$$
(check I6; the trace drops out of $H_b$ because $g^{cd}\Gamma_{b\,cd}=0$). An existing Lorenz-gauge code solves the same equation without the three terms that contain $\Upsilon^{\rm L}$ and $H$, so these terms are all that has to be added.
In coordinates other than (1.3), replace $\Gamma$ by the tensor $C=\Gamma[g]-\Gamma[\eta]$ and $\partial$ by $\mathring\nabla$.

### 2.2 Two identities
**Proposition 1 (gauge sector).** For every vector field $\xi$: $\ \Upsilon^b[\mathcal L_\xi g]=\Box(\xi^b)$, the scalar wave operator acting on each component function.

*Proof.* Let $\phi_\epsilon$ be the flow of $\xi$. By naturality $\Box_{\phi_\epsilon^*g}(\phi^*_\epsilon X^b)=\phi_\epsilon^*(\Box_gX^b)=0$. The $\epsilon$-derivative at $0$ is
$\frac{d}{d\epsilon}\Box_{g+\epsilon\mathcal L_\xi g}X^b+\Box_g(\xi(X^b))=0$, and $\xi(X^b)=\xi^b$. $\square$

**Proposition 2 (constraint sector).** For every one-form $C$ with components $C_b$ in the harmonic chart: $\ 2\nabla^a\big(\mathsf G\,\partial_{(\cdot}C_{\cdot)}\big)_{ab}=\Box(C_b)$. Consequently
$$E[h]=8\pi\,\mathsf GT\quad\Longrightarrow\quad \Box\,\Upsilon_b=-16\pi\,\nabla^aT_{ab}\qquad(b=T,X,Y,Z,\ \text{decoupled}).\tag{2.3}$$

*Proof.* For symmetric $S$, using $g^{ac}\Gamma^e_{ac}=0$ and $\Gamma_{e\,cb}S^{ec}=\frac12S^{ec}\partial_bg_{ec}=-\frac12S_{ec}\partial_bg^{ec}$:
$\nabla^aS_{ab}=g^{ac}\partial_cS_{ab}+\tfrac12S_{ac}\,\partial_bg^{ac}$. With $P_{ab}=\partial_{(a}C_{b)}$ and $p=g^{ac}\partial_aC_c$,
$$2\nabla^aP_{ab}=g^{ac}\partial_a\partial_cC_b+g^{ac}\partial_b\partial_cC_a+(\partial_aC_c)\,\partial_bg^{ac}=\Box C_b+\partial_bp ,$$
because $\Box C_b=g^{ac}\partial_a\partial_cC_b$ in a harmonic chart; and $2\nabla^a(-\frac12g_{ab}p)=-\partial_bp$. For (2.3), $\nabla^a(\mathsf G\,\delta R[h])_{ab}=0$ is the linearised Bianchi identity on a
Ricci-flat background, and $\mathsf G\mathsf G=1$. $\square$

For comparison, the standard Lorenz-gauge system has the *one-form* wave operator in both places, $\Upsilon^{\rm L}_b[\mathcal L_\xi g]=\Box\xi_b$ and $\Box\Upsilon^{\rm L}_b=-16\pi\nabla^aT_{ab}$. That operator has a zero mode on Kerr
(Sec. 6), and this is the source of the $m=0$ growth.

### 2.3 Consequence: constraint violations and decaying gauge vectors cannot grow
Dafermos, Rodnianski and Shlapentokh-Rothman (arXiv:1402.7034) prove for every $|a|<M$ that sufficiently regular finite-energy solutions of $\Box\psi=0$ on Kerr have bounded (higher-order) energies and satisfy an integrated
local energy decay estimate (Theorems 3.1 and 3.2), and on hyperboloidal slices that reach null infinity they decay pointwise (Corollary 3.1): $r|\psi-\psi_\infty|\le C\sqrt E\,\tau^{-1/2}$ and, for $r\le R$,
$|\psi-\psi_\infty|\le C\sqrt E\,\tau^{-3/2+\delta}$. The slices used here are of this type. After the switch-on $\Upsilon_b$ solves the homogeneous equation, and on any later slice its data are smooth, with $r\Upsilon_b$ smooth at null infinity (the source of (2.3) is supported on a bounded piece of the world line and is a smooth function along it), so the energies in these theorems are finite. Applied component by component to (2.3), and to $\xi^b$ in Proposition 1:

> **Corollary.** For all $|a|<M$ and all $m$: in the harmonic-chart gauge the constraint violation $\Upsilon_b$, and every residual gauge vector $\xi^b$ whose data are smooth with
> $r\,\xi^b$ smooth at null infinity, are bounded and decay at least as $\tau^{-3/2+\delta}$ at fixed $r$. There is no growing constraint mode, and no growing gauge mode of this kind.

What this does *not* cover are gauge vectors that do not decay at infinity (translations, boosts, vectors with direction-dependent limits) and the physical perturbations. They are the subject of Secs. 3-5. The first-order terms of (2.2) do not amplify trapped high-frequency waves more than polynomially (Proposition 4, Sec. S15 [not included]); this is not used below.

---

## 3. Mode stability of the gauge-fixed equations

**Lemma 1 (static scalar waves).** Let $f$ be a stationary solution of $\Box f=0$ on $r\ge r_+$, smooth up to the horizon. Then for every $(\ell,m)$ the projection of $f$ on $Y_{\ell m}(\theta,\tilde\varphi)$ is a multiple of
$P_{\ell m}(r)$, a polynomial of degree exactly $\ell$. Hence $f=o(r)$ implies $f=$ const, and $f\to0$ at infinity implies $f=0$.

*Proof.* By (1.2) with $\partial_v=0$ the equation separates in ordinary spherical harmonics: $(\Delta R')'+2iam\,R'-\ell(\ell+1)R=0$. With $z=(r-r_+)/(r_+-r_-)$ and $\alpha=2iam/(r_+-r_-)$ it becomes
$z(1+z)R''+(1+2z+\alpha)R'-\ell(\ell+1)R=0$. The exponents at $z=0$ are $0$ and $-\alpha$. Since $\alpha$ is imaginary, the second solution is $z^{-\alpha}\times$(power series), or logarithmic if $\alpha=0$; it is not smooth. The smooth
solution is $\sum c_kz^k$ with $c_{k+1}=c_k\,\frac{\ell(\ell+1)-k(k+1)}{(k+1)(k+1+\alpha)}$. It terminates at $k=\ell$, and $c_\ell\ne0$. $\square$ (check C3)

Let $\partial_Mg|_X$, $\partial_{\vec a}\,g|_X$ be the derivatives of the Kerr family $g_{(M,\vec a)}$ *at fixed harmonic coordinates* $X^a$ (three components of $\vec a$; at the axis direction this is $\partial_ag|_X$). Put
$$\mathcal K_0=\mathrm{span}\{\partial_Mg|_X,\ \partial_{a^i}g|_X,\ \mathcal L_{\partial_i}g\}\quad(i=1,2,3),\qquad\dim\mathcal K_0=7 .$$
All seven are regular and solve $E[h]=0$ with $\Upsilon=0$: the first four because every member of the family is Ricci flat and has $\Box_gX^b=0$, the last three by Proposition 1.

**Theorem 1 (mode stability).** Let $|a|<M$, ${\rm Im}\,\sigma\ge0$, and let $h=e^{-i\sigma\tau}\hat h$ be a regular mode with $E[h]=0$.
(a) If $\sigma\neq0$ then $h=0$. (b) If $\sigma=0$ then $h\in\mathcal K_0$.

*Proof.* (i) By (2.3) the four functions $\Upsilon_b$ are regular scalar modes with $\Box\Upsilon_b=0$. For $\sigma\ne0$ they vanish by mode stability for scalar waves (Andersson-Häfner-Whiting [AHW], arXiv:2207.12952, Theorem 4.7(1), which rests on the work of Whiting, Shlapentokh-Rothman and
others); for $\sigma=0$ they vanish by Lemma 1. Hence $\delta R_{ab}[h]=0$.
(ii) For $0<|a|<M$, [AHW] Theorem 6.1 says that a mode solution of the linearised vacuum equations of this class is $h=\dot g(\dot M,\dot{\vec a})+\mathcal L_\omega g$, where $\omega$ is an outgoing mode in $\bar H_b^{\infty,q-1}$ for any
$q<-\frac12$ with $h\in\bar H^{\infty,q}_b$, i.e. $\omega=O(r^{\varepsilon})$ (and $\dot g=0$ if $\sigma\ne0$). For $a=0$ the same is Häfner-Hintz-Vasy [HHV21], arXiv:1906.00860, Theorem 8.1. (These theorems are stated on $r\ge r_0$ with some $r_0<r_+$, and for $a>0$. A mode that is smooth on $r\ge r_+$ extends there: continue it smoothly and subtract the retarded solution for the source that results,
which is supported in $r<r_+$ and vanishes to infinite order at $r_+$. The case $a<0$ follows by the reflection $Y\to-Y$.) The linearised Kerr family used there differs from $\partial_Mg|_X,\partial_{\vec a}g|_X$ by the Lie derivative along the
derivative of a coordinate change, which is stationary, smooth at the horizon and $O(\ln r)$; absorb it in $\omega$.
(iii) Then $0=\Upsilon^b[h]=\Box(\omega^b)$ by Proposition 1. If $\sigma\neq0$: $\omega^b=0$ by [AHW] Theorem 4.7(1). If $\sigma=0$: $\omega^b=o(r)$ is constant by Lemma 1, so $\mathcal L_\omega g\in\mathrm{span}\{\mathcal L_{\partial_i}g\}$. $\square$

For $|m|\ge2$ there are thus no non-decaying modes at all. In the sector even under the reflection $Z\to-Z$, which is the only one excited by equatorial orbits, the zero modes are $\partial_Mg|_X,\partial_ag|_X$ for $m=0$ and one translation $\mathcal L_{\partial_\mp}g$ for each of $m=\pm1$.

---

## 4. Conserved charges, growing solutions, and the final state

### 4.1 Self-adjointness
**Proposition 3.** For all symmetric $h,k$: $\ k^{ab}(\mathsf GE[h])_{ab}-h^{ab}(\mathsf GE[k])_{ab}=\nabla_aW^a[h,k]$ with
$$W^a[h,k]=-\tfrac12\left(k^{bc}\nabla^a\bar h_{bc}-h^{bc}\nabla^a\bar k_{bc}\right)+\bar k^{ab}H_b[h]-\bar h^{ab}H_b[k].\tag{4.1}$$

*Proof.* The first two terms of (2.2) give the first term of $W$, because $\mathsf G$ commutes with $\Box$ and $g^{ab}R_{acbd}h^{cd}=0$. For $P_{ab}[h]=\partial_{(a}H_{b)}-\Gamma^c_{ab}\Upsilon^{\rm L}_c$:
$k^{ab}(\mathsf GP[h])_{ab}=\bar k^{ab}\partial_aH_b[h]-\bar k^{ab}\Gamma^c_{ab}\Upsilon^{\rm L}_c[h]=\nabla_a(\bar k^{ab}H_b[h])-\Upsilon^b[k]H_b[h]-H^b[k]\Upsilon^{\rm L}_b[h]$, using $\nabla_a(\bar k^{ab}w_b)=\bar k^{ab}\partial_aw_b+\Upsilon^b[k]w_b$ and $\bar k^{ab}\Gamma^c_{ab}=k^{ab}\Gamma^c_{ab}$. Since $\Upsilon=\Upsilon^{\rm L}-H$, the last two terms are $-\Upsilon^{{\rm L}\,b}[k]H_b[h]-H^b[k]\Upsilon^{\rm L}_b[h]+H^b[k]H_b[h]$, symmetric in $h\leftrightarrow k$. $\square$ (check I5)

### 4.2 Dual zero modes in closed form
Let $f$ solve $\Box f=0$ for $r>r_+$, with $f=O(|\ln(r-r_+)|)$ near $r_+$ at fixed $v$, and
$$\big[\Delta\partial_r+2a\,\partial_{\tilde\varphi}+2(r^2+a^2)\partial_v\big]f\to0\quad\text{at }r=r_+ .\tag{4.2}$$
Then $\Theta(r-r_+)f$, a locally integrable function, solves the wave equation across the horizon in the distributional sense: integration by parts over $r>r_++\epsilon$ leaves boundary terms that contain $\Delta f$ and the left-hand side of (4.2), and both vanish as $\epsilon\to0$. Define the *outgoing* chart functions
$$T_{\rm out}=v-2r_*+r+2M\ln(r-r_-),\qquad X_-\pm iY_-=(r-M\mp ia)\,e^{\pm i\varphi_{\rm out}}\sin\theta,\qquad \varphi_{\rm out}=\tilde\varphi-\frac{2a}{r_+-r_-}\ln\frac{r-r_+}{r-r_-},\tag{4.3}$$
$dr_*/dr=(r^2+a^2)/\Delta$, $r_*-r-2M\ln r\to0$ at infinity. (These are the images of $T,X,Y$ under the $t$-$\varphi$ reflection.) The functions $1,\ Z,\ T_{\rm out},\ X_-,\ Y_-$ satisfy $\Box f=0$ and (4.2) (checks C1, C2). The corresponding statement for $X,Y,T$ of the ingoing chart is false.

For $\zeta^b=\Theta(r-r_+)f^b$ with such $f^b$, Proposition 1 gives $E[\mathcal L_\zeta g]=-\partial_{(\cdot}(g_{\cdot)b}\Box\zeta^b)=0$ as a distribution on a neighbourhood of $r\ge r_+$. These $k_\zeta=\mathcal L_\zeta g$ are the **dual zero modes**; $k_\zeta$ is not regular (it has support in $r\ge r_+$ with a singular layer on the horizon), but it can be paired with fields that are smooth at the horizon. I use
$$\zeta_{(T)}=\Theta\,\partial_T,\quad \zeta_{(j)}=\Theta\,\partial_j,\quad \zeta_{(\varphi)}=\Theta\,(X_-\partial_Y-Y_-\partial_X),\quad \zeta_{(Kj)}=\Theta\,(T_{\rm out}\partial_j+X_-^j\partial_T).\tag{4.4}$$
At infinity they agree with $\partial_T,\partial_j,\partial_{\varphi}$ and the boosts $K_j=T\partial_j+X_j\partial_T$ up to $O(1/r)$.

### 4.3 Charges and their balance law
Let $E[h]=8\pi\mathsf G(\chi T)$ with zero initial data. Since $k_\zeta^{ab}T_{ab}=2T^{ab}\nabla_a\zeta_b$, Proposition 3 gives for $J^a=W^a[h,k_\zeta]-16\pi\chi T^{ab}\zeta_b$ the identity $\nabla_aJ^a=-16\pi\,\zeta_bT^{ab}\partial_a\chi$. Hence
$$Q_\zeta(\tau):=-\frac1{16\pi}\int_{\tau}J^a\,\nabla_a\tau\,\sqrt{-g}\,d^3x,\qquad
\frac{dQ_\zeta}{d\tau}=\mu\,\chi'(\tau)\,\zeta_bu^b+F_\zeta,\qquad F_\zeta=\frac1{32\pi}\oint\left(\hat{\bar k}_\zeta\!\cdot\partial_\tau\hat h-\hat{\bar h}\cdot\partial_\tau\hat k_\zeta\right)d\Omega .\tag{4.5}$$
Here $\hat h=\lim r\,h$, $\hat k_\zeta=\lim r\,k_\zeta$ at $\mathscr I^+$, contracted with $\eta$. For $\zeta_{(T)},\zeta_{(j)},\zeta_{(\varphi)}$ one has $\hat k_\zeta=0$ (the leading metric term is static and spherically symmetric), so $F_\zeta=0$. For the boosts
$$\hat k_{(Kj)}=\kappa_{(j)},\qquad \kappa_{(j)ab}=-2Mn_j\,\delta_{ab}+4M(\delta_{Ta}\delta_{jb}+\delta_{Tb}\delta_{ja}),\qquad n_j=X_j/r,\tag{4.6}$$
$$\frac1{32\pi}\oint\bar\kappa_{(i)}\cdot\kappa_{(j)}\,d\Omega=-\frac{11}{3}M^2\,\delta_{ij}\qquad\text{(check C5)}.\tag{4.7}$$

**Lemma 2 (meaning of the charges).** If $\Upsilon[h]=0$ and $\delta R[h]=8\pi\mathsf GT$ on a slice, then $Q_\zeta[h]=\frac1{16\pi}\oint_\infty U_\zeta[h]$, a surface integral at infinity that depends only on the asymptotic Killing field to which $\zeta$ tends: $Q_{(T)}=-M_\infty$, $Q_{(\varphi)}=J_\infty$, $Q_{(j)}=P_j$, the total mass, angular momentum and linear momentum of the perturbation. On pure-gauge fields generated by the asymptotic Killing fields $\zeta,\omega\in\{\partial_T,\partial_j,K_j,R_j\}$ ($R_j$: rotation about the axis $j$, $R_Z=\partial_\varphi$)
$$Q_\zeta[\mathcal L_\omega g]=\bar Q_{[\zeta,\omega]},\qquad \bar Q_{\partial_T}=-M,\ \ \bar Q_{R_Z}=aM,\ \ \bar Q_{\partial_j}=\bar Q_{K_j}=\bar Q_{R_X}=\bar Q_{R_Y}=0 .\tag{4.8}$$
With $[\partial_i,K_j]=\delta_{ij}\partial_T$, $[K_X,K_Y]=\partial_\varphi$: the field $h=-\beta^j\mathcal L_{K_j}g$ (a hole moving with velocity $\beta$) has $P_j=M\beta_j$, and $h=-d^j\mathcal L_{\partial_j}g$ (a hole displaced by $d$) has $Q_{(Kj)}=-Md_j$.

*Proof.* For arbitrary $h$ and $\zeta$, self-adjointness of the linearised Einstein tensor $S[h]=\mathsf G\delta R[h]$ and $S[\mathcal L_\zeta g]=0$ give the off-shell identity $\nabla_a(2S^{ab}[h]\zeta_b-w^a[h,\mathcal L_\zeta g])=0$, where $w^a=W^a+\bar k^{ab}\Upsilon_b[h]-\bar h^{ab}\Upsilon_b[k]$. An identically conserved local current is exact (algebraic Poincaré lemma): $2S^{ab}\zeta_b-w^a=\nabla_bU_\zeta^{ab}[h]$. On the slice, $w=W$ and $S=8\pi T$, so $J^a=-\nabla_bU^{ab}_\zeta$, and $\zeta=0$ inside the horizon leaves only the sphere at infinity. A change $\delta\zeta=O(1/r)$ changes $r^2U$ only by $O(1/r)$ for $h=O(1/r)$. This is clear by counting powers except for the products $\delta\zeta\,\partial_\tau h$; their sum is $O(1)$ and is proportional to components of $\nabla^a\tau\,\partial_\tau(r\,\bar h_{ab})$, which vanish in the limit because $\Upsilon[h]=0$.
For (4.8): $W^a[h,k]=-W^a[k,h]$ implies that $\oint U_\zeta[\mathcal L_\omega g]$ is antisymmetric in $\zeta,\omega$ on every sphere. It is therefore insensitive to $O(1/r)$ changes of either vector field and of the chart, and may be evaluated in the asymptotically equivalent chart $(t,(r-M)n^i)$ built from Boyer-Lindquist coordinates, where all expansion coefficients are polynomials in $M$ and $a$. By dimension, by antisymmetry, and because the reflection $Y\to-Y$ is equivalent to $a\to-a$, the only possible values are
$Q_{\partial_i}[\mathcal L_{K_j}g]=c_1M\delta_{ij}$, $Q_{K_i}[\mathcal L_{K_j}g]=c_2\,aM\,\epsilon_{ij}$ (equatorial components), $Q_{\partial_i}[\mathcal L_{\partial_j}g]=0$, and, if a rotation is involved, a number times $aM$ (for $a=0$ and for $M=0$ one has $\mathcal L_{R_j}g=0$), with numbers that are fixed by the terms linear in $M$, i.e. by linear gravity on Minkowski space. There $\oint U_\zeta$ is Poincaré covariant, which gives $Q_\zeta[\mathcal L_\omega h]=Q_{[\zeta,\omega]}[h]$ and hence (4.8). The normalisation is $Q_{(T)}[\partial_Mg]=-1$, $Q_{(\varphi)}[\partial_ag|_X]=M$. $\square$

### 4.4 The only growing solutions are boosts
**Theorem 2.** Let $h=\sum_{k=0}^N\tau^kh_k$ with stationary regular $h_k$ solve $E[h]=0$. Then $N\le1$ and $h\in\mathcal K_0\oplus\mathrm{span}\{\mathcal L_{K_j}g,\ j=1,2,3\}$, $K_j=T\partial_j+X_j\partial_T$.

*Proof.* The highest coefficient of the polynomial $\Upsilon_b[h]$ is a stationary regular scalar solution, hence zero by Lemma 1; by descending induction $\Upsilon[h]=0$. The charges $M_\infty,\vec J_\infty,\vec P$ of every such solution are therefore constant in $\tau$ (for $J_X,J_Y$ use $\zeta=\Theta(Y_-\partial_Z-Z\partial_Y)$ etc.). Suppose $N\ge1$, $h_N\neq0$. $h_N=\partial_\tau^Nh/N!$ is in $\mathcal K_0$ by Theorem 1. The solution $h'=\partial_\tau^{N-1}h/(N-1)!=N\tau h_N+h_{N-1}$ has constant $M_\infty,\vec J_\infty$, so $h_N$ has $M_\infty=\vec J_\infty=0$. These four charges separate $\partial_Mg|_X,\partial_{\vec a}g|_X$, so $h_N=c^j\mathcal L_{\partial_j}g$. Then $h'-Nc^j\mathcal L_{K_j}g$ is stationary, hence in $\mathcal K_0$, and $P_i[h']=Nc^jQ_{(i)}[\mathcal L_{K_j}g]=-NMc_i$, because $P$ vanishes on $\mathcal K_0$ (by (4.8) for translations and rotations of the axis, by symmetry for $\partial_Mg|_X,\partial_ag|_X$). If $N\ge2$, $h''=\partial_\tau^{N-2}h/(N-2)!$ satisfies $\partial_\tau h''=(N-1)h'$ and has constant $P$, so $P_i[h']=0$ and $c=0$, a contradiction. $\square$

Consequences: no $m=0$ solution even under $Z\to-Z$ grows; no $|m|\ge2$ solution grows or persists; for $m=\pm1$ (even sector) there is exactly one $2\times2$ Jordan block, translation and boost.

The same classification (linearised Kerr, translations, boosts; no quadratic growth) is proved by Häfner, Hintz and Vasy [HHV25] (arXiv:2506.21183, Proposition 6.8 and Lemma 6.9) for their gauge, whose modification terms are shown to exist but are not given in closed form.

### 4.5 The final state in closed form
Because only $\nabla_a(\chi T^{ab})\ne0$ feeds the charges, the coefficients of the zero modes in the final state follow from (4.5) without solving any equation.
For $a=0$ let $Z$ be the direction of the orbital angular momentum, so that the orbit is equatorial. Call the orbit *non-resonant* if none of the frequencies $m\Omega_\varphi+k\Omega_\theta+n\Omega_r$ with $|m|\le1$ vanishes, except for $m=0$ and even $k$ (equatorial orbits: only $k=0$ occurs). For a resonant orbit the source of one of these sectors has a part that does not depend on time.

**Theorem 3.** Let $h$ be the solution of $E[h]=8\pi\mathsf G(\chi T)$ with zero initial data for a non-resonant bound geodesic. Assume

> **(S)** as $\tau\to\infty$ its $m$-mode approaches a regular solution $h_\infty$ that is a finite sum of terms (polynomial in $\tau$)$\times$(quasi-periodic), with a remainder whose charges tend to zero.

(Section 4.6 proves the conclusion of the theorem without this assumption, for every bound geodesic and every $m$, and extends it to resonant orbits.) Let $h_{\rm qp}$ be the quasi-periodic solution for the source $T$, containing only the frequencies of $T$, in which the hole's own mass and spin component along the axis are unperturbed. Then

* **m = 0**: $\ h_\infty=h_{\rm qp}+\dfrac{\delta J_H}{M}\,\partial_ag|_X-\beta^Z\mathcal L_{K_Z}g-d^Z\mathcal L_{\partial_Z}g$, with $\ \delta M_H=0$ and
$$\delta J_H=\mu\int\chi'(\tau)\,(X_-u_Y-Y_-u_X)\,d\tau-\mu L .\tag{4.9}$$
* **m = ±1**: $\ h_\infty=h_{\rm qp}-\sum_{j=X,Y}\left(\beta^j\mathcal L_{K_j}g+d^j\mathcal L_{\partial_j}g-\dfrac{\mathcal J_j}M\,\partial_{a^j}g|_X\right)$, with, for $j=X,Y,Z$ and $X_-^Z=Z$, $\epsilon_{Zi}=0$,
$$M\beta_j=P_j=\mu\int\chi'\,u_j\,d\tau,\qquad
Md_j=-\mu\int\chi'\,(T_{\rm out}u_j+X_-^ju_T)\,d\tau-aM\epsilon_{ji}\beta^i-\tfrac{11}{3}M^2\beta_j ,\tag{4.10}$$
$$(\mathcal J_X,\mathcal J_Y)=\mu\int\chi'\,\left(Y_-u_Z-Zu_Y,\ Zu_X-X_-u_Z\right)d\tau .\tag{4.10'}$$
* **|m| ≥ 2**: $\ h_\infty=h_{\rm qp}$.

For equatorial orbits $\beta_Z=d_Z=\mathcal J_X=\mathcal J_Y=0$ by reflection symmetry. In words: the hole takes up the momentum, the mass dipole and the angular momentum that the switch-on has created, minus what the particle carries.

*Proof.* After the switch-on, $\Upsilon\to0$ (Sec. 2.3), so $h_\infty$ satisfies the constraint and $h_\infty-h_{\rm qp}$ is a polynomially bounded homogeneous solution. By Theorems 1 and 2 it is a combination of the zero modes and boosts named above (non-zero real frequencies are excluded by Theorem 1).
*Mass and axial spin.* Integrate (4.5) with $\zeta_{(T)}$: $Q=-\mu\mathcal E$ because $u_T=-\mathcal E$ is constant; so $M_\infty=\mu\mathcal E$, and by Stokes with the exact Killing field $\partial_T$ the hole has $\delta M_H=M_\infty-\mu\mathcal E=0$. With $\zeta_{(\varphi)}$: $J_\infty=\mu\int\chi'(X_-u_Y-Y_-u_X)d\tau$ and $\delta J_H=J_\infty-\mu L$. The combination of $\partial_Mg,\partial_ag$ with $\delta M=0$, $\delta J=a\,\delta M+M\delta a=\delta J_H$ is $\delta J_H\,\partial_ag|_X/M$.
*Momentum and dipole.* $P$ and the dipole charges of $h_{\rm qp}$ are linear functionals, with coefficients at most linear in $\tau$, of a field without zero frequency; their constant part vanishes. (4.5) with $\zeta_{(j)}$ and (4.8) give $M\beta_j$. With $\zeta_{(Kj)}$ the flux contributes: $\hat h$ goes from $0$ to (oscillating)$-\beta^i\kappa_{(i)}$, so $\int F\,d\tau=+\frac{11}3M^2\beta_j$ by (4.7). Hence $\mu\int\chi'\zeta_{(Kj)}\!\cdot u\,d\tau+\frac{11}3M^2\beta_j=Q_{(Kj)}[h_\infty]=-\beta^i\bar Q_{[K_j,K_i]}-Md_j$, which is (4.10) with $\bar Q_{[K_j,K_i]}=aM\epsilon_{ji}$, $\epsilon_{XY}=1$; for $j=Z$ the commutators are rotations about $X$ and $Y$, whose charge vanishes for the background.
*Tilt.* (4.5) with $\zeta=\Theta(Y_-\partial_Z-Z\partial_Y)$ and $\Theta(Z\partial_X-X_-\partial_Z)$, for which $F_\zeta=0$, gives the total $J_{\infty,X}=\mathcal J_X$, $J_{\infty,Y}=\mathcal J_Y$. The field $h_{\rm qp}$ has no zero frequency, so its (conserved) transverse angular momentum is zero, and the Kerr family has $\vec J=M\vec a$. $\square$

For $a\ne0$ a change of $a^j$, $j=X,Y$, is a rotation of the axis: $\partial_{a^X}g|_X=-\frac1a\mathcal L_{Z\partial_X-X\partial_Z}g$, $\partial_{a^Y}g|_X=\frac1a\mathcal L_{Y\partial_Z-Z\partial_Y}g$. The $m=\pm1$ sector odd under $Z\to-Z$ is therefore bounded. For inclined orbits it contains a slow, large oscillation: in $h_{\rm qp}$ the hole's axis precesses with the nodal frequency $\Omega_\varphi-\Omega_\theta$, such that its transverse spin cancels that of the orbit, and (4.10') shifts the mean direction (Sec. 8.9 [not included]).

**Circular equatorial orbits.** With $u^b$ rotating rigidly the integrals are elementary. $\delta J_H=\mu\,[(X_--X)u_Y-(Y_--Y)u_X]_{r_0}$, independent of how the source is switched on; it vanishes for $a=0$. For the $m=+1$ component, $\beta^-=\beta^X-i\beta^Y$, $u_+=\frac12(u_X-iu_Y)=u_+(0)e^{-i\Omega\tau}$ and $\hat\chi(\omega)=\int\chi'e^{-i\omega\tau}d\tau$:
$$h^{(m=1)}_\infty=h_{\rm per}-\beta^-\mathcal L_{K_-}g-d^-\mathcal L_{\partial_-}g,\quad K_-=T\partial_-+\tfrac12X^+\partial_T,\quad \beta^-=\frac{2\mu}{M}u_+(0)\,\hat\chi(\Omega),\quad
d^-=-\frac{2\mu}{M}\int\chi'\left(T_{\rm out}u_++\tfrac12X_-^-u_T\right)d\tau-\left(ia+\tfrac{11}3M\right)\beta^- .\tag{4.11}$$
For $\chi=\frac12[1+{\rm erf}((\tau-\tau_0)/w)]$, $\hat\chi(\Omega)=e^{-i\Omega\tau_0-\Omega^2w^2/4}$.

### 4.6 Settling is a theorem

**The orbit as a curve on a torus.** Consider a bound geodesic of any inclination: $r$ is constant or oscillates between two simple turning points. Let $\Gamma$ be the mean of $dt/d\lambda$ over the orbit, $\lambda$ being the Mino time, and let $\Omega_\varphi,\Omega_\theta,\Omega_r$ be the frequencies with respect to $t$. $r$ and $\theta$ are periodic functions of two independent phases $y=(y_\theta,y_r)$, which advance at the constant rate $dy/d\lambda=\Gamma\,(\Omega_\theta,\Omega_r)$, and $dt/d\lambda$, $d\varphi/d\lambda$ are sums of a function of $r$ and a function of $\theta$ (separation of variables). $\tau-t$ and $\tilde\varphi-\varphi$ are functions of $r$. So $\tau=\Gamma\lambda+\delta\tau(y)$ and $\tilde\varphi=\Gamma\Omega_\varphi\lambda+\delta\varphi(y)$ with real-analytic $\delta\tau,\delta\varphi$ on $\mathbb T^2$; because of the sums, no small divisors occur. The map $y\mapsto q=y+(\Omega_\theta,\Omega_r)\,\delta\tau(y)$ has the Jacobian determinant $\Gamma^{-1}d\tau/d\lambda>0$, since the slices are spacelike. It is therefore a diffeomorphism of $\mathbb T^2$, and
$$X+iY=e^{i\Omega_\varphi\tau}F(q),\qquad Z=G(q),\qquad r=R(q),\qquad q=q_0+\Omega\,\tau,\quad\Omega=(\Omega_\theta,\Omega_r),\tag{4.12}$$
with real-analytic $F,G,R$. For every $q_0\in\mathbb T^2$ this is a geodesic with the same constants of motion. If $r$ or $\theta$ is constant, the corresponding phase is absent. A field is called *quasi-periodic with the frequencies of $T$* if its $m$-part is $e^{-im\Omega_\varphi\tau}\,\mathfrak h(q_0+\Omega\tau)$ with a smooth $\mathfrak h$ on $\mathbb T^2$; its frequencies are $m\Omega_\varphi-k\Omega_\theta-n\Omega_r$. In the sectors even (odd) under $Z\to-Z$ only even (odd) $k$ occur. (For $L=0$ the orbit passes through the axis. (4.12) and this parity rule then hold if $\Omega_\varphi$ denotes its limit for $L\to0+$.)

**Theorem 8 (settling).** Let $|a|<M$, let $\chi'$ have compact support, and let $h$ be the solution of $E[h]=8\pi\mathsf G(\chi T)$ with zero initial data for *any* bound geodesic, equatorial or inclined, resonant or not. Then for every $m$ the field approaches the $h_\infty$ of Theorem 3 (for resonant orbits: with the $h_{\rm qp}$ named below). More precisely, for large $\tau$
$$\big|\,h-h_\infty-\delta^j(\tau)\,\mathcal L_{\partial_j}g\,\big|\lesssim\tau^{-1/5}\,r^{-1/2},\qquad|\delta^j(\tau)|\lesssim\tau^{-1/5},\tag{4.13a}$$
also after applying $\tau\partial_\tau$, $r\partial_r$ and rotations any number of times. The decaying translation $\delta^j$ occurs only in the two *sectors with translations*, $m=\pm1$ even and $m=0$ odd under $Z\to-Z$; in all other sectors the first bound holds with $\tau^{-6/5}$ in place of $\tau^{-1/5}$, and $r\,(h-h_\infty)=O(\tau^{-1/5})$ uniformly in $r$. $h-h_\infty$ is smooth everywhere, also at the particle. $h_{\rm qp}$ is smooth for $r\ge r_+$ away from the particle and $O(r^{-1+\eta})$ with derivatives for every $\eta>0$. So the conclusion of Theorem 3 holds without the assumption (S).

*Resonant orbits.* If one of the frequencies of a sector with $m=\pm1$, or with $m=0$, odd, vanishes, a quasi-periodic solution is unique only up to the zero modes of the sector. The theorem then holds, with the same closed form for $h_\infty-h_{\rm qp}$, for one of these solutions $h_{\rm qp}$, which depends on the orbit but not on $\chi$.

*In particular, for a circular equatorial orbit and the momentum-free switch-on (5.1), every $m$-mode of the evolution converges, for every $|a|<M$, to the stationary ($m=0$) or periodic ($m\ne0$) field; the only trace of the switch-on is the known $\delta J_H$.* The rates are what the argument gives; the observed approach is much faster.

**Results used.** $\eta>0$ denotes an arbitrarily small number, and "with derivatives" means along $\tau\partial_\tau$, $r\partial_r$ and rotations.

* **(B1)** Häfner, Hintz and Vasy [HHV25], arXiv:2506.21183, Theorem 8.1 (the proof is given there by reference to their earlier paper [HHV21] and its erratum). There are stationary zeroth-order modifications, smooth and of compact support in $r$, such that, with $C_0[h]=\Upsilon^{\rm L}[h]+(\dots)h$, $\mathcal S_0C=\nabla_{(a}C_{b)}+(\dots)C$ and $E_0=\delta R-\mathcal S_0\circ C_0$ (this is $\frac12L_b$ in their notation), the following holds for $-\frac32<\ell_b<-\frac12$, $0<\varepsilon<1$, $-\frac12<\ell_b+\varepsilon<\frac12$. The forward solution of $E_0[u]=F$, $F$ smooth and supported in $0<\tau<4$, is $u=(\tau u_1+u_2)+\varrho(\tau)+\tilde u$. Here $\tau u_1+u_2$ is a polynomial solution, $u_1$ and $\varrho(\tau)$ lie in the three-dimensional space $\mathcal T_0$ of asymptotic translations (stationary fields $\mathcal L_{\mathsf t}g=O(r^{-2+\eta})$ with a vector field $\mathsf t^b=O(1)$ and $C_0=0$), $u_2=O(r^{-1+\eta})$ is stationary, and with derivatives
$$|\varrho|\lesssim N\,\langle\tau\rangle^{-1+\varepsilon},\qquad |\tilde u|\lesssim N\,\langle\tau\rangle^{-2+\varepsilon}r^{-\frac12-\ell_b-\varepsilon},\qquad |u_1|,|u_2|\lesssim N,\tag{4.13}$$
where $N$ is the norm of $r^{\ell_b+2}F$ and of sufficiently many derivatives in $L^2(r^2dr\,d\Omega\,d\tau)$. $F$ need *not* satisfy the constraints. (The bound for $\tilde u$ is the pointwise one at the end of that theorem; in the norm printed before it the weight $\ell_b+\varepsilon+1$ should read $\ell_b+\varepsilon-1$.)
* **(B2)** Hintz, arXiv:2606.28008, Remark 13.22 (the linear statement contained in the proof of Theorem 13.21). Let $\varrho_{\mathscr I}=\frac{\tau}{\tau+r}$, $\varrho_+=\frac{\tau+r}{\tau r}$, $\varrho_{\mathcal K}=\frac r{\tau+r}$ and $1<\beta_{\mathcal K}<\beta_+<\beta_{\mathscr I}<\frac32$, the range of the theorem itself (the remark extends it to $\beta_{\mathscr I}<2$, which is not needed here). If $F=0$ for $\tau<1$ and $F=O(\varrho_{\mathscr I}^{b_{\mathscr I}}\varrho_+^{b_+}\varrho_{\mathcal K}^{b_{\mathcal K}})$ with derivatives, $b_{\mathscr I}>\beta_{\mathscr I}+1$, $b_+>\beta_++2$, $b_{\mathcal K}>\beta_{\mathcal K}$, then the forward solution of the scalar equation $\Box\psi=F$ is $O(\varrho_{\mathscr I}\varrho_+^{\beta_+}\varrho_{\mathcal K}^{\beta_{\mathcal K}})$ with derivatives.
* **(B3)** Hintz, arXiv:2004.01664, Theorem 4.5 (Price's law). If $F$ is smooth with compact support, the forward solution of $\Box\psi=F$ is $O\big(\tau^{-2}(\tau+r)^{-1}\big)$ with derivatives. If in addition $\int_{r>r_+}F\sqrt{-g}\,d^4x=0$, the coefficient $c(F)$ of the leading term given there vanishes, and $\psi=O\big(\tau^{-3+\eta}(\tau+r)^{-1}\big)$ for every $\eta>0$ (estimate (4.8) there).
* **(B4)** [AHW] Theorem 4.7(2). For a stationary source $s=O(r^{-3+\eta})$ there is a unique stationary regular $z=O(r^{-1+\eta})$ with $\Box z=s$. The behaviour at infinity follows because on stationary functions $\Box$ is the flat Laplacian plus terms $O(r^{-3})$: $z=\frac{\rm const}r+O(r^{-2+\eta})$ if $s=O(r^{-4+\eta})$, and a leading part $S(\theta,\tilde\varphi)\,r^{-k}$ of the source, $k=3,4$, produces a term $N(\theta,\tilde\varphi)\,r^{2-k}$, with an additional factor $\ln r$ only for the component of $S$ with $\ell=k-3$.

* **(B5)** Hintz, arXiv:2606.28008, Proposition 14.8 for $u=0$; the operator treated there is then the one-form wave operator on Kerr. (Used only in Secs. 5.1 and 6 [Sec. 5.1 not included].) Let $0<\varepsilon_{\mathcal K}<\varepsilon_+<\varepsilon_{\mathscr I}<\frac12$. If the one-form $f$ vanishes for $\tau<1$ and $f=O(\varrho_{\mathscr I}^{b_{\mathscr I}}\varrho_+^{b_+}\varrho_{\mathcal K}^{b_{\mathcal K}})$ with derivatives, $b_{\mathscr I}>2+\varepsilon_{\mathscr I}$, $b_+>3+\varepsilon_+$, $b_{\mathcal K}>1+\varepsilon_{\mathcal K}$, then for $\tau\ge2$ the forward solution of $\Box\zeta_a=f_a$ is
$$\zeta=\big(\nu+a(\tau)\big)\,\omega+\chi_{\mathscr I}\,\tfrac1r\,\zeta_{\mathscr I}(\tau,\theta,\tilde\varphi)+\tilde\zeta,\qquad |a|\lesssim\tau^{-\varepsilon_{\mathcal K}},\quad|\zeta_{\mathscr I}|\lesssim\tau^{-\varepsilon_+},\quad|\tilde\zeta|\lesssim\varrho_{\mathscr I}^{1+\varepsilon_{\mathscr I}}\varrho_+^{1+\varepsilon_+}\varrho_{\mathcal K}^{1+\varepsilon_{\mathcal K}},\tag{4.13'}$$
with derivatives. Here $\nu$ is a constant, $\omega$ is the stationary Coulomb one-form (6.2), and $\chi_{\mathscr I}$ is a cut-off to large $r/\tau$. Since $\omega$ is axisymmetric, the first term is absent if $f$ contains only $m\ne0$. At fixed $r$ this gives $\zeta=(\nu+a)\,\omega+O(\tau^{-1-\varepsilon_{\mathcal K}})$.

All five hold in the full range $|a|<M$. They are stated on domains that extend a little into the hole; sources given on $r\ge r_+$ are continued smoothly and cut off there, which does not change the solution on $r\ge r_+$. The time functions used there differ from $\tau$ by functions of $r$ that are smooth in $1/r$ up to $r=\infty$, and their frames differ from $dX^a$ by matrices with the same property, so the bounds are the same. If the source is singular on a bounded piece of the world line, with a wave front set that annihilates the timelike $u^a$, then $\Box$ is elliptic there and a compactly supported parametrix removes the singular part. So (B3) and (B5) then hold for large $\tau$.

**Step 1: transfer between two gauge-fixed systems.** Write $\mathcal S C=\partial_{(a}C_{b)}$, so that $E=\delta R-\mathcal S\circ\Upsilon$. The maps $\mathcal A=\mathcal S-\mathcal S_0$ and $\mathcal B=C_0-\Upsilon$ are algebraic, stationary, smooth and $O(r^{-2})$.

**Lemma 3.** Let $u$ be the forward solution of $E[u]=f$ and $C=\Upsilon[u]$. Let $u_0$ be the forward solution of $E_0[u_0]=f+\mathcal AC$, and $\zeta^b$ those of the four scalar equations $\Box\zeta^b=\mathcal B[u_0]^b$. Then $u=u_0+\mathcal L_\zeta g$.

*Proof.* By the Bianchi identity $\nabla^a\mathsf G(\mathcal SC)_{ab}=-\nabla^a\mathsf Gf_{ab}$ and
$\nabla^a\mathsf G(\mathcal S_0C_0[u_0])_{ab}=-\nabla^a\mathsf G(f+\mathcal AC)_{ab}=\nabla^a\mathsf G(\mathcal S_0C)_{ab}$. So $C_0[u_0]-C$ solves a homogeneous linear hyperbolic system (principal part $\frac12\Box$) with zero data, and $C_0[u_0]=C$. Hence $\delta R[u_0]=f+\mathcal AC+\mathcal S_0C=f+\mathcal SC$. By Proposition 1, $\Upsilon[u_0+\mathcal L_\zeta g]=C-\mathcal B[u_0]+\Box\zeta=C$, and therefore $E[u_0+\mathcal L_\zeta g]=f$. $\square$

**Step 2: localised sources.**

**Proposition 5.** Let $f$ be smooth, zero outside $0<\tau<\tau_1$, and $f=O(r^{-3+\eta})$ with derivatives; let $u$ be the forward solution of $E[u]=f$ and assume $\Upsilon[u]=O(\tau^{-2+\eta}(\tau+r)^{-1})$ with derivatives for $\tau>\tau_1$ and every $\eta>0$. (If $f$ has compact support this is automatic, by $\Box\Upsilon_b=-2\nabla^a\mathsf Gf_{ab}$ and (B3).) Then for large $\tau$
$$u=z+\alpha^j(\tau)\,\mathcal L_{\partial_j}g+\mathsf w,\qquad z\in\mathcal K_0\oplus{\rm span}\{\mathcal L_{K_j}g\},\qquad |\alpha^j|\lesssim\tau^{-1/5},\quad |\mathsf w|\lesssim\tau^{-6/5}r^{-1/2}\ \text{(with derivatives)},$$
$$|\partial_\tau(r\mathsf w)|\lesssim\tau^{-6/5},\quad |r\mathsf w|\lesssim\tau^{-1/5}\quad\text{uniformly in }r,\ \text{with derivatives}.\tag{4.14}$$
Moreover, for every $\epsilon>0$ there is a $\delta>0$ such that the same $\mathsf w$ satisfies, with derivatives,
$$|\mathsf w|\lesssim\tau^{-1-\delta}\,r^{-1+\epsilon}.\tag{4.14'}$$

*Proof.* Use (B1) with $\ell_b=-\frac34$, $\varepsilon=\frac34$. $\eta$ stands for a small positive number that may change from line to line.

(i) *The tensor $u_0$.* Decompose $f+\mathcal AC=\sum_kF_k$ with $F_k$ supported in $|\tau-k|<1$. For $k>\tau_1+1$, $F_k=O(r^{-2}\,k^{-2+\eta}(k+r)^{-1})$ and $N(F_k)^2\lesssim k^{-4+2\eta}\int r^{2\ell_b+2}(k+r)^{-2}dr\lesssim k^{2\ell_b-3+2\eta}$, so $N(F_k)\lesssim k^{-9/4+\eta}$. (For the finitely many smaller $k$, $C=O(r^{-1})$ and $f=O(r^{-3+\eta})$ make $N(F_k)$ finite.) Apply (B1) to each $F_k$, shifted in time, and add. The polynomial parts converge to $\tau h_1+h_2$, because $\sum k\,N(F_k)<\infty$, with $h_1\in\mathcal T_0$; the missing part $k>\tau$ is $O(\sum_{k>\tau}k\,k^{-9/4+\eta})=O(\tau^{-1/4+\eta})$ in $\mathcal T_0$ plus $O(\tau^{-5/4+\eta})\,O(r^{-1+\eta})$. The $\varrho$-parts add up to $\sum k^{-9/4+\eta}\langle\tau-k\rangle^{-1/4}=O(\tau^{-1/4})$ in $\mathcal T_0$, the $\tilde u$-parts to $\sum k^{-9/4+\eta}\langle\tau-k\rangle^{-5/4}r^{-1/2}=O(\tau^{-5/4}r^{-1/2})$. So
$$u_0=\tau h_1+h_2+\alpha^j(\tau)h_{(j)}+\tilde u_0,\qquad \alpha^j=O(\tau^{-1/4+\eta}),\quad\tilde u_0=O(\tau^{-5/4+\eta}r^{-1/2}),$$
with $h_{(j)}$ a basis of $\mathcal T_0$. For the derivatives along $\tau\partial_\tau$ at a time $\tau_*$, divide $f+\mathcal AC$ near $\tau=\tau_*/2$ with a cut-off that varies on the scale $\tau_*$. For the early part use (4.13). For the late part $\partial_\tau$ may act on the source, because the equation is stationary, and there it gains a factor $\tau_*^{-1}$. The splitting between $\alpha^j$ and $\tilde u_0$ is fixed by a projection with compactly supported test functions, so both inherit the bounds.

(ii) *The polynomial part.* Let $p=\tau h_1+h_2$ and $h_1=c^jh_{(j)}$. By the proof of Lemma 3, $C_0[u_0]=C$ and $\delta R[u_0]=f+\mathcal SC$, which tend to zero at fixed $r$; so do $C_0$ and $\delta R$ of $\alpha^jh_{(j)}+\tilde u_0$. Hence $C_0[p]$ and $\delta R[p]$, which are polynomials in $\tau$, vanish. By (B4) there are stationary
$$z_{(j)}:\ \ \Box z_{(j)}=\mathcal B[h_{(j)}]=O(r^{-4+\eta}),\qquad\qquad z_{(0)}=O(r^{-1+\eta}):\ \ \Box z_{(0)}=\mathcal B[h_2]-c^j[\Box,\tau]z_{(j)} .$$
(The last source is $O(r^{-3+\eta})$, because $[\Box,\tau]=-2(\partial_r+\frac1r)+O(r^{-2})(r\partial_r,\partial_\theta,\partial_{\tilde\varphi},1)$ and $\partial_r+\frac1r$ annihilates $1/r$.) Let $\zeta_p=\tau c^jz_{(j)}+z_{(0)}$ and $z=p+\mathcal L_{\zeta_p}g$. Then $\Box\zeta_p=\mathcal B[p]$, so $\Upsilon[z]=\Upsilon[p]+\mathcal B[p]=C_0[p]=0$ and $E[z]=\delta R[p]=0$, and Theorem 2 gives $z\in\mathcal K_0\oplus{\rm span}\{\mathcal L_{K_j}g\}$. In the same way $h_{(j)}+\mathcal L_{z_{(j)}}g=\mathcal L_{\mathsf t}g$ with stationary $\mathsf t^b=O(1)$ and $\Box\mathsf t^b=0$; so $\mathsf t^b$ is constant (Lemma 1) and this field is a combination of the $\mathcal L_{\partial_i}g$.

*Behaviour at infinity.* $z_{(j)}=\nu_j/r+N_j(\theta,\tilde\varphi)/r^2+O(r^{-3+\eta})$ with constant $\nu_j$ and without a logarithm: the leading part of $h_{(j)}=(\text{combination of }\mathcal L_{\partial_i}g)-\mathcal L_{z_{(j)}}g$ is linear in $\partial_k(1/r)$, that of $\mathcal B$ is linear in the Christoffel symbols and so also in $\partial_k(1/r)$, and the product is even under $n\to-n$ and has no component $\ell=1$. The fields in $\mathcal K_0\oplus{\rm span}\{\mathcal L_{K_j}g\}$ are explicit, and $h_2=z|_{\tau^0}-\mathcal L_{\zeta_p}g|_{\tau^0}=A(\theta,\tilde\varphi)/r+O(r^{-2+\eta})$. So the source of $z_{(0)}$ is $S(\theta,\tilde\varphi)/r^3+O(r^{-4+\eta})$, and
$$z_{(0)}=\frac{s\ln r+A_0(\theta,\tilde\varphi)}r+O(r^{-2+\eta}),\qquad s^b\ \text{constant}.$$
In general $s\ne0$. The logarithm is compensated by a wave: let $\psi_0=\frac1r\ln\!\big(1+\frac{2r}\tau\big)$, a solution of the flat wave equation in $(\tau,r)$. On Kerr it satisfies, with derivatives,
$$\Box\psi_0=\left\{\begin{aligned}&O(\tau^{-2}r^{-2})&&(r\le\tau)\\&O\big(r^{-4}\ln\tfrac{2r}\tau+\tau^{-2}r^{-3}\big)&&(r\ge\tau)\end{aligned}\right\}=O(\tau^{-5/4}r^{-5/2}),$$
$$\mathcal L_{s\psi_0}g=\tfrac2\tau\,\mathcal L_sg+O\big(\tau^{-1}(\tau+r)^{-1}\big),\qquad \ln r-\ln\!\big(1+\tfrac{2r}\tau\big)=\ln\tau-\ln\!\big(2+\tfrac\tau r\big).$$

(iii) *The remainder and the sum.* With a smooth step $\tilde\chi(\tau)$ let $\zeta'=\zeta-\tilde\chi\left(\zeta_p-s\,\psi_0+\alpha^jz_{(j)}\right)$. At late times
$$\Box\zeta'=\mathcal B[\tilde u_0]+s\,\Box\psi_0-[\Box,\alpha^j]\,z_{(j)}=O(\tau^{-5/4+\eta}r^{-5/2}) .$$
At bounded $\tau$ the source is $O(r^{-5/2})$ too: $u_0=O(r^{-1/2})$, and $[\Box,\tilde\chi]$ acts through $\partial_r+\frac1r$ on $\tau c^jz_{(j)}+(z_{(0)}-s\psi_0)+\alpha^jz_{(j)}$, in which $r(z_{(0)}-s\psi_0)$ has a limit as $r\to\infty$, by the last identity. Now
$\tau^{-5/4+\eta}r^{-5/2}=\varrho_{\mathscr I}^{5/2}\,\varrho_+^{15/4-\eta}\,\varrho_{\mathcal K}^{5/4-\eta}$ exactly, so (B2) applies with $(\beta_{\mathcal K},\beta_+,\beta_{\mathscr I})=(\frac65,\frac{13}{10},\frac75)$. Derivatives along $dX^a$ gain a factor $\varrho_+$, so $\mathcal L_{\zeta'}g=O(\varrho_{\mathscr I}\varrho_+^{23/10}\varrho_{\mathcal K}^{6/5})=O(\tau^{-6/5}r^{-1})$.
By Lemma 3, for large $\tau$,
$$u=u_0+\mathcal L_\zeta g=z+\alpha^j\big(h_{(j)}+\mathcal L_{z_{(j)}}g\big)-\mathcal L_{s\psi_0}g+\tilde u_0+\mathcal L_{\zeta'}g+O(\partial_\tau\alpha^j)\,O(r^{-1}).$$
The part $-\frac2\tau s^i\mathcal L_{\partial_i}g$ of the third term is added to the coefficients of $\mathcal L_{\partial_j}g$, which are renamed $\alpha^j$ and still are $O(\tau^{-1/4+\eta})$ with derivatives; the rest of it, $O(\tau^{-1}(\tau+r)^{-1})$, and the last three terms form $\mathsf w$.

(iv) *Null infinity.* For chart components $E[h]=0$ has the form $\partial_r\partial_\tau(r\,h)=O(r^{-1})\cdot(\text{at most two derivatives of }h\text{ along }\partial_\tau,r\partial_r,\text{rotations})$, because $\Gamma=O(r^{-2})$. $\mathsf w$ satisfies it with an additional source $O(\tau^{-6/5}r^{-2})$ that comes from $\alpha^j\mathcal L_{\partial_j}g$. Integrating outwards from a fixed $r=R$ gives $|\partial_\tau(r\mathsf w)|\lesssim\tau^{-6/5}+\int_R^\infty r^{-1}\,\tau^{-6/5}r^{-1/2}dr\lesssim\tau^{-6/5}$, uniformly in $r$. So $r\mathsf w$ converges uniformly in $r$ as $\tau\to\infty$; the limit is zero at every finite $r$, hence everywhere, and $|r\mathsf w|\le\int_\tau^\infty|\partial_\tau(r\mathsf w)|\lesssim\tau^{-1/5}$. The same argument applies to derivatives of $\mathsf w$ along $\tau\partial_\tau$ and rotations, and for $r\partial_r\partial_\tau(r\mathsf w)$ the equation itself gives the bound.

(v) *A second bound for the same $\mathsf w$.* Repeat (i)-(iii) with $\ell_b=-\frac12-\delta_1$, $\varepsilon=1-\delta_1$ in (B1), with a small $\delta_1>0$. Then $N(F_k)\lesssim k^{-2-\delta_1+\eta}$, $\alpha^j=O(\tau^{-\delta_1+\eta})$ and $\tilde u_0=O(\tau^{-1-\delta_1+\eta}r^{-1+2\delta_1})$. The source of $\zeta'$ is $O(\tau^{-1-\delta_1+\eta}r^{-3+2\delta_1})$ (for $s\,\Box\psi_0$ use the two separate bounds in (ii)), and (B2) with $\beta_{\mathcal K},\beta_+,\beta_{\mathscr I}=1+\frac14\delta_1,1+\frac12\delta_1,1+\frac34\delta_1$ gives $\mathcal L_{\zeta'}g=O(\tau^{-1-\delta_1/4}r^{-1})$. The result is a decomposition $u=z+\tilde\alpha^j\mathcal L_{\partial_j}g+\tilde{\mathsf w}$ with $\tilde{\mathsf w}=O(\tau^{-1-\delta_1/4}r^{-1+2\delta_1})$ and the same $z$, the part that does not decay. At fixed $r$, $(\alpha^j-\tilde\alpha^j)\,\mathcal L_{\partial_j}g=\tilde{\mathsf w}-\mathsf w$, and the $\mathcal L_{\partial_j}g$ are linearly independent; so $\alpha^j-\tilde\alpha^j=O(\tau^{-1-\delta_1/4})$, and $\mathsf w$ satisfies (4.14'). $\square$

$E$ commutes with the rotations about the axis and with $Z\to-Z$. So if $f$ belongs to a sector (fixed $m$ and parity), (4.14) can be projected onto it; it does not matter that the operator $E_0$ of (B1) may mix the sectors. Every step is linear in $f$, and the constants are bounded by norms of $f$. So if $f$ depends smoothly on a parameter in a compact set, then so do $z$, $\alpha^j$ and $\mathsf w$, and all bounds hold uniformly, also for the derivatives with respect to the parameter.

The bound for $\alpha^j$ is not integrable in time. The next lemma says that this slow part belongs to the momentum that the source deposits. Call
$$P_j[f]=-\frac1{16\pi}\int k_j^{ab}\,(\mathsf Gf)_{ab}\,\sqrt{-g}\,d^4x,\qquad k_j=\mathcal L_{\Theta\partial_j}g,$$
the momentum of $f$; by Proposition 3 it is the final value of $Q_{(j)}[u]$, so $P_j[f]=M\beta_j$ if $z$ contains the boost $-\beta^j\mathcal L_{K_j}g$. Let $P_T[f]$ be the same expression with $k_T=\mathcal L_{\Theta\partial_T}g$; it is the final value of $Q_{(T)}[u]$, i.e. minus the mass of $z$.

**Lemma 9 (sources without momentum, or without mass).** Let $f$ be smooth with compact support and belong to one sector.
(a) *Sectors with translations.* Let $P_X[f]=P_Y[f]=0$ if $m=\pm1$, and $P_Z[f]=0$ if $m=0$. Then in (4.14) $|\alpha^j|\lesssim\tau^{-6/5}$.
(b) *All other sectors.* If $m=0$, let $P_T[f]=0$. Then in (4.14) $|\mathsf w|\lesssim\tau^{-11/5}r^{-1/2}$, and $|r\mathsf w|\lesssim\tau^{-6/5}$ uniformly in $r$.
Both hold with derivatives, and the constants are bounded by norms of $f$, for all $f$ with support in a fixed compact set.

*Proof of (a).* Write $u[f]$ for the forward solution of $E[u]=f$. In these sectors $\mathcal K_0$ contains only translations, and there is no boost, so $z=-d^j\mathcal L_{\partial_j}g$. Let $E=\mathsf E_0+\mathsf E_1\partial_\tau+\mathsf E_2\partial_\tau^2$ with stationary $\mathsf E_i$ ($\mathsf E_0$ is not the operator $E_0$ of (B1)).

*A stationary solution.* Let $F=\int f\,d\tau$. There is a stationary $h_{\rm s}=O(r^{-1+\eta})$, smooth for $r\ge r_+$, with $\mathsf E_0h_{\rm s}=F$. To see this let $\hat u(\sigma)=\int e^{i\sigma\tau}u[f]\,d\tau$, ${\rm Im}\,\sigma>0$. Then $(\mathsf E_0-i\sigma \mathsf E_1-\sigma^2\mathsf E_2)\,\hat u(\sigma)=\hat f(\sigma)$. Let $\sigma\to0$ along the imaginary axis. $\mathsf w$ is integrable in $\tau$. The part with $\alpha^j$ gives $\hat\alpha^j(\sigma)\,\mathcal L_{\partial_j}g$ with $\hat\alpha^j=O(|\sigma|^{-4/5})$; it drops out, because $\mathsf E_0\mathcal L_{\partial_j}g=0$ and $\sigma\hat\alpha^j\to0$. $z$ gives $\frac i\sigma z$ up to a multiple of $z$ that stays bounded, and $-i\sigma \mathsf E_1\frac i\sigma z=\mathsf E_1z$. Hence $\mathsf E_0u_{\rm reg}+\mathsf E_1z=F$, where $u_{\rm reg}$ is the integral over $\tau$ of $u[f]$ without the terms $z+\alpha^j\mathcal L_{\partial_j}g$ at late times; by (4.14') it is $O(r^{-1+\eta})$. Finally $\mathcal L_{K_j}g=\tau\,\mathcal L_{\partial_j}g+b_j$ with a stationary $b_j=O(1/r)$, and $E[\mathcal L_{K_j}g]=0$ gives $\mathsf E_1\mathcal L_{\partial_j}g=-\mathsf E_0b_j$. So $h_{\rm s}=u_{\rm reg}+d^jb_j$.

*Its behaviour at infinity.* $F$ has bounded support, so for large $r$ the equation $\mathsf E_0h_{\rm s}=0$ reads $\Delta_{\rm flat}h_{\rm s}=O(r^{-3})\,(r\partial_r,\text{rotations})^{\le2}h_{\rm s}=O(r^{-4+\eta})$. Hence $h_{\rm s}=A_{ab}/r+O(r^{-2+\eta})$ with constants $A_{ab}$. Since $\mathsf E_1=\partial_r+\frac1r+O(r^{-2})(r\partial_r,\text{rotations},1)$ and $\mathsf E_2=O(r^{-2})$, we get $\mathsf E_1h_{\rm s}=O(r^{-3+\eta})$ and $\mathsf E_2h_{\rm s}=O(r^{-3})$.

*One time derivative is gained.* Let $\psi\in C_c^\infty((0,1))$, $\int\psi=1$, $\vartheta(\tau)=\int_{-\infty}^\tau\psi$. Then $f=\partial_\tau G+\psi F$ with $G=\int_{-\infty}^\tau(f-\psi F)\,d\tau'\in C_c^\infty$. So
$$u[f]=\partial_\tau\big(u[G]+u[\vartheta F]\big),\qquad u[\vartheta F]=\vartheta h_{\rm s}+v,\qquad E[v]=-(\psi \mathsf E_1+\psi'\mathsf E_2)\,h_{\rm s}=O(r^{-3+\eta})\ \text{ for }0<\tau<1,\ \text{zero otherwise}.$$
Suppose that $\Upsilon[v]=O(\tau^{-2+\eta}(\tau+r)^{-1})$. Then Proposition 5 applies to $G$ and to the source of $v$, and for $\tau>1$ $u[f]$ is the $\tau$-derivative of two fields of the form (4.14). So $u[f]=\text{const}^j\,\mathcal L_{\partial_j}g+\hat\alpha^j\,\mathcal L_{\partial_j}g+\hat{\mathsf w}$ with $\hat\alpha^j=O(\tau^{-6/5})$ and $\hat{\mathsf w}=O(\tau^{-11/5}r^{-1/2})$. Compare with (4.14) at a fixed $r$: the parts that do not decay agree, and $(\alpha^j-\hat\alpha^j)\,\mathcal L_{\partial_j}g=\hat{\mathsf w}-\mathsf w=O(\tau^{-6/5})$.

*The violation of the gauge condition.* Let $Y=\Upsilon[u[\psi F]]$. It satisfies $\Box Y_b=S_b:=-2\nabla^a(\psi\,\mathsf GF)_{ab}\in C_c^\infty$. An integration by parts gives $\int_{r>r_+}S_j\sqrt{-g}\,d^4x=\int k_j^{ab}(\mathsf GF)_{ab}\sqrt{-g}\,d^3x=-16\pi P_j[f]=0$. For the other components of $S$ in this sector the integral vanishes because of their azimuthal number or parity. So (B3) gives $Y=O(\tau^{-3+\eta}(\tau+r)^{-1})$. Since $\vartheta=\int_0^\infty\psi(\cdot-N)\,dN$, $\Upsilon[u[\vartheta F]](\tau)=\int_0^\infty Y(\tau-N)\,dN=Y_\infty-\int_\tau^\infty Y\,ds$ with a stationary $Y_\infty=O(1/r)$. $\Box Y_\infty=-2\nabla^a\mathsf GF_{ab}=\Box\Upsilon[h_{\rm s}]$, both tend to zero at infinity, and so $Y_\infty=\Upsilon[h_{\rm s}]$ by Lemma 1. Hence $\Upsilon[v]=-\int_\tau^\infty Y\,ds=O(\tau^{-2+\eta}(\tau+r)^{-1})$ for $\tau>1$.

*Uniform constants.* Fix the splitting between $\alpha^j$ and $\mathsf w$ by the projection of (i) in the proof of Proposition 5. The $f$ with support in a fixed compact set and without momentum form a Fréchet space, and $f\mapsto\alpha^j$ is a linear map from it into the Banach space with the norm $\sup_\tau\tau^{6/5}|(\tau\partial_\tau)^{\le k}\alpha^j|$. Its graph is closed, because at every fixed $\tau$ $\alpha^j(\tau)$ depends continuously on $f$. So the map is bounded: the constant is at most a multiple of a norm of $f$ with finitely many derivatives.

*Proof of (b).* Now there are no $\alpha^j$, and $z$ is stationary: it vanishes for $|m|\ge2$, it is a tilt for $m=\pm1$, and for $m=0$ a multiple of $\partial_ag|_X$, because its mass is $-P_T[f]=0$. For large $r$, $z=B_{ab}/r^2+O(r^{-3})$, where only the components $B_{Ti}$ do not vanish and these are linear in $n^i=X^i/|X|$: when the spin vector changes at fixed $X^a$, $g_{Ti}$ changes by the field of an angular momentum and by a multiple of $n_i/r^2$ (in the chart (1.3), $T=t-2Mr_+/r+\dots$), and all other changes are $O(r^{-3})$. The argument for the stationary solution in (a) gives $\mathsf E_0u_{\rm reg}+\mathsf E_1z=F$ with a stationary $u_{\rm reg}=O(r^{-1+\eta})$ that is smooth for $r\ge r_+$. So $p=\tau z+u_{\rm reg}$ satisfies $E[p]=F$. For large $r$ this reads $\frac12\Delta_{\rm flat}u_{\rm reg}=\mathsf E_1z+O(r^{-4+\eta})=-B/r^3+O(r^{-4+\eta})$. $B$ contains only $\ell=1$, so there is no logarithm, and $u_{\rm reg}=(A_{ab}+B_{ab})/r+O(r^{-2+\eta})$ with constants $A_{ab}$. Hence $\mathsf E_1p$, $\mathsf E_2p$ and $\mathsf E_2z$ are $O(r^{-3+\eta})$ at bounded $\tau$.
Write $f=\partial_\tau G+\psi F$ as in (a), and $u[\vartheta F]=\vartheta p+v$. Then $E[v]=-[E,\vartheta]\,p$ is $O(r^{-3+\eta})$ for $0<\tau<1$ and zero otherwise. With $Y$ and $S_b$ as in (a), $\int S_b\sqrt{-g}\,d^4x$ vanishes for every $b$: for $m=0$, $b=T$ it is proportional to $P_T[f]=0$; in all other cases it vanishes because of the azimuthal number of $S_b$ or, for $m=\pm1$, $b=X,Y$ and $m=0$, $b=Z$, because of its parity. So $Y=O(\tau^{-3+\eta}(\tau+r)^{-1})$. $\Upsilon[p]$ is stationary, because $\Upsilon[z]=0$, and tends to zero at infinity. So, as in (a), $\Upsilon[v]=-\int_\tau^\infty Y\,ds=O(\tau^{-2+\eta}(\tau+r)^{-1})$ for $\tau>1$, and Proposition 5 applies to $G$ and to the source of $v$. Since these sectors contain neither boosts nor translations, $u[G]$ and $v$ are, for $\tau>1$, stationary fields plus remainders $\mathsf w_G,\mathsf w_v$ that obey (4.14). Hence $u[f]=\partial_\tau\left(u[G]+p+v\right)=z+\partial_\tau(\mathsf w_G+\mathsf w_v)$, and $\mathsf w=\partial_\tau(\mathsf w_G+\mathsf w_v)$, which gives both bounds by (4.14). The constants are uniform by the closed graph theorem, as in (a). $\square$

(Sec. S6 of the supplement [not included] shows the three cases: after half a revolution of a circular orbit $\alpha^j$ decays like $\frac{44}3M^2\beta^j/\tau$, which is not integrable, after a full one, which deposits no momentum, like $1/\tau^2$; and the $m=0$ field of a pulse decays like $1/\tau^3$.)

**Step 3: pulses.** Fix $m$. Let $\chi=0$ for $\tau<\tau_0$ and $\chi=1$ for $\tau>\tau_1$, let $\psi\in C_c^\infty((0,1))$ with $\int\psi=1$, and let $u_N$ be the $m$-part of the solution for the source $\chi(\tau)\,\psi(\tau-N)\,T$. Since $\int\psi(\tau-N)\,dN=1$, $h=\int u_N\,dN$. By (4.12) the isometry $(\tau,\tilde\varphi)\mapsto(\tau+N,\tilde\varphi+\Omega_\varphi N)$, which acts on the harmonic chart by a time translation and a rotation and commutes with $E$, carries the orbit with the phase $q_0+\Omega N$ into the one with the phase $q_0$. So for $N\ge\tau_1$
$$u_N(\tau)=e^{-im\Omega_\varphi N}\;\mathcal U(\tau-N;\,q_0+\Omega N),\tag{4.15}$$
where $\mathcal U(s;q)$ is the $m$-part of the forward solution for the source $\psi(s)\,T_q$ and $T_q$ the stress tensor of the particle on the orbit with the phase $q$. This source lives on a compact piece of a world line. Its wave front set consists of covectors that annihilate the timelike $u^a$; $E$ is elliptic there. A parametrix with compact support, which depends smoothly on $q$, removes the singular part and leaves a source in $C_c^\infty$, with a support that is slightly larger than $0\le s\le1$. So for large $s$ $\mathcal U$ is smooth, and Proposition 5 gives for $s\ge s_0$, with an $s_0$ behind this support,
$$\mathcal U(s;q)=z(s;q)+\alpha^j(s;q)\,\mathcal L_{\partial_j}g+\mathsf w(s;q),\tag{4.16}$$
with the bounds (4.14), (4.14') uniformly in $q\in\mathbb T^2$, also for all $q$-derivatives. At bounded $s$, $\mathcal U=O(1/r)$ with derivatives, because the equation for $r\,h$ is regular at $\mathscr I^+$. The finitely extended family of pulses with $N<\tau_1$ satisfies the same bounds.

**Step 4: the zero modes of a pulse.** They follow from the balance law, as in the proof of Theorem 3. For this the charges of $w=\alpha^j\mathcal L_{\partial_j}g+\mathsf w$ have to tend to zero. For $\zeta\in\{\zeta_{(T)},\zeta_{(j)},\zeta_{(\varphi)}\}$ and for the rotations about $X$ and $Y$ one has $k_\zeta=O(r^{-2})$ outside the horizon layer, so $|Q_\zeta[\mathsf w]|\lesssim\int r^{-1}|\mathsf D_0^{\le1}\mathsf w|\,dr\to0$ ($\mathsf D_0=\partial_\tau,r\partial_r$, rotations), and $Q_\zeta[\alpha^j\mathcal L_{\partial_j}g]=O(|\partial_\tau\alpha^j|)$ by (4.8). In particular $Q_{(j)}[w]$, which is conserved, vanishes. For the boosts, $T_{\rm out}=\tau+r+O(\ln r)$ gives $Q_{(Kj)}=\tau\,Q_{(j)}+\tilde Q_j$, where $\tilde Q_j$ has the kernel $\kappa_{(j)}/r+O(r^{-2}\ln r)$. Its leading part acts on $\mathsf w$ through $\frac12\bar\kappa_{(j)}\!\cdot\partial_r(r\,\mathsf w)$, a total derivative, and contributes boundary values of $r\,\mathsf w$; the rest is bounded by $\int r^{-1}\ln r\,|\mathsf D_0^{\le1}\mathsf w|\,dr$; and $\tilde Q_j[\alpha^i\mathcal L_{\partial_i}g]=O(|\alpha|+|\partial_\tau\alpha|)$. So $Q_{(Kj)}[w]\to0$, and the flux in (4.5) contributes $\frac1{32\pi}\oint\bar\kappa_{(j)}\cdot(r\,\mathsf w)\,d\Omega\to0$.

For a function $\tilde\chi(\tau)$ whose derivative has compact support let $z[\tilde\chi]$ be the homogeneous solution that Theorem 3 assigns to it,
$$z[\tilde\chi]=-\sum_{j}\left(\beta^j\mathcal L_{K_j}g+d^j\mathcal L_{\partial_j}g\right)+\sum_{j=X,Y}\frac{\mathcal J_j}M\,\partial_{a^j}g|_X+\frac{\mathcal J_Z}M\,\partial_ag|_X,\qquad\mathcal J_Z=\mu\int\tilde\chi'\,(X_-u_Y-Y_-u_X)\,d\tau,$$
with $\tilde\chi'$ in place of $\chi'$ in (4.10) and (4.10'), restricted to the $m$ in question. The zero modes of $u_N$ are $z_N=z[\chi\,\psi(\cdot-N)]$. There is no part along $\partial_Mg|_X$, because $u_T$ is constant and $\int(\chi\,\psi(\cdot-N))'d\tau=0$. *$z[\tilde\chi]$ is linear in $\tilde\chi'$, so the zero modes of the pulses telescope:* let $\chi_1(s)$ be a smooth step, $\chi_1=0$ for $s\le s_0$ and $\chi_1=1$ for $s\ge s_0+1$, and $\Psi(x)=\int\psi(y)\,\chi_1(y-x)\,dy$, a function that falls from $1$ to $0$ in a bounded interval. Then for $\tau\ge\tau_1+s_0+1$
$$\int\chi_1(\tau-N)\,z_N\,dN=z\big[\chi\,\Psi(\cdot-\tau)\big]=z[\chi]+z^\flat(\tau),\qquad z^\flat(\tau)=z\big[\Psi(\cdot-\tau)\big]\ \text{ from }\Psi'\text{ alone}.\tag{4.17}$$
$z^\flat(\tau)$ depends only on a bounded piece of the orbit around the time $\tau$. It is bounded: $T$ and $T_{\rm out}$ occur in it only through the coefficient $-\frac\mu M\int\Psi'(\tau'-\tau)\left[(T-T_{\rm out}(\tau'))\,u_j-X_-^ju_T\right]d\tau'$ of $\mathcal L_{\partial_j}g$, and $T-T_{\rm out}(\tau')=r+2M\ln r+O(1)$ there. Since $\mathcal L_{\partial_j}g=O(r^{-2})$ and $\mathcal L_{K_j}g-T\mathcal L_{\partial_j}g=O(r^{-1})$, $z^\flat=O(1/r)$ with derivatives. By (4.12) it is smooth and quasi-periodic with the frequencies of $T$.

**Step 5: summation.** Let $\mathcal U^\sharp=\mathcal U-\chi_1z$ and correspondingly $u_N^\sharp$. For large $\tau$, with $q(\tau)=q_0+\Omega\tau$,
$$h(\tau)=z[\chi]+z^\flat(\tau)+\int u^\sharp_N(\tau)\,dN,\qquad\int_{\tau_1}^\tau u_N^\sharp(\tau)\,dN=e^{-im\Omega_\varphi\tau}\int_0^{\tau-\tau_1}e^{im\Omega_\varphi s}\;\mathcal U^\sharp\big(s;\,q(\tau)-\Omega s\big)\,ds .\tag{4.18}$$
*(a)* In the sectors without translations $\mathcal U^\sharp=\mathsf w$ for $s\ge s_0+1$. By (4.14) the integral over $s$ converges absolutely for $\tau\to\infty$, to $e^{-im\Omega_\varphi\tau}\,\mathfrak h(q(\tau))$ with a smooth $\mathfrak h$ on $\mathbb T^2$. What is missing at finite $\tau$, and the pulses with $N<\tau_1$, are integrals of $\mathsf w(\tau-N)$ over $N<\tau_1$. Lemma 9(b) applies to them, because the source of a pulse has no mass (for $m=0$, $P_T=\mu\,u_T\int\psi'ds=0$). So they are $O(\tau^{-6/5}r^{-1/2})$ and, multiplied by $r$, uniformly $O(\tau^{-1/5})$; each $\partial_\tau$ acts on the first argument of $\mathsf w$ and gains a factor $\tau^{-1}$. By Lemma 9(b) the integral of $r\mathsf w$ over $s$ converges uniformly in $r$, so $r\,\mathfrak h$ is bounded and has a limit at $\mathscr I^+$. (In the sectors with translations (4.14') gives $\mathfrak h=O(r^{-1+\eta})$ for every $\eta>0$.) No condition on the frequencies is used.

*(b)* In the sectors with translations the integral over $\alpha^j$ remains. Let $f(\cdot\,;q)\in C_c^\infty$ be the source that is left when the parametrix has been subtracted from $\mathcal U$. Expand it and $\alpha^j(s;q)$ in Fourier series $\sum_{k,n}(\dots)_{kn}\,e^{i(kq_\theta+nq_r)}$. The coefficients $f_{kn}$, $\alpha^j_{kn}(s)$ and their derivatives decrease faster than every power of $|k|+|n|$. The integrals in (4.18) are
$$\int e^{i\omega_{kn}s}\,\alpha^j_{kn}(s)\,ds,\qquad\omega_{kn}=m\Omega_\varphi-k\Omega_\theta-n\Omega_r .$$
$\omega_{kn}$ may be zero or, for large $|k|+|n|$, arbitrarily small. This does no harm, because *the momentum that belongs to $f_{kn}$ is proportional to $\omega_{kn}$*. The momentum of the pulse is $\mu\int\psi'(s)\,u\,ds$, where $u$ stands for $u_+=\frac12(u_X-iu_Y)$ if $m=1$, for its conjugate if $m=-1$ and for $u_Z$ if $m=0$ (the parametrix does not contribute, by Proposition 3). By (4.12) $u=e^{-im\Omega_\varphi s}\,\hat u(q+\Omega s)$ with a smooth $\hat u$ on $\mathbb T^2$, so
$$P_{kn}=\mu\,\hat u_{kn}\int\psi'(s)\,e^{-i\omega_{kn}s}\,ds=i\,\omega_{kn}\,\mu\,\hat u_{kn}\int\psi(s)\,e^{-i\omega_{kn}s}\,ds .\tag{4.19}$$
Choose one source $f_*\in C_c^\infty$ in the sector whose momentum, in the component named above, is $1$, and let $\alpha^j_*$ be its displacement. $f_{kn}-P_{kn}f_*$ has no momentum, all these sources live in one compact set, and their norms decrease faster than every power of $|k|+|n|$. So by Lemma 9
$$\alpha^j_{kn}=P_{kn}\,\alpha^j_*+\tilde\alpha^j_{kn},\qquad|\tilde\alpha^j_{kn}(s)|\le C_K(1+|k|+|n|)^{-K}\,s^{-6/5}\quad\text{for every }K.$$
The second part is absolutely integrable. The first one vanishes if $\omega_{kn}=0$; otherwise one integration by parts, with $\alpha^j_*=O(s^{-1/5})$ and $\partial_s\alpha^j_*=O(s^{-6/5})$, gives $|P_{kn}\int_S^\infty e^{i\omega_{kn}s}\alpha^j_*\,ds|\le C\,|P_{kn}/\omega_{kn}|\,S^{-1/5}$, and $P_{kn}/\omega_{kn}$ decreases faster than every power of $|k|+|n|$. So there are no small divisors. The part of (4.18) with $\alpha^j$ converges to a smooth quasi-periodic multiple of $\mathcal L_{\partial_j}g$ with an error $\delta^j(\tau)=O(\tau^{-1/5})$. For the derivatives of this error let $\partial_\tau^i$ act on $\alpha^j_*$ first, which gains $\tau^{-i}$, and then integrate by parts once; so only one factor $1/\omega_{kn}$ ever occurs.

*Identification.* In all cases $h\to z[\chi]+h'$, where $h'=z^\flat+e^{-im\Omega_\varphi\tau}\mathfrak h(q(\tau))$, with $\mathfrak h$ now including the part from $\alpha^j$, is a quasi-periodic solution of $E[h']=8\pi\mathsf GT$: the difference of the two sides is quasi-periodic and tends to zero, so it vanishes. Two such solutions differ by a quasi-periodic solution of the homogeneous equation; its Fourier components, extracted by time averages, are regular modes with real frequencies, and by Theorem 1 only zero modes at frequency zero remain. So $h'$ is unique, and it is $h_{\rm qp}$, if $|m|\ge2$, where there are no zero modes, and if $|m|\le1$ and no frequency of the sector vanishes. For $m=0$, even, the charges $Q_{(T)}$ and $Q_{(\varphi)}$ of $h-h_\infty$ tend to zero by (4.13a), and $z[\chi]$ carries the whole angular momentum $\mathcal J_Z$ of $h$; so $h'$ has $J_\infty=0$, while $J_\infty=\mu L$ for $h_{\rm qp}$; hence $h'=h_{\rm qp}-\frac{\mu L}M\partial_ag|_X$, which gives (4.9). If a frequency of one of the other sectors with $|m|\le1$ vanishes, I take $h_{\rm qp}:=h'$. It does not depend on $\chi$: the difference of two switch-ons is a pulse of finite length, for which $h'=0$. $\square$

*Resonant orbits in this gauge.* If one of the $\omega_{kn}$ vanishes, the momentum $u$ of the particle has a mean value $\bar u$ that is in general not zero. A slow switch-on suppresses all other harmonics, but this one it deposits in full, because $\int\chi'd\tau=1$. So even after an adiabatic switch-on the $m=\pm1$ field grows, in the harmonic-chart gauge at the rate $\mu\bar u/M$ given by (4.10) (Sec. 8.4), and by Theorem 4 [not included] it is unbounded in the Lorenz gauge, too. Nothing worse happens. (A switch-on without momentum still exists, but the other harmonics must be used to cancel $\bar u$: $\int\chi'u\,d\tau=0$.)

---

## 5. The m = 1 mode: what cannot and what can be done

*[Omitted from this document: lines 457–535 of the run's `solution.md`, that is, Section 5.1: system (5.0), Theorem 4 (obstruction for gauge conditions with coefficients $O(r^{-1-\delta})$), Lemma 11 and the remarks after them. Not claimed here (Part I, I.4).]*
### 5.2 Three cures that leave the gauge condition unchanged
By Theorem 4(a) [not included] the deposited momentum does not depend on the gauge functional $F$, but only on the source and on the propagation of the constraint violation. It is a linear functional of $\chi'(\tau)u_b(\tau)$ with a stationary, axisymmetric kernel. For circular equatorial orbits it is therefore $C\,\hat\chi(\Omega)$ with a constant $C$; for $\mathcal D=\partial$, so in the HCG, $C=2\mu u_+(0)$. The offset involves $\hat\chi(\Omega)$ and $\hat\chi'(\Omega)$ in the same way.

* **(i) Momentum-free switch-on.** With $\chi_1$ any smooth step, use
$$\chi(\tau)=\tfrac14\left[\chi_1(\tau)+2\chi_1(\tau-\pi/\Omega)+\chi_1(\tau-2\pi/\Omega)\right],\qquad \hat\chi(\omega)=\tfrac14\left(1+e^{-i\pi\omega/\Omega}\right)^2\hat\chi_1(\omega).\tag{5.1}$$
  The double zero at $\omega=\Omega$ removes drift and offset. No equation is changed, so this works in the *Lorenz gauge* as well: in the form LGc of Sec. 6.1 by Theorem 5(b), in the usual form in the runs of Sec. 8.4. (A plain slow switch-on suppresses the deposit by $e^{-\Omega^2w^2/4}$; the production runs use this.)
  For an *eccentric* orbit the deposit is a sum over the harmonics, $\sum_nC_n\,\hat\chi(\Omega_\varphi+n\Omega_r)$ with coefficients that decrease with $|n|$. A product of factors as in (5.1), one for each harmonic that the width of $\chi_1$ does not already suppress, removes it (Sec. 8.8 [not included]). For an inclined orbit the frequencies are $\Omega_\varphi+k\Omega_\theta+n\Omega_r$ with even $k$ in $m=\pm1$, and $k\Omega_\theta+n\Omega_r$ with odd $k$ in $m=0$. On a resonant orbit one of them vanishes, and this part cannot be suppressed (end of Sec. 4.6); (ii), or a driver, is then simpler.
* **(ii) Subtraction.** Evolve with any switch-on and subtract $-\beta^-\mathcal L_{K_-}g-d^-\mathcal L_{\partial_-}g$ with (4.11). Nothing is fitted. It applies to eccentric orbits through (4.10).
* **(iii) Projection.** For arbitrary initial data the amplitudes follow from the conserved quantities: from $Q_{(\mp)}$, and for the dipole from $Q_{(K\mp)}-\frac1{32\pi}\oint\hat{\bar k}_{(K\mp)}\!\cdot\hat h\,d\Omega$ (see (4.5)). Both contain a term from the field and the particle term $16\pi\chi T^{ab}\zeta_b$.
  In the discretised system the field terms are two functionals $a=(a_1,a_2)$ of the state, the left null vectors of the evolution matrix that belong to the translation/boost block. They obey $a'=\Lambda a-Y\!\cdot F$ with a $2\times2$ matrix $\Lambda\approx0$ and the source vector $F$. For $F=\hat F\,e^{-i\Omega\tau}$ the particle's share is the periodic solution $(\Lambda+i\Omega)^{-1}\,Y\!\cdot\hat F\,e^{-i\Omega\tau}$. Subtract it from $a$, and remove from the field the combination of translation and boost that has the remaining amplitudes (`projection.py`). No field equation has to be solved for this. One application at one instant after the switch-on removes the growth for good, because the remaining amplitudes belong to conserved quantities.
  This is the Kerr version of the projection that Thornburg (arXiv:2606.27016) used for $\ell=m=1$ on Schwarzschild; the difference is that the inner product is the conserved bilinear form (4.1) and not an $L^2$ product, so nothing has to be repeated.

*[Omitted from this document: lines 548–908 of the run's `solution.md`, that is, Section 5.3 with 5.3.1-5.3.3: the gauge drivers (Theorems 11, 13-16, Corollaries 17-19, Lemmas 5, 6, 8, 10, 13-22, equations (5.2)-(5.49)). Not claimed here (Part I, I.4).]*
## 6. The Lorenz-gauge field

### 6.1 Exact recovery
**Theorem 5.** Let $|a|<M$, let the particle move on a bound geodesic and let $\chi'$ have compact support. Let $h$ solve $E[h]=8\pi\mathsf G(\chi T)$ with zero initial data and let $\xi$ solve
$$\Box\xi_a\equiv\nabla^b\nabla_b\xi_a=-H_a[h]=-\Gamma_{a\,cd}h^{cd},\qquad\text{zero initial data}.\tag{6.1}$$
(a) *Exact recovery.* For all $\tau$, $h^{\rm L}=h+\mathcal L_\xi g$ satisfies $\nabla^b\bar h^{\rm L}_{ab}=\Upsilon_a[h]$ and
$\delta R_{ab}[h^{\rm L}]-\partial_{(a}\Upsilon^{\rm L}_{b)}[h^{\rm L}]=8\pi\mathsf G(\chi T)_{ab}$: it is the retarded solution of this form of the Lorenz-gauge equations, in which the constraint is propagated by the four scalar equations (2.3). In particular $\nabla^b\bar h^{\rm L}_{ab}=0$ up to the decaying switch-on radiation. $\xi$ is smooth across the horizon and $o(1)$ at infinity on each slice.
(b) *Convergence, except in the part of $m=0$ that is even under $Z\to-Z$.* In the sectors with translations ($m=\pm1$, even, and $m=0$, odd) let the switch-on be such that $\beta=d=0$ in (4.10), for instance (5.1) for a circular equatorial orbit; for $|m|\ge2$ and for $m=\pm1$, odd, no condition is needed. Then as $\tau\to\infty$ the corresponding part of $\xi$ converges at fixed $r$, with all derivatives, to a solution $\xi_\infty$ of $\Box\xi_a=-H_a[h_\infty]$ that is quasi-periodic with the frequencies of $T$ (for $m=\pm1$, odd, up to a stationary field), for every $\eta>0$ at least like $\tau^{-1/5+\eta}$ in the sectors with translations and like $\tau^{-1/2+\eta}$ in the others. So $h^{\rm L}$ converges to $h_\infty+\mathcal L_{\xi_\infty}g$. This is the retarded Lorenz-gauge field of a particle that has always been on its orbit; for inclined orbits and $m=\pm1$ it includes the stationary field of the tilt (4.10'). (On a resonant orbit such a field does not exist in the sectors with translations: every slow switch-on deposits the mean momentum. There $h_{\rm qp}$ is the field of Theorem 8.) (If $\beta$ and $d$ do not vanish, the statement holds for $h-z[\chi]$ in place of $h$ at late times, that is after the subtraction of Sec. 5.2(ii).)

*Proof.* (a) On a Ricci-flat background $\Upsilon^{\rm L}_a[\mathcal L_\xi g]=\Box\xi_a$. So $\Upsilon^{\rm L}_a[h^{\rm L}]=\Upsilon^{\rm L}_a[h]-H_a[h]=\Upsilon_a[h]$, and $\delta R$ is gauge invariant. Uniqueness holds for the linear hyperbolic system. Regularity: (6.1) is a linear wave equation with smooth coefficients on the horizon-penetrating slices and source $O(r^{-3})$.
(b) Superpose pulses as in Sec. 4.6. By (4.17), (4.18) $h=\chi_2\,z[\chi]+\check z+\int u_N^\sharp\,dN$ with a smooth step $\chi_2(\tau)$ at late times and a field $\check z=O(1/r)$ that equals $z^\flat$ late. The part of $\xi$ that belongs to $\psi(\tau-N)\,\check z+u_N^\sharp$ is, for large $N$, $e^{-im\Omega_\varphi N}\,\Xi(\tau-N;q_0+\Omega N)$, where $\Xi(s;q)$ depends smoothly on $q\in\mathbb T^2$ and has the source $-H[\alpha^j\mathcal L_{\partial_j}g+\mathsf w]$ for $s\ge s_0+1$ and a source $O(r^{-3})$ before, apart from the singularity on the world line. All bounds below are uniform in $q$ and hold for the $q$-derivatives.
*$|m|\ge2$.* Here $z[\chi]=0$ and $\alpha^j=0$, and by Lemma 9(b) $H[\mathsf w]=O(s^{-11/5}r^{-5/2})=O(\varrho_{\mathscr I}^{5/2}\varrho_+^{47/10}\varrho_{\mathcal K}^{11/5})$ with derivatives. (B5) with $(\varepsilon_{\mathcal K},\varepsilon_+,\varepsilon_{\mathscr I})=(\frac12-\eta,\frac12-\frac\eta2,\frac12-\frac\eta3)$ gives $\Xi=O(s^{-3/2+\eta})$ at fixed $r$. So the integral over $N$ converges absolutely, as in Step 5(a) of Sec. 4.6, with an error $O(\tau^{-1/2+\eta})$.
*$m=\pm1$, odd.* In addition there is the stationary source $-H[z[\chi]]=O(r^{-4})$ of the tilt. At frequency zero the one-form wave operator has neither kernel nor cokernel for $m\ne0$ ([AHW] Theorem 5.1), so it has a stationary solution $\xi_{\rm s}=O(r^{-2+\eta})$ (a term $\frac{\rm const}r$ would have constant components, and for $m=\pm1$ these are even under $Z\to-Z$). The difference between the corresponding part of $\xi$ and $\chi_2\,\xi_{\rm s}$ has the source $-[\Box,\chi_2]\,\xi_{\rm s}=O(r^{-3+\eta})$ at bounded $\tau$, and decays by (B5).
*Sectors with translations.* By assumption $z[\chi]=0$. The one-form $\omega$, the only zero mode in (B5), is even with $m=0$ and does not occur here. The part $\chi_1\alpha^jH[\mathcal L_{\partial_j}g]=O(s^{-1/5}r^{-4})$ of the source decays too slowly for (B5). Split it as in Step 5(b) of Sec. 4.6: for every Fourier coefficient with respect to $q$, $\alpha^j_{kn}=P_{kn}\alpha^j_*+\tilde\alpha^j_{kn}$. The sources from $\tilde\alpha^j_{kn}=O(s^{-6/5})$ and from $\mathsf w$ are $O(s^{-6/5}r^{-5/2})=O(\varrho_{\mathscr I}^{5/2}\varrho_+^{37/10}\varrho_{\mathcal K}^{6/5})$, and (B5) with $(\varepsilon_{\mathcal K},\varepsilon_+,\varepsilon_{\mathscr I})=(\frac15-\eta,\frac15,\frac25)$ gives $O(s^{-6/5+\eta})$ at fixed $r$. Let $\Xi_*$ be the solution for the source $-\chi_1\alpha^j_*H[\mathcal L_{\partial_j}g]$. The source of $\partial_s\Xi_*$ is $O(s^{-6/5}r^{-4})$; so $\partial_s\Xi_*=O(s^{-6/5+\eta})$ at fixed $r$, and $\Xi_*$ converges for $s\to\infty$ to a stationary solution of the homogeneous equation. Integrating (4.13') over $s$ one sees that this solution is $O(r^{-1/5})$ with derivatives; in this class $\omega$ is the only one ([AHW] Theorem 5.1), so there is none in these sectors. Hence $\Xi_*=O(s^{-1/5+\eta})$. By (4.19) $P_{kn}/\omega_{kn}$ decreases faster than every power of $|k|+|n|$. So an integration by parts shows that $\sum_{k,n}P_{kn}\,e^{i(kq_\theta+nq_r)}\int e^{i\omega_{kn}s}\,\Xi_*\,ds$ converges, with all $q$-derivatives and with an error $O(\tau^{-1/5+\eta})$, without small divisors. (The constants of (B5) for the sources with $\tilde\alpha^j_{kn}$ and $\mathsf w_{kn}$ decrease in the same way: (B5) is a linear statement, and its constants are bounded by norms of the source, by the closed graph theorem as in Lemma 9.)
The limit satisfies $\Box\xi_\infty=-H[h_\infty]$ and $\Upsilon^{\rm L}[h_\infty+\mathcal L_{\xi_\infty}g]=\Upsilon[h_\infty]=0$. $\square$

I call the form of the Lorenz-gauge equations in (a) LGc. The usual form, $-\frac12\Box h-R\,h=8\pi\mathsf G(\chi T)$ (LG), has the same gauge condition and the same solutions once $\Upsilon^{\rm L}=0$, but it propagates a constraint violation differently, by $\Box\Upsilon^{\rm L}_b=-16\pi T_{ab}\nabla^a\chi$ with the one-form operator, which has the zero mode $\omega$. For a source that stays outside the hole this mode is not excited, because it is dual to $d\Theta(r-r_+)$, which is supported on the horizon; so $\Upsilon^{\rm L}$ decays (Step 0 in the proof of Proposition 6 [not included]). While it lasts, however, it acts on the hole: at the end the hole has a wrong mass and spin (Proposition 6, Sec. 6.6 [not included]). In LGc $\delta M_H=0$, and the spin changes only by the small amount (4.9). For general constraint-violating data $\Upsilon^{\rm L}\to q\,\omega$ in LG, and $h$ grows quadratically (Sec. 8.3; [HHV25] mention quadratically growing modes for "the standard implementation").

### 6.2 The m = 0 growth of the retarded Lorenz-gauge field
Let $\omega$ be the horizon-regular Kerr Coulomb potential
$$\omega=\frac r\Sigma\left(dv-a\sin^2\!\theta\,d\tilde\varphi\right)+\frac{r_+-r}\Delta\,dr,\qquad\nabla^a\omega_a=0,\quad\Box\omega_a=0\qquad\text{(check C4)}.\tag{6.2}$$
By [AHW] Theorem 5.1 it spans the zero-frequency kernel of the one-form wave operator, and $\omega^*=\delta(r-r_+)dr$ spans the cokernel. For a stationary vector field $S$ the pairing with $\omega^*$ is the horizon mean $\langle S\rangle_H=\frac12\int_0^\pi\Sigma S^r|_{r_+}\sin\theta\,d\theta$, and the equation $\Box\xi=S$ has a stationary regular solution iff $\langle S\rangle_H=0$. Since (check C4)
$$\langle\Box(T\omega)\rangle_H=-1,\qquad\langle\Box(T\partial_T)\rangle_H=-\frac{r_+^2+a^2}{r_+}=-2M ,\tag{6.3}$$
the pole at zero frequency is simple: for a stationary source there is a solution $\xi=c\,\tau\,\omega+$ stationary, with linear and not faster growth.

For the retarded field itself I use a functional that sees the growth and is balanced exactly. Since $\Box\,d\Theta(r-r_+)=d\,\Box\Theta=0$ (Sec. 4.2 with $f=1$), the one-form version of Green's identity gives for every solution of $\Box\xi=S$ with zero initial data
$$\mathfrak q[\xi](\tau):=\frac1{4\pi}\int_\tau\left(\omega^{*b}\nabla^a\xi_b-\xi_b\nabla^a\omega^{*b}\right)\nabla_a\tau\,\sqrt{-g}\,d^3x,\qquad \frac{d}{d\tau}\,\mathfrak q[\xi]=\langle S\rangle_H ,\qquad q[\tau\omega]=-\tau+{\rm const}.\tag{6.3'}$$
Because of the factor $\delta(r-r_+)$, $q$ is an integral over the section $r=r_+$ of $\xi_a$ and its first derivatives.

So the growth is fed by the horizon mean $\langle H[h]\rangle_H$. One more dual field turns it into an integral along the orbit. Dilations are not a symmetry of Kerr, but the components $X^a$ of the dilation field $X^a\partial_a$ are harmonic functions, and that is all that is needed. Let
$$D=T_{\rm out}\partial_T+X_-\partial_X+Y_-\partial_Y+Z\partial_Z,\qquad K_D=\Theta\,g-\tfrac12\mathcal L_{\Theta D}g .$$
For $r>r_+$, $K_D=\frac12(M\partial_M+a\partial_a)g|_X+\mathcal L_\zeta g$ with a stationary $\zeta=O(1/r)$, because $g_{ab}$ depends on $X^i,M,a$ only through their ratios; so $K_D=\frac Mr\delta_{ab}+O(r^{-2})$ there.

**Lemma 12 (balance law for the horizon mean).** For a bound geodesic let $h$ be the solution of $E[h]=8\pi\mathsf G(\chi T)$ with zero initial data. With $T_{\rm out}$, $X_-^j$ ($X_-^Z=Z$) and the proper time $\tau_p$ taken at the particle,
$$\langle H[h]\rangle_H=2\mu\,\chi\,\frac{d}{d\tau}\left(\mathcal E\,T_{\rm out}-\tau_p-X_-^ju_j\right)-\frac{d}{d\tau}\mathcal Q_D[h],\qquad\mathcal Q_D[h]=\frac1{4\pi}\left(\int_\tau W^a[h,K_D]\,\nabla_a\tau\,\sqrt{-g}\,d^3x+M\oint\hat h_{TT}\,d\Omega\right).\tag{6.3a}$$
$\mathcal Q_D[h](\tau)$ is a linear functional of $h$ at the slice $\tau$ that does not depend on $\tau$ explicitly. For a stationary regular solution $k$ of $E[k]=0$, $\langle H[k]\rangle_H=2M_\infty[k]$.

*Proof.* For every function $\sigma$, $\delta R_{ab}[\sigma g]=-\nabla_a\nabla_b\sigma-\frac12g_{ab}\Box\sigma$ and $\Upsilon_b[\sigma g]=-\partial_b\sigma$, so $(\mathsf GE[\sigma g])_{ab}=\Gamma^c_{ab}\partial_c\sigma+\frac12g_{ab}\Box\sigma$ (check I7). Take $\sigma=\Theta$; $\Box\Theta=0$. And $E[\mathcal L_{\Theta D}g]=0$ by Sec. 4.2, because the components of $D$ are the functions named there. Hence $h^{ab}(\mathsf GE[K_D])_{ab}=H^c[h]\,\partial_c\Theta$, and Proposition 3 with $k=K_D$ reads
$$\nabla_aW^a[h,K_D]=8\pi\chi\,K_D^{ab}T_{ab}-H^c[h]\,\partial_c\Theta .$$
Integrate over $r,\theta,\tilde\varphi$. $\int H^c[h]\,\partial_c\Theta\,\sqrt{-g}\,d^3x=4\pi\langle H[h]\rangle_H$. In the other term $K_D^{ab}T_{ab}=g^{ab}T_{ab}-T^{ab}\nabla_aD_b$, and since the particle moves on a geodesic its integral is $-\mu\frac d{d\tau}(\tau_p+D_bu^b)$, with $D_bu^b=-\mathcal E\,T_{\rm out}+X_-^ju_j$. The flux through $\mathscr I^+$ is, as in (4.5), $\frac12\oint\hat{\bar K}_D\cdot\partial_\tau\hat h\,d\Omega$ with $\hat{\bar K}_{D\,ab}=2M\delta^T_a\delta^T_b$, a time derivative. This is (6.3a). $K_D$ contains $\tau$ explicitly only in the term $-\frac12\tau\,k_{(T)}$, which comes from $T_{\rm out}$ on the horizon, and by (4.5) $\int_\tau W^a[h,k_{(T)}]\nabla_a\tau\sqrt{-g}\,d^3x=-16\pi\,(Q_{(T)}-\chi\mu u_T)=0$. For $k$ there is no source and no flux, and the $\tau$-derivative acts on this term only: $-4\pi\langle H[k]\rangle_H=-\frac12\cdot(-16\pi)\,Q_{(T)}[k]=-8\pi M_\infty[k]$. $\square$

With (6.3') this is a conservation law for the Lorenz gauge vector: $\mathfrak q[\xi]-\mathcal Q_D[h]+2\mu\,(\mathcal E\,T_{\rm out}-\tau_p-X_-^ju_j)$ is constant after the switch-on. It is tested in Sec. 8.4.

**Theorem 6 (linear growth).** Let $|a|<M$ and let the particle move on a bound geodesic. All fields are the parts with $m=0$ that are even under $Z\to-Z$ (the odd part does not contribute to horizon means). By Theorem 8 $h$ settles; let $h^{(0)}$ be the zero-frequency part, i.e. the time average, of $h_\infty$.
(a) There is exactly one constant $c$ for which $\Box\xi_a=-H_a[h^{(0)}]$ has a regular solution $\xi^{(0)}=c\,\tau\,\omega+\xi_s$ with stationary $\xi_s$, namely
$$\boxed{\,c=2\mu\left(\mathcal E-\Big\langle\frac{d\tau_p}{dt}\Big\rangle\right)=2\mu\left(\Omega_\varphi L+\Omega_rJ_r+\Omega_\theta J_\theta\right)\,}\qquad(\text{circular equatorial orbits: }c=2\mu(\mathcal E-1/u^t)=2\mu\,\Omega L),\tag{6.4}$$
$J_{r,\theta}=\frac1{2\pi}\oint u_{r,\theta}\,d(r,\theta)$. It is positive for every bound orbit.
(b) For the vector $\xi$ of Theorem 5, $\mathfrak q[\xi](\tau)=-c\,\tau+O(1)$. So, although $h$ is bounded in this sector, the retarded Lorenz-gauge field $h+\mathcal L_\xi g$ involves a gauge vector whose values or first derivatives at the horizon grow linearly, at the rate that belongs to $c\,\tau\,\omega$.
(c) The part of $h^{\rm L}$ in this sector is unbounded, in the sense of Theorem 4(b) [not included].
(d) Nothing else grows. There is a quasi-periodic $\xi_{\rm qp}$ such that at fixed $r$ and with all derivatives
$$\xi=c\,\tau\,\omega+\xi_{\rm qp}+O(\tau^{-1/5}).\tag{6.4'}$$
So $h^{\rm L}-c\,\tau\,\mathcal L_\omega g$ converges at fixed $r$ to a quasi-periodic field, for a circular equatorial orbit to a stationary one.

The growing part is pure gauge, and it can be cancelled exactly (Corollary 12). In the evolutions the limit is approached faster than in (6.4'), like $1/\tau$ (Sec. 8.6).

*Proof.* (a) By (6.3) and the solvability condition, $\xi_s$ exists iff $c=\langle H[h^{(0)}]\rangle_H$. To evaluate this number let $h^{{\rm L}(0)}=h^{(0)}+\mathcal L_{\xi^{(0)}}g$, a stationary-plus-linear field with $\Upsilon^{\rm L}=0$ and $\delta R=8\pi\mathsf GT^{(0)}$, $T^{(0)}$ the time average of the $m=0$ part of $T$. Its trace is stationary ($\nabla_a\omega^a=0$), and the trace of the Lorenz-gauge equation is $\Box\,{\rm tr}\,h^{{\rm L}(0)}=16\pi\,{\rm tr}\,T^{(0)}$, a scalar equation. Integrating over a slice (the horizon flux $\Delta\partial_rf$ vanishes) gives $r\,{\rm tr}\,h^{{\rm L}(0)}\to4\mu\langle d\tau_p/dt\rangle$ as $r\to\infty$.
On the other hand $h^{(0)}=A_{ab}/r+O(r^{-2+\eta})$ with constant $A_{ab}$; the gauge condition gives $\partial_i(\bar A^{ib}/r)=0$, so only $\bar A_{TT}$ is non-zero, and $M_\infty=\mu\mathcal E$ gives $h^{(0)}\to\frac{2\mu\mathcal E}r\delta_{ab}$ and $r\,{\rm tr}\,h^{(0)}\to4\mu\mathcal E$. And $r\,{\rm tr}\,\mathcal L_{\xi^{(0)}}g=2r\nabla_a\xi^{(0)a}\to2c\,r\,\omega^a\partial_a\tau=-2c$, since $\xi_s$ has the source $O(r^{-3})$ and $\nabla\cdot\xi_s=O(r^{-2}\ln r)$. Hence $4\mu\langle d\tau_p/dt\rangle=4\mu\mathcal E-2c$. The second form of $c$ is the average of $u_au^a=-1$, i.e. of $\mathcal Eu^t-1=Lu^\varphi+u_ru^r+u_\theta u^\theta$, over proper time, divided by $\langle u^t\rangle$; it is relation (3.4) of Le Tiec (arXiv:1311.3836).
(b) As in Sec. 4.6, $\tau_p=\langle\Sigma\rangle\lambda+\delta\tau_p(y)$ with a smooth function $\delta\tau_p$ on $\mathbb T^2$, because $d\tau_p/d\lambda=\Sigma=r^2+a^2\cos^2\!\theta$ is a sum of a function of $r$ and a function of $\theta$. $T_{\rm out}-\tau$ is a function of $r$, and $X_-^ju_j$ is invariant under rotations about the axis. So $2\mu\,(\mathcal E\,T_{\rm out}-\tau_p-X_-^ju_j)=c\,\tau+p_1(q(\tau))$ with $c$ from (6.4) and a smooth $p_1$ on $\mathbb T^2$, $q(\tau)=q_0+\Omega\tau$ as in (4.12). $\mathcal Q_D[h-h_\infty]\to0$ as in Step 4 of Sec. 4.6: $K_D=\frac Mr\delta_{ab}+O(r^{-2})$, the leading part acts through a total derivative and contributes boundary values of $r\,(h-h_\infty)$, which tend to zero by Theorem 8, and the rest is bounded by $\int r^{-1}|\mathsf D_0^{\le1}(h-h_\infty)|\,dr$ ($\mathsf D_0=\partial_\tau,r\partial_r$, rotations). And $\mathcal Q_D[h_\infty]$ is defined, because $r\,h_\infty$ has a limit at $\mathscr I^+$ (Step 5(a) there), and it is a smooth function of $q(\tau)$. Hence for $\chi=1$, by (6.3') and (6.3a),
$$\mathfrak q[\xi]=-c\,\tau+p_2(q(\tau))+o(1)\qquad\text{with a smooth function }p_2\text{ on }\mathbb T^2 .\tag{6.3b}$$
(The time average of (6.3a) is a second derivation of (6.4).)
*[Omitted from this document: lines 969–971 of the run's `solution.md`, that is, the proof of Theorem 6(c). Theorem 6(c) is not claimed here (Part I, I.2), because its proof uses that of Theorem 4.]*
(d) Superpose as in the proof of Theorem 5(b). The stationary part $z[\chi]$ of $h$ is a multiple of $\partial_ag|_X$. By Lemma 12 $\langle H[\partial_ag|_X]\rangle_H=2M_\infty[\partial_ag|_X]=0$, and there is a stationary $\xi_z$ with $\Box\xi_z=-H[z[\chi]]=O(r^{-4})$. The corresponding part of $\xi$ minus $\chi_2\,\xi_z$ has the source $-[\Box,\chi_2]\,\xi_z=O(r^{-3+\eta})$ at bounded $\tau$, and tends to a multiple of $\omega$ by (B5).
The part $\Xi(s;q)$ that belongs to one pulse has for $s\ge s_0+1$ the source $-H[\mathsf w]$, and by Lemma 9(b) this is $O(s^{-11/5}r^{-5/2})=O(\varrho_{\mathscr I}^{5/2}\varrho_+^{47/10}\varrho_{\mathcal K}^{11/5})$. (B5) with $(\varepsilon_{\mathcal K},\varepsilon_+,\varepsilon_{\mathscr I})=(\frac3{10},\frac25,\frac9{20})$ gives at fixed $r$
$$\Xi(s;q)=\left(\nu(q)+a(s;q)\right)\omega+O(s^{-13/10}),\qquad|a|\lesssim s^{-3/10},$$
with a smooth function $\nu$ on $\mathbb T^2$. This bound for $a$ is not integrable, but the functional $\mathfrak q[\,\cdot\,]$ of (6.3') gives a better one. Since $\mathfrak q[\omega]=-1$ and $\frac d{ds}\mathfrak q[\Xi]=-\langle H[\mathsf w]\rangle_H$,
$$|a(s;q)|\lesssim|\partial_sa|+s^{-13/10}+\int_s^\infty\left|\langle H[\mathsf w]\rangle_H\right|ds'=O(s^{-6/5}),$$
with derivatives. So $\Xi-\nu\,\omega=O(s^{-6/5})$ at fixed $r$, uniformly in $q$ and with all $q$-derivatives, and its integral over the pulses converges absolutely, as in Step 5(a) of Sec. 4.6, to a quasi-periodic field with an error $O(\tau^{-1/5})$. What remains is $A(\tau)\,\omega$ with $A=\int_0^\tau\nu(q(N))\,dN$. So $\xi=A(\tau)\,\omega+(\text{quasi-periodic})+O(\tau^{-1/5})$. Apply $\mathfrak q[\,\cdot\,]$ and compare with (6.3b): $A-c\,\tau=p_3(q(\tau))+o(1)$ with a smooth $p_3$ on $\mathbb T^2$. The derivative of $A-c\,\tau-p_3(q(\tau))$ is a continuous function on $\mathbb T^2$ evaluated at $q(\tau)$, and its integral over $[\tau,\tau+1]$, and over every other interval of fixed length, tends to zero for $\tau\to\infty$; since $q(\tau)$ returns to every neighbourhood of each of its points, the derivative vanishes identically. So $A-c\,\tau$ is quasi-periodic up to a constant, and (6.4') follows. No condition on the frequencies has been used.

*Proof that $c>0$.* By (6.4) $c/2\mu=\mathcal E-1/\langle u^t\rangle$. I show that $\mathcal Eu^t>1$ on every bound orbit, except possibly at isolated points; then $\mathcal E\langle u^t\rangle>1$. Let $M=1$ and $a\ge0$ (otherwise reflect $Y\to-Y$), let $Q$ be Carter's constant, $\mathcal K=(L-a\mathcal E)^2+Q$, $P=\mathcal E(r^2+a^2)-aL$ and $\mathcal R=P^2-\Delta(r^2+\mathcal K)$, so that $(\Sigma u^r)^2=\mathcal R$. $\mathcal K\ge0$, and $P>0$ for $r>r_+$, because $(r^2+a^2)\partial_t+a\partial_\varphi$ is timelike there.

(1) $\mathcal E\le0$ is impossible: $P$ would not increase with $r$, while $\Delta(r^2+\mathcal K)$ does. So $\mathcal R\ge0$ would hold exactly up to some radius, down to the horizon, and the orbit would not be bound.

(2) If $\mathcal E\ge1$, use $(u^t)^{-2}\le\Delta\Sigma/[(r^2+a^2)^2-a^2\Delta\sin^2\!\theta]<1$.

(3) If $aL\ge0$, then $\mathcal Eu^t-1=L^2/g_{\varphi\varphi}+\varpi\,Lu^t+g^{rr}u_r^2+g^{\theta\theta}u_\theta^2$ with $\varpi=-g_{t\varphi}/g_{\varphi\varphi}\ge0$. No term is negative, and the sum vanishes at most at isolated points.

(4) Let $0<\mathcal E<1$ and $aL<0$. $Q\ge0$, because $u_\theta^2=Q-\cos^2\!\theta\,[a^2(1-\mathcal E^2)+L^2/\sin^2\!\theta]$. So $\mathcal R(0)=-a^2Q\le0\le\mathcal R(r_+)$, and $\mathcal R=(1-\mathcal E^2)(r_1-r)(r-r_2)(r-r_3)(r-r_4)$ with $r_1\ge r_2\ge r_3\ge r_+\ge r_4\ge0$; the orbit lies in $r_2\le r\le r_1$. Let $S_1,S_2,S_3$ be the elementary symmetric functions of the $r_i$ of degree 1, 2, 3. Comparing coefficients gives
$$1-\mathcal E^2=\frac2{S_1},\qquad L^2+Q=\frac{2(S_2-a^2)}{S_1},\qquad2a|L|\mathcal E=\frac{S_3-2S_2+4a^2-a^2S_1}{S_1},$$
and $r_2S_2-S_3=r_1(r_2^2-r_3r_4)+r_2^2(r_3+r_4)$ is an identity. The third expression is positive. With this identity, $S_1\ge3r_+$ and $a^2=r_+(2-r_+)$,
$$(r_2-2)\,S_2>a^2(S_1-4)+r_1(r_2^2-r_3r_4)+r_2^2(r_3+r_4)\ge a^2(3r_+-4)+r_+^3=2r_+(4-r_+)(r_+-1)\ge0,$$
so $r_2>2$. Next, $\Delta\Sigma(\mathcal Eu^t-1)=\mathcal R+\Delta\left[L^2+Q-a^2(1-\mathcal E^2)\cos^2\!\theta\right]-a^2L^2-2a|L|\mathcal E\,r$. Use $\mathcal R\ge0$, $\cos^2\!\theta\le1$, $L^2\le L^2+Q$ and the three expressions:
$$S_1\,\Delta\Sigma\,(\mathcal Eu^t-1)\ge r\,\mathcal P(r),\qquad\mathcal P(r)=2(r-1)S_2-S_3+a^2\Big(S_1-4r+4-\frac{2a^2}r\Big).$$
$\mathcal P'\ge2S_2-4a^2>0$, since $S_2\ge r_2^2>4$. At $r=r_2$ the identity, $S_1\ge2r_2+r_+$ and $r_+-a^2=r_+(r_+-1)\ge0$ give $\mathcal P(r_2)\ge(r_2-2)(S_2-2a^2)+r_2^2r_3>0$. Hence $\mathcal Eu^t>1$. $\square$ (check C10)

So no stationary, horizon-regular Lorenz-gauge solution with the correct mass is $O(1/r)$, for any bound orbit. (Known for $a=0$ from the work of Berndtson and of Dolan and Barack, and stated for Kerr in arXiv:2611.03888 and 2611.05259; here it is proved for all $|a|<M$.)

### 6.3 A stationary Lorenz-gauge field with the correct mass
By (6.3) the combination $\Box(T\partial_T-2M\,T\omega)$ has zero horizon mean. It is $O(r^{-2})$, with a leading part proportional to $n_b/r^2$ that a cut-off multiple of the vector $n_b$ removes. So there is a stationary $\xi_1$, bounded at infinity, such that $\xi_B=T\partial_T-2M\,T\omega+\xi_1$ satisfies $\Box\xi_B=0$: a homogeneous Lorenz-gauge solution $\mathcal L_{\xi_B}g$ on every subextremal Kerr hole, regular at the horizon. Adding $\kappa_0\,\xi_B$ to $\xi$ cancels the growth iff $c-2M\kappa_0=0$:

**Theorem 7.** Let $\kappa_0=\dfrac c{2M}=\dfrac\mu M\left(\mathcal E-\Big\langle\dfrac{d\tau_p}{dt}\Big\rangle\right)$, and take $\delta J_H=0$ in $h^{(0)}$. Then $h^{(0)}+\mathcal L_{\xi^{(0)}+\kappa_0\,\xi_B}g$ is a stationary, horizon-regular Lorenz-gauge field for the time-averaged source, with the correct mass and an otherwise unperturbed hole. For circular equatorial orbits it is the complete $m=0$ field. Its components tend to $-2\kappa_0\,\delta_a^T\delta_b^T$ at infinity. In the axisymmetric sector even under $Z\to-Z$ it is unique up to multiples of $\mathcal L_\omega g$ among the stationary horizon-regular Lorenz-gauge fields with the same mass and spin whose components tend to $-2\kappa_0'\delta_a^T\delta_b^T$ for some $\kappa_0'$; the value $\kappa_0'=\kappa_0$ is forced.

*Proof.* Existence: in $\xi^{(0)}+\kappa_0\xi_B$ the terms proportional to $\tau\omega$ cancel, and what remains is $\kappa_0 T\partial_T$ plus a stationary vector; $\mathcal L_{T\partial_T}g=dT\otimes(\partial_T)^\flat+(\partial_T)^\flat\otimes dT$ is stationary and tends to $-2\,dT^2$, and $\omega=O(1/r)$. For uniqueness let $k$ be the difference of two such fields and $\delta\kappa_0$ that of their constants. $k-\delta\kappa_0\,\mathcal L_{T\partial_T}g$ is a stationary regular vacuum perturbation without mass and spin, so it is $\mathcal L_\zeta g$ with stationary $\zeta=O(r^\varepsilon)$ (step (ii) in the proof of Theorem 1). The Lorenz condition gives $\delta\kappa_0\,\Box(T\partial_T)+\Box\zeta=0$, whose horizon mean is $-2M\,\delta\kappa_0=0$. Then $\Box\zeta_a=0$; in this sector and with this growth, $\zeta$ is a combination of $\omega$ and of the Killing field $\partial_T$ ([AHW] Theorem 5.1 after subtraction of the constant at infinity). $\square$

For $a=0$, $\kappa_0=\mu u^t/r_0$, and $-2\kappa_0$ is the limit of $h_{tt}$ found by Barack and Lousto (arXiv:gr-qc/0510019, their asymptotic form of the monopole solution).

Since $\kappa_0\mathcal L_{\xi_B}g$ is a solution at all times, it can be added to the evolved field as well.

**Corollary 12 (the evolved field without its growth).** Let $h^{\rm L}=h+\mathcal L_\xi g$ be the retarded Lorenz-gauge field of Theorem 5 for any bound geodesic, in the sector $m=0$ even under $Z\to-Z$, and let $\kappa_0,\xi_B$ be as in Theorem 7. Put
$$\tilde h^{\rm L}=h^{\rm L}+\kappa_0\,\mathcal L_{\xi_B}g .\tag{6.4a}$$
(a) At all times $\tilde h^{\rm L}$ solves the same Lorenz-gauge equations as $h^{\rm L}$, with the same source and the same decaying $\Upsilon^{\rm L}$; it is smooth up to the future horizon, and mass and spin of the hole are the same. The added term is known before the evolution: the orbit gives $\kappa_0$, and $\xi_B$ is the solution of one stationary problem on the hole. ($\tilde h^{\rm L}$ is the solution that starts from the data of this term instead of zero data.)
(b) The secular growth is absent. At fixed $r$, with all derivatives and at least like $\tau^{-1/5}$, $\tilde h^{\rm L}$ converges to a quasi-periodic solution of the Lorenz-gauge equations for the source $T$. For a circular equatorial orbit the limit is the stationary field of Theorem 7, up to a multiple of $\mathcal L_\omega g$ and to the field of the change $\delta J_H$ of the spin, (4.9), that the switch-on causes.
(c) Let $k_M,k_J$ be the static perturbations in the harmonic-chart gauge that change the mass, or the spin, of the hole by one unit. The equations $\Box\xi_M=-H[k_M]$, $\Box\xi_J=-H[k_J]$ have solutions for which $\xi_M-2\,\tau\,\omega$ and $\xi_J$ are stationary. So for all constants $\delta J,s$ the field
$$h^{\rm L}-\tfrac c2\left(k_M+\mathcal L_{\xi_M}g\right)+\delta J\left(k_J+\mathcal L_{\xi_J}g\right)+s\,\mathcal L_\omega g\tag{6.4c}$$
solves the same equations, too, and has no secular growth. It is asymptotically flat, at the price of a shift $-\frac c2$ of the mass of the hole. For a circular equatorial orbit and one choice of $\delta J,s$ its limit is the field of Corollary 10 [not included], to which the published self-force values belong.

*Proof.* (a) $\Box\xi_B=0$, so $\mathcal L_{\xi_B}g$ solves the homogeneous equations with $\Upsilon^{\rm L}=0$; being pure gauge it changes neither mass nor spin. (b) By (6.4') and $c=2M\kappa_0$,
$$\xi+\kappa_0\,\xi_B=\xi_{\rm qp}+\kappa_0\left[\,T\partial_T+\xi_1-2M\,(T-\tau)\,\omega\,\right]+O(\tau^{-1/5}),$$
and the Lie derivative of $g$ along the bracket is stationary, because $T-\tau$ depends on $r$ only. $h$ converges by Theorem 8, in this sector faster than $\tau^{-1/5}$. By (a) the limit satisfies $\Upsilon^{\rm L}=0$ and $\delta R=8\pi\mathsf GT$. For a circular equatorial orbit everything quasi-periodic in this sector is stationary. The difference between the limit and the field of Theorem 7 plus $\delta J_H(k_J+\mathcal L_{\xi_J}g)$ is then $\mathcal L_\zeta g$ with a stationary $\zeta$, $\Box\zeta=0$, that tends to zero at infinity (integrate (4.13') over $s$ as in the proof of Theorem 5(b)). By [AHW] Theorem 5.1 $\zeta$ is a multiple of $\omega$. (c) By Lemma 12 $\langle H[k]\rangle_H$ is $2$ for $k=k_M$ and $0$ for $k=k_J$, and (6.3) gives the rates of growth. The statement on Corollary 10 [not included] follows as in (b). $\square$

The same can be done for the momentum that a switch-on leaves in the sectors with translations: the field that is subtracted there is boost plus translation (last sentence of Theorem 5(b)). (To $z[\chi]$ belongs a gauge vector with $\Box\xi=-H[z[\chi]]$, which can be computed without the evolved field.) So in every sector the secular growth of the retarded Lorenz-gauge field is a homogeneous solution that does not have to be extracted from the evolved field, and it can be removed at any time. For $a=0$, Dolan and Barack (arXiv:1211.4586) reached a stationary $m=0$ field in a stabilised evolution by choosing its initial data; see the end of Sec. 6.6 [not included].

*[Omitted from this document: lines 1022–1038 of the run's `solution.md`, that is, Section 6.4: the static Lorenz-gauge fields used in frequency-domain work (Theorem 9, Corollary 10, equations (6.5)-(6.8)). Not claimed here.]*
### 6.5 Observables
For a circular equatorial orbit let $k=\partial_t+\Omega\partial_\varphi$ and $H=(u^t)^2h_{ab}k^ak^b$, $H^R$ its regular part. The redshift correction at fixed frequency is $\Delta z=-H^R/(2u^t)$, invariant under helically symmetric gauge transformations that vanish at infinity; the field $h$ in the HCG is asymptotically flat with the correct mass, so the only correction is the removal of the known $\delta J_H$ of (4.9). The dissipative force is $F_t=\sum_{m\ge1}m\Omega\,{\rm Im}\,H_m$ ($H=\sum_{m\in\mathbb Z}H_m$), and $\dot E=F_t/u^t$ equals the total energy flux. The radial force is $F_r=\frac12\partial_rH$ (regular part, at fixed $k$), and changes under $\xi$ by $\frac12(u^t)^2\xi^r\partial_r^2(k\cdot k)$. Because of the free multiple of $\mathcal L_\omega g$ (for retarded fields: because of the linear growth), $F_r$ in the Lorenz gauge needs a convention in the $m=0$ mode. I use the two conventions for which tables have been published: the field of Corollary 10 [not included] (arXiv:2611.03888, all spins) and, for $a=0$, the $t\to-t$ symmetric field with unperturbed hole (arXiv:1012.5860).

*[Omitted from this document: lines 1042–1052 of the run's `solution.md`, that is, Section 6.6: Proposition 6 (the usual form LG of the Lorenz-gauge equations leaves the hole with a wrong mass) and its discussion. Not claimed here; its proof is in the run's supplement, which is not included.]*
## 7. The numerical scheme

### 7.1 Unknowns
For each azimuthal number $m$ the ten components with respect to $dT,dX^\pm,dZ$ are expanded in *scalar* harmonics,
$$h_{AB}=x\sum_\ell u^{AB}_\ell(\tau,x)\,\Theta^{|\mu|}_\ell(\theta)\,e^{i\mu\tilde\varphi},\qquad \mu=m-s_A-s_B,\quad s_\pm=\pm1,\ s_T=s_Z=0 .\tag{7.1}$$
Cartesian-type components make every coefficient automatically regular on the axis. For equatorial orbits only fields even under $Z\to-Z$ are kept, which halves the number of channels.
Multiplying the field equation by $-2\Sigma/x$ and projecting gives, for the coefficient vector $u$,
$$M_0\,\partial_\tau^2u+M_1\,\partial_\tau u+M_2\,u=F(\tau),\tag{7.2}$$
with coefficient functions obtained from closed-form Taylor jets of the metric in the chart (1.3) (`jets.py`, `coeffs.py`), in extended precision, and Gauss-Legendre quadrature in $\cos\theta$. Channels with different $\ell$ couple through $a$ and through the lower-order terms.
For comparison the same code also discretises the Lorenz-gauge operator in the forms LG and LGc of Sec. 6.1.

### 7.2 Three discretisation instabilities (not gauge effects) and their cure
They appear in the spectra of (7.2) as eigenvalues with positive real part that do not go away with radial resolution. The first two occur in every gauge, also for $a=0$; the third needs a rapidly spinning hole. All three are easily mistaken for gauge or constraint instabilities.

1. **Angular truncation.** If every component is cut at the same $\ell\le\ell_{\max}$, the multiplets of *total* angular momentum $J$ ($\vec J=\vec L+\vec S$, $\vec S$ acting on the tensor indices) at the edge are incomplete. This produces growing modes localised at the photon sphere, e.g. $\lambda=+0.073-1.895i$ (HCG, $a=0.6$, $m=5$, $\ell_{\max}=8$) and $\lambda=+0.063+2.131i$ (LG, $a=0$, $m=5$, $\ell_{\max}=11$).
   *Cure:* keep complete multiplets $J\le J_{\max}$ ($J^2$ is block diagonal in $\ell$; `discretize.total_j`). The resolved modes then decay on the grids used here, except for those of item 3 (Tables 1a, 1b of the supplement [not included]).
2. **Radial matching at the particle.** Eliminating the interface values by imposing continuity of $u_x$ (plus the jump) in strong form at collocation nodes gives spurious growing grid modes next to the interface ($\lambda\approx6.6\pm65i$, growing with $N$).
   *Cure:* Legendre-Gauss-Lobatto elements coupled in weak form: the interface node satisfies the quadrature-weighted mean of the two one-sided equations plus the flux jump. The $\delta$-function source is then exactly the load of the interface node; it is not smeared.
   A few per cent of the eigenvalues still have positive real parts in the weak form. They are unresolved grid modes: in the five cases examined they have $|{\rm Im}\,\lambda|\ge55$ and ${\rm Re}\,\lambda\le0.16$ in the HCG, and $|{\rm Im}\,\lambda|\ge36$ and ${\rm Re}\,\lambda\le0.33$ for LG at $a=0$. The L-stable time step damps them: the largest modulus of
   its stability function over the *complete* spectrum, zero modes excluded, is $0.91$-$0.98$ in these five cases, which have the radial grid of the production runs, but only $m\le5$, $J\le8$ and steps between $0.9M$ and $4.6M$ (`spectra.py step`). The step must not be too short for this: close to the innermost stable orbit, where $m\Omega$ is large and the elements next to the particle are narrow, such modes grew until the step was bounded from below (Sec. S8 [not included]).
3. **Edge of the angular truncation at high spin.** For $a\ne0$ total angular momentum is not conserved, and the truncation cuts the coupling of the last multiplets to the omitted ones. At $a=0.9M$ quasi-normal modes with $J\approx J_{\max}$ and large $m$ then grow, e.g. $\lambda M=+0.080-12.54i$ for $m=34$, $J_{\max}=40$. The continuous equations have no growing mode (Theorem 1), so this is an artefact. The rate does not depend on the radial resolution and falls only slowly with $J_{\max}$ (Table 1b of the supplement [not included]). At $\lvert a\rvert=0.8M$ the same modes are nearly neutral: for $J\le30$ two of them grow, with rates $0.0002/M$ ($m=21$) and $0.0034/M$ ($m=23$). A sponge in $\ell$, or a gradual reduction of the couplings over the last few multiplets, did not help: the growing modes only moved to lower $\ell$.
   *Cure:* a lower bound on the time step, $\Delta\tau\ge24M/J_{\max}$. The frequency of these modes is about $0.3J_{\max}/M$, far above the frequency $m\Omega$ of the driven field. The L-stable step damps them, while the driven field, with $m\Omega\,\Delta\tau\le0.9$, is still integrated to about $10^{-9}$. With the step $0.2/(m\Omega)$ the $m=34$ field at $a=0.9M$ drifts by $3\cdot10^{-7}$ per $100M$ after $480M$; with the bound it is constant to $10^{-14}$ up to $3000M$ (`edge_runs.txt`). The bound was used for $a=0.9M$, $m\ge18$. The runs with $\lvert a\rvert=0.8M$, and those with $m\le17$ at $a=0.9M$, were made without it. Where one of their modes can grow they end after $500M$ to $600M$, and nothing of it is visible (Sec. S5 [not included]); longer runs would need the bound.

The three instabilities at a glance:

| | depends on | found by | remedy |
|---|---|---|---|
| 1. truncation at fixed $\ell$ | choice of the angular basis | `spectra.py instabilities` | complete multiplets of $J$ |
| 2. unresolved radial grid modes, $\lvert{\rm Im}\,\lambda\rvert\gtrsim20/M$ | radial grid, $r_0$, $m$ | `spectra.py grid a r0 m J` | elements coupled in weak form; what is left is damped by the time step, near the innermost stable orbit only if it exceeds $0.21M$ (Table 1c of the supplement [not included]); the runs use at least $0.3M$ there |
| 3. edge of the truncation in $J$, $\lvert{\rm Im}\,\lambda\rvert\approx0.3J_{\max}/M$ | $a$, $m$, $J_{\max}$; not on $r_0$ | `spectra.py edge a m J` | $\Delta\tau\ge24M/J_{\max}$ from $\lvert a\rvert\approx0.8M$ on |

### 7.3 Radial grid, time integration, solver
Four elements with edges $r_0/r\in\{0,0.45,1,1.95,r_0/r_+\}$ (for orbits with $r_0\le2.5\,r_+$ $\sqrt{r_0/r_+}$ in place of $1.95$) and polynomial degrees $16,22,24,26$ (for $m=0$ six elements, refined towards $\mathscr I^+$). There is no boundary condition, no artificial dissipation and no filter, but stability relies on the damping of the L-stable integrator for unresolved modes (Sec. 7.2).
Time integration uses the $s$-stage Radau IIA method: L-stable, order $2s-1$. Its stage equations decouple into $s$ shifted systems $M_0\lambda^2+M_1\lambda+M_2$, which are factorised once by exact static condensation onto the interface nodes (`blocksolve.py`).
The production runs use $s=5$ (order 9) with $m\Omega\,\Delta\tau=0.2$, for $a=0.9M$ and $m\ge18$ with $\Delta\tau=24M/J_{\max}=0.6M$ (Sec. 7.2); for $m=0$, $s=3$ with a step that is doubled as the solution relaxes.
The switch-on is $\chi=\frac12[1+{\rm erf}((\tau-6w)/w)]$ with $m\Omega w=9.5$; for $m=0$ $w=30M$.

The *same* matrices with $\lambda=-im\Omega$ (or $\lambda=0$ with a regularity row at $x=0$ for $\ell=0$, and a border for the two-dimensional kernel $\{\delta M,\delta a\}$) give the periodic or stationary solution directly. This "frequency-domain" solution serves as the discrete limit that the evolution must reach.

### 7.4 Moving sources and effective sources
*[Omitted from this document: lines 1093–1105 of the run's `solution.md`, that is, the first part of Section 7.4: the delta source inside an element and the moving puncture (7.3)-(7.5) for eccentric and inclined orbits. Those orbits are not part of the numerical evidence claimed here.]*
For *circular* orbits a puncture version is included as well (`puncture.py`): with $h^{\rm P}_\ell=\chi e^{-im\Omega\tau}J_\ell\,(x-x_0)\Theta(x-x_0)W(x)$, where $J_\ell$ is the jump of $u_x$ and $W$ a $C^\infty$ window, the residual field $h^{\rm R}=h-h^{\rm P}$ obeys the same equations with a source that contains no $\delta$ function.

In both versions $h^{\rm P}$ is compactly supported in $r$ and (quasi-)periodic after the switch-on, so $h^{\rm R}$ has the *same* secular amplitudes as $h$ (Theorem 3 applies to $h$). The statements on growth do not depend on how the singular part of the source is treated.

### 7.5 Regularisation
$H=(u^t)^2h_{ab}k^ak^b$ is re-expanded in scalar harmonics at the particle. With the Killing extension of $k$ the singular field is $H^S=2\mu/\rho$, so the $\ell$-modes approach the constant
$B=\frac{4\mu}{\pi\sqrt{A}}K\!\left(1-\frac{g_{\varphi\varphi}+u_\varphi^2}{A}\right)$, $A=r_0^2$ ($K$ with parameter $m=k^2$), and $H^R=\sum_\ell(H_\ell-B)$; the sum beyond $\ell=J_{\max}-6$ is done with a fit to the standard terms $[(2\ell-1)(2\ell+3)]^{-1},\dots$ whose sums over $\ell\ge0$ vanish. On inclined orbits (Sec. 8.9 [not included]) I use instead the $\ell$-modes of $h_{AB}U^AU^B$, where the harmonic-chart components $U^A$ of the four-velocity are held constant over the sphere through the particle. Since the evolved functions are the scalar-harmonic modes of $h_{AB}$, nothing has to be re-expanded. The singular field is again $2\mu/\rho$ in leading order, and the constant is
$B=\frac\mu\pi\int_0^{2\pi}\left(P_{\theta\theta}\cos^2\alpha+2P_{\theta\varphi}\frac{\cos\alpha\sin\alpha}{\sin\theta_p}+P_{\varphi\varphi}\frac{\sin^2\alpha}{\sin^2\theta_p}\right)^{-1/2}d\alpha$, $P_{ab}=g_{ab}+u_au_b$, which for an equatorial orbit is the one above. For $a=0$ each of these $\ell$-modes, summed over $m$, is independent of the inclination.
For $F_r$, $\partial_rH$ is averaged over the two sides and the constant is
$B'=-\frac1{2\pi}\int_0^{2\pi}\frac{Q}{S_0^{3/2}}d\beta$ with $S_0$ the quadratic and $Q$ the $\partial_r$ of the cubic part of $\rho^2$ (`selfforce.py`).
Six fits are made: 3, 4 and 5 terms from $\ell=8$, 4 terms from $\ell=10$, 4 terms from $\ell=8$ without the last two $\ell$, and 5 terms from $\ell=6$. Table 3 shows the second and the third; Sec. 8.7 gives the range of the first four for the radial force and Secs. 8.8 and 8.9 [not included] that of the first five. Their spread is my error estimate. In a gauge with a driver the tail needs additional terms for odd $\ell$ (Sec. 8.11 [not included]).

*[Omitted from this document: lines 1118–1128 of the run's `solution.md`, that is, Section 7.6, the recipe for an existing Lorenz-gauge code (most of it concerns the gauge drivers of Section 5.3). Part I, I.1, gives the part that concerns the claimed construction.]*
## 8. Results

The scripts named in brackets print the numbers; the saved outputs are in `data/out/`. Where a number comes from an extra run that is not stored, its parameters are given. $M=\mu=1$. Unless stated otherwise the orbit is circular and equatorial with $r_0=8M$ (Secs. 8.2-8.7). Eccentric and inclined orbits follow in Secs. 8.8 and 8.9 [not included].
$|h|$ denotes the largest coefficient $|u^{AB}_\ell(\tau,x)|$ of (7.1) over all channels and radii (that is, of $r\,h_{AB}$).

### 8.1 Algebra and operators
* **Structural identities** (`check_identities.py`). Propositions 1-3, the trace-reversed equation (2.2'), the harmonic-chart property, Ricci flatness, and the statement that $\partial_Mg|_X$, $\partial_ag|_X$, translations and boosts solve $\delta R=0$, $\Upsilon=0$, and the two identities for conformal factors and dilations in the proof of Lemma 12 were evaluated in 40-digit arithmetic with random polynomial fields at five points of Kerr spacetimes with $a/M=0,\ 0.6,\ 0.95,\ 0.998$ and $(M,a)=(1.3,-0.8)$. All residuals are below $2\cdot10^{-22}$, for terms of order $0.03$ or larger.
* **Closed forms** (`check_closed_forms.py`), exact computer algebra for all $|a|<M$: harmonic functions and horizon conditions (C1, C2), static scalar waves (C3), horizon means (6.3) (C4), the flux constant $11/3$ (C5), commutators (C6), the closed forms of Theorem 9 [not included] (C7), Lemma 4 and Corollary 10 [not included] (C8), the bounded example with coefficients $O(1/r)$ of Remark 2 after Theorem 4 [not included] (C9), the identities in the proof that $c>0$ (C10). All pass.
* **Operator tables** agree with an independent evaluation of $E_{ab}$, LG and LGc from generic Taylor jets to $3\cdot10^{-18}$ (`test_coeffs.py`). The discretised operator annihilates the seven exact solutions up to truncation error (`test_discrete.py`). The charges of $\partial_Mg|_X$ and $\partial_ag|_X$ are $(1,a)$ and $(0,M)$ on every sphere to $10^{-13}$ (`test_charges.py`). $\Upsilon^{\rm L}[\mathcal L_\xi g]=\Box\xi$, $\Upsilon^{\rm L}=H$ on the zero modes and $\Box\omega=0$ hold discretely (`test_maps.py`).
* **Two steps of the proofs.** The five identities used in the proof of Proposition 6 [not included] hold in 60-digit arithmetic for $a/M=0,\,0.6,\,-0.8,\,0.95$ with deviations of at most $2\cdot10^{-25}$ (`check_mass_defect.py`). For the logarithm in the proof of Proposition 5 (`test_log_tail.py`), $\sup\lvert\Box\psi_0\rvert\,\tau^{5/4}r^{5/2}=18.2,\,18.7,\,25.1$ for $a/M=0,\,0.6,\,0.95$ (over $1\le\tau/M\le10^8$, $1\le r/r_+\le10^{10}$); and in an evolution of the scalar equation with the static source $r^{-3}$, switched on at $a=0$, $\ell=0$, the quantity $-\tau(\psi-z)/2s$ tends to $1$ as it should: $0.99935,\,0.99784,\,0.99234$ at $r=2M,5M,20M$ and $\tau=3200M$.

### 8.2 Stability of the discretised evolution
The eigenvalues $\lambda$ of the discretised operator ($u\sim e^{\lambda\tau}$) were computed by shift-invert Arnoldi iterations with a dense set of shifts along the photon-sphere frequencies of all multiplets (`spectra.py`). All cases (Tables 1a-1c [not included]) and the details are in Sec. S5 of the supplement [not included].

**Small grids** ($m=1,2,5,10$, $J\le11$ to $18$, $\lvert a\rvert\le0.8M$; HCG, LG and LGc). Apart from the zero modes every resolved mode decays. For $a=0$ and $m=1,2$ the rightmost eigenvalue is the least damped quadrupole quasi-normal mode, $\lambda M=-0.0890+0.374i$.

**Grids of the production runs** (Table 1b [not included]). At $a=0$ and $0.6M$ no resolved mode grows ($m\le24$, $J\le30$). At $0.8M$ one mode grows for $m=21$ and one for $m=23$, at most at the rate $0.0034/M$, and at $0.9M$ one to three modes for every $m\ge14$ that was examined, at most at $0.08/M$ ($J\le40$): the third instability of Sec. 7.2. Where the lower bound on the time step was used, the integrator damps all modes, at a rate of at least $0.05/M$; the other runs are too short for the growth to become visible.

**Unresolved radial grid modes** with ${\rm Re}\,\lambda>0$ exist on every grid (second item of Sec. 7.2). In five searches, one of them close to the innermost stable orbit, the time step of the runs damps all that were found; close to the innermost stable orbit this needs a step above $0.21M$, and the runs use at least $0.3M$ (Table 1c [not included]). For three small configurations a bound for the growth rate of all modes of the fully discrete equations is proved in Sec. S18 (Proposition 9 [not included]).

**Truncation of the zero modes.** At $m=1$ the translation-boost pair is an exact Jordan block in the continuum. The angular truncation splits it into $\pm\lambda(J)$ with $\lambda\to0$ exponentially (`pair_splitting.py`, Sec. S5 [not included]), so an $m=1$ evolution over a time $T$ needs $\lambda(J)T\ll1$. This is a resolution requirement, not a gauge instability; it gets harder as $|a|\to M$. At $m=0$ the three gauges differ. Arbitrary data do not grow in the HCG, grow linearly in LGc and quadratically in LG (Sec. 8.3). So the eigenvalue zero has Jordan chains of the lengths 1, 2 and 3, and a generic truncation error of size $\epsilon$ moves it by an amount of order $\epsilon$, $\epsilon^{1/2}$ and $\epsilon^{1/3}$ (with a different $\epsilon$ in each gauge): at $a=0.6M$, $J\le8$ by $1.4\cdot10^{-6}$, $2.0\cdot10^{-5}$ and $4.5\cdot10^{-3}/M$ (Sec. S5 [not included]). In the usual form of the Lorenz-gauge equations a small truncation error is therefore enough for a visible exponential growth. For a generic error it cannot be avoided: of the three cube roots of a number, whatever its phase, one has a real part of at least half the modulus. (A discretisation that conserves the charges exactly would not be generic in this sense.) Sec. 8.12 [not included] shows an example.

**Time step.** At fixed spatial resolution the evolved field agrees with the periodic solution of the same discrete equations to $4\cdot10^{-14}$ ($m=2$) and $6\cdot10^{-14}$ ($m=5$) in $H$ with the production step, and the error falls with the order of the method (`test_timestep.py`).

### 8.3 m = 0: no growth
**Table 2.** $m=0$ evolution from zero data, HCG, $J=30$, up to $\tau=1.03\cdot10^5M$ (`run_m0.py`, `assemble_td.py`).

| $a/M$ | $r_0/M$ | $\lvert h\rvert$ at $2.4\cdot10^4M$ | at $1.03\cdot10^5M$ | $\lvert\xi\rvert$ at the end | $\delta J_H$ from the evolution | $\delta J_H$, closed form (4.9) | $\max_\ell\lvert H^{\rm TD}_\ell-H^{\rm FD}_\ell\rvert$ |
|---|---|---|---|---|---|---|---|
| $0$ | 8 | 3.693287 | 3.693287 | $4.586\cdot10^4$ | $-2\cdot10^{-12}$ | $0$ | $1.5\cdot10^{-12}$ |
| $0.6$ | 8 | 3.669982 | 3.669982 | $4.086\cdot10^4$ | $-5.7474213\cdot10^{-4}$ | $-5.7474210\cdot10^{-4}$ | $2.2\cdot10^{-11}$ |
| $-0.6$ | 8 | 3.700642 | 3.700642 | $5.213\cdot10^4$ | $+5.9314306\cdot10^{-4}$ | $+5.9314301\cdot10^{-4}$ | $3.3\cdot10^{-11}$ |
| $0.8$ | 8 | 3.658434 | 3.658434 | $3.943\cdot10^4$ | $-6.7296265\cdot10^{-4}$ | $-6.7296296\cdot10^{-4}$ | $1.4\cdot10^{-11}$ |
| $-0.8$ | 8 | 3.699820 | 3.699820 | $5.455\cdot10^4$ | $+7.0400184\cdot10^{-4}$ | $+7.0400237\cdot10^{-4}$ | $9.6\cdot10^{-11}$ |
| $0.6$ | 6 | 4.082244 | 4.082244 | $5.653\cdot10^4$ | $-2.20865479\cdot10^{-3}$ | $-2.20865478\cdot10^{-3}$ | $8.9\cdot10^{-12}$ |
| $0.9$ ($J=40$) | 8 | 4.123293 | 4.123298 | $3.876\cdot10^4$ | $-6.7428898\cdot10^{-4}$ | $-6.7426631\cdot10^{-4}$ | $2.0\cdot10^{-9}$ |

($\delta J_H$ from the evolution is read off at $2.4\cdot10^4M$ on the sphere $r=r_+$; at $1.03\cdot10^5M$ it differs by at most $2\cdot10^{-9}$ for $\lvert a\rvert\le0.8M$.)

For $\lvert a\rvert\le0.8M$ the field $h$ is constant to all digits shown over the last $8\cdot10^4M$. For $a=0.9M$ the last digit moves, and $\delta J_H$ drifts by $-1\cdot10^{-12}$ per $M$. The drift comes from the angular truncation: in test runs it is $-8.7\cdot10^{-8}$, $-2.2\cdot10^{-9}$, $-4.0\cdot10^{-11}$ and $-1.1\cdot10^{-12}$ per $M$ for $J\le22,26,30,34$ (`charge_drift.py`). It does not fall further at $J=40$; I did not trace the origin of this floor. For $\lvert a\rvert\le0.8M$ the drift is at most $2.0\cdot10^{-14}$ per $M$. The hole's mass change is at most $1.4\cdot10^{-10}$ in all runs (Theorem 3: zero). The gauge vector $\xi$, which carries the Lorenz-gauge growth, increases linearly to between $3.9\cdot10^4$ and $5.7\cdot10^4$.

**Stress test** (`stress.py`): source-free evolution of random data that violate the constraints, $a=0.6$, $J=14$. The table gives $|h|$.

| | $500M$ | $1000M$ | $2000M$ | $4000M$ |
|---|---|---|---|---|
| $m=0$, HCG | 7.427 | 7.427 | 7.427 | 7.427 |
| $m=0$, plain Lorenz (LG) | $8.7\cdot10^6$ | $3.6\cdot10^7$ | $1.5\cdot10^8$ | $6.1\cdot10^8$ |
| $m=0$, LGc | $2.0\cdot10^3$ | $4.1\cdot10^3$ | $8.4\cdot10^3$ | $1.7\cdot10^4$ |
| $m=1$, HCG | $2.5\cdot10^3$ | $5.2\cdot10^3$ | $1.07\cdot10^4$ | $2.2\cdot10^4$ |
| $m=1$, LG | $5.2\cdot10^3$ | $1.05\cdot10^4$ | $2.1\cdot10^4$ | $4.2\cdot10^4$ |
| $m=2$, HCG | $2.5\cdot10^{-5}$ | $6.2\cdot10^{-6}$ | $1.8\cdot10^{-6}$ | $5.6\cdot10^{-7}$ |

In the HCG the $m=0$ field settles to a constant (a perturbation of the hole's mass and spin). In plain Lorenz gauge it grows quadratically: each doubling of the time multiplies it by $4.2$, $4.1$, $4.05$. (At $J=10$ the last factor is $7.1$, because the angular truncation splits the block of zero modes, see Sec. 8.2.) In LGc, where the constraints are scalar waves but the gauge vectors are not, the growth is linear. The $m=1$ growth is linear in every gauge, as it must be: random data carry momentum.

*[Omitted from this document: lines 1183–1192 of the run's `solution.md`, that is, Figure 1 and its caption (the $m=0$ rows of the stress-test table as functions of time), and the paragraph "Constraint violation" with its list (the decay of the violation in the evolutions). The image file is not included; Part I, I.3, gives the part of the paragraph that concerns high spin.]*

### 8.4 m = 1: closed-form growth and its removal
**The final state is predicted correctly** (`test_final_state.py`). After a fast switch-on ($w=10M$, a small fraction of the orbital period of about $140M$) the field grows linearly. The difference between $h$ and the closed-form final state (4.11), nothing fitted, is:

| $a/M$, $r_0/M$, $J$ | $\lvert h-h_{\rm per}\rvert$ at $3000M$ | minus closed form | relative |
|---|---|---|---|
| $0$, 8, 14 | $6.33\cdot10^3$ | $1.1\cdot10^{-2}$ | $1.7\cdot10^{-6}$ |
| $0.6$, 8, 14 | $9.53\cdot10^3$ | $7.2\cdot10^{-3}$ | $7.6\cdot10^{-7}$ |
| $0.6$, 12, 14 ($w=15M$) | $7.87\cdot10^3$ (at $3330M$) | $1.1\cdot10^{-2}$ | $1.4\cdot10^{-6}$ |
| $-0.8$, 8, 24 | $2.51\cdot10^4$ | $4.2\cdot10^{-2}$ | $1.7\cdot10^{-6}$ |

The remainder decays, roughly like $1/\tau$, until it reaches the truncation error. Without the offset term $\frac{11}3M\beta^-$, which comes from the flux at null infinity, the comparison fails at the level $|\frac{11}{3}\beta^-|\approx1.6$, i.e. by two orders of magnitude more than the remainder above.

**Three cures** ($a=0.6$, $w=10M$; `cures_m1.py`, $J=14$; row (ii): `test_final_state.py`; row (iii): `projection.py`, $J=12$). $|h-h_{\rm per}|$, with $|h_{\rm per}|=52.4$ (HCG) and $13.9$ (LG):

| | $1000M$ | $2000M$ | $4000M$ |
|---|---|---|---|
| HCG, plain switch-on | $3.0\cdot10^3$ | $6.3\cdot10^3$ | $1.3\cdot10^4$ |
| HCG, (i) momentum-free switch-on (5.1) | $2.0\cdot10^{-4}$ | $7.8\cdot10^{-6}$ | $2.5\cdot10^{-5}$ |
| HCG, (ii) closed form subtracted | $5.1\cdot10^{-2}$ | $1.8\cdot10^{-2}$ | $7\cdot10^{-3}$ ($3000M$) |
| HCG, (iii) one projection at $400M$ | $4.1\cdot10^{-2}$ | $1.4\cdot10^{-2}$ | $1.9\cdot10^{-3}$ |
| LG, plain switch-on | $6.7\cdot10^2$ | $1.4\cdot10^3$ | $2.8\cdot10^3$ |
| LG, (i) momentum-free switch-on | $5.5\cdot10^{-6}$ | $1.1\cdot10^{-6}$ | $2.4\cdot10^{-6}$ |
| LG, (iii) one projection at $400M$ | $6.5\cdot10^{-3}$ | $6.0\cdot10^{-3}$ | $5.5\cdot10^{-3}$ |
| HCG, random constraint-violating data + particle | $3.1\cdot10^4$ | $6.3\cdot10^4$ | $1.3\cdot10^5$ |
| the same, (iii) one projection at $400M$ | $3.7\cdot10^{-1}$ | $1.3\cdot10^{-1}$ | $1.8\cdot10^{-2}$ |

The momentum-free switch-on reduces the growth rate by a factor $3\cdot10^{-9}$ (HCG) and $1\cdot10^{-9}$ (LG). The slow rise that remains after $2000M$ is angular truncation (Sec. 8.2): at $4000M$ it is 56 times larger for $J=12$ than for $J=14$. After the projection no growth is left in either gauge. In the Lorenz gauge the small remainder is set by round-off: at $J=12$ the translation-boost pair of this gauge has eigenvalues of modulus $7\cdot10^{-6}/M$ to $1.1\cdot10^{-5}/M$ with a phase that differs from run to run. This is the splitting of a double eigenvalue by round-off, and the computed null vectors inherit an error of the same order.

*[Omitted from this document: lines 1222–1224 of the run's `solution.md`, that is, Figure 2 and its caption ($m=1$: plain switch-on, one projection, momentum-free switch-on). The image file is not included.]*

In the projection the discrete dual vectors return $-d^-=-13.9146+31.3790i$ and $-\beta^-=0.26172-0.36556i$; the closed form gives $-13.9133+31.3773i$ and $0.26172-0.36556i$. The part of the amplitudes that belongs to the particle's own periodic field is computed from the source alone, $(\Lambda+i\Omega)^{-1}Y\cdot\hat F$ (Sec. 5.2(iii)); it agrees with the value from a separate solution for that field to $1\cdot10^{-6}$ (HCG) and $2\cdot10^{-8}$ (LG).

*[Omitted from this document: lines 1228–1233 of the run's `solution.md`, that is, the list "Further tests" (single pulses, the balance law of Lemma 12 on eccentric and inclined orbits, resonant orbits), whose tables are in the run's supplement. These tests are not part of the evidence claimed here.]*
### 8.5 Recovery of the Lorenz-gauge field
`run_lg.py` evolves $(h,\xi)$ and, separately, the Lorenz-gauge equations (LGc) with the same source ($w=30M$, $a=0.6$), and compares $h+\mathcal L_\xi g$ with the direct solution at $1000M$:

| $J$ | 10 | 14 | 18 | 22 |
|---|---|---|---|---|
| $m=0$: $\lvert h+\mathcal L_\xi g-h^{\rm L}\rvert/\lvert h^{\rm L}\rvert$ | $4.9\cdot10^{-7}$ | $1.7\cdot10^{-10}$ | $1.4\cdot10^{-10}$ | $4.1\cdot10^{-10}$ |
| $m=1$ | $4.4\cdot10^{-4}$ | $1.7\cdot10^{-7}$ | $3.1\cdot10^{-10}$ | $7.2\cdot10^{-10}$ |

The difference converges exponentially in $J$ down to the time-stepping error. At this time the Lorenz-gauge field itself is of order $5\cdot10^2$ ($m=1$) and still growing. So the recovery is exact in the sense of Theorem 5, including the growing parts.

*[Omitted from this document: lines 1244–1245 of the run's `solution.md`, that is, the paragraph "From the gauge of Theorem 11" (recovery of the Lorenz-gauge field from a run with a gauge driver). The drivers are not claimed here.]*
### 8.6 The m = 0 Lorenz-gauge field
The tables that belong to this section are in Sec. S7 of the supplement [not included].

**The growth rate from the stationary problem.** `lorenz_static.py` solves $\Box\xi=-H[h]$ for the stationary $h$ with the ansatz $\xi=b\,\tau\omega+\ldots$ and determines $b$ from solvability. It never uses (6.4). For seven circular orbits ($a/M=0,\pm0.6,\pm0.8$, $r_0=6M$ to $10M$) $b$ agrees with $2\,\Omega L$ to between $4\cdot10^{-13}$ and $4\cdot10^{-9}$, e.g. $0.281744586256$ against $0.281744586263$ for $a=0.6M$, $r_0=8M$. For four eccentric orbits, one of them inclined, with the source averaged over the orbit, it agrees with (6.4) to a relative accuracy of $1.0\cdot10^{-8}$ or better. For $a=0$ the static field equals the monopole of Dolan and Barack: $\partial_rH(J{=}0)=-0.012646658292$ in both cases (`test_monopole.py`).

**The growth in the time domain (Theorem 6(d)).** `xi_growth.py` compares the gauge vector of the $m=0$ evolutions of Table 2 with (6.4'), where $c$ is taken from (6.4). At $\tau=1.03\cdot10^5M$ the largest deviation $\lvert\partial_\tau\xi-c\,\omega\rvert$ for $r\le100M$, over all components, is $1.1\cdot10^{-11}$ of the largest $\lvert c\,\omega\rvert$ for $a=0$ and $2\cdot10^{-11}$ to $4\cdot10^{-10}$ for the other six orbits. At the particle $\lvert\xi\rvert$ reaches $4.6\cdot10^4$ ($a=0$), but $\xi-c\,\tau\,\omega$ stays at $86.4545$ to within $10^{-4}$ over the last $7.7\cdot10^4M$; for the other orbits the remainder ($73$ to $104$) is constant to the same accuracy. This is the field $\xi_{\rm qp}$ of Theorem 6(d), which is stationary here. $\lvert\partial_\tau\xi-c\,\omega\rvert$ at the particle falls with the local exponents $-2.8,-2.3,-2.15,-2.0$ to $-2.1$ between $500M$ and $8000M$, for all seven orbits; six of them keep the exponent $-2.05$ up to $16000M$, and for $r_0=6M$ the outer grid no longer resolves the power law after $8000M$. So the limit in (6.4') is approached like $1/\tau$; proved is $\tau^{-1/5}$.
On two eccentric orbits and on one inclined orbit with commensurable frequencies, $2\Omega_\theta=3\Omega_r$, with two different phases of the polar motion (evolved from zero data to $6000M$, `growth_generic.py`) $\xi(\tau)-\xi(\tau-P)$ approaches $c\,P\,\omega$, where $P$ is the period of the source and $c$ is taken from (6.4): the largest deviation at $r=3M$, relative to the largest $\lvert c\,P\,\omega\rvert$, falls from at most $2.6\cdot10^{-5}$ at $1500M$ to at most $1.3\cdot10^{-6}$ at $6000M$. What is left after subtraction of $c\,\tau\,\omega$ stays bounded.

**The evolved field without its growth (Corollary 12).** `lorenz_force.py` can take $h$ and $\xi$ from the last time step of these runs instead of the static problem (argument `td`). There $\lvert\xi\rvert$ has reached $3.9\cdot10^4$ to $5.7\cdot10^4$. The program reads the growth rate off $\partial_\tau\xi$ and adds the homogeneous solution contained in (6.4c). The result is the stationary field of Corollary 10 [not included] up to the effect of the switch-on:

* $\xi-c\,\tau\,\omega$ agrees with the solution of the static problem, up to a multiple of $\omega$, for $r\le100M$; the difference is $2\cdot10^{-3}$ to $1.1\cdot10^{-2}$, that is $2\cdot10^{-5}$ to $1.5\cdot10^{-4}$ of the field;
* $\delta M_H$ comes out as $-\mu\Omega L$ to $6\cdot10^{-11}$, and $\delta J_H$ as the value (6.8) [not included] minus the closed-form spin change (4.9) of the switch-on to $3\cdot10^{-9}$ ($7\cdot10^{-8}$ at $a=0.9M$);
* the rates of growth that belong to $k_M$ and $k_J$ are $2$ and $0$ to $1.3\cdot10^{-10}$;
* the radial self-force changes by at most $1.2\cdot10^{-9}$ (relative) if the evolved $m=0$ field is replaced by the static one.

For $a=0$, `lorenz_force_a0.py` does the same with (6.4a). The free multiple of $\mathcal L_\omega g$ is fixed by the condition that the mean of $h_{ab}$, contracted twice with the generator of the horizon, vanishes over the horizon, as it does for the $t\to-t$ symmetric field of arXiv:1012.5860 (Sec. 6.5). Its $m=0$ field, $\ell=0$ part included, then comes from the evolution alone, and at $r_0=8M$, $J\le30$ the force agrees with the one from the periodic solutions and the closed-form monopole of Dolan and Barack to $1\cdot10^{-9}$ in relative terms. So the comparisons of Sec. 8.7 marked "time domain" use evolved fields for every $m$.

For the inclined eccentric orbit of Sec. 8.9 [not included] the coefficient of $\omega$ in $\xi$ grows at the rate $0.215629$; (6.4) gives $0.215627$.
As a check of $c>0$ (Theorem 6(a)) in the case that needs the longest argument, `growth_sign.py` evaluates (6.4) for $2\cdot10^5$ random bound orbits with $0<a/M<0.999$, $e<0.95$ and inclinations between $90^\circ$ and $180^\circ$: $c$ is positive for all of them, and $c/[2\mu(1-\mathcal E)]$ lies between $2.003$ and $6.74$ (Newtonian value: $2$).

*[Omitted from this document: lines 1266–1269 of the run's `solution.md`, that is, the paragraphs on Proposition 6 (hole mass in the form LG) and on Theorem 9 and Corollary 10 (reflection-symmetric static fields). Not claimed here.]*
### 8.7 Physical response: comparison with frequency-domain and published results
**Table 3.** Complete time-domain mode sums ($J=30$, $m=0,\dots,24$; for $a=0.9M$ $J=40$, $m=0,\dots,34$), `assemble_td.py` and `scri_flux.py`. The closed-form contributions $\delta J_H$ ($m=0$) and of the recoil left by the finite switch-on width ($m=1$; $|\beta|\sim10^{-10}$, contribution $4\cdot10^{-9}$-$8\cdot10^{-9}$ to $H$) are removed; nothing is fitted except the large-$\ell$ tail.

| $a/M$ | $r_0/M$ | $\Delta z$, time domain (4- and 5-term tail) | $\Delta z$, published | rel. difference | $\dot E_\infty$ at $\mathscr I^+$, rel. to `pybhpt` | $\dot E_H$, rel. | local $\dot E=F_t/u^t$, rel. |
|---|---|---|---|---|---|---|---|
| $0$ | 8 | 0.11107484011 / 0.11107484309 | 0.11107483971(3) | $+3.6\cdot10^{-9}$ / $+3.0\cdot10^{-8}$ | $+4.3\cdot10^{-11}$ | $+8\cdot10^{-6}$ | $+5.2\cdot10^{-9}$ |
| $0.6$ | 8 | 0.09980690505 / 0.09980690398 | 0.09980690304(3) | $+2.0\cdot10^{-8}$ / $+9.4\cdot10^{-9}$ | $+7.1\cdot10^{-11}$ | $-1\cdot10^{-5}$ | $+2.0\cdot10^{-8}$ |
| $-0.6$ | 8 | 0.12723225111 / 0.12723224511 | 0.12723224130(3) | $+7.7\cdot10^{-8}$ / $+3.0\cdot10^{-8}$ | $+2.6\cdot10^{-11}$ | $-9\cdot10^{-6}$ | $-1.9\cdot10^{-7}$ |
| $0.8$ | 8 | 0.09691324500 / 0.09691323864 | 0.09691323996(5) | $+5.2\cdot10^{-8}$ / $-1.4\cdot10^{-8}$ | $+7.9\cdot10^{-11}$ | $-2\cdot10^{-5}$ | $+3.7\cdot10^{-8}$ |
| $-0.8$ | 8 | 0.13399018314 / 0.13399013579 | 0.13399014563(4) | $+2.8\cdot10^{-7}$ / $-7.3\cdot10^{-8}$ | $+5.1\cdot10^{-11}$ | $-1\cdot10^{-5}$ | $-3.4\cdot10^{-7}$ |
| $0.6$ | 6 | 0.12096130181 / 0.12096132177 | 0.120961324(57) | $-1.8\cdot10^{-7}$ / $-1.8\cdot10^{-8}$ | $-1.9\cdot10^{-11}$ | $-4\cdot10^{-6}$ | $-7.8\cdot10^{-9}$ |
| $0.9$ | 8 | 0.09560637647 / 0.09560636787 | 0.095606380(44) | $-3.7\cdot10^{-8}$ / $-1.3\cdot10^{-7}$ | $+4.7\cdot10^{-11}$ | $+2\cdot10^{-5}$ | $-2.8\cdot10^{-7}$ |

The published redshifts are those of arXiv:2611.05259 for $r_0=8M$, $\lvert a\rvert\le0.8M$, and of arXiv:2611.03888 otherwise.
The reference fluxes (`reference_flux.py`) are computed with the Teukolsky code `pybhpt` 1.1.1. $\dot E_\infty$ is read off the evolved metric perturbation at $x=0$, from the components tangential to the sphere (Lemma 10 [not included]), and needs no regularisation. $\dot E_H$ is the difference between the work done by the local self-force and $\dot E_\infty$; for $a>0$ it is negative (superradiance) as it should be. The force sum for the local flux is cut at $\ell\le20$. For retrograde orbits this limits its accuracy; at $a=0.9M$ larger $\ell$ would not improve it, because of the time step of the modes $m\ge18$ (Sec. S8 [not included]). For $a=-0.8M$ the radius $r_0=8M$ lies inside the innermost stable orbit ($8.43M$); the source is still a geodesic, and the published values of $\Delta z$ include this case.

**Time domain against the periodic solution of the same discrete equations:** $\max_\ell|H^{\rm TD}_{\ell m}-H^{\rm FD}_{\ell m}|\le1.1\cdot10^{-12}$ for all $m\ge2$ at $\lvert a\rvert\le0.8M$ and for $2\le m\le17$ at $a=0.9M$. For $m=18,\dots,34$ at $a=0.9M$, where the step is larger (Sec. 7.3), it is $2\cdot10^{-11}$ to $1\cdot10^{-9}$. For $m=1$ it is $1.0\cdot10^{-10}$ to $8.9\cdot10^{-10}$ at $\lvert a\rvert\le0.8M$ and $3.3\cdot10^{-9}$ at $a=0.9M$.

Table 3 has the fits with 4 and 5 terms from $\ell=8$. With 3 terms the result is off by $2\cdot10^{-7}$ to $3\cdot10^{-6}$, with 5 terms from $\ell=6$ by up to $8\cdot10^{-6}$, measured against the published values.

**Higher resolution in the frequency domain** ($J=38$, 5-term tail; relative difference to arXiv:2611.05259): $+1.6\cdot10^{-8}$ ($a=0$; $+3.9\cdot10^{-9}$ with 4 terms), $+5.8\cdot10^{-9}$ ($0.6$), $+1.9\cdot10^{-8}$ ($-0.6$), $-1.2\cdot10^{-8}$ ($0.8$), $-3.9\cdot10^{-8}$ ($-0.8$). For $a=0.9M$, $J=44$, the difference to arXiv:2611.03888 is $-3\cdot10^{-10}$ in one run and $1\cdot10^{-8}$ in a repetition: at this spin round-off in the nearly singular $m=1$ problem limits the comparison to about $10^{-8}$. (For the other orbits repeated runs agree to $10^{-9}$.)
The accuracy of $\Delta z$ is limited by the fit of the large-$\ell$ tail, not by the fields.

**Lorenz-gauge radial force** (`lorenz_force.py`). $F^r$ is computed from the harmonic-chart field plus the $\xi^r$ term. Tables of the Lorenz-gauge self-force for $a\ne0$ were published in November 2026 (arXiv:2611.03888, frequency domain, asymptotically flat and horizon-regular completion). With the $m=0$ field of Corollary 10 [not included], which is here the evolved field plus the homogeneous solution (6.4c), so that every mode is an evolved one, the result is

| $a/M$ | $r_0/M$ | $J$ | $F^r/\mu^2$, time domain (5-term tail) | arXiv:2611.03888 | rel. differences for four tail fits |
|---|---|---|---|---|---|
| $0$ | 8 | 30 | $2.7020117\cdot10^{-2}$ | $2.7020117(13)\cdot10^{-2}$ | $-1.4\cdot10^{-8}\dots+7.4\cdot10^{-7}$ |
| $0.6$ | 8 | 30 | $2.3880872\cdot10^{-2}$ | $2.3880872(11)\cdot10^{-2}$ | $-7.2\cdot10^{-9}\dots+7.4\cdot10^{-7}$ |
| $-0.6$ | 8 | 30 | $3.2608413\cdot10^{-2}$ | $3.2608418(16)\cdot10^{-2}$ | $-1.5\cdot10^{-7}\dots+5.9\cdot10^{-7}$ |
| $0.6$ | 6 | 30 | $3.8944279\cdot10^{-2}$ | $3.8944289(44)\cdot10^{-2}$ | $-2.5\cdot10^{-7}\dots+1.6\cdot10^{-6}$ |
| $0.9$ | 8 | 40 | $2.2963101\cdot10^{-2}$ | $2.2963101(10)\cdot10^{-2}$ | $-8.3\cdot10^{-9}\dots+4.5\cdot10^{-7}$ |

The four fits have 3, 4 and 5 terms from $\ell=8$ and 4 terms from $\ell=10$. All 5-term values agree with the published ones within this spread and within the published uncertainty. This comparison is the most direct test of the recovered Lorenz-gauge field on a spinning hole: the harmonic-chart part alone is $3.153913\cdot10^{-2}$ at $a=0.6M$, $r_0=8M$, and a quarter of it is removed by the gauge vector. Sec. S8 [not included] has twelve more cases with periodic solutions of the same equations ($r_0=5M$ to $10M$, spins up to $0.9M$), which agree within the published uncertainty too, the spins $\pm0.8M$, for which no value is published, and the component $F^t$.

For $a=0$ there is an older table, in the $t\to-t$ symmetric gauge with unperturbed hole (Akcay, arXiv:1012.5860). At $r_0=8M$ the evolved field, with the growth of $m=0$ removed by (6.4a), agrees with it to $7\cdot10^{-7}$ for all four tail fits (`lorenz_force_a0.py`, table in Sec. S8 [not included]).

*[Omitted from this document: lines 1307–2008 of the run's `solution.md`, that is, the shift of the innermost stable orbit at the end of Section 8.7; Sections 8.8-8.13 (eccentric and inclined orbits, effective source, the gauge drivers, the second code with finite differences in $(\tau,r,\theta)$); Section 9 (the run's status list); Section 10 (relation to the literature); Section 11 (reproduction); Sections 12-14 (appendices with the proofs of the driver estimates, Lemmas 13-16 and Theorem 14). Not claimed here, or replaced by Part I (I.2, I.5, I.8) and `verify/`.]*