"""Candidate packaging/privacy/navigation invariants; Android tests cover runtime models/gestures."""
import unittest
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
BASE='zTube/smarttubetv/src/stmobile/'
class SupportToolsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def version(path):
            with zipfile.ZipFile(path) as z:return int(z.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
        cls.z=zipfile.ZipFile(max(ROOT.glob('zTube*.zip'),key=version))
    @classmethod
    def tearDownClass(cls):cls.z.close()
    def source(self,path):return self.z.read(BASE+'java/com/newtube/mobile/'+path).decode()
    def test_tools_follow_about(self):
        text=self.source('ui/settings/SettingsPages.java')
        self.assertLess(text.index('versionLine(context), ABOUT'),text.index('R.string.manual_update_title'))
        self.assertIn('ManualReleaseCheck.show(page.requireActivity())',text)
    def test_opt_in_sampling_and_fixed_events(self):
        text=self.source('diagnostics/LiveCapture.java')
        self.assertIn('if(running||saving||minutes<0||minutes>30)return false',text)
        self.assertIn('minutes==0?30:minutes',text)
        self.assertIn('new HandlerThread("live-capture")',text)
        self.assertIn('removeOnFrameMetricsAvailableListener',text)
        self.assertIn('quitSafely()',text)
        self.assertNotIn('android.util.Log',text)
        model=self.source('diagnostics/CaptureStats.java')
        self.assertIn('MAX_SAMPLES=1801,MAX_EVENTS=4000',model)
        self.assertIn('void event(long now,Event event)',model)
        self.assertIn('NOT proof of visible flicker',model)
    def test_document_export_is_not_exported_component(self):
        import xml.etree.ElementTree as E
        root=E.fromstring(self.z.read(BASE+'AndroidManifest.xml'))
        ns='{http://schemas.android.com/apk/res/android}'
        activity=next(a for a in root.findall('application/activity') if a.get(ns+'name','').endswith('.LiveCaptureActivity'))
        self.assertEqual('false',activity.get(ns+'exported'))
        text=self.source('diagnostics/LiveCaptureActivity.java')
        self.assertIn('Intent.ACTION_CREATE_DOCUMENT',text)
        self.assertIn('protected boolean isBackStackScreen(){return false;}',text)
    def test_mini_expansion_exposes_before_geometry(self):
        text=self.source('ui/playback/MobilePlaybackActivity.java').split('} else if (fromMini && mContainer != null)',1)[1].split('} else {\n            MiniPlayerBridge.foldHostCard',1)[0]
        self.assertLess(text.index('if(mMusicPresentation)mContainer.setVisibility(View.VISIBLE)'),text.index('computeMorphTarget(miniBounds)'))
        self.assertLess(text.index('applyMorph(1f)'),text.index('FrameGate.afterNextFrame'))
