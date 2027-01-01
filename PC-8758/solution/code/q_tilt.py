#!/usr/bin/env python3
"""job lines for the tilt velocity in d=4 (L=32) and d=6 (L=12), models m=0,1; seeds spaced by 4099. |u_i| <= 1; winding numbers are multiples of 4"""
sd=900
def tl(D,L,m,U,s,M,sec,i):
    global sd; sd+=1; U=list(U)+[0]*(D-len(U)); Lz=L**(2-1/D); u=','.join(map(str,U)); print(f'1 | t{D}m{m}_L{L}_{"_".join(map(str,U))}.{i} | bin4/tilt_d{D}m{m} -L {L} -s {s} -T 1 -M {M} -burn {int(8*Lz)} -every {int(4*Lz)} -n 100000000 -tmax {sec} -seed {sd*4099} -tilt {u} -vel -o data/tilt/C_d{D}m{m}_L{L}_{"_".join(map(str,U))}.{i}.txt')
for m in (1,0):
    for U in ((),(4,),(4,4),(4,4,4),(4,4,4,4),(8,),(8,4),(8,8),(8,8,8),(8,8,8,8),(12,),(12,4,4,4),(16,),(16,8),(16,16),(16,16,16,16)): tl(4,32,m,U,'4,4,4,1',8,220 if U else 440,0)
for m in (1,0):
    for U in ((),(4,),(4,4),(4,4,4),(4,4,4,4),(4,)*5,(4,)*6,(8,),(8,4),(8,4,4,4,4,4),(8,8),(8,8,8)): tl(6,12,m,U,'2,2,2,2,2,1',4,560 if U else 1100,0)
