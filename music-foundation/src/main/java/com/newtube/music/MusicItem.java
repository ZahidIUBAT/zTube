package com.newtube.music;

import java.util.Objects;

/** A provider-confirmed catalog entity. Never infer this type from a video title or channel. */
public final class MusicItem {
    public enum Kind { SONG, MUSIC_VIDEO, ALBUM, ARTIST, PLAYLIST }
    public final Kind kind;
    public final String id, title, subtitle, artwork, artist;
    public MusicItem(Kind kind, String id, String title, String subtitle) {
        this(kind, id, title, subtitle, null);
    }
    public MusicItem(Kind kind, String id, String title, String subtitle, String artwork) {
        this(kind,id,title,subtitle,artwork,"");
    }
    public MusicItem(Kind kind, String id, String title, String subtitle, String artwork, String artist) {
        this.kind = Objects.requireNonNull(kind);
        this.id = text(id, 256, false);
        this.title = text(title, 1024, false);
        this.subtitle = text(subtitle == null ? "" : subtitle, 2048, true);
        this.artwork = safeArtwork(artwork);
        this.artist = text(artist == null ? "" : artist, 1024, true);
        if (playable() && !id.matches("[A-Za-z0-9_-]{11}"))
            throw new IllegalArgumentException("Invalid music video ID");
    }
    public static String safeArtwork(String value) {
        if (value == null || value.length() > 4096) return null;
        try {
            java.net.URI uri = new java.net.URI(value);
            String host = uri.getHost();
            if (!"https".equals(uri.getScheme()) || uri.getRawUserInfo() != null || uri.getPort() != -1 || host == null) return null;
            if (!(host.equals("ytimg.com") || host.endsWith(".ytimg.com") || host.equals("googleusercontent.com")
                    || host.endsWith(".googleusercontent.com") || host.equals("ggpht.com") || host.endsWith(".ggpht.com"))) return null;
            return value;
        } catch (java.net.URISyntaxException invalid) { return null; }
    }
    public boolean playable() { return kind == Kind.SONG || kind == Kind.MUSIC_VIDEO; }
    static String text(String value, int max, boolean emptyAllowed) {
        if (value == null || value.length() > max || (!emptyAllowed && value.trim().isEmpty()))
            throw new IllegalArgumentException("Invalid music field");
        for (int i = 0; i < value.length(); i++)
            if (Character.isISOControl(value.charAt(i))) throw new IllegalArgumentException("Control character");
        return value;
    }
}
