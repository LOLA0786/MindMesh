def test_extract_keywords():
    from app.trending.keywords import extract_keywords
    kws = extract_keywords("MindMesh is awesome awesome awesome project")
    assert "awesome" in kws
