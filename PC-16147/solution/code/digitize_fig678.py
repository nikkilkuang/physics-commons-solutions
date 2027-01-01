"""Read the published curves of Figs. 6, 7 and 8 (arXiv:1008.0718v1, TeX source, vector PDF files fig06a, fig06b, fig07a, fig07b, fig08a, fig08b) into a table.
The axes are calibrated with the printed tick labels (the edges of the frame are multiples of 0.01), the curves are identified by the colour of the sample lines in the legend.
usage: python3 -I digitize_fig678.py <folder with the six PDF files> <out.json>"""
import sys, re, json
sys.path.insert(0,'/home/agent/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np
out={}
for f in ('fig06a','fig06b','fig07a','fig07b','fig08a','fig08b'):
    p=pymupdf.open(f'{sys.argv[1]}/{f}.pdf')[0]; dr=p.get_drawings(); frame=None; S={}
    for d in dr:
        r=d['rect']; c=tuple(round(v,1) for v in (d.get('color') or (0,0,0)))
        if r.width>200 and r.height>150 and max(c)<.5 and (frame is None or r.width*r.height>frame.width*frame.height): frame=r
        for it in d['items']:
            if it[0]=='l' and max(c)>.5 and min(c)<.3: S.setdefault(c,[]).append((it[1].x,it[1].y,it[2].x,it[2].y))
    W=[(w[4],(w[0]+w[2])/2,(w[1]+w[3])/2) for w in p.get_text('words')]; num=lambda s:re.fullmatch(r'\d+(\.\d+)?',s)
    tx=[(float(s),x) for s,x,y in W if num(s) and y>frame.y1+2 and frame.x0-10<x<frame.x1+15]; ty=[(float(s),y) for s,x,y in W if num(s) and x<frame.x0-2 and frame.y0-10<y<frame.y1+10]
    ax=np.polyfit([x for v,x in tx],[v for v,x in tx],1); ay=np.polyfit([y for v,y in ty],[v for v,y in ty],1)
    E=np.r_[np.polyval(ax,[frame.x0,frame.x1]),np.polyval(ay,[frame.y1,frame.y0])]; R=np.round(E/.01)*.01; x0,x1,y0,y1=R
    leg=[(int(m.group()),y) for s,x,y in W for m in [re.search(r'\d{4}',s)] if m]; out[f]={}
    print(f"{f}: frame x {x0:.2f} to {x1:.2f}, y {y0:.2f} to {y1:.2f} (from the label positions, before rounding: {', '.join(f'{e:.3f}' for e in E)})")
    for c,s in S.items():
        s=np.array(s); flat=(abs(s[:,1]-s[:,3])<1e-3)&(abs(s[:,0]-s[:,2])>15); ys=s[flat,1]; K=min(leg,key=lambda l:abs(l[1]-ys[0]))[0] if len(ys)==1 and leg else 2000 if f[:5]=='fig06' else None
        P=np.r_[s[~flat][:,:2],s[~flat][:,2:]]; X=x0+(P[:,0]-frame.x0)/frame.width*(x1-x0); Y=y0+(frame.y1-P[:,1])/frame.height*(y1-y0)
        u=np.unique(np.round(np.c_[X,Y],6),axis=0); out[f][str(K)]=[u[:,0].tolist(),u[:,1].tolist()]; print(f"   k <= {K}: colour {c}, {len(u)} points, C~ from {u[0,0]:.3f} to {u[-1,0]:.3f}, exponent from {u[:,1].min():.3f} to {u[:,1].max():.3f}, legend lines found {len(ys)}")
json.dump(out,open(sys.argv[2],'w'))
