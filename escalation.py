"""Step 7: sentiment and escalation, following 06-complaints-escalation.md.
Sentiment is read separately. Anger alone never escalates.
"""
import re
from collections import Counter
from datetime import date, timedelta

from db_tools import ASSISTANT_NOW
from outage_tools import get_outage_status

TODAY = ASSISTANT_NOW.date()

ANGRY = r"\b(angry|furious|frustrat\w*|fed up|useless|terrible|worst|ridiculous|pathetic|unacceptable|annoyed|disgusting|sick of)\b"
SAFETY = (r"spark|electric shock|got a shock|electrocut|\bfire\b|smoke|burning|"
          r"(fallen|broken|loose|hanging|live|exposed)\s+(\w+\s+)?(wire|cable|conductor)|"
          r"(wire|cable|conductor)s?\b.{0,30}\b(fallen|fell|broken|loose|hanging|water|ground)")
SUPPLY = r"no power|no electricity|no supply|without power|without electricity|power (is )?(gone|out)|light is gone"
CRITICAL_SITE = r"hospital|pumping station|water pump"
SUPERVISOR = (r"\b(i want|i need|i would like|let me|can i|could i|please|connect me|get me|give me|transfer me)\b"
              r".{0,30}\b(supervisor|manager)\b")

# complaint type: (number of working days, department). 0 days = hours target in the policy
TARGETS = {"Safety Hazard": (0, "Safety and Emergency"), "Power Outage": (0, "Operations"),
           "Voltage Fluctuation": (3, "Operations"), "Meter Issue": (7, "Metering"),
           "Billing Dispute": (15, "Billing"), "New Connection": (30, "New Connections"),
           "Load Enhancement": (21, "New Connections"), "Name Change": (10, "Customer Services")}


def _working_days(start, end):
    """Monday to Friday after the filing date (public holidays are not counted)."""
    return sum((start + timedelta(days=i)).weekday() < 5 for i in range(1, (end - start).days + 1))


def _overdue(c):
    if c["complaint_type"] not in TARGETS:
        return False
    days = TARGETS[c["complaint_type"]][0]
    filed = date.fromisoformat(c["filed_date"][:10])
    return _working_days(filed, TODAY) > days if days else (TODAY - filed).days >= 1


def assess(question, ev, session):
    q = question.lower()
    frustrated = bool(re.search(ANGRY, q))
    reasons, notes, departments = [], [], []
    urgent = bool(re.search(SAFETY, q))

    if urgent:
        reasons.append("A safety hazard is reported (no waiting period, target 2 hours).")
        departments.append("Safety and Emergency")

    # Supply failure beyond 8 hours: stated by the customer, or on record for the area
    if re.search(SUPPLY, q):
        stated = re.search(r"(\d+(?:\.\d+)?)\s*(?:hours?|hrs?)\b", q)
        area = ev["decision"].get("area") or session.area
        outage = ev.get("outage_result") or get_outage_status(area)
        longest = max((o.get("hours_so_far") or 0 for o in outage["ongoing"]), default=0)
        if stated and float(stated.group(1)) > 8:
            reasons.append(f"You report no supply for {stated.group(1)} hours (limit is 8).")
            departments.append("Operations")
        elif longest > 8:
            reasons.append(f"An outage in {outage['area']} has run {longest} hours (limit is 8).")
            departments.append("Operations")

    if re.search(CRITICAL_SITE, q) and (urgent or re.search(SUPPLY, q)):
        reasons.append("A critical service connection is mentioned (needs to be verified).")

    if re.search(SUPERVISOR, q):
        reasons.append("You asked for a supervisor.")

    # Account complaints: only checked when the message is about a problem
    if frustrated or re.search(r"complain|escalat|supervisor|still|again|not resolved", q):
        complaints = session.list_complaints(1000)
        open_ones = [c for c in complaints if c["status_as_of_snapshot"] != "Resolved"]
        for kind, n in Counter(c["complaint_type"] for c in open_ones).items():
            if n >= 3:
                reasons.append(f"{n} unresolved {kind} complaints (3 or more).")
                departments.append(TARGETS.get(kind, (0, "Customer Services"))[1])
        for c in open_ones:
            if not _overdue(c):
                continue
            text = f"Complaint {c['complaint_id']} ({c['complaint_type']}, filed {c['filed_date']}) is past its target."
            if c["status_as_of_snapshot"] == "In Progress" or frustrated:
                reasons.append(text)
                departments.append(c["assigned_department"])
            else:
                notes.append(text)

    return {"sentiment": "frustrated" if frustrated else "neutral", "escalate": bool(reasons),
            "urgent": urgent, "reasons": reasons, "notes": notes,
            "departments": list(dict.fromkeys(departments)),
            "asked": "escalat" in q}
