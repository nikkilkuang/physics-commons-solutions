"""Polarized heat fits retaining five coordinate lines of a five-coordinate frame."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from time import perf_counter

import numpy as np

from flat_support import DATA
from graph_marks import radial_features
from polar_boxes import fit
from polar_heat import Polar


def known_frame_rows(m, zlo, zhi):
    rows = []
    for r in np.linspace(m.lo, m.hi, 9):
        c, physical = m.known(r)
        for z in np.linspace(zlo, zhi, 9):
            angles = np.array([1. / (r*z), 0.])
            lengths = np.full(2, z)
            terms = radial_features(m, 1-m.o, lengths, angles, [1, 4, 9], [1, 1, 1])
            total = np.array([2., 3.]) @ terms
            rows.append((c-total[:-1], physical+total[-1]))
    return rows


def run(task):
    obj, o, l, h, zlo, zhi, degree, order, mixed, step, goal, folder = task
    m = Polar(obj, o, l, h, zlo, degree, order, mixed)
    m.areas = np.maximum(m.areas,151/128)
    t = perf_counter()
    res = fit(m, goal, step=step, sub=6, known_rows=known_frame_rows(m, zlo, zhi))
    res.update(obj=obj,orientation=o,lo=l,hi=h,other=zlo,zhi=zhi,goal=goal,area_floor=151/128,seconds=perf_counter()-t)
    f = folder / f'{obj}_{o}_{l:g}_{h:g}_{zlo:g}_{zhi:g}.json'
    f.write_text(json.dumps(res)+'\n')
    return {k:v for k,v in res.items() if k!='coeff'}


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--objectives',nargs='+',default=['Wilson','E3'])
    p.add_argument('--orientations',nargs='+',type=int,default=[0,1])
    p.add_argument('--bands',nargs='+',default=['1.30,1.34'])
    p.add_argument('--z',type=float,nargs=2,default=[1.39,1.414125])
    p.add_argument('--degree',type=int,default=10);p.add_argument('--order',type=int,default=4)
    p.add_argument('--mixed',type=int,default=6);p.add_argument('--step',type=float,default=.34)
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--slack',type=float,default=.001)
    p.add_argument('--folder',type=Path,default=DATA/'frame_charges')
    a=p.parse_args();a.folder.mkdir(exist_ok=True)
    tasks=[(obj,o,*map(float,band.split(',')),*a.z,a.degree,a.order,a.mixed,a.step,
            (26.231529092 if obj=='Wilson' else 68.831070127)+a.slack,a.folder)
           for band in a.bands for o in a.orientations for obj in a.objectives]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(run,t) for t in tasks]):print(f.result(),flush=True)
