import os
import numpy as np
from sentence_transformers import SentenceTransformer

def load_docs(folder="docs"):
    docs = []
    for f in os.listdir(folder):
        if f.endswith(".md"):
            with open(f"{folder}/{f}", encoding="utf-8") as fh:
                docs.append({"source": f, "text": fh.read()})
    return docs

def chunk_text(text, size=150, overlap=30):
    words = text.split()
    chunks = []
    step = size - overlap
    for start in range(0, len(words), step):
        chunks.append(" ".join(words[start:start + size]))
    return chunks

docs = load_docs()
chunks = []
for d in docs:
    for piece in chunk_text(d["text"]):
        chunks.append({"source": d["source"], "text": piece})
print(len(docs), "docs ->", len(chunks), "chunks")

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode([c["text"] for c in chunks], normalize_embeddings=True, show_progress_bar=True)

def retrieve(query, k=4):
    q = model.encode([query], normalize_embeddings=True)[0]
    scores = emb @ q
    top_idx = np.argsort(scores)[::-1][:k]
    return [(chunks[i], float(scores[i])) for i in top_idx]

if __name__ == "__main__":
    for question in ["How do I add a query parameter?",
                     "How do I run a task in the background?",
                     "How do I enable CORS?"]:
        print("\nQ:", question)
        for c, s in retrieve(question):
            print(f"  {s:.2f} | {c['source']} | {c['text'][:100]}...")