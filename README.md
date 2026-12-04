---
title: SSE Accelerator
emoji: 🔋
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
---

# SSE Accelerator

Open agentic research accelerator for solid-state battery electrolytes (sulfide / halide focus).

**Live demo:** This Space runs the Gradio interface. Enter a research question and get literature-grounded hypotheses + synthesis plans.

## What it does
Literature extraction → Hypothesis generation → Critic ranking → Synthesis plans.

Outputs are research suggestions grounded in published literature — not validated experimental recipes.

## Local use
```bash
git clone https://github.com/pbtilbury9-commits/sse-accelerator.git
cd sse-accelerator
pip install -r requirements.txt
python app.py
```

## LLM Backend
Default is mock (realistic Li6PS5Cl data). For a live model set environment variables:
- `LLM_BACKEND=openrouter` + `OPENROUTER_API_KEY`
- or `LLM_BACKEND=ollama`

## Repo
https://github.com/pbtilbury9-commits/sse-accelerator
