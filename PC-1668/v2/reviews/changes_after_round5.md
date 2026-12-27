# Changes against `solution_as_reviewed_round5.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text.

## Change 1: Theorem A, self-contained: a Kerr horizon collar with a lighter Kerr end of the same angular momentum (from line 5)

**Status: Theorem A is proved here unconditionally.  ... calculations listed in Section 11. Reviewed in [-four-]{+five+} rounds by AI reviewers with fresh context (`reviews/`). No human has checked it.**

## Change 2: 1. Statement (from line 72)

*Idea of the proof.* On a fixed  ... charges with *minus* its Killing energy
and {+*minus* its +}angular [-momentum-]{+momentum, the latter with the sign convention of Section 2.3+} ((5.1) and (2)). So the waves contribute ...  by the negative energy of the waves.

## Change 3: 2.5 Notation used later (for reference) (from line 190)

Symbols with a local meaning: $\kappa_i,\hat\kappa_i$ are  ... $(g,P)$, $(g',P')$ and the variation $(h,p)$ in [-the proofs of -]Lemmas 4.1 and 4.3{+ and their proofs+} are $P$, $P'$ and $p$ the momentum ...  constants; $c_q$ are coefficient functions in A.5.

## Change 4: 9. The Corollary and exterior conditions (from line 644)

*Scope.* The Corollary excludes every $J$ that is determined by the data at [-$S$.-]{+$S$+} [-It-]{+and has the Kerr–Newman value on cross-sections of Kerr–Newman horizons. This is the stricter version of the problem, in which $J$ has to be computed only from the fields induced on $S$ (Physics Commons issue #6270, as described in the problem file). That version also asks that $J$ depend continuously on these fields; the Corollary does not use this. The Corollary+} does not exclude a $J$ that also ...  of $S$. One quantity of that kind,{+ the modulus of+} the angular momentum of the designated end, ...  for it too, with the same numbers.

## Change 5: 11. Verification (from line 880)

*The projected solver on the Kerr shell  ... ran the solver of Appendix A on [-$\Omega$, with $K_*\ne0$, both KIDs, and fields that depend on $r$ and $z$,-]{+$\Omega$+} for axisymmetric base data: those of Section 3 without the waves.{+ Here $K_*\ne0$, both KIDs are present, and the fields depend on $r$ and $z$.+} The matrix of $L_0$ comes from the AI reviewer's code
for Lemma [-A.2;-]{+A.2.+} $\Psi$, $P_0^*$, the correction and the charges are computed by a [-separate-]{+second+} [-code-]{+code,+} [-of-]{+written+} [-mine.-]{+by me; its routines for the Christoffel symbols and the Ricci tensor follow the reviewer's, so in this respect the two are not independent.

* *Solver.*+} For $\varepsilon=10^{-4}$ the successive corrections have norms $4\cdot10^{-1}$, $9\cdot10^{-6}$, [-$3\cdot10^{-11}$, and the charges are $\mathcal P(\Phi(U))/\varepsilon=(-0.9999965,\,0.0000000)$; Lemma 6.1 gives $(-1,0)$ up to $O(\varepsilon)$. If instead
$a$ is kept fixed, so that the angular momentum of the end changes, the charges are $(-0.9999966,\,0.6000000)$, as the same computation predicts, $(-1,\partial_\varepsilon\mathsf j)=(-1,\frac35)$. In both cases-]{+$3\cdot10^{-11}$.+} (4.1) holds at all quadrature points with relative error at most $2.1\cdot10^{-4}$ for $1.95<r<21.4$ {+($7.8\cdot10^{-5}$ on a finer mesh) +}and $1.7\cdot10^{-3}$ for [-$21.4<r<21.8$;-]{+$21.4<r<21.8$.+} [-near-]{+Near+} the ends of the trial[-
-]{+ +}functions, at $x_{\min}=0.04$, it is not resolved.{+
*+} [-The-]{+*Charges.*+} [-last-]{+$\mathcal+} [-step-]{+P(\Phi(U))/\varepsilon=(-0.9999965,\,0.0000000)$,+} [-was-]{+and+} [-tested-]{+$(-0.9999966,\,0.6000000)$+} [-in-]{+if $a$ is kept fixed, so that+} the [-same-]{+angular+} [-class:-]{+momentum+} [-with-]{+of+} [-an-]{+the end changes. Lemma 6.1 and its analogue say $(-1,0)$ and $(-1,\partial_\varepsilon\mathsf j)=(-1,\frac35)$ up to $O(\varepsilon)$. This tests Lemmas 2.1 and 6.1 and the normalization, not the solver: without any correction the first number is already $-0.9999911$.
* *Last step.* An+} axisymmetric perturbation of size $s=0.002$ {+is added +}in [-$5.5<r<9.5$-]{+$5.5<r<9.5$,+} and the mass of the outer Kerr end {+is +}adjusted so that both charges [-vanish,-]{+vanish.+} [-the-]{+The+} largest value of $|\Psi|$ on $\Omega$ [-drops-]{+is+} [-from
-]$2.8\cdot10^{-4}$ [-to-]{+for+} [-$1.5\cdot10^{-9}$,-]{+the base data, $3.6\cdot10^{-8}$ after the solver (this is the right side of (4.1)),+} and{+ $1.5\cdot10^{-9}$ after+} the mass is [-$1+5.48\,s^2$.-]{+adjusted+} [-A-]{+($6.9\cdot10^{-10}$+} [-separate-]{+on+} [-script-]{+a+} [-that-]{+finer+} [-uses-]{+mesh).+} [-only-]{+Two other programs, one of mine and one of another AI reviewer, confirm this from+} the values of the corrected $g$ and $K$ at the [-nodes,-]{+nodes+} [-and-]{+alone,+} [-differentiates-]{+with+} [-them-]{+their+} [-numerically,-]{+own+} [-finds-]{+formulas for+} the [-same.-]{+constraints.+} The mass{+ is $1+5.48\,s^2$. It+} goes up, the sign one expects for an axisymmetric [-perturbation;-]{+perturbation (this is not proved here);+} Theorem A lowers the mass with waves that are not [-axisymmetric,-]{+axisymmetric.
* *Components of $y$.* In the first two items the data are invariant under $(t,\phi)\mapsto(-t,-\phi)$, so only $N$+} and [-those-]{+$Y^\phi$ occur. In the last step all four components occur; there (4.1) holds, before the mass is adjusted, with relative error at most $6.2\cdot10^{-2}$ (median at most $4.3\cdot10^{-3}$) for $1.95<r<21.4$, and $2.9\cdot10^{-2}$ ($1.3\cdot10^{-4}$) on a finer mesh. A separate test shows that $P_0^*$ is the adjoint of the linearized constraint map also on backgrounds in which all components of $g$ and $K$+} are [-not-]{+perturbed+} [-part-]{+(relative difference at most $3\cdot10^{-14}$), and that the matrix+} of [-this-]{+$L_0$+} [-test.-]{+gives+} [-(In-]{+the same $\|T_0y\|^2$ as my code.

Not tested: the waves and other non-axisymmetric data; sources near the inner edge (the trial functions vanish for $r<1.845$, and tube 1 is at $r_1=1.8036$); items 2 and 4 of Proposition 4.2. In+} this code $x(r)$ is analytic and equals the distance to the boundary only to first [-order.)-]{+order, and $\chi$ has only five continuous derivatives. With an $x(r)$ close to the one of Section 3 the iteration contracts in the same way, but a finer mesh is needed.+} Code and outputs: `verify/evidence_kerr_solver/`.

## Change 6: 13. Limitations (from line 937)

* $\varepsilon_0$ is not quantified, and $m$  ... determined by the fields or jets at [-$S$.-]{+$S$ and has the Kerr–Newman value on Kerr–Newman horizons.+} It does not exclude a $J$ that ...  the package). No human has checked it.
