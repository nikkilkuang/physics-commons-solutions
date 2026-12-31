"""save the raw text of Wikipedia articles (one request every 4 s, generic user agent)"""
import sys,time,urllib.parse,urllib.request,os
out=sys.argv[1]
for t in sys.argv[2:]:
    u='https://en.wikipedia.org/w/index.php?title='+urllib.parse.quote(t.replace(' ','_'))+'&action=raw'
    try:
        s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-agent/1.0'}),timeout=60).read()
        fn=''.join(c if (c.isascii() and c.isalnum()) or c in '-_' else '' for c in t.replace(' ','_'))+'.txt'
        open(os.path.join(out,fn),'wb').write(s); print(fn,len(s),s[:80])
    except Exception as e:
        print(t,'ERROR',e)
        if '429' in str(e): break
    sys.stdout.flush(); time.sleep(4)
