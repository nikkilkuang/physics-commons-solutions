import sys;sys.path.insert(0,'/workspace/code')
import torch,numpy as np,export,cmp2,math
l=torch.randn(1000,8)*5
for a in (0.5,1.0,2.0):
    r=(l.double()+math.log(8)).numpy();ref=cmp2.lse(r,np.zeros(8),a);print(a,np.abs(export.PowerMean(8,a)(l).double().numpy()-ref).max())
