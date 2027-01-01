"""Archive ownership gates for the device-report-driven lifecycle follow-up."""
from pathlib import Path
import unittest,zipfile
ROOT=Path(__file__).resolve().parents[2]
BASE='zTube/smarttubetv/src/stmobile/java/com/newtube/mobile/'
class PlayerResourcesTest(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  def version(path):
   with zipfile.ZipFile(path) as z:return int(z.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
  cls.z=zipfile.ZipFile(max(ROOT.glob('zTube*.zip'),key=version))
 @classmethod
 def tearDownClass(cls):cls.z.close()
 def read(self,name):return self.z.read(BASE+name).decode()
 def test_paused_windows_unregister_and_invalidate_callbacks(self):
  s=self.read('diagnostics/LiveCapture.java');self.assertIn('visible.remove(activity);detach(activity);event(CaptureStats.Event.APP_PAUSE)',s);self.assertIn('!registration.active',s);self.assertIn('registration.active=false;window.removeOnFrameMetricsAvailableListener',s)
 def test_only_timestamp_identity_can_suppress(self):
  s=self.read('diagnostics/FrameIdentity.java');self.assertIn('intendedNs<=0||actualNs<=0',s);self.assertIn('intended[i]==intendedNs&&actual[i]==actualNs',s);self.assertNotIn('duration',s.split('final class',1)[1]);self.assertIn('new long[64]',s)
 def test_snapshots_preserve_geometry_with_bounded_pixels(self):
  s=self.read('ui/playback/TransitionSnapshot.java');self.assertIn('640d/width,360d/height',s);self.assertIn('canvas.scale',s)
  bridge=self.read('ui/playback/PlayerTransitionBridge.java');self.assertIn('TransitionSnapshot.capture(source',bridge);self.assertIn('new Rect(location[0], location[1]',bridge)
 def test_application_image_owner_released_before_handoff(self):
  s=self.read('ui/playback/MobilePlaybackActivity.java').split('private void showHandoffStill(Bitmap frame)',1)[1].split('private void hideVideoStill()',1)[0];self.assertLess(s.index('clear(mVideoStill)'),s.index('setImageBitmap(frame)'))
 def test_music_does_not_start_covered_video_still_request(self):
  s=self.read('ui/playback/MobilePlaybackActivity.java');block=s.split('private void maybeShowLoadingStill(Video item)',1)[1].split('private ',1)[0];self.assertIn('if (mMusicPresentation || item == null',block)
  transition=self.read('ui/playback/MusicMiniTransition.java');self.assertIn('},false)',transition);self.assertIn('preview.releaseArtwork()',transition)
 def test_pause_suspend_resume_restart_and_destroy_release(self):
  s=self.read('ui/playback/MobilePlaybackActivity.java');pause=s.split('protected void onPause()',1)[1].split('protected void onStop()',1)[0];self.assertIn('stopProgressUpdates()',pause);self.assertIn('cancelAutoHide()',pause)
  resume=s.split('protected void onResume()',1)[1].split('private void clearBackdropForMorphStart()',1)[0];self.assertIn('startProgressUpdates()',resume)
  destroy=s.split('protected void onDestroy()',1)[1].split('private boolean mDismissDragActive',1)[0];self.assertIn('mCloseAnimator.cancel()',destroy);self.assertIn('resetMorph()',destroy);self.assertIn('LAYER_TYPE_NONE',destroy)

 def test_hidden_auto_hide_cannot_be_rearmed_by_late_player_events(self):
  s=self.read('ui/playback/MobilePlaybackActivity.java');arm=s.split('private void armAutoHide()',1)[1].split('private ',1)[0];self.assertIn('mIsResumed && !mIsStopped && !mMusicPresentation',arm)
  tick=s.split('private void onAutoHideTick()',1)[1].split('private ',1)[0];self.assertIn('!mIsResumed || mMusicPresentation',tick)
