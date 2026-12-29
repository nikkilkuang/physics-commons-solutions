#!/bin/bash
# writes the final report with the numbers of my runs
python3 -I /tmp/refI_round4/mine/write_report.py "END=$(date -u '+%H:%M UTC')" "NS=420" "ZB=2.2914, seed 112" "STATE=06:14 UTC" "NFINE=192" \
 "EXC=4e-7 in one of them (seed 170 at order 4)" \
 "REDO=113 saved rows with last order 6 computed again (91 of \`..._large_000.csv\`, 22 of \`..._large_140.csv\`): all equal; 67 other cases at order 4" \
 "PEND=seeds 280-291 (6 with f, amplitude up to 10^1.5; 6 rough), unchanged script: all 12 resolved (10 with order 6, 2 with order 10), excess 0 in all, smallest value / maximum -5.3e-4, largest value of abs(zbar^e)/R 2.23, no critical point outside; raw counts also 0" \
 "MINRES=-0.22 percent (seed 188)" \
 "UPDATE=Random surfaces with seeds 280-419: the announced update of README.md and of the saved lists had not appeared at my last look ($(date -u '+%H:%M UTC')). Of these 140 cases I computed 12 (Section 5). After the update the README table, the paragraph after it, and in \`carryover.md\` the numbers \"420\" and \"2.29\" after Lemma B.4 should be compared with the lists once more (\`check_random_surfaces.py --report\` prints all of them)."
