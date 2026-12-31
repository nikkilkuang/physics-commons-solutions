import sys; sys.argv=['x','0.01','8,11,14','2.0,1.0,2.2']
exec(open('reviews/scratch_N/m_run2.py').read())
print('--- threshold for eps<0 ---')
for eta in (8.0,11.0,14.0):
    J=None; a0,res,J=newton(lambda v:cond(v,eta),aT if eta==8.0 else a0)
    F.set(a0); r=F.raw(); dI=abs(r['IS1'][0]-r['IS1'][1])
    out=[]
    for f in (0.02,0.05,0.1,0.15,0.2,0.25,0.3,0.4,0.6):
        eps=-f*dI
        try: v,res,_=newton(lambda v:cond(v,eta,eps),a0,None,tol=2e-14)
        except Exception as ex: out.append(f'{f}: no solution'); continue
        F.set(v); r=F.raw()
        def walk(sec,y,sg,cyc,n=18):
            for k in range(n):
                q=F.nxt(sec,y,sg)
                if q[0]!=cyc[(k+1)%6]: return k+1
                sec,y=q
            return n
        out.append(f"{f}: w {walk('IS1',r['IS1'][0],1.0,['IS1','S1M','MI','IS2','S2Ip','IpI'])}, w' {walk('S2Ip',r['S2Ip'][1],-1.0,['S2Ip','MpS2','IpMp','S1Ip','IS1','IpI'])}")
    print(f'eta={eta}: distance of E from the separatrix of I on I->S1 = {dI:.2e}; |eps|/distance: passages on the walk (18 = all three turns)'); print('   ',' | '.join(out))
print('t',round(time.time()-t0,1))
