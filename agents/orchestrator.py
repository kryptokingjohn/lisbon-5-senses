"""Orchestrator — coordinates the multi-agent content strategist pipeline."""

from pathlib import Path

import anthropic

from .prompts import ANALYST_PROMPT, RESEARCHER_PROMPT, STRATEGIST_PROMPT
from .runner import run_agent
from .tools import get_template, list_templates


def run_content_strategist(
    topic: str,
    *,
    client: anthropic.Anthropic | None = None,
    output_dir: Path | None = None,
    model: str = "claude-sonnet-4-20250514",
) -> dict[str, str]:
    """Run the full content strategist pipeline.

    Pipeline:
        1. Research Agent — researches the topic with web search
        2. Analyst Agent — analyzes findings and identifies opportunities
        3. Strategist Agent — produces strategy documents from templates

    Args:
        topic: The content topic or area to develop strategy for.
        client: Anthropic client (created from env if not provided).
        output_dir: Directory to write output files to.
        model: Model to use for all agents.

    Returns:
        Dict with keys: research, analysis, strategy — each containing
        the respective agent's output.
    """
    if client is None:
        client = anthropic.Anthropic()

    if output_dir is None:
        output_dir = Path(__file__).parent.parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    results: dict[str, str] = {}

    # --- Stage 1: Research ---
    print("[1/3] Research Agent — gathering market intelligence...")
    research_prompt = (
        f"Research the following topic for Lisbon 5 Senses content strategy:\n\n"
        f"**Topic:** {topic}\n\n"
        f"Use web search to find trending topics, competitor content, "
        f"audience insights, and market gaps related to this topic in the "
        f"context of family tourism and activities in Lisbon."
    )
    results["research"] = run_agent(
        client,
        RESEARCHER_PROMPT,
        research_prompt,
        use_web_search=True,
        model=model,
    )
    print("    Research complete.")

    # --- Stage 2: Analysis ---
    print("[2/3] Analyst Agent — analyzing findings...")
    analysis_prompt = (
        f"Analyze the following research findings and identify the highest-impact "
        f"content opportunities for Lisbon 5 Senses.\n\n"
        f"**Original Topic:** {topic}\n\n"
        f"**Research Findings:**\n{results['research']}"
    )
    results["analysis"] = run_agent(
        client,
        ANALYST_PROMPT,
        analysis_prompt,
        model=model,
    )
    print("    Analysis complete.")

    # --- Stage 3: Strategy ---
    print("[3/3] Strategist Agent — creating strategy documents...")
    available_templates = list_templates()
    templates_text = ""
    for name in available_templates:
        templates_text += f"\n\n---\n### Template: {name}\n\n{get_template(name)}"

    strategy_prompt = (
        f"Create a complete content strategy for Lisbon 5 Senses based on the "
        f"research and analysis below. Use the provided templates to structure "
        f"your deliverables.\n\n"
        f"**Original Topic:** {topic}\n\n"
        f"**Research Findings:**\n{results['research']}\n\n"
        f"**Analysis & Recommendations:**\n{results['analysis']}\n\n"
        f"**Strategy Templates to Use:**\n{templates_text}\n\n"
        f"Fill in ALL templates with specific, actionable content based on the "
        f"research and analysis. Produce complete, ready-to-execute strategy "
        f"documents."
    )
    results["strategy"] = run_agent(
        client,
        STRATEGIST_PROMPT,
        strategy_prompt,
        model=model,
    )
    print("    Strategy complete.")

    # --- Write outputs ---
    slug = topic.lower().replace(" ", "-")[:50]
    for stage, content in results.items():
        filepath = output_dir / f"{slug}_{stage}.md"
        filepath.write_text(content)
        print(f"    Wrote {filepath}")

    return results
