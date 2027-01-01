import numpy as np
src=open('enneper_sheets.py').read().split("# leading term")[0]
exec(src)
C=(1-R**2)/(1+R**2); W=(C+1/3)**2*(6-4*C+C*C)
print('max w =',W.max(),'at r =',R.flat[W.argmax()],' 16/3 =',16/3)
for ss in (0.002,0.004,0.005,0.0051,0.006):
    for sg,F in ((1,fp),(-1,fm)):
        H,_=H_for(F,U,V,ss,sg); i=H.argmin()
        print('s=%g sheet %+d: min H/s=%.4f at r=%.3f phi=%.2f'%(ss,sg,H.min()/ss,R.flat[i],PH.flat[i]))
