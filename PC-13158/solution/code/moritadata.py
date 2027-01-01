"""Scaling dimensions at v=0,z=0.2 (our xi=.2) from figure 9 of arXiv:2306.02578 (vector PDF of the arXiv source).  usage: python3 -I moritadata.py <pdf> <json>"""
import sys,site,json; sys.path.append(site.getusersitepackages())
import pymupdf
d=pymupdf.open(sys.argv[1]); p=d[0]; dr=p.get_drawings()
near=lambda a,b:all(abs(x-y)<.01 for x,y in zip(a,b))
C={'x_t (by m_nem)':(.8392,.1529,.1569),'x_col':(.1216,.4667,.7059),'x_t (by m_col)':(.1725,.6275,.1725),'x_nem':(1.,.498,.0549)}
tick=[q for q in dr if q['type']=='fs' and q['color'] and near(q['color'],(0,0,0))]; xs=sorted({round(q['rect'].x0/2+q['rect'].x1/2,3) for q in tick if q['rect'].height>q['rect'].width}); ys=sorted({round(q['rect'].y0/2+q['rect'].y1/2,3) for q in tick if q['rect'].width>q['rect'].height})
print('x ticks',xs,'y ticks',ys)
R={'xt':xs,'yt':ys,'items':[]}
for q in dr:
    for n,c in C.items():
        k=q.get('color') or q.get('fill')
        if k and near(k,c): r=q['rect']; R['items'].append((n,q['type'],len(q['items']),round(r.x0,3),round(r.y0,3),round(r.x1,3),round(r.y1,3)))
json.dump(R,open(sys.argv[2],'w'))
for i in R['items']:
    if i[3]<36: print(i)
