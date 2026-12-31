"""Print title, dates, authors and full abstract of given arXiv ids (one request). Usage: python3 arxiv_abstracts.py id1 id2 ..."""
import sys, urllib.request, urllib.parse, re, html
u='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(id_list=','.join(sys.argv[1:]),max_results=len(sys.argv)))
s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=30).read().decode()
for e in re.findall(r'<entry>(.*?)</entry>',s,re.S):
    g=lambda t:html.unescape(re.sub(r'\s+',' ',re.search(rf'<{t}[^>]*>(.*?)</{t}>',e,re.S).group(1)).strip())
    print('\n##',g('id').split('/')[-1],'|',g('published')[:10],'| updated',g('updated')[:10],'|',g('title'),'|',', '.join(re.findall(r'<name>(.*?)</name>',e)),'\n  ',g('summary'))
