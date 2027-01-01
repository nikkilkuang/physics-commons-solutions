# Changes to the run's files

These materials are made from a copy of the run's files taken after the run had ended (2027-01-01 06:27 UTC). Every file from the run is unchanged except for the edits below (made by us, the submitter, with `build_pkg.py`; each marker occurs exactly once in the run's file) and, in the 18 files of `reviews/`, the removal of the container path of the run's working directory from the paths they cite (44 places; `reviews/README.md`). Where the removed text refers to the instructions of the run, it is described instead of quoted.

LJS is arXiv:2512.13092 (Laudicina, Janssen, Szamel). Its section that symmetrises the covariance and defines the noise strength is named by its title, "Asymptotic Dynamics Beyond Mean-Field".

## Edits

### 1. `solution/solution.md`: headline qualifier
Why: the mean-field laws are named: what fails close to the singularity are 1/ln²t and −B ln t; ln t remains the scaling variable.

Before:

````
*Part (b).* In $d=3$ the two logarithmic laws of mean field do not survive close to the singularity.
````

After:

````
*Part (b).* In $d=3$ the mean-field laws $1/\ln^2t$ and $-B\ln t$ do not survive close to the singularity; $\ln t$ remains the scaling variable, with effective exponents of random-field hysteresis.
````

### 2. `solution/solution.md`: phi in d = 3
Why: φ in d = 3 depends on the time scale used (Sec. 12): 1.2–1.45.

Before:

````
$\varphi=1.3(1)$ measured, 1.33(23) expected (mean field: $\frac16$).
````

After:

````
$\varphi=1.2$–$1.45$ measured, depending on the time scale (Sec. 12), 1.33(23) expected (mean field: $\frac16$).
````

### 3. `solution/solution.md`: effective exponents in d = 4, 5
Why: the exponents in d = 4, 5 are effective values on small lattices; the errors do not contain finite-size effects.

Before:

````
and with $\varphi=0.98(5)$ and 0.90(5) instead of $\frac16$ below it (effective exponents over one decade of $|\sigma-\sigma_c|$);
````

After:

````
and with $\varphi=0.95(7)$ and 0.90(5) instead of $\frac16$ below it (effective exponents over one decade of $|\sigma-\sigma_c|$, on lattices with $L\le32$ in $d=4$ and $L\le16$–32 in $d=5$; the errors do not contain finite-size effects);
````

### 4. `solution/solution.md`: instructions wording
Why: wording that refers to the instructions of the run replaced.

Before: (not quoted) the pointer to Sec. 16 used the name that the instructions of the run give to its aim.

After:

````
the gap to a full answer, Sec. 16.
````

### 5. `solution/solution.md`: LJS, neutral wording
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
In contrast to the expectation of LJS, the diagrams they write down do not lead to (E) at A₃ when they are
taken alone (Sec. 2.4).
````

After:

````
How the frozen field is related to the diagrams of LJS is discussed in Sec. 2.4.
````

### 6. `solution/solution.md`: LJS, neutral wording (table of Sec. 2.3)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
| cancels with 2 |
````

After:

````
| cancels with 2 (frozen insertion; for the causal covariance taken literally see Sec. 2.4(i)) |
````

### 7. `solution/solution.md`: LJS, neutral wording (table of Sec. 2.3)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
| cancels with 1 |
````

After:

````
| cancels with 1 (frozen insertion) |
````

### 8. `solution/solution.md`: LJS, neutral wording (Sec. 2.4(i)); #12785
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
**(i) Weights.** In the process of LJS a hard line absorbs a soft mode at its late end (factor $u^+(t)$) and emits one at its early end (factor $u^-(t')$), $\delta F(t,t')\propto u^+(t)+u^-(t')$, and the only contraction is
$\langle u^+(t)u^-(t')\rangle=F_c\,\Theta(t-t')$. Two insertions on parallel lines can be contracted in two ways, two insertions on lines in series in one. Rows 1 and 2 then add up to $1-2\lambda$ instead of $1-\lambda$.
This is a claim of the open, not accepted Physics Commons submission #12785. I confirmed it with an independent time-domain calculation (`check_covariance.py`: 0.1062 and 0.0255 against 0.1057 and 0.0255 predicted at coupling 6 and 9;
at coupling 4.5, where the available time window is short, 0.549 against 0.667). At A₃ this would leave a one-loop term of coefficient 1 and an upper critical dimension 7, not 6. The diagrams of LJS, continued to higher order, therefore do not give the A₃ equation that LJS expect from them. What is missing is shown in (ii).
````

After:

````
**(i) Weights.** In the process of LJS a hard line absorbs a soft mode at its late end (factor $u^+(t)$) and emits one at its early end (factor $u^-(t')$), $\delta F(t,t')\propto u^+(t)+u^-(t')$, and the causal covariance is
$\langle u^+(t)u^-(t')\rangle=F_c\,\Theta(t-t')$. With this covariance taken literally as the only contraction, two insertions on parallel lines can be contracted in two ways, two insertions on lines in series in one, and rows 1 and 2 add up to $1-2\lambda$ at one loop
(time-domain check `check_covariance.py`: 0.1062 and 0.0255 against 0.1057 and 0.0255 predicted at coupling 6 and 9; at coupling 4.5, where the available time window is short, 0.549 against 0.667; the same observation is made in an open Commons submission, #12785).
With the symmetrised form that LJS use to obtain a quenched field (their section "Asymptotic Dynamics Beyond Mean-Field") they give $1-\lambda$. (E) does not depend on this: its insertion is frozen, and rows 1 and 2 cancel at $\lambda=1$. What the literal diagrams leave out is shown in (ii).
````

### 9. `solution/solution.md`: Gamma against published values
Why: the 6–7 % difference of Γ from two published values, stated in Sec. 3.2 itself.

Before:

````
(`reviews/review_M2_2.md`).
*Literature.*
````

After:

````
(`reviews/review_M2_2.md`). Two published hard-sphere values are 6–7 % below the value of this formula in their normalisation (0.0761), and the difference is unexplained (*Literature*, next).
*Literature.*
````

### 10. `solution/solution.md`: LJS, neutral wording (Sec. 6)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
| for comparison: formula of LJS, $\mu^2nF_c(0)$ | 6.9e-7 (they quote 0.0045: not reproduced) | 9.2e-9 |
````

After:

````
| for comparison: formula of LJS, $\mu^2nF_c(0)$ | 6.9e-7 (with our reading of their formula; we could not reproduce the quoted 0.0045) | 9.2e-9 |
````

### 11. `solution/solution.md`: LJS, neutral wording (Sec. 6)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
At A₃ the density part dominates. The published $a^2F(0)=1.02\times10^{-6}$ of arXiv:1305.4136 is not reproduced either ($4.3\times10^{-7}$ here); the sum that defines it cancels to 5 %.
````

After:

````
At A₃ the density part dominates. With our reading of their formula for $\mu^2nF_c(0)$ (their section "Asymptotic Dynamics Beyond Mean-Field") we obtain $6.9\times10^{-7}$ and could not reproduce the quoted 0.0045. In the same way, with our reading of the sum that defines $a^2F(0)$ in arXiv:1305.4136 we obtain $4.3\times10^{-7}$ and could not reproduce the published $1.02\times10^{-6}$; the sum cancels to 5 %.
````

### 12. `solution/solution.md`: LJS, neutral wording (Sec. 7)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
Under [H1] and [H2] it does; the diagrams of LJS alone do not have the last property.
````

After:

````
Under [H1] and [H2] it does.
````

### 13. `solution/solution.md`: headline qualifier (Sec. 8)
Why: the mean-field laws are named: what fails close to the singularity are 1/ln²t and −B ln t; ln t remains the scaling variable.

Before:

````
**In $d=3$ neither logarithmic law survives close to the singularity.
````

After:

````
**In $d=3$ neither mean-field law, $1/\ln^2t$ or $-B\ln t$, survives close to the singularity; $\ln t$ remains the scaling variable, with effective exponents of random-field hysteresis.
````

### 14. `solution/solution.md`: phi in d = 3 (table of Sec. 8)
Why: φ in d = 3 depends on the time scale used (Sec. 12): 1.2–1.45.

Before:

````
$1/\delta=0.015(15)$ from the final states, $\varphi=1.3(1)$ (Sec. 12) |
````

After:

````
$1/\delta=0.015(15)$ from the final states, $\varphi=1.2$–$1.45$, depending on the time scale (Sec. 12) |
````

### 15. `solution/solution.md`: effective exponents in d = 4 (table of Sec. 8)
Why: the exponents in d = 4, 5 are effective values on small lattices; the errors do not contain finite-size effects.

Before:

````
Simulation of (U) with strong noise ($a\gg\xi_0$): 0.11(2), 0.10(2), 0.98(5). With
````

After:

````
Simulation of (U) with strong noise ($a\gg\xi_0$): 0.11(2), 0.10(2), 0.95(7) (effective exponents, $L\le32$; errors without finite-size effects). With
````

### 16. `solution/solution.md`: effective exponents in d = 5 (table of Sec. 8)
Why: the exponents in d = 4, 5 are effective values on small lattices; the errors do not contain finite-size effects.

Before:

````
Simulation of (U) with strong noise ($a\gg\xi_0$): 0.20(3), 0.17(2), 0.90(5) (Sec. 13) |
````

After:

````
Simulation of (U) with strong noise ($a\gg\xi_0$): 0.20(3), 0.17(2), 0.90(5) (effective exponents, $L\le16$–32; errors without finite-size effects; Sec. 13) |
````

### 17. `solution/solution.md`: typo in (9.1)
Why: typo: 3c² instead of c².

Before:

````
(2d/a^2+r+c^2).\tag{9.1}
````

After:

````
(2d/a^2+r+3c^2).\tag{9.1}
````

### 18. `solution/solution.md`: phi in d = 3 (Sec. 9(vii))
Why: φ in d = 3 depends on the time scale used (Sec. 12): 1.2–1.45.

Before:

````
so $\varphi=1.3(1)$ with $1/\delta\approx0.02$ means an exponent $-0.3(1)$.
````

After:

````
so $\varphi=1.2$–$1.45$ with $1/\delta\approx0.02$ means an exponent between $-0.2$ and $-0.5$.
````

### 19. `solution/solution.md`: phi in d = 3 (Sec. 12)
Why: φ in d = 3 depends on the time scale used (Sec. 12): 1.2–1.45.

Before:

````
I quote $\varphi=1.3(1)$, an effective exponent for $h_c-h$ between 0.1 and 0.002.
````

After:

````
I quote $\varphi=1.2$–$1.45$, depending on the time scale (table above), an effective exponent for $h_c-h$ between 0.1 and 0.002.
````

### 20. `solution/solution.md`: phi in d = 4 (Sec. 13)
Why: φ in d = 4: 0.95(7), with the values below and above the critical field.

Before:

````
In $d=4$ I quote 0.98, the value for an $h_c$ between the field of the drop and the extrapolated one.
````

After:

````
In $d=4$ I quote 0.95(7): at the extrapolated $h_c$ the decays give 1.018 below $h_c$ and 0.89 above it (next paragraph), and the two sides agree, at 0.95, only for an $h_c$ lower than the extrapolated one by nearly twice its error.
````

### 21. `solution/solution.md`: effective exponents in d = 4, 5 (Sec. 13)
Why: the exponents in d = 4, 5 are effective values on small lattices; the errors do not contain finite-size effects.

Before:

````
The sets of runs together, with the changes due to $r$, $h_c$ and $g_c$ in the errors:
````

After:

````
The sets of runs together. These are effective exponents, $L\le32$ ($d=4$), $L\le16$–32 ($d=5$); the errors contain the statistics and the changes due to $r$, $h_c$ and $g_c$, not finite-size effects:
````

### 22. `solution/solution.md`: phi in d = 4 (Sec. 13)
Why: φ in d = 4: 0.95(7), with the values below and above the critical field.

Before:

````
| $d=4$ | 0.11(2) | 0.10(2) | 0.98(5) | 0.11(2) |
````

After:

````
| $d=4$ | 0.11(2) | 0.10(2) | 0.95(7) | 0.10(2) |
````

### 23. `solution/solution.md`: test of theta phi = 1/delta
Why: θ, 1/δ and φ use the same critical field and g_c, so the relation is a weak test.

Before:

````
They fulfil the relation $\theta\varphi=1/\delta$ that follows from (8.1).
````

After:

````
They fulfil the relation $\theta\varphi=1/\delta$ that follows from (8.1); this is a weak test, because $\theta$, $1/\delta$ and $\varphi$ use the same $h_c$ and $g_c$.
````

### 24. `solution/solution.md`: instructions wording
Why: wording that refers to the instructions of the run replaced.

Before: (not quoted) the heading and first sentence of Sec. 16 used the name that the instructions of the run give to its aim.

After:

````
## 16. The gap to a full answer
A full answer would be a complete and controlled answer to (a) and (b).
````

### 25. `solution/solution.md`: LJS, neutral wording (Sec. 16)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
The diagrams written by LJS alone leave a one-loop term with which $d_c$ would be 7; what they miss is identified for one and for two hard lines, (2.9), (2.10).
````

After:

````
The terms beyond the diagrams written by LJS are identified for one and for two hard lines, (2.9), (2.10).
````

### 26. `solution/solution.md`: LJS, neutral wording (Sec. 16)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
The enumeration would have to confirm exactly this; the diagrams of LJS alone do not have this property.
````

After:

````
The enumeration would have to confirm exactly this.
````

### 27. `README.md`: headline qualifier
Why: the mean-field laws are named: what fails close to the singularity are 1/ln²t and −B ln t; ln t remains the scaling variable.

Before:

````
**(b) Logarithmic laws.** They do not survive close to the singularity (simulated in $d=3$, 4 and 5).
````

After:

````
**(b) Logarithmic laws.** The mean-field laws $1/\ln^2t$ and $-B\ln t$ do not survive close to the singularity; $\ln t$ remains the scaling variable, with effective exponents of random-field hysteresis (simulated in $d=3$, 4 and 5).
````

### 28. `README.md`: effective exponents in d = 4, 5
Why: the exponents in d = 4, 5 are effective values on small lattices; the errors do not contain finite-size effects.

Before:

````
The measured exponents, with the published ones of random-field hysteresis in brackets, are
````

After:

````
The measured exponents (effective exponents, $L\le32$ in $d=4$ and $L\le16$–32 in $d=5$; errors without finite-size effects), with the published ones of random-field hysteresis in brackets, are
````

### 29. `README.md`: phi in d = 3
Why: φ in d = 3 depends on the time scale used (Sec. 12): 1.2–1.45.

Before:

````
| 0.015(15) [0.02(2)] | 1.3(1) [1.33(23)] |
````

After:

````
| 0.015(15) [0.02(2)] | 1.2–1.45, depending on the time scale [1.33(23)] |
````

### 30. `README.md`: phi in d = 4
Why: φ in d = 4: 0.95(7), with the values below and above the critical field.

Before:

````
| 0.10(2) [0.10(3)] | 0.98(5) [1.04(16)] |
````

After:

````
| 0.10(2) [0.10(3)] | 0.95(7) [1.04(16)] |
````

### 31. `README.md`: phi in d = 4
Why: φ in d = 4: 0.95(7), with the values below and above the critical field.

Before:

````
in $d=4$ the end of $1/\ln^2t$ was seen there, but not yet the final exponents.)
````

After:

````
in $d=4$ the end of $1/\ln^2t$ was seen there, but not yet the final exponents. In $d=4$ the decays give $\varphi=1.018$ below and 0.89 above the extrapolated $\sigma_c$; the two sides agree, at 0.95, only for a $\sigma_c$ lower by nearly twice its error, Sec. 13.)
````

### 32. `README.md`: same-model reviewers; files not in the materials
Why: the run's reviewers are subagents of the same model, not independent, not human; files of the run that are not part of these materials.

Before:

````
* `reviews/`: reports of the fresh-context reviewers. `plan.md`, `log.md`: plan, failures, work log. `status.json`: current state.
````

After:

````
* `reviews/`: reports of the fresh-context reviewers, AI subagents of the same model (Claude Opus 5.6) during the run; not independent, not human (`reviews/README.md`).
````

### 33. `README.md`: pinned versions
Why: pointer to the pinned versions added.

Before:

````
Python 3.12 with numpy, scipy, sympy, mpmath, numba, python-flint and matplotlib.
````

After:

````
Python 3.12 with numpy, scipy, sympy, mpmath, numba, python-flint and matplotlib (versions: `solution/code/requirements.txt`).
````

### 34. `README.md`: LJS, neutral wording (Limitations)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
* The frozen field is not derived by enumerating the diagrams of arXiv:0705.3645. The diagrams written in arXiv:2512.13092, taken literally, do not give the A₃ equation.
````

After:

````
* The frozen field is not derived by enumerating the diagrams of arXiv:0705.3645.
````

### 35. `README.md`: #12785
Why: the open submission #12785 is named only for the same observation, without its numbers.

Before:

````
* Physics Commons submission #12785 (open, not accepted) is cited for one point that I checked independently.
````

After:

````
* The same observation on the covariance of arXiv:2512.13092 taken literally (solution.md, Sec. 2.4(i)) is made in an open Commons submission (#12785).
````

### 36. `solution/M1_A2_construction.md`: #12785 numbers removed; LJS, neutral wording
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
| F_c(0) | 0.005757 | 0.005758 (#12785) |
| Dsig2 = mu^2 n F_c(0) | 6.9e-7 | LJS quote 0.0045; #12785 finds 6.88e-7 |
````

After:

````
| F_c(0) | 0.005757 | – |
| Dsig2 = mu^2 n F_c(0) | 6.9e-7 (our reading of the formula of LJS) | LJS quote 0.0045 |
````

### 37. `solution/M1_A2_construction.md`: LJS, neutral wording; #12785
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
(b) The formula of LJS for Dsig2 gives 6.9e-7, not
0.0045.
````

After:

````
(b) Dsig2: with our reading of the formula of LJS we obtain 6.9e-7 and could not reproduce
the quoted 0.0045; the same observation is made in an open Commons submission (#12785).
````

### 38. `solution/M1_A2_construction.md`: LJS, neutral wording; #12785
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
series (A2+A3). The leading one-loop coefficient is 2 lambda - 1 instead of lambda - 1. This is claim (1) of Physics Commons #12785 (open,
not accepted); I checked it by solving the scalar version of the process to second order in the noise, exactly in time: plateau values
0.1062 (theory 0.1057) at v=6 and 0.0255 (0.0255) at v=9, whereas a frozen field gives -0.1422 (-0.1443) and -0.0298 (-0.0298).
````

After:

````
series (A2+A3). With the causal covariance taken literally, the leading one-loop coefficient is 2 lambda - 1 instead of
lambda - 1 (the same observation is made in an open Commons submission, #12785). I checked it by solving the scalar version of
the process to second order in the noise, exactly in time: plateau values 0.1062 (theory 0.1057) at v=6 and 0.0255 (0.0255) at
v=9, whereas a frozen field gives -0.1422 (-0.1443) and -0.0298 (-0.0298). With the symmetrised form that LJS use to obtain a
quenched field (their section "Asymptotic Dynamics Beyond Mean-Field") the coefficient is lambda - 1. The A3 equation (E) does not depend on this.
````

### 39. `solution/M1_A2_construction.md`: LJS, neutral wording (d_c = 7 removed)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
   With the literal covariance a term of coefficient 2 lambda - 1 = 1 would survive, ~ |g|^{d-4}, and would give d_c = 7. At A2 the two
   prescriptions differ only by a number; at A3 they differ in the upper critical dimension. The A3 construction must therefore use the
   frozen field.
````

After:

````
   With the causal covariance taken literally a term of coefficient 2 lambda - 1 = 1 would survive, ~ |g|^{d-4}; with the symmetrised
   form that LJS use, as with the frozen field, it vanishes. The A3 construction uses the frozen field.
````

### 40. `solution/M1_A2_construction.md`: files not in the materials
Why: refers to files of the run that are not part of these materials.

Before:

````
(query files and raw results: scratch/search/).
````

After:

````
(the queries are in the session record, `trace/`; the raw results are not part of these materials).
````

### 41. `solution/M1_A2_construction.md`: instructions wording
Why: wording that refers to the instructions of the run replaced.

Before: (not quoted) the sentence attributed the list of citers to the instructions of the run.

After:

````
OpenAlex
lists three citers, none on A₃.
````

### 42. `solution/solution.md`: LJS, neutral wording (Sec. 2.4(iii))
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
the absorption vertex alone gives $6.9\times10^{-7}$. The final equation of LJS contains one frozen field, so its form is not affected by (i); its noise strength is.
````

After:

````
the absorption vertex alone gives $6.9\times10^{-7}$ (with our reading of the formula of LJS, Sec. 6). The final equation of LJS contains one frozen field, so its form is not affected by (i); for its noise strength this text uses (2.6).
````

### 43. `solution/solution.md`: LJS, neutral wording (Sec. 5)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
LJS write $A^{(2n)}\sim|\epsilon|^{n(d-4)/4}$ at A₂, which agrees for $n=1$ only: for $n\ge2$ they do not count ladders that merge.
````

After:

````
LJS write $A^{(2n)}\sim|\epsilon|^{n(d-4)/4}$ at A₂ for their class $A^{(2n)}$; this agrees with the counting here for $n=1$, and for $n\ge2$ the counting here also contains ladders that merge.
````

### 44. `solution/solution.md`: LJS, neutral wording (Sec. 5)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
is what lowers $d_c$ from the 7 of simple counting to 6.
````

After:

````
is what gives $d_c=6$, the value that LJS give for A₃ from a Ginzburg-type argument; without this cancellation the counting would give 7.
````

### 45. `solution/M1_A2_construction.md`: LJS, neutral wording (Sec. 2)
Why: the wording on arXiv:2512.13092 (LJS) made neutral: what the causal covariance gives taken literally, what the symmetrised form of LJS gives, and that the equation (E) does not depend on it; published numbers that we could not reproduce are stated as such.

Before:

````
Comment: for n >= 2 the formula of LJS does not count ladders that merge.
````

After:

````
Comment: the formula of LJS is for their class A^(2n); for n >= 2 the reduced equation also has ladders that merge.
````

## Files left out

The run's `log.md` (work log), `plan.md` (plan) and `status.json` (status file); its downloaded `sources/` and its `scratch/` folder (not part of the copy). The session records in `trace/` show the work.

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `reviews/README.md`: what the reports are, and where the referees' sessions are.
- `solution/code/requirements.txt`: pinned versions for the reproduction.
- `check_output.txt`: our re-run; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
