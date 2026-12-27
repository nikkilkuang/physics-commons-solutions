## 12. Relation to the earlier package and to the literature

*To the earlier package of this project (submitted as Physics Commons issue #8757).* The theorem is the same. New here: (i) the gluing theorem is opened, quoted and its hypotheses are checked at the Kerr annulus (Section 4.2); the earlier package used the cokernel clause of Corvino–Schoen, Theorem 2, whose proof is written out near Minkowski data, with a remark on the changes for the general case; (ii) uniqueness and continuity in the base data are proved (Section 4.4), and the whole
projected solver is proved directly in this setting (Appendix A), including what is needed in place of the points that Chruściel and Delay leave to the reader; one step in the printed proof of their linear theorem, stated there for all test fields, is corrected for base data other than the reference data (Section 4.4); (iii) a second proof of the final step by the implicit function theorem, which needs neither a degree nor continuity in the base data (Section 6.4); (iv) proofs of the KID lemma including the extension step (Lemma 2.2, Appendix B), of Lemma 6.1 and of R1–R6 in one text; (v) the short
Corollary 10.1 on strictly future cuts. Corvino–Schoen is no longer used.

*Sources opened for this document.*
* P. T. Chruściel, E. Delay, arXiv:gr-qc/0301073v2, <https://arxiv.org/abs/gr-qc/0301073>. The quoted theorem. The arXiv page (opened 2026-12-27) gives v2 as the latest version, the journal reference Mem. Soc. Math. France 94 (2003) 1–103, and no erratum. The page numbers used here are those of v2; the printed version was not opened.
* J. Corvino, R. M. Schoen, arXiv:gr-qc/0301071v1, <https://arxiv.org/abs/gr-qc/0301071>. The method of correcting the constraints up to a finite-dimensional cokernel and removing the cokernel by a degree argument; not used as an input here.
* R. Beig, P. T. Chruściel, arXiv:gr-qc/9604040, <https://arxiv.org/abs/gr-qc/9604040>. KIDs; Section 2, equations (2.6), (2.13) and Case 2.
* M. Abdelqader, K. Lake, arXiv:1412.8757, <https://arxiv.org/abs/1412.8757>. The Weyl invariant (2.12), their (A.2); verified again by check 11.

*Related work* (full texts of the first four opened in the earlier run; in this run the sources of the first two and the abstracts of all five). A longer comparison is in the earlier package, Section I.9 of its `proof.md`.
* S. R. Green, S. Hollands, A. Ishibashi, R. M. Wald, arXiv:1512.02644, <https://arxiv.org/abs/1512.02644>. They construct perturbations with compactly supported initial data and negative canonical energy where the horizon Killing field is spacelike: a WKB approximation,
  corrected by the Corvino–Schoen technique. Their theorem is about asymptotically anti-de Sitter black holes. In the introduction they add that "by the same construction, we could obtain another perturbation" with negative energy for the stationary Killing field $T^a$, "whenever $T^a$ is spacelike".
  So a vacuum wave of negative energy in the ergoregion, as the inner wave of Section 5, is anticipated there. Section 5 differs in two points: the correction is an algebraic right inverse (Lemma 5.2), and both charges, energy and angular momentum, are computed.
* S. Hirsch, L.-H. Huang, arXiv:2510.10306, <https://arxiv.org/abs/2510.10306>. Theorem 7 and the paragraph after it: because of the ergoregion, data in a Kerr spacetime with $J\ne0$ whose boundary lies on the event horizon do not minimize the ADM mass among nearby data that satisfy the dominant energy condition (matter is allowed) and have the same Bartnik boundary data.
* S. Czimek, I. Rodnianski, arXiv:2210.09663, <https://arxiv.org/abs/2210.09663>. High-frequency perturbations and the nonlinearity of the constraints remove the obstructions to gluing in the asymptotically flat region. For example, asymptotically flat data can be glued to
  Schwarzschild data of every sufficiently large mass (abstract). Theorem A goes in the other direction: the mass of the end is lowered, and this uses a wave in the ergoregion.
* D. Xu, arXiv:2512.06918v4, <https://arxiv.org/abs/2512.06918>. The inequality for *axisymmetric* vacuum data. Theorem A does not contradict it: the two waves are not axisymmetric, and by item 4 the data can be chosen without any continuous symmetry.
* L.-H. Huang, R. Schoen, M.-T. Wang, arXiv:1008.4996, <https://arxiv.org/abs/1008.4996>. Asymptotically flat vacuum data can be perturbed to vacuum data with the same energy and linear momentum and any prescribed angular momentum
  and center of mass. So without symmetry the angular momentum of the end is not tied to the interior. Theorem A is a different statement: it keeps the angular momentum of the end equal to that of the horizon and lowers the mass.

## 13. Limitations

* $\varepsilon_0$ is not quantified, and $m$ is only slightly smaller than $1$. The proof as written would give an extremely small $\varepsilon_0$: at the inner edge of $\mathcal C$, $x=5\cdot10^{-4}$, so the weight $\psi^{-2}=e^{2/x}$ reaches $e^{4000}$ there.
* Only $M=1$, $a=3/5$ is treated.
* The Corollary excludes every $J$ that is determined by the fields or jets at $S$ and has the Kerr–Newman value on Kerr–Newman horizons. It does not exclude a $J$ that also depends on the exterior (Section 9, *Scope*).
* Only the negative half of the second question of the problem is addressed (Section 9). No sufficient condition is claimed.
* The proof was written and checked by AI agents (reviews in the folder `reviews/` of the package). No human has checked it.

