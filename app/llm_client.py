
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE, override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(f"GROQ_API_KEY not found. Checked: {ENV_FILE}")

client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=2
)

MODEL = "openai/gpt-oss-120b"


def stream_response(messages: list):
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content
