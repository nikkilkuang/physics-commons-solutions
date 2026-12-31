"""Run a command, report wall time, CPU time (rusage of children and the container cgroup) and peak RAM (inside the container).
Usage: python -I measure.py OUT.json -- cmd args..."""
import json
import os
import resource
import subprocess
import sys
import threading
import time


def cpustat():
    try:
        return {k: int(v) for k, v in (l.split() for l in open("/sys/fs/cgroup/cpu.stat"))}
    except (OSError, ValueError):
        return {}


def load():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except OSError:
        return None


out = sys.argv[1]
cmd = sys.argv[sys.argv.index("--") + 1:]
c0, l0 = cpustat(), load()
loads = []
stop = threading.Event()


def sample():
    while not stop.wait(60):
        loads.append(load())


threading.Thread(target=sample, daemon=True).start()
t0 = time.time()
rc = subprocess.call(cmd)
wall = time.time() - t0
stop.set()
c1, l1 = cpustat(), load()
ru = resource.getrusage(resource.RUSAGE_CHILDREN)
peak_cg = None
for p in ("/sys/fs/cgroup/memory.peak", "/sys/fs/cgroup/memory/memory.max_usage_in_bytes"):
    try:
        peak_cg = int(open(p).read().split()[0])
        break
    except (OSError, ValueError):
        pass
try:
    quota = open("/sys/fs/cgroup/cpu.max").read().strip()
except OSError:
    quota = None
d = {k: c1.get(k, 0) - c0.get(k, 0) for k in c1}
cpu = ru.ru_utime + ru.ru_stime
res = {"cmd": cmd, "rc": rc, "wall_s": round(wall, 1), "cpu_user_s": round(ru.ru_utime, 1), "cpu_sys_s": round(ru.ru_stime, 1),
       "cpu_total_s": round(cpu, 1), "cpu_over_4_cores_s": round(cpu / 4, 1), "mean_cores_used": round(cpu / max(wall, 1e-9), 2),
       "cgroup_cpu_usage_s": round(d.get("usage_usec", 0) / 1e6, 1), "cgroup_nr_throttled": d.get("nr_throttled"),
       "cgroup_throttled_s": round(d.get("throttled_usec", 0) / 1e6, 1),
       "peak_rss_children_gb": round(ru.ru_maxrss / 1024 ** 2, 3),
       "cgroup_memory_peak_gb": None if peak_cg is None else round(peak_cg / 1024 ** 3, 3),
       "cpu_affinity": len(os.sched_getaffinity(0)), "cpu_max": quota, "host_load_1min_start_end": [l0, l1],
       "host_load_1min_per_minute": {"n": len(loads), "min": min(loads, default=None), "mean": round(sum(loads) / len(loads), 1) if loads else None, "max": max(loads, default=None)},
       "start_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0)), "end_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
json.dump(res, open(out, "w"), indent=1)
print("measured:", json.dumps(res), flush=True)
sys.exit(rc)
