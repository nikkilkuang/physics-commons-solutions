import re,sys
src=open('s14_balance_linear.py').read().split("for m in (1e-3")[0]
exec(src)
for m in (1e-3,1e-5,1e-7):
    for nper in (20.0,40.0,60.0):
        l1,cs,resid,chk=solve(m,nper=nper); v=cs*l1/(16*np.pi)
        print('m=%.0e nper=%d  c_*lambda_1/(16 pi)=%.7f  1-value=%.2e  rel.resid %.2e'%(m,nper,v,1-v,resid),flush=True)
