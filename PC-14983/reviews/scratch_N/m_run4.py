import sys; sys.argv=['x','0.01','8,11,14','2.0,1.0,2.2']
exec(open('reviews/scratch_N/m_run2.py').read())
print('--- eps<0 in detail: distance to the separatrix that decides the side ---')
a0=a.copy(); eta=14.0
for eps in (-1e-3,-3e-4,-1e-4,-1e-5,-1e-6,-1e-7,-1e-9):
    v,res,_=newton(lambda v:cond(v,eta,eps),a0,None,tol=2e-14); F.set(v); r=F.raw()
    out=[]
    for nm,sec,y,sg in (('w','IS1',r['IS1'][0],1.0),("w'",'S2Ip',r['S2Ip'][1],-1.0)):
        s=[]
        for k in range(26):
            key=sec
            # forward: compare with the incoming separatrix of the end vertex; backward: with the outgoing separatrix of the start vertex
            ref=r[sec][1] if sg>0 else r[sec][0]
            if (sg>0 and sec in('IS1','S1M','IS2')) or (sg<0 and sec in('S2Ip','MpS2','S1Ip')): s.append(f'{sec}:{y-ref:+.0e}')
            q=F.nxt(sec,y,sg)
            if q[0] in (-1,-2): s.append('leaves' if q[0]==-1 else 'stays'); break
            sec,y=q
        out.append(nm+' '+' '.join(s))
    print(f'eps={eps:+.0e} residual {res:.0e}'); print('   ',out[0]); print('   ',out[1])
