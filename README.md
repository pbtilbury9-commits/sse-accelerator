# SSE Accelerator

Open agentic research accelerator for solid-state battery electrolytes (sulfide / halide focus).

## MVP Goal
Literature-grounded multi-agent system that generates hypotheses, ranks them, and proposes synthesis / experiment plans for solid-state electrolytes.

## Quick Start
```bash
pip install -r requirements.txt
python orchestrator.py          # run once and print JSON
python app.py                   # launch Gradio UI
```

## Structure
- `agent_prompts.md` — System prompts for the four agents
- `extraction_schema.json` — Target schema for literature extraction
- `orchestrator.py` — Sequential agent loop (currently uses mock LLM with real Li6PS5Cl example)
- `app.py` — Minimal Gradio interface
- `seed_papers.md` — Starting list of key papers (includes 24 mS/cm mixed-halide result)
- `EVALUATION.md` — Checklist for judging output quality
- `llm.py` — Mock / OpenRouter / Ollama backends

## LLM Backend (open-source friendly)

Default is mock. Switch with environment variables:

```bash
# Local open model via Ollama
export LLM_BACKEND=ollama
export OLLAMA_MODEL=llama3.1
python orchestrator.py

# OpenRouter (defaults to an open Llama model)
export LLM_BACKEND=openrouter
export OPENROUTER_API_KEY=your_key
export OPENROUTER_MODEL=meta-llama/llama-3.1-8b-instruct
python orchestrator.py
```

See `llm.py` for the implementation.

## Sub-domain Focus
Solid-state battery electrolytes, starting with sulfide argyrodites (Li6PS5Cl, mixed Cl/Br, LGPS-type).
