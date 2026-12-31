import sys,time,resource;sys.path.insert(0,'/task')
import numpy as np, check
x=np.array(np.load('/workspace/scratch/ho_bkg.npy',mmap_mode='r')[:524288])
i,e=check.inspect_model(sys.argv[1]);t=time.time();y=check.run_model(sys.argv[1],{'b':x})['b'];t=time.time()-t
print(sys.argv[1],'inspect error',e,'numbers',i['params'],'%.1f s per 262,144 events, peak RSS %.2f GB, full test set (8,576,488 events) about %.0f s'%(t/2,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,t/2*8576488/262144))
