"""Tool definitions for the content strategist agents."""

WEB_SEARCH_TOOL = {
    "type": "web_search_20250305",
    "name": "web_search",
    "max_uses": 10,
}


def get_template(template_name: str) -> str:
    """Read a strategy template from the /templates folder."""
    from pathlib import Path

    templates_dir = Path(__file__).parent.parent / "templates"
    template_file = templates_dir / f"{template_name}.md"

    if not template_file.exists():
        available = [f.stem for f in templates_dir.glob("*.md")]
        raise FileNotFoundError(
            f"Template '{template_name}' not found. Available: {available}"
        )

    return template_file.read_text()


def list_templates() -> list[str]:
    """List all available strategy templates."""
    from pathlib import Path

    templates_dir = Path(__file__).parent.parent / "templates"
    return [f.stem for f in templates_dir.glob("*.md")]
