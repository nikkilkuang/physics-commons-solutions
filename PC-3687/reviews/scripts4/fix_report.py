p='reviews/review4_changes.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80])
    s=s.replace(a,b)

# F1 (a)
rep(r"In the setting of Section 6, $M$ is meromorphic, hence single-valued, on $\mathcal S\times\mathcal S$, $\mathcal S=\mathbb C\setminus\{m_\infty^2\}$. Then the following holds.",
    r"In the setting of Section 6, $M$ is meromorphic, hence single-valued, on $\mathcal S\times\mathcal S$, $\mathcal S=\mathbb C\setminus\{m_\infty^2\}$. As in [GJ] let $4m_\phi^2<m_1^2$, so that all $R_i>0$ on $[m_1^2,\infty)$. Then the following holds.")
rep(r"But if $|f_n'|\le C$ on $D$, every zero over $[m_1^2,m_2^2]$ is within $C(m_2^2-m_1^2+1)$ of a zero of $N(\cdot,m_1^2)=\mathrm{const}\cdot d\,R_1$, and these are bounded. Contradiction.",
    r"But if $|f_n'|\le C$ on $D$, then continuation towards $m_1^2$ shows that every zero over $[m_1^2,m_2^2]$ is within $C(m_2^2-m_1^2+1)$ of a zero of $N(\cdot,m_1^2)=\mathrm{const}\cdot d\,R_1$ or of $m_\infty^2$ (if the continuation stops there), and all these points are bounded. Contradiction.")
rep(r"If the bound may depend on $n$: let all zeros of $N(\cdot,m_1^2)$ lie in $|s|<R_0$.",
    r"If the bound may depend on $n$: let $m_\infty^2$ and all zeros of $N(\cdot,m_1^2)$ lie in $|s|<R_0$.")
# F1 (b)
rep(r"Any other germ $g$ that comes near $m_\infty^2$ stays near it over $K_\nu$ and is holomorphic there; $g(m_i^2)$ is a zero of $N(\cdot,m_i^2)$, hence some $m_j^2$. So $g$ is real on the segment, and it passes no $m_l^2$, since $N(m_l^2,t)=d'(m_l^2)\,d(t)\,R_l(t)\ne0$ inside the segment. So $g<m_\infty^2$.",
    r"Any other germ $g$ that comes near $m_\infty^2$ stays near it over $K_\nu$ and is holomorphic there; $g(m_i^2)$ is a zero of $N(\cdot,m_i^2)$, hence some $m_j^2$ (a simple zero, as $R_i(m_j^2)>0$). So $g$ is real on the segment, and it passes no $m_l^2$, since $N(m_l^2,t)=d'(m_l^2)\,d(t)\,R_l(t)\ne0$ inside the segment, and by assumption not $m_\infty^2$. So $g<m_\infty^2$.")
rep(r"Hence there are no zeros $(s_0,t_0)$ over the segment with $s_0$ slightly above $m_\infty^2$, against (a).",
    r"Hence there are no zeros $(s_0,t_0)$ over the open segment with $s_0$ slightly above $m_\infty^2$. But the sign change in (a) works for every $i$ and every $s_0>m_\infty^2$: contradiction.")
rep(r"There $N(m_j^2,t_j)=0$, so $R_j(t_j)=0$. As $t^{(1)},t^{(3)},t^{(5)},\dots$ are different, $\deg R_j\to\infty$, against 1. $\square$",
    r"There $0=N(m_j^2,t_j)=d'(m_j^2)\,d(t_j)\,R_j(t_j)$ and $d(t_j)\ne0$, so $R_j(t_j)=0$. As $t^{(1)},t^{(3)},t^{(5)},\dots$ are different (disjoint segments), $\deg R_j\to\infty$, against 1. $\square$")
# F1 consequences
rep(r"*Consequences.* 6.3(i) says nothing for accumulating poles, 6.3(ii) has an unsatisfiable hypothesis, and with [GJ]'s own definitions (literal PIE, meromorphic except at $m_\infty^2$) the hypotheses of [GJ, Theorem 4] are never satisfied.",
    r"*Consequences.* 6.3(i) says nothing for accumulating poles, and 6.3(ii) has an unsatisfiable hypothesis. If [GJ, Def. 5] is taken literally and $M$ is meromorphic except at $m_\infty^2$ (as [GJ] write), no S-matrix satisfies the hypotheses of [GJ, Theorem 4]. If finite-order branch points are excepted, I do not know whether such PIE S-matrices exist, but by (b) every one of them violates (A$_O$) on $O\subset D$.")
# F2
rep(r'''Reason. Theorem 2(b) and the end of Section 4 paraphrase the problem statement by "$|f_n'|\le C_\eta$ at all points of $D$ whose distance from the finite-order branch points of $f_n$ is at least $\eta$". In this reading''',
    r'''Reason. Theorem 2(b) first gives the precise form (PIE), $|f_n'|\le Cr^{-\kappa}$ with $\kappa<1$, and then a weaker paraphrase, "So $|f_n'|$ is bounded on $D_{\rm II}$, uniformly in $n$, away from the finite-order branch points of $f_n$"; the end of Section 4 says what this means: "$|f_n'|\le C_\eta$, with $C_\eta$ independent of $n$, at all points of $D$ whose distance from the finite-order branch points of $f_n$ in $D'$ is at least $\eta$". If this weaker form is taken as the definition,''')
rep(r"$M_{\rm I}$ is PIE also on $\tilde D=D_{\rm I}\,\cup$ (a thin neighbourhood of $[-\frac12,1]$), which contains $-\frac12$.",
    r"then $M_{\rm I}$ is PIE also on $\tilde D=D_{\rm I}\,\cup$ (a thin neighbourhood of $[-\frac12,1]$), which contains $-\frac12$.")
rep(r"(on $\tilde D$ one has $r\le t+\frac12$ on the real axis, so $\kappa\ge2$ would be needed)",
    r"(for small real $\tau=t+\frac12>0$ one has $r=\tau$ and $f_0'\approx\tau^{-2}$, so $\kappa\ge2$ would be needed on $\tilde D$)")
# F8
rep(r'"Recombines twice", "the two branch points"', r'"it recombines twice", "the two branch points"')
# table
rep(r"for 16 values of $k$ from 10 to 120", r"for 14 values of $k$ from 10 to 120")
rep(r"$r=0.04494$ stopped at double precision (window $3\cdot10^{-7}$) |", r"$r=0.04494$ stopped at double precision (window $3\cdot10^{-7}$); a run at $r=0.0099$ was not finished |")
open(p,'w').write(s)
print('ok')
