import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ASSISTANT_NAME = "IIYA"
WAKE_WORD = "hey iiya"
