# N2: d = 4 with the two higher cubic terms, single powers at the common width of d_n
import sys; sys.path.insert(0,'./src'); from gls import Data,Fit
X=Data(4,['1','0'],[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=.8,Lmin=24)); Q=['q~.3','h~.3']; S=(.0025,.005,.0075,.01,.015,.02,.03,.04,.05,.07,.1); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; C=['cw','c4~.3']
a=F.run(PT+Q,sds=S); w=F.run(['iw']+C+Q,sds=S); wc=F.run(['iw']+C+Q,sds=(a['sd'],)); print('a',a['alpha'],a['c2'],a['sd'],'kw own',w['alpha'],w['c2'],w['sd'],'kw common',wc['alpha'],wc['c2'])
for q in (1.5,1.6,1.65,1.7,1.8): o=F.run([f'i{q}']+C+Q,sds=S); c=F.run([f'i{q}']+C+Q,sds=(a['sd'],)); print(q,'own',round(o['alpha'],4),round(o['c2'],1),o['sd'],'common',round(c['alpha'],4),round(c['c2'],1),'diff',round(c['c2']-a['c2'],1))
