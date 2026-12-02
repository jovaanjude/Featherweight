#!/bin/bash
# usage: lab-run.sh DEST_DIR [ENV=VAL ...]   (runs in ~/fight-lab only)
set -u
cd ~/fight-lab || exit 1
export PATH=$HOME/.local/bin:$PATH
dest=$1; shift
mkdir -p "$dest"
env "$@" make fight > "$dest/console.log" 2>&1; rc=$?
run=$(tr '\r' '\n' < "$dest/console.log" | grep -oP 'saved run: \K\S+')
if [ $rc -eq 0 ] && [ -n "$run" ]; then cp fight-card.md fight-card.json "$dest/"; cp -a "$run" "$dest/run"; fi
echo "$(TZ=Asia/Kolkata date +%H:%M) rc=$rc $dest :: $(tr '\r' '\n' < "$dest/console.log" | grep -E '^error|vs stock' | tail -1)"
