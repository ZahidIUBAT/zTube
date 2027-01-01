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
  with zipfile.ZipFile(ROOT/'.github/fixtures/baseline-1.17.78.zip') as baseline:
   for name in ('mobile_mini_player_overlay.xml','activity_mobile_browse.xml'):
    path='zTube/smarttubetv/src/stmobile/res/layout/'+name
    self.assertEqual(baseline.read(path),self.z.read(path))

 def test_music_transition_is_separate_from_video_surface_morph(self):
  path=BASE+'ui/playback/MusicMiniTransition.java'
  if path not in self.z.namelist():self.skipTest('pre-full-width candidate')
  source=self.read('ui/playback/MobilePlaybackActivity.java')
  self.assertIn('if(mMusicPresentation){prepareMusicMiniTransition(null);return;}',source)
  self.assertIn('applyMusicMiniTransition(f);return;',source)
  self.assertIn('boolean videoEntry=animateFromPlayer&&!MiniPlayerBridge.isMusicPresentation();',self.read('ui/playback/MobileMiniPlayerController.java'))
  for file in ('MusicMiniTransition.java','MusicMiniGeometry.java'):
   s=self.read('ui/playback/'+file)
   for forbidden in ('new ExoPlayer','new MediaSession','postDelayed','new Handler','new Timer','startActivity'):self.assertNotIn(forbidden,s)

 def test_header_drag_is_music_header_only_and_has_no_playback_owner(self):
  path=BASE+'music/player/MusicCollapseHeader.java'
  if path not in self.z.namelist():self.skipTest('pre-header-gesture candidate')
  panel=self.read('music/player/MusicPlayerPanel.java');header=self.z.read(path).decode()
  self.assertIn('MusicCollapseHeader header=new MusicCollapseHeader',panel)
  self.assertEqual(panel.count('new MusicCollapseHeader('),1)
  self.assertNotIn('setOnTouchListener',panel)
  for symbol in ('new ExoPlayer','new MediaSession','postDelayed','new Handler','startActivity','host.action','MusicApi'):
   self.assertNotIn(symbol,header)
  activity=self.read('ui/playback/MobilePlaybackActivity.java')
  self.assertIn('if(!mMusicPresentation||!mIsResumed',activity)
  self.assertIn('protected void onPause() {\n        cancelMusicHeaderCollapse();',activity)
  self.assertIn('mMusicHeaderDragging=false;mMusicHeaderSettling=false;',activity)
  self.assertIn('if(commit&&mMusicPresentation&&mIsResumed&&!isFinishing()&&!isDestroyed())minimizeByDrag();',activity)
