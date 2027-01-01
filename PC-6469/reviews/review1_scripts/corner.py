import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, scan_thin_saturn as st, time
t0=time.time()
for k,e in enumerate((.03,.1,.2,.3)):
    o=min((st.worst((e,100*k+i)) for i in range(2)),key=lambda q:q[1]); print('eps=%.2f DE min gain %.4f at r+=%.3g a=%+.6f 1-b=%.3g x/r+^2-1=%.3g   [3/(8 eps)-1 = %.4f]'%(e,o[1],10**o[3][0],o[2]*(1-10**o[3][1]),10**o[3][2],10**o[3][3],3/(8*e)-1),'%.0fs'%(time.time()-t0))
# analytic corner: a=-(1-eta), b=0, lambda=2m/(x(1+a)^2)=1/3
for rp in (.01,1.,30.):
    for eta in (1e-3,1e-5):
        a=1-eta; m=(rp**2+a*a)*(1+rp**2)/2; x=2*m*3/eta**2; y=x/rp**2-1; one=np.ones(1)
        for i,r in st.saturns(rp*one,-one,eta*one,one,one,y*one,.3*one,0*one,one):
            if len(i): d=dict(zip(st.NAMES,r[0])); print('corner r+=%g eta=%g: gain %.5f (expected %.5f)  N=%.5f (1/9=%.5f)  M_r/E_c=%.2e  S_c/S_r=%.1e'%(rp,eta,d['gain'],3/(8*.3)-1,d['N'],1/9,d['Mr']/(np.pi*m*3/(4*(2*eta)**2)),d['Sc']/d['Sr']))
