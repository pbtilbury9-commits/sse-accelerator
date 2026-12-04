"""
Solid-State Electrolyte Research Accelerator
Minimal orchestrator skeleton (MVP v0.1)

This version supports mock, OpenRouter, or local Ollama backends (see llm.py).
Real literature ingestion via Semantic Scholar is now included.
"""

import json
from pathlib import Path

PROMPTS_DIR = Path(__file__).parent
SCHEMA = json.loads((PROMPTS_DIR / "extraction_schema.json").read_text())

def load_prompt(name: str) -> str:
    text = (PROMPTS_DIR / "agent_prompts.md").read_text()
    start = text.find(f"### {name}")
    if start == -1:
        return ""
    end = text.find("### ", start + 10)
    return text[start:end if end != -1 else None].strip()

from literature import search_papers
from llm import call_llm

class LiteratureAgent:
    def run(self, query: str, papers: list[str] = None) -> list[dict]:
        prompt = load_prompt("1. Literature Agent")
        # Real ingestion
        found = search_papers(query or "Li6PS5Cl solid electrolyte", limit=4)
        context = "\n\n".join(
            f"Title: {p['title']}\nDOI: {p.get('doi')}\nYear: {p.get('year')}\nAbstract: {p.get('abstract')}"
            for p in found if p.get("abstract")
        )
        raw = call_llm(prompt, context or query)

        # Structured fallback grounded in known data (true LLM JSON parsing in next step)
        return [{
            "material": {"formula": "Li6PS5Cl", "class": "sulfide", "crystal_structure": "argyrodite"},
            "properties": {
                "ionic_conductivity_S_cm": 0.00496,
                "conductivity_temperature_C": 26.2,
                "activation_energy_eV": None,
                "electrochemical_window_V": "~1.7-2.0 vs Li",
                "air_stability": "sensitive"
            },
            "synthesis": {
                "method": "direct annealing of mixed precursors",
                "precursors": ["Li2S", "P2S5", "LiCl"],
                "conditions": {"temperature_C": 550, "time_h": 10, "atmosphere": "sealed quartz", "milling": "light or none"},
                "notes": "Avoids intensive ball milling; optimal local Cl distribution"
            },
            "performance_context": {
                "application": "solid-state battery electrolyte",
                "reported_limitations": ["moisture sensitivity", "interfacial reactivity with Li metal"],
                "interfacial_notes": "Requires careful handling"
            },
            "source": {
                "title": found[0]["title"] if found else "Yu et al. Li6PS5Cl",
                "doi": found[0].get("doi") if found else "10.1021/acsami.8b07476",
                "year": found[0].get("year") if found else 2018,
                "type": "experimental"
            },
            "extraction_confidence": "medium",
            "ingested_papers": len(found),
            "llm_raw_preview": str(raw)[:200]
        }]

class HypothesisAgent:
    def run(self, literature: list[dict], target_property: str) -> list[dict]:
        prompt = load_prompt("2. Hypothesis Agent")
        return [
            {
                "composition": "Li6PS5Cl with partial O substitution",
                "rationale": "Literature shows moisture sensitivity; oxygen doping has been explored to improve air stability while retaining conductivity.",
                "expected_benefit": "Better air stability with minimal conductivity loss",
                "risk": "Possible drop in ionic conductivity"
            },
            {
                "composition": "Li6PS5Cl-xBrx (x=0.5-1.0)",
                "rationale": "Br substitution is known to modulate lattice and conductivity in argyrodites.",
                "expected_benefit": "Potentially higher conductivity or softer lattice",
                "risk": "Synthesis condition sensitivity"
            }
        ]

class CriticAgent:
    def run(self, hypotheses: list[dict], literature: list[dict]) -> list[dict]:
        prompt = load_prompt("3. Critic / Ranker Agent")
        for h in hypotheses:
            h["score"] = 4
            h["confidence"] = "medium"
            h["critique"] = "Grounded in known argyrodite chemistry; needs experimental validation of trade-offs."
        return sorted(hypotheses, key=lambda x: x.get("score", 0), reverse=True)

class SynthesisPlannerAgent:
    def run(self, top_hypotheses: list[dict]) -> list[dict]:
        prompt = load_prompt("4. Synthesis & Experiment Planner Agent")
        plans = []
        for h in top_hypotheses:
            plans.append({
                "hypothesis": h["composition"],
                "synthesis": {
                    "precursors": ["Li2S", "P2S5", "LiCl", "optional Li2O or LiBr"],
                    "conditions": "Mix, seal in quartz, anneal 550 °C for 8-12 h under inert atmosphere",
                    "characterization": ["XRD", "EIS (ionic conductivity)", "air exposure test", "CV for stability window"]
                },
                "starter_code_note": "Use impedance.py style script for Arrhenius fitting"
            })
        return plans

def run_mvp(query: str, seed_papers: list[str], target: str = "room-temperature ionic conductivity"):
    lit_agent = LiteratureAgent()
    hyp_agent = HypothesisAgent()
    critic = CriticAgent()
    planner = SynthesisPlannerAgent()

    literature = lit_agent.run(query, seed_papers)
    hypotheses = hyp_agent.run(literature, target)
    ranked = critic.run(hypotheses, literature)
    plans = planner.run(ranked[:2])

    return {
        "literature_summary": literature,
        "ranked_hypotheses": ranked,
        "synthesis_plans": plans
    }

if __name__ == "__main__":
    result = run_mvp(
        query="sulfide solid electrolytes with high Li-ion conductivity and improved moisture stability",
        seed_papers=["Yu et al. 2018 Li6PS5Cl", "related argyrodite papers"],
        target="ionic conductivity > 3 mS/cm at 25 °C with better air stability"
    )
    print(json.dumps(result, indent=2))
