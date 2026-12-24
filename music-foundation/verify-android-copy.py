#!/usr/bin/env python3
"""Canonical foundation must match the exact Java compiled into the newest Android archive."""
import pathlib, zipfile
root = pathlib.Path(__file__).resolve().parent.parent
archives = list(root.glob('zTube*.zip'))
def version(path):
    with zipfile.ZipFile(path) as archive:
        return int(archive.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
with zipfile.ZipFile(max(archives, key=version)) as archive:
    for source in (root / 'music-foundation/src/main/java/com/newtube/music').glob('*.java'):
        target = 'zTube/smarttubetv/src/stmobile/java/com/newtube/music/' + source.name
        assert archive.read(target) == source.read_bytes(), source.name + ' differs from Android copy'
print('Android archive and canonical music core are byte-identical')
