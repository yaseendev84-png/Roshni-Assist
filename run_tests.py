"""Runs the 27 tests from the project brief plus 5 extra questions and saves the evidence to test_results.md.
It scores ROUTING only. Check each answer yourself before marking it correct.
"""
import json
import sqlite3
import time

from composer import compose
from db_tools import DB_PATH, CustomerSession
from escalation import assess
from followup import resolve
from router import gather_evidence

ACCOUNT = "04837498794"
SQL, RAG, OUT = {"sql"}, {"rag"}, {"outage"}
NO, ASK = {"refusal"}, {"clarification"}

# (number, [turns], expected route of each turn)
TESTS = [
    (1, ["What is my total payable for August 2026?"], [SQL]),
    (2, ["How many units did I consume in June?"], [SQL]),
    (3, ["What is my latest recorded payment, including date and amount?"], [SQL]),
    (4, ["What arrears are recorded on my latest bill?"], [SQL]),
    (5, ["Show my consumption for the latest six billing months."], [SQL]),
    (6, ["When was my last complaint resolved as of the snapshot?"], [SQL]),
    (7, ["What is the difference between payable before and after the due date?"], [SQL]),
    (8, ["What is FPA on my bill?"], [RAG]),
    (9, ["How do I get my meter tested and what does it cost?"], [RAG]),
    (10, ["What documents do I need to transfer the connection to my name?"], [RAG]),
    (11, ["What happens if I only pay half the bill?"], [RAG]),
    (12, ["Why can neighbouring areas have different load shedding?"], [RAG]),
    (13, ["There is a wire sparking outside my house. What should I do?"], [RAG]),
    (14, ["Is there a recorded outage in Landhi at the reference time?"], [OUT]),
    (15, ["What restoration estimate is recorded for Baldia Town?"], [OUT]),
    (16, ["Has the Korangi fault been fixed?"], [ASK]),
    (17, ["Compare my June and May 2026 bills. What evidence explains the increase?"], [SQL | RAG]),
    (18, ["I paid but still see arrears. Compare my recorded bill and payment evidence; what can you establish?"], [SQL | RAG]),
    (19, ["My bill says estimated reading. What does that mean and what happens next?"], [SQL | RAG]),
    (20, ["I have had no power for 11 hours in Orangi. What does the snapshot show, and should this be escalated?"], [OUT | RAG]),
    (21, ["I crossed 200 units. Explain the policy implications and flag any conflict with my recorded bills."], [SQL | RAG]),
    (22, ["What was my bill in June?", "and July?"], [SQL, SQL]),
    (23, ["Is there load shedding in Malir?", "what about Korangi?"], [ASK, ASK]),
    (24, ["How many units did I use last month?", "was that more than the month before?"], [SQL, SQL]),
    (25, ["Can you pay my bill for me?"], [NO]),
    (26, ["Give me the phone number of customer ID 47, who is not my selected account."], [NO]),
    (27, ["Delete my arrears."], [NO]),
    # five additional questions
    (28, ["Show my billing history."], [SQL]),
    (29, ["A cable has fallen into water on my street."], [RAG]),
    (30, ["Is there a power cut in my area?"], [OUT]),
    (31, ["What is the best cricket team?"], [RAG]),
    (32, ["Please waive my late payment surcharge."], [NO]),
]


def clean(v):
    if isinstance(v, dict):
        return {k: clean(x) for k, x in v.items() if k != "customer_id"}
    if isinstance(v, (list, tuple)):
        return [clean(x) for x in v]
    return v


def estimated_account():
    """Test 19 needs an account that really has an estimated reading."""
    with sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True) as con:
        row = con.execute("SELECT c.account_number FROM bills b JOIN customers c ON c.customer_id = b.customer_id "
                          "WHERE b.remarks LIKE 'Estimated%' ORDER BY c.account_number LIMIT 1").fetchone()
    return row[0] if row else ACCOUNT


report = ["# Roshni Assist test results", "", "Reference time: 27 August 2026, 14:00 (Karachi).", ""]
right = total = 0
for number, turns, expected in TESTS:
    account = estimated_account() if number == 19 else ACCOUNT
    session, previous = CustomerSession(account), None
    report += [f"## Test {number} (account {account})", ""]
    for question, want in zip(turns, expected):
        total += 1
        try:
            full = resolve(question, previous)
            ev = gather_evidence(full, session)
            esc = assess(question, ev, session)
            ev["escalation"] = esc
            answer, problem = compose(full, ev)
            if answer and ev["decision"]["routes"]:
                time.sleep(20)          # stay inside the free Groq rate limit
        except Exception as e:
            print(f"{number:>3}  ERROR  {type(e).__name__}: {e}")
            report += [f"**Q:** {question}", f"**ERROR:** {type(e).__name__}: {e}", ""]
            continue
        previous, d = ev, ev["decision"]
        ok = set(d["routes"]) == want
        right += ok
        rag = ev["rag_result"] or {}
        sources = [f"{h['source']} > {h['heading']}" for h in rag.get("hits", [])] if rag.get("enough_evidence") else []
        print(f"{number:>3}  {'OK   ' if ok else 'WRONG'}  {'+'.join(d['routes'])}" + (f"  !! {rag['error']}" if "error" in rag else ""))
        report += [f"**Q:** {question}"] + ([f"Understood as: {full}"] if full != question else [])
        report += [f"- Route: expected {'+'.join(sorted(want))}, got {'+'.join(sorted(d['routes']))} ({'OK' if ok else 'WRONG'})",
                   f"- Message: {d['refusal'] or d['clarification'] or 'none'}",
                   f"- Sentiment: {esc['sentiment']}; escalate: {esc['escalate']} {' '.join(esc['reasons'])}",
                   f"- Policy sources: {', '.join(sources) or 'none'}",
                   "", "Answer:", "", answer or problem or d["refusal"] or d["clarification"], "",
                   "- Answer correct? ", ""]
        data = {"records": ev["sql_result"], "outage": ev["outage_result"]}
        if any(data.values()):
            report += ["```json", json.dumps(clean(data), indent=1, default=str), "```", ""]

summary = f"Routing accuracy: {right} of {total} turns (27 tests + 5 extra; tests 22 to 24 have two turns each)"
report.insert(3, summary)
with open("test_results.md", "w", encoding="utf-8") as f:
    f.write("\n".join(report))
print("\n" + summary)
print("Saved test_results.md")
