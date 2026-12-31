import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f,encoding='utf-8')); r=d.get('data',[]); print('==',f,'entries:',len(r),' next' if 'next' in d else '')
    for e in r:
        p=e['citingPaper']; print('  ',p.get('year'),p.get('externalIds',{}).get('ArXiv','-'),'|',p['title'])
