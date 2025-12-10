# Fake embedding generator for now (replace with real model later)
def embed_text(text: str):
    # Return a pseudo-vector of fixed size
    return [float(len(text) % 7), float(len(text) % 13), float(len(text) % 5)]
