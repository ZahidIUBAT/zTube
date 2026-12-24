package com.newtube.music;

import java.util.*;

/** Strict adapter for decoded music renderer JSON objects (Map/List/scalars).
 * No recursive endpoint hunting: menus and unrelated recommendations cannot classify a row.
 * Unknown renderer/entity types, episodes and generic YouTube videos are intentionally omitted.
 */
public final class MusicRendererParser {
    public Optional<MusicItem> parse(Map<String, Object> envelope) {
        if (envelope == null) return Optional.empty();
        Map<String,Object> row = object(envelope, "musicResponsiveListItemRenderer");
        boolean responsive = !row.isEmpty();
        if (!responsive) row = object(envelope, "musicTwoRowItemRenderer");
        if (row.isEmpty()) return Optional.empty();
        Map<String,Object> title;
        String subtitle;
        if (responsive) {
            List<?> columns = list(row.get("flexColumns"));
            title = column(columns, 0);
            subtitle = text(column(columns, 1));
        } else {
            title = object(row, "title"); subtitle = text(object(row, "subtitle"));
        }
        String name = text(title);
        if (name.isEmpty()) return Optional.empty();
        Map<String,Object> endpoint = object(row, "navigationEndpoint");
        // Responsive song rows usually carry their watch endpoint on the title run.
        if (endpoint.isEmpty()) {
            List<?> runs = list(title.get("runs"));
            if (!runs.isEmpty()) endpoint = object(map(runs.get(0)), "navigationEndpoint");
        }
        Map<String,Object> watch = object(endpoint, "watchEndpoint");
        Map<String,Object> browse = object(endpoint, "browseEndpoint");
        if (browse.isEmpty() && musicType(watch).isEmpty()) {
            Map<String,Object> overlay = object(row, responsive ? "overlay" : "thumbnailOverlay");
            Map<String,Object> button = object(object(object(overlay,"musicItemThumbnailOverlayRenderer"),"content"),"musicPlayButtonRenderer");
            Map<String,Object> overlayWatch = object(object(button,"playNavigationEndpoint"),"watchEndpoint");
            String primaryId = string(watch.get("videoId"));
            if (primaryId.isEmpty()) primaryId = string(object(row,"playlistItemData").get("videoId"));
            String overlayId = string(overlayWatch.get("videoId"));
            if (!primaryId.isEmpty() && !overlayId.isEmpty() && !primaryId.equals(overlayId)) return Optional.empty();
            if (!overlayWatch.isEmpty()) watch = overlayWatch;
        }
        MusicItem.Kind kind;
        String id;
        if (!watch.isEmpty()) {
            String type = musicType(watch);
            if ("MUSIC_VIDEO_TYPE_ATV".equals(type)) kind = MusicItem.Kind.SONG;
            else if ("MUSIC_VIDEO_TYPE_OMV".equals(type)) kind = MusicItem.Kind.MUSIC_VIDEO;
            else return Optional.empty();
            id = string(watch.get("videoId"));
        } else if (!browse.isEmpty()) {
            String type = string(object(object(browse, "browseEndpointContextSupportedConfigs"),
                    "browseEndpointContextMusicConfig").get("pageType"));
            switch (type) {
                case "MUSIC_PAGE_TYPE_ALBUM": kind = MusicItem.Kind.ALBUM; break;
                case "MUSIC_PAGE_TYPE_ARTIST": kind = MusicItem.Kind.ARTIST; break;
                case "MUSIC_PAGE_TYPE_PLAYLIST": kind = MusicItem.Kind.PLAYLIST; break;
                default: return Optional.empty();
            }
            id = string(browse.get("browseId"));
        } else return Optional.empty();
        try { return Optional.of(new MusicItem(kind, id, name, subtitle, artwork(row), responsive ? artist(column(list(row.get("flexColumns")),1)) : artist(object(row,"subtitle")))); }
        catch (IllegalArgumentException invalid) { return Optional.empty(); }
    }
    private static String musicType(Map<String,Object> watch) {
        return string(object(object(watch,"watchEndpointMusicSupportedConfigs"),"watchEndpointMusicConfig").get("musicVideoType"));
    }
    private static String artist(Map<String,Object> text) {
        LinkedHashSet<String> names = new LinkedHashSet<>();
        List<?> runs = list(text.get("runs"));
        for (int i = 0; i < Math.min(100,runs.size()); i++) {
            Map<String,Object> run = map(runs.get(i));
            Map<String,Object> endpoint = object(object(run,"navigationEndpoint"),"browseEndpoint");
            String type = string(object(object(endpoint,"browseEndpointContextSupportedConfigs"),"browseEndpointContextMusicConfig").get("pageType"));
            String name = string(run.get("text"));
            if ("MUSIC_PAGE_TYPE_ARTIST".equals(type) && !name.trim().isEmpty()) names.add(name);
        }
        StringBuilder joined = new StringBuilder();
        for (String name : names) { if (joined.length() > 0) joined.append(", "); joined.append(name); }
        return joined.toString();
    }
    private static String artwork(Map<String,Object> row) {
        Map<String,Object> thumb = object(row, "thumbnail");
        if (thumb.isEmpty()) thumb = object(row, "thumbnailRenderer");
        List<?> thumbnails = list(object(thumb, "musicThumbnailRenderer").get("thumbnail") instanceof Map
                ? object(object(thumb, "musicThumbnailRenderer"), "thumbnail").get("thumbnails") : null);
        String best = null;
        for (int i = 0; i < Math.min(20, thumbnails.size()); i++) {
            String safe = MusicItem.safeArtwork(string(map(thumbnails.get(i)).get("url")));
            if (safe != null) best = safe;
        }
        return best;
    }
    private static Map<String,Object> column(List<?> columns, int i) {
        return i < columns.size() ? object(object(map(columns.get(i)),
                "musicResponsiveListItemFlexColumnRenderer"), "text") : Collections.emptyMap();
    }
    private static String text(Map<String,Object> value) {
        Object simple = value.get("simpleText");
        if (simple instanceof String) return (String) simple;
        StringBuilder text = new StringBuilder();
        List<?> runs = list(value.get("runs"));
        if (runs.size() > 100) return "";
        for (Object run : runs) {
            text.append(string(map(run).get("text")));
            if (text.length() > 2048) return "";
        }
        return text.toString();
    }
    @SuppressWarnings("unchecked")
    private static Map<String,Object> map(Object value) {
        return value instanceof Map ? (Map<String,Object>) value : Collections.emptyMap();
    }
    private static Map<String,Object> object(Map<String,Object> value, String key) { return map(value.get(key)); }
    private static List<?> list(Object value) { return value instanceof List ? (List<?>) value : Collections.emptyList(); }
    private static String string(Object value) { return value instanceof String ? (String)value : ""; }
}
