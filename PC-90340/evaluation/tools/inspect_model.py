"""List arrays of model.npz files (no pickle). Usage: python -I inspect_model.py FILE..."""
import sys
import numpy as np
for f in sys.argv[1:]:
    with np.load(f, allow_pickle=False) as d:
        arr = {k: d[k] for k in d.files}
    big = sorted(arr.items(), key=lambda kv: -kv[1].size)[:4]
    print(f, "| arrays", len(arr), "| numbers", sum(a.size for a in arr.values()), "| dtypes", sorted({str(a.dtype) for a in arr.values()}),
          "| largest", [(k, a.shape) for k, a in big])
