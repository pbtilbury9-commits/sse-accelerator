"""
Simple Gradio UI stub for the SSE Accelerator MVP.
Run: python app.py
"""

import json
import gradio as gr
from orchestrator import run_mvp

def query_accelerator(research_question: str, target: str):
    result = run_mvp(
        query=research_question,
        seed_papers=["seed literature"],
        target=target or "high room-temperature ionic conductivity + improved air stability"
    )
    return json.dumps(result, indent=2)

with gr.Blocks(title="SSE Accelerator") as demo:
    gr.Markdown("# Solid-State Electrolyte Research Accelerator\nMVP — argyrodite / sulfide focus")
    question = gr.Textbox(
        label="Research question",
        value="Propose improved Li6PS5Cl variants with higher conductivity and better moisture stability"
    )
    target = gr.Textbox(
        label="Target property",
        value="ionic conductivity > 3 mS/cm at 25 °C with better air stability"
    )
    output = gr.Code(label="Result (JSON)", language="json")
    btn = gr.Button("Run agents")
    btn.click(query_accelerator, inputs=[question, target], outputs=output)

if __name__ == "__main__":
    demo.launch()
