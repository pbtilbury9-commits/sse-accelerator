"""
LLM backends for the SSE Accelerator.
Set LLM_BACKEND=mock|openrouter|ollama
"""

import os
import json
import requests

BACKEND = os.getenv("LLM_BACKEND", "mock")

def call_llm(prompt: str, context: str = "") -> str:
    full = f"{prompt}\n\nContext:\n{context}" if context else prompt

    if BACKEND == "openrouter":
        return _openrouter(full)
    if BACKEND == "ollama":
        return _ollama(full)
    return _mock(full)

def _mock(prompt: str) -> str:
    return json.dumps({
        "status": "mock",
        "note": "Set LLM_BACKEND=openrouter or ollama to use a real model",
        "prompt_preview": prompt[:100]
    })

def _openrouter(prompt: str) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return json.dumps({"error": "OPENROUTER_API_KEY not set"})
    model = os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3.1-8b-instruct")  # open model default
    resp = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3
        },
        timeout=60
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]

def _ollama(prompt: str) -> str:
    model = os.getenv("OLLAMA_MODEL", "llama3.1")
    base = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    resp = requests.post(
        f"{base}/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
        timeout=120
    )
    resp.raise_for_status()
    return resp.json().get("response", "")
