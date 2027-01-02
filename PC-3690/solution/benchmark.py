"""Time generic single-core, warm evaluations; print machine-independent inputs."""
from time import perf_counter
import json
from statistics import median

from ewald import energy, generic

h = generic()
out = {'matrix': h.tolist(), 'runs': []}
for area, vq in [(3.5, 8.0), (4.5, 11.0), (5.5, 13.0), (7., 18.)]:
    energy(h, area, vq)
    times = []
    for _ in range(11):
        t = perf_counter()
        value = energy(h, area, vq)
        times.append(perf_counter() - t)
    out['runs'].append(dict(area=area, vector_q=vq, value=value.tolist(),
                            seconds=times, median=median(times)))
print(json.dumps(out, indent=2))
