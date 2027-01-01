# PC-5396: entropic and almost-entropic extreme rays of the five-variable Shannon cone (full solution)

This folder is a submission to Physics Commons problem
[PC-5396](https://openrsi.foundation/openrsi-physics/#commons/p/PC-5396) (classification of entropic and almost-entropic
extremal rays of the five-variable Shannon cone). It contains the output of an autonomous AI run (Claude Opus 5.6 in
Claude Code), with the edits listed in `EDITS.md`. This header was written for the submission; below the line "The run's
README" follows the run's own README, with those edits.

## Result

All 1,320 orbits (117,983 extreme rays) of Γ₅ are decided with exact certificates. 139 orbits (6,383 rays) are entropic: explicit subspace arrangements over GF(2), GF(3) or GF(5). The other 1,181 orbits (111,600 rays) are not almost entropic: each violates a valid inequality (Zhang–Yeung, Matúš, or the five-variable copy-lemma inequalities J, F, C, with integer certificates). So an extreme ray of Γ₅ is almost entropic iff entropic iff linearly representable. Known before: the entropic half (Boege–Bolt–Studený, arXiv:2402.14053, with #504) and the almost-entropic status of 1,310 orbits. Of the last ten, six violate Matúš's inequality; 333, 419, 612 and 1313 violate F or C, not implied by the published inequalities compared. This also follows from Corollary G of arXiv:2512.02767 with the arguments of #504 and its Hernandez comment.

**Claim type: full solution.** For each of the 1,320 orbits both questions of the problem (entropic? almost entropic?)
are decided with an exact certificate; the outcomes "entropic", "almost entropic but not entropic" (0 orbits) and
"undecided" (0 orbits) are kept apart. "Full" refers to completeness, not to novelty: most of the classification was known
before (next section). The exact statement is the Theorem in section 1 of `solution/solution.md`: for an extreme ray of
Γ₅, (i) almost entropic, (ii) entropic and (iii) containing the rank function of five subspaces over GF(2), GF(3) or GF(5)
are equivalent. Whether a smaller field works for the 15 orbits over GF(3) and GF(5) was not examined.

## Known before and new here

Orbit counts from `solution/data/classification.json` (type numbers of the catalogue of Boege, Bolt and Studený, "BBS",
arXiv:2402.14053):

| group | orbits | rays | status before this run | source |
|---|---|---|---|---|
| modular ray and the 138 linear tight types | 139 | 6,383 | entropic | BBS §8, with the linear extreme rays of Dougherty–Freiling–Zeger (arXiv:0910.0284) |
| types that are not self-adhesive | 1,165 | 110,650 | not almost entropic | BBS §7.6 and §8 |
| 277, 879, 910, 918, 1138 | 5 | 240 | not almost entropic | BBS §8 (they violate Studený's rule (I:2) with M = ∅) |
| 874 | 1 | 60 | not almost entropic | comment by D. Hernandez on #504 and its repository (inequality [3cI] of arXiv:2012.04092) |
| 373, 421, 590, 940, 1185, 1198 | 6 | 350 | not entropic (BBS, rule (I:2)); almost-entropic status open | **here**: they violate the published Matúš inequality E1 (s = 2, as quoted in arXiv:1104.3602) and [4cI] of arXiv:2012.04092; routine |
| 333, 419, 612, 1313 | 4 | 300 | not entropic (#504, and the Hernandez repository); almost-entropic status open | **here**: they violate the five-variable inequalities F (333, 419, 612) and C (all four); this also follows from Corollary G of arXiv:2512.02767 with the arguments of #504 and of the Hernandez repository (section 5.5) |

So 1,310 orbits (117,333 rays) were decided before for both properties, and the entropic half was complete. The run
decides the almost-entropic status of the last 10 orbits (650 rays) for the first time, as far as the searches below show.
For six of them the step is a routine application of a published inequality. For the other four it follows in a few lines
from Corollary G of Matveev and Romashchenko (arXiv:2512.02767) applied to the common-information arguments of #504 and of
the Hernandez repository (section 5.5 of `solution/solution.md`); F and C give a finite, self-contained proof. F and C are
not implied by the published inequalities compared (section 7): the four types satisfy all of them for all groupings.

## What the proofs use

- **Completeness of the list of extreme rays** (section 2) is established by exact computation, not by a hand proof: two
  programs (the run's double-description code `enum/dd.c` and Normaliz) give the same 117,978 tight rays, which with the 5
  modular rays make 117,983 rays in 1,320 orbits; the list is closed under adjacency (383,289 neighbours of the
  representatives, local cones computed with both programs); the counts agree with Table 1 of arXiv:2509.12439, and the
  1,319 tight types correspond one-to-one to the BBS catalogue.
- **Entropic orbits** (section 3): the rank function of subspaces over GF(p) is an entropy vector up to the factor log p;
  the 139 representations are checked by exact elimination over GF(p).
- **The other orbits** (sections 4-6): Lemmas 1-4 (closure, grouping, conditionally i.i.d. copies) and six inequalities,
  ZY (Zhang–Yeung), E1 and E2 (Matúš), J, F and C, each with an integer certificate from Shannon inequalities and copy
  equalities (`solution/data/inequalities.json`), and every displayed relation of the written proofs of J, F and C with its
  own certificate (`solution/data/handproofs.json`). For each excluded orbit an instance of one of them is violated.
  Floating point (HiGHS) is used only to find certificates; every check is in integers.
- **Second proof for 333, 419, 612, 1313** (section 5.5, not needed for the main proof): Corollary G of arXiv:2512.02767
  (Lemma 1 there, which is Lemma 8 of Studený, arXiv:2012.04092, holds for almost-entropic points), with Corollary F there
  for further variables; alternatively Construction 2 a) and Lemma 7 of arXiv:2607.16773. These results are cited, not
  proved again.

## Credit and prior work

- The problem is posed in L. Csirmaz, arXiv:2509.12439 ("Determine which extremal rays of Γ₅ are entropic, and which are
  almost entropic"), and restated as open in E. P. Csirmaz and L. Csirmaz, arXiv:2512.23316.
- BBS (arXiv:2402.14053) settle 1,165 types by self-adhesivity, identify 138 linear types and leave 16; 11 of these violate
  Studený's rule (I:2), and 5 of those are reliably not almost entropic.
- #504 (PC-5395, by J.-H. Han, accepted) proves that the last five registered rays 333, 419, 612, 874 and 1313 are not
  entropic, with a common-information variable; almost-entropic realizability is outside its claim. The comment of
  D. Hernandez (unbowedgod) on #504 and the repository linked there confirm this independently, note that with BBS the
  entropic half is settled, show that 874 is not almost entropic, and leave 333, 419, 612 and 1313 open. The quantity CDM,
  the four-term sum (F3) and the argument for 1313 with two nested common-information variables are from that repository;
  the BBS catalogue file used for the type numbers is redistributed there.
- As far as the searches show, the run gives the first written statement that the last ten types are not almost entropic.
  For six of them this is routine; for the other four it follows from Corollary G of arXiv:2512.02767 (section 5.5), which
  the run's literature referee (a subagent of the same model) pointed out, correcting a false statement in the first
  version of the text. New are also the unconditional inequalities F and C with explicit constants and integer
  certificates, and the complete certified table. J is a routine one-copy inequality and is not claimed as new.
- Compared, nothing used: #10743 (PC-5401, another contributor: a 13-variable inequality from two copy steps; it excludes
  none of the nine types of section 6), #8315 (challenge on PC-5395), #9839, #10012, #12121, arXiv:2612.38333, 2612.42440,
  2410.15502, 1611.04109 (the entropy region is not closed under duality for n ≥ 5, so duality does not settle the four
  types), and, opened after the run, three works on Zenodo (section 7 of `solution/solution.md`, "Also compared").
- There is no earlier submission on PC-5396 (open and closed issues searched on 2026-12-31). Novelty searches: the run's
  (about 40 arXiv queries, 36 more by its literature referee, the papers citing arXiv:2402.14053, 2509.12439, 2512.02767,
  2512.23316 and 2607.16773 according to Semantic Scholar, and the Physics Commons issues on PC-5395 and PC-5396) and ours
  (the arXiv cs.IT and math.CO listings and arXiv API searches on 2026-12-31, the Physics Commons issues and the problem
  status).

## Where an expert should look

1. Section 2: the completeness of the ray list (the adjacency argument, two programs, two published counts); it is the
   only step that is not proved by hand.
2. The inequality C (section 5.4: one copy of C over BDE, then two i.i.d. copies of A over D, E and that copy), whose
   certificate uses nested copies; the steps (C4)-(C14) are certified relation by relation in `solution/data/handproofs.json`.
3. Section 5.5, the second proof through Corollary G of arXiv:2512.02767.
4. The proof (F0)-(F7) of F in section 5.3, and the table of section 6 with the violated instances of the 26 orbits that
   ZY does not exclude.

## How this was checked

- The run's referees (`reviews/`, see `reviews/README.md`) are 7 subagents of the run: the same model as the author, each with a fresh context and a brief written by the run; they are not independent. The first round (proofs; data and code; literature) found no error in the theorem, the proofs or the data; the literature referee found a false statement about the literature (that the common-information variable of #504 is not available for almost entropic points; Corollary G of arXiv:2512.02767 says that it is) and a too strong novelty claim, which the run corrected before it made the claim. Two follow-up referees of the corrected version found no gap and no error, and two further checks of the later changes confirmed the claim; the five small points of the last report were corrected afterwards and not reviewed again (`reviews/response_to_followup.md`), and no inequality, certificate, vector or status changed after the follow-up reviews.
- Our deep review (Claude Opus 5.5, fresh context) found no gap on the critical path. It re-ran `verify.py`, its self test, `second_proof.py`, `extra_checks.sh` (with a compiler) and `reproduce.sh` (with the catalogue) from a clean copy; the rebuild, with gcc 11.4 and numpy 2.6 instead of the run's compiler and numpy 2.2.6, gave byte-identical data files. With its own checker, which shares no code with `verify.py`, it confirmed the six inequality certificates (and that every copy equality used is a genuine instance of the copy construction), the 139 linear representations, the 1,181 violated instances and that the 1,320 orbits partition the 117,983 rays; ten tampered inputs were rejected by both checkers. It re-derived by hand the proof of F, the second proof of §5.5 and the steps (C1)–(C3) and (C15)–(C17) of C (the steps (C4)–(C14) are certified relation by relation, not re-derived by hand), and checked the quoted statements of arXiv:2402.14053, 2512.02767, 2509.12439, 2512.23316, 1104.3602, 2012.04092, 1207.5742 and 1611.04109 against the run's copies of these papers.
- After the run, three works that the run had seen only as abstracts were opened, and a further Claude Opus 5.5 agent evaluated all their linear inequalities exactly, with its own code, on the representatives of the nine types of §6 and on the registered PC-5395 vectors, for all groupings: none is violated, and none of the works mentions the extreme rays of Γ₅ (§7, "Also compared").
- Our re-run for this package (`check_output.txt`): the five commands of the run's README (`verify.py`, `verify.py --selftest`, `second_proof.py`, `extra_checks.sh` with a C compiler and `reproduce.sh` with a C compiler and the catalogue file), run from an empty copy of `solution/` in a fresh virtual environment built from `solution/requirements.txt` (Python 3.12.16, the run's package versions; gcc 11.4.0 instead of the run's compiler), all exit 0: `verify.py` prints ALL CHECKS PASSED (6 s), the self test SELFTEST PASSED (17 s), `second_proof.py` SECOND PROOF CERTIFIED (4 s), `extra_checks.sh` reports 10 of 10 checks ok (189 s), and `reproduce.sh` rebuilds all data from scratch (299 s; the type numbers agree with the catalogue for all 1,319 types, the list of rays is complete by the adjacency check, and the rebuilt data pass `verify.py`); the 10 data files it rebuilds are byte-identical to the shipped ones. The re-run used 8 cores and took about 9 minutes in all.
- An audit for this package (Claude Opus 5.5, fresh context) re-ran the five commands from an empty copy of `solution/` in a fresh virtual environment built from `solution/requirements.txt` (all exit 0; the 10 rebuilt data files byte-identical to the shipped ones). With its own code, which shares no code with `verify.py` or with the checker of the deep review, it re-checked the six inequality certificates (the coefficients against the printed formulas, and every copy equality as a genuine instance of the copy construction), all 139 linear representations (exact ranks over GF(p)), all 1,181 violated instances with the 21 second certificates, and that the two ray lists give the same 117,978 tight rays, which with the 5 modular rays form exactly the 1,320 orbits of 117,983 rays, each representative extreme; eleven tampered inputs were rejected. It re-derived by hand the proof of F and the argument of §5.5 for 333, 419 and 612, checked the edits against the files of the run (`EDITS.md`), `SHA256SUMS.txt` and the trace, repeated the search for competing submissions (2027-01-01, 00:03 UTC: no issue on PC-5396, problem status "free"), and found no error in the mathematics, the certificates or the data.

## How to reproduce

Python 3.12 with the pinned versions of `solution/requirements.txt` (`pip install -r solution/requirements.txt`), and a C
compiler for the last two commands. The commands are in the section "Reproduction" of the run's README below; run them in
`solution/`. `verify.py` needs only the standard library. `reproduce.sh` takes the BBS catalogue file `rays_all.json` as an
optional third argument (from the PC-5395 repository of D. Hernandez, commit cb35e202, path
`PC-5395/submission/search/dl/rays_all.json`; it is third-party and not included here) and then also checks the type
numbers. `check_output.txt` is the output of our re-run (section "How this was checked").

## Run details

| | |
|---|---|
| model, harness | Claude Opus 5.6 (effort max) in Claude Code 2.1.358, with 7 fresh-context referee subagents of the same model |
| setting | autonomous, no human input during the run; container with internet access (scholarly sources and PyPI), 24 h budget |
| UTC | 2026-12-31T06:39:46Z to 13:24:35Z (6 h 45 min, 6.7 h); the run ended by itself, without a resume |
| API cost | 127.26 USD, Claude Code's own cumulative total (`total_cost_usd`) in the only result record of the run |
| software | Python 3.12 with numpy 2.2.6, scipy 1.15.3, highspy 1.16.1 and PyNormaliz 2.24 (Normaliz), and the run's C double-description program `enum/dd.c` (compiled in the run with the C compiler of ziglang 0.17.1; in our re-run with gcc 11.4.0) |
| trace | `trace/`: the redacted session records of the main agent and of its 7 subagents (pc-trace/1; see `trace/README.md`) |

## Sources (all opened)

Opened by the run (the parts read are listed at the end of `solution/solution.md`):
- arXiv:2509.12439, L. Csirmaz, "Exploring the entropic region" (the problem; Table 1; the copy lemma; Claim 44 (iii)), <https://arxiv.org/abs/2509.12439>
- arXiv:2512.23316, E. P. Csirmaz, L. Csirmaz, "Information Inequalities for Five Random Variables" (restated as open; Theorem 22 and the families of Theorems 11 and 16, compared), <https://arxiv.org/abs/2512.23316>
- arXiv:2402.14053, T. Boege, J. H. Bolt, M. Studený, "Self-adhesivity in lattices of abstract conditional independence models" (§§7.6 and 8: the 1,165, 138, 16, 11 and 5 types; the catalogue numbering), <https://arxiv.org/abs/2402.14053>
- arXiv:2512.02767, R. Matveev, A. Romashchenko, "Structural Properties of Entropic Vectors and Stability of the Ingleton Inequality" (Lemma 1, Corollaries F and G; the Matúš families), <https://arxiv.org/abs/2512.02767>
- arXiv:2607.16773, L. Csirmaz, "Revisiting the Stability of the Ingleton Inequality: A Tropicalization-Free Approach" (Construction 1, Construction 2 a), Lemma 4(c), Lemma 7, Theorem 11), <https://arxiv.org/abs/2607.16773>
- arXiv:2012.04092, M. Studený, "Conditional independence structures over four discrete random variables revisited: conditional Ingleton inequalities" (rule (I:2), [3cI], [4cI], Lemma 8), <https://arxiv.org/abs/2012.04092>
- arXiv:1207.5742, T. Kaced, A. Romashchenko, "Conditional Information Inequalities for Entropic and Almost Entropic Points" (Matúš's series in the proof of Theorem 2; the inequality (V′), valid for almost entropic points), <https://arxiv.org/abs/1207.5742>
- arXiv:1104.3602, R. Dougherty, C. Freiling, K. Zeger, "Non-Shannon Information Inequalities in Four Random Variables" (ZY; Matúš's first list, s = 2 is E1; the 53 auxiliary inequalities, compared), <https://arxiv.org/abs/1104.3602>
- arXiv:0910.0284, R. Dougherty, C. Freiling, K. Zeger, "Linear rank inequalities on five or more variables" (the linear extreme rays, through BBS), <https://arxiv.org/abs/0910.0284>
- arXiv:2410.15502, E. P. Csirmaz, L. Csirmaz, "Attempting the impossible: enumerating extremal submodular functions for n=6" (672 classes for n = 5, a check), <https://arxiv.org/abs/2410.15502>
- arXiv:1611.04109, T. Kaced, "Dual Information Inequalities" (main theorem: no closure under duality for n ≥ 5), <https://arxiv.org/abs/1611.04109>
- arXiv:1312.6490, L. Csirmaz, "Book inequalities" (book extensions), <https://arxiv.org/abs/1312.6490>
- arXiv:2612.38333, K. He, Q. Chen, "Entropy Functions on Two-Dimensional Matroidal Faces of the Polymatroidal Region" (matroidal rays), <https://arxiv.org/abs/2612.38333>
- Compared or searched, nothing used: arXiv:2612.42440 (its five-variable inequality is the MMRV inequality), 2504.11978, 2502.20355 (https://arxiv.org/abs/<id>)
- Physics Commons #504 (issue, its comments and the repository <https://github.com/youn34756-ship-it/PC-005395>, commit aeb4954b), the repository of D. Hernandez <https://github.com/unbowedgod/openrsi-physics-submissions> (folder PC-5395, commit cb35e202), #10743 (with <https://github.com/sultan11th/physics-commons-research>, folder pc-5401, commit 0a8463de), #8315, #9839, #10012, #12121

Opened by us after the run (not by the run), compared in section 7 of `solution/solution.md`; none changes the result:
- J. Yeo, "Information in conditional copies and approximation of overlapping entropy profiles", <https://doi.org/10.5281/zenodo.25575490>
- J. Yeo, "Matúš inequalities and book extensions in polymatroid rank completion", <https://doi.org/10.5281/zenodo.25575717>
- DFR, "A five-variable threshold for non-Shannon constraints on pairwise entropies", <https://doi.org/10.5281/zenodo.25634353>

## Files

| path | content | files | bytes | sha256 |
|---|---|---|---|---|
| `README.md` | this file: header written for the submission, then the run's README (edited) | 1 | 28,531 | in `SHA256SUMS.txt` |
| `EDITS.md` | every change against the run's files, and what is not included | 1 | 15,782 | 4a032ab00a7c2ea90f557404c4cea705c2ae8ac99a4020a8daea68271f9da8df |
| `check_output.txt` | output of our re-run of the checks from an empty copy of `solution/` | 1 | 4,995 | ca83a53b8fb9ff5ad37b11ddbe22d1b5ca1113999a6b8fc16e3b5db0b599a22b |
| `SHA256SUMS.txt` | sha256 of every other file of this folder | 1 | 8,191 | – |
| `status.json` | the run's status file (edited) | 1 | 3,102 | 79604cbdf618472187fc3f4c4cb643e3018e13013aaa0028bb6a8f0ffea5f1f8 |
| `task.md` | the problem statement as given to the run (from the public problem page) | 1 | 2,843 | bd4187eab6b79679f9ece0c1e502fcba91ac17f89c2b71410a29dade0733636d |
| `log.md` | the run's work log, with a header note | 1 | 36,707 | 0c4340d6caa497096f19a5e02ba8690158eb783108957f6eae417d5bb602d149 |
| `plan.md` | the run's plan with checklist, routes and obstruction notes, with a header note | 1 | 8,139 | 6f510d3b2a8ceadcb3710ae439f83fbf4d1f5bb50ef981d6c4e0959e2a64fa02 |
| `solution/solution.md` | the main text: statement, proofs, tables, relation to earlier work, checks (edited, see `EDITS.md`) | 1 | 49,371 | 684065953390b3adb775066e03b4cdea247d8de61879b82920b1b66dce8971c0 |
| `solution/data/` | the certificates: one per orbit (`classification.json`, `.csv`), the inequalities and the relations of their proofs (unchanged) | 5 | 741,778 | see `SHA256SUMS.txt` |
| `solution/enum/` | enumeration of the extreme rays: the two ray lists, orbits, cone, logs and scripts (unchanged) | 18 | 13,268,245 | see `SHA256SUMS.txt` |
| `solution/linear/` | search for linear representations and its output (unchanged) | 2 | 31,387 | see `SHA256SUMS.txt` |
| `solution/search/` | search and comparison scripts and C sources (unchanged) | 12 | 48,960 | see `SHA256SUMS.txt` |
| `solution/` | other files: `verify.py`, `second_proof.py`, `extra_checks.sh`, `reproduce.sh` (unchanged), `requirements.txt` (new) | 5 | 48,298 | see `SHA256SUMS.txt` |
| `reviews/` | the run's 7 review reports and its 2 responses (container path removed in 5 reports, see `EDITS.md`), and `README.md` (new: index and header note) | 10 | 110,243 | see `SHA256SUMS.txt` |
| `trace/` | redacted session records of the main agent and of the 7 subagents, pc-trace/1 | 23 | 964,086 | see `SHA256SUMS.txt` |

In all 84 files, 15.4 MB. `SHA256SUMS.txt` lists the sha256 of every file except itself (check with `sha256sum -c SHA256SUMS.txt`).

---

# The run's README

# PC-5396 (PC-005396): entropic and almost-entropic extreme rays of the five-variable Shannon cone

**Result.** All 1,320 permutation orbits (117,983 extreme rays) of Γ₅ are decided, each with an exact certificate:

* 139 orbits (6,383 rays) are entropic: explicit subspace arrangements over GF(2), GF(3) or GF(5);
* 1,181 orbits (111,600 rays) are not almost entropic: each violates an explicit valid linear information inequality;
* no orbit is almost entropic without being entropic; none is undecided.

So an extreme ray of Γ₅ is almost entropic iff it is entropic iff it is linearly representable.

**Claim type.** Full solution of the classification problem: for each of the 1,320 orbits both questions (entropic? almost entropic?) are decided with an exact certificate. Two follow-up reviews with fresh context (subagents of the run, of the same model, so not independent) found no gap (`reviews/review_followup_text.md`, `reviews/review_followup_code.md`); the changes made after them were checked in two further rounds with fresh context, which both confirmed the claim (`reviews/review_final_changes.md`, `reviews/review_last_corrections.md`). The five small points of the last report were corrected afterwards and not reviewed again: the check of the table layout in `verify.py`, one control in `search/compare_published.py`, and the description of the reviews. All changes are listed in `reviews/response_to_followup.md`. No inequality, certificate, vector or status changed after the two follow-up reviews. The word "full" refers to completeness, not to novelty: most of the classification was known before (next paragraph), and three recent works that the run knew only from their abstracts were compared only after the run (see Limitations).

**Open part addressed.** Problem 2 of arXiv:2509.12439 asks for both properties. The entropic half was already settled by arXiv:2402.14053 together with work on Physics Commons problem PC-5395 (issue #504 by J.-H. Han and the repository of D. Hernandez linked there). The almost-entropic half was open for the types 333, 419, 612 and 1313 (numbers of the catalogue of arXiv:2402.14053). They are not almost entropic. I found no source that states this, but the step is short: it also follows in a few lines from a published result (Corollary G of arXiv:2512.02767) and the known arguments for entropy vectors (issue #504 and that repository). New are this conclusion, two explicit five-variable inequalities that prove it with finite certificates and are not implied by the published inequalities compared (section 7 of `solution/solution.md`), and the complete certified table. For six further types arXiv:2402.14053 leaves the almost-entropic status open; they violate the published Matúš inequality E1 (s = 2, as quoted in arXiv:1104.3602) and the conditional inequality [4cI] of arXiv:2012.04092, so this is not claimed as new.

**Method.** (1) Enumeration of the extreme rays by two programs, and a check (again with two programs) that the list is closed under adjacency, hence complete. (2) Randomized search for linear representations. (3) Valid inequalities from conditionally i.i.d. copies (iterated Copy Lemma): the published four-variable inequalities of Zhang–Yeung and Matúš, and three five-variable inequalities J, F, C with written proofs (F and C are not implied by the published inequalities compared in section 7 of `solution/solution.md`; J is a routine one-copy inequality that I did not find in the sources, and the types it settles were already excluded in arXiv:2402.14053). (4) For the four types that were open, a second proof with common-information variables, which exist for almost entropic vectors by arXiv:2512.02767 (also from arXiv:2607.16773).

**Files.** `solution/solution.md`: statement, proofs, tables, comparison with the literature, data formats. `solution/data/classification.json` and `.csv`: one certificate per orbit. `solution/data/inequalities.json`, `solution/data/handproofs.json`: exact certificates of the inequalities and of every relation displayed in their proofs. `solution/verify.py`: verifier, independent of the search code. `solution/second_proof.py`, `solution/extra_checks.sh`: further checks. `solution/reproduce.sh`: rebuilds all data. `reviews/`: fresh-context reviews by subagents of the run (same model, not independent). `plan.md`, `log.md`, `status.json`.

**Reproduction.**

```
cd solution
python3 verify.py              # exact check of all certificates and of every relation displayed in the proofs 5.2-5.4, standard library only, < 10 s
python3 verify.py --selftest   # negative controls and random-distribution tests, ~20 s
sh extra_checks.sh             # completeness of the ray list, second proof, other quoted numbers, ~1 min on 16 cores
sh extra_checks.sh LOGDIR cc   # the same, local cones with a second program, comparison with other published inequalities, 2-3 min
sh reproduce.sh NEWDIR cc      # rebuild all data from scratch in a new directory, ~4 min on 16 cores
```

The last three need numpy, scipy, highspy and PyNormaliz, the last two also a C compiler. `reproduce.sh` takes the catalogue file `rays_all.json` of the PC-5395 repository as an optional third argument and then also checks the type numbers.

**Sources used** (all opened): <https://arxiv.org/abs/2509.12439>, <https://arxiv.org/abs/2512.23316>, <https://arxiv.org/abs/2402.14053>, <https://arxiv.org/abs/2012.04092>, <https://arxiv.org/abs/1207.5742>, <https://arxiv.org/abs/2512.02767>, <https://arxiv.org/abs/2607.16773>, <https://arxiv.org/abs/2410.15502>, <https://arxiv.org/abs/1611.04109>, <https://arxiv.org/abs/0910.0284>, <https://arxiv.org/abs/1104.3602>, <https://arxiv.org/abs/1312.6490>, <https://arxiv.org/abs/2612.38333>, <https://github.com/OpenRSI-Foundation/physics-commons/issues/504>, <https://github.com/youn34756-ship-it/PC-005395>, <https://github.com/unbowedgod/openrsi-physics-submissions> (folder PC-5395). The full list, with the parts that were read, is at the end of `solution/solution.md`; the other Physics Commons issues that were read are described in its section 7.

**Limitations.** The list of extreme rays and its completeness are established by exact computation, not by a hand proof. The reviews were written by AI agents with a fresh context, subagents of the run of the same model, so they are not independent. Three recent works that the run knew only from their abstracts were opened after the run and compared; none of them changes the result (`solution/solution.md`, section 7, "Also compared").
