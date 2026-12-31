#!/bin/zsh
# Runs Godot with the real graphics card, but without a window and without coming to the front.
# Use:  SIZE=1200x1200 zsh run.sh --path /path/to/project [scene or --script file] [-- own options]
# The script or scene must save its own pictures and call get_tree().quit() at the end.
here=${0:A:h}; size=${SIZE:-1200x1200}; tmp=$(mktemp -d); mkdir $tmp/home
python3 "$here/listener.py" ${size%x*} ${size#*x} $tmp/port & l=$!
for i in {1..100}; do [ -s $tmp/port ] && break; sleep .05; done
[ -s $tmp/port ] || { echo "The listener didn't start"; kill $l; exit 1; }
HOME=$tmp/home /Applications/Godot.app/Contents/MacOS/Godot --embedded --remote-debug tcp://127.0.0.1:$(cat $tmp/port) --wid 1 --editor-pid $$ --resolution $size --audio-driver Dummy "$@" </dev/null & g=$!
trap 'kill $g $l 2>/dev/null' INT TERM
wait $g; code=$?; kill $l 2>/dev/null; rm -rf $tmp; exit $code
