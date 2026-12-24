"""Step 4a: outage lookup against the fixed snapshot (27 Aug 2026, 14:00 Karachi time).

Rules:
- Recorded status is checked AGAINST the reference clock, not trusted blindly.
- An 'Ongoing' outage whose expected restoration time has already passed has an EXPIRED estimate.
- No recorded area outage is NOT proof that a premises has power.
- An ambiguous area name (e.g. 'Korangi', 'Malir') returns the choices so the app can ask.
"""
import re
import sqlite3
from datetime import datetime

from db_tools import ASSISTANT_NOW, DB_PATH, KARACHI

_NOW = ASSISTANT_NOW.replace(tzinfo=None)     # data is stored as naive Karachi local time
FMT = "%Y-%m-%d %H:%M:%S"


def _con():
    con = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def known_areas():
    with _con() as con:
        return [r[0] for r in con.execute("SELECT DISTINCT area FROM outages ORDER BY 1")]


def find_area(text, areas=None):
    """Return {'status': 'exact'|'ambiguous'|'none', 'areas': [...]}.
    Exact full name wins. A shorter word (e.g. 'Korangi') that matches several areas is ambiguous."""
    areas = areas or known_areas()
    t = re.sub(r"[^a-z0-9 ]", " ", text.lower())
    t = re.sub(r"\s+", " ", t)
    # 1. full area name appears in the text
    full = [a for a in areas if re.sub(r"[^a-z0-9 ]", " ", a.lower()) in t]
    if full:
        longest = max(full, key=len)
        return {"status": "exact", "areas": [longest]}
    # 2. first word of an area appears (Korangi, Malir, Orangi, Clifton, DHA ...)
    hits = []
    for a in areas:
        first = re.sub(r"[^a-z0-9 ]", " ", a.lower()).split()[0]
        if len(first) >= 4 and re.search(rf"\b{re.escape(first)}\b", t):
            hits.append(a)
    if len(hits) == 1:
        return {"status": "exact", "areas": hits}
    if len(hits) > 1:
        return {"status": "ambiguous", "areas": sorted(hits)}
    return {"status": "none", "areas": []}


def _event(row):
    e = dict(row)
    start = datetime.strptime(e["start_time"], FMT)
    exp = datetime.strptime(e["expected_restoration"], FMT)
    act = datetime.strptime(e["actual_restoration"], FMT) if e["actual_restoration"] else None
    e["data_flags"] = []
    if e["outage_status"] == "Ongoing":
        e["hours_so_far"] = round((_NOW - start).total_seconds() / 3600, 1)
        e["estimate_expired"] = exp < _NOW
        if e["estimate_expired"]:
            e["data_flags"].append("Expected restoration time has passed; no actual restoration is recorded.")
        if e["hours_so_far"] > 8:
            e["data_flags"].append("Supply has been out for more than 8 hours (escalation trigger in the policy).")
        if start > _NOW:
            e["data_flags"].append("Marked Ongoing but the start time is after the snapshot.")
    elif e["outage_status"] == "Scheduled":
        e["starts_in_hours"] = round((start - _NOW).total_seconds() / 3600, 1)
        if start <= _NOW:
            e["data_flags"].append("Marked Scheduled but the start time has already passed.")
    elif e["outage_status"] == "Restored" and act:
        e["restored_minutes_vs_estimate"] = round((act - exp).total_seconds() / 60)
    return e


def get_outage_status(area, recent_restored=3):
    """Ongoing, scheduled and recently restored events for ONE exact area name."""
    with _con() as con:
        rows = lambda sql, p: [_event(r) for r in con.execute(sql, p).fetchall()]
        ongoing = rows("SELECT * FROM outages WHERE area = ? AND outage_status = 'Ongoing' ORDER BY start_time", (area,))
        scheduled = rows("SELECT * FROM outages WHERE area = ? AND outage_status = 'Scheduled' ORDER BY start_time", (area,))
        restored = rows("SELECT * FROM outages WHERE area = ? AND outage_status = 'Restored' "
                        "ORDER BY start_time DESC LIMIT ?", (area, int(recent_restored)))
        total = con.execute("SELECT COUNT(*) FROM outages WHERE area = ?", (area,)).fetchone()[0]
    note = None
    if not ongoing:
        note = ("No outage is recorded as ongoing for this area at the snapshot. This does not prove that a "
                "single premises has power; a fault at one premises would not appear in area records.")
    return {"area": area, "snapshot": _NOW.strftime("%Y-%m-%d %H:%M") + " (Asia/Karachi)",
            "ongoing": ongoing, "scheduled": scheduled, "recently_restored": restored,
            "events_on_record": total, "note": note}
