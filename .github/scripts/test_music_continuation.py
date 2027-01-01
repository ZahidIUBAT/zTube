"""Held Music continuation: ownership/privacy guards supplement executable Android tests."""
import unittest
import zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BASE = 'zTube/smarttubetv/src/stmobile/java/com/newtube/mobile/'

class MusicContinuationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def version(path):
            with zipfile.ZipFile(path) as z:
                return int(z.read('zTube/BUILD_VERSION.txt').decode().splitlines()[1])
        cls.z = zipfile.ZipFile(max(ROOT.glob('zTube*.zip'), key=version))
    @classmethod
    def tearDownClass(cls):
        cls.z.close()
    def read(self, name):
        return self.z.read(BASE + name).decode()
    def test_explicit_word_timing_is_bounded_and_not_generated(self):
        parser = self.read('lyrics/LrcParser.java')
        for token in ['MAX_WORDS_PER_LINE=512', 'MAX_WORDS=16000', 'expandedChars>MAX_CHARS*2', 'Pattern.compile("<"+STAMP+">")']:
            self.assertIn(token, parser)
        self.assertNotIn('android.', parser)
        highlighter = self.read('lyrics/LyricsWordHighlighter.java')
        self.assertIn('if(position>=marker)', highlighter)
        self.assertNotIn('duration/', highlighter)
    def test_excerpt_sharing_is_bounded_explicit_and_stale_safe(self):
        selection = self.read('lyrics/LyricsSelection.java')
        self.assertIn('MAX_LINES=6,MAX_CHARS=2000', selection)
        sheet = self.read('lyrics/LyricsSheet.java')
        share = sheet.split('private void shareSelected()', 1)[1].split('private void styleLine', 1)[0]
        for token in ['!selection.belongsTo(document)', '!current(video.videoId)', 'Intent.ACTION_SEND', 'setType("text/plain")', 'revision!=LyricsCache.revision()']:
            self.assertIn(token, share)
        self.assertNotIn('EXTRA_STREAM', share)
        self.assertNotIn('LyricsLookup', share)
    def test_queue_undo_uses_original_owner_and_identity_snapshot(self):
        queue = self.read('music/player/MusicQueueView.java')
        for token in ['host.replace(expected,owner,previous)', 'host.current()!=undoCurrent', 'actual.get(n)!=undoExpected.get(n)', 'main.removeCallbacks(expireUndo)', 'undoUntil']:
            self.assertIn(token, queue)
        self.assertNotIn('new ExoPlayer', queue)
    def test_native_seek_changes_use_existing_host_and_reject_old_views(self):
        panel = self.read('music/player/MusicPlayerPanel.java')
        handler = panel.split('public void onProgressChanged(SeekBar bar', 1)[1].split('public void onStopTrackingTouch', 1)[0]
        self.assertIn('bar!=seek', handler)
        self.assertIn('Objects.equals(boundId,latest.id)', handler)
        self.assertIn('host.seek(latest.id,MusicPlayerPolicy.seekPosition(value,latest.duration))', handler)
        self.assertNotIn('setContentDescription(', panel)
    def test_local_edit_uses_cache_compare_and_swap(self):
        cache = self.read('lyrics/LyricsCache.java')
        self.assertIn('synchronized boolean replaceIfUnchanged', cache)
        self.assertIn('Objects.equals(current.text,expected.text)', cache)
        sheet = self.read('lyrics/LyricsSheet.java')
        editor = sheet.split('private void editLyrics()', 1)[1].split('private void confirmDelete()', 1)[0]
        self.assertIn('LrcParser.parse(value)', editor)
        self.assertIn('replaceIfUnchanged(activity,expected,updated)', editor)
        self.assertNotIn('search.search', editor)

    def test_offset_and_delete_actions_do_not_overwrite_replaced_lyrics(self):
        sheet = self.read('lyrics/LyricsSheet.java')
        adjust = sheet.split('private void adjust(long delta)', 1)[1].split('private void cancelRequests()', 1)[0]
        self.assertIn('replaceIfUnchanged(activity,entry,updated)', adjust)
        self.assertNotIn('LyricsCache.put(', adjust)
        delete = sheet.split('private void confirmDelete()', 1)[1].split('private void dismissDialogs()', 1)[0]
        self.assertIn('final LyricsCache.Entry expected=entry', delete)
        self.assertIn('removeIfUnchanged(activity,expected)', delete)
        self.assertNotIn('LyricsCache.remove(activity,id)', delete)

    def test_stale_lyric_rows_cannot_seek_or_start_selection(self):
        sheet = self.read('lyrics/LyricsSheet.java')
        for start, end in [('private void seekLine(int index)', 'private void reload()'),
                           ('private void toggleSelection(int index)', 'private void updateSelectionControls()')]:
            action = sheet.split(start, 1)[1].split(end, 1)[0]
            self.assertIn('!cacheReady', action)
            self.assertIn('revision!=LyricsCache.revision()', action)
