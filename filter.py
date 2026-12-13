#!/usr/bin/env python3
"""Strip 数九 (冬一九..冬九九 / 夏一九..夏九九) from YangH9/ChinaCalendar.

Everything else (节假日/补班/节日纪念日/二十四节气) is kept as-is.
"""
import re
import sys
import urllib.request

SRC = "https://yangh9.github.io/ChinaCalendar/calendar.ics"
OUT = "calendar.ics"
DROP = re.compile(r"『[冬夏][一二三四五六七八九]九』")


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "china-calendar-filter"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def main() -> int:
    raw = fetch(SRC).replace("\r\n", "\n")
    events = re.findall(r"BEGIN:VEVENT.*?END:VEVENT", raw, re.S)
    if not events:
        print("no events parsed", file=sys.stderr)
        return 1

    kept = [e for e in events if not DROP.search(e)]
    dropped = len(events) - len(kept)

    header = raw.split("BEGIN:VEVENT", 1)[0].rstrip("\n")
    out = header + "\n" + "\n".join(kept) + "\nEND:VCALENDAR\n"
    with open(OUT, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(out)

    print(f"events: {len(events)} -> {len(kept)} (dropped {dropped})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
