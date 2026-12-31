import json,sys
for n in ('citations_iks.json','citations_gi.json','citations_fi2025.json'):
    d=json.load(open('sources/s2/'+n)); L=d.get('data',d.get('citations',[])) if isinstance(d,dict) else d
    print(n,'entries:',len(L),' keys:',list(d)[:6] if isinstance(d,dict) else type(d))
