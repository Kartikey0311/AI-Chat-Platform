
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

# Load environment variables
load_dotenv(dotenv_path=ENV_FILE, override=True)

# Retrieve API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(f"GROQ_API_KEY not found. Checked: {ENV_FILE}")

# Initialise Groq client
client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=2
)

MODEL = "openai/gpt-oss-120b"
# MODEL = "invalid-model-for-testing"


def get_response(messages: list) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    return response.choices[0].message.content
