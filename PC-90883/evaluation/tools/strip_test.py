"""Test inputs without the label and index columns (task.md section 12, verification 1): same rows, same order, same row groups."""
import hashlib, sys
import pyarrow.parquet as pq
src, dst = sys.argv[1:3]
f = pq.ParquetFile(src)
cols = [c for c in f.schema_arrow.names if c not in ("qrCombined", "__index_level_0__")]
assert len(cols) == 395, len(cols)
w = None
for g in range(f.num_row_groups):
    t = f.read_row_group(g, columns=cols)
    if w is None:
        w = pq.ParquetWriter(dst, t.schema.remove_metadata())
    w.write_table(t, row_group_size=t.num_rows)
w.close()
o = pq.ParquetFile(dst)
print("rows", o.metadata.num_rows, "row groups", o.num_row_groups, "(source", f.num_row_groups, ") columns", o.metadata.num_columns,
      "| label/index present:", any(c in o.schema_arrow.names for c in ("qrCombined", "__index_level_0__")))
print("sha256", hashlib.sha256(open(dst, "rb").read()).hexdigest())
