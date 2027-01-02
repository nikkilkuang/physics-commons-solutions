# The exact comparator for degree four

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

Write (q)ₖ = q(q−1)⋯(q−k+1). A coloring of the first part of K₄,₄ partitions its four vertices into k nonempty color classes. The four vertices of the second part then choose independently from the other q−k colors. Summing over the partitions gives

    P(q) = ∑ₖ S(4,k) (q)ₖ (q−k)⁴
         = q(q−1) f(q),
    f(q) = q⁶−15q⁵+105q⁴−419q³+981q²−1255q+675.

The four Stirling numbers for k=1,…,4 are 1,7,6,1. The counting argument holds at all positive integers and hence is a polynomial identity.

Let α be the unique zero of f within 10⁻¹² of
2.802489152710318 + 3.097443804552857 i, with the displayed center interpreted as rational coordinates. The two exact answers are R₀(K₄,₄) = √(α ᾱ) and R₁(K₄,₄) = √((α−1)(ᾱ−1)). This specifies real algebraic numbers by a polynomial and an isolating disk for α. Their strict rational enclosures are

    4.1770927178 < R₀ < 4.1770927179
    3.5837306355 < R₁ < 3.5837306356.

For exact isolation, take the following three rational centers and their conjugates, all with radius r=10⁻¹².

| Re a | Im a | strict interval for modulus | strict interval for distance from 1 |
|---:|---:|---:|---:|
|2.143097445672759|0.157276280125347|(2.1488607423, 2.1488607424)|(1.1538663694, 1.1538663695)|
|2.554413401616924|1.361229586960001|(2.8944729770, 2.8944729771)|(2.0661914266, 2.0661914267)|
|2.802489152710318|3.097443804552857|(4.1770927178, 4.1770927179)|(3.5837306355, 3.5837306356)|

Write f(a+w)=∑tⱼwʲ. For every listed a, baseline.py verifies with rational arithmetic that

    max(|Re t₁|, |Im t₁|) r > ∑_{j≠1} (|Re tⱼ| + |Im tⱼ|) rʲ.

Rouché's theorem comparing with t₁w gives exactly one zero in each disk. The six disks are disjoint, and degree six accounts for all zeros. For an interval (L,U) in the table and its corresponding c, the script checks (L+r)² < |a−c|² < (U−r)². The bounds follow by the triangle inequality. Comparison with the two integer roots 0 and 1 proves the extremal statements. The same script computes all roots [separately] with Arb at 160 bits, and checks the polynomial using independent-set partitions, a vertex recurrence, complete graphs, paths, cycles and smaller complete bipartite graphs. See data/baseline.txt.

## Real algebraic certificates

For each $c\in\{0,1\}$, the square of the requested radius is the largest real zero of the monic degree-15 polynomial $G_c$ below. The coefficient lists are in descending order.

~~~
G0  1 -105 5304 -172126 4024694 -71821880 1008497706 -11311208850
    101806644000 -732711627500 4168543528750 -18355888406250
    60403709812500 -139924601718750 203649851953125 -140126044921875

G1  1 -45 942 -12952 135912 -1154498 8016622 -45276396 206123698
    -748402498 2136122188 -4686267704 7634293426 -8708534562
    6219214779 -2073071593
~~~

Let $\beta_1,\ldots,\beta_6$ be the roots of $f_c(X)=f(X+c)$. Then $G_c(T)=\prod_{i<j}(T-\beta_i\beta_j)$. The extremal conjugate pair gives the real root $R_c^2$. Every product has modulus at most $R_c^2$. For an integer construction from power sums $p_k=\sum_i\beta_i^k$, the power sums of the fifteen products are $(p_k^2-p_{2k})/2$. Newton identities give the displayed coefficients. As a [separately written] check the script verifies

$$
G_c(T)^2\,\operatorname{Res}_X(f_c(X),T-X^2)
=\operatorname{Res}_X(f_c(X),X^6f_c(T/X)).
$$

The right-hand side contains all ordered products and the first resultant on the left contains just the diagonal products. At the squared lower endpoint, squared upper endpoint, and positive infinity, the Sturm sign variations for each $G_c$ are respectively 7, 6 and 6. The endpoints are those of the corresponding extremal interval above. Thus each interval isolates the largest real zero after squaring. The script and exact sign strings are in [radius_poly.py](radius_poly.py) and [radius-polynomials.json](data/radius-polynomials.json).
