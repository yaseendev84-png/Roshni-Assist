"""Step 3 checkpoint: inspect the chunks, build the index, test 10 policy questions + 1 unrelated one."""
import sys

from rag import MAX_DISTANCE, build_index, load_chunks, retrieve

chunks = load_chunks()
print(f"{len(chunks)} chunks from {len({c['source'] for c in chunks})} documents")
sizes = [len(c["text"]) for c in chunks]
print(f"chunk size: smallest {min(sizes)}, largest {max(sizes)}, average {sum(sizes)//len(sizes)} characters")
if "--chunks" in sys.argv:
    for c in chunks:
        print(f"\n[{c['source']}] {c['heading']}  ({len(c['text'])} chars)\n{c['text'][:300]}")
    sys.exit()

print("\nBuilding the index (the first run downloads a small embedding model, please wait)...")
print("Stored", build_index(), "chunks in ChromaDB")

QUESTIONS = [
    ("What is the fuel price adjustment?", "02-understanding-your-bill.md"),
    ("How do I get my meter tested and what does it cost?", "03-billing-disputes.md"),
    ("What documents do I need to transfer the connection to my name?", "07-new-connection.md"),
    ("What happens if I only pay half the bill?", "04-payments.md"),
    ("Why can neighbouring areas have different load shedding?", "05-outages.md"),
    ("There is a wire sparking outside my house. What should I do?", "08-safety.md"),
    ("What is a protected customer?", "01-tariff-structure.md"),
    ("What happens if I pay late?", "04-payments.md"),
    ("How do I apply for a new connection?", "07-new-connection.md"),
    ("When should a complaint be escalated to a supervisor?", "06-complaints-escalation.md"),
    ("What is the best recipe for biryani?", "(none: unrelated question)"),
]
right = 0
for q, expected in QUESTIONS:
    result = retrieve(q, k=3)
    top = result["hits"][0]
    ok = top["source"] == expected
    right += ok
    print(f"\nQ: {q}\n   expected: {expected}")
    for h in result["hits"]:
        print(f"   {h['distance']:.3f}  {h['source']}  >  {h['heading']}")
    print("   enough_evidence:", result["enough_evidence"], f"(threshold {MAX_DISTANCE})",
          "| top file correct" if ok else "")
print(f"\nTop result in the expected file: {right} of 10 policy questions")
