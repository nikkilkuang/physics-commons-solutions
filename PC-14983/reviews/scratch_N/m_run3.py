import sys; sys.argv=['x','0.01','8,11,14','2.0,1.0,2.2']
exec(open('reviews/scratch_N/m_run2.py').read())
print('--- breaking E by eps, keeping E1..E4 ---')
a0=a.copy(); eta=14.0
def turns(eps):
    global J0
    v,res,_=newton(lambda v:cond(v,eta,eps),a0,None,tol=2e-14)
    F.set(v); r=F.raw()
    # w forward
    sec,y='IS1',r['IS1'][0]; n=0; tr=[]
    for _ in range(30):
        q=F.nxt(sec,y); 
        if q[0] in (-1,-2): tr.append(str(q[0])); break
        sec,y=q
        if sec=='S1M': n+=1
        if sec=='S1Ip': tr.append('to I\' side'); break
        if n>=4: tr.append('...'); break
    sec,y='S2Ip',r['S2Ip'][1]; m=0; tr2=[]
    for _ in range(30):
        q=F.nxt(sec,y,-1.0)
        if q[0] in (-1,-2): tr2.append(str(q[0])); break
        sec,y=q
        if sec=='MpS2': m+=1
        if sec=='IS2': tr2.append('to I side'); break
        if m>=4: tr2.append('...'); break
    return res,n,tr,m,tr2
for eps in (1e-2,1e-3,1e-4,2e-5,5e-6,1e-6,1e-7,1e-8,1e-9,-1e-9,-1e-7,-1e-5,-1e-4,-1e-3):
    try: q=turns(eps); print(f'eps={eps:+.0e} residual {q[0]:.0e}: w passes S1 on the M side {q[1]} times then {q[2]};  w\' passes S2 on the M\' side {q[3]} times then {q[4]}')
    except Exception as ex: print(eps,'failed',type(ex))
