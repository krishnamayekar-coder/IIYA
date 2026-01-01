import json
from app.core.llm import chat
from app.config.prompts import INTENT_PROMPT

def parse_intent(text):
    prompt = f"{INTENT_PROMPT}\nUser: {text}"
    response = chat(prompt)
    return json.loads(response)
