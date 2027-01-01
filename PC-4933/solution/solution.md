# Constraint group and planon quotient of planon-modular Pauli codes and braided fusion complexes: $C\cong \mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$

Physics Commons problem PC-004933. Sources are cited as [W], [B], [CSS], [EDP], [RY], [DWHC], [Sh], [Sal] (list at the end); page and equation
numbers refer to the arXiv versions given there.

## 0. Result

Notation: $\mathcal T\cong\mathbb Z^3$ is the translation group, $S$ the module of point-like superselection sectors,
$S_a$ the $a$-oriented planons, $Q_a=S/K_a$ the $a$-plane charges, $C=\big(\bigoplus_aQ_a\big)/\pi(S)$ the constraint
module and $W_1=S/\sum_aS_a$ (exact definitions in Section 1).

**Answer to the question.** As abelian groups $C\cong W_1$, at every fusion order $n$, for all planon-modular Pauli codes with $L=L^\perp$ and for all planon-modular phases whose excitations are described by a
nondegenerate braided fusion complex (BFC). For other gapped Hamiltonians the question stays open. There, by Theorem B and a physical locality argument, it is enough to show one property of the planons: certain periodic arrays of planons ("neutral" arrays, defined in Section 8) are trivial if no point sector detects them.
This is a case of the excitation-detector principle of [EDP] (up to a physical argument that identifies two meanings of "trivial", Section 8). The principle is expected for gapped phases in general, but we know no proof in the form that is needed here. The property also follows if the line-like excitations along a direction transverse to all planes are abelian and satisfy the assumptions (L1) and (L2) stated below (roughly: they are determined locally, and the system has nondegenerate braiding when it is made periodic in this direction; Proposition 15). If there are non-abelian ones, Proposition 13 assumes, for a suitable period, nondegenerate braiding and two expected consequences of their locality. We expect these assumptions for physical reasons, but we do not prove them. No counterexample is known to us.

**Theorem A.** Let $(\mathcal T,S,\eta,\{\hat n_a\},\{\langle\cdot,\cdot\rangle_a\})$ be a planon-modular p-theory [W] of
arbitrary fusion order $n\ge2$, prime or composite. (By the definition in [W] it has no nonzero fully mobile sector.) Suppose that, for some finite-index subgroup
$\mathcal T'\subset\mathcal T$, the $\mathbb Z[\mathcal T']$-module $S$ is isomorphic to the fusion module $H_{-1}(F)$ of a
nondegenerate braided fusion complex $(F,\lambda)$ in $d=3$ in the sense of [B, Definition 2.23]. Then
$$C\;\cong\;\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)\;\cong\;W_1\qquad\text{as abelian groups.}$$

No coarsening is needed (only allowed), $F$ need not be assumed point-like, and nothing is assumed about how the pairings
$\langle\cdot,\cdot\rangle_a$ are related to $\lambda$. From [B] only the definition of a nondegenerate BFC is used.

**Corollary A1 (Pauli codes).** $C\cong \mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)\cong W_1$ for every planon-modular
translation-invariant Pauli stabilizer code in three dimensions with a unique frustration-free ground state on the infinite lattice, i.e.
$L=L^\perp$ (Section 6); CSS or not, with qudits of any finite dimensions. Here "planon-modular" refers to the planon braiding of the code. It satisfies the axioms (P1)-(P4) of Section 1
([W, Sec. II]; a short proof is given in Section 6). (This is also a special case of Theorem A: for qudits of equal dimension by [B, Sec. 3 B], in general by [CSS, Prop. 3.7, Def. C.1, Prop. 8.3]. The direct proof below covers all cases and does not use BFCs.)

**Corollary A2 (CSS codes).** If the code is CSS, $S=S_X\oplus S_Z$, then
$C_X\cong\mathrm{Hom}(W_1^Z,\mathbb Q/\mathbb Z)$ and $C_Z\cong\mathrm{Hom}(W_1^X,\mathbb Q/\mathbb Z)$. In general $C_X\not\cong W_1^X$: for the X-cube model with cube terms of $X$ type, $S_X$ is the fracton sector, with $C_X\cong\mathbb Z_n^2$ and $W_1^X\cong\mathbb Z_n$, and $S_Z$ is the lineon sector, with $C_Z\cong\mathbb Z_n$ and $W_1^Z\cong\mathbb Z_n^2$. Here $S_a$, $K_a$, $Q_a$, and with them $C$ and $W_1$, are direct sums of their $X$ and $Z$ parts
(Section 6), and $C_X$, $W_1^X$ etc. denote these parts.

**Theorem B (criterion for every planon-modular p-theory, Section 8).** $W_1$ is a subgroup of the finite group $D=\bigoplus_aQ_a/\pi_a(S_a)$ ([W, App. A], see Section 8) with $D/W_1\cong C$, and the planon braiding defines an alternating form $\delta$ on $D$.
If $W_1=W_1^\perp$, then $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$. If $W_1\subset W_1^\perp$ and $\delta$ is nondegenerate, then $|C|/|W_1|=|W_1^\perp/W_1|$, so $C\cong W_1$ if and only if $W_1=W_1^\perp$.

For planon-modular Pauli codes with $L=L^\perp$ we prove $W_1=W_1^\perp$ (Proposition 12). For general Hamiltonians $W_1\subset W_1^\perp$ follows from locality, by a physical argument. The inclusion $W_1^\perp\subset W_1$ says that a neutral array of planons
that no point sector detects is trivial. For general Hamiltonians this is not proved. If the line-like excitations along a direction $t$ transverse to all planes are abelian, $W_1=W_1^\perp$ follows from two assumptions (Proposition 15):

* (L1) Cut a line-like excitation along $t$ into overlapping pieces of one fixed length $\ell$, one starting at each height. For a suitable $\ell$ there are only finitely many types of pieces; a line is determined by the types of its pieces; and pieces of lines, one starting at each height, that agree wherever they overlap are the pieces of a line (see (8.10)). The lines that are trivial outside a bounded piece are the point sectors.
* (L2) For one suitable $N$ (every multiple of a certain number is suitable, see Proposition 15) the anyons of the two-dimensional system obtained by making the system periodic along $t^N$ are the line-like excitations with period $t^N$, and their braiding is nondegenerate.

If there are non-abelian lines, Proposition 13 gives the same conclusion, again for one suitable $N$, from nondegenerate braiding and two consequences that we expect of the locality of the lines. By the physical arguments in Section 8 we expect (L1) and (L2), and for non-abelian lines the assumptions of Proposition 13, for every gapped Hamiltonian in the class of the question, but we do not prove them.

The conclusion is false for abstract p-theories, so some input beyond the axioms of [W] is necessary (Section 9). By (4.4), $S^\star/\sum_a(S^\star)_a$ is the character group of $C$ in every planon-modular p-theory; here $S^\star$ is the module of local functionals on $S$ (Section 3) and $(S^\star)_a$ its part fixed by $\mathcal T_a$. So what has to be shown is exactly that this group is isomorphic to $W_1=S/\sum_aS_a$.

**Parallel work.** Physics Commons #17750 (Q. Qian) and #17788 (Y. Sultan Abylkairov), both opened for the same problem on 1 January 2027 and both accepted, were found independently of this text. #17750 contains its algebraic core, Theorem 5 and in substance also (4.4), with a different proof; #17788 proves Corollary A1 (Pauli codes) with an explicit pairing. Both were public first. Section 11 says what is in them and what is only here.

**Idea of the proof.** (1) In a planon-modular theory the planons and the plane charges can be read off from the action of translations: $S_a$ is the part of $S$ fixed by $\mathcal T_a$, and $K_a$ is the
kernel of a product $\alpha_a$ of factors $1-g$ (Lemma 1). So $C$ and $W_1$ are functions of the $\mathcal T$-module $S$ alone. (2) Nondegeneracy of the braiding makes $S$ isomorphic to its module $S^\star$ of local
functionals (Section 5). (3) A telescoping sum turns every element of $S^\star/\sum_a(S^\star)_a\cong W_1$ into a character of $C$, and every element of $C$ into a character of $W_1$ (Lemma 3). Both maps are injective
homomorphisms, so by counting they are isomorphisms (Theorem 5). No information about the group structure is lost at composite $n$.
The proof of Theorem A and its corollaries is complete in Sections 1-6, about a third of the text. Sections 7-10 are not needed for it.

**Machine-checked proofs.** Theorem 5 with its explicit form (4.3), Theorem A, Corollaries A1 and A2, the equivalence of $L=L^\perp$ with a unique frustration-free ground state, and Propositions 13 and 15 (with the conclusion $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$) are also proved in the proof assistant Lean 4 with its library mathlib, from the definitions and with the three standard axioms of Lean only
(directory `lean/`; what exactly is covered: Section 11). There $S\cong S^\star$ is proved, for planon-modular Pauli codes with $L=L^\perp$ and planon-modular $S=H_{-1}(F)$, in a different, elementary way without Ext groups. This is an independent check of what is used from Section 5.
Theorem B, Proposition 12 and (4.4) are not machine-checked.

## 1. Definitions, with their places in the sources

From [W] (arXiv:2412.14320v2):

| object | definition | place |
|---|---|---|
| $R_n=\mathbb Z_n[\mathcal T]$, $S$ | $\mathcal T\cong\mathbb Z^3$; $S$ a finitely generated $R_n$-module of sectors, $n$ minimal with $nS=0$; embedding $\eta:\mathcal T\to\mathbb R^3$ whose values on a basis are a basis of $\mathbb R^3$ | Sec. II, pp. 9-10; Def. A.1 |
| $\mathcal T_x$ | $\{g\in\mathcal T: gx=x\}$; $x$ is a planon if $\mathcal T_x\cong\mathbb Z^2$, fully mobile if $\mathcal T_x\cong\mathbb Z^3$. Standing assumption: a fully mobile $x$ is $0$ | p. 10 |
| orientation, $\mathcal A$ | $a(x)=\mathrm{span}\,\eta(\mathcal T_x)$; $\mathcal A$ = the (finite) set of orientations of planons | pp. 10-11, Cor. A.11 |
| $S_a$ | submodule generated by the $a$-oriented planons; every nonzero element of $S_a$ is an $a$-oriented planon; $S^{(1)}=\sum_aS_a=\bigoplus_aS_a$ | Def. A.6, Prop. A.7, Prop. A.10 |
| planon pairing | bilinear $\langle\cdot,\cdot\rangle_a:S_a\times S\to\mathbb Z_n$ with (P1) $\langle gp,gx\rangle_a=\langle p,x\rangle_a$; (P2) bilinearity; (P3) symmetry on $S_a\times S_a$; (P4) locality: if $g^ip=p$ only for $i=0$, then $\langle g^ip,x\rangle_a=0$ for $\lvert i\rvert\ge m(p,x,g)$ | pp. 11-12, Def. A.12 |
| planon-modular | for every $x\ne0$ there are $a$ and $p\in S_a$ with $\langle p,x\rangle_a\neq0$ | pp. 12-13 |
| $K_a$, $Q_a$, $\pi_a$ | $K_a=\{x\in S:\langle p,x\rangle_a=0\ \forall p\in S_a\}$, $Q_a=S/K_a$ | Eq. (2), p. 14 |
| $Q$, $\pi$ | $Q=\bigoplus_aQ_a$, $\pi=\sum_a i_a\circ\pi_a:S\to Q$; planon-modular $\Leftrightarrow$ $\pi$ injective $\Leftrightarrow$ $\bigcap_aK_a=0$ | p. 14 |
| $\mathcal T_a$ | $\mathcal T_a=\mathcal T_{Q_a}=\mathcal T_{S_a}\cong\mathbb Z^2$ | Eqs. (3), (4), Props. A.8, A.14 |
| $C$ | $C=\mathrm{coker}\,\pi=Q/\pi(S)$, finite | p. 15, Thm. A.16 |
| $W_1$ | first entry $S/S^{(1)}$ of the weighted QSS, finite | Eq. (10), Thm. A.21 |
| known relation | for every planon-modular p-theory: $C=0$ if and only if $W_1=0$ ("essentially 1-planar") | p. 18, Prop. A.23 |
| the open question | "We observe that $C\cong W_1$ as abelian groups for all the examples studied in this paper. At present, we do not have an explanation for this phenomenon ..." | p. 18, Table III |

From [B] (arXiv:2610.40596v2), with $R=\mathbb Z[\mathcal T]$, $R_{\mathbb Q/\mathbb Z}=R\otimes\mathbb Q/\mathbb Z$ and
$\overline M$ the module $M$ with $g$ acting as $g^{-1}$:

| object | definition | place |
|---|---|---|
| fusion complex $F$ | complex over $R$ with finitely generated $\mathbb Z$-torsion homology in degrees $0,-1,\dots,-d$; $S=H_{-1}(F)$; point-like if only $H_{-1}\ne0$ | Def. 2.1, p. 12, and the text after it, p. 13 |
| tame | terms finitely generated free over $R_n$, or bounded with terms finitely generated free over $R$ | Def. 2.9 |
| dual complex | $D(F)=\mathrm{Hom}_R(\overline F,R_{\mathbb R/\mathbb Z})$, $D(F)_i=D(F_{-i})$; up to quasi-isomorphism $\mathbb R/\mathbb Z$ may be replaced by $\mathbb Q/\mathbb Z$ | Def. 2.16; Lemma F.14(b) |
| BFC, nondegenerate | tame $F$ with an antisymmetric chain map $\lambda:F\to D(F)$, constant-alternating in degree 0; nondegenerate if $H_0(F)=0$ and $\lambda$ is a quasi-isomorphism | Def. 2.23 |
| statistical dual | $S^\vee=\mathrm{Ext}^2_R(\overline S,R_{\mathbb Q/\mathbb Z})\cong\mathrm{Ext}^2_{R_n}(\overline S,R_n)$ | Def. 7.10, Rem. 7.11, Lemma 6.3 |
| Pauli code | isotropic $L\subset P=R_n^{2k}$; Lagrangian if $L=L^\perp$, equivalent to a unique infinite-system ground state (for frustration-free ground states and a fixed choice of phases); then the Pauli BFC is nondegenerate and $S=H_{-1}(F)=L^*/\mathrm{im}\,P$, where $L^*=\mathrm{Hom}_{R_n}(\overline L,R_n)$ is the module of the patterns of violated stabilizers and $P\to L^*$ sends an operator to the pattern that it creates | Defs. 3.1, 3.2, p. 29; p. 30; Eq. (16), p. 30; Def. 3.7, p. 32; p. 33 |

(P3) is used only in Section 8. All statements below about $\mathcal T$-modules use only the data in the first table.

**The integer $n$.** In [W], $n$ is the fusion order, i.e. the smallest $n$ with $nS=0$. Below only $nS=0$ is used, so $n$ may be any such integer;
$S_a$, $K_a$, $C$, $W_1$ and the module $S^\star$ of Section 3 do not depend on the choice, and neither do finite generation over $\mathbb Z_n[t^{\pm1}]$ and the modules $\mathrm{Ext}^i_{R_n}(\overline S,R_n)$
(see (5.2)). For a Pauli code we take $n$ to be the exponent of the on-site group, which can be larger than the fusion order. (Double semion layers written as a $\mathbb Z_4$ code have $n=4$ and fusion order 2.)

**Conventions.** $\overline r$ is the image of $r\in R_n$ under $g\mapsto g^{-1}$. An element $g\in\mathcal T$ is *transverse* to
$a\in\mathcal A$ if $\eta(g)\notin a$. Because $\eta(\mathcal T_a)$ spans $a$, $g$ is transverse to $a$ iff
$\langle\mathcal T_a,g\rangle$ has rank 3. In particular, if $g$ is transverse to $a$ and $0\ne p\in S_a$, then $g^ip=p$ only
for $i=0$ (otherwise $\mathcal T_p$ would have rank 3 and $p$ would be fully mobile).

**Coarsening.** Let $\mathcal T'\subset\mathcal T$ have finite index. Then $\mathcal T'_x=\mathcal T_x\cap\mathcal T'$ has the same rank and
the same span as $\mathcal T_x$, so the planons and their orientations are the same for $\mathcal T'$ as for $\mathcal T$. Since
$S_a\setminus\{0\}$ is exactly the set of $a$-oriented planons, $S_a$ does not change; hence $K_a$, $Q_a$, $\pi$, $C$ and $W_1$
do not change (as abelian groups), and all axioms and planon-modularity remain true. So in Theorem A we may, and do, assume
$\mathcal T'=\mathcal T$. A deformation of the lattice replaces $\eta$ by another embedding of the same kind, i.e. by $A\circ\eta$ with $A\in GL_3(\mathbb R)$; the subgroups $\mathcal T_x$, and with them $S_a$, $K_a$, $C$ and $W_1$, stay the same. So $C$ and $W_1$ do not change under
lattice restructuring, which is generated by these two operations ([B, p. 4]; [CSS, Def. 2.5]).

## 2. In a planon-modular theory, $S_a$ and $K_a$ are determined by the module $S$

Throughout Sections 2-4 a planon-modular p-theory is fixed. For $a\ne b$ in $\mathcal A$ choose $g_{ab}\in\mathcal T_b$ transverse to
$a$ (possible, since $\eta(\mathcal T_b)$ spans $b\neq a$), and put
$$\alpha_a=\prod_{b\ne a}(1-g_{ab})\in R_n\qquad(\alpha_a=1\text{ if }\mathcal A=\{a\}).$$
(If $\mathcal A=\{a\}$, the empty intersection $\bigcap_{b\ne a}K_b$ means $S$.)

*What is known.* The element $\alpha_a$ is from [W, Prop. A.17]. Parts (1) and (2) of the next lemma are [W, Props. A.14, A.15], $\alpha_aS\subset S_a$ is [W, Cors. A.18, A.19], and the finiteness argument of Lemma 2(2) is that of
[W, Lemmas A.20, A.22]. We include the short proofs. $S_a=\bigcap_{b\ne a}K_b$ is stated in [W, p. 15, after Eq. (5)] in the form $\pi_a:S_a\cong Q_a\cap\pi(S)$, and $\ker\alpha_a\subset K_a$ is contained in [W, Cor. A.19]. Not stated in [W] are
$S_a=\{x\in S:gx=x\ \forall g\in\mathcal T_a\}$, which is immediate from the definitions, and the equality $K_a=\ker\alpha_a$, which follows from the proof of [W, Cor. A.18] and the injectivity of $\pi$. They show that $C$ and $W_1$ depend only on the module $S$.

**Lemma 1.**
1. $\mathcal T_a$ acts trivially on $Q_a$.
2. If $g$ is transverse to $a$, then $1-g$ is injective on $Q_a$.
3. $S_a=\{x\in S: gx=x\ \forall g\in\mathcal T_a\}=\bigcap_{b\neq a}K_b$.
4. $\alpha_aS\subset S_a$, and $K_a=\{x\in S:\alpha_ax=0\}$.

*Proof.* $K_a$ is a submodule by (P1), (P2).
(1) For $g\in\mathcal T_a$, $p\in S_a$, $x\in S$: $\langle p,gx-x\rangle_a=\langle g^{-1}p-p,x\rangle_a=0$.
(2) Let $q=\pi_a(x)$ with $gq=q$. Then $g^ix-x\in K_a$ for all $i\in\mathbb Z$, so for $0\ne p\in S_a$,
$\langle p,x\rangle_a=\langle p,g^ix\rangle_a=\langle g^{-i}p,x\rangle_a$ for all $i$. This vanishes for large $|i|$ by (P4). So
$x\in K_a$ and $q=0$.
(3) Let $x$ be fixed by $\mathcal T_a$ and $b\ne a$. Some $g\in\mathcal T_a$ is transverse to $b$, and $g\pi_b(x)=\pi_b(x)$, so
$\pi_b(x)=0$ by (2). Hence $x\in\bigcap_{b\ne a}K_b$. Conversely let $x\in\bigcap_{b\neq a}K_b$ and $g\in\mathcal T_a$. Then
$(g-1)x\in K_b$ for $b\neq a$, and $(g-1)x\in K_a$ by (1), so $(g-1)x=0$ by planon-modularity. So $\mathcal T_x\supset\mathcal T_a$;
if $x\ne0$ then $\mathcal T_x$ has rank 2 (no fully mobile sectors) and $\mathrm{span}\,\eta(\mathcal T_x)=a$, i.e. $x\in S_a$. Finally
$\mathcal T_a$ fixes $S_a$.
(4) For $x\in S$ and $b\ne a$, $\pi_b(\alpha_ax)=\alpha_a\pi_b(x)=0$ by (1), since $\alpha_a$ contains the factor $1-g_{ab}$ with
$g_{ab}\in\mathcal T_b$. So $\alpha_ax\in S_a$ by (3). If $x\in K_a$, then also $\pi_a(\alpha_ax)=0$, so $\alpha_ax=0$ by
planon-modularity. If $\alpha_ax=0$, then $\alpha_a\pi_a(x)=0$, and (2), applied to the factors one after the other, gives
$\pi_a(x)=0$. $\square$

So $S_a$, $K_a$, $C$ and $W_1$ depend only on the $\mathcal T$-module $S$, not on the pairings. (Only $\mathcal T_a:=\mathcal T_{S_a}$ is used here. That also $\mathcal T_a=\mathcal T_{Q_a}$, [W, Prop. A.14], follows without (P3): $\mathcal T_a$ fixes $Q_a$ by (1);
if $g$ fixes $Q_a$ and $p\in S_a$, then $(g-1)p$ lies in $K_a$ and in all $K_b$, $b\ne a$, so it is $0$.)

**A generic direction.** Fix a basis $t_1,t_2,t_3$ of $\mathcal T$. For $N\in\mathbb Z$ the element $t_1t_2^Nt_3^{N^2}$ is primitive,
and it lies in a given plane $a=\ker\ell$ only if $\ell(\eta(t_1))+N\ell(\eta(t_2))+N^2\ell(\eta(t_3))=0$, i.e. for at most two
values of $N$. Hence there is a primitive $t\in\mathcal T$ transverse to every $a\in\mathcal A$. Fix such a $t$. The group
$\mathcal T/(\mathcal T_a\langle t\rangle)$ is finite; let $m_a\geq1$ be its exponent. Then for every $g$ transverse to $a$
$$g^{m_a}=h\,t^{k}\quad\text{with } h\in\mathcal T_a,\ k\neq0. \tag{2.1}$$
($k=0$ would give $\eta(g)\in a$.) Apply this to $g_{ab}$ and write $g_{ab}^{m_a}=h_{ab}t^{k_{ab}}$. The element
$$\gamma_a=\prod_{b\neq a}\big(1-g_{ab}^{m_a}\big)=\prod_{b\ne a}\big(1-h_{ab}t^{k_{ab}}\big),\qquad k_{ab}\neq0, \tag{2.2}$$
is a multiple of $\alpha_a$ in $R_n$.

**Lemma 2.** (1) $S$, $S_a$ and $Q_a$ are finitely generated over $B=\mathbb Z_n[t^{\pm1}]$. (2) $C$ and $W_1$ are finite.

*Proof.* (1) $Q_a$ is a finitely generated module over $\mathbb Z_n[\mathcal T/\mathcal T_a]$, which is a finite $B$-module because
$\langle t\rangle$ has finite index in $\mathcal T/\mathcal T_a$. $S$ embeds in $\bigoplus_aQ_a$ and $B$ is Noetherian.
(2) (Also [W, Thms. A.16, A.21].) By Lemma 1(4), $\alpha_ax\in S_a$, and all components of $\pi(\alpha_ax)$ except possibly the $a$-th, $\alpha_a\pi_a(x)$, vanish. So $\bigoplus_a\alpha_aQ_a\subset\pi(\bigoplus_aS_a)\subset\pi(S)\subset Q$, and it suffices that
$Q_a/\alpha_aQ_a$ is finite. It is a quotient of $Q_a/\gamma_aQ_a$, and $\gamma_a$ acts on $Q_a$ as $s_a=\prod_b(1-t^{k_{ab}})$. Up to a
unit, $s_a$ is a monic polynomial in $t$, so $B/(s_a)$ is finite, and $Q_a/s_aQ_a$ is a finitely generated module over it. $\square$

## 3. Local functionals

For a $\mathbb Z[t^{\pm1}]$-module $M$ let
$$M^\star=\{\varphi\in\mathrm{Hom}_{\mathbb Z}(M,\mathbb Q/\mathbb Z):\ \text{for every } y\in M,\ \varphi(t^ky)=0 \text{ for all but finitely many } k\in\mathbb Z\}.$$
If $M$ is a $\mathcal T$-module, so is $M^\star$, with $(g\varphi)(y)=\varphi(g^{-1}y)$. A homomorphism $f:M\to N$ induces
$f^\star:N^\star\to M^\star$, $\varphi\mapsto\varphi\circ f$, and $(\bigoplus_iM_i)^\star=\bigoplus_iM_i^\star$ for finite sums.
As a subset of $\mathrm{Hom}_{\mathbb Z}(M,\mathbb Q/\mathbb Z)$, $M^\star$ depends on $t$; we use the $t$ fixed in Section 2 throughout. (For the modules $S$ considered here the isomorphism class of $S^\star$ does not depend on $t$, by Lemma 7.)
($M^\star$ is the module $\mathrm{Hom}^{\rm loc}_{\mathbb Z}(M,\mathbb Q/\mathbb Z)$ of "local detection maps" of [EDP, Def. 4.46, Prop. 4.47]. For planon-only orders, [EDP, Def. 4.34] calls a p-theory perfect if braiding gives an isomorphism
$S\cong S^\star$.)

**Lemma 3.** Let $M\subset N$ be $\mathbb Z[t^{\pm1}]$-modules with $N/M$ finite. Then the restriction $N^\star\to M^\star$ is injective, and there
is an injective homomorphism $\theta:M^\star/N^\star\to\mathrm{Hom}(N/M,\mathbb Q/\mathbb Z)$.

*Proof.* Choose $j\ge1$ such that $t^j$ acts trivially on $N/M$. For $\varphi\in M^\star$ and $y\in N$ we have $(t^j-1)y\in M$; put
$$\theta_\varphi(y)=\sum_{k\in\mathbb Z}\varphi\big(t^{jk}(t^j-1)y\big), \tag{3.1}$$
a finite sum, additive in $y$ and in $\varphi$.
(a) If $\varphi$ is the restriction of some $\psi\in N^\star$, or if $y\in M$ (then put $\psi=\varphi$), the sum telescopes:
$\sum_{|k|\le K}=\psi(t^{j(K+1)}y)-\psi(t^{-jK}y)=0$ for large $K$. So $\theta_\varphi$ vanishes on $M$, i.e.
$\theta_\varphi\in\mathrm{Hom}(N/M,\mathbb Q/\mathbb Z)$, and $\theta_\varphi=0$ for $\varphi\in N^\star|_M$.
(b) Suppose $\theta_\varphi=0$. Define $\psi(y)=-\sum_{k\geq0}\varphi(t^{jk}(t^j-1)y)$ for $y\in N$. This is additive. For $y\in M$,
$\psi(y)=-\lim_K[\varphi(t^{j(K+1)}y)-\varphi(y)]=\varphi(y)$. It is local: for $y\in N$ put $c=(t^j-1)y\in M$ and let
$\varphi(t^kc)=0$ for $|k|\geq k_0$. If $i\ge k_0$, all terms of $\psi(t^iy)=-\sum_{k\ge0}\varphi(t^{jk+i}c)$ vanish. If
$i\leq-k_0$, the terms $\varphi(t^{jk+i}c)$ with $k<0$ vanish, so $\psi(t^iy)=-\theta_\varphi(t^iy)=0$. So $\psi\in N^\star$ and
$\psi|_M=\varphi$. Hence $\theta$ is injective on $M^\star/N^\star|_M$.
(c) If $\psi\in N^\star$ vanishes on $M$, then $\psi(y)=\psi(t^{jk}y)$ for all $k$ and $y\in N$, so $\psi(y)=0$ by locality. $\square$

**Lemma 4.** For the module $S$ of a planon-modular p-theory and $a\in\mathcal A$:
1. $\pi_a^\star:Q_a^\star\to S^\star$ is injective with image $(S^\star)_a:=\{\varphi\in S^\star: g\varphi=\varphi\ \forall g\in\mathcal T_a\}$.
2. The kernel of the restriction $\rho_a:S^\star\to(S_a)^\star$ is $\{\varphi\in S^\star:\alpha_a\varphi=0\}$.

*Proof.* We use the following fact. (★) *Let $\varphi\in S^\star$, $x\in S$ and let $k_1,\dots,k_r$ be nonzero integers. If
$\varphi(\prod_j(1-t^{k_j})\,t^ix)=0$ for all $i\in\mathbb Z$, then $\varphi(x)=0$.* Indeed $f(i)=\varphi(t^ix)$ is a finitely supported
function on $\mathbb Z$, the hypothesis says $\prod_j(1-\tau^{k_j})f=0$ with $(\tau f)(i)=f(i+1)$, and each $1-\tau^{k_j}$ is injective
on finitely supported functions. So $f=0$.

(1) Injectivity holds because $\pi_a$ is onto. By Lemma 1(1), $\varphi\circ\pi_a$ is $\mathcal T_a$-invariant. Conversely, let
$\varphi\in S^\star$ be $\mathcal T_a$-invariant and $x\in K_a$. By Lemma 1(4) $\alpha_ax=0$, so $\gamma_at^ix=0$ for all $i$. Expanding (2.2)
and using $\varphi(hy)=\varphi(y)$ for $h\in\mathcal T_a$,
$$0=\varphi(\gamma_at^ix)=\varphi\Big(\prod_{b\neq a}(1-t^{k_{ab}})\,t^ix\Big)\quad\text{for all }i,$$
so $\varphi(x)=0$ by (★). Hence $\varphi$ vanishes on $K_a$ and factors through a functional on $Q_a$, which is local.

(2) Since $\overline{1-g}=1-g^{-1}=-g^{-1}(1-g)$, $\overline{\alpha_a}$ is a unit times $\alpha_a$. So $\alpha_a\varphi=0$ means
$\varphi(\overline{\alpha_a}y)=0$ for all $y\in S$, i.e. $\varphi|_{\alpha_aS}=0$. As $\alpha_aS\subset S_a$ (Lemma 1(4)), this holds if
$\varphi|_{S_a}=0$. Conversely let $\varphi|_{\alpha_aS}=0$ and $x\in S_a$. Then $\gamma_at^ix\in\alpha_aS$, and
$\gamma_at^ix=\prod_b(1-t^{k_{ab}})t^ix$ because $\mathcal T_a$ fixes $S_a$. So $\varphi(x)=0$ by (★). $\square$

## 4. Core theorem

**Theorem 5.** Let $S$ be the module of a planon-modular p-theory and suppose that $S\cong S^\star$ as $\mathcal T$-modules. Then
$C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$.

*Proof.* Let $\Phi:S\to S^\star$ be an isomorphism of $\mathcal T$-modules. By Lemma 1(3) and 1(4), $\Phi$ maps $S_a$ onto $(S^\star)_a$ and
$K_a$ onto $\{\varphi:\alpha_a\varphi=0\}=\ker\rho_a$ (Lemma 4(2)).

*Step 1: $|W_1|\le|C|$.* Apply Lemma 3 to $\pi:S\hookrightarrow Q$, with finite quotient $C$. The image of
$Q^\star=\bigoplus_aQ_a^\star$ in $S^\star$ is $\sum_a(S^\star)_a$ by Lemma 4(1). Therefore
$$W_1=S\Big/\sum_aS_a\ \xrightarrow[\ \Phi\ ]{\cong}\ S^\star\Big/\sum_a(S^\star)_a=S^\star/Q^\star\ \overset{\theta}{\hookrightarrow}\ \mathrm{Hom}(C,\mathbb Q/\mathbb Z). \tag{4.1}$$

*Step 2: $|C|\le|W_1|$.* Apply Lemma 3 to $\bigoplus_aS_a\subset S$, with finite quotient $W_1$. The restriction
$\rho=(\rho_a)_a:S^\star\to\bigoplus_a(S_a)^\star$ is injective and
$\theta:\bigoplus_a(S_a)^\star/\rho(S^\star)\hookrightarrow\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$. Since $\Phi(K_a)=\ker\rho_a$, $\Phi$ induces
isomorphisms $Q_a=S/K_a\cong\rho_a(S^\star)$, $\pi_a(x)\mapsto\rho_a(\Phi(x))$. Their sum maps $Q$ onto $\bigoplus_a\rho_a(S^\star)$ and
$\pi(S)$ onto $\rho(S^\star)$. Therefore
$$C=Q/\pi(S)\ \cong\ \bigoplus_a\rho_a(S^\star)\Big/\rho(S^\star)\ \subset\ \bigoplus_a(S_a)^\star\Big/\rho(S^\star)\ \overset{\theta}{\hookrightarrow}\ \mathrm{Hom}(W_1,\mathbb Q/\mathbb Z). \tag{4.2}$$

*Step 3.* $C$ and $W_1$ are finite (Lemma 2), and a finite abelian group has as many characters as elements. So (4.1) and (4.2) give
$|W_1|\le|C|\le|W_1|$, and both injections are isomorphisms. $\square$

A finite abelian group is isomorphic to its character group, so also $C\cong W_1$. The counting argument does not lose the group
structure: (4.2) is an injective homomorphism between groups of equal order. This is where composite $n$ could have caused trouble and does not.

*Translations.* All maps commute with $\mathcal T$, so $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$ also as $\mathcal T$-modules. But translations act on a character group through their inverses, so $C\cong W_1$ holds in general only
as abelian groups. Example: let $x,y,z$ act on $G=\mathbb Z_7$ as multiplication by $2$, and let $\mathcal T_a$ be generated by the cubes of the two coordinate translations of the coordinate plane $a$; it acts trivially on $G$, because $2^3\equiv1$ mod $7$. Let $S^X$ be the kernel of
$\bigoplus_{a=1}^3\mathbb Z_7[\mathcal T/\mathcal T_a]\to G$, $1\mapsto1$ in each summand. Its plane charges are $Q_a=\mathbb Z_7[\mathcal T/\mathcal T_a]$, and its $a$-oriented planons are the kernel of $\mathbb Z_7[\mathcal T/\mathcal T_a]\to G$. So $C(S^X)\cong G$ and
$W_1(S^X)\cong\ker(G^3\to G)\cong G^2$, and $x$ acts on both as $2$. For the dual sector $(S^X)^\star$ the two groups are exchanged and dualized, as in Corollary A2: $C\cong\mathrm{Hom}(G^2,\mathbb Q/\mathbb Z)$ and $W_1\cong\mathrm{Hom}(G,\mathbb Q/\mathbb Z)$, and $x$ acts on both as $2^{-1}=4$.
So for $S=S^X\oplus(S^X)^\star$ the eigenvalues of $x$ are $2,4,4$ on $C$ and $2,2,4$ on $W_1$.

This example belongs to the class of Theorem A. With $\langle(p,\psi),(x,\varphi)\rangle_a=\varphi(p)+\psi(x)$ on $S_a\times S$ it is a planon-modular p-theory (by Lemmas 3 and 4 for $S^X$, which is itself planon-modular with a pairing as in Section 9). And $S^X\subset\bigoplus_a\mathbb Z_7[\mathcal T/\mathcal T_a]$ is pure of dimension 1, so $S\cong S^X\oplus(S^X)^\vee$ is totally pointlike
[B, Cor. 6.6, Rem. 6.8, Prop. 7.12]; $(x,\varphi)\mapsto(\varphi,-\mathrm{scan}(x))$, with the canonical map $\mathrm{scan}:S^X\to(S^X)^{\vee\vee}$, is an antisymmetric isomorphism $S\to S^\vee$ in the sense of [B, Eq. (52)]; so by the converse part of [B, Cor. 7.23], which holds at odd
fusion order, $S$ is the fusion module of a nondegenerate point-like BFC.

**Explicit form.** With $\beta(x,y):=\Phi(x)(y)$, the isomorphism (4.2) sends the class of $q=(\pi_a(x_a))_a\in Q$ to the character
$$s\ \longmapsto\ \sum_{a}\sum_{k\in\mathbb Z}\beta\big(x_a,\,t^{jk}p_a\big),\qquad (t^j-1)s=\sum_ap_a,\ \ p_a\in S_a, \tag{4.3}$$
where $t^j$, $j\ge1$, acts trivially on $W_1$.

**Example (X-cube, by hand).** Let $B_a=\mathbb Z_n[t_a^{\pm1}]$, $a=1,2,3$, and write $f_{a,i}$ for the coefficient of $t_a^i$ in $f_a$. The fracton sector is
$S^e=\{f\in\bigoplus_aB_a: f_1(1)=f_2(1)=f_3(1)\}$, the lineon sector is $S^m=\{g\in\bigoplus_aB_a:\sum_ag_a(1)=0\}$, and
$$\beta(f,g)=\sum_a\sum_i f_{a,i}\sum_{l\le i}g_{a,l}$$
is translation invariant. Take $t=xyz$, which acts on each $B_a$ as $t_a$. Then $\beta(f,t^kg)$ vanishes term by term for large $k$ and equals $f_1(1)\sum_ag_a(1)=0$ for large $-k$, so $\beta$ is local along $t$. Put
$\Phi(f)(g)=\Phi(g)(f)=\beta(f,g)$ for $f\in S^e$, $g\in S^m$. For $j=1$ the sums over $k$ in (4.3) are, in the component $a$, $\sum_k\sum_{l\le i}(t^k(t-1)g_a)_l=-g_a(1)$ and
$\sum_k\sum_i(t^k(t-1)f_a)_i\sum_{l\le i}q_{a,l}=f_a(1)q_a(1)$. So (4.3) for the fracton and for the lineon sector reads
$$C^e\times W_1^m\to\mathbb Z_n,\ (q,g)\mapsto-\sum_aq_a(1)g_a(1);\qquad C^m\times W_1^e\to\mathbb Z_n,\ (q,f)\mapsto f_1(1)\sum_aq_a(1).$$
These are the perfect pairings of $C^e=\mathbb Z_n^3/\langle(1,1,1)\rangle$ with $W_1^m=\{c\in\mathbb Z_n^3:\sum c_a=0\}$ and of $C^m=\mathbb Z_n$ with $W_1^e=\mathbb Z_n$.
The constraints on fractons are labelled by the lineons, and the constraint on lineons by the fracton. (Checked in `code/check_xcube_pairing.py`.)

**Without self-duality.** The map $\theta$ in (4.1) does not involve $\Phi$. It is bijective for every planon-modular p-theory, whether or not $S\cong S^\star$:
$$S^\star\Big/\sum_a(S^\star)_a\ \xrightarrow[\ \theta\ ]{\cong}\ \mathrm{Hom}(C,\mathbb Q/\mathbb Z). \tag{4.4}$$
*Proof.* By Step 1 of the proof of Theorem 5, $\theta$ is defined and injective. Let $\chi$ be a character of $C$, regarded as a homomorphism $\chi:Q\to\mathbb Q/\mathbb Z$ that vanishes on $\pi(S)$. We look for $\varphi\in S^\star$ with $\theta_\varphi=\chi$; the idea is to cut off $-\chi$ at one end.
First, $Q$ is a submodule of a free module $B^m$ over $B=\mathbb Z_n[t^{\pm1}]$: if $p_1,\dots,p_r$ generate $S_a$ over $B$ (Lemma 2(1)), then $\pi_a(x)\mapsto\big(\sum_{i\in\mathbb Z}\langle t^ip_l,x\rangle_a\,t^i\big)_{l=1,\dots,r}$ is a well-defined injective map $Q_a\to B^r$ by (P4) and the definition of $K_a$, and it is $B$-linear by (P1).
Let $Q_+$ be the group of all elements of $Q\subset B^m$ that contain only powers $t^i$ with $i>0$, and $Q_-$ the group of those that contain only powers with $i\le0$. Then $Q_+\cap Q_-=0$, and for every $y\in Q$ we have $t^iy\in Q_+$ and $t^{-i}y\in Q_-$ for all large $i$.
As $\mathbb Q/\mathbb Z$ is divisible, there is a homomorphism $\psi:Q\to\mathbb Q/\mathbb Z$ that is $0$ on $Q_+$ and equal to $-\chi$ on $Q_-$. Put $\varphi=\psi\circ\pi$. It is local: for $x\in S$ and large $i$ we have $\varphi(t^ix)=0$, because $t^i\pi(x)\in Q_+$, and $\varphi(t^{-i}x)=-\chi(\pi(t^{-i}x))=0$.
With $j$ as in (3.1), the sum (3.1) telescopes: for $y\in Q$ and large $K$, $\theta_\varphi(y)=\psi(t^{j(K+1)}y)-\psi(t^{-jK}y)=\chi(t^{-jK}y)=\chi(y)$, because $t^j$ acts trivially on $C$. $\square$

As $C$ is finite, it follows that $C\cong W_1$ if and only if the groups $S/\sum_aS_a$ and $S^\star/\sum_a(S^\star)_a$ are isomorphic. If $S\cong S^\star$ as $\mathcal T$-modules, they are, because $S_a$ is the part of $S$ fixed by $\mathcal T_a$ (Lemma 1(3)); this is a second proof of Theorem 5, without Lemma 4(2) and without counting.
In the first example of Section 9 they are not: there $S$ is the lineon sector $S^m$ of the X-cube model, $S^\star\cong S^e$ by the pairing $\beta$ above, and the two groups are $W_1^m\cong\mathbb Z_n^2$ and $W_1^e\cong\mathbb Z_n$.
They can also be isomorphic when $S\not\cong S^\star$: take the direct sum of a fracton sector for three planes and a lineon sector for three other planes (with pairings as in Section 9). Then $C\cong W_1\cong\mathbb Z_n^3$, but in $S^\star$ the two kinds of sectors are exchanged.
(Two reviewers, R1 and R4, had noted (4.4), with arguments that use $\mathrm{Ext}$ groups; in substance it is also in #17750, see Section 11. No proof below uses it.)

## 5. Statistical duality $S\cong E^2(S)$ for Pauli codes and nondegenerate BFCs

(If $S$ is planon-modular and belongs to a Pauli code with $L=L^\perp$ or to a nondegenerate BFC, there is also an elementary proof of $S\cong S^\star$ that uses neither Ext groups nor anything from this section. It is written out in Lean; an outline is in `lean/README.md`.)

Write $E^i(M)=\mathrm{Ext}^i_{R_n}(\overline M,R_n)$ for an $R_n$-module $M$. We show $S\cong E^2(S)$. If $S$ is finitely generated over $\mathbb Z_n[t^{\pm1}]$, as in every planon-modular theory with $t$ as in Section 2 (Lemma 2), then $E^2(S)\cong S^\star$ by Lemma 7.

**Lemma 6.** Let $A$ be a commutative Noetherian ring and $N$ an $A[u^{\pm1}]$-module.
1. There is an exact sequence $0\to A[u^{\pm1}]\otimes_AN\xrightarrow{\delta}A[u^{\pm1}]\otimes_AN\xrightarrow{\varepsilon}N\to0$ of
   $A[u^{\pm1}]$-modules, $\delta(u^i\otimes y)=u^{i+1}\otimes y-u^i\otimes uy$, $\varepsilon(u^i\otimes y)=u^iy$.
2. If $N$ is finitely generated over $A$, then $\mathrm{Ext}^{i+1}_{A[u^{\pm1}]}(N,A[u^{\pm1}])\cong\mathrm{Ext}^i_A(N,A)$ for $i\ge0$, naturally in $N$.

*Proof.* (1) $\varepsilon\delta=0$ and $\varepsilon$ is onto. $\delta$ is injective: look at the coefficient of the highest power of $u$. Modulo
$\mathrm{im}\,\delta$ we have $u^i\otimes y\equiv1\otimes u^iy$, so an element of $\ker\varepsilon$ is $\equiv1\otimes0$.
(2) $A[u^{\pm1}]$ is flat over $A$ and $N$ has a resolution by finitely generated free $A$-modules, so
$\mathrm{Ext}^i_{A[u^{\pm1}]}(A[u^{\pm1}]\otimes_AN,A[u^{\pm1}])=\mathrm{Ext}^i_A(N,A[u^{\pm1}])=\mathrm{Ext}^i_A(N,A)[u^{\pm1}]$. Here $\delta$
induces $\delta^*=u-u_N^*$, where $u_N^*$ is the automorphism of $\mathrm{Ext}^i_A(N,A)$ induced by $u:N\to N$. $\delta^*$ is injective (highest
power of $u$), and its cokernel is $\mathrm{Ext}^i_A(N,A)$ via $\sum_iu^ie_i\mapsto\sum_i(u_N^*)^ie_i$, as in (1). The long exact sequence of
(1) splits into short ones and gives the claim. $\square$

**Lemma 7.** If $N$ is an $R_n$-module that is finitely generated over $B=\mathbb Z_n[t^{\pm1}]$, $t$ primitive, then
$E^2(N)\cong N^\star$ as $R_n$-modules, naturally in $N$.

*Proof.* Complete $t$ to a basis $t,u,v$ of $\mathcal T$, so $R_n=B[u^{\pm1}][v^{\pm1}]$. Lemma 6(2), used twice for the module $\overline N$, gives
$\mathrm{Ext}^2_{R_n}(\overline N,R_n)\cong\mathrm{Hom}_B(\overline N,B)$. A $B$-linear $f:\overline N\to B$ is determined by the functional
$\varphi(y)=$ (coefficient of $t^0$ in $f(y)$) $\in\mathbb Z_n\cong\frac1n\mathbb Z/\mathbb Z$. This $\varphi$ is local, since $\varphi(t^ky)$ is the
coefficient of $t^{k}$ in $f(y)$ (on $\overline N$, $f(ty)=t^{-1}f(y)$); conversely a local $\varphi$ gives
$f(y)=\sum_k\varphi(t^ky)t^k$ (cf. [EDP, Prop. 4.49]). By naturality $g\in\mathcal T$ acts on $\mathrm{Ext}^2_{R_n}(\overline N,R_n)$ through its action on
$\overline N$, i.e. as $\varphi\mapsto\varphi(g^{-1}\,\cdot)$. $\square$

**Lemma 8.** Let $M$ be a finitely generated $R_n$-module. (1) $E^i(M)=0$ for $i\ge4$. (2) $E^3(M)$ is finite.

*Proof.* (1) Say that a Noetherian ring $A$ has property $I_d$ if $\mathrm{Ext}^i_A(N,G)=0$ for all $i>d$, all $A$-modules $N$ and all
free $A$-modules $G$. If $A$ has $I_d$, then $A[u^{\pm1}]$ has $I_{d+1}$: a free $A[u^{\pm1}]$-module $G$ is free over $A$, so
$\mathrm{Ext}^i_{A[u^{\pm1}]}(A[u^{\pm1}]\otimes_AN,G)=\mathrm{Ext}^i_A(N,G)=0$ for $i>d$, and the long exact sequence of Lemma 6(1) gives
$\mathrm{Ext}^i_{A[u^{\pm1}]}(N,G)=0$ for $i>d+1$. $\mathbb Z_n$ is an injective $\mathbb Z_n$-module (Baer's criterion), and so is every free
$\mathbb Z_n$-module, because $\mathbb Z_n$ is Noetherian; this is $I_0$. So $R_n$ has $I_3$.

(2) By the Chinese remainder theorem let $n=p^k$. Let $x_1,x_2,x_3$ be a basis of $\mathcal T$, and let $\Sigma_i\subset\mathbb Z_n[x_i^{\pm1}]$ be the
set of elements that are nonzero modulo $p$; these are the non-zero-divisors. $\Lambda_i=\Sigma_i^{-1}\mathbb Z_n[x_i^{\pm1}]$ is a local ring whose
maximal ideal $(p)$ is nilpotent, so every nonzero element is $p^j$ times a unit, the ideals are $(p^j)$, and
$\{y:p^{k-j}y=0\}=(p^j)$. A homomorphism $f:(p^j)\to\Lambda_i$ satisfies $p^{k-j}f(p^j)=0$, so $f(p^j)=p^jz$ and $f$ extends to $\Lambda_i$. By
Baer's criterion $\Lambda_i$ is self-injective, hence has $I_0$, and $\Sigma_i^{-1}R_n$, a Laurent polynomial ring over $\Lambda_i$ in two
variables, has $I_2$. Localization commutes with $\mathrm{Ext}$ in a finitely generated first argument, so $\Sigma_i^{-1}E^3(M)=0$. As $E^3(M)$ is finitely generated, it is annihilated by some $s_i\in\Sigma_i$, for each $i=1,2,3$.
So $E^3(M)$ is a finitely generated module over $\bigotimes_i\mathbb Z_n[x_i^{\pm1}]/(s_i)$. Each factor is finite: it is filtered by powers of $p$
with quotients that are quotients of the finite ring $\mathbb F_p[x_i^{\pm1}]/(\bar s_i)$, $\bar s_i\ne0$. $\square$

**(FM)** *A finite submodule $N$ of a module without nonzero fully mobile elements is zero*, because the $\mathcal T$-orbit of $y\in N$ is finite,
so $\mathcal T_y$ has finite index.

**Proposition 9 (Pauli codes).** Let $P=P_0\otimes_{\mathbb Z_n}R_n$ with $P_0$ a finite $\mathbb Z_n$-module, and let $\Omega$ be a sesquilinear,
antisymmetric form on $P$ (i.e. $\Omega(gx,y)=g^{-1}\Omega(x,y)$, $\Omega(x,gy)=g\,\Omega(x,y)$ for $g\in\mathcal T$, and $\Omega(x,y)=-\overline{\Omega(y,x)}$) such that $p\mapsto\Omega(\cdot,p)$ is an isomorphism $P\cong P^*$, where $M^*:=E^0(M)=\mathrm{Hom}_{R_n}(\overline M,R_n)$.
(For $\mathbb Z_n$ qudits $P=R_n^{2k}$ with the standard form. If the qudits in the unit cell have different dimensions, $P_0=G\oplus\widehat G$ for a finite abelian group $G$; these are the quasi-free modules and stabilizer codes of
[RY, Defs. 16, 19, Prop. 18].) Let $L=L^\perp\subset P$ and
$S=L^*/\mathrm{im}(P)$ (excitations modulo locally creatable ones), and suppose that $S$ has no nonzero fully mobile element. Then
$S\cong E^2(S)$ as $R_n$-modules.

*Proof.* Let $U=P/L$. The map $P\cong P^*\to L^*$, $p\mapsto\Omega(\cdot,p)|_L$, has kernel $L^\perp=L$, so
$$0\to U\to L^*\to S\to0 \tag{5.1}$$
is exact ($S\cong E^1(U)$ below is also [RY, Prop. 21]). We have $E^i(P)=\mathrm{Ext}^i_{\mathbb Z_n}(P_0,R_n)=0$ for $i\geq1$. So $0\to L\to P\to U\to0$ gives the exact sequence
$P^*\to L^*\to E^1(U)\to0$, i.e. $S\cong E^1(U)$. Next, choose a presentation $F_1\to F_0\to L\to0$ by finitely generated free modules and dualize:
$0\to L^*\to F_0^*\to F_1^*\to Y\to0$ is exact with $Y$ finitely generated and $F_i^*$ free. Shifting dimensions twice,
$E^i(L^*)\cong E^{i+2}(Y)$ for $i\ge1$. So $E^2(L^*)\cong E^4(Y)=0$ and $E^1(L^*)\cong E^3(Y)$ is finite, by Lemma 8. The long exact
sequence of (5.1),
$$E^1(L^*)\to E^1(U)\to E^2(S)\to E^2(L^*)=0,$$
shows that $S\cong E^1(U)\to E^2(S)$ is onto and that its kernel is finite. The kernel is zero by (FM). $\square$

**Proposition 10 (braided fusion complexes).** Let $(F,\lambda)$ be a nondegenerate BFC in $d=3$ such that $S=H_{-1}(F)$ has no nonzero fully mobile element, and let $nS=0$. Then
$S\cong E^2(S)$ (which is $S^\vee$) as $R$-modules.

*Proof.* (For point-like $F$ this is [B, Corollary 7.23] together with [B, Lemma 6.3]. The proof given here uses only the definition of a nondegenerate BFC and Lemma 8.)
For a complex $G$ of $R$-modules let $\mathbb D(G)=R\mathrm{Hom}_R(\overline G,R_{\mathbb Q/\mathbb Z})$. If the only homology of $G$ is a module $M$ in degree $-k$, then
$H_j(\mathbb D(G))=\mathrm{Ext}_R^{k-j}(\overline M,R_{\mathbb Q/\mathbb Z})$. If $mM=0$, then
$$\mathrm{Ext}_R^{i}(\overline M,R_{\mathbb Q/\mathbb Z})\cong\mathrm{Ext}_{R_m}^{i}(\overline M,R_m)\qquad(i\ge0), \tag{5.2}$$
because multiplication by $m$ on $R_{\mathbb Q/\mathbb Z}$ is onto with kernel $R_m$, so that $R\mathrm{Hom}_R(R_m,R_{\mathbb Q/\mathbb Z})=R_m$ (this is [B, Lemma 6.3]). In particular $S^\vee\cong E^2(S)$.

(a) *$H_j(D(F))\cong H_j(\mathbb D(F))$ for all $j$* [B, Theorem F.7, Lemma F.14(b)]. The reason is the following. If $F$ is bounded with finitely generated free terms over $R$, then $D(F)=R\mathrm{Hom}_R(\overline F,R_{\mathbb R/\mathbb Z})$. Here
$\mathbb R/\mathbb Z\cong\mathbb Q/\mathbb Z\oplus V$ with a $\mathbb Q$-vector space $V$, and $V$ contributes nothing: the homology modules $M$ of $F$ are torsion, and the groups $\mathrm{Ext}^i_R(\overline M,R\otimes V)$ are $\mathbb Q$-vector spaces annihilated
by the exponent of $M$. If the terms of $F$ are free over $R_m$, then $D(F)=\mathrm{Hom}_{R_m}(\overline F,R_m)$. There is a quasi-isomorphism $\widetilde F\to F$ from a complex of finitely generated free $R_m$-modules with $\widetilde F_i=0$ for $i<-3$: the inclusion of the
truncation of $F$ in degrees $\ge-3$ (with $\ker(F_{-3}\to F_{-4})$ in degree $-3$) is a quasi-isomorphism, because $H_i(F)=0$ for $i<-3$, and this truncation is bounded below with finitely generated terms, so it has such a resolution. The cone
$A$ of $\widetilde F\to F$ is an exact complex of finitely generated free $R_m$-modules. For the modules of cycles $Z_i\subset A_i$, dimension shifting gives $\mathrm{Ext}^1_{R_m}(\overline{Z_i},R_m)\cong\mathrm{Ext}^4_{R_m}(\overline{Z_{i-3}},R_m)$, which is $0$ by Lemma 8(1). So $\mathrm{Hom}_{R_m}(\overline A,R_m)$ is
exact, and $D(F)$ is quasi-isomorphic to $\mathrm{Hom}_{R_m}(\overline{\widetilde F},R_m)=R\mathrm{Hom}_{R_m}(\overline F,R_m)=\mathbb D(F)$.

(b) By definition $H_j(F)=0$ for $j>0$ and $j<-3$, and $H_0(F)=0$ by nondegeneracy. So there is a distinguished triangle $S[-1]\to F\to G\to$, where $S[-1]$ is $S$ placed in degree $-1$ and $G$ has only the homology modules
$M_2=H_{-2}(F)$ and $M_3=H_{-3}(F)$. Both are finitely generated and annihilated by some $m\geq1$, so by (5.2) and Lemma 8, applied to $R_m$:
* $H_{-2}(\mathbb D(G))=0$, since it is built from $\mathrm{Ext}^4_{R_m}(\overline{M_2},R_m)=0$ and $\mathrm{Ext}^5_{R_m}(\overline{M_3},R_m)=0$;
* $H_{-1}(\mathbb D(G))$ is finite, since it is built from $\mathrm{Ext}^3_{R_m}(\overline{M_2},R_m)$, which is finite, and $\mathrm{Ext}^4_{R_m}(\overline{M_3},R_m)=0$.

The triangle gives the exact sequence $H_{-1}(\mathbb D(G))\to H_{-1}(\mathbb D(F))\to E^2(S)\to H_{-2}(\mathbb D(G))=0$. By (a) and because $\lambda$ is a quasi-isomorphism, $H_{-1}(\mathbb D(F))\cong H_{-1}(D(F))\cong H_{-1}(F)=S$. So there is a
surjection $S\to E^2(S)$ with finite kernel. The kernel is zero by (FM). $\square$

*Remarks.* The exact sequence is a special case of [B, Theorem 5.6]. By the second part of that theorem, $H_{-2}(F)\cong H_{-2}(D(F))\cong\mathrm{Ext}^3_R(\overline{M_0},R_{\mathbb Q/\mathbb Z})$, where $M_0$ is the
largest submodule of $S$ of Krull dimension $\le0$, i.e. the largest finite one; $M_0=0$ by (FM). And $H_{-3}(F)\cong H_{-3}(D(F))$ is built from groups $\mathrm{Ext}^i$ with $i\ge4$, so it is $0$. So under the hypothesis of
Proposition 10 $F$ is in fact point-like. This is the argument of [CSS, Lemma 7.4].

## 6. Proof of Theorem A and of the corollaries

*Theorem A.* After coarsening (Section 1) $S\cong H_{-1}(F)$ as $\mathcal T$-modules. A planon-modular theory has no nonzero fully mobile
sector, so $S\cong E^2(S)$ by Proposition 10. $S$ is finitely generated over $\mathbb Z_n[t^{\pm1}]$ by Lemma 2, so $E^2(S)\cong S^\star$ by
Lemma 7. Theorem 5 gives $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$. $\square$

*What is used.* Apart from planon-modularity, the only input is an isomorphism of $\mathcal T$-modules $S\cong S^\vee=E^2(S)$, called statistical duality in [B, Sec. 7]. Theorem A therefore holds for every planon-modular
theory whose point sectors satisfy statistical duality, whether or not a BFC is known. By (4.4) less is enough: $C\cong W_1$ holds if and only if $S/\sum_aS_a$ and $S^\star/\sum_a(S^\star)_a$ are isomorphic groups.

*Corollary A1.* The same with Proposition 9 in place of Proposition 10. $\square$

*The planon pairing of a Pauli code* satisfies (P1)-(P4). This is [W, Sec. II]; here is a short proof. Let $h_1,h_2$ be a basis of $\mathcal T_a$, let $\tilde p\in L^*$ represent $p\in S_a$, and choose $u_i\in P$ with
$\Omega(\cdot,u_i)|_L=(1-h_i)\tilde p$ (short string operators that move $p$ by $h_i$). Then $l_p:=(1-h_2)u_1-(1-h_1)u_2$ satisfies $\Omega(\cdot,l_p)|_L=0$, so $l_p\in L^\perp=L$; it is the small closed loop. For $x\in S$ with
representative $\tilde x\in L^*$ and $l\in L$ let $\tilde x_0(l)\in\mathbb Z_n$ be the constant coefficient of $\tilde x(l)$, i.e. the violation of the stabilizer $l$, and put
$$\langle p,x\rangle_a=\sum_{h\in\mathcal T_a}\tilde x_0(h\,l_p). \tag{6.1}$$
The sum is finite, because $\tilde x_0(hl)$ is the coefficient of $h$ in $\tilde x(l)$. Its partial sums over large rectangles are the phases of large closed loops of $p$, so (6.1) is the braiding of $p$ around $x$. It does not depend on the
choices: if $\tilde x$ is changed by $\Omega(\cdot,v)|_L$, or $u_i$ by an element of $L^\perp=L$, then (6.1) changes by telescoping sums of finitely supported functions on $\mathcal T_a$; if $\tilde p$ is changed by $\Omega(\cdot,v)|_L$ and $u_i$
by $(1-h_i)v$, then $l_p$ does not change. Another basis of $\mathcal T_a$ multiplies (6.1) by the determinant $\pm1$ of the change of basis: exchanging $h_1$ and $h_2$ replaces $l_p$ by $-l_p$, $h_1\to h_1^{-1}$ replaces it by $-h_1^{-1}l_p$, and $h_1\to h_1h_2$
(with $u_1\to u_1+h_1u_2$) does not change it. We take bases such that $\eta(h_1),\eta(h_2),\hat n_a$ is positively oriented; so the sign depends on the choice of $\hat n_a$, which does not change $K_a$. $\mathcal T_a$ can be replaced by a subgroup of finite index:
choose the basis such that $h_1^i,h_2^j$ is a basis of the subgroup; then the closed loop for the subgroup is $\sum_{0\le i'<i,\,0\le j'<j}h_1^{i'}h_2^{j'}l_p$, and (6.1) does not change. The change of basis works in the same way in the subgroup. So (6.1) can be computed with any two elements $h_1,h_2\in\mathcal T_a$ for which $\eta(h_1),\eta(h_2),\hat n_a$ is
positively oriented, and the sum over $\langle h_1,h_2\rangle$. (The sense in which a loop is traversed and the sign of a violation are conventions; changing them multiplies all pairings (6.1) by a common sign, which has no effect on the results.) (P1) and (P2) are clear. For (P4) let $g$ be transverse to $a$. Then the elements $hg^i$, $h\in\mathcal T_a$, $i\in\mathbb Z$, are pairwise distinct, and $\tilde x_0$ vanishes on all but finitely many
translates of $l_p$, so $\langle g^ip,x\rangle_a=\sum_h\tilde x_0(hg^il_p)=0$ for large $|i|$.

(P3) is used only in Section 8. For $f\in R_n$ let $\mathrm{pr}f\in R_a:=\mathbb Z_n[\mathcal T_a]$ be the part of $f$ supported on $\mathcal T_a$, and $\epsilon_a(f)$ the sum of the coefficients of $\mathrm{pr}f$. Then (6.1) is $\langle p,x\rangle_a=\epsilon_a(\tilde x(l_p))$. Let $p,p'\in S_a$, with
$\tilde p,u_i$ and $\tilde p',u'_i$ as above. We show
$$\langle p,p'\rangle_a=\epsilon_a\big(\Omega(u_2,u'_1)\big)=-\epsilon_a\big(\Omega(u_1,u'_2)\big) \tag{6.2}$$
(the string that carries $p'$ out of the loop of $p$ crosses this loop once). Put $X=\mathrm{pr}\,\tilde p'(l_p)$ and $E_{ij}=\mathrm{pr}\,\Omega(u_i,u'_j)$. As $\mathrm{pr}$ is $R_a$-linear and $(1-h_1)\tilde p'=\Omega(\cdot,u'_1)|_L$,
$$(1-h_1)X=\mathrm{pr}\,\Omega(l_p,u'_1)=(1-h_2^{-1})E_{11}-(1-h_1^{-1})E_{21},\qquad\text{i.e.}\qquad(1-h_1)(X-h_1^{-1}E_{21})=-h_2^{-1}(1-h_2)E_{11}.$$
$1-h_2$ is not a zero divisor in $R_a/(1-h_1)\cong\mathbb Z_n[h_2^{\pm1}]$, so $E_{11}\in(1-h_1)R_a$; and $1-h_1$ is not a zero divisor in $R_a$, so $X-h_1^{-1}E_{21}\in(1-h_2)R_a$. Hence $\epsilon_a(X)=\epsilon_a(E_{21})$. In the same way
$(1-h_2)X=\mathrm{pr}\,\Omega(l_p,u'_2)=(1-h_2^{-1})E_{12}-(1-h_1^{-1})E_{22}$ gives $\epsilon_a(X)=-\epsilon_a(E_{12})$. This is (6.2). As $\Omega$ is antisymmetric and $\epsilon_a(\overline f)=\epsilon_a(f)$, (6.2) gives
$\langle p',p\rangle_a=\epsilon_a(\Omega(u'_2,u_1))=-\epsilon_a(\Omega(u_1,u'_2))=\langle p,p'\rangle_a$. $\square$

*The ground state.* A frustration-free ground state is a state $\omega$ on the algebra of local operators with $\omega(\ell)=1$ for all stabilizers $\ell$ (for a fixed consistent choice of phases). This is what [B, p. 29] calls a ground state of a Pauli code. (In the wider sense that $\omega(a^*[H,a])\ge0$ for all local operators $a$, a state of least energy in a nontrivial point-like sector is a ground state as well; this sense is not used here.) That it is unique if and only if $L=L^\perp$ is stated in
[B, p. 30]; see also [RY, p. 15]. The reason is short. There is always at least one: the functional that is $1$ on the stabilizers and $0$ on all Pauli operators that are not multiples of stabilizers. It is a state, because for $a=\sum_pa_p\,p$ the number $\omega(a^*a)$ is a sum of absolute squares, one for each class of $P/L$. Let now $\omega$ be any frustration-free ground state. If $p\notin L^\perp$, some $\ell\in L$ satisfies $\ell p\ell^{-1}=\zeta p$ with $\zeta\ne1$. Since $\ell$ is unitary and $\omega(\ell)=1$, $\omega(\ell p\ell^{-1})=\omega(p)$ (Cauchy-Schwarz). So $\omega(p)=\zeta\,\omega(p)$ and $\omega(p)=0$. So there is only one if $L=L^\perp$. If $p\in L^\perp\setminus L$, the character of
$L$ given by the phases has at least two extensions to $L+\mathbb Zp$, and each of them, continued by $0$ to all other Pauli operators, is a state for the same reason. (Also proved in Lean, `lean/PC4933/GroundState.lean`; the second state for $p\in L^\perp\setminus L$ is constructed there as a superposition.)

*Corollary A2.* For a CSS code $P=P_X\oplus P_Z$ (operators of $X$ type and of $Z$ type) with $P_X$, $P_Z$ isotropic, and $L=L_X\oplus L_Z$. Then $S=S_X\oplus S_Z$ with
$S_X=L_X^*/\mathrm{im}(P_Z)$, $S_Z=L_Z^*/\mathrm{im}(P_X)$. The proof of Proposition 9 respects the decomposition: with $U_X=P_X/L_X$ and
$U_Z=P_Z/L_Z$ one has $S_X\cong E^1(U_X)$, $S_Z\cong E^1(U_Z)$ and exact sequences $0\to U_Z\to L_X^*\to S_X\to0$, $0\to U_X\to L_Z^*\to S_Z\to0$,
so it gives $S_Z\cong E^2(S_X)$ and $S_X\cong E^2(S_Z)$. With Lemma 7 there is an isomorphism $\Phi:S\to S^\star$ with $\Phi(S_X)=(S_Z)^\star$ and
$\Phi(S_Z)=(S_X)^\star$. By Lemma 1(3),(4) $S_a$ is the common kernel of the elements $1-g$, $g\in\mathcal T_a$, and $K_a$ the kernel of $\alpha_a$ on $S$, so they, and with them
$Q$, $C$, $W_1$, are direct sums of an $X$ and a $Z$ part. All maps in Lemmas 3, 4 and in (4.1), (4.2) are natural, hence respect
the decomposition. So (4.1) contains an injection $W_1^Z\hookrightarrow\mathrm{Hom}(C_X,\mathbb Q/\mathbb Z)$ and (4.2) an injection
$C_X\hookrightarrow\mathrm{Hom}(W_1^Z,\mathbb Q/\mathbb Z)$; by counting both are isomorphisms. The same with $X$ and $Z$ exchanged. $\square$
(The duality $S_Z\cong E^2(S_X)$ can also be taken from [CSS, Theorem 3.11 and Lemma 7.4].)

## 7. Physical meaning

A planon-modular p-theory records only the braiding of planons $p$ with sectors $x$. In a gapped phase described by a nondegenerate BFC there is more: a
translation-invariant pairing $\beta(x,y)$ of *all* sectors, local along $t$, with $S\cong S^\star$ (this is $\Phi$). This pairing turns every
non-planon sector $s$ into a constraint on plane charges, by (4.3): translate $s$ by $t^j$; since $W_1$ is finite, for suitable $j$ the
difference $(t^j-1)s=\sum_ap_a$ is a sum of planons; the braiding of $x$ with the periodic array $\sum_kt^{jk}(t^j-1)s$ telescopes to zero.
So $\sum_a\sum_k\beta(x,t^{jk}p_a)=0$ for every actual sector $x$: this is a linear relation between the plane charges of $x$, trivial if $s$ is a sum of
planons. This gives the map $W_1\to\mathrm{Hom}(C,\mathbb Q/\mathbb Z)$. Theorem 5 says that for perfect $\beta$ all constraints arise in this way and
that they are independent. (4.4) says the same for every planon-modular p-theory, with local functionals on $S$ in place of the sectors $s$: every linear relation between the plane charges of the sectors comes, by (3.1), from a local functional on $S$, and the relation is trivial if and only if this functional is a sum of local functionals of single plane charges. (If neither $x$ nor $y$ is a planon, $\beta(x,y)$ depends on the choice of $t$. In the example of Section 4 take
$t=xyz^{-1}$ instead of $xyz$: locality along $t$ then requires the third component $\sum_if_{3,i}\sum_{l>i}g_{3,l}$. This changes the planon pairing only by the sign of $\langle\cdot,\cdot\rangle_3$, but the pairing of the fracton $(1,1,1)$ with the
lineon $(1,0,-1)$ changes from $0$ to $1$.)

For $p\in S_a$ the values $\beta(x,p)$ themselves satisfy (P1), (P2), (P4), which is all that Sections 2-6 use of a planon pairing. ((P3) can fail for a general isomorphism $\Phi$, for example if one that satisfies it is composed with a translation.) That they
agree, up to the sign convention $\hat n_a\to-\hat n_a$, with the measured planon braiding is not needed for Theorem A. For Pauli codes there is an isomorphism $\Phi$ with this property (Proposition 12); for other phases it is expected, but not proved here. Conversely, a given planon braiding extends to a translation-invariant pairing of all sectors that is
local along $t$, not necessarily perfect, if and only if it has the property (A) of Section 8 (Theorem B(3)).

## 8. Other gapped Hamiltonians: a criterion, and what is open

For a local gapped Hamiltonian that is not known to be described by a nondegenerate BFC we can use only its p-theory: the planons and their braiding with all point sectors. (Which gapped phases are described by
a nondegenerate BFC is Question 1.2 of [B]; the answer expected there is "gapped abelian phases". Conjecture 1.1 of [B] says that a BFC describes a gapped phase if and only if it is nondegenerate. Both are open.) This section says what suffices for such a
Hamiltonian. In short: $W_1$ is a subgroup of a finite group $D$ on which the planon braiding defines an alternating form $\delta$, and $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$ holds if $W_1=W_1^\perp$. For planon-modular Pauli codes with $L=L^\perp$ we prove $W_1=W_1^\perp$. For general
Hamiltonians $W_1\subset W_1^\perp$ follows from locality, by a physical argument; the other inclusion is a case of the excitation-detector principle, and it is what remains open. Propositions 13 and 15 derive both inclusions from properties that we expect
of the two-dimensional system obtained by making a transverse direction periodic, and of the line-like excitations in this direction (Proposition 15 if these are abelian). For planon-modular Pauli codes with $L=L^\perp$ the assumptions of both propositions are proved; otherwise we give only physical arguments for these properties.

**The group $D$ and the form $\delta$.** By Lemma 1(3), $\pi_b(S_a)=0$ for $b\ne a$, and $\pi_a$ is injective on $S_a$, because $S_a\cap K_a=\bigcap_bK_b=0$. Put $D_a=Q_a/\pi_a(S_a)$ and
$D=\bigoplus_aD_a=Q/\pi(\bigoplus_aS_a)$. These groups are finite, because $\alpha_aQ_a\subset\pi_a(S_a)$ by Lemma 1(4) and $Q_a/\alpha_aQ_a$ is finite (proof of Lemma 2). As $\pi$ is injective, it embeds $W_1$ in $D$, and
$$0\to W_1\to D\to C\to0 \tag{8.1}$$
is exact. We regard $W_1$ as a subgroup of $D$. (The group $D=Q/\pi(S^{(1)})\cong\bigoplus_aQ_a/\pi_a(S_a)$, its finiteness and the inclusion $W_1\subset D$ are in [W, Lemma A.22 and the proof of Theorem A.21, Eqs. (A23), (A24)]; (8.1) follows at once.
The form $\delta$ and the criterion below are not in [W].)

Call $g\in\mathcal T$ *admissible* for $a$ if $\hat n_a\cdot\eta(g)>0$ and $g$ acts trivially on $D_a$. (Every $g$ with $\hat n_a\cdot\eta(g)>0$ has an admissible power.) Let $q,q'\in Q_a$, $q'=\pi_a(x')$, and let $p\in S_a$ be the element with
$\pi_a(p)=(g-1)q$. Put
$$\delta_a(q,q')=\sum_{k\in\mathbb Z}\langle g^kp,x'\rangle_a . \tag{8.2}$$
The sum is finite by (P4), since $g$ is transverse to $a$.

**Lemma 11.** (8.2) defines a bilinear form $\delta_a:D_a\times D_a\to\mathbb Z_n\cong\frac1n\mathbb Z/\mathbb Z$. It does not depend on the choice of $g$, and $\delta_a(q,q)=0$ for all $q$.

*Proof.* (8.2) is additive in $q$ and $q'$ and does not depend on the choice of $x'$.
(i) If $q=\pi_a(p_1)$ with $p_1\in S_a$, then $p=(g-1)p_1$ and the sum telescopes to $0$ by (P4).
(ii) Let $q=\pi_a(x)$ and $q'=\pi_a(p')$ with $p'\in S_a$. Since $g^kp\equiv g^{k+1}x-g^kx$ modulo $K_a$, (P3) gives $\langle g^kp,p'\rangle_a=\langle p',g^kp\rangle_a=\langle p',g^{k+1}x\rangle_a-\langle p',g^kx\rangle_a$. As
$\langle p',g^kx\rangle_a=\langle g^{-k}p',x\rangle_a$ vanishes for large $|k|$, the sum over $k$ is $0$. So $\delta_a$ is defined on $D_a\times D_a$.
(iii) For $m\ge1$, $(g^m-1)q=\pi_a\big(\sum_{j=0}^{m-1}g^jp\big)$ and $\sum_k\sum_{j=0}^{m-1}\langle g^{mk+j}p,x'\rangle_a=\sum_k\langle g^kp,x'\rangle_a$. So $g$ and $g^m$ give the same form. If $g$ and $g'$ are admissible, then $g'^m=hg^k$ for some $m\ge1$,
$h\in\mathcal T_a$ and $k\in\mathbb Z$, and $k>0$ because $\hat n_a\cdot\eta(g'^m)>0$. As $h$ acts trivially on $S_a$ and $Q_a$, $g'^m$ and $g^k$ give the same form. So $g'$ and $g$ do.
(iv) Let $q=q'=\pi_a(x)$ and $c_k=\langle g^kp,x\rangle_a$. As in (ii), $\langle g^kp,p\rangle_a=\langle g^kp,(g-1)x\rangle_a=c_{k-1}-c_k$. By (P3) and (P1) $\langle g^kp,p\rangle_a=\langle p,g^kp\rangle_a=\langle g^{-k}p,p\rangle_a$. So
$c_{k-1}-c_k=c_{-k-1}-c_{-k}$, i.e. $c_k+c_{-k-1}=c_{k-1}+c_{-k}$: the number $c_k+c_{-k-1}$ does not depend on $k$. It is $0$ for large $k$, hence always, and $\sum_{k\in\mathbb Z}c_k=\sum_{k\ge0}(c_k+c_{-k-1})=0$. $\square$

(If $\hat n_a$ is reversed, $\langle\cdot,\cdot\rangle_a$ changes its sign and $g$ is replaced by $g^{-1}$; $\delta_a$ does not change.) So $\delta=\sum_a\delta_a$ is an alternating form on $D$ that is determined by the p-theory. For a subgroup
$U\subset D$ let $U^\perp=\{q\in D:\delta(q,u)=0\ \forall u\in U\}$.

**Theorem B.** Let a planon-modular p-theory be given.
1. If $W_1=W_1^\perp$, then $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$.
2. If $W_1\subset W_1^\perp$ and $\delta$ is nondegenerate, there is an exact sequence $0\to H\to C\to\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)\to0$ with $H=W_1^\perp/W_1$. So in this case $C\cong W_1$ if and only if $W_1=W_1^\perp$, and
   $|C|/|W_1|=|H|$ is a perfect square.
3. Let $t$ be as in Section 2, and choose the signs of the normals such that $\hat n_a\cdot\eta(t)>0$ for all $a$. Then $W_1\subset W_1^\perp$ if and only if there is a homomorphism of $\mathcal T$-modules $\Phi:S\to S^\star$ with
   $\Phi(x)(p)=\langle p,x\rangle_a$ for all $a$, $p\in S_a$ and $x\in S$. This $\Phi$ is unique and injective. If $\Phi$ is bijective, then $W_1=W_1^\perp$.

*Proof.* Let $r:D\to\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$, $q\mapsto\delta(q,\cdot)|_{W_1}$. Its kernel is $W_1^\perp$. If $\delta$ is nondegenerate, then $D\to\mathrm{Hom}(D,\mathbb Q/\mathbb Z)$, $q\mapsto\delta(q,\cdot)$, is bijective, and $r$ is onto, because characters
extend from $W_1$ to $D$.

*A remark:* $W_1\cap D_a=0$ for every $a$. Let $s\in S$ with $\pi_b(s)\in\pi_b(S_b)$ for all $b\ne a$. Subtract planons from $s$ until $\pi_b(s)=0$ for all $b\neq a$; this does not change the class of $s$ in $W_1$. Then $s\in S_a$ by Lemma 1(3), so
the class is $0$.

(1) $\delta$ is nondegenerate: if $q=(q_a)_a\in D^\perp$, then every component $q_a\in D_a$ lies in $D^\perp\subset W_1^\perp=W_1$, so $q_a=0$ by the remark. So $r$ is onto with kernel $W_1$, and by (8.1) $C\cong D/W_1\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$.

(2) $r$ is onto and vanishes on $W_1$, so it induces a surjection $C\cong D/W_1\to\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$ with kernel $H$. So $|C|=|H|\,|W_1|$, and $C\cong W_1$ if and only if $H=0$. As $W_1^{\perp\perp}=W_1$, $\delta$ induces a nondegenerate alternating
form on $H$. The order of a finite abelian group with such a form is a square: let $u\in H$ have maximal order $m$; there is $v$ with $\delta(u,v)=\frac1m$, and $v$ also has order $m$. The form is nondegenerate on $\langle u,v\rangle\cong\mathbb Z_m^2$, so
$H=\langle u,v\rangle\oplus\langle u,v\rangle^\perp$, and so on.

(3) By (P4) and (P1), $\psi_x\big(\sum_ap_a\big)=\sum_a\langle p_a,x\rangle_a$ defines a homomorphism of $\mathcal T$-modules $S\to(\bigoplus_aS_a)^\star$, $x\mapsto\psi_x$. It is injective, because the theory is planon-modular. Choose $N\ge1$ such that $w:=t^N$ acts
trivially on $D$. For $s\in S$ let $(w-1)s=\sum_ap_a$, $p_a\in S_a$. Then $\pi_a(p_a)=(w-1)\pi_a(s)$, and $w$ is admissible for all $a$. So for the map $\theta$ of Lemma 3 for $\bigoplus_aS_a\subset S$ (with $j=N$ in (3.1))
$$\theta_{\psi_x}(s)=\sum_{k\in\mathbb Z}\psi_x\big(w^k(w-1)s\big)=\sum_a\sum_{k\in\mathbb Z}\langle w^kp_a,x\rangle_a=\delta(\pi(s),\pi(x)). \tag{8.3}$$
By Lemma 3, $\psi_x$ is the restriction of an element of $S^\star$ if and only if $\theta_{\psi_x}=0$, and this element is unique. So all $\psi_x$ extend if and only if $W_1\subset W_1^\perp$. By uniqueness the extensions $\Phi(x)$ depend on $x$ additively and
$\mathcal T$-equivariantly, and $\Phi$ is injective because $\psi$ is.

Let $\Phi$ be bijective and $q\in Q$ with $\delta(q,\pi(x))=0$ for all $x\in S$. Let $p\in\bigoplus_aS_a$ be the element with $\pi(p)=(w-1)q$. Then $\sum_k\varphi(w^kp)=0$ for all $\varphi\in\Phi(S)=S^\star$. The group $S/(w-1)S$ is finite (Lemma 2(1)), and
$$S^\star/(w-1)S^\star\to\mathrm{Hom}\big(S/(w-1)S,\mathbb Q/\mathbb Z\big),\qquad\varphi\mapsto\Big(y\mapsto\sum_{k\in\mathbb Z}\varphi(w^ky)\Big) \tag{8.4}$$
is injective: put $\varphi'((w-1)y)=\varphi(y)$; then the right-hand side is $\theta_{\varphi'}$ for the inclusion $(w-1)S\subset S$, and if it is $0$, Lemma 3 gives $\varphi'=\psi|_{(w-1)S}$ with $\psi\in S^\star$, i.e. $\varphi=(w^{-1}-1)\psi$. Since
$S\cong S^\star$, both groups in (8.4) have the same order, so (8.4) is bijective. So all characters of $S/(w-1)S$ vanish on $p$, i.e. $p=(w-1)s$ with $s\in S$, and $q=\pi(s)$ because $w-1$ is injective on $Q$ (Lemma 1(2)). Hence $W_1^\perp\subset W_1$. $\square$

If $\delta$ is degenerate, $C\cong W_1$ is possible with $W_1\ne W_1^\perp$ (Section 9). So $W_1=W_1^\perp$ is a sufficient condition; it is also necessary if $W_1\subset W_1^\perp$ and $\delta$ is nondegenerate.

**Proposition 12 (Pauli codes).** Let $L=L^\perp$ be a planon-modular Pauli code with the braiding (6.1), let $t$ be as in Section 2, and choose the signs of the normals such that $\hat n_a\cdot\eta(t)>0$ for all $a$. Then there is an isomorphism of $\mathcal T$-modules
$\Phi:S\to S^\star$ with $\Phi(x)(p)=\langle p,x\rangle_a$ for all $a$, $p\in S_a$ and $x\in S$. Hence $W_1=W_1^\perp$.

*Proof.* The last statement is Theorem B(3). Let $B=\mathbb Z_n[t^{\pm1}]$ and complete $t$ to a basis $e_1,e_2,t$ of $\mathcal T$ that $\eta$ maps to a positively oriented basis of $\mathbb R^3$. The groups $\mathcal T_a$ and $\langle e_i,t\rangle$ have rank 2, so they
have a common element other than $1$, and it is not a power of $t$. So there are $h_{a,i}=e_i^{r_{a,i}}t^{m_{a,i}}\in\mathcal T_a$ with $r_{a,i}\ge1$, $i=1,2$. As $\hat n_a\cdot\eta(t)>0$, the vectors $\eta(h_{a,1}),\eta(h_{a,2}),\hat n_a$ are positively oriented for every
$a$. So (6.1) may be computed with $h_1=h_{a,1}$, $h_2=h_{a,2}$ and the sum over $\langle h_1,h_2\rangle$ (Section 6).

*Construction.* We use the notation of Proposition 9. The elements $f_1=\prod_a(1-h_{a,1})$ and $f_2=\prod_a(1-h_{a,2})$ of $R_n$ annihilate $Q$ (Lemma 1(1)), hence $S$. (Equal factors may be taken only once: the proof uses only that $f_i$ is a multiple of $1-h_{a,i}$ for every $a$ and that its highest and lowest coefficients in $e_i$ are units.) Let $R'=R_n/(\overline{f_1},\overline{f_2})$. For $y\in S$ with representative $\tilde y\in L^*$ choose $U_y,V_y\in P$ with
$\Omega(\cdot,U_y)|_L=f_1\tilde y$ and $\Omega(\cdot,V_y)|_L=f_2\tilde y$, and put
$$\Lambda_y=f_2U_y-f_1V_y\in L^\perp=L,\qquad \hat\beta(x,y)=\tilde x(\Lambda_y)\ \mathrm{mod}\ (\overline{f_1},\overline{f_2})\ \in R'. \tag{8.5}$$
$\hat\beta$ is well defined: if $\Omega(\cdot,v)|_L$ is added to $\tilde x$, then $\tilde x(\Lambda_y)$ changes by $\Omega(\Lambda_y,v)=\overline{f_2}\,\Omega(U_y,v)-\overline{f_1}\,\Omega(V_y,v)$; if elements $l,l'$ of $L^\perp=L$ are added to $U_y,V_y$, it changes by
$\overline{f_2}\,\tilde x(l)-\overline{f_1}\,\tilde x(l')$; if $\Omega(\cdot,v)|_L$ is added to $\tilde y$, add $f_1v,f_2v$ to $U_y,V_y$, and $\Lambda_y$ stays the same. $\hat\beta(x,y)$ is $R_n$-linear in $x$, and $\hat\beta(x,\cdot)$ is an $R_n$-linear map $\overline S\to R'$.

(a) *$x\mapsto \hat\beta(x,\cdot)$ is an isomorphism $S\to\mathrm{Hom}_{R_n}(\overline S,R')$.* Let $\xi\in\mathrm{Ext}^2_{R_n}(\overline S,\overline L)$ be the class of the exact sequence $0\to\overline L\to\overline P\to\overline{L^*}\to\overline S\to0$, which is composed of $0\to L\to P\to U\to0$ and
(5.1). The isomorphism $S\cong E^1(U)\cong E^2(S)$ in the proof of Proposition 9 is a composition of two connecting homomorphisms. A connecting homomorphism is, up to sign, the Yoneda product with the class of the extension. So up to a sign the isomorphism is $x\mapsto\tilde x_*\xi$ with $\tilde x:\overline L\to R_n$. $\overline{f_1}$ is a Laurent polynomial in $e_1$ over $B$ whose highest and
lowest coefficients are units, and $\overline{f_2}$ is one in $e_2$. So $\overline{f_1}$ is injective on $R_n$ and $\overline{f_2}$ on $R_n/(\overline{f_1})$. Therefore $R'$ has the free resolution (Koszul complex)
$$0\to R_n\kappa_{12}\to R_n\kappa_1\oplus R_n\kappa_2\to R_n\to R'\to0,\qquad\kappa_1\mapsto\overline{f_1},\quad\kappa_2\mapsto\overline{f_2},\quad\kappa_{12}\mapsto\overline{f_2}\,\kappa_1-\overline{f_1}\,\kappa_2,$$
and $\mathrm{Ext}^2_{R_n}(R',R_n)=R_n/(\overline{f_1},\overline{f_2})=R'$. If $M$ is an $R'$-module, then $\mathrm{Hom}_{R_n}(M,R_n)=0$ and $\mathrm{Ext}^1_{R_n}(M,R_n)\cong\mathrm{Hom}_{R_n}(M,R_n/(\overline{f_1}))=0$, because $\overline{f_1}$ and $\overline{f_2}$ annihilate $M$. So
$\mathrm{Ext}^2_{R_n}(\,\cdot\,,R_n)$ is left exact on $R'$-modules. For $y\in M$ let $\iota_y:R'\to M$ be the homomorphism with $\iota_y(1)=y$. The natural map
$$\mathrm{Ext}^2_{R_n}(M,R_n)\to\mathrm{Hom}_{R_n}\big(M,\mathrm{Ext}^2_{R_n}(R',R_n)\big),\qquad\zeta\mapsto(y\mapsto\iota_y^*\zeta),$$
is bijective if $M$ is a free $R'$-module of finite rank. Both sides are left exact in $M$, so it is bijective for every finitely generated $R'$-module, in particular for $\overline S$. For $y\in S$ the assignments $1\mapsto\tilde y$, $\kappa_1\mapsto U_y$, $\kappa_2\mapsto V_y$,
$\kappa_{12}\mapsto\Lambda_y$ define a map of complexes from the resolution of $R'$ to $\overline L\to\overline P\to\overline{L^*}$ that lifts $\iota_y:R'\to\overline S$ (on $\overline P$ and $\overline{L^*}$ the elements $\overline{f_i}$ act as $f_i$). So $\iota_y^*(\tilde x_*\xi)$ is the class of
$\tilde x(\Lambda_y)$, i.e. $\hat\beta(x,y)$, up to a sign that does not depend on $x$ and $y$. This proves (a).

(b) *$\mathrm{Hom}_{R_n}(\overline S,R')\cong S^\star$.* Let $\Delta_1$ be the expansion of $1/\overline{f_1}$ in $B((e_1^{-1}))$ minus the expansion of $1/\overline{f_1}$ in $B((e_1))$, and define $\Delta_2$ in the same way with $\overline{f_2}$ and $e_2$. For $r\in R_n$ let $\tau(r)\in B$ be the
coefficient of $e_1^0e_2^0$ in the formal series $r\Delta_1\Delta_2$. Since $\overline{f_1}\Delta_1=0=\overline{f_2}\Delta_2$, $\tau$ is a $B$-linear map $R'\to B$. The form $(r,r')\mapsto\tau(rr')$ on the free $B$-module $R'$ is perfect: $R'=R'_1\otimes_BR'_2$ with
$R'_i=B[e_i^{\pm1}]/(\overline{f_i})$, so it suffices to consider $R'_1$ with $\tau_1(r)=$ coefficient of $e_1^0$ in $r\Delta_1$. Let $d$ be the sum of the exponents $r_{a,1}$ of the factors of $f_1$. Then $\overline{f_1}=1+\dots+c\,e_1^{-d}$ with a unit $c\in B$. So the first expansion is $1$ plus terms with negative powers of $e_1$,
and the second one contains only powers $e_1^i$ with $i\ge d$. Hence $\tau_1(1)=1$ and $\tau_1(e_1^{-i})=0$ for $0<i<d$, and the matrix $\big(\tau_1(e_1^{-i}e_1^{j})\big)_{0\le i,j<d}$ of the form in the bases $\{e_1^{-i}\}$ and $\{e_1^j\}$ of $R'_1$ is unitriangular. So
$R'\cong\mathrm{Hom}_B(R',B)$, $r\mapsto\tau(r\,\cdot)$, and
$$\mathrm{Hom}_{R_n}(\overline S,R')\cong\mathrm{Hom}_{R'}\big(\overline S,\mathrm{Hom}_B(R',B)\big)=\mathrm{Hom}_B(\overline S,B),\qquad\chi\mapsto\tau\circ\chi.$$
By Lemma 2 and the proof of Lemma 7, $\mathrm{Hom}_B(\overline S,B)\cong S^\star$ by taking the coefficient of $t^0$. With (a), $\Phi(x)(y)=\beta(x,y):=$ coefficient of $t^0$ in $\tau(\hat\beta(x,y))$ defines an isomorphism of $\mathcal T$-modules $\Phi:S\to S^\star$.

(c) *Planons.* Let $p\in S_a$, $h_i=h_{a,i}$, and let $u_1,u_2$ and $l_p=(1-h_2)u_1-(1-h_1)u_2$ be as in Section 6. Write $f_i=(1-h_i)f_i'$. We can take $U_p=f_1'u_1$ and $V_p=f_2'u_2$. Then $\Lambda_p=f_1'f_2'l_p$ and
$\hat\beta(x,p)=\overline{f_1'}\,\overline{f_2'}\,\tilde x(l_p)$. The two expansions of $1/(1-h_i^{-1})$ are $\sum_{j\ge0}h_i^{-j}$ and $-\sum_{j\ge1}h_i^j$, so $\overline{f_i'}\Delta_i=\sum_{j\in\mathbb Z}h_i^j$. So $\Phi(x)(p)$ is the coefficient of $1$ in
$\tilde x(l_p)\sum_{i,j\in\mathbb Z}h_1^ih_2^j$, i.e. the sum of the coefficients of $\tilde x(l_p)$ at the elements of $\langle h_1,h_2\rangle$. This is (6.1). $\square$

With Theorem B(1) this gives a second proof of Corollary A1, in which the isomorphism comes from the measured braiding. (For point-like BFCs, [B, Rem. 8.14] shows that the homological braiding $S\to S^\vee$ determines how detectors act on point
sectors. Proposition 12 is an explicit version of this for the closed loops of planons in Pauli codes.)

**Neutral arrays of planons.** Let $t$, the signs of the normals and $w=t^N$ be as in Theorem B(3) and its proof. Consider the periodic array of the planons $w^kp_a$, $k\in\mathbb Z$, $a\in\mathcal A$, with given $p_a\in S_a$. We call it *neutral* if $\pi_a(p_a)\in(w-1)Q_a$ for every
$a$. So the neutral arrays are labelled by the elements $q=(q_a)_a\in Q$, with $\pi_a(p_a)=(w-1)q_a$. (Not every array is neutral. The detectors studied in [EDP] for planon-only orders are arbitrary arrays; there $D=0$ and $C=W_1=0$.) By (8.2), $\delta(q,\pi(x))$ is the total phase
when every planon of the array is carried once around the sector $x$ in its own plane, all of them in the same sense as seen along $t$. We call the array *trivial* if $q\in\pi(S)$. Let $q=\pi(s)$. Then $\sum_ap_a=(w-1)s$, so for each $k$ local operators can convert the planons
$w^kp_a$, $a\in\mathcal A$, into the excitations $w^{k+1}s$ and $-w^ks$, and these annihilate between neighbouring values of $k$. So a trivial array can be removed by local operators. In $D$, $W_1$ is the group of trivial neutral arrays, $W_1^\perp$ is the group of
neutral arrays that no point sector detects, and Theorem B(1) says: *if the neutral arrays that no point sector detects are exactly the trivial ones, then $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$.* We discuss the two inclusions separately.

*Interpretation: strings and charges.* Let $\mathcal T_D\subset\mathcal T$ be the subgroup of finite index that acts trivially on $D$, and for $u\in\mathcal T_D$ and $q\in Q$ let $p_u\in\bigoplus_aS_a$ be the element with $\pi(p_u)=(u-1)q$. Then $p_{uv}=p_u+u\,p_v$. So the planons $p_{u_1},\,u_1p_{u_2},\,u_1u_2p_{u_3},\dots$
form a string along the path $1,u_1,u_1u_2,\dots$, which can have any direction. Its total sector depends only on the end points and is $0$ for a closed path, and by $\pi(p_u)=uq-q$ planons see only its two ends. If $q=\pi(s)$, the string can be cut, with sectors $\pm s$ (translated) at the ends. If
$q\notin\pi(S)$, a string along a $u$ transverse to all planes cannot be cut, since $p_u=(u-1)s$ would imply $(u-1)(q-\pi(s))=0$, i.e. $q=\pi(s)$. (A string along the plane $a$ does not contain the part $q_a$.) So $C=Q/\pi(S)$ labels flexible strings of planons modulo those that can be cut. On the other hand, $W_1$ labels the point sectors modulo planons; they are fully mobile up to the emission of planons, since $(u-1)x\in\sum_aS_a$ for $x\in S$, $u\in\mathcal T_D$. The neutral arrays above are the infinite straight
strings along $t$, and $\delta(q,\pi(x))$ is the phase when such a string is carried around $x$. If $W_1=W_1^\perp$, the pairing of $C$ with $W_1$ is perfect: strings that cannot be cut and charges modulo planons detect each other completely, like flux loops and charges in a three-dimensional gauge theory.

**(A) A trivial array detects nothing: $W_1\subset W_1^\perp$ follows from locality.** This is a physical argument, at the level of rigour of the justification of (P1)-(P4) in [W, Sec. II]. (For planon-modular Pauli codes with $L=L^\perp$, $W_1=W_1^\perp$ is proved in Proposition 12.) Let $s,x\in S$ and
$(w-1)s=\sum_ap_a$. Let $x$ sit at the origin. Fix a closed path once around the line through $x$ parallel to $\eta(t)$, far from this line. Then choose $K$ large compared with the radius of the path, and consider the finite stack of the planons $w^kp_a$, $|k|\le K$,
$a\in\mathcal A$, around a line parallel to $\eta(t)$ through the starting point of the path.
1. Local operators along the stack convert it into an excitation near its upper end and one near its lower end, with sectors $w^{K+1}s$ and $-w^{-K}s$.
2. The group $\mathcal T'=\bigcap_a\mathcal T_a\langle w\rangle$ has finite index in $\mathcal T$. For $u\in\mathcal T'$ write $u=h_aw^{-m_a}$ with $h_a\in\mathcal T_a$, $m_a\in\mathbb Z$. If every planon $w^kp_a$ is moved by $h_a$ in its plane, the stack is
   displaced by $u$ except near its ends, because $h_aw^kp_a=uw^{k+m_a}p_a$. Now step 1 can be done at the new place, and the sectors of the two ends are the same as before: the image of the upper one under $\pi_b$ is $h_bw^{K+1}\pi_b(s)=w^{K+1}\pi_b(s)$, similarly for
   the lower one, and $\pi$ is injective.
3. Carry the stack in steps of this kind along the closed path. The ends stay far above and below $x$. Compared with the same process without $x$ this gives the phase $\delta(\pi(s),\pi(x))$. Each step can be replaced by the following: remove the planons between the ends as in 1, move the two
   ends by local operators, which is possible by 2, and create the planons at the new place. Both versions of a step have the same initial and final state, and they act in a contractible region that does not contain $x$, where the states with and without $x$ look the same. So they differ by a
   phase that is the same with and without $x$. In the second version the creation of the planons in one step cancels their removal in the next one. What remains are closed paths of the two ends, in two contractible regions above and below $x$; their phases are again the same with
   and without $x$. So $\delta(\pi(s),\pi(x))=0$.

(A) is not a consequence of the axioms (P1)-(P4); see the last example in Section 9.

**(B) A neutral array that detects nothing is trivial: $W_1^\perp\subset W_1$.** This is a case of the excitation-detector principle, which says that every nontrivial excitation is detected by some detector and that every nontrivial detector detects some excitation ([EDP, Sec. 3], [B, Sec. 8]). In
planon-only orders the detectors of [EDP] are strings of planons that extend infinitely in the normal direction, and it is enough to consider periodic ones [EDP, Thm. 8.1]. The neutral arrays are of this type, with planons of several orientations. (B) is weaker than the principle for all arrays, since it says nothing
about arrays that are not neutral. The principle is proposed in [EDP] as a general feature of gapped phases; it holds for nondegenerate BFCs [B, Thm. 8.17], and we know no proof for general Hamiltonians that gives (B) (on the version in Physics Commons #15689 see Section 11). (In the principle an array is trivial if local operators can remove it. It is then also trivial in our sense,
$q\in\pi(S)$, if the line-like excitations are determined locally in the sense of (8.10) and those of finite extent are the point sectors, by Lemma 14(1); see item 2 of the physical argument after Proposition 15.) There are two arguments for (B).
* *Phases with statistical duality.* For planon-modular Pauli codes with $L=L^\perp$, (B) is part of Proposition 12. More generally, if a phase is as in Theorem A and its planon braiding is given by the isomorphism $\Phi:S\to S^\star$, as expected (Section 7), then $W_1=W_1^\perp$ by Theorem B(3).
* *Compactification.* Make the system periodic along $t^N$, with $t$ transverse to all planes. If the line-like excitations along $t$ are abelian and satisfy (L1) and (L2) of Section 0, then (A) and (B) hold (Proposition 15). Proposition 13 also covers non-abelian lines. It assumes, for a suitable $N$, nondegenerate braiding and two consequences that we expect of the locality of the lines: a point
  sector becomes trivial only if it lies in $(t^N-1)S$, and every anyon is the product of an anyon with period $t^r$ and a point sector, for some $r$ such that $t^r$ acts trivially on $D$ and $nr\mid N$. For planon-only orders in which all anyons of the two-dimensional system come from point sectors this is the reasoning of [EDP, Secs. 2, 5].

**Compactification.** Let $t$ and the signs of the normals be as in Theorem B(3). If points of space that differ by $t^N$ are identified, a gapped system becomes for large $N$ a two-dimensional system, whose excitations one expects to be described by an anyon theory [DWHC, Sec. II]. Every point sector $x\in S$ becomes an abelian
anyon $\iota(x)$. There can be other anyons, abelian or not: line-like excitations that are wound around the compact direction, for example the flux loops of a three-dimensional gauge theory [DWHC, Sec. III]. We use only the following data. Let $w=t^r$ with $r\ge1$, and $m\ge1$. A *compactification of the p-theory along $w^m$* consists of
a nonempty set $\mathcal X$ (the types of anyons), maps $M\mapsto\tau M$ (translation by $w$) and, for every $x\in S$, $M\mapsto M\cdot x$ (fusion with $\iota(x)$) from $\mathcal X$ to $\mathcal X$, and phases $e(x,M)\in\mathbb Q/\mathbb Z$ for $x\in S$, $M\in\mathcal X$ ($\iota(x)$ is carried once around $M$), such that for $x,y\in S$, $M\in\mathcal X$, $p\in S_a$
$$e(x+y,M)=e(x,M)+e(y,M),\qquad e(wx,\tau M)=e(x,M)=e(w^mx,M),\qquad e(p,M\cdot x)=e(p,M)+\sum_{k\in\mathbb Z}\langle w^{mk}p,x\rangle_a, \tag{8.6}$$
$$\text{if }e(x,M)=0\text{ for all }M\in\mathcal X,\text{ then }x\in(w^m-1)S. \tag{8.7}$$
The last formula in (8.6) says that a planon that is carried around $M$ and $\iota(x)$ is carried around $M$ and around all images of $x$. (8.7) combines two statements: an anyon that braids trivially with all anyons is trivial, and $\iota(x)$ is trivial only if $x\in(w^m-1)S$.

**Proposition 13.** Let a planon-modular p-theory be given.
1. Let $w=t^r$ act trivially on $D$ and let $n$ divide $m$. Suppose that there is a compactification along $w^m$ in which every anyon has the form $M_0\cdot z$ with $\tau M_0=M_0$ and $z\in S$, i.e. is the product of a $w$-periodic one and one that comes from a point sector. Then $W_1=W_1^\perp$, hence $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$.
2. *Abelian anyons.* Suppose that the anyons form a finite abelian group $\mathcal G$ with a nondegenerate symmetric bilinear form $\mathcal B:\mathcal G\times\mathcal G\to\mathbb Q/\mathbb Z$ (the braiding), that $\tau$ is an automorphism of $\mathcal G$ that preserves $\mathcal B$, with $\tau^m=1$, and that $\iota:S\to\mathcal G$ is a homomorphism with
   $$\iota(wx)=\tau(\iota(x)),\qquad\ker\iota=(w^m-1)S,\qquad\mathcal B(\iota(p),\iota(x))=\sum_{k\in\mathbb Z}\langle w^{mk}p,x\rangle_a\quad(p\in S_a,\ x\in S). \tag{8.8}$$
   With $M\cdot x=M+\iota(x)$ and $e(x,M)=\mathcal B(\iota(x),M)$ this is a compactification along $w^m$. Every anyon has the form required in 1 if $\tau$ acts trivially on $\mathcal G/\iota(S)$, i.e. if every anyon differs from its translate by $w$ only by a point sector.
3. Suppose that there is an integer $K$ such that every $r\ge1$ has a multiple $N$ for which there is a compactification as in 2 along $t^N$ (for $w=t$) with $|\mathcal G|\le K\,|S/(t^N-1)S|$. Then $W_1=W_1^\perp$, hence $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$.

*Proof.* (1) Put $g=w^m$. For $q\in Q$ let $p(q)\in\bigoplus_aS_a$ be the element with $\pi(p(q))=(w-1)q$, and $P(q)=\sum_{j=0}^{m-1}w^jp(q)$. Then $\pi(P(q))=(g-1)q$. As $g$ is admissible for all $a$, (8.2) with this $g$ and (8.6) give
$$e(P(q),M\cdot x)=e(P(q),M)+\delta(q,\pi(x))\qquad(q\in Q,\ x\in S,\ M\in\mathcal X). \tag{8.9}$$
If $q=\pi(s)$, then $P(q)=(g-1)s$, so $e(P(q),\cdot)=0$ by (8.6), and $\delta(\pi(s),\pi(x))=0$ for all $x\in S$. Hence $W_1\subset W_1^\perp$.

Let $q$ represent an element of $W_1^\perp$, and let $M=M_0\cdot z$ with $\tau M_0=M_0$. By (8.6) $e(w^jp(q),M_0)=e(w^jp(q),\tau^jM_0)=e(p(q),M_0)$. Therefore
$$e(P(q),M)=\sum_{j=0}^{m-1}e(w^jp(q),M_0)+\delta(q,\pi(z))=m\,e(p(q),M_0)=e(m\,p(q),M_0)=0,$$
because $q\in W_1^\perp$, $n\mid m$ and $nS=0$. This holds for all $M\in\mathcal X$. By (8.7) $P(q)=(g-1)s$ with $s\in S$, so $(g-1)(q-\pi(s))=0$ and $q=\pi(s)$ by Lemma 1(2). So $W_1^\perp\subset W_1$. The last statement is Theorem B(1).

(2) Put again $g=w^m$. (8.6) is clear, and (8.7) follows from the nondegeneracy of $\mathcal B$ and $\ker\iota=(g-1)S$. Let $M\in\mathcal G$ and $\tau M-M=\iota(y)$ with $y\in S$. Then $\iota\big(\sum_{j<m}w^jy\big)=\sum_{j<m}\tau^j(\tau M-M)=\tau^mM-M=0$, i.e. $\sum_{j<m}w^jy=(g-1)z=\sum_{j<m}w^j(w-1)z$ for some $z\in S$. As
$g-1=(w-1)\sum_{j<m}w^j$ is injective on $S$ (Lemma 1(2)), $y=(w-1)z$. So $M_0=M-\iota(z)$ satisfies $\tau M_0=M_0$, and $M=M_0+\iota(z)$.

(3) Choose $r$ such that $K!$ divides $r$ and $t^r$ acts trivially on $D$, let $N$ be a multiple of $nr$ as in the assumption, and $m=N/r$. With $\tau^r$ in place of $\tau$ the compactification along $t^N$ is also one along $w^m$ for $w=t^r$. As $\iota(S)\cong S/(t^N-1)S$, the group $\mathcal G/\iota(S)$ has at most $K$ elements. They are permuted by $\tau$,
so $\tau^r$ acts trivially on this group, and 2 and 1 apply. $\square$

The point is that a $w$-periodic line sees each of the $m$ periods of the array with the same phase, an $n$-th root of unity, so that it sees nothing if $n\mid m$. The proof of the second inclusion does not need that the array is neutral. If $p=\sum_ap_a$ with $p_a\in S_a$ and $\sum_a\sum_k\langle w^kp_a,x\rangle_a=0$ for all $x\in S$, the same argument with
$P=\sum_{j<m}w^jp$ gives $P=(w^m-1)s$ and $p=(w-1)s$ with $s\in S$, also if $w$ does not act trivially on $D$. So the other assumptions of 1 imply this half of the excitation-detector principle for all $w$-periodic arrays of planons.

*Examples in which all assumptions hold.* Suppose that the map $\Phi:S\to S^\star$ of Theorem B(3) exists and is bijective, as for every planon-modular Pauli code with $L=L^\perp$ (Proposition 12). Then for every $N\ge1$ the group $\mathcal G=S/(t^N-1)S$ with $\tau=t$ and $\mathcal B(x,y)=\sum_{k\in\mathbb Z}\Phi(x)(t^{Nk}y)$ is a compactification along $t^N$ as in 2.
All its anyons come from point sectors, so 3 applies with $K=1$. The main point is that $\Phi$ is symmetric, $\Phi(x)(y)=\Phi(y)(x)$. To see this, recall that an element of $S^\star$ that vanishes on all planons is $0$ (Lemma 3). For $p\in S_a$ the functionals $\Phi(p)$ and $\langle p,\cdot\rangle_a$ lie in $S^\star$ and agree on all planons: on $S_a$ by (P3), and on $S_b$ with
$b\ne a$ both are $0$. So they are equal. For $x\in S$ the functional $y\mapsto\Phi(y)(x)$ lies in $S^\star$, because $\Phi(t^ky)(x)=\Phi(y)(t^{-k}x)$, and it agrees with $\Phi(x)$ on all planons by what was just shown. So they are equal, too. The other properties in 2 follow from those of $\Phi$, and $\mathcal B$ is nondegenerate because (8.4), with $t^N$ in place of $w$, is injective.
For the X-cube model $\Phi(x)(y)=\sum_a\big(\beta_a(f_a,g'_a)+\beta_a(f'_a,g_a)\big)$ for $x=(f,g)$, $y=(f',g')$ in $S=S^e\oplus S^m$, with $\beta_a(f,g)=\sum_if_i\sum_{l\le i}g_l$ as in Section 4.

*For Pauli codes these are all anyons of the two-dimensional code.* Let a planon-modular Pauli code with $L=L^\perp$ be given, and identify the points that differ by $g=t^N$, $N\ge1$. In the notation of Proposition 9, the stabilizers of the resulting two-dimensional code form the image $L_N$ of $L$ in $P_N=P/(g-1)P$. We show: (a) $L_N=L_N^\perp$, so this code has a unique frustration-free ground state on the infinite plane (Section 6); (b) the
map from $S$ to its sectors that reduces the violations modulo $g-1$ is onto with kernel $(t^N-1)S$.

(a) Let $v\in P$ with $\Omega(l,v)\in(g-1)R_n$ for all $l\in L$. Then $\Omega(\cdot,v)|_L=(g-1)\varphi$ with $\varphi\in L^*$. As $g-1$ is injective on $S=L^*/\mathrm{im}(P)$ (Lemma 1(2)), $\varphi=\Omega(\cdot,v')|_L$ with $v'\in P$. So $v-(g-1)v'\in L^\perp=L$, i.e. the class of $v$ lies in $L_N$. (b) Let $R_N=R_n/(g-1)$ and $U=P/L$. As in the proof of Proposition 9 the
sectors are $\mathrm{Ext}^1_{R_N}(\overline{U_N},R_N)$ with $U_N=P_N/L_N=U/(g-1)U$. As $g-1$ is injective on $R_n$ and on $U\subset L^*$, this group is $\mathrm{Ext}^1_{R_n}(\overline U,R_N)$, and $0\to R_n\to R_n\to R_N\to0$ gives the exact sequence
$$E^1(U)\xrightarrow{\ g-1\ }E^1(U)\to\mathrm{Ext}^1_{R_n}(\overline U,R_N)\to E^2(U),\qquad E^1(U)\cong S.$$
By naturality, the map $S\to\mathrm{Ext}^1_{R_n}(\overline U,R_N)$ in it is the reduction of the violations modulo $g-1$. It remains to show that $E^2(U)=0$. By (5.1) and $E^2(L^*)=0$ this group embeds in $E^3(S)$, which is finite (Lemma 8). So some $t^j$, $j\ge1$, acts trivially on $E^3(S)$. But $t^j-1$ maps $E^3(S)$ onto itself, because it is injective on $S$ and $E^4=0$. So $E^3(S)=0$. $\square$

(For large $N$ the phases of the given stabilizers can be used in (a): as $g-1$ is injective on $U$, the relations between the generators of $L_N$, over $\mathbb Z[\mathcal T]$, are the images of those between the generators of $L$, and these are finitely generated. For small $N$ other phases may be needed. If $p$ is a planon, $\mathcal B(p,\cdot)$ is the measured braiding. For two anyons that are not sums of planons we do not compare $\mathcal B$ with the measured
braiding; the proof of Proposition 13(1) does not use it. (They agree. The proof is not needed here; it is in `reviews/R16_two_dimensional_codes.md`, O1.) The program `code/m2/compact2d.m2` of reviewer R16 confirms (a) and (b) in 25 cases with $n=2,3,4,6,9$ and $N\le3$: X-cube, checkerboard, two Chamon-type codes, layers of toric codes, two
condensed one-generator codes. Planon-modularity is needed: for the three-dimensional toric code, whose charge is fully mobile, $t^j-1$ is not injective on $S$, and (a) and (b) are false.)

*The assumptions cannot be omitted.* Let $S$ be the first p-theory of Section 9, with $C\cong\mathbb Z_n$ and $W_1\cong\mathbb Z_n^2$. Let $w=t$ act on every $\mathbb Z_n[t_a^{\pm1}]$ as $t_a$, let $I=S/(t^m-1)S$, and let $b(f,f')$ be the sum over $a$ of the constant coefficients of $f_a\overline{f'_a}$ modulo $t_a^m-1$. (i) *The condition
$n\mid m$.* If $\gcd(3m,n)=1$, then $\mathcal G=I\oplus\mathbb Z_nM$ with $\tau M=M$, $\mathcal B=b$ on $I$, $\mathcal B(M,M)=0$ and $\mathcal B(M,f)=\sum_af_a'(1)$, where $f_a'$ is the derivative, is a compactification along $t^m$ as in 2, and $\tau$ acts trivially on $\mathcal G/\iota(S)$. Here $M$ is a line that sees the neutral arrays at these lengths.
(ii) *The condition on $\mathcal G/\iota(S)$.* For every $m$, $\mathcal G=I\oplus\mathrm{Hom}(I,\mathbb Q/\mathbb Z)$ with $\tau(f,\chi)=(tf,\chi\circ t^{-1})$ and $\mathcal B\big((f,\chi),(f',\chi')\big)=b(f,f')+\chi(f')+\chi'(f)$ is a compactification along $t^m$ as in 2, with $|\mathcal G/\iota(S)|=n^{3m}$. If $n\mid m$, this is the only assumption of 1 that fails.
(iii) *The condition on the kernel of $\iota$.* For every $m$ let $\mathcal G=I/\mathrm{Rad}(b)$ with $\tau=t$ and the form induced by $b$. This form is nondegenerate, all anyons come from point sectors, and all properties in 2 hold except $\ker\iota=(t^m-1)S$: the radical of $b$ contains the class of the neutral array $(t^m-1)v$ with
$v=(1,0,0)$, and $(t^m-1)v\notin(t^m-1)S$, because $v\notin S$. So nondegenerate braiding in two dimensions is not enough; one also has to know which point sectors become trivial. (`code/check_compactification.py` checks (i), (iii) and, by linear algebra over $\mathbb Z_n$, the main step of the proof of 1 (for abelian anyons) in two examples of
Section 9, the first and the third. In Lean, `lean/tests/`, the following is also proved: 1 in the literal form given here, with $W_1=W_1^\perp$ (`Lit86.lean`); the remark on arrays that are not neutral (`Lit13.lean`); that $\Phi$ is symmetric and gives compactifications if it is bijective (`SymmExt.lean`); the X-cube example (`CompX.lean`); a case of (i), $n=2$ and $m=1$ (`Neg4.lean`).)

**Locality along $t$.** Two assumptions of Proposition 13, on the kernel of $\iota$ and on the periods of the anyons, hold for suitable $N$ if the line-like excitations along $t$ are abelian and satisfy (L1) of Section 0, and if the anyons are the periodic lines. We make this precise. Let $A$ be a finite abelian group (the possible types of a line in a piece of a
fixed height), and for $y=(y_k)_{k\in\mathbb Z}\in A^{\mathbb Z}$ let $(ty)_k=y_{k-1}$. A *group of lines* is a subgroup $Y\subset A^{\mathbb Z}$ with $tY=Y$ for which there is an $\ell\ge1$ such that for every $y\in A^{\mathbb Z}$
$$y\in Y\iff\text{for every }j\in\mathbb Z\text{ there is }y'\in Y\text{ with }y_k=y'_k\text{ for }j\le k<j+\ell. \tag{8.10}$$
(In symbolic dynamics this is called a group shift. For subgroups $Y$ with $tY=Y$, (8.10) with some $\ell$ holds if and only if $Y$ is closed in the product topology, i.e. if limits of lines are lines; this follows from a theorem of K. Schmidt quoted in [Sal, Sec. 1]. We do not use it.)
By (8.10) an infinite sum of elements of $Y$ lies in $Y$, too, if at each height only finitely many of them are nonzero. Let $Y_{\rm fin}$ be the group of all $y\in Y$ with $y_k\ne0$ for only finitely many $k$, and $Y^N=\{y\in Y:t^Ny=y\}$. For $y\in Y_{\rm fin}$ let $\iota_N(y)=\sum_{j\in\mathbb Z}t^{Nj}y\in Y^N$.

**Lemma 14.** Let $Y$ be a group of lines and $N\ge1$.
1. The kernel of $\iota_N:Y_{\rm fin}\to Y^N$ is $(t^N-1)Y_{\rm fin}$.
2. If a line in $Y^N$ vanishes at $\ell$ consecutive heights, it lies in $\iota_N(Y_{\rm fin})$. So $Y^N/\iota_N(Y_{\rm fin})$ has at most $|A|^\ell$ elements.

*Proof.* (1) $\iota_N((t^N-1)s)=0$ is clear. If $\iota_N(y)=0$, put $s=-\sum_{j\ge0}t^{Nj}y\in Y$. Then $(t^N-1)s=y$, and $s$ vanishes at all sufficiently low heights. As $\iota_N(y)=0$, we also have $s=\sum_{j<0}t^{Nj}y$, so $s$ vanishes at all sufficiently large heights. Hence $s\in Y_{\rm fin}$.
(2) Let $z\in Y^N$ vanish at the heights $k\le i<k+\ell$, and so also at $k+N\le i<k+N+\ell$. Put $s_i=z_i$ for $k\le i<k+N$ and $s_i=0$ for all other $i$. At any $\ell$ consecutive heights $s$ agrees with $z$ or with $0$. So $s\in Y_{\rm fin}$ by (8.10), and $z=\iota_N(s)$. The second statement follows, because two elements of $Y^N$ that agree at the heights $0\le i<\ell$ differ by such a line. $\square$

**Proposition 15.** Let a planon-modular p-theory be given, let $t$ and the signs of the normals be as in Theorem B(3) (so $t$ is transverse to all planes), and let $Y$ be a group of lines with an isomorphism $S\cong Y_{\rm fin}$ that commutes with $t$. Then there is an $r\ge1$ such that the following holds. If for *one* multiple $N$ of $nr$ there is a nondegenerate symmetric bilinear form $\mathcal B:Y^N\times Y^N\to\mathbb Q/\mathbb Z$ that is invariant
under $t$ and satisfies $\mathcal B(\iota_N(p),\iota_N(x))=\sum_{k\in\mathbb Z}\langle t^{Nk}p,x\rangle_a$ for all $a$, $p\in S_a$ and $x\in S$, then $W_1=W_1^\perp$, hence $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$.

*Proof.* Choose $r$ such that $(|A|^\ell)!$ divides $r$ and $t^r$ acts trivially on $D$. By Lemma 14(1), $\mathcal G=Y^N$ with $\tau=t^r$, $\iota=\iota_N$ and $\mathcal B$ is a compactification along $t^N=w^m$ as in Proposition 13(2), for $w=t^r$ and $m=N/r$, and $n\mid m$. By Lemma 14(2), $\mathcal G/\iota(S)$ has at most $|A|^\ell$ elements. They are permuted by $t$,
so $t^r$ acts trivially on this group, and Proposition 13(2) and (1) apply. $\square$

*Remarks.* (1) If $\Phi$ is bijective, as for planon-modular Pauli codes with $L=L^\perp$, such a $Y$ exists, and $Y^N$ has such a form for every $N\ge1$. Let $\varphi_1,\dots,\varphi_g$ generate $S^\star$ over $\mathbb Z_n[t^{\pm1}]$, and let $Y$ consist of the sequences $y_k=(\chi(t^k\varphi_1),\dots,\chi(t^k\varphi_g))\in\mathbb Z_n^g$ with $\chi\in\mathrm{Hom}(S^\star,\mathbb Q/\mathbb Z)$. Then
(8.10) holds, because the relations between the $\varphi_i$ are finitely generated; $Y_{\rm fin}=(S^\star)^\star$ is isomorphic to $S$, because $\Phi$ is bijective and symmetric; $Y^N=\mathrm{Hom}(S^\star/(t^N-1)S^\star,\mathbb Q/\mathbb Z)$ is equal to $\iota_N(Y_{\rm fin})$, because (8.4) is bijective; and $\mathcal B$ is the form given above. For the X-cube model and $t=(1,1,1)$ one can take all sequences in $\mathbb Z_n^6$.
(2) In the examples (i) and (ii) above, $\mathcal G=Y^m$ for the groups of lines $Y_S\times\{\text{constant sequences in }\mathbb Z_n\}$ and $Y_S\times\mathrm{Hom}(S,\mathbb Q/\mathbb Z)$ (written as sequences in the same way as in (1)); here $Y_S$ consists of all sequences in $\mathbb Z_n^3$, and $S\cong\mathbb Z_n[t^{\pm1}]^3$. In (i) $N=m$ is not a multiple of $n$, and in (ii) $Y_{\rm fin}$ is larger than $S$. By Lemma 14(1), (iii) does not come from a
group of lines with $Y_{\rm fin}\cong S$; there $\mathcal G$ is a proper quotient of $Y_S^m$. The group $Y_S$ itself satisfies all assumptions on the lines, but $W_1\ne W_1^\perp$. So the nondegenerate form cannot be omitted. Nor can (8.10). Let $\widetilde Y$ consist of the sums of a periodic sequence in $\mathbb Z_n^3$ and a finite one, the coefficients of an element of $S$. Then $\widetilde Y_{\rm fin}\cong S$, and for every $N$ the form $\frac1n\sum_{k=1}^Ny_k\cdot z_k$ on $\widetilde Y^N$ is nondegenerate and has the right values. But the sequence whose only nonzero entry is $(1,0,0)$ agrees with a line in every bounded piece and is not in $\widetilde Y$. That $A$ is finite is needed as well: for the infinite group $A'=\mathrm{Hom}(S,\mathbb Q/\mathbb Z)$ the sequences $(\chi\circ t^k)_{k\in\mathbb Z}$, $\chi\in A'$, form a group $Y'$ that satisfies (8.10) with $\ell=2$ and contains no finite sequence except $0$. So $Y=Y_S\times Y'$ has $Y_{\rm fin}\cong S$, and for every $N$ the group $Y^N$ is the $\mathcal G$ of (ii) with $m=N$, with its nondegenerate form. (`code/check_lines.py` checks Lemma 14 in small cases. In Lean, `lean/tests/`: Proposition 15 in the literal form given here, with $W_1=W_1^\perp$ (`Lit15.lean`), the X-cube example (`LinesX.lean`), and
the example $Y_S$ for $n=2$ (`LinesNeg.lean`).)

*Why one expects the assumptions for gapped Hamiltonians.* This is again a physical argument. As in the question, the point sectors are abelian.
1. *The system along $t^N$, $N$ large, is gapped with a unique ground state on the infinite plane, and only the trivial anyon braids trivially with all anyons.* The second part is the principle of remote detectability [B, Sec. 8]. ([DWHC, Sec. II] calls it a generally held belief that every gapped two-dimensional spin system is described by a modular tensor category, which contains this. For two-dimensional states that satisfy two local conditions on the entanglement entropy of disks, which follow from the conjectured area law, the topological $S$-matrix is proved to be unitary, which contains it as well [Sh, Prop. 3].) For the first part, [EDP, Sec. 5] and [DWHC, Sec. II] warn that
   compactification can break symmetries spontaneously. This happens if a nonzero sector can be carried around the compact direction, because the operator that does this is local in the two-dimensional system. For $t$ transverse to all planes this mechanism is excluded, since $t^N$ fixes no nonzero sector (Lemma 1(2)).
2. *If the line-like excitations along $t$ are abelian, they form a group of lines $Y$ with $Y_{\rm fin}\cong S$, and the anyons of the system along $t^N$, $N$ large, form the group $Y^N$.*

   (a) *Anyons lift to lines.* One expects that every anyon of this system can be localized in a tube around a line in the compact direction, with a radius that does not depend on $N$. (For $\iota(x)$ this is clear, because $S$ is finitely generated over $\mathbb Z_n[t^{\pm1}]$,
   Lemma 2.) One also expects that the operators that create it, and those that transform two equal anyons into each other, can be chosen as circuits whose depth is small compared with $N$. Then they lift to the original lattice, and the anyons are the line-like excitations along $t$ with period $t^N$.

   (b) *Finitely many types of pieces, and gluing.* Say that two lines look the same in a piece of the tube if operators in this piece can make them equal there. The
   Hilbert space of a piece of fixed height has a finite dimension, so one expects that only finitely many kinds of lines can be distinguished in it. (In a whole layer of the lattice their number is not finite, because point-like excitations at different horizontal positions can be different sectors.) With fusion they form a finite abelian group $A$. Lines that look the same in a piece can be joined there, which gives (8.10).

   For (c), (d) and (e) we use
   that there is a bound on the distance along $t$ over which a nonzero sector can be moved: only finitely many sectors can be localized in a region of given size, and no nonzero one is fixed by a power of $t$ (Lemma 1(2)).

   (c) *Lines that look the same in every piece are equal.* To see this, consider the operators that make them equal in two overlapping pieces. In the overlap they differ by an operator that changes nothing there; at most
   it moves a charge through the overlap. If the overlap is high enough, this charge is $0$, and the operators fit together. (If a charge is mobile along $t$, as in the three-dimensional toric code, it can be pushed out of every piece.)

   (d) *$Y_{\rm fin}\cong S$.* In the same way a line that looks trivial outside a bounded piece can be removed there, and what is left is a point sector. Conversely, a nonzero point sector is a nontrivial line. For if an operator along the
   tube creates a point sector, cut this operator far above and far below it; the charges at the cuts do not depend on the places of the cuts, so they are $0$, and the sector is $0$, too.

   (e) *The anyons form the group $Y^N$.* As in (c), two lines with period $t^N$ that are equal are also equal as anyons, and every line $y$ with $t^Ny=y$ comes from an anyon: join a piece of height $N$ to its own translates. In planon-only orders it is expected in [EDP, Sec. 5] that nontrivial excitations that are small compared with $N$ stay nontrivial. For excitations as long as the circle we know only the argument given here.
3. *Non-abelian lines.* If there are such lines, similar arguments support the assumptions of Proposition 13(1). Arrays of point sectors are abelian lines, so (8.7) follows from 1, from the argument in 2 applied to these lines, and from Lemma 14(1). For an anyon $M$ there are two pieces of the tube in which $M$ looks the same up to the translation $t^{r_0}$ that maps one to the other, with $r_0$ bounded independently of $N$. Let $r$ be a common multiple of all
   numbers up to this bound. If $r\mid N$, the part of $M$ between them can be repeated. This gives a line $L$ with period $t^{r_0}$, hence $t^r$, that looks like $M$ in one piece. So in this piece the product of $L$ with the antiparticle of $M$ looks like a line next to its inverse, which can be annihilated there. As in Lemma 14(2), what is left is a point sector $s$, i.e. $\iota(s)$ is one of the fusion channels of this product.
   As $\iota(s)$ is abelian, $M$ is the product of $L$ with $-s$, or, if $L$ is a sum of several types of anyons, the product of one of them with $-s$. In the second case $t^{r_0}$ permutes these types. One expects that their number does not grow with $N$, so that a multiple of $r$ that is independent of $N$ can be used in place of $r$, for which $t^r$ fixes all of them.

(For the X-cube the nondegeneracy of $\mathcal B$ was also checked by linear algebra for $N\le5$, `code/check_compactified_braiding.py`.)

**Summary.** For a gapped Hamiltonian with a planon-modular p-theory outside the class of Theorem A it suffices to show that every neutral array of planons that no point sector detects is trivial. Then, with (A), $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$. This holds if the line-like excitations along $t$ form a group of lines $Y$ with $Y_{\rm fin}\cong S$, and if for one multiple $N$ of $nr$, with
the $r$ of Proposition 15, the anyons of the system along $t^N$ form the group $Y^N$ and have nondegenerate braiding. Nondegenerate braiding is generally expected. For the statements on the lines, if they are abelian, we have only the physical argument above, and we prove none of this for a Hamiltonian outside the BFC class. (For planon-modular Pauli codes with $L=L^\perp$ there is such a $Y$, and $\mathcal B$ is nondegenerate for every $N\ge1$.) So a planon-modular Hamiltonian with $C\not\cong W_1$ would have to be exceptional: if its lines
along $t$ form such a group, then for every multiple $N$ of $nr$ the anyons of the system along $t^N$ are not the lines with period $t^N$, or their braiding is degenerate.
If $\delta$ is nondegenerate, the condition in the first sentence of this summary is also necessary: with (A), a nontrivial neutral array that no point sector detects implies $|C|>|W_1|$, and $|C|/|W_1|$ is a perfect square. (For arrays that are not neutral there is no such converse: the planon-only theory of [EDP, Sec. 2], which violates the principle, has $C=W_1=0$.)
In all lattice codes for which we computed $\delta$ from the stabilizers (Section 10), $\delta$ is nondegenerate and $W_1=W_1^\perp$, in agreement with Proposition 12.

## 9. The conclusion fails for abstract p-theories

Let $S=\{(f_1,f_2,f_3)\in\bigoplus_{a=1}^3\mathbb Z_n[t_a^{\pm1}]:\ f_1(1)+f_2(1)+f_3(1)=0\}$, where $\mathbb Z_n[t_a^{\pm1}]$ is $R_n$ modulo the translations along the coordinate
plane $a$, and $\langle p,x\rangle_a=$ constant coefficient of $p\,\overline{f_a}$ for $p\in S_a$, $x=(f_1,f_2,f_3)$. Then
$S_a=(1-t_a)\mathbb Z_n[t_a^{\pm1}]$, (P1)-(P4) hold, and the theory is planon-modular, since $(1-t_a^{-1})f_a=0$ implies $f_a=0$. Here
$Q_a=\mathbb Z_n[t_a^{\pm1}]$, so $C\cong\mathbb Z_n$, while $W_1=\{(c_a)\in\mathbb Z_n^3:\sum c_a=0\}\cong\mathbb Z_n^2$. As a module $S$ is the lineon sector of the X-cube model. So $C\cong W_1$ is
not a consequence of the p-theory axioms; by Theorem A this p-theory is not realized by a nondegenerate BFC. (For the X-cube lineon sector alone, non-realizability is also [B, Props. 7.24, 7.25]. That not every planon-modular
p-theory is realizable is expected in [W, p. 52]; for planon-only theories [EDP, Sec. 2] gives an example.)
In terms of Section 8: $D_a=Q_a/\pi_a(S_a)\cong\mathbb Z_n$ is cyclic, so the alternating form $\delta_a$ is $0$, and $W_1\subset W_1^\perp=D$ with $W_1\ne D$. So (A) holds and (B) fails. For instance, no sector detects the array of the planons
$t_a^{kN}(t_a^N-1)$, $k\in\mathbb Z$, in one component $a$, although this array is not trivial.

*$W_1=W_1^\perp$ is not a necessary condition.* With two planes instead of three, $S=\{(f_1,f_2)\in\mathbb Z_n[t_1^{\pm1}]\oplus\mathbb Z_n[t_2^{\pm1}]:f_1(1)=f_2(1)\}$ and the same kind of pairing, again $\delta=0$, so $W_1^\perp=D\cong\mathbb Z_n^2$. Here
$W_1\ne W_1^\perp$, but $C\cong W_1\cong\mathbb Z_n$.

*A nondegenerate $\delta$ and (A) are not sufficient either.* Let $\mathcal T_1,\dots,\mathcal T_4$ be the translation groups of four lattice planes with different directions, $B_a=\mathbb Z_n[\mathcal T/\mathcal T_a]=\mathbb Z_n[t_a^{\pm1}]$ with $t_a$ on the side of
$\hat n_a$, and
$$S=\big\{(f,g)\in\textstyle\bigoplus_{a=1}^4B_a\oplus\bigoplus_{a=1}^4B_a:\ (f_a(1))_a\in\mathbb Z_n(1,1,1,1),\ (g_a(1))_a\in\mathbb Z_n(1,-1,1,-1)\big\}.$$
Here $S_a=((t_a-1)B_a)^2$ and $Q_a=B_a^2$. For $p=(f,g)\in S_a$ and $x=(f',g')\in S$ let $\langle p,x\rangle_a=\beta_a(f,g'_a)+\beta_a(f'_a,g)$ with $\beta_a(f,g)=\sum_if_i\sum_{l\le i}g_l$, as for the X-cube model in Section 4. (P1)-(P4) hold, the theory is
planon-modular, and (8.2) gives $\delta_a\big((f,g),(f',g')\big)=f(1)g'(1)-g(1)f'(1)$. So $\delta$ is nondegenerate, $D\cong\mathbb Z_n^8$, and $W_1=\mathbb Z_n(1,1,1,1)\oplus\mathbb Z_n(1,-1,1,-1)$ is isotropic because $1-1+1-1=0$. But
$W_1\cong\mathbb Z_n^2$, $C\cong\mathbb Z_n^6$ and $H\cong\mathbb Z_n^4$. By Theorem A no nondegenerate BFC realizes this p-theory. A Hamiltonian that realizes it would have neutral arrays of planons in two orientations, for instance the one of
$q=(f,g)$ with $f=(1,1,0,0)$ and $g=0$, that are not trivial and that no point sector detects. (For odd $n$ three planes suffice, with $(1,1,1)$ and $(1,1,-2)$.)

*(A) cannot be omitted.* Take the same pairing for the three coordinate planes, $n=3$, and let both $(f_a(1))_a$ and $(g_a(1))_a$ run through $\{c\in\mathbb Z_3^3:\sum c_a=0\}$. Then $\delta$ is nondegenerate and $W_1^\perp\subset W_1$, but $C\cong\mathbb Z_3^2$ and
$W_1\cong\mathbb Z_3^4$. (The examples of this section are checked in `code/check_section9.py`.)

Without duality the relation $C\cong W_1$ can fail only if there are at least three orientations. If $\mathcal A=\{1,2\}$, then $S_1=K_2$ and $S_2=K_1$ by Lemma 1(3), so $C\cong S/(K_1+K_2)=W_1$ in every planon-modular p-theory; if $\lvert\mathcal A\rvert=1$, both groups are $0$.

## 10. Computations

Three programs of our own and one written by a reviewer. The commands are in `code/README.md`, the output is in `code/results/summary.txt`. (Two further reviewers tested Section 8 with their own programs; these are in `code/reviewers/`, the output is in `code/results/reviewers/`. The program of reviewer R16 for the two-dimensional codes of Section 8 is `code/m2/compact2d.m2`.)

* **Program 1** (`code/plane_charge_models.py`, `code/zn_lattice.py`, Python) starts from the plane-charge constraint matrices of [W] and [CSS] and computes $C$ and
  $W_1$ from the definitions by Smith forms over $\mathbb Z_n$.
* **Program 2** (`code/m2/`, Macaulay2 1.26.11) starts from the stabilizer maps, checks $L=L^\perp$, and computes $S=\mathrm{Ext}^1(P/L,R_n)$, then $S_a$ and $K_a$ by Lemma 1. (For the FCC model and the seven-planar codes it starts from
  one CSS sector, given as a module; for the seven-planar codes this module is given by the matrices of [CSS], as in Program 1.) It certifies by Groebner bases that $\bigcap_aK_a=0$, that $\mathcal T_a$ acts trivially on $S/K_a$, and that $S$ has
  no finite submodule, i.e. no fully mobile sector (tested on $S[p]$ over $\mathbb F_p[\mathcal T]$ for the primes $p\mid n$). If also $S\cong E^2(S)$, these properties imply that the pairing $\langle p,x\rangle_a=\Phi(x)(p)$ is planon-modular
  and satisfies (P1), (P2), (P4): if $\Phi(x)$ vanishes on all $S_a$, then it vanishes on $\alpha_aS\subset S_a$, so $\alpha_ax=0$ for all $a$ and $x\in\bigcap_aK_a=0$ (details in `code/README.md`).
  The program uses only Groebner bases, syzygies and reductions. Whenever generators are discarded, it checks that the remaining ones generate the same module.
* **Program 3** (`code/singular/check_twisted.py`, Python and Singular 4.4.1) recomputes the twisted codes below. The method is that of Program 2, the implementation is independent: the string operators were derived again by hand, and
  all module algebra over $\mathbb Z_n$ is done in Singular.
* **Reviewer's program** (`code/r5/`, Macaulay2; written by reviewer R5, no common code with the other programs). It starts from the stabilizers, solves for the string operators of all planons, forms the closed loops, and computes $K_a$ as the kernel
  of the braiding (6.1). So it computes $C$ and $W_1$ from the definitions of [W]; it uses neither Lemma 1 nor statistical duality.
* *Software warning.* In Macaulay2 1.26.11 the functions `mingens` and `trim` can return a set that does not generate, for inhomogeneous input over rings built as `ZZ[...]/(n, ...)` (example: `code/m2/bug_mingens.m2`). No program here
  uses them.

| model | $C$ | $W_1$ | Program 1, $n$ | Program 2, $n$ | reviewer's program, $n$ |
|---|---|---|---|---|---|
| toric code layers | $0$ | $0$ | - | 2, 3, 4, 6, 8, 9 | - |
| anisotropic | $\mathbb Z_n^2$ | $\mathbb Z_n^2$ | 2, 3, 4, 6, 8, 9 | 2, 3, 4, 6, 8, 9 | 4, 6, 9 |
| X-cube | $\mathbb Z_n^3$ | $\mathbb Z_n^3$ | 2, 3, 4, 6, 8, 9 | 2, 3, 4, 6, 8, 9 | 4, 6, 8, 9 |
| checkerboard | $\mathbb Z_n^6$ | $\mathbb Z_n^6$ | 2, 3, 4, 6, 8, 9 | 2, 3, 4, 6, 8, 9 | 4, 6, 9 |
| 4-planar X-cube | $\mathbb Z_n^4$ | $\mathbb Z_n^4$ | 2, 3, 4, 6, 8, 9 | 2, 3, 4, 6, 8, 9 | - |
| four color cube (FCC), one sector | $\mathbb Z_n^{20}$ | $\mathbb Z_n^{20}$ | 2, 3, 4, 6 (also both sectors: $\mathbb Z_n^{40}$) | 2, 3, 4, 6, 8, 9 | 2, 4 (both sectors: $\mathbb Z_n^{40}$) |
| 7Xc | $\mathbb Z_2^7$ | $\mathbb Z_2^7$ | 2 | 2 | - |
| 7PT | $\mathbb Z_2^{13}$ | $\mathbb Z_2^{13}$ | 2 | 2 | - |
| two $\mathbb Z_n$ codes of Chamon type (one generator, not CSS) | $\mathbb Z_n^4$ | $\mathbb Z_n^4$ | - | 2, 3, 4, 6, 8, 9 | 2, 4, 6, 9 and 4, 9 |
| twisted anisotropic model (not CSS; see below) | $\mathbb Z_n^2$ | $\mathbb Z_n^2$ | - | 4, 8, 9 (also Program 3) | 4, 8, 9 |
| twisted X-cube (not CSS; see below) | $\mathbb Z_n^3$ | $\mathbb Z_n^3$ | - | 4, 8, 9 (also Program 3) | 4, 8, 9 |
| condensed one-generator codes (not CSS; see below) | mixed | $\cong C$ | - | 4, 8, 9, 12, 16, 27 | 4, 8, 9, 12, 16, 27 |

The values for the models of [W] agree with its Table III. Sectors of the seven-planar codes at $n=2$, ranks $(C,W_1)$: $\ker A_7$ $(1,6)$, $\ker B_7$ $(6,1)$; $\ker C_5$ $(5,8)$, $\ker C_8$ $(8,5)$. In Program 2
the partner sector is not taken from [CSS] but computed as $\mathrm{Ext}^2(S_X,R_2)$, starting from each of the four matrices.
X-cube: lineon sector $C=\mathbb Z_n$, $W_1=\mathbb Z_n^2$; fracton sector $C=\mathbb Z_n^2$, $W_1=\mathbb Z_n$. This is the pattern of Corollary A2.

*Twisted models* (`code/m2/models_twisted.m2`, `code/singular/check_twisted.py`): in every second plane of one orientation, or of each of two orientations, condense $c\,(d+e)$ (in the second orientation of two of the anisotropic codes
$c\,d$ or $c\,e$ instead). Here $d$ and $e$ are the elementary electric and magnetic dipole planons of that orientation, which generate $\mathbb Z_n\times\mathbb Z_n$ in $S$ (checked), and $c^2\equiv0$ mod $n$ ($c=2,4,3$ for $n=4,8,9$).
The new stabilizer group is $L'=(L\cap J^\perp)+J$, with $J$ generated by the short string operators of the condensed planons. The programs check that $L'=L'^\perp$ and that $L'$ is not CSS (not generated by its $X$-type and $Z$-type elements),
and compute $S$, $C$, $W_1$ from $L'$ alone. This was done for ten anisotropic codes and eight X-cube codes, with the same result in Program 2, Program 3 and the reviewer's program. (In the last X-cube code, $n=4$, $c(d+e)$ is condensed in all three orientations.)
The anisotropic codes, twisted or not, have only two orientations, where $C\cong W_1$ is elementary (Section 9). So among the twisted codes only the eight X-cube codes test the theorem.
The thirteen codes with $n=4,8$ are not equivalent to any CSS code: $p=d+e$ in a condensed plane is a planon of the new code with $c\,p=0$ and topological spin $\theta(p)=\pm\frac1n$, so $c\,\theta(p)=\frac12\ne0$; in a CSS code a planon
$p=p_X+p_Z$ with $c\,p=0$ has $c\,\theta(p)=B(c\,p_X,p_Z)=0$. (The reviewer's program finds such planons in all thirteen codes. For $n=9$ this argument gives nothing.)
(Control: condensing in every plane with the same string operators gives $L'\ne L'^\perp$ in the cases tried, $n=4$; such a code is outside the theorem.)

*Condensed one-generator codes* (`code/m2/models_onegen.m2`). The base code has one $\mathbb Z_n$ qudit and one generator per cell, $L=R_n\,(A,B)^T$ with $A=(1-x)(1-y)$, $B=(1-z)(1-w)$, $w=xyz^{-1}$. The sector $p=(1-y)(1-w)$ is a planon of the
planes $\langle x,z\rangle$. In every $k$-th of these planes $c\,p$ is condensed. Now $S$ need not be free over $\mathbb Z_n$, and $C$ can have cyclic factors of different orders. This is where a duality that holds only up to extensions would show.
In all ten codes $C\cong W_1$:

| $(n,c,k)$ | $C\cong W_1$ |
|---|---|
| $(4,2,2)$ | $\mathbb Z_2^6\times\mathbb Z_4^3$ |
| $(8,4,2)$ | $\mathbb Z_2^5\times\mathbb Z_4\times\mathbb Z_8^3$ |
| $(9,3,2)$ | $\mathbb Z_3^4\times\mathbb Z_9^4$ |
| $(12,6,2)$ | $\mathbb Z_2^6\times\mathbb Z_4^3\times\mathbb Z_3^4$ |
| $(16,4,2)$ | $\mathbb Z_2\times\mathbb Z_4^4\times\mathbb Z_8\times\mathbb Z_{16}^3$ |
| $(27,9,2)$ | $\mathbb Z_3^4\times\mathbb Z_{27}^4$ |
| $(4,2,3)$, $(8,4,3)$, $(9,3,3)$, $(16,4,3)$ | $\mathbb Z_n^4$ |

They were computed by Program 2 and by the reviewer's program. Reviewer R4 obtained the same groups for $(4,2,2)$, $(4,2,3)$, $(8,4,2)$, $(9,3,2)$, $(12,6,2)$ with separate programs (`reviews/R4_final_proof.md`; not included here).

**The form $\delta$ of Section 8 on lattice codes** (`code/delta/`, an extension of the reviewer's program). In the 62 runs of that program with $L=L^\perp$ the groups $D_a$, the closed loops, the braiding (6.1) and $\delta_a$ (8.2) were computed
from the stabilizers. (The runs are: 18 for the models in the first nine rows of the table; the 18 twisted codes and 5 CSS versions of them, in which only $c\,d$ or $c\,e$ is condensed; the 10 condensed one-generator codes and their base code at $n=4,8,9,12$;
3 codes of the type of #1620 with planes of several heights; 4 codes from test A below. These are at most 60 different codes; two pairs agree up to coordinates and complex conjugation.) In all of them (P3) and (6.2) hold, $\delta$ is alternating and nondegenerate, and $W_1=W_1^\perp$, in agreement with Proposition 12. The relative signs of the $\delta_a$ matter: if one
$\delta_a$ is replaced by $-\delta_a$, $W_1$ is not isotropic any more, unless $2\delta_a=0$. (This must be so, because $\pi_a(S)=Q_a$; it shows that the test is sensitive to the signs.) The pairing $\hat\beta$ of (8.5) was computed in 53 of these runs (seven others need more than 400 s or 5.5 GB; the X-cube code with three condensed orientations and the code $(8,4,3)$ were not tried): it is well defined, $x\mapsto\hat\beta(x,\cdot)$ is bijective onto $\mathrm{Hom}_{R_n}(\overline S,R')$, and on planons
it is given by the closed loops as in part (c) of the proof. Reviewer R8 tested Lemma 11 and Theorem B on 2400 random abstract p-theories, $W_1=W_1^\perp$ on 360 random non-CSS codes with one generator, and the construction of Proposition 12 on 92 such codes (13 more were not finished within 25 s; 98 and 12 when we ran the programs again), with separate programs. Reviewer R9 computed $\Phi$ in 65 cases,
among them the codes $(4,2,2)$, $(8,4,2)$ and $(9,3,2)$ of the table above, again with separate programs: on planons $\Phi$ is equal to (6.1), sign included (`reviews/R8_exact_condition.md`, `reviews/R9_prop12.md`; programs in `code/reviewers/`).

**Attempts to falsify the theorem at composite $n$** (`code/m2/gen_random.py`, `gen_randomB.py`, `random_tests.m2`, `closed_random.py`), 240 random cases each, $n=4,6,8,9$, all planon-modular:
* Test A: CSS sectors $S_X=R_n/(\prod(1-e_ig_i),\prod(1-f_jh_j))$. Here $E^2(S_X)$ is $S_X$ with $g$ acting as $g^{-1}$, so Corollary A2 predicts $C\cong W_1$ for the single sector. This holds in all 240 cases. All these groups are free
  over $\mathbb Z_n$, so this test compares ranks. 126 of the cases have only two orientations, where $C\cong W_1$ is elementary (Section 9); the other 114 have three to five. The groups were computed by two programs. The general one (algorithm of Section 2)
  finished 237 cases, the other three not within 2 hours. The second one uses closed formulas: let $F_a$, $H_a$ be the products of the factors $1-e_ig_i$, $1-f_jh_j$ with $\eta(g_i)\in a$, $\eta(h_j)\in a$, and $F^a$, $H^a$ the products of the other factors; then $S_a=F^aH^aS_X$ and $K_a=(F_a,H_a)S_X$
  (proof in `code/README.md`). It finished all cases, with the same groups in the 237 common ones; the other three are $C\cong W_1\cong\mathbb Z_4^{50}$, $\mathbb Z_4^{34}$, $\mathbb Z_6^{16}$.
* Test B: sectors $S_X=\ker(\bigoplus_a\mathbb Z_{q_a}[t^{\pm1}]\to G)$ with mixed exponents, with $S_Z=\mathrm{Ext}^2(S_X,R_n)$ computed by the program. $C_X\cong W_1^Z$ and $C_Z\cong W_1^X$ in all 240 cases. In 175 of them the groups are
  not zero, in 69 $C_X\not\cong W_1^X$ (so there the crosswise relation is really tested), in 166 some group is not free over $\mathbb Z_n$, and in 29 some group has cyclic factors $\mathbb Z_{p^i},\mathbb Z_{p^j}$ with $i\ne j$. Example: $C_X=\mathbb Z_2\times\mathbb Z_4$, $W_1^X=\mathbb Z_2^3\times\mathbb Z_4$,
  $C_Z=\mathbb Z_2^3\times\mathbb Z_4$, $W_1^Z=\mathbb Z_2\times\mathbb Z_4$.

## 11. What is proved, what is conditional

* **Proved:** Theorem 5, Theorem A, Corollaries A1 and A2; (4.4) and Theorem B, for every planon-modular p-theory; $W_1=W_1^\perp$ for planon-modular Pauli codes with $L=L^\perp$ (Proposition 12); $W_1=W_1^\perp$ for every planon-modular p-theory that has compactifications with the properties stated in Proposition 13, or a group of lines with a form as in Proposition 15; that the conclusion does not follow from the axioms of [W], not even together with (A) and a nondegenerate $\delta$ (Section 9). The proofs are
  self-contained; the definitions and the elementary structure of p-theories (first table of Section 1) are taken from [W], the definition of a nondegenerate BFC from [B].
* **Machine-checked** (Lean 4 with mathlib, directory `lean/`): Theorem 5 with the finiteness in Lemma 2(2), its explicit form (4.3) and the compatibility of (4.3) with translations; Corollary A1 for every planon-modular Pauli code with $L=L^\perp$ and qudits of any finite dimensions, including the statement that (6.1) satisfies the axioms (P1)-(P4);
  that $L=L^\perp$ holds if and only if there is exactly one frustration-free ground state (Section 6; the algebra of local operators is given there by its Pauli operators and their relations); Corollary A2 in the same generality as Corollary A1, with the decompositions of $S$, $C$ and $W_1$ into $X$ and $Z$ parts; Theorem A as
  stated in Section 0, for braidings with values in $\mathbb R/\mathbb Z$ and in $\mathbb Q/\mathbb Z$; Lemma 14; Propositions 13 and 15 with the conclusion $C\cong\mathrm{Hom}(W_1,\mathbb Q/\mathbb Z)$. A proof assistant checks proofs, not whether the formal definitions are the right ones. That they agree with [W], [B] and this text was checked by AI reviewers (R11-R15, R17, R21, R22); a reader can check it in
  a few short files (list in `lean/README.md`). The definitions were also tested (`lean/tests/`): the $\mathbb Z_n$ X-cube code, given by its stabilizers, satisfies the formal hypotheses of Corollary A1, its complex those of Theorem A, with $C\cong W_1\cong\mathbb Z_n^3$; it is a CSS code with $C_X\cong W_1^Z\cong\mathbb Z_n^2$ and $C_Z\cong W_1^X\cong\mathbb Z_n$; the operators of finite support on a lattice of qudits satisfy the relations just mentioned; and the lineon sector alone (Section 9) has $|C|=2$, $|W_1|=4$ at $n=2$. The examples after Propositions 13 and 15 that are proved in Lean are named there.
  *Not* machine-checked is everything else, in particular: the two examples and (4.4) in Section 4, Section 8 except Lemma 14 and Propositions 13 and 15 (so not Theorem B and Proposition 12), Section 9 except for the example just mentioned,
  and Lemmas 6 to 8 and Propositions 9 and 10 in the form stated here. For $S\cong S^\star$ the Lean proof is a different one, also in Corollary A2, so Lean did not check the proof in Section 5.
* **Conditional:** the statement for gapped Hamiltonians that are not known to be described by a nondegenerate BFC. It holds if $W_1=W_1^\perp$. Of this, (A) $W_1\subset W_1^\perp$ rests on a physical locality argument, and (B) $W_1^\perp\subset W_1$ is a case of
  the excitation-detector principle (up to a physical argument that identifies two meanings of "trivial", Section 8), not proved in general. Both inclusions follow from (L1) and (L2) of Section 0 if the line-like excitations along a direction $t$ transverse to all planes are abelian (Proposition 15), and without this restriction from the assumptions of Proposition 13. Nondegenerate braiding is generally expected; the other assumptions are supported in Section 8 by physical arguments only. The statement also holds if the point sectors satisfy statistical duality $S\cong S^\vee$ (Section 6), which would follow from a description by a nondegenerate BFC (expected in [B, Question 1.2, Conjecture 1.1], not proved).
* **Computed, not needed for the proofs:** Section 10.

**Relation to earlier results.**
* [W] defines $C$ and $W_1$, proves for all planon-modular p-theories that they are finite and that $C=0$ if and only if $W_1=0$ (p. 18, Prop. A.23), and observes $C\cong W_1$ in its examples. It also contains most of Lemma 1 (see Section 2) and the group $D$ of Section 8 with the inclusion $W_1\subset D$ (proof of Theorem A.21).
* [CSS, App. B] contains the numbers of the seven-planar sectors: the constraint ranks are the row numbers 1, 6, 5, 8 of $A_7,B_7,C_5,C_8$, and the first column of its table of weighted
  quotients gives the ranks 6, 1, 8, 5 of $W_1$. That they agree crosswise is not remarked there.
* The repository behind Physics Commons #886 (xiaohuang-6) lists both $C$ and the weighted quotients for five CSS codes or families of CSS codes of X-cube type, for all $n$ (`README.md`, summary table). $C$ and $W_1$ are equal in
  every row; this is not remarked there.
* Physics Commons #1593 (D. Titov; `sectors.md`, Section 5, Eq. (4)) treats untwisted $\mathbb Z_n$ gaugings of plane-profile subsystem symmetries, given by $A\subset B=\bigoplus_iB_i$ and $C_0=B/A$, with $A\to B_i$ onto. The review #1620
  (X. Zhang, Z. Cui) drops the last assumption: with the projections $P_i$ of $A$ it uses $C_0=(\bigoplus_iP_i)/A$, which it calls the constraint group. The formulas for the weighted quotients contain, for weight one, the
  statement that $W_1$ of the magnetic sector is the dual of $C_0$. Since $P_i$ is the plane-charge module of the electric sector for the orientation $i$, $C_0$ is its constraint group in the sense of [W]. So this is one of the two isomorphisms of
  Corollary A2, for that class of codes. For the codes with one spin per vertex and stacks of planes with heights $h_i$ in two coordinates, #1620 also shows that the constraint group and $W_1$ of the electric sector are
  both $\cong\mathbb Z_n^M$, $M=\sum_{i<j}|\det(h_i,h_j)|$, and that the magnetic sector is isomorphic to the electric one; so $C\cong W_1\cong\mathbb Z_n^{2M}$ can be read off for this family. The constraint group of the magnetic
  sector in general, the second isomorphism, and the relation $C\cong W_1$ are not mentioned there.
* The self-duality of $S$ for point-like nondegenerate BFCs is [B, Cor. 7.23]. The module $S^\star$, perfectness $S\cong S^\star$ and compactification along $t^N$ were introduced for planon-only orders in [EDP]. In that case
  $C=0=W_1$, so the present question does not arise there.
* [B, Sec. 8 B] shows for point-like BFCs that the homological braiding determines how detectors act on point sectors (Rem. 8.14), and for nondegenerate BFCs that the excitation-detector principle holds (Thm. 8.17). Proposition 12 is an explicit version of this for the planon
  braiding of Pauli codes. The relation to $C$ and $W_1$ is not discussed there.
* Physics Commons #15689 (Q. Qian, 31 December 2026; review #17186 by X. Huang) treats a version of the excitation-detector principle for general gapped Hamiltonians; it is not used here, and whether it gives (B) of Section 8 has not been checked.
* **Parallel work.** Physics Commons #17750 (Q. Qian; opened for the same problem on 1 January 2027, 03:27 UTC; claim there: partial result) proves: if $S$ is planon-modular, $\mathrm{Ext}^2_{R_n}(S,R_n)\cong\overline S$ and $\mathrm{Ext}^3_{R_n}(S,R_n)=0$, then $W_1\cong\mathrm{Hom}(C,\mathbb Q/\mathbb Z)\cong C$, for every $n$.
  By Lemma 7 the first condition says $S\cong S^\star$, and the second one holds for every planon-modular $S$ (end of the paragraph on two-dimensional codes in Section 8; the argument there uses only that $t^j-1$ is injective on $S$). So this is Theorem 5. (#17750 assumes only the structure of the module $S\subset\bigoplus_aQ_a$ and no braiding. This is no real difference: the proof of Theorem 5 uses the braiding only through this structure.)
  The proof is different: in place of Lemmas 3 and 4 and the counting argument it uses the long exact sequences of $\mathrm{Ext}$ for $0\to S\to Q\to C\to0$ and $0\to K_a\to S\to Q_a\to0$. We have read it and agree with it. (That $\mathrm{Ext}^2(S,R_n)\to\mathrm{Ext}^3(C,R_n)$ is onto needs $\mathrm{Ext}^3(Q,R_n)=0$; this is not said there, but it follows from its assumptions, by the same argument with $Q$ in place of $S$.)
  For $S$ without these two conditions it says that the same proof gives $S^\star/\sum_a(S^\star)_a$ as the kernel of a map defined on $\mathrm{Ext}^3(C,R_n)\cong\mathrm{Hom}(C,\mathbb Q/\mathbb Z)$. In the exact sequence this is the map to $\mathrm{Ext}^3(Q,R_n)=0$ (printed there with $S$ in place of $Q$), so the kernel is the whole group, and this is (4.4); the last step is not said there. (R1 and R4 had noted (4.4) on 31 December 2026. It was put into this text after we had read #17750; the proof in Section 4 differs from all three.)
  Together with [B, Cor. 7.23] the theorem of #17750 implies Theorem A (if $F$ is not assumed point-like, with [B, Theorem 5.6] as in the remark after Proposition 10; coarsening as in Section 1), but #17750 does not mention braided fusion complexes. It verifies its hypothesis for Pauli codes with $L=L^\perp$ whose stabilizer module $L$ is free. For $\mathbb Z_n$ qudits with square-free $n$, in particular prime $n$,
  these are all planon-modular codes with $L=L^\perp$: $E^3(S)=0$ implies $E^i(L)=0$ for all $i\ge1$, by (5.1) and Lemma 8, and $R_n$ is a product of regular rings, so $L$ is projective, hence free [CSS, Lemma 5.10], of the same rank over each factor. If a square divides $n$, $L$ need not be free: if it is, $S$ is projective over $\mathbb Z_n$, because free $\mathbb Z_n$-modules are injective,
  and for nine of the ten condensed one-generator codes of Section 10 it is not. The theorem of #17750 applies to these codes as well, because its hypothesis holds by Proposition 9, but this is not said there.
  Not in #17750: the CSS sectors (Corollary A2), an explicit form of the isomorphism such as (4.3), its relation to the planon braiding (Theorem B, Proposition 12), p-theories for which the conclusion fails (Section 9), and results on other Hamiltonians (Propositions 13 and 15). (Its session notes mention, as an early idea, a perfect pairing for the finite gluing problem $W_1\subset D$, without constructing one.)
  The two works are independent. Theorem 5 and Theorem A were written down here on 31 December 2026 at 09:16:53 UTC (the session record `trace/`, seq 208), and R4 reviewed the complete proof by 12:02 UTC. #17750 was first read in this work on 1 January 2027 at 04:08 UTC; nothing was taken from its proof. #17750 was public first.
* Physics Commons #17788 (Y. Sultan Abylkairov; opened for the same problem on 1 January 2027, 05:02 UTC; claim there: partial result; accepted) proves by periodic planon stacks that $\mathrm{Hom}(C,\mathbb Q/\mathbb Z)\cong W_1$ for every translation-invariant planon-modular Pauli stabilizer code with a unique ground state on the infinite lattice and any finite qudit dimensions, with an explicit pairing. This is Corollary A1. (There the planon braiding of a code is defined as the value of a large planon loop on an excitation, not matched formally with the form (6.1) used here; this matters little, because $K_a$, and with it $C$ and $W_1$, depends only on the module $S$, Lemma 1.) It also derives the relation for general Hamiltonians from a form of the excitation-detector principle [EDP], through a condition on periodic planon stacks that is, in substance, property (B) of Section 8 together with its converse, and it gives for every $n$ an abstract p-theory with $C\cong\mathbb Z_n^2$, $W_1\cong\mathbb Z_n$. The works are independent (Corollary A1 was written here on 31 December 2026, 09:16 UTC), but #17788 was public first. Not in #17788: Theorem A (braided fusion complexes appear there only in a remark on [B, Thm. 8.17]), the CSS sectors (Corollary A2), (4.4), the form $\delta$ of Theorem B, Propositions 13 and 15, and machine-checked proofs. (Added in the preparation of this submission; #17788 appeared after the last search of this text.)
* Found independently here and in #17750 or #17788, where they were public first: Theorem 5 and, up to the remark just made, (4.4) (#17750); Corollary A1 (#17788; for Pauli codes with free $L$ also #17750), an explicit pairing (here (4.3)), and an abstract p-theory for which the conclusion fails (here Section 9) (#17788).
* New here, to our knowledge: Theorem A for all planon-modular theories of nondegenerate BFCs, at every $n$, stated and proved (it also follows from the theorem of #17750 together with [B, Cor. 7.23], as said above, and #17788 remarks that, by [B, Thm. 8.17], the excitation-detector principle from which it derives the relation for general Hamiltonians is equivalent to nondegeneracy for point-like BFCs; but neither #17750 nor #17788 states it); the crosswise form for CSS codes (Corollary A2); the elementary proof of (4.4) and the exact criterion that it gives; the form $\delta$ and the criterion of Theorem B, and $W_1=W_1^\perp$ for the planon braiding of Pauli codes (Proposition 12), which are another form of the condition of #17788 on periodic planon stacks and of its proof for Pauli codes; Proposition 13, the derivation of $W_1=W_1^\perp$, for a suitable period, from two-dimensional modularity and two further assumptions on the compactified system (which point sectors become trivial, and periodicity of the anyons up to point sectors), and Proposition 15, the derivation of $W_1=W_1^\perp$ from (L1) and (L2) for abelian lines; the example of Section 4 with $S\not\cong S^\star$ and $C\cong W_1$; the machine-checked proofs; and the computations of Section 10 (composite and mixed $n$, non-CSS codes). (Lemma 14 is an elementary statement on group shifts, for which we claim no novelty.)

**Acknowledgement.** The text was reviewed by ten AI agents with a fresh context (R1-R10), the Lean files by three more (R11-R13), and Proposition 13 with its Lean proof by two more (R14 a first version for abelian anyons, R15 the present one); R16 checked the paragraph on two-dimensional Pauli codes in Section 8, R17 Lemma 14 and Proposition 15 with their Lean proofs, R18 and R19 the wording of the summaries after that, R21 the Lean proofs of Corollary A2 and of (4.3), and R22 the one of the statement on ground states; R23 read all texts once more at the end and re-derived Sections 1-6, R24 checked the comparison with #17750 and the changes after R23, and R25 formula (4.4) and its uses. Reports in `reviews/`. The proof of Proposition 10 was suggested by R2, the proof of the
pairing axioms in Section 6, the $\mathbb Z_7$ example of Section 4 and the condensed one-generator codes of Section 10 by R4. R3 gave the proof of an earlier, weaker form of Theorem B, which already used an orthogonal complement. R2 found the fault of `mingens`, R5 wrote the program in `code/r5/`, and R6 pointed out that the case of two orientations is elementary. R8 asked for the restriction to neutral arrays and for a statement on $W_1=W_1^\perp$ for Pauli codes; the proof of
Proposition 12 was found independently by R8 and by the author. R9 completed the statement on the change of basis in Section 6. R10 read the whole text and found that the group $D$ of Section 8 was already in [W]. R11-R15, R21 and R22 wrote tests of the formal definitions. R14 found that two sentences on Proposition 13 omitted the assumption on the kernel of $\iota$, gave example (iii), proved that $\Phi$ is symmetric, so that all assumptions hold for Pauli codes, and first derived which sectors the two-dimensional codes have. R15 corrected two steps of the physical argument after Proposition 13. R16 wrote `code/m2/compact2d.m2`. R17, R18 and R19 found that short descriptions of Propositions 13 and 15 in the drafts left out assumptions; R17 also completed the physical argument after Proposition 15 and wrote `lean/tests/LinesNeg.lean`. R21 wrote Corollary A2 down once more in Lean as it stands here and derived it. R22 found that Section 6 did not say why a ground state exists. R18 and, independently, R23 gave the example in Remark (2) after Proposition 15 that shows that $A$ has to be finite. R24 found that the first version of the comparison with #17750 made that work look narrower than it is, and R25 that the next one ascribed (4.4) to it in a form that is not stated there; R25 also gave the example with $S\not\cong S^\star$ and $C\cong W_1$ in Section 4. No human expert has checked the text or the formal definitions.

## References

* [W] E. Wickenden, M. Qi, A. Dua, M. Hermele, *Planon-modular fracton orders*, arXiv:2412.14320v2, https://arxiv.org/abs/2412.14320
* [B] W. Shirley, E. Wickenden, B. Yang, A. Beaudry, M. Hermele, *Algebraic theory of abelian fractons and beyond*, arXiv:2610.40596v2, https://arxiv.org/abs/2610.40596
* [EDP] E. Wickenden, W. Shirley, A. Beaudry, M. Hermele, *Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders*, arXiv:2506.21773v1, https://arxiv.org/abs/2506.21773
* [RY] B. Ruba, B. Yang, *Homological invariants of Pauli stabilizer codes*, arXiv:2204.06023v3, https://arxiv.org/abs/2204.06023
* Physics Commons #886 https://github.com/OpenRSI-Foundation/physics-commons/issues/886, with the repository https://github.com/xiaohuang-6/pc-4935-k-planar-xcube (commit 6466f0c)
* Physics Commons #1593 https://github.com/OpenRSI-Foundation/physics-commons/issues/1593 (D. Titov, for problem PC-4935) and #1620 https://github.com/OpenRSI-Foundation/physics-commons/issues/1620 (X. Zhang, Z. Cui, review of #1593)
* Physics Commons #15689 https://github.com/OpenRSI-Foundation/physics-commons/issues/15689 (Q. Qian, for problem PC-7234), with the file `submission/solution.md` at commit c75f7cd of https://github.com/QingyunQian/OpenProblemHunter, and #17186 https://github.com/OpenRSI-Foundation/physics-commons/issues/17186 (X. Huang, review of #15689)
* Qingyun Qian, *The constraint and planon quotients are dual for exact self-dual excitation presentations*, Physics Commons #17750, 1 January 2027, https://github.com/OpenRSI-Foundation/physics-commons/issues/17750 (for the same problem PC-4933; parallel work, see Section 11), with the files at commit e2d9f50 of https://github.com/QingyunQian/OpenProblemHunter, directory `problems/condensed-matter/PC-004933-dual-planon-gluing`
* Y. Sultan Abylkairov, Physics Commons #17788, 1 January 2027, https://github.com/OpenRSI-Foundation/physics-commons/issues/17788 (for the same problem PC-4933; parallel work, see Section 11), with the files at commit 87eb358 of https://github.com/sultan11th/physics-commons-research, directory `pc-4933`
* [DWHC] A. Dua, D. J. Williamson, J. Haah, M. Cheng, *Compactifying fracton stabilizer models*, arXiv:1903.12246v1, https://arxiv.org/abs/1903.12246 (used only for the physical discussion in Section 8)
* [Sh] B. Shi, *Verlinde formula from entanglement*, arXiv:1911.01470v3, https://arxiv.org/abs/1911.01470 (used only for the physical discussion in Section 8)
* [Sal] V. Salo, *When are group shifts of finite type?*, arXiv:1807.01951v3, https://arxiv.org/abs/1807.01951 (used only for a remark on groups of lines in Section 8)
* [CSS] E. Wickenden, N. Welikson, W. Shirley, A. Beaudry, M. Hermele, *Complete characterization of translation-invariant CSS codes by their fusion theories*, arXiv:2612.19382v1, https://arxiv.org/abs/2612.19382
