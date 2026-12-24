"""Step 5: Streamlit chat screen. Shows the retrieved evidence (no LLM yet).
Run with:  streamlit run app.py
"""
import streamlit as st

from composer import compose
from db_tools import AccountNotFound, CustomerSession
from escalation import assess
from followup import resolve
from router import gather_evidence

st.set_page_config(page_title="Roshni Assist", page_icon="💡")
st.title("💡 Roshni Assist")
st.caption("Training project with synthetic data. Not a real utility service.")


def clean(value):
    """Remove the internal customer_id before showing anything."""
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items() if k != "customer_id"}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    return value


def show_escalation(e):
    if not e:
        return
    st.caption("Sentiment: " + e["sentiment"])
    if e["urgent"]:
        st.error("DANGER: stay well away, do not touch anything, and keep others back.")
    if e["escalate"]:
        to = ", ".join(e["departments"]) or "a supervisor"
        st.warning(f"Escalation recommended to {to}:\n\n" + "\n".join("- " + r for r in e["reasons"]))
    elif e["asked"]:
        st.info("No escalation trigger was found in your message or records.")
    for note in e["notes"]:
        st.caption(note)


def show_evidence(ev):
    d = ev["decision"]
    st.caption("Route: " + " + ".join(d["routes"]))
    show_escalation(ev.get("escalation"))
    if d["refusal"]:
        st.warning(d["refusal"])
        return
    if d["clarification"]:
        st.info(d["clarification"] + " Type the full area name.")
        return

    if ev.get("answer"):
        st.markdown(ev["answer"])
    if ev.get("problem"):
        st.info(ev["problem"])
    st.divider()
    st.caption("Evidence used")

    for name, result in ev["sql_result"] or []:
        st.markdown(f"**Your records: {name}**")
        if result:
            st.json(clean(result))
        else:
            st.write("No record found.")

    outage = ev["outage_result"]
    if outage:
        st.markdown(f"**Outages in {outage['area']}** (as of {outage['snapshot']})")
        if outage["note"]:
            st.write(outage["note"])
        for key in ("ongoing", "scheduled", "recently_restored"):
            if outage[key]:
                st.write(key.replace("_", " ").title())
                st.json(outage[key])

    rag = ev["rag_result"]
    if rag:
        st.markdown("**Policy**")
        if "error" in rag:
            st.error(rag["error"])
        elif not rag["enough_evidence"]:
            st.write("Insufficient evidence in the policy documents.")
        else:
            for hit in rag["hits"]:
                with st.expander(f"{hit['source']} > {hit['heading']}"):
                    st.markdown(hit["text"])


# ---- Login ----------------------------------------------------------------
# Only the account number is kept: a SQLite connection cannot be reused across Streamlit reruns.
if "account" not in st.session_state:
    with st.form("login"):
        account = st.text_input("Account number")
        if st.form_submit_button("Log in"):
            try:
                CustomerSession(account)
                st.session_state.account = account.strip()
                st.session_state.history = []
                st.rerun()
            except AccountNotFound:
                st.error("Account not found. Please check the number.")
    st.stop()

session = CustomerSession(st.session_state.account)
st.sidebar.write("**SOLO STUDIO**")
st.sidebar.write(f"{session.account_number} · {session.area}")
if st.sidebar.button("Log out"):
    st.session_state.clear()
    st.rerun()

# ---- Chat -----------------------------------------------------------------
for question, ev in st.session_state.history:
    st.chat_message("user").write(question)
    with st.chat_message("assistant"):
        show_evidence(ev)

question = st.chat_input("Ask about your bill, outages or policies")
if question:
    st.chat_message("user").write(question)
    with st.chat_message("assistant"):
        try:
            previous = st.session_state.history[-1][1] if st.session_state.history else None
            full = resolve(question, previous)
            if full != question:
                st.caption(f"Understood as: {full}")
            ev = gather_evidence(full, session)
            ev["escalation"] = assess(question, ev, session)
            with st.spinner("Writing the answer..."):
                ev["answer"], ev["problem"] = compose(full, ev)
            st.session_state.history.append((question, ev))
            show_evidence(ev)
        except Exception as e:
            st.error(f"Sorry, I could not answer that ({type(e).__name__}). Please try rewording it.")
