import json,sys,datetime
f='status.json'; s=json.load(open(f)); s['updated']=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
u=json.loads(sys.stdin.read())
ms=u.pop('milestones',{})
for m in s['milestones']:
    if m['id'] in ms: m.update(ms[m['id']])
s.update(u); json.dump(s,open(f,'w'),indent=1)
