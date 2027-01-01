"""Own axis calibration of the M=10 figure of arXiv:1412.5680: positions of tick labels/ticks -> linear fit; compare with the constants used in digitize_1412.py. usage: python3 -I r3_16_axis.py file.pdf"""
import sys; sys.path.append('~/.local/lib/python3.12/site-packages')
import pymupdf
p=pymupdf.open(sys.argv[1])[0]; W=p.get_text('words')
nums=[(w[4],(w[0]+w[2])/2,(w[1]+w[3])/2) for w in W if w[4].replace('.','').isdigit()]
print(nums[:30]); dr=p.get_drawings(); print(len(dr),[ (len(d['items']),d['rect']) for d in dr][:8])
