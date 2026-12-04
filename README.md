# SSE Accelerator

Open agentic research accelerator for solid-state battery electrolytes (sulfide / halide focus).

## MVP Goal
Literature-grounded multi-agent system that generates hypotheses, ranks them, and proposes synthesis / experiment plans for solid-state electrolytes.

## Quick Start
```bash
pip install -r requirements.txt
python orchestrator.py
python app.py
```

## LLM Backend
Default is mock. Use LLM_BACKEND=ollama or openrouter (see llm.py).
