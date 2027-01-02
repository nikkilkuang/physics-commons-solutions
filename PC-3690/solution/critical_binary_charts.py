"""Construct the scalar plus repeated-binary charts of every three-dimensional fixed locus."""
import json
import sympy as sp
from binary_factor import entries, orbit, projectors
from binary_chart_maps import charts
from flat_support import DATA

def build():
    catalogue=[c for c in json.loads((DATA/'strata_catalogue.json').read_text()) if c['dim']==3]
    rational={c['id'] for c in json.loads((DATA/'higher_flats.json').read_text()) if c['dim']==3}
    saved={c['id']:c for c in json.loads((DATA/'binary_factors.json').read_text())}
    result=[];maps=[]
    for c in catalogue:
        if c['id'] in rational:continue
        if c['id'] in saved:record=saved[c['id']]
        else:
            s,r,k0,kr,glue=projectors(c)
            groups,steps=orbit(s,r,glue)
            record=dict(id=c['id'],scalar=s,copies=r,K0=entries(k0),K=entries(kr),
                        lattice=entries(glue),orbit=list(map(entries,groups)),transitions=steps)
        description=charts(record)
        result.append(record);maps.append(description)
        print(len(result)-1,c['id'],len(description),len({m['rep'] for m in description}),flush=True)
    assert len(rational)==24 and len(result)==17 and len(catalogue)==41
    (DATA/'critical_binary_factors.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    (DATA/'critical_binary_maps.json').write_text(json.dumps(maps,default=int,separators=(',',':'))+'\n')

if __name__=='__main__':build()
