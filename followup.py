"""Step 6: memory for follow-up questions ("and July?", "what about Korangi?").
A short follow-up is rewritten into a full question, using the previous one.
"""
import calendar
import re

from db_tools import resolve_month
from outage_tools import find_area

MONTH = (r"\b(?:(?:january|february|march|april|may|june|july|august|september|october|november|december|"
         r"jan|feb|mar|apr|jun|jul|aug|sept|sep|oct|nov|dec)\b(?:\s+20\d\d)?|"
         r"this month\b|last month\b|the month before\b|month before last\b)")
STARTS = r"^\s*(and|what about|how about|same for|also for)\b"


def resolve(question, previous):
    """previous = the last evidence dictionary, or None. Returns the question to send to the router."""
    if not previous:
        return question
    old = previous["decision"]["question"]

    # "was that more than the month before?"
    if re.search(r"\b(was|is) (that|it) (more|less|higher|lower)\b.*\bmonth before\b", question, re.I):
        found = re.search(MONTH, old, re.I)
        year, num = map(int, resolve_month(found.group(0) if found else "this month").split("-"))
        year_b, num_b = (year - 1, 12) if num == 1 else (year, num - 1)
        what = "units" if "unit" in old.lower() else "bill"
        return (f"Compare my {what} for {calendar.month_name[num_b]} {year_b} "
                f"and {calendar.month_name[num]} {year}")
    month = re.search(MONTH, question, re.I)
    area = find_area(question)
    is_follow_up = re.search(STARTS, question, re.I) or len(question.split()) <= 3
    if not is_follow_up or not (month or area["status"] != "none"):
        return question

    if month:
        new = month.group(0)
        if re.search(MONTH, old, re.I):
            return re.sub(MONTH, new, old, count=1, flags=re.I)
        return f"{old.rstrip(' ?.')} for {new}?"

    # A new area: only makes sense after an outage question or "which area?"
    routes = previous["decision"]["routes"]
    if "outage" not in routes and "clarification" not in routes:
        return question
    if area["status"] == "ambiguous":
        rest = re.sub(STARTS, "", question, flags=re.I).strip(" ,?.")
        return f"Is there an outage in {rest}?"
    name = area["areas"][0]
    old_area = previous["decision"]["area"]
    if old_area and old_area.lower() in old.lower():
        return re.sub(re.escape(old_area), lambda _: name, old, flags=re.I)
    return f"Is there an outage in {name}?"
