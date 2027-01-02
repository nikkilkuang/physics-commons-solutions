# Checking the two chromatic-root disks on a 19-vertex quartic input

> **Note added for this submission.** This is the run's text, with the editorial edits listed in `../EDITS.md`. Links to files that are not in this folder are marked [not included]. Scripts named in the text without a link (for example `audit.py` or `census.py`) and shell commands that use the run's workspace (`work/…`, `work/bin/cc`) refer to the run's working directory and are not included either. The commands that run from this folder are in `../README.md` and `../verify.sh`. Bracketed words such as [separately written] replace the run's "independent" or "independently" where it described a check written by the same model (listed in `../EDITS.md`).

The input is a simple quartic graph on nineteen vertices. The backward coloring recurrence and the two-integer lift compute its signed integer polynomial. Here the implementation reuses the partitions and the transitions separately. It also encloses Graeffe coefficients at 50 bits before referring unresolved inputs to the signed reference disk check. These changes concern single-graph certification. [Recurrence and lift](quartic-backward.md) · [Earlier arithmetic](arithmetic.md)

## Partition and transition keys

Let $w$ be the frontier width, at most eight, and let $r$ range over its set partitions in the fixed restricted-growth order. A partition is proper precisely when its mask of equal vertex pairs is disjoint from the mask $E$ of frontier edges. This test uses only $(w,E)$. The list of admissible ranks in increasing order is therefore reusable across steps with that key.

For a fixed rank $r$, form the labels on the retained positions $K$ and the colors forbidden by the newly visited vertex's neighbor positions $N$. The rank after forgetting unretained sites, the rank after introducing a new color, the number of choices for that successor, and the successor for each allowed retained color all depend only on $(w,r,K,N,f)$. Here $f$ is one if the new vertex stays active. Internal edges restrict the set of ranks at which the move is used. Those edges have no effect on the move of a given rank. The two tables thus yield the very same proper-rank recurrence as a combined table. In each width array the keys are $1+E$ and $1+512K+2N+f$. There are at most 28 edge bits, the two position masks have at most eight bits, and $f$ is a single bit. The first key omits the zero sentinel and the second uses disjoint bit fields before adding one. A hashed slot is used only after comparison with the full key. The two kinds of slots have separate storage. The rank indices fit in 16 bits since $B_8=4140$. [Table implementation](quartic_factored_moves.hpp) · [Backward vector update](quartic_backward.hpp)

## Integer disk enclosures

Write $P(q)=q(q-1)Q(q)$. The fast path explicitly checks this division, monicity, and the input coefficient bound $2^{37}$. It removes factors $q-2$ and $q-3$ as long as a checked synthetic division succeeds. Each retained quotient coefficient has absolute value at most $2^{42}$. For the first division this follows by summing at most 19 input coefficients. Later divisions check this bound entry by entry and keep the previous quotient if the check fails. All removed integer roots are in the three disks used below.

Let $D$ be the residual degree and $d=17$ on the production inputs. For a center $c$ and rational radius $a/b$ the transformed polynomial has coefficients $[w^j]b^d w^{d-D}Q(c+(a/b)w)$ up to the harmless common factor $(a/b)^{d-D}$. More explicitly, at $j=d-D+i$ the implementation uses
\[
 a^j b^{d-j}\sum_{h=i}^D Q_h {h\choose i}c^{h-i}.
\]
Padding adds zeros at the origin. These entries are exact signed 128-bit integers. The script enumerates $0\le i\le D\le d\le17$ using the $2^{42}$ bound at all three $(c,a,b)=(1,19,6),(0,25,6),(1,25,7)$. Every translated sum fits in signed 64 bits, even by absolute summation. Every scaled entry fits in signed 128 bits. The unused center-two binomial table is still constructed. Its intermediary products before exact division are bounded by $17^2 3^{17}$, and all four power tables are bounded by $25^{17}$. The common disk implies both desired comparisons by the triangle inequality and $19/6<25/7$. If the common disk fails, both individual disks may be tried. [Bound enumeration](check_quartic_factored_disks.py) [not included]

At each step the computation has integer centers $x_i$ and a common absolute error $e$ enclosing the coefficients of an exact polynomial, up to a positive global scale. The first shift truncates toward zero, giving $e=1$ when a nonzero shift is used and zero otherwise. The centers have absolute value below $2^{50}$. The first $d-D$ coefficients, including their centers, stay exactly zero. In the Graeffe polynomial $h(\sqrt w)h(-\sqrt w)$, an ordered product contributing at position $i$ uses indices summing to $2i$. At most $D+1$ ordered terms have both indices in the support. The exact roots square at each step.

Set $B=2^{25}$ and write any signed center $x=Bh_x+l_x$ with $0\le l_x<B$. The machine uses signed arithmetic right shift and the low-bit mask. Its approximation to $xy/B^2$ is
\[
 T(x,y)=h_xh_y+\left\lfloor (h_xl_y+h_yl_x)/B\right\rfloor .
\]
For either sign of either input the difference $xy/B^2-T$ is the sum of the fractional part of the cross term and $l_xl_y/B^2$, so it belongs to $[0,2)$. A zero factor gives exactly zero. The two cross products together have absolute value below $2B^2$, and $|h_xh_y|\le B^2$. If a lane continues, $e<\max_i|x_i|<B^2$. In a true normalized coefficient product the propagated error divided by $B^2$ is at most $(2\max_i|x_i|e+e^2)/B^2\le3e$. The integer sum of signed approximations therefore has error at most $E=(D+1)(3e+2)$. This counts an off-diagonal term twice and a diagonal term once.

Let $M$ be the maximum absolute center of the newly squared polynomial. A lane with $M\le E$ is dropped. Otherwise if $M$ has more than 50 bits, divide the centers by $2^s$ and truncate toward zero. The error becomes $\lceil E/2^s\rceil+1$. If $M$ has fewer than 50 bits, multiply both centers and error exactly by $2^s$ to give the largest center 50 bits. If it has exactly 50 bits the scale stays fixed. For each retained lane the left-shifted error is strictly less than the left-shifted maximum before the next step. A downscaled error can equal or exceed the maximum, in which case the next eligibility check discards the lane. Inactive lanes take part in vector instructions with a zero propagated error. All absolute centers after renormalizing are below $2^{50}$. An unnormalized sum has magnitude less than $18(2^{50}+2)$, and the unnormalized error is at most $18(3\cdot2^{50}+2)$. The sum for the dominance test after the eligibility comparison fits in signed 64 bits as well. No sign or magnitude decision uses an overflowing product.

A lane certifies strict containment only when the leading center in absolute value exceeds the sum of all other center magnitudes plus $(D+1)e$. The support argument accounts for zero padding. The exact polynomial has strict monomial dominance on the unit circle, so Rouché's theorem places all roots strictly inside. Reversing the squarings gives the desired result on the original disk. Every input without two certified comparisons returns in full to the previous calculation. [Packed calculation](packed_disks.c) · [Signed reference](disks.c)

## Reproduction

Use the reference coefficient libraries documented in quartic-backward.md. Set CC to a C compiler that also accepts the source's C++ mode and supports the vector extensions. The controls compare coefficient vectors at 32 records from each of the 1,024 generator residues and all 266 possible physical biclique companions. The disk control uses eight further 8,192-record segments, all companions, and 3,060 synthetic polynomials including signed coefficient limits, examples failing the initial division and examples with exterior roots. The split-product control calls the actual compiled vector operation on signed integers and checks the rational error in Python.

~~~sh
CC=work/bin/cc sh solution/build_quartic_factored.sh 50
work/bin/cc -O3 -march=native -std=c11 -fPIC -shared solution/check_split_product.c -o work/test-split-products.so
OPENBLAS_NUM_THREADS=1 python solution/check_split_products.py
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_backward.py --full --path-kernel quartic-factored50-19.so --output solution/data/quartic-factored50-controls.json
OPENBLAS_NUM_THREADS=1 python solution/check_quartic_factored_disks.py --library quartic-factored50-19.so --output solution/data/quartic-factored50-disk-controls.json
~~~
