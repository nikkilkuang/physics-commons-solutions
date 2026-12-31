"""Predictions of the submission: python predict.py --data <file.parquet> --seed <k> --out <file> (see code/predict.py)."""
import os
import runpy
import sys

code = os.path.join(os.path.dirname(os.path.abspath(__file__)), "code")
sys.path.insert(0, code)
runpy.run_path(os.path.join(code, "predict.py"), run_name="__main__")
