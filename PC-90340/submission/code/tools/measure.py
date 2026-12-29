"""Run a command and report wall time and peak resident memory (of the command and its children).
Usage: python measure.py COMMAND [ARGUMENTS ...]   (pin the cores outside, for example: taskset -c 0-3 python measure.py ...)"""
import os
import resource
import subprocess
import sys
import time

start = time.time()
code = subprocess.run(sys.argv[1:]).returncode
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
print("measured: wall %.1f s, CPU %.1f s, peak RAM %.2f GB, cores available %d, exit code %d"
      % (time.time() - start, usage.ru_utime + usage.ru_stime, usage.ru_maxrss / 1024 ** 2, len(os.sched_getaffinity(0)), code))
sys.exit(code)
