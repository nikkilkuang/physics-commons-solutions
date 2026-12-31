# Reproducing the checks

The theorem and bounds (1)–(21) in solution.md have analytic proofs. The programs here check their algebra and exercise two finite grids. All checks run offline from the folder root (the folder that contains `solution/`) with Python, NumPy, SciPy, and SymPy; `sh solution/verify.sh` runs all three and compares their outputs with the archived files named below.

**What these checks do and do not test (added for this submission).** Their numerical parts use only $K=2$: one multiplier in the grid problem (for $\xi(t)=t^4$) and one field step in the two tree programs, whose readout $\operatorname{erf}((s+u)/\sqrt2)$ is an explicit function, not the grid optimizer. They therefore do not exercise the conditions (7) for several multipliers, the step from (7) and (8) to (6) at grid points between active multipliers, the induction (18) over several field steps, or the integration by parts in (21) over several times. Checks with $K$ up to 6 for the grid problem and end-to-end runs of (16)–(17) on random signed XOR instances with $K=3,4$ were written afterwards by our reviewer, a separate AI agent; they are in `../independent_checks/`.

```sh
python solution/check.py
python solution/check_tree.py
python solution/check_tree_independent.py
```

## Finite multiplier problem

The symbolic checks in check.py cover the square completion in (1), the quartic curvature, the inequality used to telescope (12), Hermite cross moments through degree six, and the covariance-weighted cumulative-field derivatives. They enumerate all literal signs for arbitrary even Fourier coefficients of arity four to check (19) and the same contraction in (21).

For the pure covariance $\xi(t)=t^4$ with two grid intervals, $v_1=1/2$, $v_2=7/2$. Let $G$ be standard normal and $H(x)=\mathbb E|x+\sqrt{v_2}G|$. The first numerical implementation solves $a=H'(x+\lambda a)$ at $x=\sqrt{v_1}|G_1|$, using scalar root finding, and solves $\mathbb E a^2=1/2$ using adaptive quadrature. At positive $x$, $H'(x+\lambda a)-a$ is concave on $0\le a\le1$, positive at zero and nonpositive at one, justifying the selected positive root. A positive $x$ permits a nonnegative maximizer by symmetry and monotonicity of $H$ on the positive half-line. Given the first Gaussian, the second sign–Gaussian moment equals $\sqrt{2/\pi}\exp[-(x+\lambda a)^2/(2v_2)]$. These give the direct pairing with both noises and the shifted pairing with the second one.

The second implementation evaluates (3) by maximizing $H(x+\lambda a)-\lambda a^2/2$ directly, integrates over Gauss–Legendre nodes against the half-normal density, and minimizes the objective by derivative-free scalar search. It uses a Gaussian CDF expression for the heat average of $|x|$. The two objectives agree to the nine decimal places printed in check-output.txt. This is a coarse grid diagnostic; the argument for arbitrary precision uses (12)–(14).

## Signed sparse response

Both tree programs test (15) for the Boolean predicate $(1+x_1x_2)(1+x_2x_3x_4x_5)/4$. The multilinear extension has nonconstant terms indexed by $12,2345,1345$, each with coefficient $1/4$. In particular its positions play different roles. Use the explicit readout $g(s,u)=\operatorname{erf}((s+u)/\sqrt2)$. Its projection onto the seed is $g_1(s)=\operatorname{erf}(s/2)$. Introducing another independent standard normal $G_3$ writes $g$ as the conditional mean of $\operatorname{sgn}(G_1+G_2+G_3)$. Two copies sharing only $G_1$ have normal correlation $1/3$. The bivariate normal sign correlation and one-dimensional Gaussian projection give
$$
 q_1=(2/\pi)\arcsin(1/3),\qquad
 \mathbb E[gG_2]=\sqrt{2/(3\pi)},\qquad
 V(q)=(q+4q^3)/8.
$$
The sign correlation follows, for example, from the angular measure of the two opposite-sign wedges of a rotationally invariant planar Gaussian. The program check.py integrates the original readout and its conditional mean separately by Gaussian tensor quadrature to verify these expressions and (11).

The program check_tree.py simulates the cavity fields using independent per-position Poisson counts. It averages over the marked factor's signs exactly. The program check_tree_independent.py starts from the Boolean truth table, reconstructs its Fourier expansion, samples total Poisson counts with uniform slot marks and all literal signs, and computes derivatives by differences of function values. It samples a root sign pattern and uses an independent random stream. Both programs subtract the omitted-clause score on the same histories and integrate the final independent rounding exactly.

The files tree-output.txt and tree-independent-output.txt report the two estimates and their sampling standard errors at each fixed density. The Gaussian target is in check-output.txt. These finite-density estimates have sampling and finite-density errors. The proof of (15) uses the compound Poisson characteristic exponent and a uniform Taylor remainder at a fixed grid.
