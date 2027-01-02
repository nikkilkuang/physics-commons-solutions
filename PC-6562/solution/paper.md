# Fixed-predicate recursive Fourier sampling outside $\mathrm P^{\mathrm{MA}}$ relative to a valid leaf oracle

*A partial result on Physics Commons problem PC-6562.*

**Abstract.** For two explicit polynomial-time predicates $g$, strict majority and the masked inner product
$g(u,v,t,e)=t\oplus u\cdot v$, we construct for each $g$ a Boolean oracle $O$ that stores a valid recursive Fourier
sampling (RFS) tree of depth $\lfloor\log_2 m\rfloor$ at every length $m$, such that the unary root language $L_g^O$ is
not decided by any deterministic polynomial-time machine that reads the leaves and makes polynomially many adaptive
queries to a language in $\mathrm{MA}^O$. In particular $L_g^O\notin\mathrm P^{\mathrm{NP}^O}\cup\mathrm{MA}^O$. The
proof combines a lower bound, from the edge-isoperimetric inequality of the cube, on the native probability of any
nonempty set of tables that has a Merlin–Arthur verifier; a multiplicative bound on the likelihood ratio of
polynomial-size leaf transcripts under the two root laws; and adaptive forcing. Since
$\mathrm P^{O,A}\subseteq\Sigma_2^{p,O}\cap\Pi_2^{p,O}$ for $A\in\mathrm{MA}^O$, the question of the problem (is $L_g^O$
outside PH for some $g$ and some valid oracle?) remains open, as do the intermediate levels AM and $\Sigma_2$. A
corollary extends the exclusion to public-coin AM languages whose yes-instances have short lists of replies under a
fixed decoder.

## 1. Introduction

**The problem.** Fix a predicate $g$ computable in polynomial time on strings of every length. On input $1^m$ consider an
RFS tree of depth $h=\lfloor\log_2 m\rfloor$: every node $v$ hides a secret $s_v\in\{0,1\}^m$, and the child of an
internal node $v$ indexed by $x\in\{0,1\}^m$ has output $g(s_{vx})=s_v\cdot x \bmod 2$, so the child outputs of $v$ form
the Hadamard encoding of $s_v$. An oracle stores only the leaf outputs. The language $L_g^O$ accepts $1^m$ when
$g(s_{\rm root})=1$. The problem asks whether some $g$ and some oracle with valid tables put $L_g^O$ outside the
polynomial hierarchy relative to that oracle [McK §1.1; A03; Man §1.2].

**Result.** Write $\mathrm{MA}^O$ for the languages with a private-coin Merlin–Arthur verifier relative to $O$ that has
completeness $2/3$ and soundness $1/3$ on *every* input (§2.3), and $\mathrm P^{O,A}$ for the languages decided
by a deterministic polynomial-time machine that reads the oracle $O$ directly and makes adaptive queries to $A$.

> **Theorem 1.** Let $g$ be either strict majority, $g(s)=1$ if and only if $\mathrm{wt}(s)>|s|/2$, or the masked inner
> product $g(u,v,t,e)=t\oplus u\cdot v$ of §2.2. There is a valid leaf oracle $O$, depending on $g$, such that
> $$L_g^O\notin\mathrm P^{O,A}\qquad\text{for every }A\in\mathrm{MA}^O .$$

The oracle stores a valid table at every length (the all-zero table wherever the construction does not choose one),
and nonaddresses read $0$. The proof (§§3–8) diagonalizes at odd lengths only.

**Where this sits.**

- *Lower side.* $\mathrm{NP}^O\subseteq\mathrm{MA}^O$, so $\mathrm P^{\mathrm{NP}^O}$ and $\mathrm{MA}^O$ are contained in
  $\bigcup_{A\in\mathrm{MA}^O}\mathrm P^{O,A}$; hence $L_g^O\notin\mathrm P^{\mathrm{NP}^O}\cup\mathrm{MA}^O$.
- *Upper side.* For $A\in\mathrm{MA}^O$, $\mathrm P^{O,A}\subseteq\Sigma_2^{p,O}\cap\Pi_2^{p,O}\subseteq\Delta_3^{p,O}$
  (Remark 1). Theorem 1 therefore lies inside the second level of the hierarchy. It says nothing about $\mathrm{AM}^O$,
  about $\Sigma_2^{p,O}$, or about PH; all three remain open for fixed-predicate RFS.
- *Previous results.* Aaronson [A03, p. 1] reports that Bernstein and Vazirani showed that RFS, as an oracle problem,
  lies outside NP and even MA, "the latter result is unpublished, though not difficult". McKague [McK, §1, p. 2] cites
  the NP result and Aaronson's claim of the MA extension, and states in §1.4 that RFS $\notin$ MA for depth
  $\log_2 n$. Mantri [Man, §1.2 and Table 1] lists MA [Aar03, McK10] as the class from which the fixed-predicate
  formulation is excluded relative to an oracle, and says that exclusion from PH in this formulation is open. Aaronson
  [A09, p. 2] notes that it was "open even to show" that RFS is not in AM. We did not consult the original work of
  Bernstein and Vazirani; this credit is as reported in these sources. Theorem 1 moves the reported exclusion from MA
  to $\mathrm P^{\mathrm{MA}}$. The exclusion of $\mathrm P^{\mathrm{NP}^O}$ alone is a routine consequence of the
  certificate size of the promise (Remark 3).
- *Scope.* The two predicates get separate oracles. Every step of the proof holds at all *sufficiently large* odd
  lengths; the thresholds are not computed, and nothing is claimed about any particular finite length. The scripts in
  the materials check small instances only; they illustrate the lemmas and are not part of the proof (§12).

Corollary A (§9) extends the exclusion, on the same oracle, to public-coin AM languages whose yes-instances of length
$n$ admit lists of $2^{o((\log n)^2)}$ candidate replies, produced by one fixed decoder, that together serve half of the
public tapes.

**Idea of the proof.** On a fixed root fiber, independent fair choices at the internal nodes generate the valid tables
(§3). A verifier that accepts a table with a good witness must read, with probability at least $1/3$, every seed bit
whose flip leaves the set; the edge-isoperimetric inequality of the cube then bounds the native probability of any
nonempty verifiable set from below (Lemma 2). Polynomial-size leaf transcripts have nearly equal probabilities under the
two root laws (Lemma 3). An amplified witness that is good on the guaranteed mass on one fiber would therefore also
accept on the other fiber with comparable probability, so a nonempty verifiable set meets both root fibers (Lemma 4).
At an oracle stage, the positive answers on one deterministic adaptive run form such a set (Lemma 5 and §8), so some
table consistent with the run has the root value opposite to the machine's output.

## 2. Setup

### 2.1. Trees, tables and the language

Fix $m\ge1$, let $V=\mathbb F_2^m$ and $h=\lfloor\log_2 m\rfloor$. A node is a path in $V^{\le h}$ (a sequence of at
most $h$ labels). Its value is $b_v=g(s_v)$ for a secret $s_v\in V$, and if $v$ is internal then $b_{vx}=s_v\cdot x$ for
every $x\in V$. Only the values $b_v$ at depth $h$, the *leaves*, are stored; we call the stored array a *table*, and
it is *valid* (or *legal*) if it arises from some choice of secrets satisfying these rules. A tree of height zero is its
leaf bit with a secret realizing that bit; this covers $m=1$. From a valid table one recovers each internal secret by
reading its children's values at the standard basis vectors, so the internal secrets and the root value are determined
by the table.

*Encoding.* A leaf of the length-$m$ table has the address $1^m0\,x_1x_2\cdots x_h$, the prefix $1^m0$ followed by the
$h$ labels of its path, each written with exactly $m$ bits. Every string that is not such an address (a *nonaddress*)
reads $0$. The block of length $m$ is the set of its $2^{mh}$ addresses.

*Language.* $L_g^O=\{1^m: m\ge1,\ g(s_{\rm root})=1\text{ in the table stored at length }m\}$; the empty string and
every nonunary string are rejected.

*Default.* The all-zero table (all secrets zero) is valid for both predicates below, since $g(0)=0$ and $0\cdot x=0$.

A *partial assignment* $P$ fixes the values of some leaves; $|P|$ is the number of fixed leaves, and $P$ is
*consistent* if some valid table extends it. For a deterministic procedure that probes leaves adaptively, a *transcript*
is the set of probed leaves with their answers along one run; the runs with different transcripts are disjoint events,
and "the run has transcript $P$" is the event that the table extends $P$.

### 2.2. The two predicates

*Strict majority.* $g(s)=1$ if and only if $\mathrm{wt}(s)>m/2$, where $m=|s|$. We use it at odd $m=2c-1$, so
$c=(m+1)/2$.

*Masked inner product.* Write $r=\lfloor(m-1)/2\rfloor$ and parse $s=(u,v,t,e)$ with $u,v\in\mathbb F_2^r$, one bit $t$,
and $e$ the remaining zero or one bit. Then
$$g(u,v,t,e)=t+u\cdot v \pmod 2 ,$$
and $g$ of the empty string is $0$. At odd $m$, $e$ is empty and $c:=r+1=(m+1)/2$.

### 2.3. Oracle classes

**Definition (MA relative to $O$).** $A\in\mathrm{MA}^O$ if there are a polynomial $\ell$ and a probabilistic
polynomial-time oracle machine $V$ such that, on input $y$, a witness $w\in\{0,1\}^{\ell(|y|)}$ is fixed before $V$
draws its private random tape $\rho$, and: if $y\in A$, some $w$ has $\Pr_\rho[V^O(y,w,\rho)=1]\ge2/3$; if $y\notin A$,
every $w$ has $\Pr_\rho[V^O(y,w,\rho)=1]\le1/3$. These conditions are imposed on the final oracle $O$, for every input.
We call $V$ an *MA representation* of $A$ relative to $O$.

$\mathrm P^{O,A}$ is the class of languages decided by a deterministic polynomial-time machine $M$ that may query $O$
directly (read leaves) and make adaptive queries of either answer to $A$. Finitely many languages in $\mathrm{MA}^O$ can
be combined into one by tagging the inputs, so Theorem 1 also covers a fixed finite number of MA languages.

**Remark 1 (containments; standard, not used in the proofs).** Everything below relativizes. Item 1 follows the solving
agent's working document; items 2 and 3 are standard arguments added in this write-up, not taken from it.

1. *$\mathrm{MA}^O\subseteq\Sigma_2^{p,O}$.* Repeat the verification an odd polynomial number of times with the *same*
   witness and take the majority, making the error $e$ satisfy $e<1/(v+1)$ for $v$ the total random-tape length (the
   tail bound (9) below suffices). For a good witness on a yes input, $v+1$ uniform shifts of the set of passing tapes
   cover every $v$-bit tape with positive probability, by a union bound; for any witness on a no input, $v+1$ shifts
   cover a fraction at most $(v+1)e<1$. Guessing the witness and the shifts and then checking every tape gives an
   existential–universal description.
2. *$\mathrm{MA}^O\subseteq\Pi_2^{p,O}$.* Russell and Sundaram [RS, abstract] show $\mathrm{MA}\subseteq\mathrm S_2^p
   \subseteq\Sigma_2^p\cap\Pi_2^p$. For a self-contained argument that relativizes, amplify further so that also
   $2^\ell e\le1/4$, with $\ell$ the witness length (the condition $e<1/(v+1)$ persists for the new $v$, since $e$
   decreases exponentially and $v$ grows linearly in the number of repetitions). Then $y\in A$ if and only if for all
   shifts $\sigma_1,\dots,\sigma_{v+1}$ there are a witness $w$ and a tape $\rho$ such that $w$ passes on every tape
   $\rho\oplus\sigma_i$: on a yes input, for any shifts, a good witness fails on some $\rho\oplus\sigma_i$ for at most a
   fraction $(v+1)e<1$ of the tapes $\rho$; on a no input the union of all passing sets
   has density at most $1/4$, so some choice of $v+1$ shifts moves every tape outside it at least once, since
   $2^v4^{-(v+1)}<1$.
3. *Closure.* If $A\in\Sigma_2^{p,O}\cap\Pi_2^{p,O}$ then $\mathrm P^{O,A}\subseteq\Sigma_2^{p,O}$: guess the whole
   string of answers, simulate the machine with these answers, and check each affirmative answer with the
   $\Sigma_2$ description of $A$ and each negative answer with the $\Sigma_2$ description of the complement of $A$,
   merging the existential blocks and the universal blocks. As $\mathrm P^{O,A}$ is closed under complement, also
   $\mathrm P^{O,A}\subseteq\Pi_2^{p,O}$.

Hence $\bigcup_{A\in\mathrm{MA}^O}\mathrm P^{O,A}\subseteq\Sigma_2^{p,O}\cap\Pi_2^{p,O}$.

### 2.4. The native laws

For a root bit $b$ and height $j$, the *native law* $\mu_{j,b}$ is defined recursively. At height zero the leaf carries
the bit $b$. At positive height draw the root secret uniformly from the fiber $g^{-1}(b)$, pass $s\cdot x$ as the
prescribed bit of child $x$, and generate the child subtrees independently conditional on these bits. For the masked
predicate, drawing $u,v,e$ independently uniformly and putting $t=b+u\cdot v$ samples the secret uniformly on its fiber
of size $2^{m-1}$. For strict majority at odd $m$ each fiber also has size $2^{m-1}$. A subtree whose root sits at height
$j$ is a *block of height $j$*; conditional on its prescribed bit $b$ it has law $\mu_{j,b}$. We write $\mu_{j,b}(P)$ for
the probability that the table extends the partial assignment $P$.

## 3. The seed cube and locality

**Lemma 1 (seed cube).** Fix odd $m$ and a root bit $b$.

(a) $\mu_{h,b}$ is the image of the uniform law on a cube $\{0,1\}^N$ of independent fair *seed* bits, $m-1$ per internal
node. At a node with prescribed bit $\beta$: for the masked predicate the seed is $(u,v)$ and $t=\beta+u\cdot v$; for
strict majority, append $0$ to the $m-1$ seed bits $a$ to form $a0$; of $a0$ and its bitwise complement exactly one has
majority $\beta$ (their weights add to the odd number $m$); take that one. Every secret of majority $\beta$ is selected
exactly once. Recursively, these choices produce every valid table of root bit $b$, so $\mu_{h,b}$ charges each of them.

(b) (Locality.) The value of a leaf depends only on the seed coordinates of its $h$ ancestors. Say that a probe of a
leaf *reads* a seed coordinate if the coordinate belongs to one of the leaf's ancestors. Flipping a seed coordinate of an
internal node $v$ changes only leaves in the subtree of $v$.

(c) Consequently, a procedure that makes at most $q$ leaf probes on a fixed root fiber reads at most $Q=(m-1)hq$ seed
coordinates on any run. If a run on the table of seed $y$ reads no coordinate of the node owning coordinate $i$, it
makes the same probes, gets the same answers and has the same outcome on the table of seed $y\oplus e_i$.

*Proof.* (a) and (b) are the construction: a node's secret is computed from its own seed and its prescribed bit, and
the prescribed bit of a child is $s_v\cdot x$ for its parent $v$; so a leaf value $s_v\cdot x$ is a function of the seeds
on the path from the root to its parent. For (c), each probe reads the $(m-1)h$ coordinates of the probed leaf's
ancestors. If no probe of the run reads coordinate $i$, then by (b) the two tables agree at the first probed leaf, so
the second probe is the same leaf, and so on by induction along the run. $\square$

## 4. Verifiable sets have large native mass

Fix an odd length $m$. A *verifiable property* $S$ is a set of valid length-$m$ tables together with a private-coin
verifier using $\ell$ witness bits and at most $q$ leaf probes on every witness and tape, such that at each table in $S$
some witness passes with probability at least $2/3$, and at every other valid table every witness passes with
probability at most $1/3$. (The verifier may also query other parts of the oracle; at a fixed stage these are constants
and contribute no probes.)

**Lemma 2 (native mass).** For a verifiable property $S$ with probe bound $q$ and either root bit $b$,
$$\mu_{h,b}(S)>0\quad\Longrightarrow\quad\mu_{h,b}(S)\ge2^{-3Q},\qquad Q=(m-1)hq. \tag{1}$$
This holds for all $q$ and $\ell$, not only polynomial ones.

*Proof.* Lift the property to the seed cube of Lemma 1: $S'=\{y\in\{0,1\}^N: X(y)\in S\}$, where $X(y)$ is the table of
seed $y$, so that $\mu_{h,b}(S)=|S'|2^{-N}$. At any $y\in S'$ fix one witness $w_y$ that passes on $X(y)$ with probability
at least $2/3$. If flipping seed bit $i$ gives a table $X(y\oplus e_i)\notin S$, then running the same witness with the
same random tape on this neighbour changes the acceptance probability by at least $2/3-1/3=1/3$. Whenever the run at $y$
does not read $i$, its transcript on the neighbour is identical (Lemma 1(c)). Thus the probability that the run at $y$
reads $i$ is at least $1/3$. Summing over all such neighbours, and using that the expected number of coordinates read is
at most $Q$, the number of outgoing cube edges at $y$ (edges $\{y,y\oplus e_i\}$ with $y\oplus e_i\notin S'$) is at most
$3Q$.

*Edge inequality.* For a nonempty subset $S'$ of the $N$-cube, the mean number of outgoing edges per member is at least
$N-\log_2|S'|$. This is the classical weak edge-isoperimetric inequality $|\partial F|\ge|F|\log_2(2^N/|F|)$
[EKL, Corollary 1.2]; here is a direct proof. It suffices to show that the number of ordered pairs of adjacent members
(directed internal edges) is at most $|S'|\log_2|S'|$, with $0\log0=0$. Split on the last bit into parts of sizes $a,b$.
By induction the directed internal edges number at most $a\log_2a+b\log_2b+2\min(a,b)$: the edges inside each part, and
at most $\min(a,b)$ edges between the parts, each counted in both directions. This is at most $(a+b)\log_2(a+b)$ because
the binary entropy satisfies $H_2(x)\ge2\min(x,1-x)$, by concavity on each half of the interval. Subtracting from
$N|S'|$ proves the inequality, including singleton and full cubes.

Comparing with the bound $3Q$ on every member's out-degree gives $N-\log_2|S'|\le3Q$, that is, $|S'|\ge2^{N-3Q}$, which
is (1) for the induced native probability. The verifier used to bound the edge degree has its original constant gap; no
amplification is needed here. $\square$

## 5. Likelihood ratios of leaf transcripts

### 5.1. Strict majority

At odd $m=2c-1$ use the law of §2.4 (each internal secret uniform on the majority fiber prescribed by its parent). For a
consistent partial assignment $P$ in a block of height $j$, let
$$u_j(P)=\frac{\mu_{j,0}(P)-\mu_{j,1}(P)}{\mu_{j,0}(P)+\mu_{j,1}(P)} .$$

**Lemma 3(a) (strict majority).** For every height $j$ and every consistent $P$,
$$|u_j(P)|\le|P|\,(8b_m)^j,\qquad b_m=2^{-(m-1)}\binom{m-1}{c-1}\le c^{-1/2}. \tag{2}$$

The empty assignment has $u=0$; at height zero a specified bit has $|u|=1$. Every consistent assignment has positive
probability under at least one of the two laws, because the secret draws have full support within each fiber.

*The bound on $b_m$.* $b_m$ is the probability that $m-1=2c-2$ fair bits are tied, and
$$b_m=4^{-(c-1)}\binom{2c-2}{c-1}=\prod_{i=1}^{c-1}\Bigl(1-\frac1{2i}\Bigr)\le c^{-1/2}, \tag{3}$$
using $1-z\le e^{-z}$ and $\sum_{i=1}^{c-1}1/i\ge\ln c$.

*Slice estimate.* Let $S$ be a uniform $m$-bit string and $\sigma(S)=(-1)^{g(S)}$ its majority sign. Condition on a nonempty
affine slice $A$ of rank $k$ (the solution set of $k$ independent affine equations). Starting with $S$, keep all free
coordinates of a solution and adjust its $k$ pivot bits so that the result lies in $A$. The result is uniform on $A$ and
differs from $S$ in weight by at most $k$. The majority can change only when the weight of $S$ is within $k$ of the
central threshold $m/2$, that is, on at most $2k$ integer weights. For odd $m$ the largest probability of any one weight
is $\binom mc/2^m\le b_m$ (since $\binom{2c-1}{c}\le2\binom{2c-2}{c-1}$). The original sign has mean zero. So
$$\bigl|\mathbb E[\sigma(S)\mid S\in A]\bigr|\le4k\,b_m. \tag{4}$$

*Proof of (2).* For a consistent observation $P$ at a parent of height $j$, let $P_x$ be its portion in child $x$ and
$f_x(i)=\mu_{j-1,i}(P_x)$ the likelihood of that portion conditional on child output $i$. Write
$p_x=1-\min_if_x(i)/\max_if_x(i)$ and choose a maximizing bit $a_x$. Omit empty children, which have $p_x=0$.
Independently include each remaining label $x$ in a random set $J$ with probability $p_x$. For fixed $s$,
$f_x(s\cdot x)=\max_if_x(i)\,[(1-p_x)+p_x1\{s\cdot x=a_x\}]$, so the product $\prod_xf_x(s\cdot x)$ equals
$\prod_x\max_if_x(i)$ times the probability that every selected equation $s\cdot x=a_x$ ($x\in J$) holds. Let $w(J)$ be
the probability of this affine system under uniform $s$ (zero for an inconsistent system); it is nonincreasing when a
label is added. Since $\mu_{j,b}(P)=\mathbb E[\prod_xf_x(S\cdot x)\mid\text{majority}(S)=b]$ for uniform $S$, the parent
bias is the average of the majority sign on these slices, under the law of $J$ reweighted by $w(J)$:
$$u_j(P)=\frac{\mathbb E_J\bigl[w(J)\,\mathbb E[\sigma(S)\mid S\cdot x=a_x\ \forall x\in J]\bigr]}{\mathbb E_Jw(J)} .$$
The denominator is positive by consistency. For each $x$,
$$\mathbb E[1_{x\in J}\,w(J)]\le p_x\,\mathbb E\,w(J), \tag{5}$$
because, conditional on all other selections, the weight with $x$ included is at most the weight with $x$ omitted.
Hence the reweighted mean rank of the system is at most its reweighted mean size, which is at most $\sum_xp_x$, and (4)
gives $|u_j(P)|\le4b_m\sum_xp_x$. Each $p_x=2|u_{j-1}(P_x)|/(1+|u_{j-1}(P_x)|)\le2|u_{j-1}(P_x)|$, so
$|u_j(P)|\le8b_m\sum_x|u_{j-1}(P_x)|$. Induction on $j$, with $\sum_x|P_x|=|P|$, proves (2), including children that
are feasible in only one fiber. $\square$

### 5.2. Masked inner product

**Local probabilities.** Let $S$ be a uniform $m$-bit secret. For every linear form $\ell$ (in particular
$\ell(S)=x\cdot S$), the character correlation $\mathbb E(-1)^{g(S)+\ell(S)}$ has absolute value at most $2^{-r}$. If the
coefficient of $t$ in $\ell$ is zero, the expectation over $t$ vanishes, as it also does for any active coefficient on the
unused coordinate $e$. In the remaining case it is the average of $(-1)^{u\cdot v+a\cdot u+d\cdot v}$; averaging over $v$
retains only $u=d$, giving $2^{-r}(-1)^{a\cdot d}$. The indicator of a nonempty affine slice $A$ of codimension $k$
expands as the product of $k$ factors $(1\pm(-1)^{\ell_i(S)})/2$, whose character coefficients have total absolute sum
one. Hence
$$\Pr[S\in A\mid g(S)=b]=2^{-k}+(-1)^b\,\mathbb E\bigl[1_A(S)(-1)^{g(S)}\bigr],\qquad
\bigl|\mathbb E[1_A(S)(-1)^{g(S)}]\bigr|\le2^{-r}. \tag{6}$$

**Lemma 3(b) (masked inner product).** Let $t_0=\lfloor r/2\rfloor\ge1$, $\epsilon=2^{t_0-r}<1$ and $\lambda=\ln\frac{1+\epsilon}{1-\epsilon}$. For
every $j\ge1$ and every consistent specification $P$ of $1\le q\le t_0^j$ leaves in a block of height $j$, both
probabilities $\mu_{j,0}(P),\mu_{j,1}(P)$ are positive and
$$\Bigl|\ln\frac{\mu_{j,1}(P)}{\mu_{j,0}(P)}\Bigr|\le jq\lambda. \tag{7}$$
The empty specification has probability one under both laws.

*Proof.* At a nonempty block of height $i$ under consideration let $q_x$ count its specified leaves in child $x$, and
assume $\sum_xq_x\le t_0^i$. Call the children with $q_x\ge t_0^{i-1}$ *heavy*; there are at most $t_0$ of them. Write
$f_x(b')$ for the likelihood of the child's specification given its output $b'$. The likelihood at $b$ is the conditional
expectation of $\prod_xf_x(S\cdot x)$ given $g(S)=b$.

In the product over the nonempty light children, bound each likelihood between its minimum and its maximum over the two
outputs; both values are positive by induction. At height one all specified children are heavy, which gives the base
case without any claim about a specified height-zero leaf. The remaining product of heavy likelihoods is a nonnegative
function of at most $t_0$ linear forms $S\cdot x$. For every attainable vector of those forms, its affine cell has rank
$k\le t_0$, and (6) gives its conditional mass between $2^{-k}(1-\epsilon)$ and $2^{-k}(1+\epsilon)$ in either fiber,
because $2^{-r}\le2^{-k}\epsilon$. Consistency ensures that the heavy product is positive on at least one such cell.
Consequently its two conditional expectations are positive, and their ratio in either order is at most $e^\lambda$.
Thus each visited nonempty block costs at most $\lambda$ in absolute log ratio, plus the costs of its nonempty light
children. Recurse only on those children. Every visited block is an internal node on one of the $q$ paths from the
block's root to the specified leaves, and these paths contain at most $jq$ internal nodes. This proves (7), including
positivity. $\square$

### 5.3. The comparison used below

Put $a=1/2$ for strict majority and $a=1$ for the masked predicate.

**Lemma 3(c),(d) (comparison).** (c) For every fixed $0<\zeta<a$ and all sufficiently large odd $m$, every consistent transcript $P$ with
$|P|\le2^{(a-\zeta)h^2}$ in the full tree has positive probability under both root laws, and
$$\tfrac12\le\mu_{h,1}(P)/\mu_{h,0}(P)\le2 . \tag{8}$$
In particular (8) holds for $|P|\le q'(m)$ for any fixed polynomial $q'$, at all sufficiently large odd $m$.

(d) Let $\Pi$ be a randomized procedure (of any running time) that makes at most $T$ leaf probes on every random tape,
where every consistent transcript of at most $T$ leaves satisfies (8). Then every outcome $E$ of $\Pi$ has
$\Pr_{\mu_{h,1}}[E]\le2\Pr_{\mu_{h,0}}[E]$ and $\Pr_{\mu_{h,0}}[E]\le2\Pr_{\mu_{h,1}}[E]$, the probabilities taken over the
table and the tape. This applies even to outcomes of arbitrarily small positive probability.

*Proof.* (c) For majority, (2) and (3) give $|u_h(P)|\le|P|\,(8/\sqrt c)^h$ with $c=(m+1)/2$, and
$(8b_m)^h\le2^{-(\log_2m)^2/2+O(\log m)}$; since $h\le\log_2m$, $|P|(8b_m)^h\le2^{-\zeta h^2+O(h)}$, which is below $1/3$
at large $m$, and $|u|\le1/3$ gives the ratio bounds. For a polynomial $q'$ the bound reads $q'(8/\sqrt{(m+1)/2})^h=o(1)$.
For the masked predicate, $\log_2(t_0^h)=(\log_2m)^2+O(\log m)\ge h^2-O(h)$, so $2^{(1-\zeta)h^2}\le t_0^h$ at large
$m$, and (7) applies with $j=h$; the bound $h\,|P|\,\lambda$ is $o(1)$ because $\lambda\le2\epsilon/(1-\epsilon)$ and
$r$ grows linearly in $m$. (d) For a fixed tape, $\Pi$ is a deterministic decision tree, and $E$ is a disjoint union of
transcripts of at most $T$ leaves; inconsistent transcripts have probability zero under both laws. Summing (8) over
these transcripts and averaging over the tapes gives the claim. $\square$

## 6. A nonempty verifiable property meets both root fibers

We use the standard tail bound for repetition with majority vote. If one run accepts with probability $p\le1/3$, then
$k$ independent runs have a false strict majority with probability at most
$$\sum_{j\ge k/2}\binom kjp^j(1-p)^{k-j}\le2^k\bigl[p(1-p)\bigr]^{k/2}\le\bigl(2\sqrt2/3\bigr)^k, \tag{9}$$
since $p^j(1-p)^{k-j}\le[p(1-p)]^{k/2}$ for $j\ge k/2$ and $p\le1/3$. The same bound applies to rejection when $p\ge2/3$.
As $(2\sqrt2/3)^{16}<1/2$, $k=16t+1$ repetitions give error below $2^{-t}$.

**Lemma 4.** Let $q(m)$ and $\ell(m)$ be polynomials. For all sufficiently large odd $m$ the following holds for every
verifiable property $S$ (§4) with at most $\ell(m)$ witness bits and $q(m)$ probes: if $S$ is nonempty, it contains tables
of both root bits.

*Proof.* Suppose $S$ meets fiber $b$, so $\mu_{h,b}(S)>0$ by Lemma 1(a). By (1) and the union bound over the $2^\ell$
witnesses, a common witness $w$ is good (passes with probability at least $2/3$) on native mass at least $2^{-3Q-\ell}$ in
that fiber, $Q=(m-1)hq$. Suppose the other fiber contains no member of $S$. Amplify the verification of this particular
$w$ by $k=16(3Q+\ell+4)+1$ independent repetitions and majority, to error at most $e=2^{-3Q-\ell-4}$ on tables where the
original probability is at least $2/3$ or at most $1/3$ (9). This costs $kq=O(q(1+Q+\ell))$ leaf probes, still
polynomial in $m$. On the first fiber the amplified acceptance probability, averaged over tables and tapes, is at least
$(1-e)2^{-3Q-\ell}$. On the other fiber every table is valid and outside $S$, so $w$ passes there with probability at most
$1/3$, and the amplified acceptance is at most $e$. By Lemma 3(c),(d) with the polynomial budget $kq$, the first
probability is at most twice the second at all sufficiently large lengths, so $(1-e)2^{-3Q-\ell}\le2e=2^{-3Q-\ell-3}$,
which is false. Hence $S$ meets both fibers.

Intermediate acceptance probabilities of this witness on other members of $S$ enter the lower estimate only as
nonnegative terms. The comparison is multiplicative and holds transcript by transcript, so it applies to these events
of exponentially small probability; an additive (total-variation) bound would not suffice. The length threshold depends
only on the polynomials $q$ and $\ell$, so it is uniform over all properties with these resource bounds. $\square$

## 7. Conjunctions of literals and positive assertions

**Lemma 5.** Fix an odd length $m$ and $p\ge1$. Let $A_1,\dots,A_k$ ($k\le p$) be verifiable properties with witness
lengths $\ell_i$ and probe bounds $q_i$, and let $\Lambda$ be a list of at most $p$ leaf literals (leaf, bit). Then
$$S=\{X\text{ valid}: X\text{ satisfies }\Lambda,\ X\in A_1\cap\dots\cap A_k\}$$
is a verifiable property with witness length $\sum_i\ell_i$ and at most $p+k_0\sum_iq_i$ probes, where
$k_0=16\lceil\log_2(6(p+1))\rceil+1$.

*Proof.* Use a separate witness for each of the at most $p$ positive assertions, amplify each check to error at most
$1/[6(p+1)]$ by $k_0$ repetitions with the same witness (9), and accept if the direct literals and all checks pass. On a
member choose all good witnesses; the total failure probability is at most $p/[6(p+1)]<1/6$. Off the set a direct literal
fails, or at least one individual check has acceptance probability at most $1/[6(p+1)]\le1/6$ for every proposed witness
tuple. So $S$ has the gap $5/6$ versus $1/6$, which is at least the required $2/3$ versus $1/3$. The list, its direct
replies and the outer clock are fixed independently of the table being tested; the successful witnesses may differ from
table to table. $\square$

## 8. Proof of Theorem 1

Fix $g$. We build $O$ in stages. Enumerate all pairs $(M,V)$ where $M$ is a deterministic oracle machine with a
polynomial clock $p$ and $V$ is a probabilistic oracle machine with a polynomial clock $t$ (which also bounds its witness
length); take $p,t$ monotone with $p(n),t(n)\ge n$. Every pair of polynomial-time machines has a clocked version that
behaves identically. During the construction each length is *fixed* (its table chosen for good) at most once; previously
fixed blocks are permanent.

**Stage for $(M,V)$.** Let $B(m)=t(p(m))$. On input $1^m$, $M$ makes oracle queries of length at most $p(m)$ and asks
$A$ only strings $y$ with $|y|\le p(m)$, and on any such $y$, with any witness and tape, $V$ queries strings of length at
most $B(m)$. An address of block $m'$ has length at least $m'+1$.

1. *Fresh length.* Choose an odd $m$ larger than every length fixed at earlier stages, and large enough for Lemma 4 with
   the polynomial resource bounds that Lemma 5 gives below for these clocks.
2. *Freezing.* Fix every block in the finite set
   $$F_m=\{\,m':\ 1\le m'<B(m),\ m'\ne m,\ m'\text{ not fixed at an earlier stage}\,\} \tag{10}$$
   to the all-zero default. Now every oracle bit that $M$ reads on $1^m$, or that $V$ reads on any $y$ with
   $|y|\le p(m)$ (over all witnesses and tapes), is fixed, except the leaves of block $m$.
3. *Violation branch.* If some valid table $X$ of block $m$ and some $y$ with $|y|\le p(m)$ give
   $\max_w\Pr_\rho[V(y,w,\rho)=1]$ strictly between $1/3$ and $2/3$, fix block $m$ to $X$ and end the stage. This
   disqualifies $V$ as an MA representation on the final oracle.
4. *Forcing.* Otherwise every relevant $y$ defines a property
   $A_y=\{X\text{ valid}:\max_w\Pr_\rho[V(y,w,\rho)=1]\ge2/3\}$, with the gap of §4 on every valid table of block $m$ (the
   queries of $V$ outside block $m$ are fixed constants). Maintain a nonempty family $S$ of valid tables of block $m$,
   initially all of them, and simulate $M$ on $1^m$:
   - a query to a fixed block or to a nonaddress is answered by its fixed value;
   - a direct query to a leaf $z$ of block $m$ gets a feasible reply $\beta$ (one with $S\cap\{X_z=\beta\}\ne\emptyset$),
     and $S:=S\cap\{X_z=\beta\}$;
   - for a query $y$ to $A$: if some member of $S$ lies in $A_y$, return yes and set $S:=S\cap A_y$; if none does,
     return no and leave $S$ unchanged.

   The set at any time is precisely the conjunction of the direct literals and the positively asserted memberships. A no
   answer holds throughout later sets by inclusion. Hence, on every member $X$ of the final set, the true answers
   (direct leaf values of $X$, and $A_y(X)$ for every queried $y$) coincide with the simulated ones, and the adaptive run
   of $M$ gives the same output $d$.
5. *Choice.* The final set is the property of Lemma 5 for the at most $p(m)$ positive assertions and the direct
   literals, with polynomial witness length and probe budget, uniformly in the list (each check runs $V$ on a string of
   length at most $p(m)$). It is nonempty, so by Lemma 4 it meets both root fibers. Choose a member with root bit
   $1-d$ and fix block $m$ to it: its leaves are stored under the prefix $1^m0$, indexed by the $h$ concatenated $m$-bit
   labels.

**The oracle.** After all stages, fill every remaining length with the all-zero table; every nonaddress returns $0$.
This defines one Boolean oracle $O$, valid at every length.

**Correctness.** Suppose $L_g^O$ is decided by $M^{O,A}$ with $A\in\mathrm{MA}^O$, and let $V$ be an MA representation
of $A$; take clocked versions and consider the stage for $(M,V)$, at length $m$. Every bit that $V$ reads on a relevant
$y$, and every bit that $M$ reads on $1^m$, lies in a block of length below $B(m)$ or in block $m$ (or is a nonaddress),
and all these blocks were fixed by the end of the stage; later stages use untouched larger lengths. So the acceptance probabilities of $V$
on relevant $y$ relative to $O$ are those computed at the stage. The violation branch was therefore not taken: on the
final oracle a genuine MA representation has the gap. In the forcing branch, relative to $O$ the answers of $A$ on the
relevant strings are $A_y(X)$ for the chosen table $X$, so $M^{O,A}(1^m)=d$, while $1^m\in L_g^O$ if and only if the
root bit of $X$ is $1$, that is, $1-d$. Thus $M^{O,A}$ errs on $1^m$, a contradiction. $\square$

## 9. Corollary A: public-coin verifiers with short reply lists

Put $\alpha=1/2$ for strict majority and $\alpha=1$ for the masked predicate, both at odd lengths. A *two-message
public-coin verifier* draws a uniform public challenge $R$; after seeing $R$ the prover sends an $\ell$-bit reply $w$;
given those strings the verifier is deterministic and makes at most $q\ge1$ leaf probes. On a table $X$ and for a fixed
list $L$ of replies, write
$$p_L(X)=\Pr_R\bigl[\exists\,w\in L:\ V^X(R,w)=1\bigr].$$
The same list is offered on every challenge, and different challenges can use different entries.

**Lemma 6 (finite bound).** Suppose $p_{\{0,1\}^\ell}(Y)\le1/3$ at every negative table $Y$, that is, every valid table
of root value $0$ (public-coin soundness). Let $T$ be a probe budget for which every consistent transcript of at most $T$
leaves has its probabilities under the two native root laws within a factor of two. Given positive integers $K,q$, set
$k=\lfloor T/(Kq)\rfloor$. For $k\ge1$,
$$\mu_{h,1}\{X:\ \exists L,\ |L|\le K,\ p_L(X)\ge1/2\}\ \le\ \min\Bigl(1,\ 2^{K\ell}\,\frac{2e^{-k/72}}{1-e^{-k/72}}\Bigr). \tag{11}$$

*Proof.* For a fixed list, sample $k$ independent tapes, test all its entries on each tape, and accept if at least
$5k/12$ tapes pass. Conditional on $X$ the tape outcomes are independent Bernoulli variables of mean $p_L(X)$. The error
is at most $e^{-k/72}$ at every $p_L\ge1/2$ or $p_L\le1/3$: the log moment generating function of a centered Bernoulli
variable has value and derivative zero at zero and second derivative at most $1/4$ everywhere (the variance of a tilted
Bernoulli variable), and exponential Markov with tilt $\pm4(1/12)$ gives the two tail bounds. For each realization of
all tapes, the event of acceptance is a disjoint union of transcripts of at most $kKq\le T$ probes. Hence its probability
averaged over positives is at most twice that over negatives, also after averaging the tapes. On negatives the
acceptance is at most $e^{-k/72}$; dividing by $1-e^{-k/72}$ bounds the positive mass served by this list by
$2e^{-k/72}/(1-e^{-k/72})$. Repeats pad any nonempty list to exactly $K$ slots, so there are at most $2^{K\ell}$ ordered
lists; the empty list serves no tape. $\square$

**Corollary A.** For each of the two predicates there is one valid oracle $O$ with the property of Theorem 1 and the
following one. Let $A$ have a polynomial-time two-message public-coin verifier $V$ relative to $O$ with completeness
$2/3$ and soundness $1/3$, and fix one polynomial-time classical decoder $D^O(y,R,i)$ whose index $i$ has polynomially
many bits. Assume that at every input length $n$ every $y\in A$ has a list of at most $K(n)$ indices whose decoded
replies $D^O(y,R,i)$ together serve at least half of the public tapes, where
$$\log_2\max(1,K(n))=o\bigl((\log_2(n+2))^2\bigr). \tag{12}$$
Then $L_g^O\notin\mathrm P^{O,A}$. This holds simultaneously for every such pair $(V,D)$ and allows polynomially many
adaptive calls.

With the decoder that returns its index as the reply, (12) becomes a bound on lists of literal replies. Every
$A\in\mathrm{MA}^O$ has a presentation that satisfies (12) with $K=1$, since amplifying its check with the same witness
to error below $2^{-\ell-2}$ and making the tape public gives soundness by a union bound over the $2^\ell$ replies, while
one good witness serves at least two thirds of the tapes. The hypothesis
(12) is a condition on the given verifier and decoder, not on the language alone: Corollary A applies to $A$ as soon as
$A$ has *some* presentation satisfying (12), and general public-coin AM is not covered.

*Proof.* Interleave the following stages with those of §8. Fix clocks for the verifier, the decoder and a deterministic
outer machine $M$, schedule each such triple infinitely often on fresh odd lengths, and freeze all other accessible
blocks as in (10), now also including all decoder queries on every admissible index and tape. At a fresh, sufficiently
large odd $m$, with a rational $0<\gamma<\alpha/2$ fixed for the predicate, set $K_*=2^{\lfloor\gamma h^2\rfloor}$, and
consider every outer
question $y$ through the length clock, including strings not reached on the eventual path.

- If some valid completion makes the public acceptance probability of some such $y$ strictly between $1/3$ and $2/3$,
  fix such a completion.
- Otherwise, if some completion makes some $y$ a yes-instance for which no list of $K_*$ indices serves half of the tapes
  through this decoder, fix that completion.
- In the remaining case the relevant properties are total on all valid tables, and every yes answer has such a list.
  Follow the forcing of §8: keep a feasible conjunction $S$ of direct leaf replies and positive membership assertions,
  and give a negative reply only when no member of $S$ permits a positive one. For the final list of at most $p(m)$
  assertions, a private witness supplies $K_*$ indices for each positive assertion. Use the repeated $5/12$ test of
  Lemma 6 separately for each list, with $\lceil72\ln(6(p(m)+1))\rceil$ independent public samples drawn *after* this
  private witness is fixed, computing the decoded replies on the tested table, and check every direct literal. On a
  member of $S$ there is a joint witness with rejection probability at most $1/6$, by a union bound. Off $S$, a literal
  fails or some negative membership allows at most one third of its tapes even with all possible replies, so no witness
  passes with probability exceeding $1/6$. This private test has probe budget $q_S\le K_*m^{O(1)}$ and witness length
  $\ell_S\le K_*m^{O(1)}$.

  Lemma 2 holds for any $q_S,\ell_S$. If $S$ meets fiber $b$, a particular witness is good on mass at least
  $2^{-3(m-1)hq_S-\ell_S}$ there. If $S$ missed the other fiber, that witness would have acceptance at most $1/3$
  everywhere on the other side. Amplify it, as in Lemma 4, to error $2^{-3(m-1)hq_S-\ell_S-4}$. This costs
  $$O\bigl(q_S[1+(m-1)hq_S+\ell_S]\bigr)\ \le\ K_*^2\,m^{O(1)} \tag{13}$$
  probes. Since $2\gamma<\alpha$, (13) lies within the budget $2^{(\alpha-\zeta)h^2}$ of Lemma 3(c) for some fixed
  $\zeta>0$ at all sufficiently large $m$, and Lemma 3(d) applies to this procedure of quasi-polynomial cost. The
  average acceptance on fiber $b$ would exceed twice that on the other fiber, a contradiction. Thus the final feasible
  family contains a completion of the root value opposite to the forced outer decision; fix it.

A genuine verifier on the eventual oracle cannot have incurred the first case at any of its stages. If its presentation
also satisfies (12), then uniformly for $n\le p(m)$ we have $\log_2\max(1,K(n))=o(h^2)$: split off finitely many small
$n$ and apply the little-$o$ bound with $\log(p(m)+2)=O(h)$ on the rest. So $K(n)\le K_*$ for all relevant $n$ at
sufficiently late stages, and each failure of the $K_*$-list condition fixed in the second case remains a failure on the
final oracle, which (12) excludes at late stages. Consequently, at sufficiently late stages of such a triple neither of
the first two cases could have been used, and the outer machine errs. Filling unused blocks as in §8 gives the single
oracle, jointly with Theorem 1. $\square$

## 10. Remarks

**Remark 2 (why the argument stops below $\Sigma_2$ and AM).** The forcing spends no assertion on a negative reply once
that reply holds on every retained table. In a general existential–universal computation, the accepting existential
choice can require that a query return no even while yes answers are feasible on other retained tables. Appending such a
nonmembership assertion changes the final conjunction to one for which a private membership verifier has not been
supplied. So Theorem 1 leaves the unrestricted second level open. For public-coin AM the reply may depend on the fresh
random tape, so guessing a single witness before repeating the verification has no guaranteed passing probability;
general AM permits one fresh polynomial-length reply for each of exponentially many challenges, and Corollary A does not
cover it.

**Remark 3 (exact certificate size and the $\mathrm P^{\mathrm{NP}}$ level; routine).** A *certificate* is a consistent
partial assignment that forces the root value among all valid completions. At odd $m$, with $c=(m+1)/2$, every valid
table of height $j$ has minimum certificate size exactly $c^j$, for both predicates.

- *One node.* For the masked predicate every nonempty affine flat of secrets on which $g$ is constant has codimension at
  least $c$: project the flat onto $(u,v)$; on the flat $t$ is determined by $(u,v)$, so $u\cdot v$ is affine on the
  projected domain, whose direction space $H$ is then totally isotropic for the nondegenerate form
  $B((a,b),(a',b'))=a\cdot b'+a'\cdot b$ on $2r$ coordinates (every second additive difference of $u\cdot v$ in directions
  of $H$ vanishes), so $\dim H\le r$; the forgotten $e$ contributes at most $m-2r-1$ dimensions. Through every secret of
  value $\beta$ there is such a flat of codimension exactly $c$: fix $u=a$ and impose $t+a\cdot v=\beta$. For strict
  majority, a flat of dimension at least $c$ projects onto some $c$ coordinates (the pivot columns of a basis of its
  directions); setting those to all zeros or all ones gives weights at most $c-1$ and at least $c$, so $g$ is not constant
  on it; fixing any $c$ coordinates equal to the majority bit of a secret gives a flat of codimension $c$ on which $g$ is
  constant.
- *Induction.* Given a consistent partial assignment $P$ in a tree of positive height, restrict it to each child
  subtree; call a child *forced* if its restriction allows only one output bit. The possible parent secrets are exactly
  the solutions of $s\cdot x=b_x$ over the forced children $x$: necessity is the promise, and for sufficiency complete each
  disjoint child subtree independently with output $s\cdot x$. So a forced node needs at least $c$ linearly independent
  forced child labels (its feasible secrets form a flat on which $g$ is constant), and induction gives the lower bound $c^j$, since the children use disjoint leaves. Conversely,
  applying the $c$ linear queries above at the actual secret of each visited node and certifying their answers
  recursively uses $c^j$ leaves.

In particular every consistent assignment of fewer than $c^h$ leaves extends to both root values. For a deterministic
machine with adaptive $\mathrm{NP}^O$ queries this gives, by the standard adversary argument, one valid oracle outside
$\mathrm P^{\mathrm{NP}^O}$: at a fresh odd length, answer each query positively if a witness accepts on some valid
extension of the current fixing and add the leaf replies of that accepting path to the fixing; otherwise the negative
answer already holds on every extension; with polynomial clocks $p$ and $q$ at most $p(m)(1+q(p(m)))$ leaves are
fixed, fewer than $c^h$ at large $m$, so both root values remain possible. This is contained in Theorem 1 and is
included only for comparison. For
strict majority at $m=2^k-1$, Remscrim's one-sided degree bound [Rem, §1.2.1, Theorem 7; proved in §4.1.3] gives the
certificate lower bound at the tables of root value $1$: an $\mathbb F_2$-polynomial of degree below $((m+1)/2)^h$ that
vanishes on all tables of root value $0$ vanishes on the whole promise. Theorem 7 is stated in this direction only, so the
comparison covers root value $1$ only. Remscrim's encoding supplies the secrets of the
bottom internal nodes, and the Hadamard encoding of their bits is a linear substitution that does not increase the
degree; a certificate with $k$ literals at a table of root value $1$ is a product of $k$ leaf literals, a polynomial of
degree $k$ that is $1$ at that table and vanishes at every table of root value $0$.

## 11. Related work

The NP and MA levels and the open AM question are credited in §1 ([A03, p. 1], [A09, p. 2], [McK, §1 and §1.4],
[Man, §1.2 and Table 1]); McKague [McK, §1.1] defines the fixed-predicate formulation with leaf-only access and [McK, §2]
gives an interactive proof with an efficient quantum prover.

- **Mantri [Man].** Mantri's own language, a code-and-data variant of RFS in which a node has a code table $s\cdot x$ and
  an independent data table whose entry at $s$ is the node's value, is in exact quantum polynomial time and outside PH
  relative to an oracle, with a public-coin interactive proof that has a classical verifier and an efficient quantum
  honest prover (Theorem 1.1). That separation does not transfer to a fixed predicate: its lower bound uses a coupling of
  two instances that differ in exactly one leaf (Claim 4.1(a),(d)), whereas
  with a fixed $g$ the child outputs of every node form the Hadamard codeword of its secret, so fixing the full code
  already fixes $s$ and $g(s)$ and leaves no independently editable entry, and no two valid tables differ in a single leaf
  when $m>1$.
- **Ellis, Keller and Lifshitz [EKL].** Corollary 1.2, the weak edge-isoperimetric inequality used in Lemma 2, which
  also proves it directly.
- **Remscrim [Rem].** §1.2.1 and §4.1.3, Theorem 7: the one-sided $\mathbb F_2$-degree bound for majority at
  $m=2^k-1$ (Remark 3). §4.1.4 discusses what a constant-depth circuit lower bound would need.
- **Russell and Sundaram [RS].** Abstract: $\mathrm{MA}\subseteq\mathrm S_2^p\subseteq\Sigma_2^p\cap\Pi_2^p$ (Remark 1).

Searches of the arXiv index (the phrase "recursive Fourier sampling" alone and with Merlin–Arthur, Arthur–Merlin,
polynomial-hierarchy and edge-isoperimetric terms) and of the INSPIRE citation lists of [McK] and [Man], made on 1–2
January 2027, found no statement of an exclusion beyond MA for fixed-predicate RFS. These index searches have limited coverage; the
original papers of Bernstein and Vazirani and of Johnson on RFS were not read.

## 12. What is not claimed; how this was checked; scripts

**Not claimed.** Exclusion from $\mathrm{AM}^O$, from $\Sigma_2^{p,O}$, or from $\mathrm{PH}^O$, for any predicate. Any
statement about a particular finite length. One oracle that works for both predicates. The wider motivation, a quantum
problem outside PH relative to an oracle, is already met by other problems (for example Mantri's code-and-data variant);
Theorem 1 concerns only the fixed-predicate formulation.

**How this was checked.** The statements and proofs, apart from items 2 and 3 of Remark 1, were written by an
autonomous AI agent (GPT-6.2 Astra), which also ran the finite checks below and reviewed its own text (same model, not
independent). A deep review by a separate agent (Claude Opus 5.5) re-derived each step of the proof of Theorem 1
(Lemmas 1–5, including (2) and (7), the forcing and the oracle construction), checked the parameters of Corollary A, and
tested (1), (2) and (7) numerically at small $m$ with its own exact-arithmetic code. This manuscript was condensed from
the agent's working document by our packaging agent (Claude Opus 5.5), which kept a map from each paragraph to its
source in that document. A further agent of the same model family (so not independent either) then audited the
package: it checked each step of the proofs of Theorem 1 and Corollary A against that document and re-derived (1), (2),
(7) and the forcing and freezing argument by hand.

**Scripts (finite illustrations, not part of the proof).** The materials contain four scripts with their stored outputs
(`adaptive_ma_oracle_check.py` for Lemmas 1, 2, 4, 5 and the forcing; `public_response_check.py` for Lemma 6 and
Corollary A; `check.py` and `majority_check.py` for (6), (7) and Remark 3); `README.md` lists what each one checks. They
test small cubes, small $m$ and heights at most three, and integer inequalities at a few specific large $m$; none of them
verifies an asymptotic statement. Some of their checks concern statements of the agent's working document that are not
part of this manuscript.

## References

- [A03] S. Aaronson, Quantum lower bound for recursive Fourier sampling, Quantum Information and Computation 3(2):165–174
  (2003), <https://arxiv.org/abs/quant-ph/0209060>.
- [A09] S. Aaronson, BQP and the polynomial hierarchy, <https://arxiv.org/abs/0910.4698> (2009).
- [EKL] D. Ellis, N. Keller, N. Lifshitz, On a biased edge isoperimetric inequality for the discrete cube,
  <https://arxiv.org/abs/1702.01675> (2017).
- [Man] A. Mantri, Classical verification of quantum computation beyond the polynomial hierarchy,
  <https://arxiv.org/abs/2610.37635> (2026).
- [McK] M. McKague, Interactive proofs with efficient quantum prover for recursive Fourier sampling,
  <https://arxiv.org/abs/1012.5699> (2010).
- [Rem] Z. Remscrim, Algebraic methods in pseudorandomness and circuit complexity, PhD thesis, MIT (2016),
  <https://dspace.mit.edu/server/api/core/bitstreams/56396ca8-cda7-4bd3-b398-5582c033752a/content>.
- [RS] A. Russell, R. Sundaram, Symmetric alternation captures BPP, Computational Complexity 7:152–162 (1998),
  <https://doi.org/10.1007/s000370050007>.
