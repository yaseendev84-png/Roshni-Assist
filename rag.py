"""Step 3: policy retrieval (RAG) over the 8 knowledge-base documents.

1. Each Markdown file is split by its headings, so a chunk is one idea.
2. Tables are never cut in half (tariff rows stay readable).
3. Long sections are cut to about 800 characters with about 100 characters of overlap.
4. Every chunk keeps its source filename and heading as metadata.
5. Chunks are embedded and stored in ChromaDB (saved in the chroma_db folder).
6. retrieve() returns the best chunks with their distance. If even the best chunk is
   too far away, enough_evidence is False and the app must say "insufficient evidence".
"""
import re
from pathlib import Path

KB_DIR = Path(__file__).parent / "knowledge_base"
CHROMA_DIR = Path(__file__).parent / "chroma_db"
COLLECTION = "roshni_policies"
CHUNK_CHARS = 800
OVERLAP_CHARS = 100
# Smaller distance = closer meaning (cosine distance). Tune this with test_rag.py.
MAX_DISTANCE = 0.60


def _blocks(section_text):
    """Split a section into paragraphs, keeping a whole table as one block."""
    blocks, current, in_table = [], [], False
    for line in section_text.splitlines():
        is_table = line.strip().startswith("|")
        if is_table != in_table and current:
            blocks.append("\n".join(current).strip())
            current = []
        in_table = is_table
        if not line.strip() and not in_table:
            if current:
                blocks.append("\n".join(current).strip())
                current = []
            continue
        current.append(line)
    if current:
        blocks.append("\n".join(current).strip())
    return [b for b in blocks if b]


def _pack(blocks):
    """Join blocks into pieces of about CHUNK_CHARS, with a small overlap between pieces."""
    pieces, current = [], ""
    for block in blocks:
        if current and len(current) + len(block) + 2 > CHUNK_CHARS:
            pieces.append(current)
            tail = current[-OVERLAP_CHARS:]
            tail = tail[tail.find(" ") + 1:] if " " in tail else tail   # start on a word
            current = tail + "\n\n" + block if not block.startswith("|") else block
        else:
            current = f"{current}\n\n{block}" if current else block
    if current:
        pieces.append(current)
    return pieces


def load_chunks(kb_dir=KB_DIR):
    chunks = []
    # normally the files are in knowledge_base/; also accept the numbered files next to this script
    paths = sorted(Path(kb_dir).glob("0*.md")) or sorted(Path(__file__).parent.glob("0*.md"))
    for path in paths:
        text = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", text, re.M)
        title = title_match.group(1).strip() if title_match else path.stem
        # split at every '## ' heading
        parts = re.split(r"^##\s+", text, flags=re.M)
        sections = [("Introduction", parts[0])] + [
            (p.splitlines()[0].strip(), "\n".join(p.splitlines()[1:])) for p in parts[1:] if p.strip()]
        for heading, body in sections:
            body = re.sub(r"^#\s+.+$", "", body, flags=re.M).strip()   # drop the title line
            if len(body) < 40:
                continue
            for i, piece in enumerate(_pack(_blocks(body))):
                chunks.append({
                    "id": f"{path.stem}::{heading}::{i}",
                    "source": path.name,
                    "doc_title": title,
                    "heading": heading,
                    # the heading is placed in the text so the embedding "knows" the topic
                    "text": f"{title} - {heading}\n{piece}",
                })
    return chunks


def _collection():
    import chromadb
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    return client, client.get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})


def build_index():
    """Create (or rebuild) the persisted index. Returns the number of chunks stored."""
    client, _ = _collection()
    try:
        client.delete_collection(COLLECTION)
    except Exception:
        pass
    _, col = _collection()
    chunks = load_chunks()
    col.add(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        metadatas=[{"source": c["source"], "heading": c["heading"], "doc_title": c["doc_title"]} for c in chunks],
    )
    return len(chunks)


def retrieve(question, k=3, max_distance=MAX_DISTANCE):
    _, col = _collection()
    if col.count() == 0:          # fresh install or first run on a server: build the index
        build_index()
        _, col = _collection()
    res = col.query(query_texts=[question], n_results=k)
    hits = []
    for text, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        hits.append({"source": meta["source"], "heading": meta["heading"], "text": text, "distance": round(dist, 3)})
    return {"hits": hits,
            "enough_evidence": bool(hits) and hits[0]["distance"] <= max_distance}
