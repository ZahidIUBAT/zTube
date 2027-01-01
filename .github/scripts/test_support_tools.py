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
    def test_manual_update_not_hidden_by_personal_build_auto_update_flag(self):
        gradle=self.z.read('zTube/smarttubetv/build.gradle').decode()
        manual=next(line for line in gradle.splitlines() if 'buildConfigField "boolean", "MANUAL_RELEASE_CHECK"' in line)
        self.assertIn("project.hasProperty('fdroid')",manual)
        self.assertNotIn('zTubePersonalBuild',manual)
        self.assertIn('? "false" : "true"',manual)
        automatic=next(line for line in gradle.splitlines() if 'buildConfigField "boolean", "IN_APP_UPDATES"' in line)
        self.assertIn('|| zTubePersonalBuild',automatic)
        text=self.source('ui/settings/SettingsPages.java')
        row=next(line for line in text.splitlines() if 'R.string.manual_update_title' in line)
        self.assertIn('BuildConfig.MANUAL_RELEASE_CHECK',row)
        self.assertNotIn('isInAppUpdatesDisabled',row)
        self.assertIn('ManualReleaseCheck.show(page.requireActivity())',row)

    def test_player_task_and_callback_ownership(self):
        bridge=self.source('ui/playback/MiniPlayerBridge.java')
        expand=bridge.split('public static void expand(Context context)',1)[1].split('/** Close from',1)[0]
        self.assertNotIn('Build.VERSION',expand)
        self.assertIn('if (isActive())',expand)
        self.assertIn('Intent.FLAG_ACTIVITY_REORDER_TO_FRONT | Intent.FLAG_ACTIVITY_SINGLE_TOP',expand)
        self.assertNotIn('Intent.FLAG_ACTIVITY_NEW_TASK',expand)
        manager=self.z.read('zTube/common/src/main/java/com/liskovsoft/smartyoutubetv2/common/app/views/ViewManager.java').decode()
        self.assertIn('(!playerTarget || sInTaskPlayerLaunchEnabled)',manager)
        self.assertIn('ViewManager.setInTaskPlayerLaunchEnabled(true)',self.source('MobileMainApplication.java'))
        activity=self.source('ui/playback/MobilePlaybackActivity.java')
        self.assertIn('generation == mTransitionGeneration && mIsResumed',activity)
        self.assertIn('suspendMorphCallbacks();',activity.split('protected void onPause()',1)[1].split('protected void onStop()',1)[0])
        opening=activity.split('private void startOpenMorph(',1)[1].split('private MusicMiniTransition',1)[0]
        self.assertEqual(opening.count('if (!isCurrentTransition(generation)) return;'),2)
    def test_endpoint_has_one_visible_owner_during_handoff(self):
        source=self.source('ui/playback/MobilePlaybackActivity.java')
        # v94: outgoing frozen endpoint must not remain above the ready host during reorder.
        handoff=source.split('private void completeMiniHostHandoff(',1)[1].split('/** Channel navigation',1)[0]
        self.assertLess(handoff.index('mContainer.setVisibility(View.INVISIBLE)'),handoff.index('showHost.run()'))
        self.assertIn('!isCurrentTransition(generation)',handoff)
        self.assertIn('FrameGate.afterNextFrame(getWindow().getDecorView()',handoff)
        self.assertIn('resetMorph(!mMiniVisualRetired)',source)
        self.assertIn('setWindowBackdropAlpha(reveal ? 1f : 0f)',source)
        begin=source.split('private void beginMinimizeMorph()',1)[1].split('private void onDismissDragReleased',1)[0]
        self.assertLess(begin.index('MiniPlayerBridge.foldHostCard(null)'),begin.index('computeMorphTarget()'))
        self.assertIn('Rect exactEndpoint = MusicMiniGeometry.videoDestination(host)',source)

    def test_player_window_rendering_contract_covers_all_background_paths(self):
        source=self.source('ui/playback/MobilePlaybackActivity.java')
        surface=self.source('ui/playback/PlayerWindowSurface.java')
        self.assertIn('window.setFormat(PixelFormat.TRANSLUCENT)',surface)
        self.assertIn('getOpacity() { return PixelFormat.TRANSLUCENT; }',surface)
        self.assertNotIn('getDecorView().setBackgroundColor(',source)
        self.assertNotIn('getDecorView().setBackground(',source)
        self.assertIn('PlayerWindowSurface.install(getWindow(), backdrop, currentPlayerBackdropAlpha())',source)
        alpha=source.split('private void setWindowBackdropAlpha(float alpha)',1)[1].split('private void applyMorphCorners',1)[0]
        self.assertIn('PlayerWindowSurface.damage(getWindow())',alpha)
        self.assertNotIn('PlayerWindowSurface.pin(',alpha)

    def test_panel_rebuild_returns_transition_views_before_artwork_clear(self):
        panel=self.source('music/player/MusicPlayerPanel.java').split('public void rebuild()',1)[1]
        self.assertLess(panel.index('host.beforeRebuild()'),panel.index('images.clear(artwork)'))
        source=self.source('ui/playback/MobilePlaybackActivity.java')
        self.assertIn('public void beforeRebuild(){resetMorphForRebuild();}',source)
        for signature in ['public void onConfigurationChanged(Configuration newConfig)', 'protected boolean onThemeChanged(int night)']:
            body=source.split(signature,1)[1]
            self.assertLess(body.index('resetMorphForRebuild()'),body.index('mMusicPlayerPanel.rebuild()'))

    def test_artwork_request_completion_does_not_drop_moving_overlay(self):
        source=self.source('ui/playback/MusicMiniTransition.java')
        self.assertIn('refreshSharedArtwork();',source)
        self.assertIn('shared.replace(next,current);preview.useArtwork(source)',source)
        self.assertIn('source.getDrawable()!=expected',source)
        self.assertNotIn('Bitmap.create',source)

    def test_back_during_open_never_falls_through_to_finish(self):
        source=self.source('ui/playback/MobilePlaybackActivity.java')
        handler=source.split('private void handleBack()',1)[1].split('// ---------------------------------------------------------------------------------',1)[0]
        block=handler.split('if (mPlayer != null && (mMorphStartPending',1)[1].split('if (mBackPreview || canMinimizeByBack())',1)[0]
        self.assertIn('suspendMorphCallbacks();',block)
        self.assertIn('minimizeByBack();',block)
        self.assertIn('if (MiniPlayerBridge.isActive()) return;',block)
        self.assertNotIn('onFinish',block)
        self.assertNotIn('finish();',block)

    def test_host_entry_cannot_run_below_expanding_player(self):
        source=self.source('ui/playback/MobileMiniPlayerController.java')
        pause=source.split('public void onHostPause()',1)[1].split('public void onHostStop()',1)[0]
        self.assertIn('++mEntryGeneration;',pause)
        self.assertIn('mBar.animate().cancel()',pause)
        self.assertIn('generation != mEntryGeneration',source)
        self.assertIn('resetTransform(); // includes Y',source)
        self.assertIn('mBar.getHeight() * Math.abs(mBar.getScaleY())',source)

    def test_provider_autoplay_and_queue_origin_are_separate(self):
        base='zTube/common/src/main/java/com/liskovsoft/smartyoutubetv2/common/app/models/'
        suggestions=self.z.read(base+'playback/controllers/SuggestionsController.java').decode()
        self.assertIn('result = Video.fromAutoNext(getVideo())',suggestions)
        loader=self.z.read(base+'playback/controllers/VideoLoaderController.java').decode()
        self.assertIn('openVideoInt(Video.fromAutoNext(current))',loader)
        video=self.z.read(base+'data/Video.java').decode()
        self.assertIn('group.getType() == MediaGroup.TYPE_PLAYBACK_QUEUE',video)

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
