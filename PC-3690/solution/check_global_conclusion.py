"""Trace completed comparison files back to unique roots, one input box at a time."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import file_digest
import json
from pathlib import Path

from flint import arb, ctx

DATA=Path(__file__).resolve().parent/'data'
P=DATA/'pivot_charts'
M=DATA/'marked_tree'


def get(f):
    return json.loads(Path(f).read_text())


@lru_cache(maxsize=32000)
def sha(f):
    with Path(f).open('rb') as h:return file_digest(h,'sha256').hexdigest()


def comparison_sources():
    """Identify the physical values, arithmetic tables and absolute-minimum root."""
    audit_path = M / 'comparison_inputs.json'
    levels_path = M / 'comparison_anchors.json'
    independent_path = M / 'comparison_anchor_shells.json'
    transfer_path = P / 'radius300_input_checks/reflection_transfer.json'
    audit = get(audit_path)
    transfer = get(transfer_path)
    inputs = audit['inputs']
    for name, checksum in inputs.items():
        assert sha(DATA / name) == checksum
    assert audit['reflections'] == transfer['involutions']
    assert audit['reflections']['input_sha256'] == inputs['pivot_charts/14_0_0_least/input.txt']
    assert audit['heat_header'] == transfer['scalar']['header_sha256']
    assert audit['heat_header'] == get(M / 'builds/convex7.json')['files']['pivot_heat_table7.hpp']
    assert audit['ordinary_tangents'] == audit['convex_tangents'] == 72200
    assert audit['anchors'] == sha(levels_path)
    levels = get(levels_path)['levels']
    independent = get(independent_path)['forms']
    for label in ('D5','D5dual'):
        for objective in ('E1','E3','Wilson'):
            a = arb(levels[label][objective])
            b = arb(independent[label][objective][0])
            assert a.overlaps(b) and a.rad() < arb('1e-13') and b.rad() < arb('1e-13')
    for objective,label,opposite,upper in [
            ('Wilson','D5','D5dual','26.231529092'), ('E3','D5dual','D5','68.831070127')]:
        assert arb(levels[label][objective]) < arb(upper) < arb(levels[opposite][objective])
    return {p.name:sha(p) for p in (audit_path,levels_path,independent_path,transfer_path,
                                     M/'comparison_build_audit.json')}


def reflection():
    c=get(P/'census_10_300.json');a=get(P/'radius300_input_checks/complete.json')
    pin=get(P/'full_replay_10_300.json');ident=get(P/pin['build'])
    graph=get(P/'reflection_graph.json')
    build_audit=get(M/'comparison_build_audit.json')
    assert build_audit['compiler_version']==ident['compiler_version']
    for ex,b in ident['executables'].items():
        assert build_audit['executables'][ex]['binary']==b['executable_sha256']
        assert build_audit['executables'][ex]['translation_unit']==b['preprocessed_sha256']
    assert graph['census_sha256']==sha(P/'census_10_300.json')
    assert c['dim']==pin['dimension']==10 and c['radius']==pin['radius']==300
    charts={z['chart'] for z in c['closed']}
    assert not c['incomplete'] and c['representatives']==[15] and len(charts)==pin['closed_charts']==15
    assert not a['provisional'] and set(a['chart_proof']['representatives'])==charts
    normal=a['chart_proof']['reflection']
    assert normal==[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[0,0,0,0,-1],[0,0,0,-1,0]]
    ordered=[];folders=set();groups=Counter();nodes=0
    parent_marks = {}
    for row in graph['rows']:
        for rel,record,table,frontier in row['digests']:
            assert rel not in parent_marks
            parent_marks[rel] = (row['chart'],record,table,frontier)
    for z in c['closed']:
        for name in z['files']:
            path=Path(name);r=get(path)
            if not z['nodes']:
                assert path.name=='empty.json'
                continue
            proof=get(P/'ten_replay_parts_pinned'/path.relative_to(P))
            cmd=r['command'];ex=Path(cmd[0]).name
            assert proof['command']==cmd and proof['nodes']==r['nodes']
            marks=proof['digests']
            assert marks[0]==sha(path) and marks[1]==sha(path.with_suffix('.log'))
            assert marks[2]==ident['executables'][ex]['executable_sha256']
            assert ex.startswith('batch')
            inp,pack,table=map(lambda q:Path(q).resolve(),cmd[1:4])
            folder=inp.parent.parent
            assert pack==inp.with_name('packets.txt') and inp.parent.name=='tube_300'
            fields=get(P/'radius300_input_checks'/(folder.name+'.json'))['files']
            assert marks[3]==sha(inp)==fields['tube_300/input.txt']
            assert marks[4]==sha(pack)==fields['tube_300/packets.txt']
            heat=M/'convex_heat/table7/table.txt'
            assert table==(heat if (folder/'reflection_heat.json').exists() else P/'tangent_table.txt')
            assert marks[5]==sha(table)
            rel=str(path.relative_to(P))
            assert parent_marks[rel]==(z['chart'],marks[0],marks[7],marks[6])
            assert marks[6:9]==[sha(path.with_suffix(x)) for x in ('.bin','.txt','.samples')]
            inputs=[]
            if cmd[4]!='ROOT':inputs.append(sha(Path(cmd[4]).resolve()))
            if ex in ('batch_rational','batch_vertices'):
                physical=inp.parent/'physical_charges.txt'
                if not physical.exists():physical=folder/physical.name
                inputs.append(sha(physical))
                assert inputs[-1]==fields['physical_charges.txt']
            assert marks[9:]==inputs
            assert int(get(folder/'domain.json')['chart'])==z['chart']
            folders.add(folder.name);groups[ex]+=1;nodes+=r['nodes']
            ordered.append((str(path.relative_to(P)),marks[0]))
    assert folders==set(a['folders']) and groups==a['terminal_records']
    assert nodes==c['nodes']==pin['total_nodes'] and len(ordered)==pin['matching_records']
    assert set(parent_marks)=={rel for rel,_ in ordered} and graph['records']==len(ordered)
    assert nodes==graph['visits'] and nodes-graph['resumed']==2*graph['terminals']-15
    r=arb(3)/10
    assert arb('4.09033749999')<4*(r/arb(2).sqrt()).cosh()
    assert (arb(39)/32)/(r/arb(2).sqrt()).cosh()>arb(19)/16
    assert (arb(151)/128)/(r/arb(2).sqrt()).cosh().sqrt()>arb(19)*arb(3).sqrt()/32
    return dict(charts=sorted(charts),records=len(ordered),nodes=nodes,folders=len(folders),
                resumed=graph['resumed'],terminal_boxes=graph['terminals'],
                physical_inputs=comparison_sources(),
                pins={f:sha(P/f) for f in ['census_10_300.json','radius300_input_checks/complete.json',
                    'full_replay_10_300.json','reflection_graph.json',pin['build']]})


def forest(name,reflection_record,local_only=False):
    third=name=='E3';d=M/'third' if third else M;stage=d/'continuation'
    join=get(stage/'census.json');index=get(stage/'joined_records.json')
    final=None if local_only else get(d/'replay/final.json')
    identity=get(stage/'input_identity.json')
    assert join['terminal_unjoined']==0 and len(identity['inputs'])==5
    for path,s in identity['inputs'].items():assert sha(DATA/path)==s
    if final is not None:
        assert final['inputs']==identity['inputs'] and final['records']==len(index)
        audited=get(M/'comparison_inputs.json')['inputs']
        assert all(audited.get(path)==signature for path,signature in final['inputs'].items())
        build_audit=get(M/'comparison_build_audit.json')['executables']
        for tag,signature in final['builds'].items():
            assert build_audit[tag]['binary']==signature
            assert build_audit[tag]['archive']==sha(M/'builds'/(tag+'.tar.gz'))
            assert join['executables'][tag]==sha(M/'builds'/(tag+'.json'))
    parents={};out_by_source={};builds=Counter();terminals=Counter()
    visits=0;nexts=0;through=0;levels=0
    for rel,s in index:
        path=M/rel;r=get(path);assert path.is_relative_to(d) and sha(path)==s
        tag=r['tag'];assert tag in ('first','vertices','pooled','shifted','convex7')
        mask=3 if third else 12
        params=[mask,22,1,3,2,1,2,2.5 if tag in ('first','vertices') else 2.7,.2,1]
        if tag!='first':params.extend([1,1])
        assert r['params']==params
        if final is not None:
            saved=get(d/'replay'/path.relative_to(d));assert saved['digests'][0]==s and saved['nodes']==r['nodes']
            assert saved['digests'][1]==final['builds'][tag]
            proof_inputs=[sha(path.with_suffix(ext)) for ext in ('.tsv','.bin')]
            assert proof_inputs==[r['report_sha256'],r['frontier_sha256']]
            if r['source']!='ROOT':proof_inputs.append(sha(Path(r['source'])))
            assert proof_inputs==saved['digests'][2:]
        builds[tag]+=1
        source=r['source'];target=str(path.with_suffix('.bin'));assert target not in out_by_source
        lines=path.with_suffix('.tsv').read_text().splitlines()
        sums=0;prev=0
        for idx,line in enumerate(lines,r['first']):
            v=list(map(int,line.split()));assert len(v)==15
            parent,vis,dep,deep,first,end=v[:6];leaf=v[6:]
            assert parent==idx and dep<=deep<=dep+r['depth']
            assert first==prev and sum(leaf)*2==vis+1 and leaf[-1]==end-first
            assert all(t>=0 for t in leaf) and leaf[0]==0
            key=source,parent;assert key not in parents
            parents[key]=(target,first,end,deep,dep)
            for t,k in enumerate(leaf[:-1]):terminals[t]+=k
            visits+=vis;nexts+=end-first;sums+=vis;prev=end;levels=max(levels,deep)
        assert len(lines)==r['stop']-r['first'] and sums==r['nodes'] and prev==r['open']
        assert Path(target).stat().st_size==244*prev
        out_by_source[target]=prev
    seen=set();todo=[('ROOT',0)]
    while todo:
        key=todo.pop();assert key not in seen;seen.add(key)
        target,lo,hi,_,_=parents[key]
        todo.extend((target,j) for j in range(lo,hi))
        if hi>lo:through+=1
    assert seen==set(parents) and len(seen)==1+nexts
    assert visits==join['nodes'] and visits-nexts==2*sum(terminals.values())-1
    assert nexts==join['retained_boxes'] and levels==join['depth'] and dict(builds)==join['builds']
    if final is not None:assert visits==final['nodes'] and set(final['builds'])==set(builds)
    assert nexts==sum(out_by_source.values())
    out=dict(objective=name,mask=mask,orientations=2,root='ROOT/0',records=len(index),nodes=visits,
             retained=nexts,effective_nodes=visits-nexts,terminal_boxes=sum(terminals.values()),
             terminals=dict(terminals),depth=levels,builds=dict(builds),reflection=reflection_record,
             replay_complete=final is not None)
    if final is not None:
        out['records_sha256']=sha(stage/'joined_records.json')
        out['replay_sha256']=sha(d/'replay/final.json')
    f=stage/('second_production_join.json' if local_only else 'global_conclusion_join.json')
    f.write_text(json.dumps(out,indent=2)+'\n')
    return out


if __name__=='__main__':
    a=ArgumentParser();a.add_argument('objective',choices=['reflection','Wilson','E3'])
    a.add_argument('--production-only',action='store_true')
    z=a.parse_args();ctx.prec=160
    if z.production_only:
        assert z.objective!='reflection'
        print(forest(z.objective,None,True))
    else:
        r=reflection()
        if z.objective=='reflection':
            (P/'reflection_conclusion.json').write_text(json.dumps(r,indent=2)+'\n')
            print(r)
        else:
            print(forest(z.objective,r))
