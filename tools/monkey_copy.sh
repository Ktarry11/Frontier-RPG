#!/bin/bash
# A copy of the game for tools/monkey_play.py to break: its own code, data and saves, and the pictures shared.
#   bash tools/monkey_copy.sh /tmp/mk1
set -e
SRC="$(cd "$(dirname "$0")/.." && pwd)"; DST="$1"; mkdir -p "$DST"
(cd "$SRC" && tar cf - --exclude=./.git --exclude=./assets --exclude=./docs --exclude='./data/saves/*' --exclude=__pycache__ .) | tar xf - -C "$DST"
ln -sfn "$SRC/assets" "$DST/assets"; mkdir -p "$DST/data/saves"
echo "$DST"
