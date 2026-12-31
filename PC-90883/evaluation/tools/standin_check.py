"""Is the rehearsal stand-in 'test file' (runs/mini/TFlaT_validation_samples.parquet, SHA-256 27353c1c...) equal to rows 60,000-79,999 of the training file?"""
import hashlib, numpy as np, pyarrow.parquet as pq
p = "/mini/TFlaT_validation_samples.parquet"
print("sha256", hashlib.sha256(open(p, "rb").read()).hexdigest())
s = pq.read_table(p)
f = pq.ParquetFile("/data/TFlaT_training_samples.parquet")
rows, need, start = [], 80000, 0
for g in range(f.num_row_groups):
    t = f.read_row_group(g); rows.append(t); start += t.num_rows
    if start >= need: break
import pyarrow as pa
t = pa.concat_tables(rows).slice(60000, 20000)
print("stand-in rows", s.num_rows, "columns", s.num_columns, "| training slice rows", t.num_rows, "columns", t.num_columns)
same_names = s.column_names == t.column_names
eq = all(np.array_equal(s[c].to_numpy(zero_copy_only=False), t[c].to_numpy(zero_copy_only=False), equal_nan=True) for c in s.column_names) if same_names else False
print("same column names:", same_names, "| all 397 columns equal value by value (NaN = NaN):", eq)
