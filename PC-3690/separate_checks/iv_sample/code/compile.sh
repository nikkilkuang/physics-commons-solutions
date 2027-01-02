#!/bin/bash
# compile instrumented builds: build/<tag>/iv/<entry> -> build/<tag>/tree_iv
set -e
B=$1
for tag in first vertices pooled shifted convex7 heat7; do
  entry=$(/usr/bin/python3 -I -c "import json;print(json.load(open('$B/../../box_final/solution/data/marked_tree/builds/$tag.json')).get('entry','pivot_marked_tree.cpp'))")
  /usr/bin/g++ -O3 -std=c++17 -UNDEBUG -ffp-contract=off -march=native "$B/$tag/iv/$entry" -o "$B/$tag/tree_iv" &
done
wait
ls -la $B/*/tree_iv
