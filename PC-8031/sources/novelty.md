> **Note added for this submission.** This is the run's search record, unchanged. The saved search results and API
> responses it links (`recent.atom`, `targeted.atom`, `ampsearch.atom`, `citers_chm.json`, `citers_sellke_retry.json`,
> `issues8031.json`, `competitor.json`) are not included, so those links do not resolve here. The later checks made
> for this submission are described in `../README.md` ("Prior and related work").

# Literature and citation search

Searched on 2026-12-31 UTC. No result located in these searches gives local achievability of the external-field extended Parisi coefficient for general randomly signed sparse Max-CSPs. This is a bounded literature search.

- The arXiv API query $(\text{“Max-CSP” OR “constraint satisfaction” OR “k-SAT” OR “Parisi” OR “spin glass”})$ in all fields, restricted to submissions from 2026-12-14 through 2026-12-31 inclusive, returned 87 entries. The titles were screened and abstracts of nearby results inspected. Recent results include work on satisfiability thresholds, sampling and counting satisfying assignments, and streaming approximation of Max-$k$SAT. [Raw results](recent.atom) · [Streaming abstract](https://arxiv.org/abs/2612.47984)
- An all-dates search combining “Max-CSP”, “Max-SAT”, “k-SAT”, or “random CSP” with “Parisi”, “message passing”, or “message-passing”, sorted by last update, returned 33 entries. A separate search combining message passing/local algorithms with sparse spin glasses, random optimization, extended Parisi, or random constraint satisfaction returned 8. The targeted search includes the posing paper and an empirical higher-order GNN study with Max-2SAT experiments. [Targeted results](targeted.atom) · [Second search](ampsearch.atom) · [GNN abstract](https://arxiv.org/abs/2612.20570)
- Semantic Scholar returned 15 citing entries for arXiv:2310.01563 and 19 for arXiv:2105.03506 with no next page. Screening the titles found the posing paper, dense optimizations, sparse MaxCut, and hardness results. The first attempt on Sellke received HTTP 429. A later request after more than 60 seconds succeeded. Database coverage varies. The earlier OpenAlex count in the task was not used as the result of this search. [CHM list](citers_chm.json) · [Sellke list](citers_sellke_retry.json)
- The public Physics Commons issue-title search for PC-8031 returned zero. The candidate competitor path for PC-008031-result returned 404. [Issue search response](issues8031.json) · [Path response](competitor.json)

The exact API requests appear in [the work log](../log.md).
