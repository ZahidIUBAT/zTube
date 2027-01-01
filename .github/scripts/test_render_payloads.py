import base64
import hashlib
import tempfile
import unittest
from pathlib import Path
from render_payloads import payloads, PART_SIZE, MAX_PARTS


class RenderPayloadTest(unittest.TestCase):
    def make(self, raw):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / "music-player-example.png"
        path.write_bytes(raw)
        return path

    def test_small_image_keeps_original_single_check_format(self):
        result = payloads(self.make(b"small png bytes"), "source-sha", 123)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Music player render review: music-player-example")
        self.assertTrue(result[0]["output"]["text"].startswith("PNG_BASE64\n"))
        self.assertEqual(result[0]["head_sha"], "source-sha")

    def test_large_image_is_losslessly_numbered_and_digest_bound(self):
        raw = bytes(range(256)) * 400
        result = payloads(self.make(raw), "source-sha", 123)
        self.assertGreater(len(result), 1)
        reconstructed = b""
        for index, item in enumerate(result, 1):
            prefix, part = item["output"]["text"].split("\n", 1)
            self.assertEqual(prefix, f"PNG_BASE64_PART {index}/{len(result)}")
            self.assertIn(f"[part {index} of {len(result)}]", item["name"])
            self.assertIn(hashlib.sha256(raw).hexdigest(), item["output"]["summary"])
            self.assertIn("Source run 123", item["output"]["summary"])
            self.assertLessEqual(len(part), PART_SIZE)
            self.assertLess(len(item["output"]["text"]), 60000)
            reconstructed += base64.b64decode(part)
        self.assertEqual(raw, reconstructed)

    def test_boundary_image_needs_only_one_part(self):
        self.assertEqual(len(payloads(self.make(b"x" * (PART_SIZE * 3 // 4)), "sha", 1)), 1)

    def test_oversized_image_fails_instead_of_uploading_unbounded_parts(self):
        with self.assertRaises(ValueError):
            payloads(self.make(b"x" * (PART_SIZE * MAX_PARTS)), "sha", 1)


if __name__ == "__main__":
    unittest.main()
