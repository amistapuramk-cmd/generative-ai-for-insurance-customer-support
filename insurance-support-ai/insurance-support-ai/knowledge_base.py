"""Tiny keyword-overlap retriever over data/faqs.json (swap for a vector DB later)."""
import json, re
from pathlib import Path

STOP = {"the", "a", "an", "is", "to", "my", "i", "how", "do", "can", "what", "of", "and", "for", "me", "in", "it"}

def tokenize(text):
    return [w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP]

class KnowledgeBase:
    def __init__(self, path=None):
        path = path or Path(__file__).parent / "data" / "faqs.json"
        self.entries = json.loads(Path(path).read_text(encoding="utf-8"))

    def search(self, query, top_k=3):
        q = set(tokenize(query))
        scored = []
        for e in self.entries:
            kws = set(e["keywords"]) | set(tokenize(e["topic"]))
            score = len(q & kws)
            if score:
                scored.append((score, e))
        scored.sort(key=lambda x: -x[0])
        return [e for _, e in scored[:top_k]]
