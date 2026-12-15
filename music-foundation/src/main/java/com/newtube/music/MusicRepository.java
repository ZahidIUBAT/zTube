package com.newtube.music;

import java.util.*;

/** Read boundary for a future authenticated transport. Never accepts video service fallback data. */
public final class MusicRepository {
    public interface Cancel { void cancel(); }
    public interface Result {
        void success(List<MusicItem> items);
        void failure(Failure failure);
    }
    public enum Failure { SIGN_IN_REQUIRED, NETWORK, SESSION_EXPIRED, UNSUPPORTED_RESPONSE }
    public interface Transport {
        // Implementations must scope credentials to ticket.accountKey and the fixed Music origin.
        // Do not expose credentials in errors, callbacks or logging. No mutation requests here.
        Cancel read(MusicRequest request, MusicSession.Ticket ticket, Result callback);
    }
    private final MusicSession session;
    private final Transport transport;
    public MusicRepository(MusicSession session, Transport transport) {
        this.session = Objects.requireNonNull(session); this.transport = Objects.requireNonNull(transport);
    }
    public Cancel read(MusicRequest request, Result callback) {
        Objects.requireNonNull(request); Objects.requireNonNull(callback);
        MusicSession.Ticket ticket = session.ticket();
        Pending pending = new Pending(ticket, callback);
        if (request.requiresAccount && !session.signedIn(ticket)) {
            pending.failure(Failure.SIGN_IN_REQUIRED); return pending;
        }
        try { pending.attach(transport.read(request, ticket, pending)); }
        catch (RuntimeException failure) { pending.failure(Failure.NETWORK); }
        return pending;
    }
    private final class Pending implements Cancel, Result {
        private final MusicSession.Ticket ticket;
        private final Result target;
        private Cancel upstream;
        private boolean finished;
        Pending(MusicSession.Ticket ticket, Result target) { this.ticket = ticket; this.target = target; }
        synchronized void attach(Cancel cancel) {
            if (finished) { if (cancel != null) cancel.cancel(); }
            else upstream = cancel;
        }
        public synchronized void cancel() {
            finished = true;
            if (upstream != null) { upstream.cancel(); upstream = null; }
        }
        public void success(List<MusicItem> items) {
            if (items == null || items.size() > 1000 || items.contains(null)) {
                failure(Failure.UNSUPPORTED_RESPONSE); return;
            }
            List<MusicItem> copy = Collections.unmodifiableList(new ArrayList<>(items));
            complete(() -> target.success(copy));
        }
        public void failure(Failure failure) {
            Failure safe = failure == null ? Failure.NETWORK : failure;
            complete(() -> target.failure(safe));
        }
        private void complete(Runnable delivery) {
            // Lock order is always session -> Pending for completion. Cancellation never takes session.
            session.deliver(ticket, () -> {
                synchronized (this) {
                    if (finished) return;
                    finished = true; upstream = null;
                }
                delivery.run();
            });
        }
    }
}
