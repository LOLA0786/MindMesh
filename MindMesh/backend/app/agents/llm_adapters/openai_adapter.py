# Placeholder OpenAI adapter - replace with real API integration
import os
import time
from typing import List, Dict

class OpenAIAdapter:
    def __init__(self):
        # expect OPENAI_API_KEY in env when used
        self.api_key = os.getenv("OPENAI_API_KEY", None)

    def generate_reply(self, room_id: str, message: str, context: List[Dict]=None, user: str="anon"):
        # Placeholder: produce a deterministic echo reply for now
        # Replace with real calls to OpenAI/Anthropic
        ctx = ""
        if context:
            ctx = "\n".join([f"{c.get('role','')}: {c.get('text','')}" for c in context])
        reply = f"[agent reply] room={room_id} user={user} message={message} (ctx: {ctx[:200]})"
        # simulate latency
        time.sleep(0.5)
        return reply
