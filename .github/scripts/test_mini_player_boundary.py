"""Guards for Music-only presentation and selectively reviewed surface integration."""
from pathlib import Path
import unittest
import zipfile
from browse_boundary import assert_browse_boundary
ROOT=Path(__file__).resolve().parents[2]
BASE='zTube/smarttubetv/src/stmobile/java/com/newtube/mobile/'
class MiniPlayerBoundaryTest(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  def version(path):
   with zipfile.ZipFile(path) as z:return int(z.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
  cls.z=zipfile.ZipFile(max(ROOT.glob('zTube*.zip'),key=version))
 @classmethod
 def tearDownClass(cls):cls.z.close()
 def read(self,path):return self.z.read(BASE+path).decode()
 def test_boundary_rejects_unreviewed_browse_changes(self):
  source=self.z.read(BASE+'ui/browse/MobileBrowseActivity.java')
  assert_browse_boundary(self,source)
  with self.assertRaises(AssertionError):assert_browse_boundary(self,source+b'\n// unrelated navigation edit\n')
 def test_music_view_has_no_independent_playback_or_timer(self):
  path=BASE+'ui/playback/MusicMiniCard.java'
  if path not in self.z.namelist():self.skipTest('pre-mini candidate')
  s=self.z.read(path).decode()
  for forbidden in ('new ExoPlayer','new MediaSession','postDelayed','new Handler','new Timer','startActivity','getTitle().contains'):
   self.assertNotIn(forbidden,s)
  self.assertIn('owner!=null&&owner.isMusicPresentation()',s)
  for action in ('mobile_mini_play_pause','mobile_mini_close','bar.performClick()'):self.assertIn(action,s)
 def test_normal_video_mini_layouts_are_unchanged(self):
  with zipfile.ZipFile(ROOT/'zTube-v1.17.78-Source.zip') as baseline:
   for name in ('mobile_mini_player_overlay.xml','activity_mobile_browse.xml'):
    path='zTube/smarttubetv/src/stmobile/res/layout/'+name
    self.assertEqual(baseline.read(path),self.z.read(path))
