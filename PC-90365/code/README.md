# code: generic-perturbation likelihood ratio for l1-trigger-anomaly 1.1

    python train.py --data /data/public/train_background.npy --task /task --out <dir> --seed k [--threads 4]

writes `<dir>/model.onnx`, `<dir>/submission.json` (track open), `<dir>/budget10k/` (same two files, track budget10k), `<dir>/train_log.txt`,
`<dir>/members.pt`. Final seeds: 1, 2, 3; submitted: 1 (fixed in advance). The only input is the train background file; `/task/check.py` is imported
only to run its model inspection (operator whitelist, stored numbers) on the exported file, and training works without it.

| file | content |
|---|---|
| `train.py` | entry point: split, training of the ensemble, export, checks, student |
| `data.py` | event key hash and split, overlap cleaning, packing into the 57-value format |
| `synth.py` | generic synthetic classes made from background events (generator v6) |
| `nets.py` | features (inside the ONNX graph) and networks |
| `store.py`, `trainlib.py` | precomputed sparse features, training loop |
| `distill.py` | small student for the 10,000-number track |
| `export.py` | composite score, ONNX export, ONNX = PyTorch check |
| `build_suite.py`, `suite.py`, `evaluate.py` | background-only evaluation: held-out suite, criterion J / J_LOGO, closure, nuisance and smoothness checks |
| `dev/` | scripts of the exploration (not needed for training) |
