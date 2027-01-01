#!/usr/bin/env python3
"""Build the published (subscribed) calendars in docs/ from Ian's master .ics files.

Usage:  python3 publish.py <folder with the master .ics files>

The master files in ~/calendars on Ian's Mac are the source of truth. This script
copies their events into docs/<slug>.ics with a calendar name and refresh hints,
merges the two tennis files into one feed, and checks every output before writing.
Nothing in an event is changed: UIDs, SEQUENCE, alerts and line folding stay as they are.
"""
import re
import sys
from pathlib import Path

FEEDS = [
    # slug, calendar name, master files
    ("premier-league", "⚽ Premier League", ["Premier League 2026-27.ics", "Football cups 2026-27.ics"]),
    ("nfl", "🏈 NFL", ["NFL 2026 season.ics"]),
    ("golf", "⛳ Golf", ["Golf 2027.ics"]),
    ("tennis", "🎾 Tennis", ["Tennis 2027.ics", "Tennis extra 2027.ics"]),
    ("rugby", "🏉 Rugby", ["Rugby 2027.ics"]),
    ("f1", "🏎️ F1", ["F1 2027.ics"]),
    ("ufc", "🥊 UFC", ["UFC 2027.ics"]),
    ("boxing", "🥊 Boxing", ["Boxing 2027.ics"]),
    ("spacex", "🚀 Rocket Launches", ["Rocket Launches.ics"]),
    ("markets", "📈 Markets", ["Markets 2027.ics"]),
    ("tech", "💡 Tech & AI", ["Tech 2027.ics"]),
    ("ai", "🤖 AI Releases", ["AI 2027.ics"]),
    ("darts", "🎯 Darts", ["Darts 2027.ics"]),
    ("nba", "🏀 NBA", ["NBA 2026-27.ics"]),
    ("politics", "🎙️ Politics & Talks", ["Politics 2027.ics"]),
    ("elections", "🗳️ Elections", ["Elections 2027.ics"]),
    ("uk", "🇬🇧 UK Dates", ["UK Dates 2027.ics"]),
    ("us", "🇺🇸 US Dates", ["US Dates 2027.ics"]),
    ("sky", "🌌 Sky Events", ["Sky 2027.ics"]),
    ("eb5", "🇺🇸 EB-5", ["EB-5 2027.ics"]),
]


def blocks(text, kind):
    """Return the raw BEGIN:<kind>..END:<kind> blocks (folded lines kept as they are)."""
    pat = re.compile(rf"^BEGIN:{kind}\r?\n.*?^END:{kind}\r?\n?", re.S | re.M)
    return [b if b.endswith("\n") else b + "\r\n" for b in pat.findall(text)]


def crlf(s):
    return s.replace("\r\n", "\n").replace("\n", "\r\n")


def build(src: Path, name, files):
    tzs, events, uids = {}, [], set()
    for f in files:
        text = (src / f).read_text(encoding="utf-8")
        for tz in blocks(text, "VTIMEZONE"):
            tzid = re.search(r"^TZID:(.+?)\r?$", tz, re.M).group(1)
            tzs.setdefault(tzid, crlf(tz))
        for ev in blocks(text, "VEVENT"):
            uid = re.search(r"^UID:(.+?)\r?$", ev, re.M).group(1)
            if uid in uids:
                raise SystemExit(f"duplicate UID {uid} in {name}")
            uids.add(uid)
            events.append(crlf(ev))
    if not events:
        raise SystemExit(f"{name}: no events found")
    head = (
        "BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//Claude//Sports Calendar//EN\r\n"
        "CALSCALE:GREGORIAN\r\nMETHOD:PUBLISH\r\n"
        f"X-WR-CALNAME:{name}\r\nX-WR-TIMEZONE:Europe/London\r\n"
        "REFRESH-INTERVAL;VALUE=DURATION:PT1H\r\nX-PUBLISHED-TTL:PT1H\r\n"
    )
    return head + "".join(tzs.values()) + "".join(events) + "END:VCALENDAR\r\n", len(events)


def check(data: str, label):
    for i, line in enumerate(data.split("\r\n"), 1):
        if len(line.encode("utf-8")) > 75:
            raise SystemExit(f"{label}: line {i} is longer than 75 bytes")
    try:
        import icalendar
    except ImportError:
        return
    cal = icalendar.Calendar.from_ical(data)
    if not any(c.name == "VEVENT" for c in cal.walk()):
        raise SystemExit(f"{label}: does not parse to any events")


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    src = Path(sys.argv[1]).expanduser()
    out = Path(__file__).resolve().parent / "docs"
    out.mkdir(exist_ok=True)
    built = {}
    for slug, name, files in FEEDS:  # build and check everything before writing anything
        data, n = build(src, name, files)
        check(data, slug)
        built[slug] = (data, n)
    for slug, (data, n) in built.items():
        (out / f"{slug}.ics").write_bytes(data.encode("utf-8"))
        print(f"docs/{slug}.ics  {n} events")


if __name__ == "__main__":
    main()
