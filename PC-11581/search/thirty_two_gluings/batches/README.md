# search/thirty_two_gluings/batches (not shipped; regenerated on demand)

In the run this folder held GAP exports of blocks of 5,000 consecutive degree-32 transitive groups from the TransGrp
data (`input-NNNNNNN.txt`, 198 files, 353 MB) and the partial outputs of an all-orders degree-32 calculation that the
run stopped partway (`mates-*`, 214 files, 55 MB; `partition-*`, 172 files, 8 MB). That calculation is not used: the
2-group part of the degree-32 case is proved by the folding argument in `solution/small_degree/binary/`.

Theorem B reads only the 31 exported blocks that contain the 63,789 degree-32 groups whose order has an odd prime
divisor (`search/thirty_two_gluings/priority.py` picks them from the catalogue's order intervals).
`solution/small_degree/through47/verify.py` writes each missing block here itself, by running
`search/thirty_two_gluings/export.g` in GAP on the TransGrp file `pkg/transgrp/dat32/trans32<letters>.grp` (see
`search/thirty_two_gluings/run_catalogue.py`, function `export_block`). In our final replay this took about a minute and a half on 8 cores.

- `used-inputs.sha256`: SHA-256 of the 31 blocks the verifier reads. We regenerated all 31 from the public TransGrp data
  (hulpke/transgrp at commit 165fc21ff497b24b7a5975582b331e6692ba04f1, `dat32/`) with GAP 4.16.1 and TransGrp 3.6.5;
  each is byte-identical to the run's file. To check: `sha256sum -c used-inputs.sha256` in this folder after a run of
  the verifier.
- `run-files.sha256`: SHA-256 of all 584 data files the run left in this folder, for reference.
