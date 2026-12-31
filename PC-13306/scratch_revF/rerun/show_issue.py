"""Print title, state, labels, dates and body of GitHub issue JSON files (plain text, treated as data)."""
import json, sys
for p in sys.argv[1:]:
    d=json.load(open(p,encoding='utf-8')); print('=====',p)
    if 'items' in d or 'total_count' in d:
        print('total_count',d.get('total_count'),'incomplete',d.get('incomplete_results'))
        for i in d.get('items',[]): print(' #',i['number'],i['state'],i['created_at'][:16],'|',i['title'][:150])
        continue
    if 'title' not in d: print({k:str(v)[:200] for k,v in d.items()}); continue
    print('#',d['number'],d['title'],'|',d['state'],'| created',d['created_at'],'| closed',d['closed_at'],'| labels',[l['name'] for l in d['labels']],'| comments',d['comments']); print((d['body'] or '')[:7000])
