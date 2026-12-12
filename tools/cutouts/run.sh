#!/bin/bash
# batches of 120 so memory is released between processes; stop at LIMIT pool ranks
cd /home/claude/cut2
while true; do
  before=$(ls masks | wc -l)
  node cut.js ${LIMIT:-4000} --batch >> cut.out 2>&1
  after=$(ls masks | wc -l)
  [ "$after" = "$before" ] && break
done
echo ALLDONE >> cut.out
