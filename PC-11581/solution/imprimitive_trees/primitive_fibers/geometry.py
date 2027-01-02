"""Develop the equilateral macro triangles in integer axial coordinates and check every edge."""
from collections import Counter,defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from benchmark import POINT,LINE,involutions

def reflect(z,c):
    x,y=z
    return [(x+y,-y),(-x,x+y),(1-y,1-x)][c]

def macro(perms):
    words={0:()};queue=[0]
    for i in queue:
        for c,p in enumerate(perms):
            j=p[i]
            if j not in words:words[j]=words[i]+(c,);queue.append(j)
    def place(z,i):
        for c in reversed(words[i]):z=reflect(z,c)
        return z
    tris=[[place(z,i) for z in [(0,0),(1,0),(0,1)]] for i in range(7)]
    centers=[tuple(map(sum,zip(*p))) for p in tris]
    assert len(set(centers))==7
    table=defaultdict(list)
    for i,tri in enumerate(tris):
        for c,(a,b) in enumerate([(0,1),(0,2),(1,2)]):
            table[tuple(sorted((tri[a],tri[b])))].append((i,c))
    assert Counter(map(len,table.values()))=={1:9,2:6}
    for occurrences in table.values():
        for i,c in occurrences:
            assert (perms[c][i],c) in occurrences
            assert (len(occurrences)==2)==(perms[c][i]!=i)
    return centers
if __name__=='__main__':
    for name,rows in [('points',POINT),('lines',LINE)]:
        print(name,'equilateral centers times 3',macro(involutions(7,rows)))
