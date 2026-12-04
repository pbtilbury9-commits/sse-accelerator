# SSE Accelerator

Open agentic research accelerator for solid-state battery electrolytes (sulfide / halide focus).

## MVP Goal
Literature-grounded multi-agent system that generates hypotheses, ranks them, and proposes synthesis / experiment plans for solid-state electrolytes.

## Progress
- [x] Step 1: Real literature ingestion (Semantic Scholar + fallback)
- [x] Step 2: True multi-agent LLM loop with structured JSON parsing + critic ranking
- [ ] Step 3: Strong grounding & citations
- [ ] Later: domain data, evaluation harness, better UI

## Quick Start
```bash
pip install -r requirements.txt
python orchestrator.py          # run once and print JSON
python app.py                   # launch Gradio UI
```

## Structure
- `literature.py` — Semantic Scholar search + fallback seed
- `orchestrator.py` — Sequential agent loop with JSON extraction
- `llm.py` — Mock / OpenRouter / Ollama backends (mock now returns agent-specific JSON)
- `agent_prompts.md` — System prompts for the four agents
- `extraction_schema.json` — Target schema for literature extraction
- `app.py` — Minimal Gradio interface
- `seed_papers.md` — Starting list of key papers
- `EVALUATION.md` — Checklist for judging output quality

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

## Sub-domain Focus
Solid-state battery electrolytes, starting with sulfide argyrodites (Li6PS5Cl, mixed Cl/Br, LGPS-type).
