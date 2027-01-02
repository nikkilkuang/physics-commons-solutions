"""Run a Python script with its own directory first on sys.path, as `python script.py` does.

verify.sh runs the package's scripts as `python -I -B replay/run_script.py SCRIPT ARGS...`. Isolated mode (-I) does not
put the script's directory on sys.path, and several scripts import modules that sit next to them.
"""
import os
import runpy
import sys

script = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
sys.argv = sys.argv[1:]
runpy.run_path(script, run_name='__main__')
