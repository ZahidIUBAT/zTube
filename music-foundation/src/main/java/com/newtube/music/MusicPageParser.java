package com.newtube.music;

import java.util.*;

/** Bounded traversal of documented music page containers only. Does not inspect menus/endpoints. */
public final class MusicPageParser {
    private static final int MAX_SHELVES = 100, MAX_ROWS = 1000, MAX_DEPTH = 16, MAX_NODES = 10000;
    private final MusicRendererParser itemParser = new MusicRendererParser();
    private static final class State {
        final List<MusicPage.Shelf> shelves = new ArrayList<>();
        boolean recognized;
        String continuation;
        int nodes, rows;
    }
    public MusicPage parse(Map<String,Object> response) {
        if (response == null || response.containsKey("error")) throw new IllegalArgumentException("Music provider error");
        State state = new State();
        walk(response, state, 0);
        return new MusicPage(state.shelves, state.continuation, state.recognized);
    }
    private void walk(Object value, State state, int depth) {
        if (depth > MAX_DEPTH || ++state.nodes > MAX_NODES) throw new IllegalArgumentException("Music page limit");
        if (value instanceof List) {
            for (Object child : (List<?>)value) walk(child, state, depth + 1);
            return;
        }
        Map<String,Object> object = map(value);
        for (String key : Arrays.asList("musicShelfRenderer", "musicCarouselShelfRenderer", "musicPlaylistShelfRenderer",
                "musicShelfContinuation", "musicPlaylistShelfContinuation", "gridRenderer", "gridContinuation")) {
            if (object.get(key) instanceof Map) { shelf(map(object.get(key)), state); return; }
        }
        if (object.containsKey("sectionListRenderer") || object.containsKey("sectionListContinuation")) state.recognized = true;
        String next = continuation(object);
        if (next != null) state.continuation = next;
        // Deliberate allowlist: no recursive walk through unrelated renderer fields.
        for (String key : Arrays.asList("contents", "tabs", "tabRenderer", "content", "sectionListRenderer",
                "singleColumnBrowseResultsRenderer", "twoColumnBrowseResultsRenderer", "secondaryContents",
                "tabbedSearchResultsRenderer", "continuationContents", "sectionListContinuation", "itemSectionRenderer")) {
            Object child = object.get(key);
            if (child instanceof Map || child instanceof List) walk(child, state, depth + 1);
        }
    }
    private void shelf(Map<String,Object> shelf, State state) {
        state.recognized = true;
        if (state.shelves.size() >= MAX_SHELVES) throw new IllegalArgumentException("Too many shelves");
        String title = text(map(shelf.get("title")));
        String token = continuation(shelf);
        if (title.isEmpty()) {
            Map<String,Object> header = map(map(shelf.get("header")).get("musicCarouselShelfBasicHeaderRenderer"));
            title = text(map(header.get("title")));
        }
        List<MusicItem> items = new ArrayList<>();
        Object rows = shelf.containsKey("items") ? shelf.get("items") : shelf.get("contents");
        if (rows instanceof List) for (Object row : (List<?>)rows) {
            if (++state.rows > MAX_ROWS) throw new IllegalArgumentException("Too many music rows");
            itemParser.parse(map(row)).ifPresent(items::add);
            String itemToken = itemContinuation(map(row));
            if (itemToken != null) token = itemToken;
        }
        state.shelves.add(new MusicPage.Shelf(title, items, token));
    }
    private static String itemContinuation(Map<String,Object> object) {
        Map<String,Object> renderer = map(object.get("continuationItemRenderer"));
        Object value = map(map(renderer.get("continuationEndpoint")).get("continuationCommand")).get("token");
        return value instanceof String ? MusicItem.text((String)value, 16384, false) : null;
    }
    private static String continuation(Map<String,Object> object) {
        Object values = object.get("continuations");
        if (!(values instanceof List) || ((List<?>)values).isEmpty()) return null;
        Map<String,Object> first = map(((List<?>)values).get(0));
        Object token = map(first.get("nextContinuationData")).get("continuation");
        if (!(token instanceof String)) return null;
        return MusicItem.text((String)token, 16384, false);
    }
    private static String text(Map<String,Object> object) {
        if (object.get("simpleText") instanceof String) return MusicItem.text((String)object.get("simpleText"), 1024, true);
        Object runs = object.get("runs");
        if (!(runs instanceof List)) return "";
        if (((List<?>)runs).size() > 100) throw new IllegalArgumentException("Title limit");
        StringBuilder title = new StringBuilder();
        for (Object value : (List<?>)runs) {
            Object part = map(value).get("text"); if (part instanceof String) title.append(part);
            if (title.length() > 1024) throw new IllegalArgumentException("Title limit");
        }
        return MusicItem.text(title.toString(), 1024, true);
    }
    @SuppressWarnings("unchecked")
    private static Map<String,Object> map(Object value) {
        return value instanceof Map ? (Map<String,Object>) value : Collections.emptyMap();
    }
}
