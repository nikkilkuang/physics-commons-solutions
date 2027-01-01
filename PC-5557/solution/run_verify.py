# Added for this submission. Runs verify.py with this folder first on sys.path: python3 -I leaves the script's
# folder off sys.path, and verify.py imports its helper modules (verify_*.py, effective_oracle.py) from this folder.
import pathlib, runpy, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
runpy.run_path(str(here / 'verify.py'), run_name='__main__')
