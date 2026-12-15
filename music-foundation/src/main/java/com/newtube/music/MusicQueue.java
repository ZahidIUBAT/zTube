package com.newtube.music;

import java.util.*;

/** Music-only state; no dependency on the regular video's Playlist singleton or player engine. */
public final class MusicQueue {
    public static final int MAX_ITEMS = 300;
    public static final class Snapshot {
        public final List<MusicItem> items;
        public final int index;
        public final long revision;
        private Snapshot(List<MusicItem> items, int index, long revision) {
            this.items = Collections.unmodifiableList(new ArrayList<>(items));
            this.index = index; this.revision = revision;
        }
        public MusicItem current() { return index < 0 ? null : items.get(index); }
    }
    private final List<MusicItem> items = new ArrayList<>();
    private int index = -1;
    private long revision;
    public synchronized Snapshot snapshot() { return new Snapshot(items, index, revision); }
    public synchronized void replace(List<MusicItem> next, int start) {
        List<MusicItem> checked = checked(next);
        if (checked.isEmpty() ? start != -1 : start < 0 || start >= checked.size())
            throw new IllegalArgumentException("Invalid queue start");
        items.clear(); items.addAll(checked); index = start; revision++;
    }
    public synchronized void append(List<MusicItem> next) {
        List<MusicItem> checked = checked(next);
        if (items.size() + checked.size() > MAX_ITEMS) throw new IllegalArgumentException("Queue full");
        if (checked.isEmpty()) return;
        items.addAll(checked); if (index < 0) index = 0; revision++;
    }
    /** Reject stale UI actions instead of moving a newly replaced queue. No wrapping/autoplay policy. */
    public synchronized boolean move(long expectedRevision, int target) {
        if (revision != expectedRevision || target < 0 || target >= items.size()) return false;
        index = target; revision++; return true;
    }
    public synchronized void clear() { items.clear(); index = -1; revision++; }
    private static List<MusicItem> checked(List<MusicItem> source) {
        if (source == null || source.size() > MAX_ITEMS) throw new IllegalArgumentException("Queue limit");
        List<MusicItem> copy = new ArrayList<>(source);
        for (MusicItem item : copy)
            if (item == null || !item.playable()) throw new IllegalArgumentException("Not a music track");
        return copy;
    }
}
