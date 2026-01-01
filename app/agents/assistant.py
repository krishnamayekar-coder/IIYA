from app.core.intent_parser import parse_intent
from app.core.llm import chat
from app.actions.registry import execute

def handle(text):
    intent = parse_intent(text)

    if intent["intent"] == "chat":
        return chat(text)

    result = execute(intent)
    return result
