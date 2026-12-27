# Changes against `solution_as_reviewed_round6.md`

Deleted text: `[-...-]`; inserted text: `{+...+}`. Line numbers refer to the new text.

## Change 1: Theorem A, self-contained: a Kerr horizon collar with a lighter Kerr end of the same angular momentum (from line 5)

**Status: Theorem A is proved here unconditionally.  ... calculations listed in Section 11. Reviewed in [-five-]{+several+} rounds by AI reviewers with fresh context (`reviews/`). No human has checked it.**

## Change 2: 9. The Corollary and exterior conditions (from line 644)

*Scope.* The Corollary excludes every $J$ that  ... Kerr–Newman value on cross-sections of Kerr–Newman horizons. [-This is-]{+So+} the [-stricter-]{+answer+} [-version-]{+to the first question+} of the [-problem,-]{+problem is negative in its stricter version,+} in which $J$ has to be computed ...  for it too, with the same numbers.

## Change 3: 11. Verification (from line 883)

* *Solver.* For $\varepsilon=10^{-4}$ the successive corrections  ...  $x_{\min}=0.04$, it is not resolved.
* *Charges.*{+ For the same $\varepsilon$,+} $\mathcal P(\Phi(U))/\varepsilon=(-0.9999965,\,0.0000000)$, and $(-0.9999966,\,0.6000000)$ if $a$ is ... and one of another AI reviewer, confirm [-this-]{+the+} [-from-]{+first and+} the [-values-]{+third+} of [-the-]{+these+} [-corrected-]{+values from+} $g$ and $K$ at the nodes alone, with their own formulas for the constraints.{+ For $1.95<r<5$ and $10<r<21.8$ they find at most $2\cdot10^{-8}$, the size of their rounding errors. The value on the finer mesh was confirmed by my program only.+} The mass is $1+5.48\,s^2$. It goes up, ... the waves and other non-axisymmetric data; sources {+outside $5<r<10$, in particular +}near {+tube 1 ($r_1=1.8036$; +}the[- inner edge (the-] trial functions vanish for [-$r<1.845$,-]{+$r<1.845$)+} and {+near +}tube [-1-]{+2+} [-is at $r_1=1.8036$);-]{+($r_2=20.208$);+} items 2 and 4 of Proposition 4.2. ... one of Section 3 the iteration contracts [-in-]{+as well (first factor $1.9\cdot10^{-5}$, against $2.2\cdot10^{-5}$), but+} the [-same-]{+mesh+} [-way,-]{+must+} [-but-]{+be much finer: on+} a [-finer-]{+mesh+} [-mesh-]{+that+} is [-needed.-]{+five times finer than the first one, (4.1) holds with relative error at most $1.4\cdot10^{-3}$ for $1.95<r<21.4$ (median at most $5.7\cdot10^{-5}$).+} Code and outputs: `verify/evidence_kerr_solver/`.
