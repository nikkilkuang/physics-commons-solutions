import sys, importlib.util
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location('dd','num/duality_defect.py'); dd=importlib.util.module_from_spec(spec); spec.loader.exec_module(dd)
for th in ((1.,-1.),(1.,1.)):
    for v in ('ok','wrong lambda','A instead of A^T'):
        o=dd.run(1/6,th,[1e-4,1e-6,1e-8],v)[-1]; print('alpha=1/6 theta=',th,v,[f'{x[4]:+.3e}' for x in o],flush=True)
