#!/bin/bash
# start|stop the two processes of a ghostramp run:  grctl.sh start OUT POOL | stop OUT       (environment variables are passed on)
O=$2; N=$(basename $O)
if [ "$1" = start ]; then mkdir -p $O; rm -f $O/STOP; for g in 0 1; do CPUS=$((g*8))-$((g*8+7)) setsid nohup bash code/keep.sh $g $O logs/${N}_g$g.log python code/ghostramp.py $O $g 2 48 $3 > /dev/null 2>&1 & done; sleep 1; pgrep -fc "python code/ghostramp.py $O "
else touch $O/STOP; for k in $(seq 60); do pgrep -f "python code/ghostramp.py $O " > /dev/null || break; sleep 2; done; echo "stopped after $((2*k)) s"; fi
