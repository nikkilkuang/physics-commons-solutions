# PC-5396: which extreme rays of the five-variable Shannon cone are entropic or almost entropic

## 1. Result

Γ₅ is the cone of normalized monotone submodular functions h on the nonempty subsets of N={1,…,5} (31 coordinates, 85 elemental facets). It has 117,983 extreme rays in 1,320 orbits under permutations of N. A ray is *entropic* if a nonzero vector on it is the vector of joint Shannon entropies of five finite random variables, and *almost entropic* if it lies in the closure of the set Γ₅* of all such vectors.

**Theorem.** For an extreme ray of Γ₅ the following are equivalent: (i) it is almost entropic; (ii) it is entropic; (iii) it contains the rank function S ↦ dim(Σ_{i∈S} V_i) of five subspaces V₁,…,V₅ of a vector space over GF(2), GF(3) or GF(5).

| outcome | orbits | rays | certificate |
|---|---|---|---|
| entropic | **139** | **6,383** | explicit subspaces: GF(2) 124 orbits / 6,206 rays, GF(3) 13 / 175, GF(5) 2 / 2 |
| almost entropic but not entropic | **0** | **0** | |
| not almost entropic | **1,181** | **111,600** | explicit valid linear inequality violated by the ray: ZY 1,155 / 109,870; E1 15 / 890; E2 2 / 120; J 5 / 420; F 3 / 240; C 1 / 60 |
| undecided | **0** | **0** | |

"Entropic" includes "almost entropic", and "not almost entropic" includes "not entropic", so the table answers both questions for every orbit. (The closure of Γ₅* is a cone; so it contains a whole ray as soon as it contains one nonzero vector of it.) The field is the one in which a representation was found; whether a smaller field works was not examined.

The certificate of every orbit is in `data/classification.json` (readable version: `data/classification.csv`). `verify.py` (standard library, exact integers, less than 10 s) checks all certificates. It also reads every formula displayed in the proofs 5.2–5.4 from this file and checks each of the relations exactly.

*What is new* is stated in section 7. In short: 1,165 exclusions, the 138 tight linear types and the non-entropicity of the remaining 16 types were known. Six of these 16 types were also known not to be almost entropic, and for six more this follows from a published inequality. The new conclusion is that the last four types, 333, 419, 612 and 1313, are not almost entropic either. It is proved twice: by two inequalities (5.3, 5.4) that are not implied by the published inequalities compared in section 7, and by a short argument from published results (5.5).

**Conventions.** S∪T is written ST, i means {i}. For any function h with h(∅)=0 put h(X|Z)=h(XZ)−h(Z) and I(X;Y|Z)=h(XZ)+h(YZ)−h(XYZ)−h(Z). Vectors h are listed by subset size, then lexicographically. "Type t" is the number t=1..1319 of the tight type in the catalogue of Boege, Bolt and Studený (BBS, arXiv:2402.14053); "orbit k" is my index k=0..1319 (orbit 0 is the modular ray). A *representative* is the lexicographically largest vector of an orbit, so its labels usually differ from those of the catalogue vector.

## 2. The list of extreme rays

Every extreme ray is either one of the five modular rays r_i(S)=[i∈S] (one orbit) or *tight*, h(N)=h(N∖i) for all i. (If m_i=h(N)−h(N∖i), then h−Σ m_i r_i is again in Γ₅; so an extreme ray that is not tight is some r_i.) Tight functions satisfy h(S)=h(N) for |S|=4 and form a 26-dimensional cone with the 80 inequalities I(i;j|K)≥0.

Two programs compute the extreme rays of this cone: my own double-description code (`enum/dd.c`) and Normaliz (`enum/run_normaliz.py`). Both give the same 117,978 vectors; with the modular rays this makes 117,983. `enum/orbits.py` forms the orbits: 1,319+1=1,320. Checks:

* every representative satisfies the 85 elemental inequalities, and its tight ones have rank 30, so it spans an extreme ray (`verify.py`, part A);
* the counts 117,983 and 1,320 agree with Table 1 of arXiv:2509.12439 (the listed vectors are pairwise different extreme rays, so no ray is missing if that published number is right);
* the 1,319 tight types correspond one-to-one to the 1,319 vectors of the BBS catalogue, as redistributed in the PC-5395 repository of D. Hernandez (section 7); the correspondence is the table `enum/type_numbers.txt`, checked by `enum/map_catalogue.py`;
* under permutations and polymatroid duality h*(S)=Σ_{i∈S}h(i)+h(N∖S)−h(N) the 1,319 types form 672 classes, the number given for n=5 in Table I of arXiv:2410.15502 (`enum/dual_check.py`).

**Completeness** is checked separately (`enum/adjacency_check.py`). The tight cone is pointed, so its extreme rays and two-dimensional faces are the vertices and edges of a polytope. The graph of a polytope is connected: for a linear function with a unique maximum at the vertex v, every other vertex has a neighbour with a larger value, so an increasing path leads to v. A nonempty set of extreme rays that contains all neighbours of its members is therefore the full set. The list is invariant under permutations, so it suffices to take one representative r per orbit. The neighbours of r are read off from the extreme rays of the local cone {y : a_i·y≥0, i∈T} modulo r, where T is the set of inequalities tight at r; this is a much smaller problem (median: 30 inequalities). Result: the 1,319 representatives have 383,289 neighbours, all in the list. The local cones were computed with two programs, Normaliz and `enum/dd.c`, and the results agree in all 1,319 cases. As a further check, (neighbours of r_a in b)·|a| = (neighbours of r_b in a)·|b| holds for all 74,779 ordered pairs (a,b) of adjacent orbits. This double counting shows an error at one end of an edge; it would not show an edge missed at both ends or a missed neighbour outside the list. Those errors are covered by the comparison of the two programs. The reviewers repeated the whole check with their own programs and found the same number of neighbours (`reviews/`).

*Relation to four variables* (`enum/four_variables.py`). The 11 orbits with a trivial variable (h(i)=0) are the 11 classes of the 41 extreme rays of Γ₄. Ten are entropic. The remaining one, type 1034 with 30 rays, consists of the six exceptional (Vámos) rays of Γ₄ with a trivial fifth variable; it violates ZY.

The five rays registered in PC-5395 are the following orbits (`enum/pc5395_map.py`; "p=21435" means that label i of my representative is label p(i) of the registered vector):

| registered ray | orbit | p | outcome |
|---|---|---|---|
| 333 | 274 | 21435 | not almost entropic (F; also C) |
| 419 | 585 | 12354 | not almost entropic (F; also C) |
| 612 | 232 | 15234 | not almost entropic (F; also C) |
| 874 | 337 | 13245 | not almost entropic (E2; also F) |
| 1313 | 443 | 41235 | not almost entropic (C) |

## 3. Entropic rays

If V₁,…,V₅ are subspaces of GF(p)^d, given by spanning vectors, and Z is uniform on GF(p)^d, let X_i be the tuple of scalar products of Z with the spanning vectors of V_i. Then H(X_S)=rank(V_S)·log p for every S. So a ray that contains such a rank function is entropic.

For 139 orbits `data/classification.json` lists five sets of vectors over GF(2), GF(3) or GF(5) with rank(V_S)=h(S) for all 31 subsets S (no scaling is needed). They were found by randomized search (`linear/find_linear.py`) and are checked by exact elimination over GF(p) in `verify.py`, part B.

* GF(2): 124 orbits, 6206 rays. Types: modular, 88, 91, 94, 101, 104, 106, 107, 111, 116, 120, 152, 153, 155, 338, 341, 342, 347, 356, 363, 366, 369, 371, 374, 382, 386, 389, 391, 402, 414, 417, 420, 423, 425, 428, 431, 434, 444, 445, 458, 489, 496, 499, 505, 567, 568, 594, 595, 600, 601, 602, 606, 625, 845, 877, 890, 899, 900, 909, 928, 937, 963, 983, 1001, 1008, 1011, 1012, 1093, 1126, 1135, 1140, 1144, 1150, 1156, 1161, 1162, 1177, 1182, 1183, 1184, 1186, 1190, 1195, 1196, 1200, 1204, 1205, 1206, 1215, 1236, 1245, 1246, 1249, 1251, 1253, 1254, 1255, 1256, 1258, 1260, 1261, 1262, 1263, 1264, 1270, 1272, 1273, 1276, 1278, 1282, 1289, 1293, 1294, 1295, 1299, 1300, 1302, 1304, 1305, 1306, 1314, 1317, 1318, 1319 
* GF(3): 13 orbits, 175 rays. Types: 86, 141, 156, 383, 452, 1148, 1152, 1155, 1158, 1259, 1267, 1296, 1301 
* GF(5): 2 orbits, 2 rays. Types: 1153, 1303

A single field would also do after scaling: according to Dougherty, Freiling and Zeger (arXiv:0910.0284, paragraph after the count of 162 types), every extreme ray of the cone of five-variable linear rank functions has, up to a scalar multiple, integer matrices that represent it over any field. This is not used here.

18 of the 139 orbits (154 rays) are *matroidal* (h(i)≤1 for all i): rank functions of connected matroids on at most five elements, extended by loops. No matroidal extreme ray of Γ₅ is non-entropic. The step "representable over F_q ⇒ (log q)·r is an entropy vector" for matroids is also recalled in He and Chen, arXiv:2612.38333, section II-A; that paper classifies two-dimensional faces spanned by two matroidal rays, not single non-matroidal rays.

## 4. Tools for the exclusions

A linear inequality Σ_T c_T x(T)≥0 (sum over the nonempty T⊆{1..n}) is called *valid* if it holds for the entropy function x of any n finite random variables.

**Lemma 1 (closure).** A valid inequality holds on the closure of the set of entropy vectors. Hence a ray that violates a valid inequality is not almost entropic. (Continuity.)

**Lemma 2 (grouping).** Let Σ_T c_T x(T)≥0 be valid and let S₁,…,S_n be nonempty subsets of N, overlaps allowed. Then Σ_T c_T h(⋃_{i∈T}S_i) ≥ 0 for every almost entropic h on N.
*Proof.* If h is the entropy function of X₁,…,X₅, apply the inequality to the n random variables X_{S_1},…,X_{S_n}. Then use Lemma 1. ∎

An *instance* of an inequality is given by (S₁,…,S_n). Its *value* on a vector h is the side claimed to be larger minus the other side; a negative value means that the ray of h violates the inequality. (Conditioning on further variables gives nothing new: for each of the six inequalities below the coefficients c_T sum to 0, so the conditional instance Σ_T c_T[h(K∪⋃_{i∈T}S_i)−h(K)] is the instance (S₁∪K,…,S_n∪K).)

**Lemma 3 (conditionally i.i.d. copies).** Let X_V be a finite random vector, A,G⊂V disjoint and k≥1. There are A₁,…,A_k, defined jointly with X_V, such that, with A₀=A,
(a) given X_G, the variables A₁,…,A_k and X_{V∖G} are mutually independent;
(b) the law of (X_G,A₀,A₁,…,A_k) is invariant under all permutations of A₀,…,A_k.
*Proof.* Put p(x_V,a₁..a_k)=p(x_V)∏p_{A|G}(a_i|x_G). ∎

For the entropy function h of all these variables this gives the equalities

* *(ind)* h(GP₀…P_k)−h(G)=Σ_i[h(GP_i)−h(G)] for P₀⊆V∖G and P_i⊆A_i,
* *(iso)* h(S)=h(S') if S⊆G∪A₀…A_k and S' is obtained from S by permuting the copies.

The construction can be iterated. For k=1 it is the Copy Lemma (Zhang–Yeung; see arXiv:2509.12439). For several copies it is known as well: "book extension" (L. Csirmaz, arXiv:1312.6490), "n,m-copy" (arXiv:2512.23316, Definition 1), and the constructions in arXiv:2512.02767 (proof of Lemma E) and arXiv:2607.16773 (Construction 1).

**Lemma 4.** Let Y=(A₁,…,A_j) be conditionally i.i.d. copies of A over G and G=PQ. Then I(Y;P|Q) ≤ j·I(A;P|Q).
*Proof.* h(Y|PQ)=j·h(A|PQ) by (ind) and (iso), and h(Y|Q)≤Σ_i h(A_i|Q)=j·h(A|Q) by (iso). ∎ (This is Lemma 4(c) of arXiv:2607.16773.)

**Certificates.** To prove a relation between entropies of the original variables and the copies, it is enough to give nonnegative integers m, integers z and a positive integer "scale" such that, identically in all entropies,

scale·(larger side − smaller side) = Σ m·I(i;j|K) + Σ z·(equality from (ind) or (iso)).

(In general, multiples of h(i|all other variables) can be needed as well; here they are not.) `data/inequalities.json` contains such a certificate for each of the six inequalities below, and `data/handproofs.json` for every relation displayed in 5.2–5.4 that is not a mere rearrangement. They were found by linear programming (`search/copyproof.py`, `search/statements.py`; HiGHS, then rounding and an integer check). `verify.py` checks them with its own code.

## 5. The inequalities

In 5.1–5.4, A,B,C,D,E are arbitrary finite random variables and h is their entropy function, extended to the copies. Every inequality proved there holds for limits of entropy vectors by Lemma 1 and for groups of variables by Lemma 2.

### 5.1 Published four-variable inequalities

With `Ing := I(A;B|C)+I(A;B|D)+I(C;D)−I(A;B)`:

* **ZY**: `Ing+I(B;C|A)+I(A;C|B)+I(A;B|C) ≥ 0`. The Zhang–Yeung inequality.
* **E1**: `2Ing+I(B;C|A)+3I(A;C|B)+3I(A;B|C) ≥ 0`.
* **E2**: `2Ing+I(A;B|C)+3I(A;C|B)+3I(B;C|A) ≥ 0`.

ZY is the case E=B of the inequality J proved in 5.2. For E1 and E2 I give no written proof, only certificates in the data files: E1 from two i.i.d. copies of A over BC, E2 from two i.i.d. copies of C over AB. In the literature:

* ZY is stated in arXiv:2509.12439 (claim "Zhang-Yeung inequality" in the subsection "New entropy inequalities") and in arXiv:1104.3602 (section "The Zhang-Yeung Inequality").
* E1 and E2 are the members k=2 of two infinite families that arXiv:2512.02767 (remark on non-asymptotic versions of its theorems on conditional Ingleton inequalities) and arXiv:1207.5742 (proof of Theorem 2, series (iii) with E=B and series (i) with E=D) attribute to F. Matúš (2007).
* E1 is also the case s=2 of the first list that Dougherty, Freiling and Zeger quote from Matúš in arXiv:1104.3602 (s=1 is ZY), and the case z=c, k=2 of Theorem 22 of arXiv:2512.23316. E2 is also the case z=c, k=2 of the family displayed after that theorem and of the claim on 5-variable inequalities for each k≥0 in arXiv:2509.12439.

`search/published_forms.py` compares these printed forms with ZY, E1, E2 exactly. I did not open the papers of Zhang–Yeung and Matúš themselves.

The five-variable inequality of Makarychev, Makarychev, Romashchenko and Vereshchagin (MMRV), [A,B,C,D]+I(A;B|Z)+I(A;Z|B)+I(B;Z|A) ≥ 0, contains ZY as the case Z=C. Evaluated on all instances in the two forms used in arXiv:2512.23316 (Ingleton expression [A,B,C,D]=Ing or [A,C,B,D]) it excludes the same 1,155 orbits as ZY and, in the second form, also type 729, which E1 excludes (`search/mmrv.py`; this program also confirms the 1,155 orbits of ZY independently of the search described in section 6). It is not used below.

### 5.2 Inequality J (one copy)

> **J.** `I(A;B) ≤ 2α+β+γ+I(C;D)+I(B;C|DE)+I(A;E|D)`, where `α := I(A;B|C)`, `β := I(A;C|B)`, `γ := I(B;C|A)`.

For E=B this is ZY. *Proof.* Let `U := copy of A over BC`. So (U,B,C)∼(A,B,C) and `I(U;ADE|BC) = 0`.

* (J1) `I(A;U) ≤ I(AD;U) = I(U;D)+I(A;U|D)` and `I(A;U|D) ≤ I(A;EU|D) = I(A;E|D)+I(A;U|DE)`.
* (J2) `I(U;D) ≤ I(CU;D) = I(C;D)+I(U;D|C)`.
* (J3) `I(A;U|DE) ≤ I(AB;U|DE) = I(B;U|DE)+I(A;U|BDE)` and `I(B;U|DE) ≤ I(B;CU|DE) = I(B;C|DE)+I(B;U|CDE)`.
* (J4) `I(U;D|C)+I(B;U|CDE) ≤ I(U;BDE|C) = I(U;B|C)+I(U;DE|BC) = α`.
* (J5) `I(A;U|BDE) ≤ I(ACDE;U|B) = I(C;U|B)+I(ADE;U|BC) = β`.
* (J6) Together, `I(A;U) ≤ I(C;D)+I(A;E|D)+I(B;C|DE)+α+β`.

For the lower bound:

* (J7) `I(A;U) = I(ABC;U)−I(BC;U|A) = I(BC;U)−I(BC;U|A) = I(A;BC)−I(U;BC|A)`. The second equality holds because U is independent of A given BC, the third by exchanging U and A.
* (J8) `I(U;BC|A) = I(U;B|A)+I(U;C|AB)`, where `I(U;B|A) ≤ I(CU;B|A) = γ+I(U;B|AC) ≤ γ+I(U;AB|C) = γ+α` and `I(U;C|AB) ≤ I(U;AC|B) = β`.
* (J9) `I(A;BC) = I(A;B)+β`, hence `I(A;U) ≥ I(A;B)−α−γ`.

(J6) and (J9) give J. ∎

*Origin.* I did not find J in the sources listed at the end. It is a routine consequence of one copy step, and BBS had already excluded the types that it settles here. So I do not claim it as a new result. It does not follow from the published inequalities that I compared: the types 346, 492, 973 and 1000 violate J, but they satisfy the inequalities of Ingleton type, the four one-copy inequalities of arXiv:2509.12439, Claim 44 (iii), the 53 auxiliary inequalities printed inside the proofs of arXiv:1104.3602, and the inequality of issue #10743, each for all groupings (section 6, item 2 of "New here" in section 7, and the scripts search/mmrv.py and search/compare_published.py). Type 981 violates J and also two of the 53 auxiliary inequalities.

### 5.3 Inequality F (two i.i.d. copies)

> **F.** `2CDM+5(δ₁+δ₂)+I(B;CD|A) ≥ 0`, where `CDM := I(A;CDE)+I(B;C|E)−I(A;C|E)−I(A;BCD)`, `δ₁ := I(A;CD|B)`, `δ₂ := I(A;B|CD)`.

*Proof.* Let `A₁,A₂ := i.i.d. copies of A over BCD`, `U₁ := A₁`, `U₂ := A₁A₂`. In (F1)–(F4), j is 1 or 2 and `U := U_j`.

* (F0) `CDM = h(A|BCD)−h(C|BE)+h(C|AE)−h(A|CDE)`, by expanding.
* (F1) `I(C;U|BE) ≤ I(CDE;U|B) = I(CD;U|B)+I(E;U|BCD) = I(CD;U|B) ≤ jδ₁`, by Lemma 4 with P=CD, Q=B.
* (F2) `I(A;U|CDE) ≤ I(ABE;U|CD) = I(B;U|CD)+I(AE;U|BCD) = I(B;U|CD) ≤ jδ₂`, by Lemma 4 with P=B, Q=CD.
* (F3) `0 ≤ I(A;E|U)+I(B;C|EU)+I(C;U|AE)+I(A;D|CEU) = h(A|U)−h(C|BEU)+h(C|AE)−h(A|CDEU)`, by expanding.
* (F4) By (F1) and (F2), `h(C|BEU) ≥ h(C|BE)−jδ₁` and `h(A|CDEU) ≥ h(A|CDE)−jδ₂`. So (F3) and (F0) give `0 ≤ CDM+jδ₁+jδ₂+h(A|U)−h(A|BCD)`.
* (F5) By (iso) `h(AU₁) = h(U₂)` and `h(U₁) = h(A)`. So `h(A|U₁)+h(A|U₂) = h(AU₂)−h(A) = h(U₂|A)`. By (ind) and (iso) `2h(A|BCD) = h(U₂|BCD) = h(U₂|ABCD)`. Hence `h(A|U₁)+h(A|U₂)−2h(A|BCD) = I(U₂;BCD|A)`.
* (F6) `I(U₂;BCD|A) = I(U₂;B|A)+I(U₂;CD|AB)`. Here `I(U₂;CD|AB) ≤ I(U₂;ACD|B) = I(U₂;CD|B) ≤ 2δ₁`, and `I(U₂;B|A) ≤ I(CDU₂;B|A) = I(B;CD|A)+I(U₂;B|ACD)` with `I(U₂;B|ACD) ≤ I(U₂;AB|CD) = I(U₂;B|CD) ≤ 2δ₂`.
* (F7) Adding (F4) for j=1 and j=2 and using (F5), (F6): `0 ≤ 2CDM+3(δ₁+δ₂)+I(B;CD|A)+2(δ₁+δ₂)`. ∎

*Origin.* That the types 333, 419 and 612 are not entropic was proved with one common-information variable W of B and CD for A (in the instances used here) in issue #504 by J.-H. Han and, independently, in the PC-5395 repository of D. Hernandez (section 7). The conditional statement "δ₁=δ₂=0 ⇒ CDM≥0" for entropy vectors, the name CDM and the four-term sum (F3) with W in place of U are from that repository. The variable W exists for almost entropic vectors too (section 5.5), so the conditional statement also holds for them. The proof of that fact builds W from a growing number of conditionally i.i.d. copies, followed by an Ahlswede–Körner reduction, and uses that certain gaps telescope. The proof above uses the same idea with two copies and without W. What is added here is the unconditional inequality F with explicit constants, which is not implied by the published inequalities compared in section 7.

### 5.4 Inequality C (nested copies)

> **C.** `2I(CD;E) ≤ 2I(AC;E)+3I(D;BE|A)+3e₁+5e₂+5e₃+3e₄+3e₅`, where `e₁ := I(B;C|DE)`, `e₂ := I(C;D|BE)`, `e₃ := I(B;D|CE)`, `e₄ := I(A;D|BE)`, `e₅ := I(A;E|D)`.

*Proof.* Let `U := copy of C over BDE`. So (U,B,D,E)∼(C,B,D,E) and `I(U;AC|BDE) = 0`. Put `X := EU`. Let `A₁,A₂ := i.i.d. copies of A over DEU`, `Y₁ := A₁`, `Y₂ := A₁A₂`. Given DX, the variables A₁, A₂ and the triple ABC are mutually independent; in particular `I(Y₂;ABC|DX) = 0`. Put `d₁ := I(A;D|X)`, `d₂ := I(A;X|D)`, `d₃ := I(C;D|X)`.

*Step 1: d₁, d₂, d₃ are small.*

* (C1) `d₁ ≤ I(AB;D|EU) = I(B;D|EU)+I(A;D|BEU)`. Here `I(B;D|EU) = e₃` by (iso), and `I(A;D|BEU) ≤ I(A;DU|BE) = e₄+I(A;U|BDE) = e₄`. So `d₁ ≤ e₃+e₄`.
* (C2) `d₂ = I(A;E|D)+I(A;U|DE) ≤ e₅+I(AB;U|DE) = e₅+I(B;U|DE)+I(A;U|BDE) = e₅+e₁`.
* (C3) `d₃ ≤ I(BC;D|EU) = e₃+I(C;D|BEU) ≤ e₃+I(C;DU|BE) = e₃+e₂`.

*Step 2: one inequality for each number of copies.* In (T) and (C4)–(C14), j is 1 or 2 and `Y := Y_j`. The claim is

* (T) `I(CD;E)−I(AC;E)−I(D;BE|A) ≤ h(A|Y)−h(A|DX)+(j−1)(d₁+d₂)+d₃+e₂`.

Proof of (T):

* (C4) `I(Y;X|D) ≤ jd₂`, by Lemma 4 with P=X, Q=D.
* (C5) `I(Y;D|X) ≤ jd₁`, by Lemma 4 with P=D, Q=X.
* (C6) `I(Y;DX|A) = I(D;BE|A)−I(D;BE|AY)+I(Y;X|AD)+I(Y;D|ABE)`, because `I(Y;DX|A) = I(Y;D|A)+I(Y;X|AD)` and `I(Y;D|A)−I(Y;D|ABE) = I(D;BE|A)−I(D;BE|AY)`.
* (C7) `I(D;U|ABEY)+I(Y;D|ABE) = I(D;UY|ABE) = I(D;U|ABE)+I(D;Y|ABX) ≤ e₂+I(Y;D|AX)`. Here `I(D;U|ABE) ≤ I(AD;U|BE) = I(D;U|BE)+I(A;U|BDE) = e₂`, and `I(D;Y|ABX) ≤ I(BD;Y|AX) = I(D;Y|AX)+I(B;Y|ADX) = I(D;Y|AX)`.
* (C8) `I(CD;E) ≤ I(CDY;E) = I(CY;E)+I(D;E|CY) ≤ I(AC;E)+I(Y;DX|A)+I(D;X|Y)+d₃`. Here `I(CY;E) ≤ I(ACY;E) = I(AC;E)+I(Y;E|AC)` and `I(Y;E|AC) ≤ I(Y;CDX|A) = I(Y;DX|A)`. Moreover `I(D;E|CY) ≤ I(D;CX|Y) = I(D;X|Y)+I(D;C|XY)` and `I(D;C|XY) ≤ I(DY;C|X) = d₃+I(Y;C|DX) = d₃`.
* (C9) `I(D;X|AY) ≤ I(D;BX|AY) = I(D;BE|AY)+I(D;U|ABEY)`.
* (C10) `I(D;X|Y)−I(D;X|AY) = I(A;D|Y)−I(A;D|XY) = I(A;DX|Y)−I(A;X|DY)−I(A;D|XY)`, and `I(A;DX|Y) = h(A|Y)−h(A|DX)` because A and Y are independent given DX.
* (C11) `I(Y;X|AD)−I(A;X|DY) = I(Y;X|D)−d₂ ≤ (j−1)d₂`, because `d₂+I(Y;X|AD) = I(AY;X|D) = I(Y;X|D)+I(A;X|DY)`.
* (C12) In the same way `I(Y;D|AX)−I(A;D|XY) = I(Y;D|X)−d₁ ≤ (j−1)d₁`.
* (C13) Insert (C6), (C10) and (C9) into (C8). The terms ±I(D;BE|AY) cancel: `I(CD;E) ≤ I(AC;E)+I(D;BE|A)+[I(Y;X|AD)−I(A;X|DY)]+[I(D;U|ABEY)+I(Y;D|ABE)−I(A;D|XY)]+h(A|Y)−h(A|DX)+d₃`.
* (C14) The first bracket is at most (j−1)d₂ by (C11). By (C7) and (C12) the second satisfies `I(D;U|ABEY)+I(Y;D|ABE)−I(A;D|XY) ≤ e₂+(j−1)d₁`. This gives (T).

*Step 3: summation over j=1,2.*

* (C15) As in (F5), by (ind) and (iso), `h(A|Y₁)+h(A|Y₂)−2h(A|DX) = I(Y₂;DX|A)`.
* (C16) `I(Y₂;DX|A) ≤ I(D;BE|A)+2d₁+2d₂+e₂`. This is (C6) for j=2 without the term −I(D;BE|AY₂): `I(Y₂;X|AD) ≤ I(Y₂;AX|D) = I(Y₂;X|D) ≤ 2d₂`, and by (C7) `I(Y₂;D|ABE) ≤ e₂+I(Y₂;D|AX)` with `I(Y₂;D|AX) ≤ I(Y₂;AD|X) = I(Y₂;D|X) ≤ 2d₁`.
* (C17) Adding (T) for j=1 and j=2 and using (C15), (C16): `2[I(CD;E)−I(AC;E)−I(D;BE|A)] ≤ I(D;BE|A)+3(d₁+d₂)+2d₃+3e₂`. By (C1)–(C3), `3(d₁+d₂)+2d₃+3e₂ ≤ 3(e₃+e₄+e₁+e₅)+2(e₂+e₃)+3e₂ = 3e₁+5e₂+5e₃+3e₄+3e₅`. ∎

*Origin.* Issue #504 proves that ray 1313 is not entropic with one common-information variable, conditioned on a further variable, and an argument with conditional laws. The repository of D. Hernandez does it with two nested common-information variables. Here U plays the role of the first and Y₁, Y₂ that of the second (with another choice of variables).

### 5.5 A second proof for the types 333, 419, 612, 1313

For the four types that were open, the exclusion also follows in a few lines from published results. This proof does not use the inequalities J, F and C. From 5.3 and 5.4 it takes only the notation and the identities (F0) and (F3).

**Fact.** Let h be almost entropic and let A, X, Y be groups of its variables with I(A;X|Y)=I(A;Y|X)=0. Then h extends to an almost entropic vector with one more variable W such that h(W|X)=h(W|Y)=0 and I(A;XY|W)=0.

This is Corollary G of Matveev and Romashchenko, arXiv:2512.02767v2 ("Lemma 1 holds for almost-entropic points"); that other variables may be present is part of their Corollary F. It also follows from L. Csirmaz, arXiv:2607.16773: by Construction 2 a) and Lemma 7 there, for every k≥2 there is an almost entropic extension with h(W|XY)=0, h(W|X)+h(W|Y)≤I(X;Y)/k and I(A;XY|W)≤2I(X;Y)/k. (The hypothesis of Lemma 7, I(A;X|Y)+I(A;Y|X)≤I(X;Y)/k², holds for every k because the left side is 0. The lemma is stated for four or six variables, but its proof uses only Construction 2, which allows any number.) Since h(W)≤h(XY), a subsequence converges for k→∞. Both papers state the result for single variables A, X, Y; so the groups are first added to h as new single variables, which keeps h almost entropic. For entropy vectors the Fact is Lemma 8 of Studený, arXiv:2012.04092.

I call W *the common part of X and Y for A*. Almost entropic vectors satisfy Shannon's inequalities, and nothing else is used in the following.

*Types 333, 419, 612.* Use the instances of F in the table of section 6. There δ₁=δ₂=0 and CDM=−1. Suppose that h is almost entropic. Because of δ₁=δ₂=0 there is a common part W of B and CD for A. As I(A;BCD|W)=0 and W is a function of BCD, `h(A|W) = h(A|BCD)`. As W is a function of B and also of CD, `h(C|BEW) = h(C|BE)` and `h(A|CDEW) = h(A|CDE)`. So (F3) with W in place of U, `0 ≤ I(A;E|W)+I(B;C|EW)+I(C;W|AE)+I(A;D|CEW) = h(A|W)−h(C|BEW)+h(C|AE)−h(A|CDEW)`, together with (F0) gives `0 ≤ CDM`. This is a contradiction. ∎

*Type 1313.* Use the instance of C in the table of section 6. There e₁=…=e₅=0, I(CD;E)=2, I(AC;E)=0 and I(D;BE|A)=1. Suppose that h is almost entropic.

1. Because of e₂=e₃=0 there is a common part W of BE and CE for D. Put `X := EW`.
2. `I(BC;D|X) ≤ I(BCE;D|W) = 0`.
3. `I(A;D|X) ≤ I(B;D|X)+I(A;D|BX) = I(A;D|BE) = e₄ = 0`. (By 2 the first term is 0. BX and BE determine each other, because W is a function of BE.)
4. `I(A;X|D) = e₅+I(A;W|DE) ≤ I(B;W|DE)+I(A;W|BDE)`. Here `I(A;W|BDE) = 0` because W is a function of BE, and `I(B;W|DE) ≤ I(B;C|DE) = e₁ = 0` because W is a function of CE. So `I(A;X|D) = 0`.
5. By 3 and 4 there is a common part V of D and X for A. It is a function of D and also of BE.
6. `I(CD;E) = I(CV;E)+I(D;E|CV)`, because V is a function of D. Here `I(CV;E) ≤ I(AC;E)+h(V|A)`, because I(CV;E) is at most I(ACV;E), which is I(AC;E)+I(V;E|AC). As V is a function of X, and by 2, `I(D;E|CV) ≤ I(D;CX|V) = I(D;X|V)+I(D;C|X) = I(D;X|V)`. As I(A;DX|V)=0 and X is a function of BE, `I(D;X|V) ≤ I(D;AX|V) = I(D;X|AV) ≤ I(D;BE|AV)`.
7. `h(V|A)+I(D;BE|AV) = I(D;BE|A)`, because V is a function of D and of BE.

Together, `I(CD;E) ≤ I(AC;E)+I(D;BE|A)`, that is 2 ≤ 1. This is a contradiction. ∎

`second_proof.py` checks this argument exactly. It reads the displayed relations from this file and finds for each of them an integer certificate from Shannon's inequalities, the premises (δ₁=δ₂=0 or e₁=…=e₅=0) and the equations that define W and V; the equations for V are used only from step 6 on. (It needs scipy and highspy.)

*Origin.* For entropy vectors these arguments are known. For 333, 419 and 612 the use of W is due to issue #504 (J.-H. Han) and, independently, to the repository of D. Hernandez. The four-term sum and the argument for 1313 with two nested variables are from that repository (for 1313 with another choice of W). What is changed here is that the Fact replaces the lemma for entropy vectors. According to the literature review in `reviews/`, which evaluated the certificates of that repository, the same argument excludes all 16 types left open by BBS.

## 6. The 1,181 excluded orbits

**ZY.** 1,155 orbits violate an instance of ZY. The instances are listed in `data/classification.csv`.

**The other 26 orbits.** `F(5, 1, 4, 3, 2)` means the instance A=5, B=1, C=4, D=3, E=2 of F on the representative h; 45 is the pair {4,5}.

| type | orbit | rays | h: singles / pairs / triples / quadruples / N | certificate | value | second certificate | value |
|---|---|---|---|---|---|---|---|
| 277 | 335 | 30 | `43322 / 5555644444 / 6666656655 / 66666 / 6` | E1(4, 1, 2, 3) | -1 | F(2, 1, 4, 5, 3) | -1 |
| 333 | 274 | 120 | `33222 / 5554445444 / 6665665655 / 66666 / 6` | F(5, 1, 4, 3, 2) | -1 | C(1, 3, 2, 5, 4) | -2 |
| 346 | 276 | 120 | `33222 / 5554544444 / 6665666555 / 66666 / 6` | J(2, 1, 5, 4, 3) | -1 |  |  |
| 373 | 956 | 60 | `4,4,4,3,3 / 8,7,7,7,6,7,7,7,7,6 / 9,9,9,10,10,10,8,8,10,10 / 10,10,10,10,10 / 10` | E1(23, 12, 24, 5) | -1 | C(23, 1, 4, 25, 12) | -1 |
| 419 | 585 | 60 | `43322 / 6666655554 / 8888868766 / 88888 / 8` | F(2, 1, 5, 4, 3) | -1 | C(1, 4, 2, 3, 5) | -2 |
| 421 | 949 | 30 | `4,4,3,3,3 / 8,7,7,6,7,7,6,6,6,6 / 9,9,9,10,8,8,10,8,8,9 / 10,10,10,10,10 / 10` | E1(15, 12, 13, 4) | -1 | C(15, 1, 3, 14, 12) | -1 |
| 442 | 282 | 60 | `33222 / 6554444444 / 6665665555 / 66666 / 6` | E1(5, 34, 1, 2) | -1 | C(5, 3, 1, 2, 34) | -1 |
| 492 | 154 | 60 | `32222 / 5444443344 / 5555555445 / 55555 / 5` | J(1, 3, 4, 5, 2) | -1 |  |  |
| 590 | 607 | 120 | `43332 / 7766665554 / 8878778866 / 88888 / 8` | E1(45, 15, 25, 3) | -1 | C(45, 5, 2, 35, 1) | -1 |
| 612 | 232 | 60 | `32222 / 5544444444 / 5666655565 / 66666 / 6` | F(4, 1, 3, 2, 5) | -1 | C(1, 2, 4, 5, 3) | -2 |
| 671 | 329 | 60 | `43222 / 5655444444 / 6666655555 / 66666 / 6` | E1(2, 45, 1, 3) | -1 | F(3, 2, 4, 5, 1) | -1 |
| 729 | 514 | 120 | `43333 / 6655565556 / 7677767777 / 77777 / 7` | E1(3, 1, 4, 5) | -1 | J(3, 2, 5, 4, 1) | -1 |
| 874 | 337 | 60 | `43322 / 5555655444 / 6666656655 / 66666 / 6` | E2(1, 45, 2, 3) | -1 | F(2, 1, 4, 5, 3) | -1 |
| 879 | 515 | 30 | `43333 / 6655655556 / 6777767777 / 77777 / 7` | E1(2, 1, 4, 5) | -1 | C(2, 1, 4, 5, 1) | -1 |
| 910 | 345 | 60 | `43332 / 5555665644 / 6656666666 / 66666 / 6` | E1(5, 1, 3, 4) | -1 | C(5, 1, 3, 4, 1) | -1 |
| 916 | 903 | 60 | `54432 / 7777866665 / 9999979877 / 99999 / 9` | E1(4, 1, 2, 3) | -1 | J(1, 45, 2, 3, 5) | -1 |
| 918 | 336 | 60 | `43322 / 5555654544 / 6666656655 / 66666 / 6` | E1(5, 1, 2, 3) | -1 | F(2, 1, 4, 5, 3) | -1 |
| 940 | 587 | 60 | `43322 / 7765655554 / 8787878866 / 88888 / 8` | E1(45, 14, 24, 3) | -1 | C(45, 4, 2, 34, 1) | -1 |
| 973 | 453 | 60 | `33332 / 6655555555 / 7767677766 / 77777 / 7` | J(4, 2, 3, 1, 5) | -1 |  |  |
| 981 | 131 | 120 | `32221 / 4444443333 / 5555545444 / 55555 / 5` | J(1, 3, 4, 2, 5) | -1 | C(1, 4, 2, 3, 5) | -2 |
| 1000 | 338 | 60 | `43322 / 5565455554 / 6666666655 / 66666 / 6` | J(1, 2, 3, 5, 4) | -1 |  |  |
| 1122 | 779 | 60 | `55333 / 7866666666 / 8888877777 / 88888 / 8` | E2(1, 2, 4, 5) | -1 | F(4, 1, 2, 2, 5) | -1 |
| 1138 | 339 | 60 | `43322 / 5565654544 / 6666666666 / 66666 / 6` | E1(5, 1, 2, 3) | -1 | C(5, 1, 2, 3, 1) | -1 |
| 1185 | 588 | 60 | `43322 / 7766655554 / 8878778866 / 88888 / 8` | E1(45, 15, 25, 3) | -1 | C(45, 5, 2, 35, 1) | -1 |
| 1198 | 788 | 20 | `43333 / 7777665655 / 8888889777 / 99999 / 9` | E1(25, 12, 23, 4) | -1 | C(25, 1, 3, 24, 12) | -1 |
| 1313 | 443 | 60 | `33332 / 6555555655 / 7767777666 / 77777 / 7` | C(1, 2, 3, 4, 5) | -1 |  |  |

*Example (type 1313).* On h=`33332 / 6555555655 / 7767777666 / 77777 / 7` with A,B,C,D,E=1,2,3,4,5: e₁=…=e₅=0, I(CD;E)=6+2−6=2, I(AC;E)=5+2−7=0 and I(D;BE|A)=5+6−7−3=1. Inequality C would say 4 ≤ 3.

*Example (type 333).* With A=5, B=1, C=4, D=3, E=2: δ₁=δ₂=0, CDM=1+0−1−1=−1 and I(B;CD|A)=1. Inequality F would say −2+1 ≥ 0.

21 of the 26 orbits have a second certificate. In particular every orbit excluded by E1 or E2 is also excluded by J, F or C, and ZY is a case of J. So the three inequalities proved in 5.2–5.4 alone exclude all 1,181 orbits. The four types that were open are all excluded by C; three of them also by F.

**What four-variable inequalities can do.** 1,172 orbits are excluded by the four-variable inequalities ZY, E1, E2, and 139 are linear. The remaining nine types are **333, 346, 419, 492, 612, 973, 981, 1000, 1313**. For these nine, all Ingleton expressions of all groupings (overlaps allowed) are nonnegative (`verify.py`, part E). (For 333, 419, 612 and 1313 such a scan, with each variable used at most once, is already in the log of the PC-5395 repository.) A four-variable polymatroid with nonnegative Ingleton expressions is a nonnegative combination of linearly representable ones (arXiv:2509.12439, claim after the definition of the Ingleton expression; also recalled in arXiv:2512.23316, section "Computation"), hence almost entropic. So no four-variable information inequality, applied as in Lemma 2, excludes any of them. In particular none of the four-variable inequalities of Zhang–Yeung, Matúš and Dougherty–Freiling–Zeger does. Inequalities in at least five variables are necessary: J settles 346, 492, 973, 981, 1000; F settles 333, 419, 612; C settles 1313.

## 7. Relation to earlier work

The question is posed among the open problems of arXiv:2509.12439: "Determine which extremal rays of Γ₅ are entropic, and which are almost entropic." arXiv:2512.23316 says of the 117,983 extremal directions that "for a few of them it is not even known whether they contain an entropic point or not".

**Known before.**

* *BBS, arXiv:2402.14053, sections 7.6 and 8.* Of the 1,319 tight types, 154 are self-adhesive; the other 1,165 are therefore not almost entropic. (`search/one_copy.py` reproduces this number with exact one-copy certificates and leaves the same 16 types.) 138 types are linear, by comparison with the 162 types of extreme rays of the five-variable linear cone of Dougherty, Freiling and Zeger (arXiv:0910.0284). 16 types remain. Eleven of the 16 violate the conditional-independence rule (I:2) of Studený (arXiv:2012.04092) and so are not entropic. "But only 5 of these 11 types can reliably be excluded from being almost entropic as they do not satisfy the above implication with M=∅"; the rest is left "for future work". `search/rule_i2.py` recomputes this: the 11 types are 277, 373, 421, 590, 879, 910, 918, 940, 1138, 1185, 1198, and the five that violate the rule with M=∅ are 277, 879, 910, 918, 1138.
* *The other six of these types*, 373, 421, 590, 940, 1185, 1198, are left open by BBS, but their exclusion is a routine consequence of published results, although I have not seen it stated. They violate the published Matúš inequality E1 (the case s=2 of the first list that arXiv:1104.3602 quotes from Matúš; see 5.1 and the table of section 6), and also the conditional Ingleton inequality called [4cI] in arXiv:2012.04092 for suitable groups of variables (`search/rule_i2.py`). It is the inequality (V′) of Kaced and Romashchenko, arXiv:1207.5742 (corollary to their theorem credited to Matúš), which is "also valid for almost entropic points". I do not claim these six as new.
* *Physics Commons issue #504 (PC-5395), by Jing-Hong Han:* the last five types 333, 419, 612, 874, 1313 are not entropic. The proof adds one common-information variable; for 1313 it also uses conditional laws. "The general face classification and almost-entropic realizability are outside this claim."
* *The PC-5395 repository of Danilo Hernandez*, linked in a comment on #504 (<https://github.com/OpenRSI-Foundation/physics-commons/issues/504#issuecomment-7626539095>), confirms this independently. It observes that, combined with BBS, the entropic half of the question is settled (entropic = linearly representable), that 874 is not almost entropic by the inequality [3cI] of arXiv:2012.04092, and that 333, 419, 612, 1313 violate none of the conditional Ingleton inequalities, also for merged and conditioned variables. The almost-entropic half is left open. The comment says: "For 333, 419, 612 and 1313, almost-entropicity is not decided by our certificates."
* ZY, E1 and E2 are published (5.1). The five types settled by J were already known to be not almost entropic from BBS, without an explicit inequality; J itself is not claimed as a new result (5.2).

**New here**, to the best of my knowledge:

1. *Types 333, 419, 612 and 1313 are not almost entropic.* I found no source that states this. With it, no extreme ray of Γ₅ is left undecided. The step from the literature is short: it follows in a few lines from Corollary G of arXiv:2512.02767 and the known arguments for entropy vectors (issue #504 and the PC-5395 repository; section 5.5).
2. *The inequalities F and C* with finite proofs. They exclude these types without any limit argument. They do not follow, together with Shannon's inequalities, from the published inequalities that I compared, because the four types satisfy all of these for all groupings:
   * *Inequalities of Ingleton type* (a nonnegative combination of Ingleton expressions and Shannon terms is nonnegative): the Zhang–Yeung and MMRV inequalities, Matúš's families (also in the five-variable form of arXiv:1207.5742), the two families of five-variable inequalities of arXiv:2512.23316 (Theorems 11 and 16), Theorem 11 of arXiv:2607.16773 and, under conditions, the conditional Ingleton inequalities of arXiv:2012.04092. All Ingleton expressions of the four types are nonnegative (section 6); this also covers every four-variable inequality.
   * *Inequalities from a single copy step*, for example those of arXiv:2509.12439, Claim 44 (iii), because the four types are self-adhesive. (BBS show this for the independence structures. For the vectors themselves it was checked with linear programs, in floating point: in the log of the PC-5395 repository, by a reviewer, and for copies over two or three variables by `search/one_copy.py`.)
   * *The 53 auxiliary inequalities* with five or six variables that are printed inside the proofs of arXiv:1104.3602, and the 13-variable inequality of issue #10743 (exact search over all groupings, `search/compare_published.py`).
3. *The complete table* with one exact certificate per orbit: explicit representations for the linear types and an explicit violated inequality for every other type.

**Duality.** Under polymatroid duality the four types correspond to types that BBS already exclude: 333↔346, 419↔1000, 612↔492, 1313↔973 (`enum/dual_check.py`). This does not settle them, because the closure of the entropy region is not closed under duality for n≥5 (Kaced, arXiv:1611.04109, main theorem).

**Novelty search** (2026-12-31). I made about 40 arXiv queries, ten of them after the follow-up reviews (among them non-Shannon, almost entropic, entropic/entropy region, information inequalities, copy lemma, polymatroid and entropy, extreme rays, self-adhesive, five random variables, conditional independence, Shannon cone, Ingleton inequality, Zhang–Yeung, linear rank inequalities, entropic vectors, quantum entropy cone), and the literature reviewer made 36 more. We also went through the papers that, according to Semantic Scholar, cite arXiv:2402.14053, 2509.12439, 2512.02767, 2512.23316 or 2607.16773, and through the Physics Commons issues that mention PC-5395 or PC-5396. The newest entries seen were dated 2026-12-30. None decides the types above. (The abstract of arXiv:2612.42440 mentions a five-variable inequality; it is the MMRV inequality.)

*Also compared (opened after the run; this paragraph was added for the submission).* Three works that the run knew only from their abstracts on Semantic Scholar were opened after the run, for this submission. Their linear inequalities were evaluated exactly on the nine types of section 6 (representatives and the registered vectors of PC-5395) for all groupings. None of the three mentions the extreme rays of Γ₅, and none of their inequalities excludes any of the nine types:

* J. Yeo, "Information in conditional copies and approximation of overlapping entropy profiles" (doi 10.5281/zenodo.25575490): bounds the information shared by two conditional copies and uses the MMRV inequality with n=2 to bound how closely almost entropic five-variable profiles can fit two overlapping entropy tables. Its only non-Shannon linear inequality for entropies is the MMRV inequality of 5.1 (and a weaker form of it), obtained there from one conditional copy; it also states the Ingleton inequality, for the linear cone only.
* J. Yeo, "Matúš inequalities and book extensions in polymatroid rank completion" (doi 10.5281/zenodo.25575717): how many book pages are needed in five-label rank-completion problems. Its inequalities (the Ingleton expression, the two Matúš series and Csirmaz's book inequalities) are four-variable inequalities applied to groups of variables, so by section 6 none of them excludes any of the nine types.
* DFR, "A five-variable threshold for non-Shannon constraints on pairwise entropies" (doi 10.5281/zenodo.25634353): the projections of Γ_n and of the closure of Γ_n* to the entropies of single variables and pairs agree exactly for n≤4. Its five-variable inequality is Zhang–Yeung plus Shannon terms.

**Other Physics Commons issues.** These were read; none of them decides an extreme ray of Γ₅ beyond #504, and nothing from them is claimed here. #8315: a challenge to the checker of PC-5395, about the same five rays and only their non-entropicity. #10743 (PC-5401): an inequality from two Copy Lemma steps that no single instance of the generalized maximum entropy method certifies; it excludes none of the nine types of section 6. #10012 (PC-5400): approximation of maximum-entropy conclusions by finite trees of copies. #9839 (PC-6163): the two inequality families of arXiv:2512.23316 are sufficient for n-copy polymatroids. #12121 (PC-6164): an extremality criterion for the staircases that index these families.

## 8. Verification

`python3 verify.py` (Python ≥3.9, standard library, integers only, less than 10 s) checks

* A: all representatives are extreme, 1,320 disjoint orbits, 117,983 rays, equality with both computed ray lists;
* B: the 139 linear representations, all 31 ranks each;
* C: the certificates of the six inequalities. For the proofs in 5.2–5.4 it reads each formula in `code font` from this file: `x := y` is a definition, everything else is a chain of relations. There are 133 different relations; those that depend on j (also through U=U_j in 5.3 and Y=Y_j in 5.4) are checked for j=1 and j=2, which makes 183. Each of the 183 must be an identity between entropies (61) or have a valid certificate in `data/handproofs.json` (122); an equation may use only (ind) and (iso);
* D: every violated instance, including the 21 second certificates;
* E: the claimed numbers of orbits and rays, no undecided orbit, the type numbers (equal to `enum/type_numbers.txt`), the nine types of section 6 and their Ingleton expressions, that J with E=B is ZY, that C excludes the four types that were open, and that the CSV file, the instances and values stored in `data/violations.json` (not that they are the minima) and the tables and lists printed in sections 1, 2, 3 and 6 agree with the JSON file.

It does not check: the completeness of the ray list (`enum/adjacency_check.py`, see section 2); the numbers in `enum/type_numbers.txt` themselves (`enum/map_catalogue.py`; this needs the catalogue file and is run by `reproduce.sh` with a third argument); section 5.5 (`second_proof.py`); statements of this text outside `code font` and tables; and whether a step of a proof follows for the reason given (it checks that each displayed relation is true).

`python3 verify.py --selftest` (about 20 s) applies the copy constructions to explicit random distributions: all equations used hold up to 2·10⁻¹⁴, and no displayed inequality is below −3·10⁻¹⁵. It evaluates 36,000 random instances of the six inequalities on random distributions (minimum −9·10⁻¹⁵) and random instances on the linear orbits (minimum 0). It also tampers with certificates, vectors, statuses, type numbers, printed tables and formulas of the proofs: of 3,834 changed inputs 3,821 are rejected; the other 13 turn a vector into another genuine extreme ray. In 348 further cases a formula of a proof and its entry in `data/handproofs.json` are changed together: 292 are rejected by the exact check, the other 56 are the same or a weaker true statement (such as "≤" for "=").

`sh extra_checks.sh` (about 1 minute on 16 cores; needs numpy, scipy, highspy, PyNormaliz) runs the remaining checks quoted in this text: completeness of the ray list, duality, relation to Γ₄, the PC-5395 numbering, the published forms of ZY, E1, E2, rule (I:2) and [4cI], the one-copy count 1,165, the MMRV inequality and Claim 44 (iii) of arXiv:2509.12439, and section 5.5. Each script stops with an error if a number quoted here is not confirmed. With a C compiler (`sh extra_checks.sh LOGDIR cc`, 2–3 minutes) it also runs the second program for the local cones and the comparison with published inequalities in more than four variables (`search/compare_published.py`).

`sh reproduce.sh NEWDIR` (about 4 minutes on 16 cores; needs also a C compiler) rebuilds all data in a new directory, verifies them and checks the completeness of the ray list. Run on 2026-12-31, it gave files identical to the ones shipped here (Python 3.12.16, numpy 2.2.6, scipy 1.15.3, highspy 1.16.1, PyNormaliz 2.24, C compiler from ziglang 0.17.1).

Two further consistency checks: the exhaustive search over all instances (`search/find_violations.py`) never finds a negative value on a linear orbit, for any of the six inequalities; and the set of entropic types is closed under duality (`enum/dual_check.py`), as it should be, because duals of linearly representable polymatroids are linearly representable (a standard fact, not used in the proof).

*Checks by the reviewers* (AI agents with a fresh context and their own programs; subagents of the run of the same model, so not independent; reports in `reviews/`): all certificates, all displayed relations, all counts and tables; the neighbours of all representatives with other double-description programs (again 383,289, none missing); the 29 relations of section 5.5; about 50,000 numerical minimisations and an exhaustive search over subgroups of S₄ for each of J, F, C, without a violation. The changes made after the follow-up reviews were checked in two further rounds (`reviews/review_final_changes.md`, `reviews/review_last_corrections.md`).

**Data formats.** Subsets are lists of labels. In an inequality the labels 1..n are its original variables A, B, …, where n=`variables` (4 for ZY, E1, E2 and 5 for J, F, C); copies get the next numbers in the order of `copy_steps`.

* `classification.json`: `h` is the representative; a linear certificate has `V` = five lists of spanning vectors over GF(`p`); an inequality certificate has `substitution` = [S₁,…,S_n] and its `value`; `bbs` is the type number.
* `inequalities.json`: `coefficients` is a list of [T,c_T] for Σc_T x(T)≥0. A copy step {A,D,k} means k conditionally i.i.d. copies of A over D (D is the set called G in Lemma 3). `shannon`: [i,j,K,m] is m·I(i;j|K). `iso`: [t,S,S′,z] is z·(h(S)−h(S′)) for copy step t (counted from 0). `ind`: [t,S,z] is z·(left minus right side of (ind)) for the set S=GP₀…P_k.
* `handproofs.json`: for J, F, C the relations in the order of the text, in the same format; `j` is the number of copies meant by j and Y_j or U_j (0 if they do not occur). `identity: true` marks a mere rearrangement, which needs no certificate. For an equation the certificate is for right side minus left side.
* `violations.json` (output of the search, not used as a certificate): for every orbit the result for ZY, and for the orbits that ZY does not exclude also those for the other five inequalities. `min` is the minimum over all instances; `S` and `value` are the simplest violated instance found (its value can be larger than `min`), subsets as bit masks (bit i−1 for label i). `S`=0,…,0 means that no instance is violated.

## 9. Limitations

* The ray list and its completeness are established by computation in exact arithmetic (two programs, the adjacency check, agreement with two published counts and the BBS catalogue), not by a hand proof.
* The proof with J, F and C (5.2–5.4) is self-contained apart from the computations. The second proof (5.5) rests on arXiv:2512.02767 or arXiv:2607.16773, which use the Ahlswede–Körner lemma; I did not prove these results again.
* The papers of Zhang–Yeung (1998), Matúš (2007) and Makarychev et al. (2002) were not opened; what is said about them is taken from the sources cited. No result here depends on them, since all inequalities used have their own certificates.
* The BBS numbers were matched through the copy of the catalogue in the PC-5395 repository, not through the BBS website.
* The reviews in `reviews/` were written by AI agents with a fresh context, subagents of the run of the same model, so they are not independent.

## Sources opened

arXiv:2509.12439 (L. Csirmaz); arXiv:2512.23316 (E. P. Csirmaz, L. Csirmaz); arXiv:2402.14053 (T. Boege, J. H. Bolt, M. Studený); arXiv:2012.04092 (M. Studený); arXiv:1207.5742 (T. Kaced, A. Romashchenko); arXiv:2512.02767 (R. Matveev, A. Romashchenko); arXiv:2607.16773 (L. Csirmaz); arXiv:2410.15502 (E. P. Csirmaz, L. Csirmaz); arXiv:1611.04109 (T. Kaced); arXiv:0910.0284 and arXiv:1104.3602 (R. Dougherty, C. Freiling, K. Zeger; the parts cited); arXiv:1312.6490 (L. Csirmaz; introduction and the definition of book extensions); arXiv:2612.38333 (K. He, Q. Chen; sections I–III.A); arXiv:2504.11978, arXiv:2502.20355 (searched for statements on extreme rays only); arXiv:2612.42440 (only the inequality it uses). Physics Commons issues #504 (<https://github.com/OpenRSI-Foundation/physics-commons/issues/504>), #8315, #9839, #10012, #10743, #12121. Repositories <https://github.com/youn34756-ship-it/PC-005395> (commit aeb4954b) and <https://github.com/unbowedgod/openrsi-physics-submissions> (folder PC-5395, commit cb35e202); for the comparison with issue #10743 also <https://github.com/sultan11th/physics-commons-research> (folder pc-5401, commit 0a8463de, proof.md). Opened after the run, for this submission (not by the run): the three works under "Also compared" in section 7 (doi 10.5281/zenodo.25575490, 10.5281/zenodo.25575717, 10.5281/zenodo.25634353).
