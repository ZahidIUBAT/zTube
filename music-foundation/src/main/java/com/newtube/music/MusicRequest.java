package com.newtube.music;

import java.util.*;

/** Read-only WEB_REMIX request specification. Transport/auth is deliberately not guessed here. */
public final class MusicRequest {
    public enum Page { HOME, EXPLORE, LIBRARY, LIKED_SONGS }
    public enum Route { BROWSE, SEARCH }
    public static final String ORIGIN = "https://music.youtube.com";
    public final String path;
    public final Map<String, Object> body;
    public final boolean requiresAccount;
    private MusicRequest(String path, Map<String, Object> payload, boolean account,
                         String clientVersion, String language, String region) {
        MusicItem.text(clientVersion, 80, false);
        if (!clientVersion.matches("[0-9.]+") || !language.matches("[a-zA-Z]{2,3}(-[a-zA-Z]{2,4})?")
                || !region.matches("[A-Z]{2}")) throw new IllegalArgumentException("Invalid client context");
        Map<String,Object> client = new LinkedHashMap<>();
        client.put("clientName", "WEB_REMIX"); client.put("clientVersion", clientVersion);
        client.put("hl", language); client.put("gl", region);
        Map<String,Object> context = Collections.<String,Object>singletonMap("client", Collections.unmodifiableMap(client));
        Map<String,Object> copy = new LinkedHashMap<>(payload); copy.put("context", context);
        this.path = path; this.body = Collections.unmodifiableMap(copy); this.requiresAccount = account;
    }
    public static MusicRequest page(Page page, String version, String language, String region) {
        Objects.requireNonNull(page);
        String id;
        switch (page) {
            case HOME: id = "FEmusic_home"; break;
            case EXPLORE: id = "FEmusic_explore"; break;
            case LIBRARY: id = "FEmusic_library_landing"; break;
            case LIKED_SONGS: id = "FEmusic_liked_videos"; break;
            default: throw new IllegalArgumentException("Unsupported music page");
        }
        return new MusicRequest("/youtubei/v1/browse", Collections.<String,Object>singletonMap("browseId", id),
                page == Page.LIBRARY || page == Page.LIKED_SONGS, version, language, region);
    }
    /** Unfiltered search must still use the strict music renderer parser, never generic video fallback. */
    public static MusicRequest search(String query, String version, String language, String region) {
        MusicItem.text(query, 256, false);
        return new MusicRequest("/youtubei/v1/search", Collections.<String,Object>singletonMap("query", query.trim()),
                false, version, language, region);
    }
    /** Provider-issued browse ID only; no arbitrary URL navigation or generic YouTube fallback. */
    public static MusicRequest detail(MusicItem item, String version, String language, String region) {
        Objects.requireNonNull(item);
        if (item.playable()) throw new IllegalArgumentException("Track is not a browse page");
        return new MusicRequest("/youtubei/v1/browse", Collections.<String,Object>singletonMap("browseId", item.id),
                false, version, language, region);
    }
    public static MusicRequest continuation(Route route, String token, String version, String language, String region,
                                            boolean requiresAccount) {
        MusicItem.text(token, 16384, false);
        Objects.requireNonNull(route);
        return new MusicRequest(route == Route.SEARCH ? "/youtubei/v1/search" : "/youtubei/v1/browse", Collections.<String,Object>singletonMap("continuation", token),
                requiresAccount, version, language, region);
    }
}
