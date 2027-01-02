"""Archive-level release gates for the regular video player's requested cleanup."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
PHONE = 'zTube/smarttubetv/src/stmobile/'
JAVA = PHONE + 'java/com/newtube/mobile/'
COMMON = 'zTube/common/src/main/java/com/liskovsoft/smartyoutubetv2/common/'
ANDROID = '{http://schemas.android.com/apk/res/android}'


class PlayerCleanupTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def version(path):
            with zipfile.ZipFile(path) as archive:
                return int(archive.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
        cls.archive = zipfile.ZipFile(max(ROOT.glob('zTube*.zip'), key=version))
        cls.player = cls.read(JAVA + 'ui/playback/MobilePlaybackActivity.java')
        cls.menu = cls.player.split('private void openPlayerMenu()', 1)[1].split('private ', 1)[0]

    @classmethod
    def read(cls, name):
        return cls.archive.read(name).decode()

    @classmethod
    def tearDownClass(cls):
        cls.archive.close()

    def test_single_level_menu_with_promoted_native_actions(self):
        for entry in ('mobile_player_quality', 'mobile_player_audio_track', 'mobile_player_subtitles',
                      'mobile_lyrics_title', 'mobile_sleep_title', 'mobile_menu_repeat',
                      'mobile_menu_queue', 'mobile_player_speed'):
            self.assertIn(entry, self.menu)
        self.assertIn('openPlayerOption(R.id.action_repeat, true)', self.menu)
        self.assertIn('openPlayerOption(R.id.action_playback_queue, false)', self.menu)
        self.assertNotIn('openPlayerMoreMenu', self.player)
        self.assertNotIn('mobile_menu_more', self.menu)

    def test_menu_only_removals_do_not_delete_underlying_features(self):
        for entry in ('mobile_menu_zoom', 'mobile_menu_background', 'mobile_menu_save_playlist',
                      'mobile_menu_download', 'action_playlist_add'):
            self.assertNotIn(entry, self.menu)
        for implementation in ('onPinchZoom', 'setBackgroundAudioMode', 'action_playlist_add',
                               'onDownloadTapped', 'openBackgroundModeDialog'):
            self.assertIn(implementation, self.player)
        self.assertIn('class DownloadMenu', self.read(JAVA + 'downloads/DownloadMenu.java'))

    def test_removed_feature_source_and_entry_points_are_absent(self):
        names = self.archive.namelist()
        for folder in ('notes/', 'subtitles/', 'queue/', 'audio/'):
            self.assertFalse(any(name.startswith(JAVA + folder) for name in names), folder)
        for filename in ('SystemPipBridge.java', 'BackgroundModePolicy.java',
                         'OfflineFilesActivity.java', 'OfflineMetadata.java', 'QueuePlaybackMode.java'):
            self.assertFalse(any(name.endswith('/' + filename) for name in names), filename)
        for symbol in ('showTimestampNotes', 'showTranscriptSheet', 'showSidecarDisplayOptions',
                       'exportOfflineMetadata', 'showDeviceAudioEffects', 'toggleShuffleMode',
                       'enterPictureInPictureMode', 'setPictureInPictureParams', 'onPictureInPictureModeChanged'):
            self.assertNotIn(symbol, self.player)

    def test_manifest_cannot_enter_pip_or_start_deleted_tools(self):
        manifest = ET.fromstring(self.read(PHONE + 'AndroidManifest.xml'))
        for node in manifest.iter():
            self.assertNotEqual(node.get(ANDROID + 'supportsPictureInPicture'), 'true')
            name = node.get(ANDROID + 'name', '')
            self.assertNotIn('com.newtube.mobile.notes.', name)
            self.assertNotIn('com.newtube.mobile.queue.', name)
            self.assertNotIn('OfflineFilesActivity', name)

    def test_native_captions_lyrics_import_background_audio_and_mini_player_survive(self):
        for symbol in ('createSubtitleManager();', 'new Media3SubtitleManager(subtitleView)',
                       'toggleCaptions()', 'showCaptionsSheet()', 'LyricsFilesActivity.importLyrics',
                       'setBackgroundAudioMode(true)', 'MiniPlayerBridge'):
            self.assertIn(symbol, self.player)
        importer = self.read(JAVA + 'lyrics/LyricsFilesActivity.java')
        for symbol in ('ACTION_OPEN_DOCUMENT', '512 * 1024', 'LrcParser.parse(text)', 'LyricsCache.put'):
            self.assertIn(symbol, importer)
        # Explicit lyric interchange now has its own user-selected document route.
        # Import remains the default; no persistent grants or automatic sidecars return.
        self.assertIn('exporting?Intent.ACTION_CREATE_DOCUMENT:Intent.ACTION_OPEN_DOCUMENT', importer)
        self.assertIn('getBooleanExtra("export",false)', importer)
        self.assertIn('if(request!=(exporting?SAVE:OPEN))return;', importer)
        self.assertNotIn('takePersistableUriPermission', importer)
        self.assertNotIn('exportFiles', self.read(JAVA + 'lyrics/LyricsSheet.java'))

    def test_shuffle_removed_from_repeat_settings_and_playlist(self):
        for filename in (COMMON + 'utils/AppDialogUtil.java',
                         COMMON + 'app/models/playback/controllers/VideoLoaderController.java',
                         COMMON + 'app/models/playback/controllers/PlayerUIController.java',
                         JAVA + 'ui/settings/PlayerPages.java',
                         JAVA + 'ui/channel/MobileChannelUploadsActivity.java'):
            self.assertNotIn('PLAYBACK_MODE_SHUFFLE', self.read(filename))
            self.assertNotIn('QueuePlaybackMode', self.read(filename))
        self.assertIn('mPlaybackMode == 4 ? PlayerConstants.PLAYBACK_MODE_ALL',
                      self.read(COMMON + 'prefs/PlayerData.java'))
        self.assertNotIn('void onShuffle', self.read(JAVA + 'ui/channel/PlaylistHeaderAdapter.java'))


if __name__ == '__main__':
    unittest.main()
