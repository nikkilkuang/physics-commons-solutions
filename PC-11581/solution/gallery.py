"""Boundary words of the BCDS triangular diagrams. Data from BCDS Tables 1–2."""
from collections import defaultdict
from itertools import chain

TABLE = {
    'a':(7,'01 25','04 23'), 'b':(7,'02 43','01 46'), 'c':(7,'04 16','02 15'),
    'd':(13,'0,12 1,10 35 67','04 23 68 9,10'),
    'e':(13,'0,10 34 92 58','0,12 69 5,11 14'),
    'f':(13,'04 9,12 16 2,11','0,10 51 27 3,12'),
    'g':(13,'02 17 36 5,10','07 3,11 68 9,12'),
    'h':(13,'06 38 95 24','08 97 5,11 1,10'),
    'i':(13,'05 9,11 12 6,12','0,11 18 27 34'),
    'j':(15,'0,14 45 9,10 1,12 7,11 26','0,11 15 34 6,10 89 13,14'),
    'k':(15,'46 1,13 89 27','0,10 12 69 12,14'),
    'l':(15,'14,1 34 12,2 8,11','05 24 67 11,14'),
    'p':(21,'27 3,11 5,12 8,18 13,14 15,17 16,20','01 4,17 7,12 9,16 10,20 11,13 15,19'),
    'q':(21,'0,17 38 4,12 6,13 9,19 14,15 16,18','0,20 3,16 6,11 8,15 9,19 10,12 14,18'),
    'r':(21,'18 2,16 4,11 5,19 7,14 10,17 13,20','18 2,16 4,11 5,19 7,14 10,17 13,20')
}


def gallery(side):
    g={}
    for k,(n,*words) in TABLE.items():
        p=list(range(n))
        for move in words[side].split():
            i,j=map(int,move.split(',') if ',' in move else move)
            assert p[i]==i !=j and p[j]==j
            p[i],p[j]=j,i
        g[k]=p
    for key,outer,inner in [('B','a','b'),('A','c','a'),('E','d','e'),('D','f','d'),
                            ('F','E','f'),('X','D','E'),('H','g','h'),('G','i','g'),
                            ('I','G','i'),('L','j','l'),('J','k','j'),('K','L','k')]:
        u,v=g[outer],g[inner]
        g[key]=[u[v[u[i]]] for i in range(len(v))]
    for code in ('abc','aBc','ABc','def','dEf','DEf','DEF','DXF','ghi','gHi','GHi','GHI',
                 'jkl','jkL','JkL','JKL','pqr'):
        yield code, [g[k] for k in code]


def boundary(p):
    n=len(p[0])
    parity=[0]*n
    parity[0]=1
    work=[0]
    for i in work:
        for perm in p:
            j=perm[i]
            if i!=j:
                if parity[j]:
                    assert parity[j]==-parity[i]
                else:
                    parity[j]=-parity[i]
                    work.append(j)
    assert len(work)==n
    # The copies of reference vertex v are identified along colors other than v.
    vertices={}
    stars={}
    for v in range(3):
        for i in range(n):
            if (i,v) in vertices:
                continue
            key=(i,v)
            queue=[i]
            vertices[i,v]=key
            for x in queue:
                for e in range(3):
                    y=p[e][x]
                    if e!=v and (y,v) not in vertices:
                        vertices[y,v]=key
                        queue.append(y)
            stars[key]=len(queue)
    edges={}
    for i in range(n):
        for e in range(3):
            if p[e][i]==i:
                a=vertices[i,(e+parity[i])%3]
                b=vertices[i,(e-parity[i])%3]
                assert a not in edges
                edges[a]=(b,e)
    interior=[(v[1],m) for v,m in stars.items() if v not in edges]
    root=next(iter(edges)); x=root; word=[]
    while True:
        y,e=edges[x]; word.append((x[1],stars[x],e)); x=y
        if x==root:break
    assert len(word)==len(edges)
    return word,interior


if __name__=='__main__':
    for side in range(2):
        for name,p in gallery(side):
            word,interior=boundary(p)
            print(side,name,'boundary simplices',len(word),'interior stars',interior)
