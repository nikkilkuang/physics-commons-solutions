#!/usr/bin/env python3
"""runs forms.py on the d=2 data with the errors of the data of another dimension (ERRLIKE=D): is the form right when the data are weighted as at d=D? usage: errlike.py [models] [D] [smallest L] [largest L]"""
import os,subprocess,sys
a=sys.argv[1:]+['1,0','5','16','48'][len(sys.argv)-1:]
print(subprocess.run([sys.executable,'./src/forms.py','2',a[0],a[2],'0.8','','0.3869',a[3]],capture_output=True,text=True,env=dict(os.environ,ERRLIKE=a[1])).stdout)
