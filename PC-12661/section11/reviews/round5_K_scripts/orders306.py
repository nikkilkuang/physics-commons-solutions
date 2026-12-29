import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys; sys.path.insert(0,'/tmp/refK_round5/section11/checks')
import check_random_surfaces as C
r=C.run((int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]))); print({k:(float(v) if not isinstance(v,(str,)) else v) for k,v in r.items() if k!='tr'},flush=True)
