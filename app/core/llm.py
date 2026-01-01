from openai import OpenAI
from app.config.settings import OPENAI_API_KEY
from app.config.prompts import SYSTEM_PROMPT

client = OpenAI(api_key=OPENAI_API_KEY)

def chat(message: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message}
        ],
        temperature=0.6
    )

    return response.choices[0].message.content
