package com.newtube.music;

import java.util.*;

/** One music page, retaining shelf identity instead of flattening Home into a video grid. */
public final class MusicPage {
    public static final class Shelf {
        public final String title;
        public final List<MusicItem> items;
        public final String continuation;
        Shelf(String title, List<MusicItem> items, String continuation) {
            this.title = title;
            this.items = Collections.unmodifiableList(new ArrayList<>(items));
            this.continuation = continuation;
        }
    }
    public final List<Shelf> shelves;
    public final String continuation;
    public final boolean recognized;
    MusicPage(List<Shelf> shelves, String continuation, boolean recognized) {
        this.shelves = Collections.unmodifiableList(new ArrayList<>(shelves));
        this.continuation = continuation;
        this.recognized = recognized;
    }
}
