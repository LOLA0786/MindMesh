# Fake mood classifier (placeholder)
def classify_mood(text: str):
    text = text.lower()
    if any(w in text for w in ["love", "great", "awesome", "excited"]):
        return "positive"
    if any(w in text for w in ["angry", "hate", "bad", "upset"]):
        return "negative"
    if any(w in text for w in ["tired", "meh", "bored"]):
        return "neutral"
    return "unknown"
