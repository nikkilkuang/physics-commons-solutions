from PIL import Image
import numpy as np
im=np.array(Image.open('reviews/v5/prop5.png').convert('RGB')).astype(int)
def runs(line):
    # non-white runs with mean colour
    nz=[i for i,p in enumerate(line) if min(p)<225]
    out=[];s=None
    for i in nz:
        if s is None: s=i;e=i
        elif i==e+1: e=i
        else: out.append((s,e)); s=i;e=i
    if s is not None: out.append((s,e))
    return [((a+b)/2,b-a+1,tuple(int(v) for v in np.array(line[a:b+1])[np.argmin(np.array(line[a:b+1]).sum(1))])) for a,b in out]
def col(c):
    r,g,b=c
    if r<60 and g<60 and b<60: return 'black'
    if b>180 and r<90: return 'blue'
    if r>200 and b<120: return 'orange'
    return 'grey'
def merged(axis,vals,lo,hi):
    # union over several parallel lines (dashed curves)
    S={}
    for v in vals:
        line=im[v,lo:hi] if axis=='h' else im[lo:hi,v]
        for c,w,k in runs([tuple(p) for p in line]):
            if w<14: S.setdefault(round(c+lo),set()).add(col(k))
    keys=sorted(S); groups=[]
    for k in keys:
        if groups and k-groups[-1][-1]<=2: groups[-1].append(k)
        else: groups.append([k])
    return [(round(float(np.mean(g)),1),sorted(set().union(*[S[k] for k in g]))) for g in groups]
print('S2->I\' section (horizontal cut, y 765..800):',merged('h',range(765,800),900,1110))
print('I\'->I section (vertical cut, x 730..775):',merged('v',range(735,775),455,600))
print('I->S1 section (horizontal cut, y 200..235):',merged('h',range(200,235),540,640))
print('M->I section (vertical cut, x 230..290):',merged('v',range(225,290),510,630))
print('I->S2 section (horizontal cut, y 765..800):',merged('h',range(765,800),455,670))
print('S1->I\' section (horizontal cut, y 200..235):',merged('h',range(200,235),1070,1190))
print('I\'->M\' section (vertical cut, x 1330..1360):',merged('v',range(1330,1360),375,480))
