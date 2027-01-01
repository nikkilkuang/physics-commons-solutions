import sys,urllib.request,urllib.parse,time,re
import xml.etree.ElementTree as ET
def q(s,n=25,sort='submittedDate'):
    u='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':s,'max_results':n,'sortBy':sort,'sortOrder':'descending'})
    r=urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'})
    d=urllib.request.urlopen(r,timeout=60).read()
    ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
    root=ET.fromstring(d)
    print('##',s,'total',root.find('o:totalResults',ns).text)
    for e in root.findall('a:entry',ns):
        print(e.find('a:published',ns).text[:10],e.find('a:id',ns).text.split('/abs/')[-1],'|',re.sub(r'\s+',' ',e.find('a:title',ns).text),'|',', '.join(a.find('a:name',ns).text for a in e.findall('a:author',ns))[:120])
if __name__=='__main__':
    for i,s in enumerate(sys.argv[2:]):
        if i: time.sleep(4)
        q(s,int(sys.argv[1]))
