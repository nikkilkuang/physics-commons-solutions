## Reproduction

```
./reproduce.sh            # check.py on submission/; all start designs of the ancestry from seeds and parents; exact finishing again, then check.py (about 3 min, one GPU)
./reproduce.sh chain      # in addition the whole way from the seed of the first random design to a finished coils.json (about 15 min more)
./reproduce.sh search     # the first line and the search part of the method from random starts, seed 9971: staged search, batched descents, ghost and ramp (steps 3 to 5; HOURS=1 per part;
                          # statistical replay, see below; no basin hopping, no exact finishing, so no new coils.json)
```

There is no build step: Python 3.12 with JAX 0.12.2 (CUDA), numba and NumPy 2.2.6 from `/opt/venv`; kernels are compiled at first use.

- {ancestry}
- {replay}
- {chain}
- `repro/lineage.txt` / `.json`: the main line of ancestors of the design with run, counter, operator, merit and coefficients. The shards
  `runs/*/shard_*.npz` hold every improving design of every coarse run; `runs/deep_*/`, `runs/hop_*/`, `runs/gr_*/` hold the end designs of the long
  descents; `log.md` has the command and seed of every run and every new best; `candidates.jsonl` has every registered best with sha256, seed,
  command and code commit.
- A bit-for-bit replay of a whole *search* is not possible: children are drawn from the archive while GPU batches run asynchronously. What
  can be repeated is the result: the staged search reached the coil arrangement of the best design from random starts in 27 independent clans
  within about 30 minutes on each GPU (`log.md`, 31 Dec, 14:42 UTC; its generators make the coil types of this arrangement often), and the ghost-and-ramp search
  leads many of these start designs to the same deep minima (table above). An earlier run with unmodelled generators only (`runs/ghost_a`, seed 9801) had found the
  versions of this arrangement without the coil-coil limit again within 25 minutes on one GPU (`log.md`, 31 Dec, 11:22 UTC).
- Commands of the searches that the ancestry passes through (each can be stopped and started again):

```
CUDA_VISIBLE_DEVICES=<g> python code/evo12.py runs/stage_i 9992 40 runs/stage_i.json                     # random starts, no coil-coil limit
python code/gather.py runs/deep_g/gathered.npz ghost -19.5 0.03; cp runs/deep_g/gathered.npz runs/gr_a/pool.npz      # start designs from all coarse runs
CUDA_VISIBLE_DEVICES=<g> python code/ghostramp.py runs/gr_a <g> 2 40 runs/gr_a/pool.npz                  # deep descents without the limit, slow closings
python code/full_ancestry.py analysis/full_ancestry.npz -22.0 runs/gr_a                                   # closed designs with a complete ancestry
python code/deephop_init.py runs/hop_c analysis/full_ancestry.npz:24 -- analysis/full_ancestry.npz        # start minima and donors of the basin hopping
CUDA_VISIBLE_DEVICES=<g> python code/deephop.py runs/hop_c 0 1 40 3                                       # basin hopping from these
MARGIN=0.0025 NS=800 CUDA_VISIBLE_DEVICES=<g> python code/finish.py runs/finish_c 46 runs/hop_c           # exact finishing, check.py, registration: Q = 1.19747e-10
MARGIN=0.0025 NS=1000 GAIN=2e-8 TOL=1e-10 NP=200 ONLY=runs/hop_c:0:120 CUDA_VISIBLE_DEVICES=<g> python code/finish.py runs/finish_t 1 runs/hop_c      # the same design with tighter stop rules: the submitted file
```
