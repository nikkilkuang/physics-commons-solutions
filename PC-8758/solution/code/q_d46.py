# production queues: d=6 (part 6a: L=12,16,24; 6b: L=32; 6c: L=48) and d=4 (4a: L=16..64; 4b: 96, 128)
import sys
Z={4:1.747,5:1.785,6:1.82}; out=[]; sd=int(sys.argv[2])
def job(d,m,L,s,T,M,K,n2,tmax,tag,every,extra=''):
    global sd; z=Z[d]; b=int(5*L**z)+1; e=max(1,int(every*L**z)); out.append(f'{T} | {tag} | bin3/rsos_d{d}m{m} -L {L} -s {s} -T {T} -M {M} -K {K} -n2 {n2} -burn {b} -n 100000000 -every {e} -seed {sd} -tmax {tmax} {extra} -o data/d{d}/{tag}.bin'); sd+=1
p=sys.argv[1]; ms=[int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '0,1').split(',')]
if p=='6a':
    for m in ms:
        for i in range(2): job(6,m,12,'2,2,2,2,2,2',1,12,2,8,600,f'd6m{m}_L12_b{i}',1.5)
        for i in range(6): job(6,m,16,'2,4,4,4,4,1',1,16,3,16,600,f'd6m{m}_L16_b{i}',2.0)
    for m in ms:
        for i in range(16): job(6,m,24,'2,4,4,4,4,1',1,12,2,24,{0:1200,1:1500}[m],f'd6m{m}_L24_b{i}',0.6)
if p=='6b':
    for m in ms:
        for i in range(4): job(6,m,32,'2,8,8,4,1,1',4,16,3,36,{0:3600,1:5000}[m],f'd6m{m}_L32_b{i}',0.4,f'-tb 4 -tw 8 -numa {i%2}')
if p=='6c':
    for m in ms:
        for i in range(2): job(6,m,48,'2,8,8,4,1,1',8,16,3,36,{0:10800,1:10800}[m],f'd6m{m}_L48_b{i}',0.25,f'-tb 2 -tw 8 -numa {i%2}')
if p=='4a':
    for m in ms:
        for i in range(2): job(4,m,16,'2,2,2,2',1,16,3,12,240,f'd4m{m}_L16_b{i}',2.0)
        for i in range(2): job(4,m,24,'2,2,2,2',1,24,4,18,240,f'd4m{m}_L24_b{i}',1.5)
        for i in range(4): job(4,m,32,'4,4,2,2',1,32,5,25,240,f'd4m{m}_L32_b{i}',1.0)
    for m in ms:
        for i in range(8): job(4,m,48,'4,4,4,2',1,48,7,52,600,f'd4m{m}_L48_b{i}',0.7)
    for m in ms:
        for i in range(16): job(4,m,64,'8,32,2,1',1,64,8,80,{0:600,1:750}[m],f'd4m{m}_L64_b{i}',0.6,'-tb 8 -tw 16')
if p=='4b':
    for m in ms:
        for i in range(16): job(4,m,96,'8,16,4,1',1,48,8,160,{0:1500,1:1800}[m],f'd4m{m}_L96_b{i}',0.4,'-tb 8 -tw 12')
    for m in ms:
        for i in range(16): job(4,m,128,'8,64,1,1',1,64,12,300,{0:3600,1:3600}[m],f'd4m{m}_L128_b{i}',0.3,'-tb 16 -tw 32')
print('\n'.join(out))
