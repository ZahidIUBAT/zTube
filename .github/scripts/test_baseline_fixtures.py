"""Keep minimal historical regression fixtures byte-identical to their recorded originals."""
import hashlib
import json
from pathlib import Path
import unittest
import zipfile

FIXTURES = Path(__file__).resolve().parents[1] / 'fixtures'


class BaselineFixturesTest(unittest.TestCase):
    def test_archives_and_entries_match_recorded_digests(self):
        manifest = json.loads((FIXTURES / 'baselines.json').read_text())
        self.assertEqual(set(manifest), {p.name for p in FIXTURES.glob('baseline-*.zip')})
        for name, record in manifest.items():
            with self.subTest(fixture=name):
                path = FIXTURES / name
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), record['fixture_sha256'])
                with zipfile.ZipFile(path) as archive:
                    self.assertIsNone(archive.testzip())
                    self.assertEqual(set(archive.namelist()), set(record['entries']))
                    for entry, digest in record['entries'].items():
                        self.assertEqual(hashlib.sha256(archive.read(entry)).hexdigest(), digest)
