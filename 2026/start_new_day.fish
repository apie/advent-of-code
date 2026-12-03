#!/usr/bin/fish
set LATEST_DAY 1 # default 1 if not files present
# find latest python file and extract day number
test -f d01.py; and set LATEST_DAY (ls -1 d*.py | tail -n1 | cut -d'.' -f1 | cut -d'd' -f2-)
set LATEST_DAY (printf "%d" "$LATEST_DAY")
set DAY (expr $LATEST_DAY + 1)
echo Starting new day $DAY
set PADDAY (printf "%02d" "$DAY")
test $PADDAY -gt 0; or exit 1
set DAYFILE d"$PADDAY".py
test -f $DAYFILE; or cp TEMPLATE.py $DAYFILE
../get_problem.bash (basename (pwd)) $DAY
../get_input.bash (basename (pwd)) $DAY
git add $DAYFILE
