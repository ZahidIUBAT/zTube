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
        share = sheet.split('private void shareSelected()', 1)[1].split('private void shareImage', 1)[0]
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

    def test_image_sharing_is_local_bounded_and_read_only(self):
        sheet = self.read('lyrics/LyricsSheet.java')
        image = sheet.split('private void shareImage()', 1)[1].split('private void styleLine', 1)[0]
        for token in ['original!=document', 'originalRevision!=LyricsCache.revision()', '!excerpt.equals(selection.text())', 'FileProvider.getUriForFile', 'FLAG_GRANT_READ_URI_PERMISSION', 'setClipData', 'result.delete()']:
            self.assertIn(token, image)
        self.assertNotIn('FLAG_GRANT_WRITE_URI_PERMISSION', image)
        self.assertNotIn('LyricsLookup', image)
        card = self.read('lyrics/LyricsShareCard.java')
        for token in ['WIDTH=720,MAX_HEIGHT=2560,MAX_FILES=8', 'LyricsSelection.MAX_CHARS', 'LyricsSelection.MAX_LINES', 'bitmap.recycle()', 'File.createTempFile']:
            self.assertIn(token, card)
        self.assertNotIn('http', card)
        paths = self.z.read('zTube/smarttubetv/src/stmobile/res/xml/lyrics_share_paths.xml').decode()
        self.assertIn('path="lyrics_share/"', paths)
        self.assertNotIn('path="."', paths)
        self.assertNotIn('external-path', paths)
        manifest = self.z.read('zTube/smarttubetv/src/stmobile/AndroidManifest.xml').decode()
        import xml.etree.ElementTree as ET
        android = '{http://schemas.android.com/apk/res/android}'
        provider = next(node for node in ET.fromstring(manifest).iter('provider') if node.get(android + 'name') == 'com.newtube.mobile.lyrics.LyricsShareProvider')
        self.assertEqual('false', provider.get(android + 'exported'))
        self.assertEqual('true', provider.get(android + 'grantUriPermissions'))
        self.assertEqual('${applicationId}.lyrics.share', provider.get(android + 'authorities'))

    def test_bulk_queue_selection_uses_snapshot_and_original_owner(self):
        queue = self.read('music/player/MusicQueueView.java')
        bulk = queue.split('private void removeSelection()', 1)[1].split('private boolean commitUpcoming', 1)[0]
        for token in ['!host.active()', '!selecting', '!fresh()', 'first+1', '!selectedIndices.contains(n)', 'commitUpcoming(next,true)']:
            self.assertIn(token, bulk)
        self.assertIn('if(!fresh()){selecting=false;selectedIndices.clear();}', queue)
        self.assertIn('selectedIndices=new java.util.TreeSet<>()', queue)

    def test_recycled_queue_text_does_not_relayout_hidden_controls(self):
        queue = self.read('music/player/MusicQueueView.java')
        self.assertIn('if(!selecting||now)play.metadata(name,item.getAuthor(),now)', queue)
        self.assertIn('!android.text.TextUtils.equals(chosen.getText(),selectionLabel)', queue)
        self.assertIn('if(this.track.equals(title)&&this.artist.equals(byline)&&this.currentTrack==currentTrack)return;', queue)

    def test_export_checks_roundtrip_and_does_not_invent_word_times(self):
        export = self.read('lyrics/LyricsExport.java')
        for token in ['if(!document.synced)return source', 'output.length()>LrcParser.MAX_CHARS', 'LrcParser.parse(result)', 'a.atMs!=b.atMs', 'x.atMs!=y.atMs', 'x.start!=y.start', 'x.end!=y.end', 'Locale.ROOT']:
            self.assertIn(token, export)
        self.assertNotIn('http', export)

    def test_export_uses_explicit_one_shot_document_destination(self):
        files = self.read('lyrics/LyricsFilesActivity.java')
        for token in ['Intent.ACTION_CREATE_DOCUMENT', 'Intent.CATEGORY_OPENABLE', 'resolver.openOutputStream(uri,"wt")', 'StandardCharsets.UTF_8', 'if(processing)return', 'LrcParser.parse(text)']:
            self.assertIn(token, files)
        self.assertNotIn('takePersistableUriPermission', files)
        writer = files.split('static void writeDocument', 1)[1].split('private void complete', 1)[0]
        self.assertIn('!"content".equals(uri.getScheme())', writer)
        self.assertNotIn('LyricsCache.put', writer)
        self.assertLess(writer.index('LrcParser.parse(text)'), writer.index('openOutputStream'))

    def test_export_delivery_rejects_stale_document_track_or_revision(self):
        sheet = self.read('lyrics/LyricsSheet.java')
        export = sheet.split('private void exportLyrics()', 1)[1].split('private void shareImage()', 1)[0]
        for token in ['!current(expected.videoId)', 'document!=original', 'savedRevision!=LyricsCache.revision()', 'activity.isDestroyed()', 'host.exportFile']:
            self.assertIn(token, export)
