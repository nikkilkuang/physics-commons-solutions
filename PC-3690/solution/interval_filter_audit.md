# Interval zero tests and curvature constants

At nonzero precision an Arb ball containing zero can have nonzero radius. The predicate `a != 0` in python-flint tests strict separation. It can be false when dropping the coefficient would remove part of the admissible interval. Only `a.is_zero()` permits replacing a coefficient by the point interval zero without an algebraic identity. This applies both to finite jets and to scaled-incomplete-gamma coefficients. The corrected radial constructor retains every positive-radius coefficient. Its range takes the interval product of the coefficient and the decreasing gamma factor over the entire bin. The infinite-tail test uses the negative part of the coefficient's lower endpoint. Positive absolute-loss bounds include the full coefficient modulus. The new four-coordinate factor builder copies both endpoints of every nonzero ball into its array. [Radial arithmetic](check_axis_functional.py) · [Four-coordinate arithmetic](hermitian_local_jets.py)

For \(x>0\) set
\[
 S_j(x)=e^x x^{-j}\Gamma(j,x)=\int_1^\infty t^{j-1}e^{-x(t-1)}\,dt .
\]
Then \(S_j''=S_{j+2}-2S_{j+1}+S_j\) is nonnegative and decreasing. The primary fourth-variation chord needs all three orders for every \(j\in\{-1,0,1,3/2,5/2,4\}\). A previous implementation treated any unlisted order as the order \(-1\). It did not justify the chord remainder. The corrected evaluator has explicit branches for the six base orders and evaluates every other order directly with Arb's upper incomplete gamma function. For the base order \(-1\), integration by parts gives \(S_{-1}=1-xS_0\). All 84 combinations of the required orders and seven positive dyadic arguments were compared with the direct upper incomplete gamma calculation. The identity for the second derivative gives a pointwise upper bound on the residual's second derivative magnitude at every point of each chord via the triangle inequality. It suffices to evaluate the gamma contribution at the lower argument. The polynomial contribution is bounded by all coefficients after shifting and scaling the closed bin to \([-1,1]\). [Scaled evaluator](verify_spectral.py) · [Chord calculation](check_reflection_quartic.py) · [Standalone check](audit_interval_filters.py)

The four fourth-variation and four second-variation calculations each have two implementations. The table rounds their new upper endpoints outward. A global minimum with the specified physical restrictions can use the final column in the displacement and reflection arguments. The last two rows use the larger energy ceilings and shape hypotheses of the shear-neighborhood argument. [Fourth-variation derivation and hypotheses](reflection_transport.md) · [Second-variation derivation and hypotheses](shear_displacement.md)

| Certificate | First upper | Second upper | Usable bound |
|---|---:|---:|---:|
| Wilson fourth variation | 199.081339 | 199.023426 | 200 |
| Third-weight fourth variation | 530.214420 | 530.057016 | 531 |
| Wilson fourth variation, thick segment | 148.006570 | 148.003108 | 149 |
| Third-weight fourth variation, thick segment | 398.051190 | 398.015451 | 399 |
| Wilson Hessian at a minimizing point | 9.900001 | 9.900001 | 10 |
| Third-weight Hessian at a minimizing point | 29.700001 | 29.700001 | 30 |
| Wilson Hessian on the specified shape domain | 18.000004 | 18.000006 | 18.001 |
| Third-weight Hessian on the specified shape domain | 56.000007 | 56.000001 | 56.001 |

The two unconditional independent fourth-variation calculations each have 36 positive-width final gamma coefficients overlapping zero. Their maximum absolute upper endpoints are below \(1.08\,10^{-55}\) and \(3.89\,10^{-55}\), respectively. The computations include them. The sixteen complete outputs and the counts in the constructor and final assembly are stored together. A directed symbolic-and-numeric transport check reads the installed new values, recomputes both segment floors and both ceiling comparisons, and re-evaluates the example patch. [Sixteen curvature records](data/interval_filter_audit/) · [Installation](install_curvature_records.py) · [Transport check](check_reflection_transport.py) · [Transport record](data/reflection_quartic/transport.json)

## Earlier uses of radial coefficients

The independent coefficient-construction paths were instrumented for all 217 selected polarized models, 105 marked-line models, 40 least-plane models, 242 paired-matrix models and 65 annular models. In these constructions zero tests encountered no positive-width coefficient containing zero. Within each selected class the argument choices and called constructors appear in the audit program. These are coefficient-construction checks. The finite radial inequality traversals for these models are in their original verification records. For each of the 154 selected axial rectangles, 72 critical-floor bins, and 18 extremal-systole bins, the audit instead regenerates the finite inequalities and their sign or endpoint checks. All eight groups completed. In the 244 finite replays the check found zero positive-width overlapping coefficients. [Driver and selection](audit_heat_filters.py) · [Group records](data/interval_filter_audit/heat/)

The 35 new four-coordinate domain manifests were regenerated after the interval correction. On every saved short-charge exit a distinct checker sums the exact integer charge polynomial against Arb exponential and monomial factors over the entire saved rectangle. The source manifest hash and complete prefix tree are required. The old derivative traversals were quarantined. New derivative classifications need their own chart and patch joins. The interval correction by itself gives no conclusion about the remaining global competitors. [Domain checker](check_hermitian_local.py) · [Domain results](data/hermitian_local/domain_audit/)

## Reproduction

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python solution/audit_interval_filters.py --jobs 2
python solution/install_curvature_records.py
python solution/check_reflection_transport.py
python solution/audit_heat_filters.py axial critical extremal polar quotient plane matrix annular --jobs 2
python solution/check_hermitian_local.py domains --jobs 2
```
