"""Run a command, report wall time, CPU time and peak RAM (inside the container).
Usage: python -I measure.py OUT.json -- cmd args..."""
import json
import resource
import subprocess
import sys
import time

out = sys.argv[1]
cmd = sys.argv[sys.argv.index("--") + 1:]
t0 = time.time()
rc = subprocess.call(cmd)
wall = time.time() - t0
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
peak_cg = None
for p in ("/sys/fs/cgroup/memory.peak", "/sys/fs/cgroup/memory/memory.max_usage_in_bytes"):
    try:
        peak_cg = int(open(p).read().split()[0])
        break
    except (OSError, ValueError):
        pass
try:
    ncpu = len(__import__("os").sched_getaffinity(0))
except Exception:
    ncpu = None
try:
    quota = open("/sys/fs/cgroup/cpu.max").read().strip()
except OSError:
    quota = None
res = {"cmd": cmd, "rc": rc, "wall_s": round(wall, 1), "cpu_user_s": round(ru.ru_utime, 1), "cpu_sys_s": round(ru.ru_stime, 1),
       "peak_rss_children_gb": round(ru.ru_maxrss / 1024 ** 2, 3),
       "cgroup_memory_peak_gb": None if peak_cg is None else round(peak_cg / 1024 ** 3, 3),
       "cpu_affinity": ncpu, "cpu_max": quota}
json.dump(res, open(out, "w"), indent=1)
print("measured:", json.dumps(res))
sys.exit(rc)
