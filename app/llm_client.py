
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

from app.logger import get_logger

logger = get_logger("llm_client")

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
    start_time = time.perf_counter()
    chunk_count = 0

    logger.info("LLM request started | Model: %s", MODEL)

    try:
        stream = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            stream=True
        )

        for chunk in stream:
            content = chunk.choices[0].delta.content

            if content:
                chunk_count += 1
                yield content

        duration = time.perf_counter() - start_time

        logger.info(
            "Streaming completed | Chunks: %d | Duration: %.2f seconds",
            chunk_count,
            duration
        )

    except Exception as error:
        duration = time.perf_counter() - start_time

        logger.error(
            "LLM request failed | Error: %s | Duration: %.2f seconds",
            type(error).__name__,
            duration
        )

        raise
