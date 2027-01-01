# d=5 production part B: L=48 (M=24) and L=64 (M=16, Mi=32), models m=1 and m=0, K=4, n2<=16
import sys
z=1.785; out=[]; sd=int(sys.argv[2]) if len(sys.argv)>2 else 21001
def job(m,L,s,M,T,tmax,tag,every,extra='',numa=None):
    global sd; b=int(5*L**z); e=max(1,int(every*L**z)); nu=f'-numa {numa}' if numa is not None else ''
    out.append(f'{T} | {tag} | bin3/rsos_d5m{m} -L {L} -s {s} -T {T} -M {M} -K 4 -n2 16 -burn {b} -n 100000000 -every {e} -seed {sd} -tmax {tmax} {extra} {nu} -o data/d5/{tag}.bin'); sd+=1
part=sys.argv[1]
if part=='48':
    for i in range(16): job(0,48,'8,8,8,1,1',24,1,1750,f'd5m0_L48_b{i}',0.5,'-tb 4 -tw 8')
    for i in range(8): job(1,48,'8,8,8,1,1',24,2,1750,f'd5m1_L48_b{i}',0.4,'-tb 4 -tw 8',i%2)
if part=='64':
    for i in range(16): job(0,64,'2,32,8,1,1',16,1,3500,f'd5m0_L64_b{i}',0.4,'-Mi 32 -tb 4 -tw 8')
    for i in range(16): job(1,64,'2,32,8,1,1',16,1,4200,f'd5m1_L64_b{i}',0.3,'-Mi 32 -tb 4 -tw 8')
print('\n'.join(out))
