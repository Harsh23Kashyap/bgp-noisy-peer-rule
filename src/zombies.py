"""Zombie detection rule reimplemented from Sections 3.1 and 5 of Xygkou et al., IMC 2025."""
import datetime as dt

BEACON_SUPERNET = "2a0d:3dc1::/32"
NOISY_PEERS = frozenset({"2a0c:9a40:1031::504", "2001:678:3f4:5::1", "176.119.234.201"})
ANNOUNCE_TO_WITHDRAW_S = 15 * 60
THRESHOLDS_MIN = tuple(range(90, 181, 10))


def announcement_time(prefix, day):
    """Approach 1 beacons encode the announcement as HHMM in the third hex group: 2a0d:3dc1:1145::/48 is 11:45 UTC."""
    addr, length = prefix.split("/")
    if length != "48":
        return None
    groups = addr.split(":")
    third = groups[2] if len(groups) > 2 and groups[2] else "0"
    digits = third.zfill(4)
    if not digits.isdigit():
        return None
    hh, mm = int(digits[:2]), int(digits[2:])
    if hh > 23 or mm not in (0, 15, 30, 45):
        return None
    return dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=dt.timezone.utc).timestamp()


def stuck_peers(records, announce_ts, threshold_min, peers=None):
    """Peers whose last update for the prefix, up to withdrawal plus threshold, is an announcement.

    records: iterable of (timestamp, peer_ip, elem_type) for one prefix. Only updates from the
    announcement time on are used, with no state carried in from earlier intervals.
    """
    cutoff = announce_ts + ANNOUNCE_TO_WITHDRAW_S + threshold_min * 60
    last = {}
    for ts, peer, kind in sorted(records):
        if ts < announce_ts or ts > cutoff:
            continue
        if peers is not None and peer not in peers:
            continue
        last[peer] = kind
    return {p for p, kind in last.items() if kind == "A"}


def outbreak_curve(by_prefix, exclude=frozenset(), thresholds=THRESHOLDS_MIN):
    """by_prefix: {prefix: (announce_ts, records)}. Returns {threshold: (outbreaks, announcements)}."""
    out = {}
    for t in thresholds:
        n = len(by_prefix)
        k = sum(1 for ts, recs in by_prefix.values()
                if stuck_peers([r for r in recs if r[1] not in exclude], ts, t))
        out[t] = (k, n)
    return out


def per_peer_rates(by_prefix, threshold_min=90):
    """Per peer: (stuck announcements, announcements the peer received)."""
    seen, stuck = {}, {}
    for ts, recs in by_prefix.values():
        cutoff = ts + ANNOUNCE_TO_WITHDRAW_S + threshold_min * 60
        receivers = {p for t, p, k in recs if k == "A" and ts <= t <= cutoff}
        for p in receivers:
            seen[p] = seen.get(p, 0) + 1
        for p in stuck_peers(recs, ts, threshold_min):
            stuck[p] = stuck.get(p, 0) + 1
    return {p: (stuck.get(p, 0), n) for p, n in seen.items()}


def flag_noisy(rates, min_rate=0.045, min_stuck=3):
    """Data-driven noisy-peer rule fixed before the evaluation run."""
    return {p for p, (k, n) in rates.items() if n and k >= min_stuck and k / n >= min_rate}
