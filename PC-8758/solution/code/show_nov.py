import json,sys
d=sys.argv[1]
def ld(n):
    try: return json.load(open(f'{d}/{n}'))
    except Exception as e: return {'err':str(e)}
a=ld('inspire_self.json'); print('INSPIRE self total',a.get('hits',{}).get('total'))
for h in a.get('hits',{}).get('hits',[]): m=h['metadata']; print('  ',m.get('titles',[{}])[0].get('title'),m.get('citation_count'),[e['value'] for e in m.get('arxiv_eprints',[])])
a=ld('inspire_citers.json'); print('INSPIRE refersto total',a.get('hits',{}).get('total'))
for h in a.get('hits',{}).get('hits',[])[:30]: m=h['metadata']; print('  ',m.get('titles',[{}])[0].get('title')[:110],[e['value'] for e in m.get('arxiv_eprints',[])])
print('S2',str(ld('s2_citers.json'))[:300])
for g in ('gh1.json','gh3.json'):
    a=ld(g); print(g,'repos total',a.get('total_count'))
    for r in a.get('items',[])[:30]: print('   ',r['full_name'],'|',(r.get('description') or '')[:110],'|',r['updated_at'][:10])
for g in ('gh2.json','gh4.json'):
    a=ld(g); print(g,'issues total',a.get('total_count'))
    for r in a.get('items',[])[:30]: print('   ',r['html_url'],'|',r['title'][:120],'|',r['state'],'|',r['created_at'][:10])
