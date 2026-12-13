"""Course module paths and instructor slide exports."""

from dataclasses import dataclass
import json
from pathlib import Path

MODULE_FOLDERS = {
    1: "module_1_evolution_of_search_to_rag",
    2: "module_2_embeddings_and_vector_stores",
    3: "module_3_rag_architecture",
    4: "module_4_synthetic_data_generation",
    5: "module_5_rag_evaluation_metrics",
    6: "module_6_semantic_search_evaluation",
    7: "module_7_production_deployment",
}

__all__ = ["MODULE_FOLDERS", "get_module_slides", "get_all_slides", "export_all_slides_to_markdown"]


@dataclass
class Slide:
    """One slide from an instructor deck."""

    slide_number: int
    title: str
    content: list[str]
    mermaid_diagram: str | None = None
    visual_notes: str | None = None
    speaker_notes: str | None = None


def _deck_path(number: int, filename: str) -> Path:
    return Path(__file__).parent / MODULE_FOLDERS[number] / filename


def get_module_slides(number: int):
    """Return the structured slides for one module."""
    data = json.loads(_deck_path(number, "slides.json").read_text(encoding="utf-8"))
    return [Slide(**item) for item in data]


def get_all_slides():
    """Return the slides for every module, keyed from 'module_1' to 'module_7'."""
    return {f"module_{n}": get_module_slides(n) for n in MODULE_FOLDERS}


def export_all_slides_to_markdown() -> str:
    """Return all slide decks as one Markdown document."""
    heading = (
        "# RAG Evaluation Course - Complete Slide Deck\n\n"
        "## Course: Evaluating RAG and Semantic Search Systems\n"
        "## Preparing for NVIDIA-Certified Professional: Agentic AI (NCP-AAI)\n\n"
        "---\n\n"
    )
    decks = [_deck_path(n, "slides.md").read_text(encoding="utf-8") for n in MODULE_FOLDERS]
    return heading + "\n\n".join(deck + "\n" for deck in decks)
