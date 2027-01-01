"""Exact reviewed mini-card exception; the rest of Browse stays byte-identical to held78."""
import difflib
import hashlib
from pathlib import Path
import zipfile
ROOT = Path(__file__).resolve().parents[2]
PATH = 'zTube/smarttubetv/src/stmobile/java/com/newtube/mobile/ui/browse/MobileBrowseActivity.java'
def assert_browse_boundary(case, source):
    with zipfile.ZipFile(ROOT / '.github/fixtures/baseline-1.17.78.zip') as archive:
        baseline = archive.read(PATH)
    case.assertEqual(hashlib.sha256(baseline).hexdigest(),
                     'ab135c5b426505dacecc517a678d42ecaf91804673dab1f80c9d0c61b223542f')
    if source == baseline:
        return
    diff = ''.join(difflib.unified_diff(baseline.decode().splitlines(True), source.decode().splitlines(True),
                                       fromfile='held78/Browse', tofile='mini79/Browse'))
    reviewed = [(ROOT / '.github/fixtures' / name).read_text()
                for name in ('browse-mini79.patch', 'browse-mini80.patch')]
    case.assertIn(diff, reviewed, 'Unreviewed Browse change outside the exact mini-player patches')
