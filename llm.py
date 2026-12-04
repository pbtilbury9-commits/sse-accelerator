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
    # Return plausible structured JSON depending on which agent is calling
    if "Literature Agent" in prompt or "extract" in prompt.lower():
        return json.dumps([{
            "material": {"formula": "Li6PS5Cl", "class": "sulfide", "crystal_structure": "argyrodite"},
            "properties": {"ionic_conductivity_S_cm": 0.00496, "conductivity_temperature_C": 26.2, "air_stability": "sensitive"},
            "synthesis": {"method": "direct annealing", "precursors": ["Li2S", "P2S5", "LiCl"], "conditions": {"temperature_C": 550, "time_h": 10}},
            "source": {"title": "Yu et al. Li6PS5Cl", "doi": "10.1021/acsami.8b07476", "year": 2018},
            "extraction_confidence": "high"
        }])
    if "Hypothesis Agent" in prompt or "generate" in prompt.lower():
        return json.dumps([
            {"composition": "Li6PS5Cl with partial O substitution", "rationale": "Improve moisture stability", "expected_benefit": "Better air stability", "risk": "Possible conductivity drop", "supporting_dois": ["10.1021/acsami.8b07476"]},
            {"composition": "Li5.5PS4.5ClBr0.5", "rationale": "Mixed halide known to boost conductivity", "expected_benefit": "Higher RT conductivity", "risk": "Synthesis sensitivity", "supporting_dois": ["10.1021/acs.chemmater.0c04650"]}
        ])
    if "Critic" in prompt or "rank" in prompt.lower():
        return json.dumps([
            {"composition": "Li5.5PS4.5ClBr0.5", "score": 5, "confidence": "high", "critique": "Well supported by mixed-halide literature", "supporting_dois": ["10.1021/acs.chemmater.0c04650"]},
            {"composition": "Li6PS5Cl with partial O substitution", "score": 3, "confidence": "medium", "critique": "Plausible but needs stronger evidence on conductivity retention", "supporting_dois": ["10.1021/acsami.8b07476"]}
        ])
    return json.dumps({"status": "mock", "note": "Default mock response"})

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
