# Milestone M1: novelty check, definitions and theorems used, candidate

## 1. Novelty check (arXiv API, 2026-12-30, 13:37-14:59 UTC; scripts/arxiv_search.py, scripts/arxiv_recent.py)
* All math.DS listings submitted 2026-12-17 ... 2026-12-29 (300 most recent of 402 since 2026-12-15) and math.CA (200 of 233) were
  filtered by keywords (vector field, bifurcation, equilibrium, polycycle, saddle, unfolding, modulus, topological equivalence, ...);
  the titles that remained were read. None is about moduli of local families of planar equilibria.
* Author/phrase searches: Ilyashenko, Goncharuk, Dukov, Shilin, Filimonov, Minkov, Dorovskiy; "moderate(ly) equivalence/equivalent",
  "tears of the heart", "sparkling saddle connections", "functional invariants" AND bifurcations, "local families" AND "vector fields".
  Newest related papers: arXiv:2603.05753v1 (Diophantine "tears of the heart", March 2026), arXiv:2605.12636v1 (PC-HC families, May 2026),
  arXiv:2511.03062v2 (new invariants of TH, Nov 2025). From their abstracts all three concern semilocal/global bifurcations (polycycles), not local families.
  Only abstracts of the first two were read; 2511.03062v2 was read from its TeX source.
* No paper found that answers the question. (Absence of evidence only: the searches cover arXiv, not journals without preprints.)

## 2. Definition used
Moderate equivalence: arXiv:1804.04596v3 (Goncharuk-Ilyashenko, "Large bifurcation supports"), Definition with label def-moderate-local,
with Z_1={O}, Z_2={O~}. We use only: (i) h is a homeomorphism of parameter germs, h(0)=0; (ii) for every small alpha the map H_alpha is a
homeomorphism U -> H_alpha(U) carrying oriented orbits of v_alpha|_U to oriented orbits of w_{h(alpha)}|_{H_alpha(U)};
(iii) condition 4 of that definition: H and H^{-1} map neighbourhoods of (0,O), (0,O~) onto sets containing neighbourhoods of (0,O~), (0,O).
Nothing else (in particular no joint continuity for alpha != 0) is used, so the result will hold a fortiori for moderate equivalence.

## 3. Known results used (numbers as in the arXiv versions)
* arXiv:1506.06797v2 (Ilyashenko-Kudryashov-Schurov, Invent. Math. 213 (2018)): Theorem 3 (label thm:unst1), Lemma 1 (Asymptotic Lemma),
  Lemma lem:asym2 and Lemma lem:corr-map (Dulac maps). Idea used: two polycycles with a common broken edge and characteristic numbers on
  different sides of 1 have an invariant ratio ln(lambda_1)/ln(lambda_2). We reprove what we need.
* Dulac's asymptotics for the correspondence map of a hyperbolic saddle depending on parameters (as in lem:corr-map).

## 4. Candidate (k = 12)
Central field, weights (1,2):  x' = P4(x,y)+..., y' = Q5(x,y)+..., where the principal part is the field with first integral
|y-c1 x^2|^{l1} |y-c2 x^2|^{l2} |y-c3 x^2|^{l3}, c1<c2<c3, l_i>0, i.e. (for F=prod (y-c_i x^2))
   x' = F * sum_i l_i/(y-c_i x^2),   y' = F * sum_i 2 c_i x l_i/(y-c_i x^2).
15 monomials of lower weighted degree, 3 removed by x->x+a, y->y+bx+c, so the class has codimension 12.
Rescaling chart x=rX, y=r^2 Y. Rigid stratum T ("double eye"): the three parabolas Y=c_i X(X-1) through p1=(0,0), p2=(1,0) are invariant,
p1 and p2 have zero 1-jet and 6 hyperbolic sectors and are joined by three connections (strands 1,2,3).
Near T: p1 and p2 split into triangles of saddles; T' = all 9 connections between the 6 saddles; near T': hidden pair of polycycles
gamma_23 = (S2,S1,M), gamma_12 = (S2,S1,M') with common edge S2->S1 (see notes/double_eye.md).
Limits of the characteristic numbers along T' -> T -> 0:  ln lambda(gamma_23) = ln(l3^2/(l1 l2)), ln lambda(gamma_12) = ln(l2 l3/l1^2).
Candidate modulus m = | ln [ ln(l3^2/(l1 l2)) / ln(l1^2/(l2 l3)) ] | on the open set l2<l1, l2<l3, l3^2>l1 l2, l1^2>l2 l3.
