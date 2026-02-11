# CLAUDE.md — AI Assistant Guide for lisbon-5-senses

## Project Overview

**Lisbon 5 Senses** is a business that sells interactive activity guides, scavenger hunts, and tour guides for families and children to explore Lisbon's neighborhoods, museums, exhibitions, and shows.

## Repository Structure

```
/
├── agents/              # Multi-agent content strategist system
│   ├── __init__.py
│   ├── cli.py           # CLI entry point
│   ├── orchestrator.py  # Pipeline coordinator
│   ├── prompts.py       # System prompts for each sub-agent
│   ├── runner.py        # Single agent executor
│   └── tools.py         # Tool definitions (web search, templates)
├── templates/           # Strategy document templates
│   ├── content_brief.md
│   ├── campaign_plan.md
│   └── topic_cluster.md
├── output/              # Generated strategy documents (git-ignored)
├── pyproject.toml       # Python project config
├── .gitignore
├── README.md
└── CLAUDE.md
```

## Development Setup

```bash
pip install -e .
```

Requires `ANTHROPIC_API_KEY` environment variable to be set.

## Running the Content Strategist

```bash
# Via installed CLI
content-strategist "family scavenger hunts in Alfama"

# Or directly
python -m agents.cli "family scavenger hunts in Alfama"

# With options
content-strategist "Lisbon museum tours for kids" --model claude-sonnet-4-20250514 --output-dir ./output
```

## Architecture

The content strategist is a 3-stage multi-agent pipeline:

1. **Research Agent** — Uses web search to gather market intelligence (trends, competitors, audience insights)
2. **Analyst Agent** — Analyzes research to identify high-impact opportunities and market gaps
3. **Strategist Agent** — Produces strategy documents using templates from `/templates`

Each agent runs sequentially, passing its output to the next stage.

## Key Conventions

- **Templates:** Strategy templates live in `/templates`. The strategist agent references these when creating deliverables.
- **Output:** Generated documents go to `/output` (git-ignored).
- **Brand voice:** Warm, playful, informative, adventurous. See `agents/prompts.py` for full brand context.

## Git Workflow

- **Default remote branch:** `main`
- Write clear, descriptive commit messages
- Keep commits focused on a single logical change

## Notes for AI Assistants

- Always read existing files before proposing changes.
- Keep solutions simple; avoid over-engineering.
- Update this CLAUDE.md as the project evolves.
