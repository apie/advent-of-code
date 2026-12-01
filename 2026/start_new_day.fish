#!/usr/bin/fish
set DAY "$argv"
set PADDAY (printf "%02d" "$DAY")
test $PADDAY -gt 0; or exit 1
set DAYFILE d"$PADDAY".py
stat -t $DAYFILE; or cp TEMPLATE.py $DAYFILE
../get_problem.bash (basename (pwd)) $DAY
../get_input.bash (basename (pwd)) $DAY
git add $DAYFILE
