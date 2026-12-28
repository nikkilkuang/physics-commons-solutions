"""Run one of the run's scripts in code/ as __main__, with code/ on sys.path (barrier_infinity.py imports
barrier_period.py), so that it can be started with python -I.   usage: python3 -I -B pyrun.py code/<script>.py [args]
Written for this package; the scripts in code/ are the run's files, unchanged."""
import os
import runpy
import sys

script = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.dirname(script))
sys.argv = [script] + sys.argv[2:]
runpy.run_path(script, run_name='__main__')
