> **Header note (added for the submission).** This is the run's plan with checklist, unchanged below the line, as it was
> when the run ended (2027-01-02, 01:44 UTC). It records intermediate states and routes that were not needed; the
> submitted claim is stated in `README.md`. Folders of the run that it names, among them `archive/`, `sources/`, the
> top-level `independent/` (the working folder of the second proof, whose programs and results are in
> `solution/independent/`), the staging copies `next/` and `next_rev/` and the reviewers' working folders
> `reviews/scratch_*/`, and the files `solution/novelty.md` and `submission_notes.md`, are not included (`EDITS.md`,
> section 6).

---

# Plan — PC-2878, action minimality of the retrograde lift

## Target statement (exact)
For every mu in (0,1) (mass of the primary the component surrounds; both components are covered because mu is arbitrary),
every C > C_L1(mu) (E < L1(mu), C=-2E): let L = S^3 be the Levi-Civita regularised component with lambda=(w.dz - z.dw)/2 and B
the lift of the retrograde orbit. Then every closed Reeb orbit gamma != B (symmetric or not, also multiply covered)
satisfies action(gamma) > lk(gamma,B) * action(B) >= action(B). So the minimum is attained exactly by B; CZ(B)=3 is
arXiv:2612.30195 Theorem C = Theorem 6.1 (cited; solution.md section 9 has a short second derivation).

## Decision (from numerics, see log.md): POSITIVE side
max over sampled orbits of (winding rate about B)*T_B/(2 pi) = rotation of B in the page framing < 1 everywhere
(1 - that = 0.16..0.22 at the critical energy, about 16/k^3 for large k).

## Mechanism (fixed)
Notation of 2612.30195 §2-3: kappa=mu^(1/3), c=1-mu, Gamma=k^2/4-4/k, u=w/(kappa z)+ik, W=kappa z u, X=(4 kappa)^{-1}X_K.
phi = arg W_* - beta S,  S=Re(conj(Z) w^) (so XS=2 X^2 R), beta = 2/k^2, omega <= 2 pi/T_B (scaled action).
Inequality to prove on L \ B:   `F := omega*Lambda - X arg W_* + beta*XS > 0`,   Lambda=lambda(X).
Then `2 pi lk(gamma,B) = int X phi < omega*T_gamma`, i.e. T_gamma > lk(gamma,B) T_B.
W_* = W for |u|>=0.6k, = Z (u-u_B(theta)) for |u|<=0.3k, glued between. Second inequality G := X phi > 0 (gives lk>=1 without citing a surface of section, and index 3).
Numerical margin of `F/(omega*Lambda)` for beta=2/k^2: >= 0.08 at the critical energy (worst: Hill), about `0.7*16/k^3` for large k.

## Checklist (items 1-37 done)
 1. [done]  numerics: T_B, rotation of B, winding rates, LP for the coboundary, margin for beta=2/k^2 (solution/code/num, archive/code_v1_v2/num).
 2. [done]  novelty note solution/novelty.md (13 arXiv queries at 02:49 UTC; repeated with 8 more at 04:26-04:52 UTC; newest listing 2026-12-30). To be repeated if the final claim is made after 2027-01-01 01:00 UTC (next listing).
 3. [done, refereed]  closed forms of F and of G=X phi (outer, (q,p_phi,v), inner with difference quotients); exact check by sympy: algebra.py + algebra_extra.py (58 checks, all OK; 23 mutations detected).
 4. [done, refereed]  bound for T_B from lambda=R(k-u2)ds-(1/2)R du1 on L: T_B<=(8 pi/k)(1+24/k^6), certified by inner.cpp.
 5. [done, audited]  enclosure of u_B for all (mu,C): route (a), symmetric shooting in the rotating frame + intermediate value theorem. (b),(c) not needed.
 6. [done, audited: 40/40 slabs]  outer region |u|>=0.3k: route (a), interval subdivision in (D,p,k sqrt R,phi,psi).
 7. [done, refereed and audited]  neck: route (a), Lemma 5 q>=theta*y; used inside outer.cpp. (b),(c) not needed.
 8. [done, audited: 100/100 slabs]  inner region |u|<=0.3k and gluing 0.3k<=|u|<=0.6k: route (a), difference quotients as means of derivatives.
 9. [done]  (a) second implementation written from solution.md only: proves Theorem 4 on the whole parameter domain (solution/independent, reviews/2026-12-31_independent_verification.md); audit of the interval code: sound (reviews/2026-12-31_code_audit.md), nine issues fixed;
            (c) random-point inclusion tests: 0 violations. Route (b) not needed.
10. [done]  M1: validated integrator checked on 40 orbits (solution/data/enclosures_B.txt); action map on 84 parameter points (solution/data/actionmap_all.txt).
11. [done]  write-up: final text and README; all issues of the three reviews answered; complete run of the final sources (solution/data/outer.log, inner.log); results table filled; clean copy builds and passes reproduce.sh quick.
12. [done 06:10 UTC, 31 Dec]  last fresh-context review of the final files: no gap found (reviews/2026-12-31_final_review.md); two corrections required.
13. [done 06:28 UTC]  corrections R1 (thread limit in scan1.py), R2 (credits to arXiv:2612.30195, see solution.md section 11) and the optional points; proof programs and logs unchanged.
14. [done 06:55 UTC]  fresh-context check of these corrections (reviews/2026-12-31_corrections_check.md): proof, scripts, table, PDF/HTML fine; the credits were still incomplete; completed (table in solution.md section 11), every row compared with the cited lines of the paper.
15. [done 06:55 UTC]  claim upgraded to "full solution".
16. [done 12:05 UTC]  robustness and credits after the claim (no change of proof, programs or claim): complete runs with GCC 14.3.0, with checks for undefined behaviour and indices, and without optimisation: same logs byte for byte (archive/ubcheck/);
    second proof in the same builds: no box unproved; two related accepted Commons results named in solution.md section 11; fresh-context check of these additions (reviews/2026-12-31_additions_check.md), its corrections done.
17. [done 12:14 UTC]  second complete reading of the final text by the author with all formulas of sections 1-9 derived again by hand, the index formula compared with its source, numbers of sections 8-10 compared with the stored files, formulas of sections 3, 5, 6 checked numerically by a new script (archive/staging/second_reading/): no error found.
18. [done 13:23 UTC]  test of the package as a stranger would use it (new virtual environment with only the packages named in README, empty home directory): every command gives the expected result, except that the table scripts hung (96 threads per process on this machine, limit of 4096); fixed in three scripts, proof programs, logs and text unchanged.
19. [done 15:04 UTC]  second proof usable without AVX-512: solution/independent/portable/immintrin.h replaces the instructions, the programs are unchanged; compared with the hardware on 200 million operand triples per operation and in complete runs (solution/independent/results/portable.txt). Both proofs compile for ARM64.
20. [done 06:13 UTC, 1 Jan]  literature search repeated after the arXiv announcement of 2027-01-01 01:00 UTC, the last one before the deadline (the next one is on 2027-01-04): 21 old and 4 new queries, citing papers in Semantic Scholar, Physics Commons issues (solution/novelty.md, third check; sources/search3/). Nothing found that decides the question; one journal article could not be opened (title only, about convexity).
21. [done 18:00 UTC, 31 Dec]  test of (0.1) by integrals over the energy surface (solution.md section 10, code/num/volume_check.py; numerical, not part of the proof); fresh-context check of all additions since 12:03 UTC (reviews/2026-12-31_additions2_check.md), its corrections done; all commands of README repeated with the final files in a new environment.
22. [done 10:21 UTC, 1 Jan; started 06:21 UTC; time box 8 h]  third verification of Theorem 4 (computer part: (E), (T), (O), (I), (A) on the whole parameter box with all limits) that a human can read: one Python file, interval arithmetic from the public library Arb (python-flint) only. Reason: both existing proofs use interval arithmetic written in this run.
    Routes: (a) first-order forms c + sum g_i e_i with Arb balls, boxes of 4 variables and a loop over psi (outer region), Picard steps of section 7 with forms in (D,p) (orbit), boxes in (t,chi) for 32 cells of s (inner region); (b) plain Arb balls with the subdivision of the C++ programs (slower, about 400 million evaluations); (c) Arb only for a sample of parameter slabs, stated as a test and not as a proof.
    Then: test against direct evaluation from the Hamiltonian, planted errors, fresh-context audit of the program against the text. The claim does not depend on this item.
    Result: `solution/code/arb/theorem4.py`, one file, plain balls (route (b) with far fewer boxes; route (a) was not needed), all parameters proved in 4 to 7 min with 14 processes (`solution/data/arb.log`).
    Three changes of method, derived in §12 of `solution.md`: y as a variable of its own in the neck criterion, closed form for the quadrupole part of the tide in §7, derivatives integrated along rays in §8.
    Reviews: audit of the program (`reviews/2027-01-01_arb_audit.md`, no unsound step), check of the changes and of §12 (`2027-01-01_arb_changes_check.md`), last check (`2027-01-01_last_check.md`; also the records of the GCC runs and of the last literature search). Released 10:15 UTC.
23. [done 12:03 UTC, 1 Jan; started 10:26 UTC; time box 4 h]  complete second reading of the final text, and hand derivations of all identities. Reason: the last review of the whole text was on 31 Dec, 06:10 UTC (later reviews covered only changes), and the task asks for the full derivation, but (3.1)-(3.4), (5.1)-(5.9), (6.1), (6.2), (7.1), (7.3) are only stated as checked by computer algebra.
    (a) derive every formula and every step of §§1-4, 5, 6 (Lemma 5, neck), 7, 9 again by hand; (b) write the derivations down as §13 of `solution.md`, check their intermediate formulas with sympy; (c) fresh-context referee for the complete text with the task statement next to it; (d) corrections, release.
    The theorem, the programs and the claim do not change.
    Result: second reading by the author: no error; §13 written; complete review by a fresh-context agent (`reviews/2027-01-01_complete_review.md`): no gap, no error, ten findings (missing explanations, wording), all carried out; the changes checked by one more agent (`2027-01-01_corrections2_check.md`): no error in the mathematics. Released 11:58 UTC.
24. [done 12:58 UTC, 1 Jan; started 12:04 UTC; time box 3 h]  last test of the released package as a whole: (a) every command of `README.md` with the final files in a new virtual environment with an empty home directory (so far this was done in parts on two days, before the last files were added); (b) all pages of the final PDF looked at; (c) search for entries on PC-2878 in the Physics Commons repeated.
    The theorem, the programs and the claim do not change.
    Result: (a) all 20 commands with status 0 and the expected result, 12:04-12:49 UTC (`archive/package_test/`); (b) all 16 pages in order; (c) no entry on PC-2878 (`solution/novelty.md`, `sources/search4/`).
25. [done 14:08 UTC, 1 Jan; started 12:59 UTC; time box 3 h]  relation to the sources: systematic comparison of every formula and argument of the final text, including the new §§12, 13, with arXiv:2612.30195 (and arXiv:2407.19159). Reason: the last check found a missing credit (the argument for L > 0), and (12.2) uses Fourier modes that §3.6 of that paper estimates. The same fresh-context agent also checks the small changes made after `reviews/2027-01-01_corrections2_check.md`, which no reviewer has seen.
    The theorem, the programs and the claim do not change.
    Result: `reviews/2027-01-01_credits_check.md`: all quoted places right, but the credits incomplete and two sentences of §11 wrong (formulas for X phi and the correction term called new; both are in arXiv:2612.30195). The comparison with the action (right inequality in (0.1), omega, coefficient 2/k^2, bound (T)) is in none of the sources. All 13 findings compared with the sources and carried out; new passages checked by another agent (`2027-01-01_credits2_check.md`), its points carried out.
    One more unread work named for a person: the thesis of C. Joung (2025). Released 14:08 UTC.
26. [done 14:32 UTC, 1 Jan; started 14:11 UTC; time box 2 h]  no unreviewed passage left: (a) a short summary at the top of `solution/novelty.md` (until now a long record in order of time); (b) one sentence of context in §11 on the theorem about orbits of least action on convex hypersurfaces (arXiv:2412.01777), which an earlier report suggested;
    (c) a fresh-context agent checks everything that was changed after `2027-01-01_credits2_check.md` was written: last corrections in §§7, 8, 10, 11, `novelty.md`, the new first part of `README.md`, `status.json`.
    The theorem, the programs and the claim do not change.
    Result: `reviews/2027-01-01_credits3_check.md`: no formula changed, result, claim and statements on what is new right in all four files; six points of wording, all carried out. arXiv:1010.2140 opened (it was cited without having been opened): the statements of Lemma 1(a) and the argument of Lemma 5 are also there, credits added. The works that are named but not opened now have a list of their own. Released 14:32 UTC.
27. [done 15:12 UTC, 1 Jan; started 14:34 UTC; time box 3 h]  cold reading of the released text by the author: every line of `solution/solution.md`, §§0-9, 12, 13, each step derived again by hand or with new short calculations (not with the existing test programs). Purpose: a real gap, if there is one, must be found before a person reads the proof.
    Result: no gap and no error in the mathematics or in `theorem4.py`; 63 formulas typed again and tested at 840 points (31 of them against the Hamiltonian, the others against each other or against numerical derivatives; corrected in item 28), the third proof repeated with 100 bits with the same numbers of boxes (`archive/cold_read/`). Found on the way: of most queries in the literature check only the titles from 2024-06 on had been read. Closed with eight more queries; the limit mu -> 1 was known in essence (arXiv:1201.2032, arXiv:1510.07248), nothing for 0<mu<1. Credits in §§0, 11, record in `novelty.md`. Released 15:11 UTC.
    The theorem, the programs and the claim do not change unless a gap is found.
28. [done 16:58 UTC, 1 Jan; started 15:14 UTC; time box 1.5 h, exceeded by 14 min]  no unreviewed passage left: a fresh-context agent checks everything that was changed after `reviews/2027-01-01_credits3_check.md` was written (credits to arXiv:1010.2140, 1201.2032, 1510.07248, 2005.12046, 1804.03844; the remark on the rotating Kepler limit in §11; the item on the last reading in §10; the new record in `novelty.md`; README; `status.json`; the scripts in `archive/cold_read/`) against the sources.
    (a) [done 15:40 UTC] report `reviews/2027-01-01_credits4_check.md`: no false credit, no error in the mathematics; seven points on wording and omissions, carried out in the draft `next_rev/`.
    (b) [done 15:43 UTC] found on the way: the numerical action map was tested for the first time against the known closed orbits of the rotating Kepler problem. Two weaknesses: the scan missed four orbits near mu = 1, and with more starts the program also returned orbits around the other primary. Corrected, map made again; B is the lowest everywhere (`log.md`, 15:55 UTC).
    (c) [done 16:58 UTC] report `reviews/2027-01-01_actionmap_check.md`: no error in the mathematics, no false credit; its own orbit search at all 84 points (for lk = 1 without symmetry) finds no closed orbit with action <= lk*action(B). The corrected table was still cut after nine lines (14 orbits missing at two points, all above 1.79 times the action of B), and my comparison script was too weak; both corrected, table made again, identical with the reviewer's. Released 16:58 UTC.
    The theorem, the proof programs and the claim do not change.
29. [done 20:27 UTC, 1 Jan; started 17:05 UTC; time box 3 h, exceeded by 22 min]  parts that no reviewer has covered, found by comparing the "not checked" sections of all 17 reports:
    (a) the source of the programs of the second proof (`solution/independent/`: `rnd.hpp`, `model.hpp`, `orbit.hpp`, `outer.*`, `inner.*`) was read only by the agent that wrote it; the final review ran and tested it, the complete review only skimmed it. -> audit by a fresh-context agent.
    (b) the text as it is now was not read from start to end by a fresh agent (the complete review of 1 Jan saw the version before its own ten corrections and before the changes of sections 10, 11, 13; these were checked one by one). -> one reading by another fresh-context agent, as a referee, with the task statement.
    (c) search for entries on PC-2878 in the Physics Commons repeated; (d) `archive/cold_read/theorem4_prec.py` run once more after the change of a path.
    Stopping rule: the text is changed only if something is wrong, missing or misleading; suggestions of style are not carried out. The claim does not depend on this item, unless a gap is found.
    Results: (a) [done 18:10 UTC] `reviews/2027-01-01_second_proof_audit.md`: no error that leaves a hole; two tests were missing (the bound of |u_B'| in (E) followed only from a printed number; the last line of the output did not say whether all jobs were finished). Both are conditions in the programs now; same boxes, same margins.
    (b) [done 18:10 UTC] `reviews/2027-01-01_referee_final_text.md`: no gap; one false sentence in §0 on the literature (uniqueness of the retrograde orbit without the condition "embedded"), not used in the proof, corrected.
    (c) [done 17:08 UTC] same 158 entries as at noon, none on PC-2878. (d) [done 17:14 UTC] same result lines as before.
    (e) [done 19:27 UTC] a fresh-context agent checked the changes: `reviews/2027-01-01_second_audit_changes_check.md`: the new test of completeness was still too coarse, seven inexact wordings; all carried out, all runs repeated. Released 19:39 UTC.
    (f) [done 20:27 UTC] all commands of `README.md` with the released files in new virtual environments (`archive/package_test/`): 20 of 20 with status 0 and the expected result.
    (g) [done 19:44 UTC] every sentence of §§0 and 11 about the literature compared again with the sources by the author: no further wrong sentence (`log.md`, 19:43 UTC).
    Obstruction note: none of this touches the proof; the time box of 3 h was exceeded because the checker's correction of the completeness test made a second complete run necessary.
30. [done 20:36 UTC, 1 Jan; started 20:29 UTC; time box 2 h]  two checks of the deliverables that were never made systematically:
    (a) every number in `solution/solution.md` (and the numbers in `README.md`, `status.json`) traced to the file or command that gives it; numbers of the hand-written part (constants in the lemmas and in §§4-9, 12) recomputed. The rules ask for code and data that reproduce every number.
    (b) the statements of §11 about the two Commons solutions (PC-1147, PC-5945) and the table of §11 compared again with the sources (left out in item 29 (g)).
    Stopping rule: the text is changed only if a number is wrong or cannot be traced, or a statement is wrong. The claim does not depend on this item, unless a gap is found.
    Result: all numbers agree with their sources; the statements about the two Commons solutions are right; every row of the table of §11 agrees with the TeX source of arXiv:2612.30195 (numbers of statements and equations counted again). Nothing was changed.

31. [done 20:49 UTC, 1 Jan; started 20:41 UTC; time box 2 h]  the package as the person who submits it and the reviewers will meet it. The submission rules are in the public repository of the Commons (read today, copies in `sources/commons_form/`): an issue with a link to a public GitHub repository.
    (a) display on GitHub: with GitHub's open-source Markdown parser (cmark-gfm) 118 of the 1436 formulas of `solution.md` are damaged if the parser runs before the formulas are typeset (`\,` becomes a comma, the braces of `\{ \}` vanish, pairs of `*` in `W_*` become italics), among them Theorem 1 and the definition of phi. Replace these commands by equivalent ones that the parser leaves alone.
        Tests: the backward replacement gives the old file; PDF source and HTML unchanged apart from the TeX annotations; all formulas intact after the parser; all formulas accepted by MathJax, if it can be run here.
    (b) notes for the person who submits: what to publish and what not, draft of the fields of the form, what the form asks to confirm (every reference opened), which sentences have to be updated after the check by a person.
    (c) found on the way (list of all agent calls of this run): the reviews, the audits and the second proof are the work of 20 agents of the same language model as the author; the text says only "other AI agents". Say so in `solution.md`, `README.md`, `status.json`.
    Stopping rule: apart from (c) no change of statement, wording, formulas or programs. The claim does not depend on this item.
    Result: (a) done, all tests passed (0 of 1439 formulas damaged, displayed formulas the same; `archive/github_display/`), released 20:49 UTC; (b) `submission_notes.md`; (c) said in the three files.

32. [done; started 20:57 UTC, 1 Jan; released 23:52 UTC, 1 Jan; time box was 00:30 UTC, 2 Jan]  the computer part (Theorem 4) without special packages. Reason: the newest reviews in the Commons (read today, `sources/search8/`) show that reviewers run Python programs that work at once and skip what needs python-flint ("No module named 'flint'") or a C++ compiler ("not recompiled"); all three proofs of Theorem 4 need one of the two.
    (a) one Python file that needs only numpy: the formulas and the three changes of solution.md section 12 as in `code/arb/theorem4.py`, interval arithmetic on arrays with every result widened outwards, own sine, cosine and cube root. Aim: a few minutes on one core.
    (b) tests as for the third proof: enclosures against values computed from the Hamiltonian at random points, planted errors; the accepted boxes fill the domain.
    (c) audit by an agent with a fresh context; report in `reviews/`.
    (d) release with a short item in solution.md section 10 and in README.
    Result: `solution/code/numpy_only/theorem4_numpy.py` (831 lines) proves Theorem 4 with numpy alone, in 3 to 4 min with 4 processes: (O) 3,083,982 boxes, (E), (T), (I), (A) 488 + 108 boxes. Audit: `reviews/2027-01-01_numpy_program_audit.md` (no error, no gap); changes after it: `reviews/2027-01-01_numpy_changes_check.md` (no error; the tests and sentences that it asked for were added at 23:22-23:28 UTC, only comments of the program changed after it). The two devices that are not in the third proof are derived in solution.md section 12 (iv), (v).
    What failed on the way: interval evaluation of (5.2), (5.3) without derivatives (not finished after 330,000 boxes on one small part of (D, p)); bounds that hold only on L used at the midpoint of a box (unsound, found by reading before the first complete run, repaired); the check of the orbit with the whole interval of alpha for the signs of f (does not close for p >= 0.19; the signs are now checked at the two end points).
    Stopping rule: it goes into `solution/` only if (a)-(c) are finished and passed by 00:30 UTC; otherwise it stays in `archive/` with a note. The other programs and the proof are not touched; the claim does not depend on this item (if it finds a contradiction, that is looked into first).

33. [done 00:10 UTC, 2 Jan; started 23:58 UTC, 1 Jan; time box was 01:10 UTC]  last check of the release of 23:52 UTC. Nothing of the proof is touched.
    (a) the numpy program with an older and a newer version of Python than 3.12 (the newest versions start processes in another way): complete runs must give PROVED with the same numbers of boxes. If one fails: correct the program only if the cause is clear and harmless, otherwise name the versions that work.
    (b) read the sentences of solution.md section 12 (iv), (v) and section 10 that were changed after the last independent check once more against the program.
    Result: (a) PROVED with the same numbers of boxes with Python 3.11.18 and 3.15.3; the third proof and the exact algebra checks also run with Python 3.15.3 (`archive/python_versions/`, one paragraph in README). (b) nothing to correct.
    Stopping rule: what is not finished by 01:10 UTC is left out and said in log.md.

34. [done 01:03 UTC, 2 Jan; started 00:16 UTC; time box was 01:30 UTC]  acceptance test of the release of 23:52 UTC as it is: all commands of README in new virtual environments (script `archive/package_test/package_test.sh`), because the last complete test (19:40-20:27 UTC) was made before `numpy_only/` was added and a comment in `reproduce.sh` was changed. Nothing in `solution/` is touched unless a command fails. Result: 21 of 21 commands with status 0 and the expected output; logs of the first proof byte-identical, logs of the third and fourth identical apart from the times, tables reproduced, HTML version byte-identical.
35. [done 2 Jan, 00:22-00:24 UTC]  identities of sections 1, 3, 5-7 of the text computed again from the Hamiltonian with a new script (60 digits, 1500 random points; 25 planted errors found), because in the last reading (00:11 UTC) they were only read: `archive/identities_again/`. No difference.
36. [done 01:25 UTC, 2 Jan, but not with its aim (another model); started 01:07 UTC; time box was 01:40 UTC]  reading by another language model. Reason: all reviewers until now were the same model as the author (named as a limitation in README and solution.md). Two agents of the model Claude Sonnet with fresh contexts, which see neither the earlier reports nor log and plan: (a) the hand-written deduction, `solution.md` sections 0-9; (b) `solution/code/arb/theorem4.py` against the text. Reports (renamed): `reviews/2027-01-02_text_review.md`, `reviews/2027-01-02_arb_program_audit.md`. An objection is checked by the author; if it is right and cannot be repaired before the deadline, the claim is downgraded. **Failed as to its aim (01:17 UTC):** in this environment the name "sonnet" leads to Opus 5.6, the model of the author (stated by both agents, confirmed by the recorded model names). So these are two more readings by the same model; a reading by another model or by a person is still missing. Result of the two readings: no error, no gap; three remarks on wording, carried out in the release of 01:25 UTC; three remarks on the style of the third program, which stays unchanged.
37. [done 01:43 UTC, 2 Jan; started 01:29 UTC]  random tests of the two Python proof programs with seeds not used before. Third program: 0 violations. Fourth: a flaw of the test script (0/0 in its own formula for the critical energy at D = 0, so that it stopped for 2 of 13 new seeds), corrected and released; no violation; the proof programs are unchanged.

## Region decomposition (fixed)
 Parameters: (D,p) in [0,1]x[0,1/4], p=1/k, D=1-d_1 (called dbar in old files); contains all 0<mu<1, C>C_L1 and the limits k=infinity, mu->0, mu->1, C->C_L1.
 Phase space: (O) |u|>=0.3k with W=Zu [program outer.cpp; direct form or neck criterion]; (I) |u|<=0.3k with W_g=Z(u-u_B), blow-up of B included;
 (A) annulus 0.3k<=|u|<=0.6k where both must beat the cost of the cut-off [program inner.cpp].

## Limits
 k->infinity: F/(8/k^2) = 1/2 + x Y sin(psi)(4-x^2)/64 + O(k^-3), x=k sqrt R, >= 3/8 at k=infinity: analytic in 1/k, no separate argument.
 mu->0 (Hill): all functions analytic in kappa. mu->1: c=O(D^3), tide -> 0 on L.
 E->L1: item 7.   Neighbourhood of B: item 8 (blow-up).

## Obstruction notes
 - arg W alone (beta=0) violates the inequality near collision already for Kepler (value exactly k/4 at collision, both signs nearby).
 - arg(w+2iZ/L_osc) (exact Kepler angle) fails only near B because it is not centred at B for mu<1.
 - worst-direction bound |Im(H/u)|<=H_*/|u| is too lossy near L1 (fails for k<1.4 k_c), so 6(b) cannot cover the critical energies.
