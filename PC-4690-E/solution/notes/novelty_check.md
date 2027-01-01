# Novelty check (this run)

All times UTC, 2026-12-31, from `date -u`. The long list of searches of the earlier run (01:52 to 13:32 UTC of the same day) is in
the notes of that run (not submitted; not included in these materials); it is not repeated here.

## 1. Physics Commons (GitHub search API, repository OpenRSI-Foundation/physics-commons)

First pass 20:23 to 20:25, second pass 21:19 to 21:22.

| Search | Hits | Relevant |
|---|---|---|
| "PC-4690" in title or body | 0 | - (without quotes the search returns issue number 4690 and three issues on other problems) |
| "PC-004690" | 0 | - |
| "PC-706" in the title | 3 | #148 and #11278; #2702 is a review of issue number 706 on another problem |
| "Wright" | 48 (all listed, titles and context of the word read) | only #148 and #11278 (the only ones with the word in the title); in the 46 others Wright is the name of another author |
| "slowly oscillating" | 2 | #148, #11278 |
| "rapidly oscillating" | 3 | none on delay equations |
| "delay differential", "delay equation" | 5, 12 | none on this equation except #148 |
| "periodic orbits" delay (title, body) | 1 | none (Mackey-Glass, new problem #4987) |
| "food-limited", "delay logistic", "isola", "Hutchinson", "Jones conjecture", "López-Nieto" | 0, 0, 4, 4, 3, 0 | none |

- #148 (accepted 2026-12-09, last update 2026-12-13) and #11278 (accepted 2026-12-28, last update 2026-12-28 21:10): threads read again,
  no new comment since the earlier run. Neither the issue texts nor the comments contain the words "rapidly", "4690" or "component";
  "fold" occurs only inside the word "folder" of the automatic messages.
- The 200 newest issues (#16575 to #16774, up to 20:08 UTC) were searched for the equation's names, "4690", "delay differential",
  "slowly/rapidly oscillating": one hit (#16678, PC-6940), which is about another subject.

## 2. arXiv API (one request every 5 s), sorted by date

20:24 to 20:25: "Wright's equation" (10 hits, newest 2026-05-10); names of the equation AND (periodic OR delay) (35, newest 2026-05-10);
"slowly oscillating" AND delay (14, newest 2612.35171 of 2026-12-21, a queueing model with state-dependent delay, abstract read);
"rapidly oscillating" AND delay (9); "food-limited" AND delay (1, a reaction-diffusion model);
"delay differential" AND (periodic OR "period function" OR oscillating) in abstracts (222, the 25 newest listed);
"negative feedback" AND delay AND "periodic orbits" (2). After 2026-12-28 only one paper of these lists was updated
(2612.30419v2, chaos in the Mackey-Glass equation).

21:18 to 21:22, for the parts "no isolas", "uniqueness" and "nesting": "Jones' conjecture" (2: 1801.09806 and 1705.02432); "Wright's conjecture" (4: 1704.00029 and three on
other subjects); "slowly oscillating" AND (uniqueness OR unique) (9, newest on delay equations 2020); delay AND isolas (1, neurons); delay AND nesting AND
periodic (5, none on delay equations); "discrete Lyapunov" AND delay (4); Cooke AND delay AND periodic (4; only 1801.04325 on this subject);
papers of A. López-Nieto (2002.01313; 2506.07660 was found by another search); monotone AND feedback AND delay AND "periodic orbits" (3); "global Hopf" AND delay (5).
Abstracts read: 1512.09174, 2408.06548, 2002.01313, 2509.10243, 1403.0444, 2008.11019.

- 2506.07660 (López-Nieto 2025) is the closest work: it proves the structure of the components (annuli) and the nesting of the planar curves for a
  general class, and says for Wright's equation without proof that all periodic solutions appear by successive Hopf bifurcations. It does not speak about folds.
  It was read completely; solution.md Section 9 says what is taken from it.
- 2002.01313 (López-Nieto) describes all periodic solutions for nonlinearities with an even-odd symmetry; e^x - 1 has no such symmetry.

Nothing newer concerns folds, connected components, isolas or the period function of Wright's equation.

## 3. Conclusion

- *Statement.* Given the uniqueness theorem (1801.09806, Theorem 1.1), the two Commons results #148 and #11278 imply that no branch has a fold, and 1801.09806,
  Theorem 1.2, that there are no isolas. So the content of Theorem 1 as a list of facts is known if that theorem is used, except for the topological
  description of the components.
- *First claim of Section 0 (no folds), without the uniqueness theorem.* We found no published or posted proof that the connected component of periodic orbits which starts at a Hopf
  point with k >= 1 is one C^1 curve without folds. (For k = 0 the absence of folds is known: 1704.00029, Corollary 4.8.)
- *Second claim (no isolas), which with the first one contains the uniqueness theorem.* We found no published or posted proof of the uniqueness theorem for all alpha > pi/2 other than the one in
  1801.09806 (branch and bound; for parts of the range 1705.02432 and Xie's thesis). The ingredients 1704.00029, Corollary 4.8, and 2506.07660, Theorem 2.5, together with the fact that
  the planar curves of the Hopf branch grow to infinity, would also give it; we found no place where this is said.
- *Limits of the search.* Only arXiv, the Commons and the reference lists of the sources were searched; journals without an arXiv version were not searched systematically.

## 4. Repeated on 2027-01-01 (after the submission as #17213)

- Commons, 01:54 to 01:55 and 03:24 to 03:33 UTC (queries in `novelty_extension.md`, Section 1): on Wright's equation only #148, #11278 and #17213 itself. #570 (PC-705) concerns global attraction below the first Hopf point for a class of
  feedback functions; for Wright's equation this is the known theorem of van den Berg and Jaquette.
- arXiv, 01:53 to 01:54 and 03:31 to 03:32 UTC ("Wright's equation" 10 hits, "slowly oscillating periodic" 13, "Jones' conjecture", "delay differential equation" AND folds 13, and others): nothing newer on this equation.
- Semantic Scholar, 03:36 to 03:54 UTC: the lists of the papers that cite Jaquette (1801.09806; 25 papers), van den Berg and Jaquette (52), Jaquette, Lessard and Mischaikow (20), Lessard (67), Cao 1996 (30), Xie 1991 (26), Nussbaum 1979 (98) and others; the titles
  from 2019 or later were read. None is about folds, components, isolas or the period function of Wright's equation, except the known paper of Balázs and Röst (2020). So the last item of Section 3 is now less of a gap, but a keyword search of journals was
  still not possible (the search of Semantic Scholar answered 429 each time).
