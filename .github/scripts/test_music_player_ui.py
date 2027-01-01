"""Ensure the player-only adaptation cannot replace the existing Music feed."""
import hashlib
from browse_boundary import assert_browse_boundary
from pathlib import Path
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[2]
PHONE='zTube/smarttubetv/src/stmobile/java/com/newtube/mobile/'

class MusicPlayerUiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def version(path):
            with zipfile.ZipFile(path) as z:return int(z.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
        cls.z=zipfile.ZipFile(max(ROOT.glob('zTube*.zip'),key=version))
    @classmethod
    def tearDownClass(cls):cls.z.close()
    def read(self,name):return self.z.read(PHONE+name).decode()
    def test_browse_unchanged_except_reviewed_mini_card_patch(self):
        assert_browse_boundary(self,self.z.read(PHONE+'ui/browse/MobileBrowseActivity.java'))
    def test_feed_presenter_unchanged_and_video_provenance_reviewed(self):
        base='zTube/common/src/main/java/com/liskovsoft/smartyoutubetv2/common/'
        for path,sha in {
            'app/presenters/BrowsePresenter.java':'f707366da210973524c76115b4dd7dfb909ecb47330412b749a0f40cebd00d6a',
            'app/models/data/Video.java':'7d2efd98085a71f37f97298526a4e552635267763a9151bbf18fa443eb26f361',
        }.items():
            self.assertEqual(hashlib.sha256(self.z.read(base+path)).hexdigest(),sha)

    def test_panel_has_no_replacement_engine_or_provider(self):
        source=self.read('music/player/MusicPlayerPanel.java')
        for symbol in ('new ExoPlayer','MusicApi','MusicHomeActivity','startActivity','new MediaSession','onTouchEvent','setOnTouchListener'):
            self.assertNotIn(symbol,source)
        self.assertIn('host.action(action)',source)
        self.assertIn('removeCallbacks(tick)',source)
    def test_responsive_player_and_immutable_artwork_callbacks(self):
        source=self.read('music/player/MusicPlayerPanel.java')
        for symbol in ('controls.getMeasuredHeight()', 'getMeasuredHeight()-getPaddingTop()',
                       'MusicPlayerPolicy.splitFooter', 'requestGeneration=++artworkGeneration',
                       'final String requestedId=state.id,requestedArtwork=boundArtwork',
                       'artworkListener(requestGeneration,requestedId,requestedArtwork',
                       'if(generation!=artworkGeneration)return;', 'lyricsGesture=bounds.contains'):
            self.assertIn(symbol,source)
        self.assertNotIn('acceptArtworkColor(state.id,state.artwork',source)

    def test_normal_video_cc_uses_youtube_captions_not_lyrics(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        self.assertIn('mSubtitlesButton.setOnClickListener(v -> toggleCaptions());',source)
        self.assertNotIn('mSubtitlesButton.setOnClickListener(v -> showLyricsSheet());',source)
        start=source.index('mSubtitlesButton.setOnLongClickListener')
        self.assertIn('showCaptionsSheet();',source[start:start+180])
        start=source.index('private void toggleCaptions()')
        end=source.index('private void applyCaptionFormat',start)
        self.assertIn('applyCaptionFormat(FormatItem.SUBTITLE_NONE)',source[start:end])
        self.assertIn('showCaptionsSheet();',source[start:end])
        self.assertNotIn('showLyricsSheet()',source[start:end])

    def test_lyrics_menu_and_entry_point_are_music_only(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        self.assertIn('if (mMusicPresentation && lyricsVideo != null && lyricsVideo.videoId != null)',source)
        self.assertIn('private void showLyricsSheet(){if(!mMusicPresentation){showCaptionsSheet();return;}',source)
        self.assertIn('case LYRICS: showLyricsSheet();',source)
        panel=self.read('music/player/MusicPlayerPanel.java')
        self.assertIn('if(action==Action.LYRICS&&host.embeddedLyrics())',panel)

    def test_track_origin_is_not_inferred_from_title(self):
        source=self.read('music/player/MusicPlayerPolicy.java')
        self.assertIn('Video.PLAYBACK_ORIGIN_MUSIC',source)
        self.assertIn('origin == Video.PLAYBACK_ORIGIN_UNKNOWN',source)
        for symbol in ('getTitle','getAuthor','contains("music")'):self.assertNotIn(symbol,source)
    def test_explicit_opens_resolve_origin_before_return_or_playback(self):
        base='zTube/common/src/main/java/com/liskovsoft/smartyoutubetv2/common/'
        presenter=self.z.read(base+'app/presenters/PlaybackPresenter.java').decode()
        self.assertLess(presenter.index('video.resolveExplicitPlaybackOrigin();'),presenter.index('PlaybackSession.onTap(video.videoId)'))
        action=self.z.read(base+'app/presenters/dialogs/VideoActionPresenter.java').decode()
        self.assertLess(action.index('item.resolveExplicitPlaybackOrigin();'),action.index('playingReturn.bringToFront(item)'))
        self.assertIn('VideoGroup returned = VideoGroup.from(mediaGroup);',action)
        self.assertIn('openVideo(returned.get(0))',action)
        self.assertNotIn('Video.from(mediaGroup.getMediaItems().get(0))',action)
        returned=self.read('ui/playback/PlayingReturn.java')
        self.assertIn('player.isMusicPresentation()',returned)
        self.assertIn('tappedMusic != playingMusic',returned)

    def test_music_download_lookup_includes_audio_and_failure_without_changing_video_lookup(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        self.assertIn('if (mMusicPresentation) return registry.findForMusicPlayback(video.videoId, video.downloadId);',source)
        self.assertIn('registry.findDone(video.videoId, DownloadOption.KIND_VIDEO)',source)
        picker=self.read('downloads/DownloadPicker.java')
        self.assertEqual(picker.count('item.capturePlaybackOrigin(video);'),2)
        bridge=self.read('downloads/DownloadsBridge.java')
        self.assertIn('card.setPlaybackOrigin(',bridge)

    def test_music_does_not_run_covered_watch_progress_loops(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        start=source.index('private void startProgressUpdates()')
        end=source.index('private void stopProgressUpdates()',start)
        self.assertIn('stopProgressUpdates();',source[start:end])
        self.assertIn('mIsStopped || mMusicPresentation',source[start:end])
        for method in ('onLineTick','onProgressTick'):
            start=source.index('private void '+method+'()')
            self.assertIn('mMusicPresentation',source[start:start+260])
        start=source.index('private void syncMusicPresentation(')
        end=source.index('private com.newtube.mobile.music.player.MusicPlayerPanel.State musicPlayerState()',start)
        self.assertIn('startProgressUpdates();',source[start:end])
        panel=self.read('music/player/MusicPlayerPanel.java')
        self.assertIn('(state.playing || state.buffering) ? 250 : 1000',panel)

    def test_music_queue_and_repeat_retain_engine_ownership(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        for text in ('case REPEAT: showMusicRepeatSheet()', 'queue.replaceUpcoming(expected,current,upcoming)',
                     'item.fromQueue=true;mPresenter.onSuggestionItemClicked(item)',
                     'new com.newtube.mobile.music.player.MusicRepeatView('):
            self.assertIn(text,source)
        repeat=self.read('music/player/MusicRepeatView.java')
        self.assertIn('PlayerConstants.PLAYBACK_MODE_ALL,PlayerConstants.PLAYBACK_MODE_ONE,PlayerConstants.PLAYBACK_MODE_LIST',repeat)
        queue=self.read('music/player/MusicQueueView.java')
        self.assertIn('if(!fresh()){stale();return;}',queue)
        self.assertIn('host.replace(snapshot,current,next)',queue)
        for symbol in ('new ExoPlayer','MusicApi','setPlaybackMode','startActivity','MusicPlaybackService'):
            self.assertNotIn(symbol,queue)

    def test_music_management_actions_and_recycled_queue_are_lifecycle_guarded(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        for text in ('private boolean isCurrentMusicManagementSheet',
                     'mMusicManagementSheet.get()==sheet',
                     'if(!isCurrentMusicManagementSheet(sheet))return;',
                     'public boolean active(){return isCurrentMusicManagementSheet(sheet);}',
                     'sheet.setOnDismissListener(d->content.release())',
                     'generation!=renderedGeneration[0]||stateAtRender!=item.state',
                     'sheet.setOnDismissListener(d->{renderedGeneration[0]++',
                     'DownloadRegistry.instance(this).addListener(listener);render.run();'):
            self.assertIn(text,source)
        queue=self.read('music/player/MusicQueueView.java')
        for text in ('new ListView(context)', 'convert instanceof QueueRow',
                     'generation!=revision', 'snapshot.get(index)!=item',
                     'if(released||!host.active())return false;', 'list.setAdapter(null)',
                     'list.setSelectionFromTop', 'public void release()'):
            self.assertIn(text,queue)
        start=source.index('private void showMusicDownloadSheet()')
        end=source.index('private void showMusicQueueSheet()',start)
        download=source[start:end]
        self.assertNotIn('setOnShowListener',download)
        self.assertLess(download.index('showMusicManagementSheet(sheet)'),download.index('addListener(listener)'))
        self.assertIn('if(!isCurrentMusicManagementSheet(sheet)||!musicDownloadStillCurrent(item))',download)
        self.assertNotIn('new ScrollView',queue)
        # Held89 explicitly adds a visible-owner-only 1Hz reconcile, not a background poll.
        for text in ('!isAttachedToWindow()','!isShown()','getWindowVisibility()!=VISIBLE','!host.active()',
                     'main.removeCallbacks(reconcile)','refreshIfChanged();main.postDelayed(this,1000)'):
            self.assertIn(text,queue)

    def test_management_refinement_preserves_original_queue_owner_and_shared_sheet_presenter(self):
        with zipfile.ZipFile(ROOT/'.github/fixtures/baseline-1.17.83.zip') as baseline:
            path='zTube/common/src/main/java/com/liskovsoft/smartyoutubetv2/common/app/models/data/Playlist.java'
            self.assertEqual(self.z.read(path),baseline.read(path))
            original=baseline.read(PHONE+'ui/playback/MobilePlaybackActivity.java').decode()
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        def presenter(text):
            start=text.index('private void showPlayerSheet(BottomSheetDialog dialog)')
            end=text.index('private static final int LANDSCAPE_SHEET_TOP_GAP_DP',start)
            return text[start:end]
        self.assertEqual(presenter(source),presenter(original))

    def test_music_download_sheet_keeps_existing_action_owners_and_identity_guards(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        for symbol in ('DownloadRegistry.instance(this).find(item.id)==item', 'DownloadMenu.share(this,item)',
                       'DownloadMenu.delete(this,item)', 'MobileDownloadService.retry(this,item)',
                       'MobileDownloadService.cancel(this,item)', 'removeListener(listener)', 'addListener(listener)'):
            self.assertIn(symbol,source)
        view=self.read('music/player/MusicDownloadView.java')
        for forbidden in ('DownloadRegistry','DownloadStorage','MobileDownloadService','OkHttpClient','startActivity'):
            self.assertNotIn(forbidden,view)

    def test_existing_session_and_actions_are_reused(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        for symbol in ('syncMusicPresentation(item)','MusicPlayerPanel.Host','onRateTapped(R.id.action_thumbs_up)',
                       'case DOWNLOAD: showMusicDownloadSheet()', 'case LYRICS: showLyricsSheet()',
                       'case QUEUE: showMusicQueueSheet()',
                       'if (mMusicPresentation) return PlayerContainerLayout.SWIPE_NONE'):
            self.assertIn(symbol,source)
        self.assertNotIn('MusicHomeActivity.class',source)
    def test_music_minimizes_as_existing_audio_artwork_not_a_black_video(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        self.assertIn('return mQuickAudioOnly || mMusicPresentation;',source)
        self.assertIn('if (!mMusicPresentation && layoutOrientation() == Configuration.ORIENTATION_LANDSCAPE)',source)
        self.assertIn('if (mBackgroundAudioMode || mQuickAudioOnly || mMusicPresentation)',source)

    def test_mini_and_expanded_artwork_share_managed_cache_key(self):
        panel=self.read('music/player/MusicPlayerPanel.java');mini=self.read('ui/playback/MusicMiniCard.java')
        self.assertIn('onlyRetrieveFromCache(true)',panel)
        self.assertIn('.thumbnail(Glide.with(this).load(requestedArtwork)',panel)
        for source in (panel,mini):
            self.assertIn('.override(dp(48),dp(48)).centerCrop()',source)
            self.assertIn('.disallowHardwareConfig()',source)
        self.assertNotIn('Bitmap.createBitmap',panel)
    def test_music_timer_uses_guarded_management_owner(self):
        source=self.read('ui/playback/MobilePlaybackActivity.java')
        timer=source.split('private void showMusicSleepDialog()',1)[1].split('private void showSleepCountdown()',1)[0]
        self.assertIn('MusicSleepView.Host',timer);self.assertIn('isCurrentMusicManagementSheet(sheet)',timer)
        self.assertIn('sheet.setOnDismissListener(d->content.release())',timer)
        self.assertNotIn('MaterialAlertDialogBuilder',timer)

    def test_music_artwork_recovery_has_bounded_attempts_and_no_global_network_changes(self):
        panel=self.read('music/player/MusicPlayerPanel.java')
        for text in ('learnedArtwork', 'artworkAttempts<3', 'artworkRetryAt', 'generation==artworkGeneration', 'MusicPlayerPolicy.artworkFallback', '.error(images.load(fallback)'):
            self.assertIn(text,panel)
        with zipfile.ZipFile(ROOT/'.github/fixtures/baseline-1.17.89.zip') as old:
            name=PHONE+'NewTubeGlideModule.java';self.assertEqual(self.z.read(name),old.read(name))
        policy=self.read('music/player/MusicPlayerPolicy.java');self.assertIn('[A-Za-z0-9_-]{11}',policy)

    def test_music_palette_and_progress_do_not_rebuild_for_each_render(self):
        panel=self.read('music/player/MusicPlayerPanel.java')
        color=panel.split('void acceptArtworkColor(String',1)[1].split('public boolean collapseExpandedLyrics',1)[0]
        self.assertIn('MusicPalette.apply(this,before,after)',color);self.assertNotIn('rebuild()',color);self.assertNotIn('post(resize)',color)
        self.assertIn('glyphs.get(button)',panel);self.assertIn('stopProgressMotion()',panel)
        self.assertNotIn('R.string.music_player_buffering',panel)

    def test_music_track_swipe_is_scoped_and_stale_safe(self):
        swipe=self.read('music/player/MusicArtworkFrame.java')
        for text in ('Objects.equals(track,host.track())', 'host.active()', 'ACTION_CANCEL', 'getPointerCount()!=1', 'onWindowFocusChanged', 'requestDisallowInterceptTouchEvent'):
            self.assertIn(text,swipe)
        self.assertNotIn('new ExoPlayer',swipe)
        panel=self.read('music/player/MusicPlayerPanel.java');self.assertIn('!released&&resumed&&!lyricsMode',panel)

    def test_panel_owns_no_account_or_catalog(self):
        names=[n for n in self.z.namelist() if n.startswith(PHONE+'music/player/') and n.endswith('.java')]
        self.assertEqual({Path(n).name for n in names},
                         {'MusicPlayerPanel.java','MusicPlayerPolicy.java','MusicPlayerColors.java','MusicQueueView.java','MusicRepeatView.java','MusicDownloadView.java','MusicCollapseHeader.java','MusicControlFeedback.java','MusicSleepView.java','MusicPalette.java','MusicArtworkFrame.java'})
        source='\n'.join(self.z.read(n).decode() for n in names)
        for symbol in ('accessToken','refreshToken','YouTubeServiceManager','OkHttpClient','MusicPlaybackService'):
            self.assertNotIn(symbol,source)

if __name__=='__main__':unittest.main()
