#!/bin/bash
# ends one process of a search by its stop file (a GPU process must not be killed in the middle of a kernel: the other clients of the multi-process service may fail then):  rankstop.sh RANK OUT
touch $2/STOP$1; for k in $(seq 90); do pgrep -f "python code/ghostramp.py $2 $1 " > /dev/null || break; sleep 1; done; rm -f $2/STOP$1; echo "stopped after $k s"
