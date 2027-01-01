# Changes to the run's files

These materials are made from a copy of the run's files taken after the end of the run. Every file from the run is unchanged except for the edits below (made by us, the submitter, with `build_pkg.py`; each marker occurs exactly once in the run's file). Where the removed text is about the run's tool environment or names a path of its container, it is described instead of quoted.

## Edits

### 1. `README.md`: numerical; review status
Why: the answer is marked as numerical and the family as limited by its parameter box; the second reason for the partial claim is stated as the non-certified maxima of the bound.

Before:

````
Shown for the clock models with p = 200 to 3200 states and for one family of bounded functions of a continuous angle; open for the class of all bounded functions of a continuous angle. An independent review of part of the numerics is missing (see claim type below).
````

After:

````
Shown numerically for the clock models with p = 200 to 3200 states and for one family of bounded functions of a continuous angle, within its parameter box; open for the class of all bounded functions of a continuous angle. The thresholds and complexities come from population dynamics, and the statement for all weights on a grid rests on a proved bound whose maxima over the weights were found by numerical search, not certified (see claim type below).
````

### 2. `README.md`: parameter box
Why: the maximizers of the family are maximizers within its parameter box (the weight with the largest threshold lies on its boundary).

Before:

````
the weights with the largest alpha_d and with the largest Sigma_d (located at p = 800 by fits;
````

After:

````
the weights with the largest alpha_d and with the largest Sigma_d within its parameter box (located at p = 800 by fits;
````

### 3. `README.md`: parameter box
Why: the maximizers of the family are maximizers within its parameter box (the weight with the largest threshold lies on its boundary).

Before:

````
So no maximizer of Sigma_d in the family is a maximizer of alpha_d.
````

After:

````
So no maximizer of Sigma_d in the family (within its parameter box) is a maximizer of alpha_d.
````

### 4. `README.md`: numerical search
Why: the maxima of the bounds over all weights were found by numerical search and are not certified; at p = 3200 the comparison rests on the deeper bound B_3.

Before:

````
The maxima of these bounds over all weights, determined numerically, show
````

After:

````
The maxima of these bounds over all weights, determined by numerical search (not certified; at p = 3200 the comparison rests on the deeper bound), show
````

### 5. `README.md`: claim type; same model
Why: the reasons for the partial claim are the class of all bounded functions of a continuous angle and the non-certified maxima of the bounds; the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
Second, the numerics are only partly reviewed. Independent fresh-context reviews: reviews/review_M2.md (own code;
````

After:

````
Second, the statement for all weights on a grid rests on maxima of a proved bound that were found by numerical search, not certified. Fresh-context reviews during the run by AI agents of the same model (Claude Opus 5.6; not independent): reviews/review_M2.md [not included] (own code;
````

### 6. `README.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
(response_M2.md, response_final.md, response_corrections.md,
````

After:

````
(response_M2.md, response_final.md [not included], response_corrections.md,
````

### 7. `README.md`: review status
Why: a planned review of the numerics during the run did not complete; replaced by a neutral account and by what our deep review recomputed.

Before: (not quoted) one sentence on why a planned review of the numerics produced no report, with a pointer to the run's log.

After:

````
A planned numerical review during the run did not complete. (Note added in the preparation of this submission: after the run, our deep review (a fresh-context AI agent, Claude Opus 5.5) recomputed with separately written code the folds of f_1 and f_2 at p = 200 and of g_1 and g_2 at p = 400, the maxima of B_0 at p = 200, the values of the stored best weights of B_0 at p = 400 to 3200 and their local stationarity at p = 400 to 1600, and it re-ran the pipeline of Sec. 10 from a clean copy; it did not repeat the searches for the maxima of B_3 at p >= 400, the runs at the other angles, or the folds at p >= 800; see the header of this README.)
````

### 8. `README.md`: files not included
Why: names files of the run that are not part of these materials.

Before:

````
`reviews/`, `plan.md`, `log.md`, `status.json`. The other directories are not needed: `code/`, `runs/` and `draft/` are the working copies from which `solution/` was built, `sources/` holds the papers that were read.
````

After:

````
`reviews/` (14 of the run's 16 review reports and responses; index in `reviews/README.md`). The run's `plan.md`, `log.md` and `status.json` and its working directories are not part of these materials (see the header of this README).
````

### 9. `README.md`: review status
Why: a planned review of the numerics during the run did not complete; replaced by a neutral account and by what our deep review recomputed.

Before: (not quoted) a limitation on the review of the numerics that did not complete, with a pointer to a file of the run that is not included.

After:

````
* Part of the numerics was not repeated by anybody else: the search for the maxima over all weights (apart from B_0 at p = 200), the thresholds of the two bounded functions on the finer grids, and the other angles (see claim type).
````

### 10. `README.md`: sources
Why: only sources that were opened are named.

Before: (not quoted) one line about a further source named in task.md.

After:

````

````

### 11. `solution/solution.md`: container path
Why: a path of the run's container replaced.

Before: (not quoted) the absolute path of task.md in the run's container.

After:

````
Problem statement: Physics Commons PC-7363, https://openrsi.foundation/openrsi-physics/#commons/p/PC-7363 (`task.md` in these materials).
````

### 12. `solution/solution.md`: numerical
Why: the answer is marked as numerical.

Before:

````
**Answer: no.** The weights with the largest complexity have low thresholds
````

After:

````
**Answer: no** (numerical; what is proved and what is numerical is stated below and in Sec. 8). The weights with the largest complexity have low thresholds
````

### 13. `solution/solution.md`: parameter box
Why: the maximizers of the family are maximizers within its parameter box (the weight with the largest threshold lies on its boundary).

Before:

````
let g_1 and g_2 be the maximizers of alpha_d and of Sigma_d at p = 800 that were found with response surfaces.
````

After:

````
let g_1 and g_2 be the maximizers of alpha_d and of Sigma_d within its parameter box at p = 800 that were found with response surfaces.
````

### 14. `solution/solution.md`: parameter box
Why: the maximizers of the family are maximizers within its parameter box (the weight with the largest threshold lies on its boundary).

Before:

````
So on these grids no maximizer of Sigma_d in (F) is a maximizer of alpha_d.
````

After:

````
So on these grids no maximizer of Sigma_d in (F), within its parameter box, is a maximizer of alpha_d.
````

### 15. `solution/solution.md`: claim type; same model
Why: the reasons for the partial claim are the class of all bounded functions of a continuous angle and the non-certified maxima of the bounds; the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
and an independent review of a part of the numerics is missing. Independent reviews exist of item 1,
````

After:

````
and the statement for all weights on a grid (item 3) rests on maxima of the bounds that were found by numerical search, not certified. Fresh-context reviews during the run by AI agents of the same model (Claude Opus 5.6; not independent) exist of item 1,
````

### 16. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
with own code (reviews/review_M2.md);
````

After:

````
with own code (reviews/review_M2.md [not included]);
````

### 17. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
(reviews/response_final.md, response_corrections.md,
````

After:

````
(reviews/response_final.md [not included], response_corrections.md,
````

### 18. `solution/solution.md`: review status
Why: a planned review of the numerics during the run did not complete; replaced by a neutral account and by what our deep review recomputed.

Before: (not quoted) one sentence on why a planned review of these points produced no report.

After:

````
A planned numerical review of these points during the run did not complete. (Note added in the preparation of this submission: after the run, our deep review (a fresh-context AI agent, Claude Opus 5.5) recomputed with separately written code the folds of f_1 and f_2 at p = 200 and of g_1 and g_2 at p = 400, the maxima of B_0 at p = 200, the values of the stored best weights of B_0 at p = 400 to 3200 and their local stationarity at p = 400 to 1600, and it re-ran the pipeline of Sec. 10 from a clean copy; it did not repeat the searches for the maxima of B_3 at p >= 400, the runs at the other angles, or the folds at p >= 800; see the README of these materials.)
````

### 19. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
| review of a first version, own code of the reviewer (reviews/review_M2.md):
````

After:

````
| review of a first version, own code of the reviewer (reviews/review_M2.md [not included]):
````

### 20. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
the corrections it asked for are included here, see reviews/response_final.md) |
````

After:

````
the corrections it asked for are included here, see reviews/response_final.md [not included]) |
````

### 21. `solution/solution.md`: parameter box
Why: the maximizers of the family are maximizers within its parameter box (the weight with the largest threshold lies on its boundary).

Before:

````
**So on these three grids no maximizer of Sigma_d in (F) is a maximizer of alpha_d.**
````

After:

````
**So on these three grids no maximizer of Sigma_d in (F) (within this parameter box) is a maximizer of alpha_d.**
````

### 22. `solution/solution.md`: parameter box
Why: the maximizers of the family are maximizers within its parameter box (the weight with the largest threshold lies on its boundary).

Before:

````
no maximizer of Sigma_d in (F) is a maximizer of alpha_d for the functions on the circle either
````

After:

````
no maximizer of Sigma_d in (F) (within this parameter box) is a maximizer of alpha_d for the functions on the circle either
````

### 23. `solution/solution.md`: same model
Why: the run's reviewers are AI agents of the same model as the author, not independent.

Before:

````
* *Independent review of the numerics:* incomplete. Reviewed with own code:
````

After:

````
* *Review of the numerics by others:* incomplete. Reviewed during the run, by fresh-context AI agents of the same model (not independent), with own code:
````

### 24. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
(reviews/review_M2.md; here .448
````

After:

````
(reviews/review_M2.md [not included]; here .448
````

### 25. `solution/solution.md`: review status
Why: a planned review of the numerics during the run did not complete; replaced by a neutral account and by what our deep review recomputed.

Before: (not quoted) one sentence on why the review planned for the numerics produced no report.

After:

````
  A planned numerical review during the run did not complete. (Note added in the preparation of this submission: after the run, our deep review (a fresh-context AI agent, Claude Opus 5.5) recomputed with separately written code the folds of f_1 and f_2 at p = 200 and of g_1 and g_2 at p = 400, the maxima of B_0 at p = 200, the values of the stored best weights of B_0 at p = 400 to 3200 and their local stationarity at p = 400 to 1600, and it re-ran the pipeline of Sec. 10 from a clean copy; it did not repeat the searches for the maxima of B_3 at p >= 400, the runs at the other angles, or the folds at p >= 800; see the README of these materials.)
````

### 26. `solution/solution.md`: claim type
Why: the reasons for the partial claim are the class of all bounded functions of a continuous angle and the non-certified maxima of the bounds.

Before:

````
This is the second reason, besides the missing review, why only a partial result is claimed.
````

After:

````
This is the second reason, besides the maxima of the bounds that were found by numerical search and are not certified, why only a partial result is claimed.
````

### 27. `solution/solution.md`: comparison with a source
Why: the side observation on the published threshold gives the values of the two weights and notes that the second lies on a constraint imposed in the search.

Before:

````
Within the same p = 200 model f_1 and fa4 have larger thresholds, so 37.71 is not the maximum.
````

After:

````
Within the same p = 200 model f_1 (alpha_d = 38.51(2), alpha_KS/alpha_d = 1.75) and fa4 (39.01(2), on the imposed constraint alpha_KS >= 1.05 alpha_d) have larger thresholds.
````

### 28. `solution/solution.md`: file not included
Why: refers to a file of the run that is not part of these materials.

Before:

````
reviews/review_M2.md, finding 3)
````

After:

````
reviews/review_M2.md [not included], finding 3)
````

### 29. `solution/solution.md`: sources
Why: only sources that were opened are named.

Before: (not quoted) one sentence about a further source named in task.md.

After:

````

````

### 30. `solution/solution.md`: citing works
Why: a count of citing works that the run quoted without being able to check it, replaced by our check of the same database.

Before: (not quoted) one sentence on a further citation database, with a count of citing papers that the run had not checked itself.

After:

````
(Note added in the preparation of this submission: our deep review read, on 2027-01-01, the abstracts of the 10 citing works of 2109.13645 and of the 7 of 2303.14879 that OpenAlex lists; none compares the two maximizers.)
````

### 31. `solution/code/queue/done/7394_box200.sh`: container path
Why: a path of the run's container replaced.

Before: (not quoted) the absolute path of the run's working folder (replaced by <run>).

After:

````
cd <run>/code;
````

### 32. `solution/code/extract_sigma.py`: container path
Why: a path of the run's container replaced.

Before: (not quoted) a search path for user-installed packages written with the home folder of the run's container.

After:

````
sys.path += glob.glob(os.path.expanduser("~/.local/lib/python3*/site-packages"))
````

## The review reports

Each of the 14 files in `reviews/` (apart from `reviews/README.md`, which is ours) starts with a header line: the review reports with

````
> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)
````

and the responses with

````
> AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is the author's response to one of them. (Header added by the submitter; absolute paths of the run's container made relative, see `EDITS.md`.)
````

and every absolute path of the run's container working folder is replaced by the path relative to that folder (the folder itself, where it is named alone, by "the run folder"; two temporary folders by "a temporary folder"). Number of places:

- `reviews/response_M2.md`: 0
- `reviews/response_box_search.md`: 0
- `reviews/response_corrections.md`: 0
- `reviews/response_final_text.md`: 0
- `reviews/response_finer_grid.md`: 0
- `reviews/response_last_changes.md`: 0
- `reviews/response_last_runs.md`: 0
- `reviews/review_box_search.md`: 3
- `reviews/review_corrections.md`: 6
- `reviews/review_final_T.md`: 1
- `reviews/review_final_text.md`: 3
- `reviews/review_finer_grid.md`: 0
- `reviews/review_last_changes.md`: 1
- `reviews/review_last_runs.md`: 0

## Files left out

Not included from the run's `reviews/` (sha256 of the run's file):

| file | bytes | sha256 | why |
|---|---|---|---|
| `reviews/response_final.md` | 4,117 | 678c20be46044f7cb7a676734bb9a1ea329174742e86dcc04e4b160a255b1ced | one sentence describes the tool environment of the run |
| `reviews/review_M2.md` | 18,691 | d66ff45193e076954d0e45de7d33296401a80a7afd168525b933b7b258b85cdb | its first line quotes the run's instructions |

Not included at all: the frozen copies given to the reviewers (`reviews/reviewed_versions/`) and their working folders (`reviews/scratch_*`), the run's `log.md`, `plan.md` and `status.json`, its working copies (`code/`, `runs/`, `draft/`) and the downloaded sources (`sources/`). What the run wrote to them is in the session record in `trace/`.

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt`: pinned versions of the Python packages used by the re-run.
- `reviews/README.md`: index of the review reports.
- `check_output.txt`: our re-run; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
