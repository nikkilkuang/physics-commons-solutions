# Classical XOR oracles and precise witnesses

> **Note for this submission.** This is the main document of the materials. It is the run's `solution/solution.md`,
> trimmed to the claimed results, with two sections moved in from the run's supplementary notes (the fixed-language
> query bounds from `query-memory.md` and the uniform criterion from `uniform-criterion.md`) and an appendix with the
> passages of two further run notes that those proofs cite. Omitted passages are marked "[… omitted for this
> submission: …]", references to notes that are not in these materials are marked "[not included]", and the
> subsection, the note and the pointer that we added are marked "added for this submission". Every cut, move and edit
> is listed in `../EDITS.md`; no mathematics was added. What is claimed, and what is not, is stated in `../README.md`.
> Only AI agents have checked these proofs; no human has read them.

## Problem

Fix a Boolean oracle O on finite bit strings, queried coherently by mapping |y,b⟩ to |y,b ⊕ O(y)⟩. A uniform polynomial-time quantum verifier receives a polynomial-length witness, a quantum state in PreciseQMA or a classical string in PreciseQCMA. On a promised YES input some witness makes it accept with probability at least c(n), and on a promised NO input every witness gives probability at most s(n). The thresholds are efficiently specified, and each verifier may have its own polynomial p with c(n) − s(n) ≥ 2^(−p(n)) for inputs of length n. Is there a single classical oracle and a promise problem with such a quantum-witness verifier for which every classical-witness verifier over the allowed gaps fails?

## Results

**Partial result.** The unrestricted oracle question remains open in this work. The MFCS posing paper already uses a Boolean membership oracle for its precise fixed-threshold separation. Its separated language belongs to unrestricted PreciseQCMA relative to the same oracle. [Theorem 31 and model audit](sources.md)

**Theorem 1.** For every Boolean oracle $O$, with the query address charged to space,

$$
 \operatorname{PreciseQMA}^{O}=\operatorname{Promise}(\mathsf{PSPACE}^{O}),
 \qquad
 \operatorname{PreciseQCMA}^{O}=\operatorname{Promise}(\mathsf{NP}^{\mathsf{PP}^{O}}).
$$

Here $\operatorname{Promise}(C)$ consists of restrictions of total languages in $C$. The target is equivalent to the existence of $O$ for which $\mathsf{PSPACE}^{O}\not\subseteq \mathsf{NP}^{\mathsf{PP}^{O}}$.

**Total-query bounds for one word language.** On a single computable oracle the unary \(S_5\) word language has a perfectly complete quantum-witness verifier using one uniformly random ordinary bit query. At every allowed gap, each correct classical-witness verifier needs \(n/2-O_V(\log(n+2))\) total queries at arbitrarily large YES lengths, on some execution of every witness attaining completeness. With perfect completeness the lower bound is \(n-O_V(\log(n+2))\). On this same oracle the respective upper bounds are \(\lceil(n+1)/2\rceil\) and \(n+1\) total queries, each using a single batch. *(Added for this submission: the \(\lceil(n+1)/2\rceil\) bound uses the paired auxiliary block (182) of this oracle; see "Matching the all-gap lower bound in total queries" below.)* [… omitted for this submission: two sentences on a per-witness bound for calls per round and retained memory, (173) of the supplementary `query-memory.md`, which is not claimed …] The word language belongs to unrestricted PreciseQCMA on this oracle. [Proof of the one-round case, (174)–(182)](#a-fixed-language-total-query-bounds) · [Supplementary note](query-memory.md)

**One computable candidate for the full question.** There is an explicitly specified oracle $O_*$ whose bits take deterministic space $2^{O(|y|+1)}$ on address $y$. A separating XOR oracle exists if and only if the unary permutation-word language on $O_*$ separates the classes. Equivalently, the open question is whether this one computable oracle has infinitely many nonzero length blocks. The bit algorithm terminates at every address in both possible outcomes. The word verifier uses one uniformly random classical query, perfect completeness and \(n+17\) witness qubits at unary lengths \(n\ge3\). [Construction and proof](effective-oracle.md) · [Reference evaluator](effective_oracle.py)

**Theorem 2 (one computable oracle for all prescribed query budgets).** There are a single computable Boolean oracle $O$ and unary languages $L_1^O,L_2^O,\ldots$ such that, for every integer $d\ge1$, $L_d^O$ has a perfectly complete PreciseQMA verifier using one uniformly random classical basis query, and every polynomial-time classical-witness verifier using eventually at most $(n+2)^d$ XOR queries fails. The classical witness length and inverse-exponential gap may have arbitrary polynomial exponents. In particular, on this same $O$, each prescribed polynomial query budget is insufficient for at least one of the languages. Each individual $L_d^O$ belongs to unrestricted $\operatorname{PreciseQCMA}^{O}$.

[… omitted for this submission: three paragraphs on further restricted separations for the same word language (a bound on retained classical and quantum memory between query rounds, a bound for perfectly complete verifiers that measure their query addresses, and a bound for limited retained quantum memory), proved in the run's `classical-addresses.md` [not included]; not claimed …]

We use ordinary polynomial-time uniform oracle circuits with a fixed universal gate set with efficiently approximable entries, allowing the standard classical reversible gates and Hadamards. Equivalently these gates can be simulated to polynomially many bits of accuracy, with slack in the thresholds. Thresholds are specified by ordinary polynomial-time algorithms that evaluate them to polynomially many bits. All oracle calls of a verifier count toward its query budget, including any it makes in classical control. Classical space machines have a polynomial bound on configuration length, including any query tape. The Boolean oracle on finite strings acts on a fixed-length address at each circuit gate. A length-tagged register whose length varies up to a polynomial can also be handled by looping over the possible lengths. We give the details that matter to the simulations below.

## 1. Oracle circuits and signed counts

For a verifier on input $x$, defer ordinary measurements and include its ancillas in a unitary circuit $V$. Write $J|u\rangle=|u,0\ldots0\rangle$ and let $\Pi$ project onto the accepting outputs. The acceptance operator is

$$
 A=J^*V^*\Pi VJ,\qquad 0\le A\le I.
$$

For a classical string $u$, acceptance is $A_{uu}$. The optimum quantum acceptance is $\lambda_{\max}(A)$.

Every $A_{uv}$ can be approximated to absolute error $2^{-b}$, for polynomial $b$, in deterministic polynomial space with ordinary queries to $O$. Round the real and imaginary parts of each local nonoracle gate entry to dyadics with $a$ fractional bits. A fixed bound on local arity gives a constant $K$ such that the operator norm error of each rounded gate is at most $K2^{-a}$, also when tensored with identities. For $T$ gates the telescoping product bound on $\|\widetilde V-V\|$ is $\eta=(1+K2^{-a})^T-1$. The acceptance operator changes in norm by at most $2\eta+\eta^2$, by expanding the product with $\widetilde V=V+(\widetilde V-V)$. Taking $a=b+O(\log(T+2))$ makes the error in $J^*V^*\Pi VJ$ less than $2^{-b}$, with an adequate gate-set constant. Oracle gates stay exact. Expand the rounded matrix entry as the sum over pairs of computational paths ending at the same accepting basis vector. Guessing all intermediate basis indices uses polynomially many bits. For a fixed path step an XOR matrix element is zero unless the address and other wires agree, and is then $O(y)$ or $1-O(y)$ according to the two target bits. A classical call evaluates it. Enumerating these paths needs only polynomial space. Each term has a common dyadic denominator dividing $2^{2aT}$, polynomial-bit numerator, and the number of terms has polynomial logarithm, so exact accumulation of the rounded entry uses polynomially many bits.

The real numerator is also a $\mathrm{GapP}^{O}$ function. We use the equivalent signed-sum definition $g(z)=\sum_{r\in\{0,1\}^{b(|z|)}} e(z,r)$, where $e\in\{-1,0,1\}$ is computable in polynomial time with $O$. A polynomial-bit signed term can be incorporated by guessing an integer below its absolute value with its sign. Unused nondeterministic bits can be constrained to zero. This representation is closed under differences, products, polynomial sums, and precomposition with $\mathsf{FP}^O$ by selecting a summand or concatenating independent summation strings. It characterizes PP by the strict predicate $g>0$. Indeed a fair-coin computation samples $r$, accepts for $e=1$, rejects for $e=-1$, and tosses a fair coin for $e=0$. Its probability is $1/2+g/2^{b+1}$. In the other direction subtract rejecting paths from accepting paths of a fixed-coin computation.

## 2. The classical-witness equality

Given a PreciseQCMA verifier, fix an integer polynomial bound $p$ with $c-s\ge\delta=2^{-p(n)}$. Take a dyadic midpoint $t\in[0,1]$ within $\delta/8$ of $(c+s)/2$. Approximate $A_{uu}$ by the path sum of section 1 within $\delta/8$. Testing whether the result exceeds $t$ is one strict GapP sign test after clearing dyadic denominators. Guess $u$ with an outer NP machine. On the promise this agrees with the verifier and elsewhere the sign computation defines a total extension. The inner PP language is total even on witnesses whose acceptance lies between the two thresholds.

Conversely let a clocked NP machine query a total language $B\in\mathsf{PP}^{O}$, written $B(y)=[g^O(y)>0]$. An outer machine may also query $O$ directly, since a PP oracle for the tagged union of $B$ and $O$ suffices. A classical witness specifies one nondeterministic outer path and integer claims $v_j$ for the exact signed counts at its successive inner queries. A polynomial-time simulation using $O$ reconstructs the queries $y_j$ in order, using the claimed signs for previous replies. All counts have polynomial bit length. Define

$$
 h(x,u)=1-\sum_j (g^O(y_j)-v_j)^2
$$

when the simulated path accepts and the encoding is valid, and set $h=0$ otherwise. The simulation producing $y_j$ is deterministic given the witness and $O$, so the closure facts of section 1 put $h$ in $\mathrm{GapP}^O$. One can sum up to the clock bound, omitting inactive slots. Exact claims for an accepting path give $h=1$. If $h>0$, integrality forces every claim on that path to be correct, which inductively makes the path a genuine accepting computation. On NO all witnesses have $h\le0$. Pad the signed-sum length to a polynomial $b(n)$ uniform over witnesses. The coin experiment in section 1 is a PreciseQCMA verifier with $s=1/2$ and $c=1/2+2^{-b(n)-1}$. It implements an ordinary Boolean query by the permitted XOR gate on basis states. This argument verifies adaptive transcripts without a closure assumption about promise-PP queries.

**Nonadaptive classical queries.** In fact this verifier can use a single parallel batch of polynomially many basis-state queries. In each signed summand with random tape $r$, also guess by fair coins all $q(n)$ replies to its polynomially bounded deterministic calculation. Simulate it with the predicted replies to list every address before making a query. Read those addresses in parallel, assigning the original sign only if every reply matches and unused prediction bits are zero. Assign sign zero otherwise. For every $r$ exactly one predicted string contributes its original sign, so the signed count is preserved and the denominator increases by $2^{q(n)}$. If gate arities must be fixed, allocate a parallel slot at each query position for every possible address length and ignore unused slots. All of these numbers are polynomial. The new gap is still allowed. Thus a restriction to one nonadaptive round alone retains the full classical-witness class.

The addresses in this batch can even be sampled uniformly and independently of the witness and the input contents. Let \(h,q\) bound the address length and calls of one deterministic signed summand. For every call position \(i\le q\) and length \(0\le\ell\le h\), read an independent uniform \(\ell\)-bit address \(Y_{i,\ell}\) in parallel. Independently take \(h\) padding coins for each position. Simulate the summand with these replies. At a required query of length \(\ell\), continue only if its address equals \(Y_{i,\ell}\) and the first \(h-\ell\) padding coins at that position are zero. Otherwise assign sign zero. For unused positions make the same check at length zero and ignore the reply. Given the original summand's fixed input and random tape, its correct transcript survives with probability \(2^{-hq}\), independent of its length pattern, and no wrong reply survives. The new expectation of the sign is exactly that fraction of the original one. Thus a fixed nonadaptive schedule of ordinary random samples at each length still implements the whole precise classical-witness class at general thresholds. On a fixed-width input block whose only permitted addresses have width \(h\), \(q\) independent samples of that one width suffice by padding unused positions with the address \(0^h\).

### Perfect completeness with nonadaptive coherent XOR queries

The same signed sum gives an exact perfect-completeness normal form on the original XOR oracle, using the exact Hadamard and classical reversible gates of our circuit convention. In the converse of section 2, put \(g(x,u)=1-h(x,u)\). This nonnegative integer has an existential zero exactly on YES, and every NO witness gives \(g\ge1\). Write \(g=\sum_{r\in\{0,1\}^b}e^O(x,u,r)\) with \(e^O\in\{-1,0,1\}\), using the signed-sum closure in section 1 and padding the number of bits uniformly over witnesses. One implementation would compute the signed summand coherently, apply phase \(+1\) for sign one, \(-1\) for sign minus one or \((-1)^v\) for sign zero using an independent uniform bit \(v\), and uncompute. The all-plus amplitude after starting the summation registers in the uniform state is \(2^{-b}g\). Rejecting on that projection gives perfect completeness. Computing and uncomputing this version of the summand can use adaptive coherent oracle calls.

In fact **all oracle calls can prepare independent copies of**
\[
      |\Phi_\ell^O\rangle=2^{-\ell/2}\sum_{y\in\{0,1\}^\ell}|y,O(y)\rangle
\]
**in a single parallel round before receiving the witness**. Let \(q,a\) bound the number of calls and the address width of the deterministic signed summand. Prepare \(q\) copies for each \(0\le\ell\le a\), using \(K=q(a+1)\) standard XOR gates in total. Write \(Y\) for the sample addresses. Prepare the summation string \(r\), the \(aq\) padding coins \(P\), and the additional bit \(v\) coherently uniformly. On their basis values apply the preceding section's deterministic simulation using the sample *reply registers*. Let \(e'\) be its returned sign, zero when a match fails. Compute the same three-way phase from \(e'\) and \(v\), and uncompute all arithmetic. This entire step is oracle-free because all sample registers are preserved as inputs to the computation. Now project every sample address, every sample reply bit, and the uniform registers \(r,P,v\) onto their joint all-plus state. This can be done with Hadamards and measurements. Its amplitude is
\[
       2^{-K/2}\,\mathbb E_{r,Y,P,v}[\operatorname{phase}(e',v)]
       =2^{-K/2-aq-b}\,g(x,u).
\]
The factor \(2^{-K/2}\) comes from the \(K\) reply wires: in the initial state, each address tuple has only its actual reply tuple; the final projection sums over both values of every reply bit. Averaging over \(v\) returns the sign \(e'\), and the address-matching calculation above then gives the second equality. Reject precisely on this projection. The thresholds \(c=1\) and \(s=1-2^{-K-2aq-2b}\) have polynomial descriptions. The converse simulation just prepares these sample states with the given XOR oracle.

Thus imposing perfect completeness or one parallel round of coherent queries, even together, preserves the unrestricted precise classical-witness class in this model. In particular the full problem is equivalent to separating the fixed word verifier with *one classical sample* from classical-witness verifiers that receive polynomially many *coherent samples*, are perfectly complete, and have an arbitrary allowed soundness gap. The complete-word oracle and its direction of implication are in [the computable construction](effective-oracle.md). Measuring the sample addresses removes the interference used by the all-plus projection. [… omitted for this submission: one sentence pointing to a side result on measured query addresses (`classical-addresses.md` [not included]) …]

## 3. A polynomial-space simulation of the quantum optimum

Let $D=2^w$ be the witness dimension. With $t,\delta$ from section 2 put

$$
 B_0=\tfrac12 I+\tfrac12(A-tI),\qquad
 B_{j+1}=3B_j^2-2B_j^3.
$$

The scalar map $g(z)=3z^2-2z^3$ is increasing on $[0,1]$, maps that interval to itself, and satisfies $g(1-z)=1-g(z)$. All exact matrices are positive contractions. On YES at least one initial eigenvalue exceeds $1/2$ by at least $\delta/8$, and on NO every eigenvalue is below $1/2$ by at least $\delta/8$. For $|u|\le1/4$,

$$
 |g(1/2+u)-1/2|=|u|(3/2-2u^2)\ge (5/4)|u|.
$$

Since $(5/4)^4>2$, after $4(p(n)+3)$ steps the indicated eigenvalues have reached $[3/4,1]$ or $[0,1/4]$, respectively. Both intervals are invariant. On the lower interval $g(z)\le(3/4)z$. Apply another $3(w+3)$ steps, noting $(3/4)^3<1/2$. For the resulting index $R$, the trace of $B_R$ is at least $3/4$ on YES and at most $1/8$ on NO.

To compute this trace, recursively evaluate individual entries. At a recursion frame for $3B^2-2B^3$, loop over the one or two intermediate indices, keeping the sums of products exactly for the dyadic children, and round the final complex entry with absolute error at most $2^{-b}$ (a constant number of guard bits suffices). If the absolute errors of the children are $e\le1$, their magnitudes are at most 2. A product of two has error at most $3e$, and one of three at most $7e$, by telescoping against the true entries of magnitude at most 1. Thus the new error is at most $23D^2 e+2^{-b}$. Start with $B_0$ to error at most $2^{-b}$ using section 1. Taking

$$
 b=(R+1)(2w+6)+w+6
$$

ensures by induction that the final entry error is at most $(24D^2)^R2^{-b}<1/(16D)$, and all intermediate errors are below 1. Only $R+1$ frames, polynomial-bit indices, and dyadic accumulators with $O(b+w)$ bits per frame are needed. Sum the real diagonal entries and compare with $1/2$. This is a total polynomial-space algorithm and treats the oracle only when evaluating a base entry.

## 4. A quantum history test for a space-bounded oracle computation

Fix a deterministic polynomial-space oracle decider and input $x$. Choose an explicit polynomial configuration-length bound $r=r(n)\ge1$ with the address charged to this bound and pad configurations to exactly $r$ bits. Let $F=F_x^O$ be its one-step map, keeping halting configurations fixed and defining an arbitrary efficiently computable transition on invalid encodings. The machine halts from the prescribed start within $2^r$ steps because a repeated nonhalting configuration would loop. The successor can be computed in polynomial time using ordinary Boolean queries. Its reversible XOR-into-target implementation

$$
 G(a,b)=(a,b\mathbin{\oplus}F(a))
$$

uses compute, copy, and uncompute, including uncomputation of the queried bit. On a query configuration with a fixed address width the circuit can read the oracle unconditionally into a clean scratch bit and use it only under the appropriate control. If the encoded address length varies, do this for each of the polynomially many lengths, using the length tag. The temporary scratch belongs to the verifier, starts in zero independently of the witness, and returns to zero coherently on all work-register inputs. In particular no controlled unknown unitary is assumed. A controlled Boolean XOR call itself can be made by querying into scratch, conditionally adding scratch to the target, and querying again to clear scratch.

We need to select a step of an exponentially long reversible computation in polynomial time. Define $R_0(A,B)=G(A,B)$ on named configuration registers. To implement $R_j(A,B)$, use a fresh register $C$ at that recursion level and the schedule

$$
 R_{j-1}(A,C),\quad R_{j-1}(C,B),\quad R_{j-1}(A,C)^{-1}.
$$

Starting with the intermediate registers zero, it XORs $F^{2^j}(A)$ into $B$ and restores the intermediates. This follows by computing the midpoint, using it as the next start, then erasing it. As a permutation on all registers each $R_j$ is an involution, by induction and conjugation of its middle operation. Thus the last call can use the same schedule as the first. There are $3^r$ base calls for $R_r$ and $r$ registers for the recursion levels. Given a base-call index in $[0,3^r)$, descend its $r$ ternary digits, passing the indicated pair of register names and the next level's register. Computing the ordered pair at a leaf takes polynomial time. No trajectory or table of gates is advice.

Use $D=2^{2r+1}$ clock values $0,\ldots,D-1$. Use the $3^r$ indexed calls as the first transitions and identities for the remaining transitions. Write $U_j$ for transition $j$, from time $j-1$ to time $j$. Write $W_0=I$, $W_j=U_j\cdots U_1$. The prescribed initial basis state $z$ includes the start configuration and zeros on the other registers. From $z$, the final destination register holds a halting configuration. Let $P=|z\rangle\langle z|$ and let $P_{\rm rej}$ be the basis projector for a nonaccepting final destination. Both projectors can be tested in polynomial time. The witness consists of the binary clock and the work registers.

Define the initial and final penalties $|0\rangle\langle0|\otimes(I-P)$ and $|D-1\rangle\langle D-1|\otimes P_{\rm rej}$. For edge $j$ use the projector

$$
 H_j=\tfrac12\big(|j-1\rangle\otimes I-|j\rangle\otimes U_j\big)
                   \big(\langle j-1|\otimes I-\langle j|\otimes U_j^*\big).
$$

Let $H$ be their sum. Use a uniform random label from $2D$ possibilities. Assign one label to each of the $D-1$ edges and the two endpoints, and accept on unused labels. For an edge, first check membership of the time register in the pair without learning which member. Accept outside the pair. Inside, undo $U_j$ controlled on time $j$, relabel the two clock states to a single free bit with all other clock bits fixed, and measure the bit in the Hadamard basis, rejecting for minus. The relabeling can be done by reversible swaps of specified binary strings. Computing $j$, addressing its gate, and applying that one controlled inverse all take polynomial time. The rejection probability is exactly $\langle H\rangle/(2D)$.

On YES, the normalized history $D^{-1/2}\sum_j |j\rangle W_j|z\rangle$ has energy zero. On NO, write a normalized witness as $\sum_j |j\rangle W_j v_j$, so $\sum_j\|v_j\|^2=1$. Since $W_{D-1}z$ is rejecting, $W_{D-1}^*P_{\rm rej}W_{D-1}\ge P$. With $\Delta_i=v_i-v_{i-1}$, the energy satisfies

$$
 E\ge \|(I-P)v_0\|^2+\|P v_{D-1}\|^2+\tfrac12\sum_{i=1}^{D-1}\|\Delta_i\|^2.
$$

Telescope $(I-P)v_j$ from the left endpoint and $Pv_j$ from the right. In each sum Cauchy–Schwarz bounds its squared norm by $D$ times the sum of the squared norms of its terms. The two projections are orthogonal. Adding the bounds gives

$$
 \|v_j\|^2\le D\big(\|(I-P)v_0\|^2+\|P v_{D-1}\|^2+\textstyle\sum_i\|\Delta_i\|^2\big)\le 2D E.
$$

Summing over $j$ gives $E\ge1/(2D^2)$. Convexity extends the rejection bound to mixed witnesses. The verifier has $c=1,\ s=1-1/(4D^3)$ over the indicated exact gates. Reversible classical gates and Hadamards suffice. In a convention requiring gate approximation, approximate the entire test to error less than $1/(16D^3)$ and move both thresholds inward by that amount. Their descriptions have polynomial length.

This proves the remaining inclusion in Theorem 1. If a promised separation exists, a total $\mathsf{PSPACE}^{O}$ extension from section 3 cannot belong to $\mathsf{NP}^{\mathsf{PP}^{O}}$, since its restriction would then have the classical-witness verifier of section 2. Conversely any separating total language gives the requested promise problem by taking its full promise. Enumerating the polynomial-time paths of NP and PP machines in space polynomial in their input lengths also gives $\mathsf{NP}^{\mathsf{PP}^{O}}\subseteq\mathsf{PSPACE}^{O}$.

### Sampling the oracle query before measuring the witness

The history test has a second implementation that will give a single *classical basis-state query* in section 5. Write \(u\) for the polynomial number of work qubits, excluding the clock and all private scratch. Each \(U_j\) in the construction is a permutation of the work basis, including on configurations inconsistent with the prescribed start. At a fixed edge its projector is the sum, over all work strings \(v\), of the projectors onto
\[
  \frac{|j-1,v\rangle-|j,U_j(v)\rangle}{\sqrt2}.
\]
The vectors are orthonormal because \(U_j\) is a permutation. Sample the original label among \(2D\) choices and a uniform \(u\)-bit string \(v\), independently of the witness. On an edge, compute \(U_j(v)\) *classically*. The register names and the selected base call are known from the time. A classical simulation of the one successor step on a known configuration reads at most one Boolean oracle bit. Copying or XORing its result into the other named register is now ordinary local computation. On an invalid configuration use a fixed computable successor. The address, when needed, is determined before reading the oracle. Measure just the indicated rank-one projector. For two known different bit strings, an affine reversible change of basis can send the first to zero and their nonzero difference to a single unit vector. A Hadamard on that bit and a computational-basis measurement then implement the projector. On an endpoint perform the original endpoint test only if \(v=0^u\), accepting otherwise. Unused labels accept. The rejection operator is exactly \(H/(2D2^u)\), so completeness remains one and every NO witness is rejected with probability at least \(1/(4D^3 2^u)\).

With a fixed address width this uses at most one XOR gate, on a basis-state address chosen entirely from the input and the verifier's random bits. More strongly, for a fixed address width \(a\), draw a uniform \(a\)-bit address \(y\) independently of all other choices and query it once. Determine the required address from the clock label and basis string without an oracle call. Perform the indicated test only when \(y\) equals that address, using the already sampled reply. Assign the address \(0^a\) to oracle-free tests for this selection and ignore its reply. Accept on a mismatch. Each test is retained with probability \(2^{-a}\), so the rejection operator is \(H/(2D2^{u+a})\), still with an allowed gap. For the general characterization, if a circuit model requires a fixed length at each gate and the simulated machine can use different address lengths, one can put one such basis query at each possible length in a single parallel batch and use only the required reply. The one-gate conclusion below uses problems with a single width on each input length.

## 5. One oracle for the prescribed query budgets

For each fixed integer $d\ge1$ use $Q(n)=(n+2)^d$, and for $n\ge1$ set

$$
 k=2Q(n)+2,\qquad h=3k+n,\qquad m=2^h.
$$

An oracle block is a $k$-by-$m$ bit matrix $X$. Encode $(d,n,i,j)$ by $1^d0\,1^n0$, followed by a fixed-width $\lceil\log_2 k\rceil$-bit row index $0\le i<k$ and an $h$-bit column index $0\le j<m$. These blocks are disjoint for all $(d,n)$. A block has one address length, polynomial in $n$ for each fixed $d$. Put $1^n$ in $L_d^O$ just when

$$
 F(X)=\bigoplus_{j=0}^{m-1}\prod_{i=0}^{k-1}X_{ij}=1.
$$

Reject other inputs. A space-bounded machine iterates over columns, computes each AND and accumulates parity, storing only counters, a single address and a constant number of flags. Its space is polynomial. Its transition at length $n$ uses a hardwired-width address register for this block, even when evaluated on an arbitrary syntactically invalid configuration, which it may simply map to a rejecting sink. Section 4 therefore gives a PreciseQMA verifier. Each chosen edge uses one successor subroutine (or its inverse) and a constant number of exact XOR calls for this fixed-width computation. All other work at the edge, including computing register names, is oracle-free. Thus the quantum query bound is constant even though the simulated computation reads the entire block. The sampled-basis implementation of section 4 strengthens this to one uniform ordinary bit query at the fixed block address width. It gives completeness one and rejection probability at least \(1/(4D^3 2^{u+a})\) on NO, with polynomial work width \(u\), address width \(a\) and clock width \(\log_2 D\) for each fixed \(d\). The uniform query ranges over all strings of that width, including strings outside the tagged block.

**One witness gives a bounded-precision polynomial.** First truncate a candidate at the prescribed query cap on every completion, as in the diagonal step below. Fix this verifier, input $1^n$, classical witness $u$, and all other oracle bits. Round its nonoracle gates and its midpoint as in sections 1–2. After clearing a common positive denominator, the strict acceptance test has the form $P_u(X)>0$ for an integer multilinear polynomial of degree at most $2Q(n)<k$. In fact, in a pair of paths there are at most two factors per query position, each affine in a bit. Expand $1-X_{ij}$ and use $X_{ij}^2=X_{ij}$ on the cube. The coefficient absolute sum is at most $2^{b(n)}$ for some polynomial $b$ depending on the candidate, uniformly in $u$. To see this, there are at most $2^{\mathrm{poly}(n)}$ path pairs and at most $2^{2Q(n)}$ terms after expanding their query factors. Numerators after dyadic clearing and midpoint subtraction have polynomial bit length. Choose $b$ larger than the sum of the logarithms of these bounds, including an additive allowance for the midpoint. No bound on the exponent of $b$ is imposed. An adaptive circuit with intermediate outcomes has the same bound by summing over measured branches, pairing paths within the same classical branch. Each trajectory then contains at most the query cap. Oracle-independent classical uniformity is the usual circuit convention.

**Cylinder cover.** In a number-on-the-forehead communication experiment, participant $i$ sees every row except $i$. Each monomial misses some row, since its degree is less than $k$. Assign it to the smallest row it misses. Participant $i$ can compute the integer sum of its assigned terms, which has absolute value at most $2^{b(n)}$, and send it in $b(n)+2$ bits. The sum of the $k$ messages determines the sign. For a fixed message tuple its fiber is a cylinder intersection $C(X)=\prod_i C_i(X_{-i})$, since each message depends only on the other rows. If the verifier works on all completions of the block, no positive tuple for any witness includes a NO matrix, and every YES matrix has a positive tuple for some witness. We obtain a cover by at most

$$
 2^{w(n)+k(b(n)+2)}
$$

monochromatic YES cylinder intersections. This is only a communication argument. Computing the coefficients or local sums can take unbounded local time.

**Discrepancy.** Let the entries of $X$ be independent fair bits and $f=(-1)^F$. For every cylinder intersection,

$$
 |\mathbb E[fC]|\le
 (1-2^{-(k-1)})^{m/2^{k-1}}\le \exp(-m/4^{k-1}).                 \tag{1}
$$

For completeness, successively remove the factors that ignore rows $1,\ldots,k-1$. At step $i$, put the expectation over row $i$ inside. The accumulated factors from $C_i$ are independent of that row and bounded by 1. Writing $Y$ for the outer variables and $U(Y)$ for those factors, the step is $|\mathbb E_Y U(Y)\mathbb E_{X_i}Z|^2\le\mathbb E_Y|\mathbb E_{X_i}Z|^2$ because $|U|\le1$. Expanding the right side takes two independent copies of row $i$ and copies each remaining factor. After $k-1$ steps, the $2^{k-1}$-th power of the original absolute expectation is at most

$$
 \mathbb E_{X_1^0,X_1^1,\ldots,X_{k-1}^0,X_{k-1}^1}
 \left|\mathbb E_{X_k}\prod_{a\in\{0,1\}^{k-1}}
 f(X_1^{a_1},\ldots,X_{k-1}^{a_{k-1}},X_k)\right|.
$$

Here rows were renumbered from 1, and the remaining copies of $C_k$ were removed outside the inner absolute value. In the product the sign's exponent modulo 2 is

$$
  \sum_j X_{kj}\prod_{i<k}(X_{ij}^0\oplus X_{ij}^1).
$$

The inner expectation is 1 if all coefficients of $X_{kj}$ vanish and 0 otherwise. Each coefficient is 1 with probability $2^{-(k-1)}$, independently across columns. Taking the root gives (1). This is the generalized inner-product discrepancy argument of Babai, Nisan and Szegedy.

A monochromatic YES cylinder has measure $|\mathbb E[fC]|$. The whole cube is also a cylinder, so $\Pr[F=1]\ge (1-\exp(-m/4^{k-1}))/2$. For our parameters $m/4^{k-1}=2^{n+k+2}$, and the last probability exceeds $1/4$. The total mass of the proposed cover is at most

$$
 2^{w(n)+k(b(n)+2)}\exp(-2^{n+k+2})<1/4
$$

for all sufficiently large $n$ for this machine. Thus for every fixing of the other bits there is a block on which the verifier violates its required YES or NO condition.

**One oracle.** Schedule every pair consisting of a positive integer $d$ and a clocked verifier description, with its bounds and threshold specification, infinitely often. At a stage for $d$ truncate that candidate on an attempted call beyond $Q(n)=(n+2)^d$, returning rejection on that branch. This makes the cap global over block completions. On an oracle where the original machine obeys the cap at a length, the computations agree there. It suffices to list valid uniform descriptions and precision specifications, even non-effectively, since only existence of an oracle is asserted. Choose $n$ above the previous frozen address-length frontier and large enough for the preceding inequality for this pair. The entire $(d,n)$ block is fresh because each of its addresses has length greater than $n$. Extend everything outside it temporarily by zero where not yet fixed. The cover bound holds for this fixing, including all the other values of the tag. Use a failing block and freeze every string through the maximum of its address length and the candidate's full query-length clock on $1^n$. This protects queries to other tags as well as to the current one. Later stages change no bit relevant to this failure.

The union, with remaining strings zero, is a single $O$. All language definitions and their quantum verifiers were fixed before constructing it. For each $d$, a verifier obeying the cap eventually on $O$ agrees with its truncation at arbitrarily late diagonal stages for that pair, and therefore fails on $L_d^O$. Any prescribed polynomial query bound is eventually at most $(n+2)^d$ for some $d$. This proves the simultaneous separation. For the computable choice in Theorem 2, enumerate exact existential-majority branches capped at $2Q$ ordinary queries and test all block assignments at each eligible length. The same cover argument guarantees that every stage finds a disagreement. The dyadic path comparison of a capped quantum circuit fits this enumeration. The resulting oracle has a deterministic $2^{O(a+1)}$-space bit algorithm on address length $a$. [Effective construction](effective-oracle.md)

**Why the language still depends on the budget.** A classical witness can claim the exact number $a$ of all-one columns, in $h+1$ bits. The actual count $A(X)$ is a $\#\mathsf P^O$ function obtained by guessing $j$ and reading its $k$ bits. For a valid odd claim use the signed test $1-(A(X)-a)^2>0$, rejecting invalid or even claims. Section 2 turns this into a precise classical-witness verifier for each fixed $d$. The result has quantifiers $\exists O\;\forall Q\;\exists L$, with $Q$ a polynomial cap. In the proposed direct sum with $d$ as an input tag, the implemented block address already contains $3(2(n+2)^d+2)+n$ column bits. This exceeds every fixed polynomial of $n+d$ as $d$ varies. Padding the input to accommodate that address also changes the query cap measured on the padded input. The result does not supply a single language defeating the union of the caps.

## A fixed language: total-query bounds

*Moved for this submission from the supplementary `query-memory.md`: the beginning of its theorem, its second
paragraph and its sections "One distribution for all the query limits" to "Matching the all-gap lower bound in total
queries", verbatim except for the links listed in `../EDITS.md`. Omitted: the rest of its theorem (the inequality
(173) and its memory model) and two paragraphs on verifiers with bounded retained memory.*

**Note (added for this submission).** The run proves the bounds of this section as the one-round case of a more
general per-witness inequality, (173) in `query-memory.md`: 2T_w + S_w ≥ n − O_V(log(n+2)), where T_w is the largest
number of XOR calls in a round and S_w the largest retained c + 2b (c classical bits, b qubits) at a round boundary,
both over the positive-probability branches of a witness w, and empty maxima are zero. That general inequality is not
claimed. What is claimed is its one-round case, stated in the paragraph "In particular, take the whole computation as
one round" below: a round has no boundary inside it, so S_w = 0 and T_w is the total number of calls on a branch; and
the perfect-completeness bound (179) with the matching upper bounds. Below, "(173)" refers to that inequality, and the
passages of the run's notes `word-degree.md` and `classical-addresses.md` that the proof cites are copied in the
appendix.

**Theorem.** There is a computable Boolean XOR oracle \(O\) on which the following holds for the unary permutation-word language. On \(1^n\), \(n\ge3\), concatenate the \(2^n\) physical oracle bits of length \(n\) in address order, decode the bytes as in [the word definition](uniform-criterion.md#the-two-languages), and test for identity product. Reject other inputs. This language has a perfectly complete PreciseQMA verifier making one uniformly random ordinary bit query. [… omitted for this submission: the rest of the theorem, i.e. the per-witness inequality (173) for every correct PreciseQCMA verifier and its resource model (see the note above) …]

In particular, take the whole computation as one round. There is then no intermediate cut. For every fixed correct verifier there are arbitrarily large YES lengths at which each successful witness has a branch making at least \(n/2-O_V(\log(n+2))\) total XOR calls. This consequence imposes no workspace restriction. The oracle can also enforce \(n-O_V(\log(n+2))\) total calls at perfect completeness. On that same oracle the two respective upper bounds are \(\lceil(n+1)/2\rceil\) and \(n+1\) total calls, both in one parallel batch. [Perfect-completeness bound](#sharp-total-query-bound-at-perfect-completeness) · [Joint oracle and matching upper bound](#matching-the-all-gap-lower-bound-in-total-queries)

[… omitted for this submission: a paragraph on two further classical-witness verifiers on the same oracle with bounded retained memory and on the restricted separation given by bounding 2T_w + S_w; not claimed …]

### One distribution for all the query limits

For large \(n\) put \(K=n\), and let \(Q\) be the least power of two at least \(2K\). In one column \(j\) take \(K\) independent uniformly random symbols \(x_{ij}\in\{0,\ldots,Q-1\}\) and a table \(Y_j\) of independent fair bits indexed by \(0,\ldots,K(Q-1)\). Columns are independent. Define
\[
         H=\sum_{j=1}^{m}Y_j\!\left(\sum_{i=1}^{K}x_{ij}\right).
                                                                    \tag{174}
\]
One column has a uniformly constructible permutation word of length \(P(n)=(n+2)^{O(1)}\), whose product is a fixed nonidentity involution when its selected bit is one and the identity otherwise. The carry-save additions, final multiplexer and NOR word substitution are given in [the addressed-column proof](#cost-in-actual-permutation-letters). They apply with \(K\) summands and this \(Q\). The circuit has bounded fan-in and depth \(O(\log(n+2))\), so its formula unfolding and word can be written out in time polynomial in \(n\). A word for the selected bit first yields either the identity or a fixed five-cycle. Concatenation with its conjugate as in that proof gives the required involution. This construction uses the column word before any internal random relabeling. Each physical bit is constant or depends on one raw row alone.

Append to the column explicitly addressed, mutually cancelling pairs \(a^v a^{-v}\), where \(a\) is a fixed three-cycle and \(v\) runs through all bits \([x_{ij}=z]\) for \(i\le K,\ 0\le z<Q\), and all bits \(Y_j(u)\). A designated one-bit position of the canonical byte for \(a\) in each first slot now returns \(v\) with one physical XOR call. These \(O(KQ)\) pairs are included in \(P(n)\). Take \(m=D^2\) to be the largest power of four with \(mP(n)\le2^{n-3}\), and pad the unused bytes by identities. For sufficiently large \(n\), \(m\ge 2^n/(n+2)^{a_0}\) for an absolute constant \(a_0\). The word is YES exactly for even \(H\), which has probability \(1/2\) since the selected table bits are independent and fair conditional on all symbols.

Fix \(1\le t\le\lfloor n/2\rfloor\). Expose the last \(K-2t\) symbol rows as public constants. For the remaining independent inputs use \(k=2t+1\) players, each missing one of the first \(2t\) symbol rows or the final table row. Even after conditioning on the public rows, a monochromatic cylinder intersection for parity of \(H\) has probability at most
\[
                              2^{-m/2^{2t}}.                           \tag{175}
\]
In the repeated Cauchy–Schwarz proof of [the addressed-column inequality](#a-column-selected-by-an-integer-sum), the doubled symbol choices in a column produce the polynomial
\[
            Z^{u_j}\prod_{i=1}^{2t}(Z^{x^0_{ij}}+Z^{x^1_{ij}})
                      \quad\text{over }\mathbb F_2 ,
\]
where \(u_j\) is the sum of the public symbols in that column. All coefficients correspond to actual table addresses. The polynomial vanishes exactly if some doubled pair agrees, an event of probability at most \(2t/Q\le1/2\). If it is nonzero, averaging the mixed sign over the independent table bits gives zero. Independence across columns gives an upper bound \(2^{-m}\) before the \(2^{2t}\)-th root. This verifies (175) for every choice of public rows. In particular, probability estimates obtained using different \(t\) all refer, after averaging, to the **same** original distribution (174).

### A common YES input for all resource choices

Fix all oracle bits outside this length. For an integer \(h\ge0\), consider simultaneously the profiles
\[
        1\le t\le\lfloor n/2\rfloor,\qquad s_t=n-2t-h\ge0.
\]
For each witness and profile stop with rejection upon attempting more than \(t\) calls in a round or exceeding \(s_t\) at a cut. For fixed public rows, any gate entry of a physical XOR call is a function of at most one active player's row. The two-path expansion of a capped round therefore omits some active row in every term, because there are \(2t+1\) rows. Equation (161) in [the channel proof](#simulating-the-unconditioned-state) writes the round map as an alternating sum of locally known maps obtained by setting subsets of the active raw rows to zero and evaluating the template on the resulting assignment. For a reset symbol row the derived indicators are those for symbol zero. This identity concerns the raw rows and requires no linearity in the encoding of an individual row.

For a fixed witness and profile, propagate the rounded, unconditioned density blocks by (160)–(162) of that proof. At a cut there are at most \((s_t+1)2^{s_t}+2\) complex coordinates. For any precision \(r=2^{-\mathrm{poly}(n)}\) specified for the candidate, the final scalar acceptance can be communicated to error at most \(r/4\) with deterministic communication
\[
                      C_t\ \le\ 2^{s_t}(n+2)^{a_1}                    \tag{176}
\]
for one verifier-dependent constant \(a_1\) independent of \(t,h\) and the fixed public rows. In particular the integral bits used for each player's local sum are \(O(k)\), even though the sum has up to \(2^k\) channels. The error already present at a cut propagates by the true trace-preserving channel with trace-norm contraction factor one. The precision and round count affect the polynomial factor in (176).

Let \(\theta\) be any public dyadic comparison threshold. Suppose every even table has a witness and profile with capped acceptance at least \(\theta+7r/8\), and every witness and profile on odd tables has capped acceptance at most \(\theta-7r/8\). For fixed public rows at a particular \(t\), the protocol accepting above \(\theta\) has at most \(2^{C_t}\) padded transcripts, all its accepting cylinders avoiding the odd inputs. Its accepting probability mass *over tables* is at most \(2^{C_t-m/2^{2t}}\) by (175). Averaging this bound over the public rows bounds the mass of the completeness set for that witness and profile on (174). Write \(w(n)\) for the witness width. Summing the masses required to cover the even half gives
\[
                   \frac12\ \le\ \sum_{t:s_t\ge0}
                              2^{\,w(n)+C_t-m/2^{2t}}.                 \tag{177}
\]
The protocols for different profiles can have different players and different public data. Only the masses of their completeness sets on the common distribution are added.

For \(h=\lceil A\log_2(n+2)\rceil\), the last exponent's negative term has magnitude at least \(2^{s_t}(n+2)^{A-a_0}\). Choose \(A\) so this exceeds \(w(n)+C_t+\lceil\log_2(n+2)\rceil+3\) for every listed profile at all sufficiently large lengths. This contradicts (177). The choice uses only bounds for this verifier and its precision, irrespective of the outside oracle.

### Choosing a computable oracle

Enumerate clocked verifiers with a description of their rounds, each accompanied by a dyadic midpoint program \(\theta(n)\) and a positive precision \(r(n)=2^{-p(n)}\) for a clocked integer polynomial bound \(p\). Equivalently one can enumerate integer exponents for a bound \(p(n)=(n+2)^d\). Each legal verifier with thresholds \(c_V,s_V\) occurs with a choice satisfying \(c_V\ge\theta+2r\) and \(s_V\le\theta-2r\) for all sufficiently large \(n\), by midpoint approximation. Enforce explicit polynomial clocks for producing and running the circuit and its threshold computation, and explicit polynomial upper bounds on witness, register and address widths, including on malformed programs. Use the standard fixed gate convention of [Theorem 1](solution.md), or supply clocked approximators for the finitely many local gates. For the latter enumeration, numerical trial simulation always halts by its precision clocks; only valid gate descriptions require the channel estimates. A malformed clocked instruction may be given the default rejection rule.

Schedule every description infinitely often. At a stage choose the least length above the frozen frontier, at least three, whose polynomial-size column template fits, with the previous assignments fixed and other lengths temporarily zero. For each integer \(h=0,\ldots,n+1\), examine every finite raw table for (174) and every listed witness/profile. Compute dyadic approximations \(\widehat a\) to their capped acceptance with absolute error at most \(r/8\) for genuine verifiers. Direct enumeration of the circuit's basis paths and measured records with the specified gate precision suffices, as in [the main proof](solution.md#1-oracle-circuits-and-signed-counts). There is no efficiency requirement for this finite table search. Choose the least \(h\) for which some table satisfies one of the following conditions, breaking ties by enumeration order.

- \(H\) is even and every listed \(\widehat a<\theta+r\).
- \(H\) is odd and some listed \(\widehat a>\theta-r\).

The search always terminates. At \(h=n+1\) the profile list is empty, and an even table exists. For every valid fixed description, at sufficiently large stages the selected \(h\) is at most \(\lceil A\log_2(n+2)\rceil\). Otherwise at that smaller \(h\) absence of both types of table would give the two exact acceptance bounds used in (177). This procedure requires no algorithm for deciding which candidate descriptions satisfy a completeness or soundness promise.

Commit the word for the selected table and freeze all strings through the larger of its length and the original computation's query-length bound at this input. Assign other fresh bits through that frontier zero. Iterating finite trials until the frontier reaches the requested address length computes its oracle bit. A finite blank prefix may be used before the first template fits.

For a verifier correct on this oracle use a description with the actual \(2r\) margins. Truncation at these explicitly classical execution or layout events cannot increase any acceptance probability. An odd selected table would give original acceptance exceeding \(\theta-9r/8>s_V\) for some witness. Consequently on every sufficiently late stage of this description the chosen table is even and all capped acceptances are below \(\theta+9r/8<c_V\). If a witness reaching completeness had \(S_w+2\max(1,T_w)\le n-h\), its indicated profile would leave every positive-probability branch untouched. Its capped acceptance would still reach completeness. Thus \(S_w+2T_w>n-h-2\), proving (173). The perfectly complete one-sample quantum verifier works for every word assignment by [the history test](effective-oracle.md#a-single-uniform-classical-query-for-the-complete-word-problem).

### Classical-witness verifiers at the two ends of the bound

Write \(R=K+1\). The witness claims an even integer \(v\in[0,m]\); reject other encodings. For common guesses \(z_1,\ldots,z_K\) independently uniform in \([0,Q-1]\), the \(R\) relevant bits in a column are all the indicators \([x_{ij}=z_i]\) and \(Y_j(\sum_i z_i)\). Their product, averaged over the guesses, equals \(Q^{-K}Y_j(\sum_i x_{ij})\). Consequently the expected sum over columns is \(H/Q^K\).

[… omitted for this submission: the paragraph on the one-call-per-round verifier with n/2 + O(1) retained qubits, which uses (164) of `classical-addresses.md` [not included]; not claimed …]

For the small-memory verifier sample one uniform column and all symbol guesses within a single round. Let \(v_1,\ldots,v_R\) be its indicated physical bits. Select each slot independently with probability \(1/2\) to form \(J\). The sign \((-1)^{\sum_{i\in J}(1-v_i)}\) has conditional mean \(\prod_i v_i\), by multiplication of the \(R\) two-point means. The parity of two selected bits is obtained with **one** coherent XOR call. Prepare a control in \(|+\rangle\), conditionally write either of the two known addresses into scratch, and query with a minus-state target. Erase the known address computation and measure the control in the Hadamard basis. The result is the XOR of the replies, also when the addresses coincide. An unpaired bit takes one ordinary call. The public parity of \(|J|\) gives the sign's remaining factor. Thus at most \(\lceil R/2\rceil=\lceil(n+1)/2\rceil\) calls in this round yield a sign of unconditional mean \(H/U\), now with \(U=mQ^K\). All column, subset, and guess information can be discarded before the round ends.

For either verifier, mix the quantum sign with equal probability with the negative of a fresh classical sign of mean \(v/U\), obtained by comparing a uniform integer below the power of two \(U\) with \(v\) and using a fair sign outside the selected range. In two independent trials accept for opposite signs. The exact acceptance is
\[
                            \frac12-\frac{(H-v)^2}{8U^2}.             \tag{178}
\]
Only the first sign and fixed control need persist between these trials in the small-memory algorithm. The thresholds \(1/2,\ 1/2-1/(8U^2)\) have polynomial descriptions and separate all even and odd \(H\). At unused blank lengths the word product is the identity and every physical readout is zero, so the two sign constructions still implement (178) with \(H=0\). Handle the finitely many lengths without room for a column and the nonunary inputs directly.

### Sharp total-query bound at perfect completeness

The computable oracle in (173) can be chosen to have the following additional property. For every **perfectly complete** correct PreciseQCMA verifier, at arbitrarily large YES lengths every perfect witness has a positive-probability branch making at least
\[
                              n-O_V(\log(n+2))                           \tag{179}
\]
**total** standard XOR queries. There is no memory or round restriction. A perfectly complete classical-witness verifier on this oracle uses at most \(n+1\) total queries, all in one parallel batch. The following additional stages use the same family of physical words as (173).

Fix a query cap \(d\) with \(1\le d\le K\). Truncate a verifier with rejection when a measured branch would make its \((d+1)\)-st call. For fixed witness and all frozen bits outside the current block, write the total rejection probability as the sum of squares of moduli of its rejecting amplitudes. One coordinate specifies the complete classical measurement record, basis outcomes of any discarded registers, and a final rejecting basis vector. Fresh randomness can be generated by measured plus states. Use unnormalized amplitudes, so summing squared moduli of these refined histories gives exactly the rejection probability. In a fixed coordinate the amplitude is a sum over single computation paths. Each path, including a path halted by truncation, contains at most \(d\) oracle matrix entries. It depends on at most \(d\) raw rows. In particular the zero of the rejection probability requires vanishing of **all** amplitude coordinates.

For this witness consider the list \(a_0(X),\ldots,a_{l-1}(X)\) of the real and imaginary parts of these amplitudes for raw table \(X\), padding absent histories with zero. One real sum captures their common zeros on the entire finite input set:
\[
                     R(X)=\sum_{j=0}^{l-1} z^j a_j(X).                 \tag{180}
\]
For each input with a nonzero coordinate the expression is a nonzero polynomial in \(z\) with finitely many roots. Choose an integer outside the union of the root sets for all such inputs. There is no coefficient-size or uniformity requirement on this choice in the lower bound. If the list is empty use \(R=0\). The expression remains a sum of functions each depending on at most \(d\) raw rows. This is the amplitude combination used in the lower-bound direction of de Wolf's nondeterministic query characterization, applied separately to each witness and to rejection. [De Wolf, Theorem 2.3](https://arxiv.org/pdf/cs/0001014)

Suppose no odd table has a perfect witness for the capped computation. For a given witness, condition on the last \(K-d\) symbol rows as before. There are \(d+1\) active rows including the table row. Assign each term of \(R\) to a player missing a row on which that term does not depend. Then \(\exp(i\lambda R)\) is the product of \(d+1\) modulus-one functions of the respective players' views, for any real \(\lambda\). The [complex-valued Cauchy–Schwarz bound](#a-coefficient-free-estimate-and-the-support-cost-at-arbitrary-degree) gives
\[
            \big|\mathbb E[(-1)^H\exp(i\lambda R)]\big|
                            \ \le\ 2^{-m/2^d}.                          \tag{181}
\]
Indeed the same shifted polynomial as in (175) has \(d\) factors, with pair-collision probability at most \(d/Q\le1/2\). Each modulus-one factor missing the row being doubled is removed by Cauchy–Schwarz. Complex conjugation in the expansion leaves the real sign \((-1)^H\) unchanged. Average (181) over \([-B,B]\) and let \(B\) tend to infinity. The average of \(\exp(i\lambda R)\) is one at zero and tends to zero elsewhere; the input domain is finite. As \(R=0\) only on even inputs, its zero set has mass at most \(2^{-m/2^d}\) under the conditional distribution and hence under the original one. This argument also works for arbitrary finite coordinate lists of path sums from fixed complex local matrices, whether or not those matrices are unitary, if “perfect” is interpreted algebraically as a zero rejection vector.

A perfect witness on every even table and none on any odd table would consequently imply \(1/2\le 2^{w(n)-m/2^d}\). Choose
\[
                   d=\log_2 m-\lceil\log_2(w(n)+4)\rceil-2 .
\]
This integer satisfies \(1\le d\le K\) for all sufficiently large \(n\) for each fixed clocked candidate, and \(m/2^d\ge4(w(n)+4)\), a contradiction. In particular on every such length there is an even table with strictly positive capped rejection for **every** witness, or an odd table with zero capped rejection for **some** witness.

To obtain the same computable oracle for both assertions, alternate the original stage schedule with a second enumeration of clocked verifier and inverse-gap specifications. Use the least fresh fitting length with \(d\ge1\) for each new stage. At a stage of the second type, approximate the rejection sum of squares for all tables and capped witnesses to successively finer certified error. Stop on the first certified even table with every such sum strictly positive, or odd table with one sum strictly below \(r/2\), where \(r=2^{-p(n)}>0\) is the enumerated lower bound for NO rejection. These are open tests on finitely many real numbers. The finite result just proved ensures at least one of them is eventually certified. No test for exact vanishing is performed. Freeze through the query-length clock as above. For an actual correct verifier with perfect completeness and soundness at most \(1-r\), the odd alternative is impossible because truncation only adds rejection. On the chosen even table every perfect original witness must overflow the total-query cap on some positive-probability branch. Since \(\log_2 m\ge n-O(\log(n+2))\) and \(w(n)\) is polynomial, the repeated stages prove (179).

For the usual fixed exact gate set, every well-formed instruction has valid matrix entries. If enumerating general clocked gate approximators, one can make the additional stage search total even for incorrect programs. For each real or imaginary part of a local entry, start with \([-1,1]\). At precision step \(j\) intersect the current interval with the closed interval of radius \(2^{-j}\) around the claimed approximation at precision \(j\). If the intersection is empty, fix a previous dyadic endpoint permanently. Use a fixed default dyadic return on timeout. The resulting nested intervals specify a computable real with known error tending to zero for every program; every genuine approximation with the stated absolute error retains the true coordinate. Thus all subsequent finite path sums and sums of squares can be enclosed to any desired accuracy. For malformed nonunitary matrices the algebraic zero-set argument still ensures termination. It is only for legal verifiers that the sum of squares is interpreted as a rejection probability. This convention can be applied to both stage types. The old stages already had an unconditional empty-list stopping rule.

For the matching upper bound let \(R_0=K+1\) be the number of selected physical bit slots defined before (178), and let \(U=mQ^K\). Prepare in superposition the uniform column, all guesses, and independent fair inclusion bits for every slot. In the first branch of a balanced superposition implement the phase \((-1)^{\sum_{\ell\in J}(1-v_\ell)}\). For each slot compute its address from the column and guesses, and set its target to \(|-\rangle\) if its inclusion bit is one and to \(|+\rangle\) otherwise. The \(R_0\) XOR calls on separate registers are one parallel batch. Their joint phase is \((-1)^{\sum_{\ell\in J}v_\ell}\). Add the phase \((-1)^{|J|}\) locally and erase the computed addresses and known eigenstate preparations. The mean phase on this branch is \(H/U\) by the earlier subset calculation.

In the second branch set all oracle targets to \(|+\rangle\), and use a uniform integer \(a<U\) and an extra fair bit to implement a phase of mean \(-v/U\) for the even witness claim \(v\). Use phase \(-1\) when \(a<v\) and a balanced sign otherwise. All branch-dependent computations can be reversed without an oracle call; the known phase eigenstate in each target is preserved up to its phase. Project all initially uniform registers, including the branch bit, onto their original joint plus state, rejecting on this outcome. With clean scratch the projection amplitude is \((H-v)/(2U)\), so rejection is exactly \((H-v)^2/(4U^2)\). Use the same invalid-witness and blank-block conventions as (178). This gives perfect completeness and NO rejection at least \(1/(4U^2)\) with precisely \(R_0=n+1\) available calls. For a general completeness threshold, reaching that threshold does not force the rejecting amplitude vector to vanish. The paired-path degree in the all-gap proof is \(2d\).

### Matching the all-gap lower bound in total queries

One can choose a single computable oracle attaining **both** total-query lower bounds up to additive \(O_V(\log(n+2))\). At arbitrary thresholds the upper bound is \(\lceil(n+1)/2\rceil\) **total** XOR calls. With perfect completeness the upper bound is \(n+1\). All bounds concern the same unary word language and the quantum-witness verifier still uses a single ordinary query.

In the two alternating stage constructions use only fresh **even** primary lengths \(n\). Together with each selected word of length-\(n\) oracle bits, write an auxiliary block at the odd address length \(4n+1\). It has a designated bit for each of the following products, including repeated columns:
\[
 \begin{split}
   &[x_{ij}=z]\,[x_{ij'}=z'] &&(1\le i\le K),\\
   &Y_j(u)Y_{j'}(u') &&(0\le u,u'\le K(Q-1)).
 \end{split}                                                        \tag{182}
\]
Every bit in the first list depends on one raw symbol row \(i\). The second list depends only on the last row. At most \(m^2(KQ^2+(K(Q-1)+1)^2)\le 2^{2n}(n+2)^{O(1)}\) bits are needed. To make this block itself an identity word, store the bit \(v\) by the two adjacent permutation bytes \(a^v,a^{-v}\), as for the primary readouts. Use disjoint aligned 16-bit slots and leave other slots zero. For large \(n\) the \(2^{4n-3}\) available slots suffice. Enumerate the two lists in fixed lexicographic order using their displayed bounds; mixed-radix indexing and reading the designated one-bit position take polynomial time in \(n\). Use only primary lengths at which both blocks fit. Other odd blocks are also blank identity words.

The finite arguments hold with the two specified length blocks varying together and all other lengths fixed. Every individual oracle matrix entry still depends on at most one active row, including the paired readouts. Setting any raw row to zero in a channel completion prescribes **both** blocks afresh. The same common distribution, channel identity, and rejecting-amplitude degree therefore give (173) and (179) with precisely the same estimates. In each stage simulate with the actual paired block for the trial table. Freeze through the largest of \(4n+1\) and the original query-length clock. The next primary length exceeds that frontier. The added lookup is computable and the two finite stage searches terminate by the same proofs. A primary length with no selected word has no associated nonzero paired block. The raw readouts and both earlier upper verifiers are valid at even lengths. On odd unary lengths at least three the word always has identity product, so the classical verifiers accept directly.

Write \(U=mQ^K\). One sample of a column and its \(K\) symbol guesses as above gives \(R_0=K+1\) local bits whose product has mean \(H/U\). Take two independent such samples, including independent choices of both columns. Each slot of (182) supplies the conjunction of the corresponding two sampled bits. Their product over the \(R_0\) slots has mean \(H^2/U^2\) by independence, including the sampled events where the two column indices coincide. For **one** set of \(R_0\) supplied bits, the random-subset and two-address parity procedure preceding (178) returns a sign of mean their product using at most \(\lceil R_0/2\rceil\) coherent queries. It therefore estimates \(H^2/U^2\) in that query budget. The same procedure on the repeated tuple \(j'=j,z'=z,u'=u\) estimates \(H/U\). This last use chooses a single sample and explicitly repeats it. Both procedures query the same fixed physical address width \(4n+1\).

For an even witness claim \(v\in[0,m]\), select one of four equiprobable operations. Their signs have respective means
\[
        -H^2/U^2,\qquad vH/U^2,\qquad vH/U^2,\qquad -v^2/U^2.
\]
The first uses the negated two-sample estimator. Each middle choice multiplies the one-sample estimator by an independent classical sign of mean \(v/U\). The last uses two independent such classical signs and negates their product. All choices, subset indices and addresses for each operation can be generated before its calls. Pair the selected slots and implement the corresponding parity tests in parallel, padding with bypass plus targets if a fixed circuit uses exactly \(\lceil R_0/2\rceil\) gates. Accept on a positive final sign. Averaging gives the same probability (178) with \(U=mQ^K\), now in a single batch of at most \(\lceil(n+1)/2\rceil\) **total** calls. On an unused even primary length every queried auxiliary slot is zero, giving the required value with \(H=0\). Handle short lengths and invalid witnesses as above.

On this oracle the allowed change from perfect completeness to general precise completeness lowers the leading total-query bound from \(n\) to \(n/2\). The lower bounds hold at arbitrarily large YES lengths for each verifier and every witness reaching its completeness threshold at those lengths. The upper bounds hold on all lengths. Polynomial-size unrestricted classical-witness verifiers exist in both cases.

## The missing uniform reduction

*Moved for this submission from the supplementary `uniform-criterion.md`: its introduction and its sections "The two
languages" to "A necessary uniform circuit lower bound", verbatim, with headings one level lower. Its later sections
(exploratory) are only in that note.*

The unrestricted question has an equivalent formulation involving two fixed languages of explicit strings. This specializes the balanced leaf-language oracle criterion of Bovet–Crescenzi–Silvestri and Vereshchagin, as stated by Vollmer, Theorem 3.8. Vollmer's Theorem 3.2 supplies the permutation-word representation of PSPACE. Below we give the simulation and diagonalization for the exact classes and oracle convention used here. [Vollmer, arXiv:cs/9809115](https://arxiv.org/pdf/cs/9809115)

### The two languages

Let $G$ consist of words over the permutations of five letters whose ordered product is the identity. Encode each factor by the byte giving its zero-based rank in lexicographic order of the one-line notation. Zero encodes the identity. Decode the surplus byte values 120 through 255 as the identity also. Reject strings whose length is not a multiple of eight. Let $B$ consist of bit strings of length $2^{2t}$, for some integer $t\ge0$, that describe a $2^t$ by $2^t$ matrix in row-major order with at least one row containing strictly more ones than zeros. All other lengths are rejected.

A polylogarithmic-time bit reduction from $G$ to $B$ is a pair of fixed deterministic algorithms on random-access input $z$ of length $N$. The first computes an output length $s(z)$ in binary. The second, given an index $i<s(z)$, computes bit $i$ of that output. Both run in time $(\log(N+2))^{O(1)}$, including the cost of writing indices. In particular $s(z)\le 2^{(\log(N+2))^{O(1)}}$. Correctness means that the resulting word is in $B$ exactly when $z\in G$. There is no advice depending on $N$. Use random access with the input length given in binary. The same length can be recovered in polylogarithmic time by doubling and binary search when all out-of-range probes return an endmarker.

**Criterion.** There is a Boolean XOR oracle separating the two precise classes if and only if $G$ has no polylogarithmic-time bit reduction to $B$.

### Encoding the two relativized computations

First, an existential PP computation on $x$ has the form

$$
 \exists u\quad \Pr_v[D^O(x,u,v)=1]>\tfrac12 ,
$$

with $D$ deterministic polynomial time and the two strings of polynomially bounded fixed lengths. Sections 1–2 of [solution.md](solution.md) put every $\mathsf{NP}^{\mathsf{PP}^{O}}$ computation in this form, including adaptive outer queries. The false case can tie at $1/2$, so the strict majority condition matters. Pad the two lengths to a common $t(|x|)$, ignoring the extra bits on each side. The $D^O(x,u,v)$ are bits of a virtual square matrix of length $2^{2t}$. Querying any one bit takes polynomial time with $O$. Conversely, if the length and individually addressed bits of a virtual string are computable in polynomial time with $O$, membership in $B$ is in $\mathsf{NP}^{\mathsf{PP}^{O}}$ whenever the binary length and index have polynomially many bits. Verify the square power-of-two length, guess the row, and test its strict majority by sampling one uniform column. Any direct $O$ calls can be routed through the permitted oracle levels.

Second, let a fixed deterministic polynomial-space machine with oracle $O$ decide a total language. Sections 3–4 of [solution.md](solution.md) explain the configuration-length convention. For an explicit polynomial bound $r$ on the configuration length, acceptance can be expressed as a complete Boolean formula of depth polynomial in $|x|$ with a fixed shape at that input length and leaves computable in polynomial time with $O$ given their indices. Here are details. Add an absorbing halt and guess a final accepting configuration. Test reachability in exactly $2^r$ steps from the start. At depth $j>0$ of the reachability recursion, existentially guess an $r$-bit midpoint and universally choose which of the two half intervals to test. At $j=0$ test a single successor step. Carry the check that the original guessed final configuration is accepting into each leaf. There are $r$ recursion levels and each uses a fixed block of $r$ binary existential choices followed by one universal bit. Interpreting these as OR and AND produces the stated formula. The machine's oracle is needed only in the leaf computation.

For completeness the passage from this Boolean formula to a uniformly addressable word in $G$ can be made with the NOR gadget in the proof of Vollmer's Theorem 3.2. Both connectives have complete depth-two NOR formulas. With $N(x,y)=\neg(x\lor y)$, use $N(N(x,y),N(x,y))$ for OR and $N(N(x,x),N(y,y))$ for AND. Thus the resulting NOR tree is complete, and a path to a leaf can be decoded in polynomial time from the original sequence of quantifier types.

Use the convention that factors act in their written order, first factor first. For $0$ use the identity $I$, for $1$ use $a=(12345)$. With $b=(23)(45)$, $c=(12435)$, $d=(243)$, $e=(345)$ and $f=(152)$, the word

$$
 I\, b\, x^4\, c\, y^4\, d\,x\,e\,y\,f
$$

on $x,y\in\{I,a\}$ has product $a$ only for $(I,I)$ and product $I$ for the other three pairs. This can be checked by applying the factors to each of the five letters. Substituting a subword for $x$ or $y$ substitutes its product. Each NOR layer expands a gate to 16 equally long blocks, with the length of the previous layer. A constant block starts with its constant and has identity padding. A child block contains its previously expanded word. At the base layer pick $I$ or $a$ according to the addressed Boolean leaf. For height $H$ the word has $16^H$ factors. Read the $H$ base-16 digits of a location from the root. A child slot selects a Boolean-tree direction. A constant slot outputs its constant when the remaining digits are all zero and $I$ otherwise. The depth is polynomial, the word length is single exponential, and each digit and tree direction is available in polynomial time. This supplies a polynomial-time routine with $O$ for each byte. Append $a^{-1}$ so that the total product is $I$ exactly on acceptance. The virtual word length in binary is computable in polynomial time.

For the specified reachability tree, the NOR height is $H=2[r+r(r+1)]$, including the original final-configuration guess. The appended word has $8(16^H+1)$ bits. Even if the input-dependent output length of a subsequent bit reduction varies, its binary description has polynomial length in $|x|$. A computation can reject invalid matrix lengths before guessing a row.

### Sufficiency in both directions

If the bit reduction exists, simulate it on the virtual $G$-word of a polynomial-space computation. Each random-access bit request is answered by the preceding polynomial-time oracle routine. Polylogarithmic time in the explicit word length becomes polynomial time in $|x|$. This computes the output length and any requested bit of a virtual $B$-instance in polynomial time with $O$, so the existential majority test decides the original computation. This holds for every $O$. Theorem 1 of [solution.md](solution.md) gives equality of the precise classes for every $O$.

For the converse, suppose there is no such bit reduction. On input $1^n$, interpret the $2^n$ bits $O(y)$ with $|y|=n$, in binary index order, as a $G$-word. Reject nonunary inputs. The resulting language $L^O_G$ is in $\mathsf{PSPACE}^O$ for every $O$, by streaming the word and accumulating a permutation. Enumerate the clocked existential PP machines in the form above. Consider one, with all oracle bits of length at most $l$ already fixed. For $n>l$ allow the length-$n$ block to vary, keep the finite assignment, and set all other bits to zero.

If the candidate were correct on all block assignments at all sufficiently large $n$, it would give a uniform bit reduction to $B$. On an explicit word of length $2^n$, simulate a chosen bit $D^O(1^n,u,v)$ of the candidate's matrix. A query of length $n$ becomes one bit probe to the input. The finite assignment is hardwired, and all other queries answer zero. The matrix length and its individual bits take polynomial time in $n$, which is polylogarithmic time in the input length. For general lengths divisible by eight, pad with identity bytes to the next power of two and answer probes to the padding by zero. The empty word, invalid byte lengths and finitely many small lengths are decided directly. Output a fixed one-bit YES or NO instance for these cases. Even if the finite cutoff or hardwired prefix is enormous, it is one constant for this one algorithm. This constructs the forbidden reduction.

It follows that each candidate, after every finite assignment, has failures on arbitrarily large fresh blocks. Choose a failing block and freeze all strings through the maximum of its length and the polynomial query-length clock on that input. This protects the failure against every subsequent query in superposition as well as every classical query. The union gives one $O$ with $L^O_G\notin\mathsf{NP}^{\mathsf{PP}^{O}}$. Apply Theorem 1 again.

The unresolved lemma is the nonexistence of these two bit-index algorithms for **one particular regular language**. The oracle has disappeared from the statement of the lemma. A nonuniform circuit upper bound would permit a different unrestricted description at each length and does not furnish those algorithms. Vollmer's Corollary 3.16 deals with the entire counting hierarchy, and Corollary 3.17 has majority outside parity. They do not decide this strict-row-majority bit reduction.

### A necessary uniform circuit lower bound

A separating oracle would imply that $G$ has no constant-depth ACC family of quasipolynomial size with polylogarithmic-time direct connections. This applies to **any** proposed oracle. It gives a different implication from the nonuniform sufficient route in section 6 of the main proof. In particular it would put this DLOGTIME-uniform $\mathsf{NC}^1$ language outside DLOGTIME-uniform polynomial-size ACC. To see the upper bound for $G$, combine adjacent permutations in a balanced binary tree with identity padding. Every internal node computes the same constant finite multiplication table by a fixed bounded-fan-in Boolean circuit. A node in heap order has children at the two indices obtained by appending a bit. Byte addressing, padding and the validity of the input length can be tested using shifts and comparisons on binary indices.

Here an ACC circuit has AND, OR, NOT and gates testing divisibility of the input tally by a fixed integer $m\ge 2$. Finitely many fixed moduli can be handled by the same proof. The uniformity convention gives each gate's type, its input address when applicable, its wire predicate and a designated output, from the binary length and gate indices. All these routines take time polynomial in $\log(N+2)$ on inputs of length $N$. The index universe can be padded to a known quasipolynomial bound. We give the simulation below to make explicit the time for generating an individual term and for decoding the final integer. It is an application of the uniform Beigel–Tarui representation. Buss gives a uniform proof by relativized counting quantifiers. [Beigel–Tarui](https://link.springer.com/article/10.1007/BF01263423) · [Buss](https://link.springer.com/article/10.1007/s00153-017-0560-9)

**Reduction of $G$ assuming such a circuit.** Fix the family and an input length. Use $d$ synchronous rounds for a depth-$d$ circuit. At round zero use the literal values at inputs and zero at other gates. Keep literals fixed and recompute every other gate from the preceding round. Thus direct connection access need not compute any gate's depth. Choose a known $L=(\log(N+2))^{O(1)}$ large enough that the gate indices fit in $L$ bits and there are at most $2^L$ gate-round pairs. All integer counters and indices below have length $L^{O(1)}$.

First replace an unbounded OR by a randomized test on the set of predecessor indices carrying a one. For each of $R=32(L+1)$ trials take an independent uniformly random binary affine map from $L$ bits to $L+1$ bits. For all $1\le j\le L+1$, take the parity of the selected predecessors whose map value begins with $j$ zeros. Output the OR over these $R(L+1)$ parity bits. An AND uses the complementary test on complemented inputs. For a nonempty fixed set of size $a$, use $j=\lceil\log_2 a\rceil+1$. The number $Z$ selected has mean $\lambda=a/2^j\in[1/4,1/2]$. Two distinct indices have independent map values because the matrix and affine offset are uniform. Consequently
$$
 \Pr[Z=1]\ \ge\ \mathbb E[Z]-\mathbb E[Z(Z-1)]\ \ge\ \lambda-\lambda^2\ \ge\ 1/8 .
$$
For an empty set the predicate is exact. Use one common list of trials for the entire circuit. On a given input take a union bound for the fixed *correct* predecessor values at every gate and round. Except with probability at most $2^L(7/8)^R<1/4$, all local tests on those values agree, and induction gives the correct output. The seed length $b=R(L+1)^2$ suffices for all the matrices and offsets. The circuit value is therefore the strict majority of the output bits over all $2^b$ seeds. The remaining OR across $R(L+1)$ bits can use its exact integer polynomial $1-\prod_i(1-y_i)$ of polynomial-in-$L$ degree. Hash-selected wires are computable in polynomial time in $L$.

Each original divisibility gate is an AND of the prime-power divisibility tests in the fixed factorization of $m$. Within one original round, put the tests for each prime in a separate successive sublayer, copying previous values and original predecessors through identity wires when needed. Include the randomized parity tests in the layer for prime two, using a complement to obtain odd parity. Small Boolean combinations and complemented inputs use their exact integer polynomials. An original NOT with its predecessor specified only by the wire predicate can use $1-\sum_{i\text{ wired in}}y_i$. It has exactly one predecessor, and an individual summand is indexed without searching for that predecessor. The number of sublayers is constant, independent of $N$. Gate and wire labels consist of the original labels, seed and local slot fields. Thus these normalizations preserve polylogarithmic-time access.

We start with the integer polynomial $P$ summing all seeded output bits, and the postprocessing predicate $[P>2^{b-1}]$. At an intermediate boundary, represent $P$ by a sum of weighted monomials in the Boolean boundary wires. An index of polynomial-in-$L$ length generates a term in polynomial time in $L$, with invalid indices contributing zero. Each term lists polynomially many wire variables and a signed integer coefficient of polynomial bit length. For example, if both the index length and the coefficient bit length are at most $L^a$, take $W=2^{2L^a}$ to bound the total absolute weight. This uses the clock bounds alone. The initial sum has this representation.

For a prime-$p$ layer, a gate tests whether $p^e$ divides a tally $T$ of Boolean wire values. Each $p^e$ is constant here. In $\mathbb F_p$, the $j$-th base-$p$ digit of $T$ equals $\binom{T}{p^j}\bmod p$. Indeed the coefficient of $z^{p^j}$ in $(1+z)^T=\prod_i(1+z^{p^i})^{T_i}$ is the digit $T_j$. Thus
$$
 U(T)=\prod_{j=0}^{e-1}\left(1-\binom{T}{p^j}^{p-1}\right)
$$
is congruent modulo $p$ to the gate bit. Realize $\binom{T}{p^j}$ exactly by the sum of products over strictly increasing $p^j$-tuples of predecessor indices. This gives term access in the required time even when the wire universe is exponentially large in $L$. The exponent and tuple width depend only on $m$.

Choose an integer $k=L^{O(1)}$ with $p^k>2W$. The polynomial
$$
 E_k(t)=\sum_{h=k}^{2k-1}\binom{2k-1}{h}t^h(1-t)^{2k-1-h}
$$
takes a multiple of $p^k$ when $t=0\bmod p$ and takes the value $1\bmod p^k$ when $t=1\bmod p$. The first assertion follows termwise, and the second follows by subtracting the complementary binomial tail from $(t+(1-t))^{2k-1}$. Replace each divisibility bit by $E_k(U(T))$, using exact wire copies for the other gates of this sublayer. The resulting polynomial in the preceding layer has the same integer value as the original $P$ modulo $p^k$ on the true Boolean inputs to that preceding layer. Since $|P|\le W$, taking the centered residue recovers the original value. Prepend this operation to the postprocessing. Exact Boolean-polynomial sublayers require no modular decoding.

For the size and uniformity of one substitution, first choose the original term. For every occurrence in its list of wire variables choose a term of the corresponding replacement polynomial, concatenate the variable lists and multiply the coefficients. In $E_k$ this amounts to choosing $h$ and at most $2k-1$ factors' constituent terms. The binomial coefficients have $O(k)$ bits and can be computed exactly in polynomial time in $k$. In a product of differences such as $1-t$, a term index chooses the constant or the negated term. Fixed-length encodings require unused fields to be zero, so padding adds no multiplicity. There are polynomially many choices to generate along any single term, each of polynomial bit length in $L$. The new degree, coefficient bit length and index length are polynomial in $L$. The exponent may change at each substitution. There are a fixed number of sublayers, so all bounds remain polynomial in $L$ and can be fixed in advance from the family and the construction. The decoder applies at most that many centered reductions to polynomial-bit integers.

After reaching the actual input bits, let $g(z)$ be the integer sum thus represented. Each weighted term can be turned into unit signed terms by an extra index below its coefficient magnitude. The witness guesses a polynomial-bit integer $v$ and the bit generator checks that the decoder accepts $v$. For a passing guess use the sign test $1-(g(z)-v)^2>0$, and reject other guesses. A signed-sum representation and the fair-coin test of sections 1–2 of the main proof implement this with polynomial-in-$L$ time, randomness, and *random access* to the explicit word. Padding both strings to a common length gives the two required algorithms for $B$. Thus the assumed uniform ACC family implies $G\le_m^{\rm plt}B$, proving the necessary lower bound by contraposition. The argument supplies neither that circuit lower bound nor its sufficiency for an oracle separation.

### Consequence for P^PP (added for this submission)

Since \(\mathsf{P}^{\mathsf{PP}^{O}}\subseteq\mathsf{NP}^{\mathsf{PP}^{O}}\), a separating oracle would also satisfy
\(\mathsf{PSPACE}^{O}\not\subseteq\mathsf{P}^{\mathsf{PP}^{O}}\); the run records this in its source audit ("even a
separation from \(\mathsf{P}^{\mathsf{PP}^{O}}\) is necessary", `sources.md`). Vollmer (arXiv:cs/9809115, p. 11) writes
that his Theorem 3.15 "can be used to attack the 'nagging question' [For97] how to separate superclasses of
\(\mathsf{P}^{\mathsf{PP}}\) from PSPACE", and his Corollary 3.16 states that \(S_5\notin\) qTC⁰ iff qTC⁰ ≠ qNC¹ iff
there is an oracle separating the counting hierarchy from PSPACE. Miloschewsky and Podder (arXiv:2507.03692v3, §8)
write that at the moment the largest class with a classical oracle separation from PSPACE is
\(\mathsf{PP}^{\mathsf{PH}}\) [Green 1991]. Neither source reports an oracle separating PSPACE from
\(\mathsf{P}^{\mathsf{PP}}\). A positive answer to the open part would give one, and by the preceding section it
would also place the S₅ word problem outside polylogarithmic-time-uniform quasipolynomial-size ACC.

## 6. What is left in the full question

The missing statement is an oracle separation of $\mathsf{PSPACE}^{O}$ from $\mathsf{NP}^{\mathsf{PP}^{O}}$, or a proof of equality for every $O$. A Furst–Saxe–Sipser style sufficient route is to give a uniform polynomial-space-on-the-address-length block predicate whose truth-table function, for arbitrarily large lengths, resists every fixed quasipolynomial-size OR of integer polynomial sign tests of polylogarithmic degree and quasipolynomial coefficient absolute sum. Here the block has $N=2^{\mathrm{poly}(n)}$ bits with $\log N\ge n$, so the permissible exponents in $\log N$ are unbounded constants across machines. Sections 1, 5 and the frozen-length construction give the simulation and the quantifiers. This nonuniform circuit condition is sufficient for a separating oracle. The exact equivalence in Theorem 1 is between the relativized machine classes.

One obstacle for that particular circuit route follows from Beigel and Tarui's ACC simulation. A polynomial-size fixed-depth ACC circuit on $N$ inputs has an equivalent symmetric gate on quasipolynomially many ANDs of polylogarithmic width. Let $S(X)$ count the true ANDs. The output is the OR, over accepted totals $v$, of the integer sign tests $1-(S(X)-v)^2>0$. Expanding literals and squaring preserves polylogarithmic degree and quasipolynomial coefficient absolute sum. Thus a block predicate defeating the stated nonuniform model defeats even polynomial-size ACC circuits. For example, suppose the block has $N=2^n$ bits and its uniform predicate uses $O(n^a)$ space, for an integer $a\ge1$. Pad the explicit table and a unary length header to $M=2^{n^a+n+2}$ input bits, rejecting malformed encodings. To decide the padded language in logspace, check the length equation first, computing the exponent with saturation at $\lfloor\log_2 M\rfloor+1$. On a valid length the counters, addresses, and simulated workspace fit in $O(\log M)$. An addressed table bit can be read by scanning the input. A polynomial-size ACC family for the padded language could be converted at length $M$ by Beigel–Tarui, then restricted to the fixed header and zero padding. The resulting OR of sign tests would have size and coefficient weight $2^{n^{O(1)}}$ and degree $n^{O(1)}$, contradicting the proposed block lower bound. Thus this particular nonuniform route would exhibit a logspace language outside polynomial-size nonuniform ACC. This consequence concerns the sufficient circuit route. It does not transfer a nonuniform simulation to an arbitrary uniform oracle machine.

For example ordinary parity has sign degree equal to the number of bits, but a single guessed Hamming weight with the squared-difference test handles it. Torán's PP oracle lower bound and Green's lower bound against PP with a PH oracle place parity outside different inner-oracle models. Neither excludes the existential signed-count test here. Furst, Saxe and Sipser's AND/OR circuits do not have that test. Section 5 handles the extra witness by a cover bound, but a monomial need not miss any row once its degree reaches $k$. Even if one restricts a larger block to a varying number of rows, estimate (1) loses its force when that number greatly exceeds the logarithm of the number of columns. In fact, increasing the two dimensions of this particular generalized inner product while keeping their binary indices polynomial in $n$ cannot give the full separation. The explicit table predicate has one unbounded AND per column followed by a single parity gate. Its gate and wire predicates consist of tests on the row and column indices. For polynomial-time computable dimensions on $1^n$, the uniform ACC simulation below can take its label bound $L$ polynomial in $n$, large enough for those indices and the uniformity clock. It produces a polynomial-time signed-count verifier with an unrestricted classical witness, also when the number of rows exceeds every polynomial in $n$. The full target remains unresolved in this work.

There is also a necessary and sufficient **uniform** version. Let $G$ be the explicit permutation-word problem for $S_5$ with an identity padding byte, and let $B$ test whether some row of a square power-of-two binary matrix has a strict majority of ones. A separating oracle exists exactly when there is no deterministic polylogarithmic-time random-access procedure computing the length and each addressed bit of a many-one reduction from $G$ to $B$. The appendix gives the precise encodings and proves both implications, specializing Vollmer’s leaf-language criterion. The appendix also proves that a polylogarithmic-time-uniform quasipolynomial-size ACC circuit family for this word problem would give the reduction. Thus every separating oracle would yield a uniform circuit lower bound for a specific $\mathsf{NC}^1$ language, including constructions using many blocks or auxiliary information. [Uniform criterion and proof](uniform-criterion.md)

The [single-sample quantum word verifier](effective-oracle.md#a-single-uniform-classical-query-for-the-complete-word-problem) and the [coherent-sample classical-witness normalization](#perfect-completeness-with-nonadaptive-coherent-xor-queries) give the same remaining question with perfect completeness on both sides. [… omitted for this submission: five sentences on side results for measured query addresses and for coherent-sample spans (`classical-addresses.md` [not included]); not claimed …]

[… omitted for this submission: the run's collapsed block "Further reviewed restrictions and attempts at the unrestricted lower bound" (its Theorems 3–6 and about thirty exploratory notes, with links to notes and self-rereads that are not included); not claimed …]

Source details, the scope of the novelty search and distinctions from bounded-gap separations are in [sources.md](sources.md).

## Appendix: passages of two further run notes cited above

*Copied verbatim for this submission from the run's notes `word-degree.md` and `classical-addresses.md`, which are not
in these materials: the passages that the fixed-language proof cites by link, each under its original heading (so that
the links above resolve here). The equation numbers (3) and (5) in these passages refer to parts of `word-degree.md`
that are not reproduced; (4), (9) and (160)–(162) are reproduced. A link in these passages to a note that is not
included is marked [not included].*

### A column selected by an integer sum

*From `word-degree.md`, its section of this title (complete).*

Take $d\ge1$, $k=d+1$, and let $q$ be the smallest power of two at least $2(k-1)$. For each column $j$, the first $k-1$ players' rows contain integers $x_{ij}$ in $\{0,\ldots,q-1\}$. The last row contains bits $Y_{j,t}$ for all $0\le t\le(k-1)(q-1)$. Across $m$ columns form the bit

$$
 F=\bigoplus_{j=1}^m Y_{j,S_j},\qquad S_j=\sum_{i<k}x_{ij}.
$$

Draw all these integers and bits independently and uniformly. For $m\ge1$, $F$ is a fair bit conditional on any fixed first $k-1$ rows.

For a cylinder intersection $C$, with player $i$ seeing all rows except $i$, the repeated Cauchy–Schwarz calculation in [section 5](solution.md) gives

$$
 \big|\mathbb E[(-1)^F C]\big|
 \ \le\ \big[1-(1-1/q)^{k-1}\big]^{m/2^{k-1}}
 \ \le\ 2^{-m/2^{k-1}}.                                                \tag{4}
$$

To compute the expectation before taking the $2^{k-1}$-th root, double the first $k-1$ rows. In column $j$ the coefficient of $Y_{j,t}$ in the XOR of all $2^{k-1}$ selected entries is the coefficient of $z^t$ in

$$
 \prod_{i<k}\big(z^{x_{ij}^0}+z^{x_{ij}^1}\big)\quad\text{in }\mathbb F_2[z].
$$

An independent fair last row has sign expectation zero if any coefficient in any column is nonzero, and one otherwise. The polynomial ring is an integral domain. The column polynomial vanishes precisely when at least one pair of symbols agrees. Pairs and columns are independent. This gives the first upper bound in (4). The probability that some pair agrees is at most $(k-1)/q\le1/2$, giving the second.

### Cost in actual permutation letters

*From `word-degree.md`, the first three paragraphs of its section of this title.*

One column is a bounded-fan-in Boolean circuit of depth $O(\log(k+1))$. To verify this, set $\ell=\lceil\log_2((k-1)(q-1)+1)\rceil=O(\log(k+1))$. Pad each summand to $\ell$ bits. In parallel replace every triple of numbers by their bitwise XOR and their bitwise majority shifted left by one. Each replacement has constant depth and preserves the total modulo $2^\ell$. Pass ungrouped numbers to the next round. When $t\ge3$ numbers remain, $t-\lfloor t/3\rfloor\le4t/5$, so $O(\log(k+1))$ rounds leave at most two. A ripple adder takes depth $O(\ell)$, and the actual sum is below $2^\ell$. A binary multiplexer tree of depth $O(\ell)$ selects the indicated bit from the padded last-row table.

Unfold the circuit at the output and replace its fixed-fan-in gates by constant-depth NOR formulas. The NOR word of the [uniform criterion](uniform-criterion.md) gives an even-permutation word with product $a=(12345)$ for a one and $e$ for a zero. Its length at depth $h$ is at most $16^h$, since a gate uses at most sixteen constant or child-word slots. Every letter depends on at most one input bit. Concatenate the word with its conjugate by $(45)$ as in equation (2) of the run's note `accepting-sets.md` [not included]. The resulting product is $t=(13)(25)$ for one and $e$ for zero in the written-order convention. All letters lie in $A_5$. Thus one column takes a fixed length $L_k\le C_0(k+1)^{C_1}$, for absolute constants, including identity padding if needed.

Use $m=\lfloor(M-1)/L_k\rfloor$ columns, append $t$ and pad with identities. The word product is $e$ for $F=1$ and $t$ for $F=0$. Apply independent uniform internal shifts $g_i\mapsto h_{i-1}^{-1}g_i h_i$, with $h_0=h_M=e$. They preserve the product. For any fixed word the shifts distribute it uniformly over its product fiber by the successive solution for the $h_i$. For fixed shifts each byte bit is a function of at most one player's row.

### A coefficient-free estimate and the support cost at arbitrary degree

*From `word-degree.md`, the first three paragraphs of its section of this title.*

For an equality $R=0$ on canonical words, the weight term in (5) can be removed entirely. It suffices that $R$ be a finite real sum of functions each depending on at most $d$ letter positions. In particular a byte monomial has a support consisting of all positions supplying at least one of its bits. If the zeros are sound and have conditional density $\alpha$ on the identity fiber, then the same column parameters give
$$ \alpha\le 2^{1-m/2^d}\quad (m\ge1).                               \tag{9} $$

To verify this, use $e(t)=\exp(2\pi i t)$. For fixed internal shifts the value of $e(\theta R)$ on the embedded words is the product of $d+1$ functions of modulus one, each omitting one player's row. Assign each additive term of $R$ to a player it misses and exponentiate that player's sum. Inequality (4) applies to this complex product. In the repeated Cauchy–Schwarz argument, at step $i$ the product of copies of the $i$-th player's function is independent of row $i$ and has modulus at most one; remove it outside the conditional row-$i$ average before applying Cauchy–Schwarz to square that average. The expansion uses a complex conjugate for the new row copy. After $k-1$ steps the last player's functions are independent of the last row and disappear under the outer absolute value. All the copies of the target sign are real, so the doubled sign and its mixed-difference calculation are exactly those of (4).

The resulting correlation bound $2^{-m/2^d}$ is uniform in $\theta$. For an integer score, average over $\theta=t/q$ for $0\le t<q$ with integer $q>\max(1,\max |R|)$. For a real score, average uniformly on $[-T,T]$ and take $T\to\infty$. At every one of the finitely many inputs the average tends to the indicator of zero, by integration of a single exponential. Soundness means the target sign is fixed on those zeros. Averaging also over the internal shifts gives absolute correlation $\alpha/2$, proving (9). In particular (3) for covers of equalities requires only a quasipolynomial bound on the number of tests. Their coefficient magnitudes play no role.

### Simulating the unconditioned state

*From `classical-addresses.md`, the first four paragraphs of its section of this title (part of the proof of its memory bound (159), which is not claimed; the one-round case is what the fixed-language proof above uses).*

Fix \(n\), a classical witness, at most \(q\ge1\) polynomially many rounds, and a globally truncated verifier. It rejects a measured control branch on an attempted \((t+1)\)-st call within a round or on a boundary whose declaration has \(c+2b>s\). These decisions depend on the explicit allocation or execution record. A controlled query on a coherent superposition counts as one call. On any branch agreeing with the caps, the computation runs with its original gates and thresholds. Absorbing outcomes and harmless padding let all verifiers use the same number of rounds on a given length. At one cut, the retained state is block diagonal in the classical record. A block with \(b\) qubits has \(2^{2b}\) complex matrix entries. There are at most \(2^c\) records of length \(c\), with potentially different quantum widths. Thus at most
\[
                            J=(s+1)2^s+2                              \tag{160}
\]
ordered complex positions suffice at each cut, including two optional absorbing outcomes. A public direct sum includes all allowed labels at that cut, even if some are unreachable on the actual input. The initial state is public for the given witness. Use a final binary output so a large transient space in the first or last round incurs no extra communication.

Let \(\Phi_X\) be one round's trace-preserving quantum channel between these spaces. For each fixed source matrix, each output matrix entry is a sum of functions of at most \(2t\) rows. Expand along both amplitude paths within each measured record and sum the records, including discards and fresh random coins. Each path reads at most \(t\) entries of XOR gates. A nonzero gate entry is a bit, its complement or a constant. In the word encoding each involves at most one row. Fixed ordinary gates carry no row dependence. Conditioning choices of later operations on a measured record only changes which paths in that record are summed. Linearity extends the statement to Hermitian source matrices of arbitrary sign. For \(S\subseteq[k]\) write \(X_S\) for the same table with rows outside \(S\) set to zero. The full \(k\)-row alternating difference of a function missing any row is zero. In particular, as a linear map on the supported matrices,
\[
             \Phi_X=\sum_{S\subsetneq[k]}(-1)^{k-1-|S|}\Phi_{X_S}.  \tag{161}
\]
Each artificial completion on the right uses the same frozen outside oracle and a legitimate channel with the caps. If an input record cannot be reached from the public initial state, use the program started in that declared state with the same timeouts, defined scratch initialization and caps. This gives channels on the entire declared direct sum with the same path-degree bound.

Use \(k\) communicating players, each seeing all table rows except its own. Assign each proper subset \(S\) to the first player outside it. Initially all players know the state exactly. Given a common rounded Hermitian matrix \(A\) at a cut, a player can compute its assigned signed sum of \(\Phi_{X_S}(A)\) in (161). Local computation is unrestricted. Each trace-preserving positive map is trace-norm contractive on Hermitian inputs: decompose the input into its positive and negative parts, apply positivity and preservation of their traces, and use the triangle inequality. Thus each player's local sum has trace norm at most \(2^k\|A\|_1\). The **sum** of their unrounded contributions is exactly \(\Phi_X(A)\), also contractive. This latter fact prevents per-round error from multiplying by \(2^k\).

Let \(2^{-p}\) lower-bound the candidate gap and choose
\[
          u=p+\lceil\log_2(32qkJ)\rceil .
\]
Each player broadcasts the real and imaginary parts of its entries rounded with absolute component error at most \(2^{-u}\). Use conjugate-paired rounding so the new matrix is Hermitian. The trace-norm error of one such rounding is at most \(2J2^{-u}\) by expanding in matrix units of trace norm one. By induction the common sum is within \(2qkJ2^{-u}\le2^{-p}/16\) of the true state at every cut, and has trace norm less than two. Each local coordinate magnitude is bounded by \(2^{k+1}\), so \(u+k+4\) signed bits per real component suffice. The total deterministic communication per fixed witness is at most
\[
                      C=2qkJ(u+k+4).                                 \tag{162}
\]
The players can compare the approximated final acceptance probability with a dyadic midpoint within \(2^{-p}/8\) of the actual midpoint. This accepts every witness reaching the YES threshold and no witness at or below the NO threshold.
