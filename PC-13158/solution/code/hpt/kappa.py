"""two-loop coefficient kappa of dg/dlnl=-w g+kappa g^3 (scheme x_t=4x+g/sqrt2+O(g^2), dx/dlnl=-g^2/8) from the third-order energy of level t:
 E3(VVV)=(1/w-kappa)/(2 sqrt2 w)+F(w),  w=16x-2"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs,json,numpy as np
kjs.PAR.update(nc=30,ns=9,nr=15,h=.22,h1=.15); W=[.02,.03,.04,.06,.08,.1,.15,.2,.25,.3,.4,.5,.6,.7,.8,.9]; Y=[]; T=[]
for w in W:
    x=(2+w)/16; v,p,_=kjs.coef(x,'t','VVV'); v2,_,_=kjs.coef(x,'t','VV'); vp,_,_=kjs.coef(x,'p','VV'); v0,_,_=kjs.coef(x,'0','VV'); vm,_,_=kjs.coef(x,'pl','VV'); T.append(dict(w=w,x=x,VVV_t=v['row'].real,VV={'t':v2['row'].real,'p':vp['row'].real,'0':v0['row'].real,'pl':vm['row'].real})); Y.append(2*2**.5*w*w*v['row'].real)
    print(w,'VVV_t=%.6f'%v['row'].real,' 2sqrt2 w^2 E3=%.8f'%Y[-1],'(1-..)/w=%.6f'%((1-Y[-1])/w),'poles',float(np.max(p['row'])))
W=np.array(W);Y=np.array(Y); n=9; c=np.polyfit(W[:n],(Y[:n]-1)/W[:n],5)[::-1]; print('kappa=%.6f  F(0)=%.6f'%(-c[0],c[1]/(2*2**.5)))
json.dump(T,open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/VVV.json','w'),indent=0)
