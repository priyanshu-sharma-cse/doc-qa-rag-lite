"""Minimal RAG: chunk -> TF-IDF retrieve -> cited answer."""
import math, re
from collections import Counter

def chunk_text(text, size=40, overlap=10):
    words = text.split()
    if not words: return []
    step = max(size - overlap, 1)
    return [" ".join(words[i:i + size]) for i in range(0, len(words), step)]

def _tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())

class RagLite:
    def __init__(self):
        self.chunks = []  # (source, index, text)

    def add_document(self, source, text):
        for i, chunk in enumerate(chunk_text(text)):
            self.chunks.append((source, i, chunk))

    def _idf(self):
        df = Counter()
        for _, _, chunk in self.chunks:
            for tok in set(_tokens(chunk)): df[tok] += 1
        n = max(len(self.chunks), 1)
        return {tok: math.log((n + 1) / (c + 1)) + 1 for tok, c in df.items()}

    def search(self, question, top_k=3):
        idf = self._idf(); q = Counter(_tokens(question))
        scored = []
        for source, idx, chunk in self.chunks:
            tf = Counter(_tokens(chunk))
            score = sum(q[t] * tf.get(t, 0) * idf.get(t, 0) for t in q)
            if score > 0: scored.append((score, source, idx, chunk))
        return sorted(scored, reverse=True)[:top_k]

    def answer(self, question, top_k=3):
        hits = self.search(question, top_k)
        if not hits:
            return "I don't know — nothing in the documents matches that."
        lines = [f"{chunk} [{source}:{idx}]" for _, source, idx, chunk in hits]
        return "\n".join(lines)
