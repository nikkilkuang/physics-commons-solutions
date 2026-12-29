# erllr: log likelihood ratio NR / ER for xenon1t-er-nr v1.1

Runs from this directory alone; no network, no GPU. Needs numpy, scipy and torch (CPU build) for training and prediction;
scikit-learn and joblib for `cv.py`; matplotlib for `tools/figure.py`. Exact versions: `../environment/freeze.txt`.

```
python train.py   --data DATA_DIR --manifest training_manifest.txt --seed K --out MODEL_DIR     # about 2 min on 4 cores
python predict.py --data FILE.npz --model MODEL_DIR --out predictions.csv                       # event_id,score
python cv.py      --data DATA_DIR --manifest training_manifest.txt --seed K --out oof.csv       # validation proxy, 5 folds
```

DATA_DIR holds `ER.npz` and `NR500.npz` (layout of the task's `reference/convert.py`); `cv.py` also needs `split.json`. Training reads
only the events listed in the manifest. The seed is any positive integer.

| Module | Content |
|---|---|
| `erllr/io.py` | reads the allowed inputs |
| `erllr/toplrf.py` | x-y position from the S2 top pattern, self-calibrated light response |
| `erllr/photon.py` | number of S1 photons on the bottom array |
| `erllr/s2charge.py` | correction of the S2 area for late and diffuse light |
| `erllr/density.py` | class-conditional density of ln S2, S1-side term |
| `erllr/model.py` | the complete chain, training, storage |
| `tools/` | proxy evaluation, mock prediction file, determinism test, resource measurement, key figure |

What enters a score: the two hit patterns, S1 and S2 area and time (`ppeakS1`, `ppeakS2`), `pbot`, `ptop` and the summed hit waveform of
the S2 (`s2_hits`), all of the same event. Constants set by hand: `TOP_SHARE`, `W_TOP` (`model.py`), the prior widths and start values
(`density.py`), knots, bins and network sizes (module headers).
