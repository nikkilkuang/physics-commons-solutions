import subprocess,sys
T=lambda: subprocess.run(['date','-u','+%FT%TZ'],capture_output=True,text=True).stdout.strip()
with open('/workspace/log.md','a') as f:
    for e in open(sys.argv[1]).read().strip().split('\n\n'): f.write('- %s %s\n'%(T(),e.replace('\n',' ')))
