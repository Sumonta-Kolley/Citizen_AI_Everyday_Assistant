import os
from collections.abc import Iterator

from ollama import Client

MODEL = os.getenv("OLLAMA_MODEL", "gemma4:e2b")
HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")


def _request(category, question, temperature, top_p, top_k, num_predict, num_ctx):
    return {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": (
                "You are Citizen AI, a friendly everyday assistant. "
                "Write clearly in the user's language, using useful headings and short paragraphs. "
                "For letters, provide an editable draft with placeholders for missing details. "
                "For bills, explain supplied numbers without inventing charges or tariffs. "
                "Ask for missing information when needed and do not claim to file applications or complaints."
            )},
            {"role": "user", "content": f"Service: {category}\n\nRequest: {question}"},
        ],
        "options": {
            "temperature": temperature, "top_p": top_p, "top_k": top_k,
            "num_predict": num_predict, "num_ctx": num_ctx,
        },
    }


def generate_response(category, question, temperature=1.0, top_p=0.95,
                      top_k=64, num_predict=500, num_ctx=4096) -> str:
    client = Client(host=HOST, timeout=300.0)
    response = client.chat(**_request(category, question, temperature, top_p,
                                      top_k, num_predict, num_ctx), stream=False)
    return response.message.content or ""


def generate_stream(category, question, temperature=1.0, top_p=0.95,
                    top_k=64, num_predict=500, num_ctx=4096) -> Iterator[str]:
    client = Client(host=HOST, timeout=300.0)
    stream = client.chat(**_request(category, question, temperature, top_p,
                                    top_k, num_predict, num_ctx), stream=True)
    for chunk in stream:
        if chunk.message.content:
            yield chunk.message.content
