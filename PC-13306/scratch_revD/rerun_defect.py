"""Referee D: re-run of a few lines of num/duality_defect.py (imported read-only) to see whether the stored output is reproducible."""
import sys, importlib.util, numpy as np
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location('dd','num/duality_defect.py'); dd=importlib.util.module_from_spec(spec); spec.loader.exec_module(dd)
import time
for al,th in ((1/6,(1.,1.)),(1/6,(1.,2.))):
    t=time.time(); ks,XM,nX,o=dd.run(al,th,[1e-3,1e-5,1e-7]); print(al,th,[f'{x[4]:+.3e}' for x in o],f'{time.time()-t:.0f}s',flush=True)
