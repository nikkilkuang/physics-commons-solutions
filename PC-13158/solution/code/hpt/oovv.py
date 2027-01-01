"""gam^2 g^2 coefficients of the energies: O,O,V,V integrals (kjs.py) with small charges +-(1,-1,.7,-.7) sqrt(eps) of an auxiliary free field (average over eps -> -eps).
 Neutral pairs O1O2, V1V2 stay neutral, i.e. the degenerate intermediate states, whose zeros are regulated by r, are not affected; the result does not depend on the direction of the shift (tests: log.md).
usage: oovv.py x lev [eps nc ns nr h h1]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kjs,json,time,numpy as np
if __name__=='__main__':
    x=float(sys.argv[1]); lev=sys.argv[2]; eps=float(sys.argv[3]) if len(sys.argv)>3 else 1e-3; t0=time.time()
    for i,k in enumerate(('nc','ns','nr','h','h1')):
        if len(sys.argv)>4+i: kjs.PAR[k]=type(kjs.PAR[k])(float(sys.argv[4+i]))
    kjs.VAUX=[1.,-1.,.7,-.7]; r=[]
    if lev in ('t','pl','0'): kjs.VPAIR=[[0,0,1.,.6],[0,0,-1.,-.6],[1.,-1.,0,0],[.6,-.6,0,0]]      # t: V couples |2> and |-2>, a shift that leaves single V untouched is needed; pl, 0: smaller terms odd in eps
    for s in (1,-1): kjs.EPSX=s*eps; v,pol,det=kjs.coef(x,lev,'OOVV',dirs=(1.,1.,.6,0.)); r.append((v,pol))
    print(json.dumps(dict(x=x,lev=lev,eps=eps,**kjs.PAR,E={g:round((r[0][0][g].real+r[1][0][g].real)/2,7) for g in ('row','diag')},dE={g:float('%.1e'%((r[0][0][g].real-r[1][0][g].real)/2)) for g in ('row','diag')},imag={g:float('%.1e'%abs(r[0][0][g].imag+r[1][0][g].imag)) for g in ('row','diag')},poles={g:[float('%.1e'%((a+b)/2)) for a,b in zip(r[0][1][g][-3:],r[1][1][g][-3:])] for g in ('row','diag')},sec=round(time.time()-t0,1))),flush=True)
