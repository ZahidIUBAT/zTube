package com.newtube.music;

/** Generation-scoped identity, including same-account logout/login. Contains no credentials. */
public final class MusicSession {
    public static final class Ticket {
        public final String accountKey;
        private final long generation;
        private final MusicSession owner;
        private Ticket(MusicSession owner, String key, long generation) {
            this.owner = owner; this.accountKey = key; this.generation = generation;
        }
    }
    private String accountKey;
    private long generation;
    public synchronized void select(String key) {
        if (key != null) MusicItem.text(key, 512, false);
        accountKey = key;
        generation++;
    }
    public synchronized Ticket ticket() { return new Ticket(this, accountKey, generation); }
    public synchronized boolean accepts(Ticket ticket) {
        return ticket != null && ticket.owner == this && ticket.generation == generation;
    }
    public synchronized boolean signedIn(Ticket ticket) {
        return accepts(ticket) && accountKey != null;
    }
    /** Delivery and account changes are serialized. UI adapters must deliver on their owner thread. */
    public synchronized boolean deliver(Ticket ticket, Runnable delivery) {
        if (!accepts(ticket)) return false;
        delivery.run();
        return true;
    }
}
