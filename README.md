# Roshni Assist (365 Electric AI Assistant)

A chat assistant for a fictional electricity company. It answers questions about your bill, outages and company policy.

All data is synthetic. This is a training project and is not connected to any real utility.

## What it does
- Looks up the logged-in customer's bills, payments and complaints (read-only)
- Searches 8 policy documents (ChromaDB)
- Shows outages at the fixed snapshot time: 27 August 2026, 14:00 (Karachi)
- Remembers follow-ups such as "and July?"
- Flags escalation using the written policy, not anger alone
- Refuses payments, balance changes and other customers' data
- Writes the final answer with an LLM, using only the retrieved evidence

## Architecture
```mermaid
flowchart TD
    U[Streamlit chat] --> F[followup.py]
    F --> R[router.py: plain Python rules]
    R --> S[db_tools.py: SQLite, read-only]
    R --> P[rag.py: ChromaDB]
    R --> O[outage_tools.py]
    S --> E[escalation.py]
    P --> E
    O --> E
    E --> C[composer.py: Groq LLM]
    C --> U
```

## Setup (Windows, fresh start)
```
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```
Put the course CSV files in `data/` and the policy files in `knowledge_base/`, then:
```
python load_data.py
python test_rag.py
python -m streamlit run app.py
```
Sample account number: `04837498794`

## Environment variables
Create a `.env` file (never commit it):

| Name | Needed | Meaning |
|---|---|---|
| GROQ_API_KEY | For written answers | Key from console.groq.com |
| GROQ_MODEL | No | Default: openai/gpt-oss-120b |

Without a key the app still shows the evidence.

## Testing
```
python run_tests.py
```
Routing accuracy: 35 of 35 turns (27 tests plus 5 extra questions; tests 22 to 24 have two turns). This measures routing only, not answer correctness. Evidence is saved in `test_results.md`.

## Data rules and quality notes
- The database is opened read-only, and every account query is filtered by the logged-in customer.
- Arrears carry forward, so months are never added together.
- A complaint "Resolved" after the snapshot date is treated as unresolved.
- Complaint times are dates only. Working days are Monday to Friday, without public holidays.
- There is no critical-connection field, so it is only detected from the message.
- Source CSV files are never changed.

## Failure analysis
| Problem | Cause | Fix |
|---|---|---|
| Policy search failed | tokenizers 1.0.0 removed a function ChromaDB uses | `tokenizers<1.0` |
| Test 19 showed the wrong bill | It read the latest bill, not the one marked estimated | Look for the latest bill with a remark |
| Test 18 had no payment record | The "compare" rule ran before the "paid and arrears" rule | Check "paid and arrears" first |
| Test 24 follow-up not understood | "the month before" was not handled | Added a rule in `followup.py` |
| "Understood as" text was wrong | "What about" stayed in the rewritten question | Removed it |

## Limitations
- Login uses only the account number, with no password.
- Routing and sentiment use keyword rules, so unusual wording or typos can be misread.
- Follow-up memory covers month, area and "month before" questions only.
- The question and retrieved evidence are sent to Groq to write the answer.
- Test 14: the written answer leaves out the expected restoration time (it is shown in the evidence).
- Test 20: the written answer puts reworded policy text inside quotation marks.

## External tools and AI help
Libraries: Streamlit, pandas, ChromaDB, Groq, python-dotenv. Code was developed with help from an AI assistant (Claude).

## Author
Muhammad Yaseen Botaj  
SOLO STUDIO
