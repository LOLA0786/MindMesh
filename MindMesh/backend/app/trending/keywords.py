# Simple keyword extractor (placeholder)
import re
from collections import Counter

STOPWORDS = set(["the", "and", "you", "are", "this", "that", "for", "with", "was", "but", "not"])

def extract_keywords(text: str, top_n=5):
    words = re.findall(r"[a-zA-Z]+", text.lower())
    words = [w for w in words if w not in STOPWORDS and len(w) > 2]
    c = Counter(words)
    return [w for w,_ in c.most_common(top_n)]
