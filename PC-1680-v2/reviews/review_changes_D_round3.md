# Review of the changed passages, stage D, round 3

Reviewed: the snapshot `/workspace/scratch/stage_D/solution/`, every hunk of `changes.diff`, `README_final.md`, `status_line_final.md`.
Reviewer: an agent (language model) with a fresh context, not a human. My scripts are in `/workspace/scratch/review_changes_D/`.
I read the earlier reviews only after items 1–9 were finished. I did not read `log.md` or `plan.md`.

## 1. Verdict

**PASSED AFTER MINOR FIXES.**

* I found **no error and no gap in the mathematics** of the changed passages.
* Lemma 3.4 with the new operator $\mathfrak L_u$ is correct. I re-derived it twice.
* (S5)(a) is the only statement about the contact that the Main Theorem needs. I proved it again with my own programs, from my own typing of the metric.
* **Do not call the text finished before findings 1 and 2 are repaired.** Both concern wrong or inaccurate statements outside the proof:
  * Finding 1: the shipped folder `logs/` is old. One file in it still prints the false enclosure that review C reported. So "All findings are fixed" is not yet true.
  * Finding 2: Section B says "One gap in the proof was found". Review B lists four.
* Findings 3–12 are unclear or cosmetic. None changes a statement, a constant or a step of the proof.

## 2. What was checked

**[P]** re-derived by hand. **[A]** proved by my own program (exact algebra or ball arithmetic). **[N]** checked numerically with my own code. **[R]** only read or compared.

| Item | What I did | Result |
|---|---|---|
| 1. Lemma 3.4, §3.2 | [P] everything, details in 2.1 | Correct. Lemmas 3.2, 3.3, (3.2)–(3.3), Prop. 3.5 and §3.5 are not affected |
| 2. Remark 2 of §3.3, `front.md:32` | [P] every claim | Correct |
| 3. Split of (S5) | [P] logic; [R] every use of (S5), of "$t<t_*$" and of $I$ in Parts 0–6 | No circle. The Main Theorem uses only (a). $I_N\subset(t_0,t_*)$ and the $I$ of Part 5 lie in $[t_*-\frac{0.57}{4096},t_*)$. Lemma 0.2 is set up correctly in both cases. (b) is quoted correctly from the prior package |
| 4. §5.8, the contact | [A] (i)–(iv) proved again, details in 2.2; [R] program | Digits, error bounds and explicit interval are right. The printed digits differ from my values by at most $2.5\cdot10^{-28}$ |
| 5. Part 4 | [P] | Correct (wording: finding 7) |
| 6. Part 6 | [N] onset by a different method: $t=0.84307$ on the curve (4.2 % off, excess $3.645\cdot10^{-3}$), $0.82317$ for $u=0.03$ (5.5 % off, $4.737\cdot10^{-3}$); [P] $\lambda+\nu$ increases to $11-6\sqrt3$; [R] quotations | All changed numbers and sentences are right |
| 7. Front matter | [P] "On axial"; [R] Section C against Part 2, credits against the TeX sources, Sections B, D, E, F | Correct except findings 2, 3, 6, 8–10 |
| 8. Table of symbols | [R] every entry against the text | No wrong entry |
| 9. Code | Clean copy without `*.pkl`, `logs/`, `arb/out/`: 22 of 22 passed, 84 s, exit code 0. `python -O` and `PYTHONOPTIMIZE=1` both stop with exit code 1. [R] all changed scripts | `arb/out/certify_4096.txt` agrees with my run up to timings. Every row of "Results" agrees and is rounded outward. The column "prior certificate" agrees with the prior package. The rebuilt `*.pkl` are byte-identical |
| 10. Statements about reviews | [R] all seven reports | Findings 1, 2 and 6. State of B's and C's findings in 2.3 |

### 2.1 Lemma 3.4 [P]

* **Invariant sections.** Each local expression equals $F_t$ there. On the collar this is Lemma 1.2 with $c=i$. On $O_p$ and on the end it is the change of frame $J_p$.
* **$\mathfrak L_uu=0$ on all of $\widehat M$.** $\mathfrak L^{(\alpha)}_uu=\mathfrak a[\widehat\nabla^2u]+\mathfrak b(p,u,\widehat\nabla u)-\mathfrak b(p,0,0)=F_t(u)=0$, with $\mathfrak b(p,0,0)=0$ because $\mathbb E(g_t;g_t)=0$. The extra term vanishes because $\mathcal L_{\partial_\tau}u=0$. Also $\mathfrak L_0=\widehat W_2$.
* **Symbol.** It is $\chi_{\mathcal H}(\widehat g_t+u)^{-1}(\xi,\xi)+\sum_{\alpha\ne\mathcal H}\chi_\alpha g^{-1}(\hat\xi_\alpha,\hat\xi_\alpha)+(1-\chi_{\mathcal H})\xi_\tau^2$. It is scalar. Its real part is positive for all real $\xi\ne0$, also for $\xi=\xi_\tau d\tau$, on the collar, on the interior sets and on the end.
* **Coefficients.** Order 2 is smooth in $(p,u)$. Orders 1 and 0 are smooth in $(p,u,\widehat\nabla u)$. None contains $\widehat\nabla^2u$.
* **Bootstrap.** The product count $(m'-|\alpha|)+(|\alpha|-1)=m'-1\ge4>\frac52$ is right. The scaled equation on the annuli has bounded coefficients.
* **Uniformity in $t$.** A cover works for nearby $t$, so finitely many covers suffice. $\mathfrak F_t$ may change with the cover. This does no harm, because $F_t$ on invariant sections does not.

### 2.2 Own proof of (S5)(a) [A]

I built the numerator of $P$ as an exact polynomial from the functions in hep-th/0612005. No code of the author was imported. Only the four numbers that define $D$ were copied from `arb/interior.py:10`. Afterwards I compared: it is the author's $\mathsf P$ up to a factor $2$ and a power of $u$.

* (i) Krawczyk test on the full box of radii $10^{-4},10^{-4},10^{-5}$: passed. A second test on the box of radius $9.9\cdot10^{-27}$ around the printed digits: passed.
* (ii), (iii): proved for my polynomial on the sets named in the text. This is what the argument of §5.8 needs.
* (iv): proved for all $t\in T_0$ on the rectangle outside $D$, up to the axes, the horizon and infinity (1188 boxes).
* The positive factor between $P$ and the polynomial is exact: $(x-y)^2/(2\,G(x)\,|G(y)|\,H(x,y))$. $H>0$ is proved by a polynomial with 374 coefficients, none negative.
* Beyond the need of the theorem: $P_t>0$ at all free points for $0.002\le t\le t_*-\frac{0.57}{4096}$, and for $t_*<t<1$ one has $P_t<0$ at a free point within $10^{-26}$ of $z_*$.

Limit: my programs also use Arb through python-flint.

### 2.3 Are the findings of reviews B and C dealt with?

| Finding | State in the snapshot |
|---|---|
| B: G1 (credit to [AKW]) | Yes: `front.md:80, 120`, `part1_B4.md:118, 258` |
| B: G2 ((S5) imported) | Yes: §5.8, `part1_B4.md:51–54` |
| B: G3 (interval in Lemma 0.2) | Yes: `part1_B4.md:78` |
| B: G4 (definition of $\mathfrak L_u$) | Yes: `part3_nonlinear.md:26–30, 53–59` |
| B: C1–C4 | Yes: `part3_nonlinear.md:51`; `front.md:77`; `part4_geometry.md:35, 56`; `front.md:34` |
| C: 1 | Yes. A side remark of it still applies to `front.md:58` (finding 10) |
| C: 2 and 3 (false enclosure, old log) | **Only in part**: right in the text, in the code and in `arb/out/`, not in `logs/` (finding 1) |
| C: 4–12, 14–16 | Yes, each one compared with the text or the code |
| C: 13 (reused data) | Yes in `front.md:77`; the short list in Part 5 was not updated (finding 5) |

These statements about earlier reviews are exact: the two verdicts and the sentence on review C in `front.md:52`, the numbers in `front.md:54`, the 14 values of $t$ in `part2_j0.md:128`, and the test description in `part5_N4096.md:195`.

## 3. Findings

### Errors (outside the proof)

**1. The shipped folder `logs/` comes from an older version of the programs.**

> `solution/logs/arb_certify_4096.txt:5`: "first contact enclosed; … t_* = 0.945850540797048463206139 +- 1e-25"

> `front.md:86`: "logs in `solution/logs/`"

> `status_line_final.md:1`: "All findings are fixed."

*Why.* The enclosure is false: the true value differs by $2.47\cdot10^{-25}$. This is finding 2 of review C, and the old log was its finding 3. Line 6 of the same file still says "this is the t_* of (S5)", and the line for (iii) is missing. Three more logs lack the newer checks: `verify_check_durkee_orbit.txt`, `verify_verify_cht_rank.txt`, `verify_verify_seed_horizon.txt`. The diff was made with `-x logs`, so it does not show this.
*Repair.* Run `python3 run_all.py` once in the final folder and ship the new `logs/`. Or do not ship `logs/`.

**2. Section B understates what review B found.**

> `front.md:52`: "One gap in the proof was found, the incomplete definition of the operator $\mathfrak L_u$ in Lemma 3.4 (review B, G4)."

*Why.* Review B has a section "Gaps that need an argument or a citation" with four entries. G2 is mentioned two sentences later, but not as a gap. G1 and G3 are not mentioned at all. G3 concerns the proof: "continuity in t between *fixed* spaces, which Part 3 needs, is not set up for N = 4096." Round 1 had also found gaps, among them one in the first proof of Lemma 3.4.
*Repair.* "Review B lists four gaps: the missing credit to [AKW] (G1), the import of (S5) from the prior package (G2), the interval of Lemma 0.2 for $N=4096$ (G3) and the incomplete definition of $\mathfrak L_u$ in Lemma 3.4 (G4). They are closed in Section G, §5.8, §0.2 and §§3.2–3.3." In `README_final.md:26` add: "Review B listed four gaps; all are closed."

### Gaps in the proof

None found.

### Unclear

**3. "Orbit space" has two meanings.**

> `front.md:15`: "for $t=t_*$ this fails, over exactly one point of the orbit space"

> `front.md:58`: "the stationary equations live on a three-dimensional orbit space"

*Why.* The first sentence is true for the 2-dimensional rectangle (`part1_B4.md:39`). In the 3-dimensional orbit space of $T,Z$, the one that matters for the theorem, the condition fails on a circle.
*Repair.* "…this fails, over exactly one point $(x_*,j_*)$ of the $(x,j)$-rectangle, that is, on one orbit of $T,\partial_\phi,\partial_\psi$."

**4. The list of uses of (S5)(b) is not complete.**

> `part1_B4.md:54`: "We use (b) only for the parameters $t$ outside $[t_*-\frac{0.57}{4096},t_*]$ in the statements of Theorems 1.3, 1.6, 1.7 and of Propositions 1.4, 1.5."

*Why.* `part6_durkee.md:84–85` ("on our curve the effect starts at $t=t_*$") and the general remark in `front.md:59` use (b) too. The proof does not.
*Repair.* Add: "and in remarks that call $t_*$ the first such parameter (Section C, Part 6); these are not part of the proof."

**5. Part 5 names fewer reused data than Section D.**

> `part5_N4096.md:11`: "From the prior package only *data* are taken: a constant frame, a constant $15\times15$ matrix $\mathsf L$ and two trial polynomials."

*Why.* `front.md:77` and `README_final.md:28` also name the centre and size of $D$ and the weights $w_i$. The values $\alpha=(0.78,0.90)$, $\gamma=0.17$, $\eta=0.14$ are also those of the prior package. Nothing is assumed about them, so this is only a question of a complete list.
*Repair.* "…: the centre, the size and the constant frame of $D$, the weights $w_i$, the parameters $\alpha_i,\gamma,\eta$, a constant matrix $\mathsf L$ and two trial polynomials."

**6. Two entries of the column "Independent check" can be read as more than was done.**

> `front.md:41`: "review C, with an own proof by a different method"

> `front.md:46`: "with an own implementation of all quantities"

*Why.* Review C writes: "The contact itself is taken from (i)." The reviewer of Part 5 writes: "I did not write a second rigorous (interval) implementation."
*Repair.* Line 41: "review C (own proof by a different method, given (i)); review D (own proof of (i)–(iv))". Line 46: "with an own floating-point implementation of all quantities".

### Cosmetic

**7.** `part4_geometry.md:35`: "with $\delta_0$ so small that $\mathrm{Re}\,\widehat g>0$ on it"; line 56: "$\mathsf a$ is bounded below there". A lower bound, and a smallness condition on $u$ that is uniform on the collar, need positivity on the closure. *Repair:* "on its closure".

**8.** `front.md:120`: "New here are: the filling for stationary rings, with a complex metric". This is probably too strong. Complex sections of rotating black holes that are regular at the horizon are used in black hole thermodynamics (Gibbons–Hawking 1977; Brown–Martinez–York 1991). I say this from memory and could not open these papers. [AKW] and [HKW] only say that a *real* Euclidean continuation is missing in the stationary case. *Repair:* "New here, as far as we know, are: the use of a complex metric on the filled manifold for an elliptic problem, …". In the same item write that [HKW] solve the equation *numerically*.

**9.** `front.md:15`: "((S5) in Part 0, proved in §5.8)". Only (a) is proved there. *Repair:* "(S5)(a)".

**10.** `front.md:58`: "It is positive exactly where $T$ and $Z$ span a timelike plane." At the ring centre $Z=0$, so there is no plane, but the symbol is positive. *Repair:* "where some combination $T+bZ$ is timelike".

**11.** `arb/contact.py:1`: "Enclosure of the first null contact". The program does not prove "first". *Repair:* delete the word.

**12.** `front.md:104` and `part5_N4096.md:197` cite `arb/out/certify_4096.txt`. `run_all.py` does not write this file, so it can become old again. *Repair:* cite `logs/arb_certify_4096.txt`, or let `run_all.py` copy it.

## 4. What was not checked

* The unchanged mathematics: Part 2, Theorem 1.8, §4.3 and the certificates (C2)–(C8). I read these parts and ran the programs. I did not review them.
* (S5)(b) for $0<t<0.002$: not proved by me. The sources are the prior package and review C. The Main Theorem does not use it.
* The proof of Result A in the prior package. I compared its statement and read parts of its text.
* The onset values in Part 6 are numerical, in the text and in my check.
* The correctness of FLINT, Arb, python-flint, SymPy and Python.
* Literature outside the local source files. I had no network access. Finding 8 rests on memory.
* The findings of review A and of the four round-1 reviews: I read the reports and looked only at the points that touch the changed passages. Review A states that all round-1 findings are answered.

## Appendix

**Sentences for the placeholders that would be accurate** once findings 1 and 2 are repaired:

* Table, Lemma 3.4: "review D".
* Section B and README: "A fourth reviewer, D (`review_changes_D_round3.md`), read the passages changed after reviews B and C, re-derived Lemma 3.4 with the present definition of $\mathfrak L_u$, and proved (S5)(a) again with own programs in ball arithmetic; verdict: passed after minor fixes."

**Scripts** (`/workspace/scratch/review_changes_D/`):

| Script | Purpose |
|---|---|
| `own_metric.py`, `own_contact.py`, `own_krawczyk.py` | metric typed from the source; Newton with 110 digits; interval test of the printed digits |
| `own_poly_contact.py`, `own_poly_exterior.py`, `own_poly_signs.py`, `own_poly_b.py` | own proof of (i)–(iv) and of (S5)(b) for $t\ge0.002$; output in `own_poly_output.txt` |
| `own_poly_vs_metric.py`, `own_poly_compare.py` | polynomial against the full metric ($7\cdot10^{-38}$) and against the author's $\mathsf P$ |
| `own_sign.py`, `own_durkee.py` | sampled sign of $P_t$; onset of trapped geodesics |
| `run/`, `run_all_output.txt` | clean copies and output of the full run |
