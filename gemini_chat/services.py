from django.conf import settings
from openai import OpenAI

_GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

def gemini_chat_completion(messages: list[dict]) -> str:
    """
    messages: [{"role": "system"|"user"|"assistant", "content": "..."}]
    """
    if not settings.GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing. Put it into .env")

    client = OpenAI(
        api_key=settings.GEMINI_API_KEY,
        base_url=_GEMINI_BASE_URL,
    )

    resp = client.chat.completions.create(
        model=settings.GEMINI_MODEL,
        messages=messages,
    )

    # OpenAI-compatible response structure
    return (resp.choices[0].message.content or "").strip()
