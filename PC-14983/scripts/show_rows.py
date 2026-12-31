import json,sys
p=sys.argv[1]; want=set(int(x) for x in sys.argv[2].split(','))
for i,l in enumerate(open(p)):
    if i in want:
        r=json.loads(l); m=r.get('message') or {}; c=m.get('content')
        if isinstance(c,str): print(i,'STR',c[:3000]); continue
        for b in (c or []):
            print(i,b.get('type'),(b.get('thinking') or b.get('text') or '')[:3000])
        if not c: print(i, json.dumps(r)[:1500])
