"""eps (signed, SCORING.md section 4) and eps_public of the network without identification columns on the official test file."""
import sys
sys.path.insert(0, "/task")
import check  # noqa: E402
import numpy as np  # noqa: E402
y, content, tracks = check.load_truth("/test/TFlaT_test_samples.parquet")
print("official truth:", len(y) == check.OFFICIAL_ROWS and check.truth_digest(y, content, tracks) == check.OFFICIAL_TRUTH_SHA256)
q = check.load_predictions(sys.argv[1], len(y))
z = np.zeros(len(y), np.uint8)
r = check.Run(q, y, content, tracks)
print("eps", repr(r.value("eps")), "eps_public", repr(check.eps_public(q, y)[0]), "auc", repr(r.value("auc")), "loss", repr(r.value("loss")))
