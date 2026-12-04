"""
SSE Accelerator — Gradio web interface
Ready for local use or Hugging Face Spaces.
"""

import json
import gradio as gr
from orchestrator import run_mvp

EXAMPLES = [
    ["Propose improved Li6PS5Cl variants with higher conductivity and better moisture stability",
     "ionic conductivity > 3 mS/cm at 25 °C with better air stability"],
    ["Find halide solid electrolytes with better air stability than sulfides",
     "room-temperature conductivity > 1 mS/cm and improved moisture tolerance"],
    ["Suggest synthesis improvements for argyrodite electrolytes",
     "higher ionic conductivity and scalable processing"]
]

def run_research(question: str, target: str):
    if not question.strip():
        return "Please enter a research question."
    try:
        result = run_mvp(
            query=question,
            target=target or "high room-temperature ionic conductivity + practical stability"
        )
        return json.dumps(result, indent=2)
    except Exception as e:
        return f"Error: {str(e)}\n\nTry a simpler query or check the logs."

with gr.Blocks(title="SSE Accelerator", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # Solid-State Electrolyte Research Accelerator
    Literature-grounded multi-agent system for solid-state battery electrolytes (sulfide / halide focus).

    **How it works:** Literature extraction → Hypothesis generation → Critic ranking → Synthesis plans.
    Outputs are research suggestions grounded in published literature — not validated experimental recipes.
    """)

    with gr.Row():
        with gr.Column(scale=2):
            question = gr.Textbox(
                label="Research question",
                placeholder="e.g. Propose improved Li6PS5Cl variants with higher conductivity and better moisture stability",
                lines=3
            )
            target = gr.Textbox(
                label="Target property (optional)",
                placeholder="e.g. ionic conductivity > 3 mS/cm at 25 °C with better air stability",
                lines=2
            )
            btn = gr.Button("Run Accelerator", variant="primary")
        with gr.Column(scale=1):
            gr.Markdown("### Example queries")
            gr.Examples(
                examples=EXAMPLES,
                inputs=[question, target],
                label=""
            )

    output = gr.Code(label="Results (JSON)", language="json", lines=20)
    btn.click(run_research, inputs=[question, target], outputs=output)

    gr.Markdown("""
    ---
    **Notes**
    - Default backend is a mock with realistic Li6PS5Cl data. Set `LLM_BACKEND=openrouter` or `ollama` for a live model.
    - Literature search uses Semantic Scholar (rate-limited; falls back to seed papers).
    - Open source: [github.com/pbtilbury9-commits/sse-accelerator](https://github.com/pbtilbury9-commits/sse-accelerator)
    """)

if __name__ == "__main__":
    demo.launch()
