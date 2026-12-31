"""Recovery guard: keep regular navigation unchanged while the Music replacement is withdrawn."""
import hashlib
from browse_boundary import assert_browse_boundary
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
ANDROID = '{http://schemas.android.com/apk/res/android}'


class MusicNavigationBoundaryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def version(path):
            with zipfile.ZipFile(path) as archive:
                return int(archive.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
        cls.archive = zipfile.ZipFile(max(ROOT.glob('zTube*.zip'), key=version))

    @classmethod
    def tearDownClass(cls):
        cls.archive.close()

    def source(self, suffix):
        return self.archive.read('zTube/smarttubetv/src/stmobile/' + suffix)

    def test_browse_shell_matches_recovery_except_removed_pip_hook(self):
        source = self.source('java/com/newtube/mobile/ui/browse/MobileBrowseActivity.java')
        assert_browse_boundary(self,source)

    def test_standalone_music_components_are_disabled(self):
        manifest = ET.fromstring(self.source('AndroidManifest.xml'))
        components = {node.get(ANDROID + 'name'): node for node in manifest.find('application')}
        for name in ('MusicHomeActivity', 'MusicPlaybackService'):
            node = components['com.newtube.mobile.music.catalog.' + name]
            self.assertEqual(node.get(ANDROID + 'enabled'), 'false')
            self.assertEqual(node.get(ANDROID + 'exported'), 'false')

    def test_video_player_has_no_manual_music_overlay_entry(self):
        source = self.source('java/com/newtube/mobile/ui/playback/MobilePlaybackActivity.java').decode()
        self.assertNotIn('showMusicView', source)
        self.assertNotIn('mMusicView', source)
        self.assertNotIn('MusicHomeActivity.class', source)


if __name__ == '__main__':
    unittest.main()
