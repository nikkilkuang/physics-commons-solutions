# Referee report M3: new passages of part M, integration into the document, literature statements

Start: 2026-12-31 20:23 UTC. Object: `scratch/n25/frozen_M3` (ROOT; unchanged). Own programs and logs: `scratch/n25/ref_M3/my/`, `…/run/out/`. "Own" = written by me, without the author's code unless said.

## Verdict: correct after minor fixes

Theorem M (c), M.7, the new argument in M.2 Step 5 and the new form of M.6 are correct, and they prove exactly what is stated. I tried to break them by hand, with rigorous reruns and with own programs for every one of the 236 cases (g, n). One sentence in the README claims more than is proved (a1). The rest is wording and bookkeeping.

| item | decision |
|---|---|
| Theorem M (c), first sentence; M.7; `thmM_members.py` | correct; certificates valid, identification complete, `thmM_orders.py` used correctly with the other backgrounds |
| Theorem M (c), second sentence | follows from Theorem F, part 1 (b) (𝓡 is a reflection with 𝗌=+1), and F.6 for rings in global AdS5 |
| M.2 Step 5 (residual gauge transformation; n=1) | correct; also confirmed numerically |
| M.6, and (b) with Z_n defined as a set | correct; exactly what is proved |
| corrections asked for by M1 and M2 | all made, correctly; one new slip in the reproduction part (b1) |
| section 0, B, F.5, F.7, G.1, H.1, status.json, novelty.md | agree with what is proved; wording in F.5 and M.1 (b3) |
| other parts | two "not covered" passages (K.8, G.5) are out of date because of part M (b2) |
| README.md | one wrong sentence (a1), one passage out of date (b4) |
| new literature statements | correct, as far as sources are available; equal charges with S²: confirmed, no supersymmetric throat |
| reproduction of part M | sample run from a fresh copy; all numbers as in the text |

## (a) Must fix

1. **README.md, line 61 ("Limitations")**: "They cover the parameter interval 0.277<|Λ|Γ(0)<0.354 of the zero-dipole horizons at |λ|=1". This is not proved, and numerically it is false: |Λ|Γ(0) does not determine the horizon. The author's own scan (`numN_scan.txt`, N.6) has, for |λ|=1, between 4 and 8 reflection symmetric zero-dipole horizons for each of |Λ|Γ(0)=0.28, 0.29, …, 0.35, and only one of them lies on the curve N_g. I converged two with |Λ|Γ(0)=0.32 with an own solver: ∫₀¹dx/√Q=3.5533 (Theorem B2) and 5.3755 (Φ*=−0.36261, F(0)=1.60573, Γ,F,θ>0). Theorems B2 and M say nothing about the second one.
   *Correction:* "They concern one curve of zero-dipole horizons at |λ|=1, on which |Λ|Γ(0) runs from 0.277 to 0.354 (Theorem B2: four points of it; Theorem M: all but countably many points); numerically there are other zero-dipole horizons with the same values of |Λ|Γ(0) (N.6), about which they say nothing. Every Λ<0 follows by scaling."

## (b) Should fix

1. **`solution/parts/99_reproduce.md`, line 5** (and `solution.md`): "`thmM_*.py` (except `thmM_equations.py` and `thmM_tests.py`)". `thmM_tests.py` does need python-flint: it imports `thmM_large_n` and `thmM_ball` (with `flint` blocked it stops with ModuleNotFoundError). *Correction:* "`thmM_*.py` (except `thmM_equations.py`)"; in `code/README_codes.md`, line 47, "(double precision)" → "(double precision; needs python-flint)".
2. **Two passages that part M makes out of date.**
   (i) `solution/parts/K_magnetic_rings.md`, line 270 (end of K.8, "Not covered"): "(or another near-horizon geometry excluded in parts F, G, H)" → "(or another near-horizon geometry excluded in parts F, G, H, M)".
   (ii) `solution/parts/G_families.md`, line 238 (end of G.5, "What part G does not cover", (a)): after "For |λ|<1 they are treated in part H, where the exponents are followed from a limit in which all of them are integers." add "For |λ|=1 a curve of them is treated in part M; there a complex value of the parameter takes the place of the member with known exponents."
3. **Same reason as (a1), two places in the document.**
   (i) `F_global_rings.md`, line 228 (F.5): "n≤59 for |Λ|Γ(0)=0.28, 0.30, 0.32, 0.35 at |λ|=1 (Theorem M (c))" → "n≤59 for the four horizons of Theorem B2 (Theorem M (c))".
   (ii) M.1, "Not covered" (2): after "for example the one without reflection symmetry in N.6 (numerical)" add "and further reflection symmetric ones with the same values of g (scan in N.6, numerical; we do not know whether they lie on a continuation of the curve)".
4. **README.md, line 35 ("Reproduction")**: "Most commands take less than a minute, some several minutes; those of part N … about an hour" is out of date (`thmM_members.py 14 1 59` alone takes 45 minutes, `discs` 13). *Correction:* "Most commands take less than a minute, some up to a quarter of an hour; those of part M (`thmM_*.py`) take together about 80 minutes with 14 processes, those of part N (`numN_*.py`) about an hour with 9 processes."

## (c) Suggestions

* M.7: "but with a precision of 10⁻⁶⁰, because at real g the influence of this uncertainty … grows exponentially with n". It grows exponentially at g_c, too, but faster at real g. Test with the box 10⁻³⁰ at g=0.30: the largest radius grows like e^{1.07n} (e^{0.80n} at g_c), n=50 is still decided, n=55 and 59 are not. So the smaller box is needed; write "grows faster with n than at g_c". (The docstring of `thmM_members.py` says exp(1.5 n).)
* M.1/M.8: two more exceptional values, found by M1 and confirmed here: n=1 at g≈0.30070 (close to the member g=0.30, where the exponent is 0.99795) and n=2 at g≈0.33997.
* Theorem M (c), second sentence: the mode belongs to N_g, not to the ring. Clearer: "So if one of these geometries is the near-horizon geometry of a regular extremal ring, …, then it has an odd mode of some order n≥60 that is not a gauge mode."
* Section 0, "Relation to the sources": "their throats need unequal magnetic charges and do not exist in the minimal theory" stands next to the remark that BTZ×S² does exist there. Write "their supersymmetric throats".
* Section 0, "Numerical only": add the exceptional values in M.1/M.8. Section 0, "Where to start": Theorem K uses "none of the parts G, H, J" → "G, H, J, M".
* `99_reproduce.md`, line 35: part M ends with CERTIFIED, IDENTIFIED or EXCLUDED, not only True / OK / PASS / PROVED.
* status.json: the placeholder TO BE FILLED AFTER THE RERUN is still there (known to the author).

## What I checked, and how

**1. Theorem M (c), M.7, `thmM_members.py`.** Read line by line together with `thmM_ball.py`, `thmM_orders.py` and `inside`/`values` of `thmM_family.py`: precision (320 bits, set before the import), radii (certificate with those of `thmM_ball.py`, orders with the smaller ones, set again in every process), box, Taylor orders for each range of n, the series passed on by fork, identification with the box of the disc that contains g, n=1 without Hx(1). No error.
*Rigorous reruns:* g=0.28, n=50, 51; g=0.30, n=1–4, 57; g=0.35, n=45, 46, 49 (with the most delicate order for each of these g): certificates, distances, ‖1−BM‖, singular values and radii agree with the author's outputs in all printed digits. The outputs contain all 4×59 orders, max ‖1−BM‖=1.3·10⁻⁸ (text: ≤2·10⁻⁸).
*Own background and linearisation:* collocation in x² (digits of Theorem B2 to 3·10⁻¹⁵); own linearisation of the 15+5 five-dimensional equations at five points: its row space is that of (M5) and the two constraints (rank 12, distance ≤3·10⁻¹²) for all four g and n=1, 2, 5, 33.
*Own matching matrices* (same pieces and scaling, own background, own solution of the initial value problems; coefficients of (M5) from `thmM_matrices.py`): the ratio smallest/largest singular value agrees with the printed one within its two digits in **all 236 cases**.
*Own exponents* (quadratic eigenvalue problem, two resolutions, 642 to 733 exponents up to 59.5 for each g). At g=0.30 and 0.35 those next to 1,…,5 are the numbers of F.5; at g=0.30 the 50 in (0.4,5.6) that are neither residual gauge nor constraint violating agree with `thmF_modes.py`. No integer n≤59 is an exponent except the tilt. The nearest ones are 49.000061 (g=0.35), 30.99981 and 57.00031 (g=0.30), 50.00027 (g=0.32), 21.99934 (g=0.28); the same orders have the smallest singular values in the author's outputs (for g=0.28: 51, 22, 31).
*Control:* `thmM_members.py` at the numerically exceptional g=0.31847497 (M.8): for n=1, 2, 3 the ratio of the singular values is 1.6·10⁻⁴, 2.4·10⁻¹², 2.6·10⁻⁵ and ‖1−BM‖=2·10⁻¹¹, 3·10⁻⁴, 4·10⁻¹¹; so the program sees the exceptional order (and still decides, because g is exceptional only to 8 digits).

**2. M.2 Step 5, M.6.** By hand: (M2) with f₁=f₂=0; β̂ odd and ξ̂ even about the pole if cos(nχ₁)=0, so V∈𝒱⁰; V odd; the form (M4) of 𝓛_V(g_N,A_N) with Hx=B0=0, Wt=ξ̂; hence cos(nχ₁)≠0 if 𝒰_n(g)=0, and for n=1 if 𝒰₁(g)∩{Hx(1)=0}=0; class of X−c𝖦(φ²) and (G3); λ=−1. M.6: rank argument, identity theorem along the chains, nine conditions for n=1, Z_n contained in the zeros of one determinant. Numerically: the residual gauge transformation solves (M5) and both constraints for n=1, 2, 3.7 at g=0.30, 0.35 (residual ≤5·10⁻¹²); all predicted values (m+½)π/χ₁<59.5 are exponents (74, 70, 67, 65 for the four g).
(M10) in floating point: at g_c all exponents found (real part up to 53) except the tilt have |Im n|/Re n≥0.043. M.8: exponents 2.000000001 at g=0.31847497 and 2.99999995 at g=0.29443111; the solutions satisfy the constraints and P=2𝖭 at the pole, so they are modes; the statement on conjugate harmonic functions holds to 10⁻¹¹.
**3. Changes since M1/M2.** All diffs read; the row Γ(0)=0.33 of F.5 belongs to the curve, as F.5 now says (own continuation from 0.32 and 0.35); every item of both reports compared with the present text and programs. Unchanged parts are identical to the versions refereed before; `solution.md` is the concatenation of the parts.
**4. Agreement of the summaries.** Section 0, B, F.1, F.5–F.7, G.1, G.2, H.1–H.3, N.3 (in part), N.6, 99_reproduce, README.md, status.json, novelty.md, README_codes.md read; the other parts searched for passages that part M makes out of date. Everywhere except in (a1) it is clear that rings in global AdS5 are not settled in general, that there may be exceptional members, that only n≤59 is excluded for the four horizons, and that locally AdS5 ends are not covered by Theorem M. The number of reports (29 with this one) is right.
**5. Literature.** arXiv:1302.4451: a₁+a₂+a₃=−κ, κ=1 for S²; from the explicit formulas a throat AdS3×S² exists if and only if two of the a_I are positive, so not for a_I=−1/3. arXiv:1909.08000: domain walls between AdS5 and a fibration of BTZ over a sphere, three charges with sum −1. arXiv:2608.11299: thermal, hyperbolic Σ, numerical; extremal limit only for the supersymmetric solutions; the footnote on non-integer powers is there. arXiv:2608.22509: abstract as described.
**6. Reproduction** (fresh copy): `thmM_equations.py` red, lin (all 500 entries), pole, gen (same matrices); `thmM_ball.py` (same JSON); `thmM_family.py` glue, link, members (4 instead of 12 processes), two discs recomputed (same numbers); `thmM_orders.py` n=1, 2, 58, 59; `thmM_large_n.py` (all bounds below the table in M.5); `thmM_tests.py` energy, exponents; `thmF_modes.py near zd` for g=0.29443111, 0.30, 0.31847497, 0.35; `python -O` is refused. All as in the text.

## What I did not check

The other 226 rigorous orders of `thmM_members.py` (only my floating-point values and the author's outputs); the certificate at g=0.32 in `thmM_members.py`; 35 of the 37 discs; the energy estimate M.5 beyond a reading and the rerun (M1, M2); arXiv:2108.02355 and 1812.08285 (no source available offline; the text says that only the abstracts were read); the proofs of the other parts; the Arb library.

End: Thu Dec 31 21:19:51 UTC 2026
