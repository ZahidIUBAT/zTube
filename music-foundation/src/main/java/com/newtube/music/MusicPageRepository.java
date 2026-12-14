package com.newtube.music;

import java.util.*;

/** Account-scoped, exactly-once page delivery, preserving shelves and continuation state. */
public final class MusicPageRepository {
    public interface Result {
        void success(MusicPage page);
        void failure(MusicRepository.Failure failure);
    }
    public interface Transport {
        MusicRepository.Cancel read(MusicRequest request, MusicSession.Ticket ticket, Result callback);
    }
    private final MusicSession session;
    private final Transport transport;
    public MusicPageRepository(MusicSession session, Transport transport) {
        this.session = Objects.requireNonNull(session); this.transport = Objects.requireNonNull(transport);
    }
    public MusicRepository.Cancel read(MusicRequest request, Result target) {
        Objects.requireNonNull(request); Objects.requireNonNull(target);
        MusicSession.Ticket ticket = session.ticket();
        final class Pending implements MusicRepository.Cancel, Result {
            private boolean done;
            private MusicRepository.Cancel upstream;
            synchronized void attach(MusicRepository.Cancel value) {
                if (done) { if (value != null) value.cancel(); } else upstream = value;
            }
            public synchronized void cancel() {
                done = true;
                if (upstream != null) { upstream.cancel(); upstream = null; }
            }
            private void complete(Runnable action) {
                session.deliver(ticket, () -> {
                    synchronized (this) { if (done) return; done = true; upstream = null; }
                    action.run();
                });
            }
            public void success(MusicPage page) {
                if (page == null || !page.recognized) { failure(MusicRepository.Failure.UNSUPPORTED_RESPONSE); return; }
                complete(() -> target.success(page));
            }
            public void failure(MusicRepository.Failure failure) {
                complete(() -> target.failure(failure == null ? MusicRepository.Failure.NETWORK : failure));
            }
        }
        Pending pending = new Pending();
        if (request.requiresAccount && !session.signedIn(ticket)) pending.failure(MusicRepository.Failure.SIGN_IN_REQUIRED);
        else {
            try { pending.attach(transport.read(request, ticket, pending)); }
            catch (RuntimeException error) { pending.failure(MusicRepository.Failure.NETWORK); }
        }
        return pending;
    }
}
