from app.trending.keywords import extract_keywords
from app.trending.mood import classify_mood
from app.trending.embeddings import embed_text

class TrendingPipeline:
    def process_message(self, text: str):
        return {
            "keywords": extract_keywords(text),
            "mood": classify_mood(text),
            "embedding": embed_text(text),
        }
