"""Read the published curves of Fig. 6 (arXiv:1008.0718v1, TeX source, vector PDF files fig06a.pdf and fig06b.pdf) into a table.
usage: python3 -I digitize_fig6.py <folder with the two PDF files> <out.json>"""
import sys
sys.path.insert(0,'/home/agent/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np, json
ax={'fig06a':((1.05,1.55),(1.21,1.32)),'fig06b':((1.05,1.55),(1.22,1.40))}
out={}
for f,((x0,x1),(y0,y1)) in ax.items():
    p=pymupdf.open(f'{sys.argv[1]}/{f}.pdf')[0]
    dr=p.get_drawings(); best=None; frame=None
    for d in dr:
        pts=[]
        for it in d['items']:
            if it[0]=='l': pts+= [(it[1].x,it[1].y),(it[2].x,it[2].y)]
        r=d['rect']
        if d.get('color') and d['color'][0]>0.9 and d['color'][1]<0.1 and len(pts)>5: best=np.array(pts) if best is None else np.vstack([best,np.array(pts)])
        if r.width>200 and r.height>150 and (frame is None or r.width*r.height>frame.width*frame.height) and (not d.get('color') or d['color'][0]<0.5): frame=r
    X=x0+(best[:,0]-frame.x0)/(frame.width)*(x1-x0); Y=y0+(frame.y1-best[:,1])/(frame.height)*(y1-y0)
    o=np.argsort(X,kind='stable'); X=X[o];Y=Y[o]; out[f]=[X.tolist(),Y.tolist()]
    print(f,frame,len(X),X.min(),X.max(),Y.min(),Y.max())
json.dump(out,open(sys.argv[2],'w'))
