package com.newtube.music;

import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;

/** Synthetic contract cases, not downloaded fixtures or live authentication tests. */
public final class MusicFoundationTest {
    private static int checks;
    private static void check(boolean ok) { checks++; if (!ok) throw new AssertionError("Check " + checks); }
    private static void rejects(Runnable action) {
        try { action.run(); throw new AssertionError("Expected rejection"); }
        catch (IllegalArgumentException expected) { checks++; }
    }
    private static Map<String,Object> obj(Object... values) {
        Map<String,Object> result = new LinkedHashMap<>();
        for (int i=0; i<values.length; i+=2) result.put((String)values[i], values[i+1]);
        return result;
    }
    private static MusicItem track(String title) { return new MusicItem(MusicItem.Kind.SONG, "abcdefghijk", title, "Artist"); }
    private static Map<String,Object> watch(String type) {
        return obj("watchEndpoint", obj("videoId", "abcdefghijk", "watchEndpointMusicSupportedConfigs",
                obj("watchEndpointMusicConfig", obj("musicVideoType", type))));
    }
    private static Map<String,Object> row(Map<String,Object> endpoint) {
        return obj("musicTwoRowItemRenderer", obj("title", obj("runs", Arrays.asList(obj("text", "Track"))),
                "subtitle", obj("simpleText", "Artist"), "navigationEndpoint", endpoint));
    }
    private static final class Sink implements MusicRepository.Result {
        int successes, failures;
        MusicRepository.Failure failure;
        List<MusicItem> items;
        public void success(List<MusicItem> value) { successes++; items = value; }
        public void failure(MusicRepository.Failure value) { failures++; failure = value; }
    }
    private static final class Fake implements MusicRepository.Transport {
        MusicRepository.Result callback;
        int calls, cancels;
        public MusicRepository.Cancel read(MusicRequest request, MusicSession.Ticket ticket, MusicRepository.Result result) {
            calls++; callback = result; return () -> cancels++;
        }
    }
    public static void main(String[] args) {
        rejects(() -> new MusicItem(MusicItem.Kind.SONG, "generic", "Song", ""));
        rejects(() -> new MusicItem(MusicItem.Kind.ARTIST, "id", "\n", ""));
        MusicRendererParser parser = new MusicRendererParser();
        check(parser.parse(row(watch("MUSIC_VIDEO_TYPE_ATV"))).get().kind == MusicItem.Kind.SONG);
        check(parser.parse(row(watch("MUSIC_VIDEO_TYPE_OMV"))).get().kind == MusicItem.Kind.MUSIC_VIDEO);
        check(!parser.parse(row(watch("MUSIC_VIDEO_TYPE_PODCAST_EPISODE"))).isPresent());
        check(!parser.parse(row(watch("MUSIC_VIDEO_TYPE_UGC"))).isPresent());
        check(!parser.parse(row(obj("watchEndpoint", obj("videoId", "abcdefghijk")))).isPresent());
        check(!parser.parse(obj("videoRenderer", obj("title", obj("simpleText", "Official song")))).isPresent());
        check(!parser.parse(row(obj("menu", watch("MUSIC_VIDEO_TYPE_ATV")))).isPresent());
        for (MusicItem.Kind kind : Arrays.asList(MusicItem.Kind.ALBUM, MusicItem.Kind.ARTIST, MusicItem.Kind.PLAYLIST)) {
            Map<String,Object> endpoint = obj("browseEndpoint", obj("browseId", "entity-id",
                    "browseEndpointContextSupportedConfigs", obj("browseEndpointContextMusicConfig",
                    obj("pageType", "MUSIC_PAGE_TYPE_" + kind.name()))));
            check(parser.parse(row(endpoint)).get().kind == kind);
        }
        Map<String,Object> title = obj("runs", Arrays.asList(obj("text", "Track", "navigationEndpoint", watch("MUSIC_VIDEO_TYPE_ATV"))));
        Map<String,Object> responsive = obj("musicResponsiveListItemRenderer", obj("flexColumns", Arrays.asList(
                obj("musicResponsiveListItemFlexColumnRenderer", obj("text", title)))));
        check(parser.parse(responsive).get().playable());
        check(!parser.parse(Collections.emptyMap()).isPresent());
        MusicRequest home = MusicRequest.page(MusicRequest.Page.HOME, "1.20261201.01.00", "en", "BD");
        check(!home.requiresAccount && "FEmusic_home".equals(home.body.get("browseId")));
        check(MusicRequest.page(MusicRequest.Page.LIBRARY, "1.1", "en", "BD").requiresAccount);
        check(MusicRequest.page(MusicRequest.Page.LIKED_SONGS, "1.1", "en", "BD").requiresAccount);
        check("/youtubei/v1/search".equals(MusicRequest.search(" song ", "1.1", "en", "BD").path));
        check("song".equals(MusicRequest.search(" song ", "1.1", "en", "BD").body.get("query")));
        rejects(() -> MusicRequest.search(" ", "1.1", "en", "BD"));
        rejects(() -> MusicRequest.search("song", "fake", "en", "BD"));
        rejects(() -> MusicRequest.search("song", "1.1", "en", "bd"));
        try { home.body.put("browseId", "FEwhat_to_watch"); throw new AssertionError(); }
        catch (UnsupportedOperationException expected) { checks++; }
        MusicSession session = new MusicSession();
        MusicSession.Ticket guest = session.ticket();
        check(session.accepts(guest) && !session.signedIn(guest));
        session.select("account-a"); check(!session.accepts(guest));
        MusicSession.Ticket first = session.ticket(); check(session.signedIn(first));
        session.select("account-a"); check(!session.accepts(first));
        check(!new MusicSession().accepts(session.ticket()));
        session.select(null); check(!session.signedIn(session.ticket()));
        AtomicInteger deliveries = new AtomicInteger();
        check(!session.deliver(first, deliveries::incrementAndGet)); check(deliveries.get() == 0);
        Fake transport = new Fake(); Sink sink = new Sink();
        MusicRepository repository = new MusicRepository(session, transport);
        repository.read(MusicRequest.page(MusicRequest.Page.LIBRARY,"1.1","en","BD"), sink);
        check(sink.failure == MusicRepository.Failure.SIGN_IN_REQUIRED && transport.calls == 0);
        session.select("account-a"); sink = new Sink();
        repository.read(home, sink); session.select("account-b"); transport.callback.success(Arrays.asList(track("Old")));
        check(sink.successes == 0 && sink.failures == 0);
        sink = new Sink(); MusicRepository.Cancel cancel = repository.read(home, sink);
        cancel.cancel(); transport.callback.success(Arrays.asList(track("Cancelled")));
        check(sink.successes == 0 && transport.cancels == 1);
        sink = new Sink(); repository.read(home, sink);
        List<MusicItem> source = new ArrayList<>(Arrays.asList(track("Good")));
        transport.callback.success(source); source.clear(); transport.callback.failure(MusicRepository.Failure.NETWORK);
        check(sink.successes == 1 && sink.failures == 0 && sink.items.size() == 1);
        sink = new Sink(); repository.read(home, sink); transport.callback.success(null);
        check(sink.failure == MusicRepository.Failure.UNSUPPORTED_RESPONSE);
        Sink syncSink = new Sink(); AtomicInteger syncCancel = new AtomicInteger();
        new MusicRepository(session, (request, ticket, result) -> {
            result.success(Collections.emptyList()); return syncCancel::incrementAndGet;
        }).read(home, syncSink);
        check(syncSink.successes == 1 && syncCancel.get() == 1);
        MusicQueue queue = new MusicQueue(); check(queue.snapshot().current() == null);
        queue.append(Arrays.asList(track("One"), track("Two")));
        MusicQueue.Snapshot snapshot = queue.snapshot();
        check(snapshot.index == 0 && snapshot.items.size() == 2);
        check(queue.move(snapshot.revision, 1)); check(!queue.move(snapshot.revision, 0));
        rejects(() -> queue.append(Arrays.asList(new MusicItem(MusicItem.Kind.ALBUM,"album","Album",""))));
        check(queue.snapshot().items.size() == 2);
        rejects(() -> queue.replace(Arrays.asList(track("Three")), 2));
        check(queue.snapshot().current().title.equals("Two"));
        rejects(() -> queue.append(Collections.nCopies(301,track("Overflow"))));
        queue.clear(); check(queue.snapshot().index == -1 && snapshot.items.size() == 2);
        check(!queue.move(snapshot.revision, 0));
        MusicPageParser pageParser = new MusicPageParser();
        Map<String,Object> continuation = obj("continuations", Arrays.asList(obj("nextContinuationData", obj("continuation", "next-token"))));
        Map<String,Object> shelf = obj("title",obj("simpleText","For you"), "contents", Arrays.asList(row(watch("MUSIC_VIDEO_TYPE_ATV")), row(watch("MUSIC_VIDEO_TYPE_PODCAST_EPISODE"))));
        shelf.putAll(continuation);
        MusicPage page = pageParser.parse(obj("contents", obj("sectionListRenderer", obj("contents", Arrays.asList(obj("musicShelfRenderer", shelf))))));
        check(page.recognized && page.shelves.size() == 1 && page.shelves.get(0).items.size() == 1);
        check(page.shelves.get(0).title.equals("For you") && page.shelves.get(0).continuation.equals("next-token"));
        check(!pageParser.parse(obj("menu", obj("musicShelfRenderer", shelf))).recognized);
        check(pageParser.parse(obj("contents", obj("sectionListRenderer", obj("contents", Collections.emptyList())))).recognized);
        rejects(() -> pageParser.parse(obj("error", obj("code", 401))));
        rejects(() -> pageParser.parse(obj("contents",obj("musicShelfRenderer",obj("contents",Collections.nCopies(1001,row(watch("MUSIC_VIDEO_TYPE_ATV"))))))));
        check(MusicRequest.continuation(MusicRequest.Route.SEARCH,"next","1.1","en","BD",false).path.equals("/youtubei/v1/search"));
        AtomicInteger cleared = new AtomicInteger(), cancelled = new AtomicInteger();
        MusicAccountScope scope = new MusicAccountScope(session, queue, cleared::incrementAndGet);
        queue.append(Arrays.asList(track("Private")));
        MusicSession.Ticket beforeSwitch = session.ticket();
        scope.own(() -> { check(!session.accepts(beforeSwitch)); throw new IllegalStateException("broken cancel"); });
        scope.own(cancelled::incrementAndGet);
        scope.select("account-c");
        check(cleared.get() == 1 && cancelled.get() == 1 && queue.snapshot().current() == null);
        Thread wrongThread = new Thread(() -> {
            try { scope.select("wrong"); throw new AssertionError(); }
            catch (IllegalStateException expected) { cancelled.incrementAndGet(); }
        });
        wrongThread.start();
        try { wrongThread.join(); } catch (InterruptedException e) { throw new AssertionError(e); }
        check(cancelled.get() == 2);
        check(MusicItem.safeArtwork("https://i.ytimg.com/vi/abcdefghijk/hqdefault.jpg") != null);
        check(MusicItem.safeArtwork("https://i.ytimg.com.evil.invalid/art") == null);
        check(MusicItem.safeArtwork("https://user@i.ytimg.com/art") == null);
        check(MusicItem.safeArtwork("https://i.ytimg.com:443/art") == null);
        check(!parser.parse(null).isPresent());
        MusicItem album = new MusicItem(MusicItem.Kind.ALBUM,"MPRE-test","Album","");
        check(MusicRequest.detail(album,"1.1","en","BD").body.get("browseId").equals("MPRE-test"));
        rejects(() -> MusicRequest.detail(track("Track"),"1.1","en","BD"));
        Map<String,Object> grid = obj("contents",obj("gridRenderer",obj("items",Arrays.asList(row(watch("MUSIC_VIDEO_TYPE_OMV"))))));
        check(pageParser.parse(grid).shelves.get(0).items.size() == 1);
        AtomicInteger pageCalls = new AtomicInteger();
        MusicSession guestSession = new MusicSession();
        new MusicPageRepository(guestSession,(request,ticket,result)->{pageCalls.incrementAndGet();return ()->{};})
                .read(MusicRequest.page(MusicRequest.Page.LIBRARY,"1.1","en","BD"),new MusicPageRepository.Result(){
                    public void success(MusicPage result){throw new AssertionError();}
                    public void failure(MusicRepository.Failure failure){check(failure==MusicRepository.Failure.SIGN_IN_REQUIRED);}
                });
        check(pageCalls.get()==0);
        Map<String,Object> overlay = obj("musicItemThumbnailOverlayRenderer",obj("content",obj("musicPlayButtonRenderer",obj("playNavigationEndpoint",watch("MUSIC_VIDEO_TYPE_ATV")))));
        List<?> overlayColumns = Arrays.asList(obj("musicResponsiveListItemFlexColumnRenderer",obj("text",obj("simpleText","Track"))));
        Map<String,Object> overlayRow = obj("musicResponsiveListItemRenderer",obj("flexColumns",overlayColumns,
                "playlistItemData",obj("videoId","abcdefghijk"),"overlay",overlay));
        check(parser.parse(overlayRow).get().kind==MusicItem.Kind.SONG);
        Map<String,Object> mismatch = obj("musicResponsiveListItemRenderer",obj("flexColumns",overlayColumns,
                "playlistItemData",obj("videoId","lmnopqrstuv"),"overlay",overlay));
        check(!parser.parse(mismatch).isPresent());
        System.out.println("Music foundation: " + checks + " contract checks passed");
    }
}
