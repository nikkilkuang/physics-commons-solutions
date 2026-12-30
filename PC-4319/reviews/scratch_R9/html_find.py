import re,sys,html
t=open(sys.argv[1],encoding='utf8',errors='replace').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>','',t))
t=re.sub(r'\s+',' ',t)
for m in re.finditer(sys.argv[2],t,flags=re.I):
    print('...',t[max(0,m.start()-int(sys.argv[3])):m.end()+int(sys.argv[3])],'...\n')
