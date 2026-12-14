#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")/.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
find music-foundation/src -name '*.java' > "$work/sources"
javac --release 11 -Xlint:all -Werror -d "$work/classes" @"$work/sources"
java -ea -cp "$work/classes" com.newtube.music.MusicFoundationTest
