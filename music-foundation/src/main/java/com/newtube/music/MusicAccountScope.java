package com.newtube.music;

import java.util.*;

/** Owner-thread coordinator. Music screen/account changes must use this instead of mutating session directly. */
public final class MusicAccountScope {
    private final Thread owner = Thread.currentThread();
    private final MusicSession session;
    private final MusicQueue queue;
    private final List<MusicRepository.Cancel> requests = new ArrayList<>();
    private final Runnable clearPrivateCache;
    public MusicAccountScope(MusicSession session, MusicQueue queue, Runnable clearPrivateCache) {
        this.session = Objects.requireNonNull(session); this.queue = Objects.requireNonNull(queue);
        this.clearPrivateCache = Objects.requireNonNull(clearPrivateCache);
    }
    public void own(MusicRepository.Cancel request) {
        owner(); requests.add(Objects.requireNonNull(request));
    }
    public void completed(MusicRepository.Cancel request) { owner(); requests.remove(request); }
    public void select(String accountKey) {
        owner();
        // Invalidate delivery first, including cancellations which synchronously call back.
        session.select(accountKey);
        List<MusicRepository.Cancel> old = new ArrayList<>(requests); requests.clear();
        queue.clear();
        try { clearPrivateCache.run(); }
        finally {
            // One misbehaving cancellation must not leave other account requests running.
            for (MusicRepository.Cancel request : old) {
                try { request.cancel(); } catch (RuntimeException ignored) { /* epoch already invalid */ }
            }
        }
    }
    private void owner() {
        if (Thread.currentThread() != owner) throw new IllegalStateException("Music state owner thread required");
    }
}
