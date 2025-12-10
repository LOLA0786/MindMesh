def test_adapter_echo():
    from app.agents.llm_adapters.openai_adapter import OpenAIAdapter
    a = OpenAIAdapter()
    r = a.generate_reply("1", "hello", context=[])
    assert "agent reply" in r
