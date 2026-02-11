"""CLI entry point for the content strategist agent."""

import argparse
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Lisbon 5 Senses — Content Strategist Agent",
        epilog="Example: content-strategist 'family scavenger hunts in Alfama'",
    )
    parser.add_argument(
        "topic",
        help="The content topic or area to develop strategy for",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory to write output files (default: ./output)",
    )
    parser.add_argument(
        "--model",
        default="claude-sonnet-4-20250514",
        help="Anthropic model to use (default: claude-sonnet-4-20250514)",
    )

    args = parser.parse_args()

    try:
        from .orchestrator import run_content_strategist
    except ImportError:
        print(
            "Error: Missing dependency. Install with: pip install -e .",
            file=sys.stderr,
        )
        sys.exit(1)

    print(f"Content Strategist Agent — Lisbon 5 Senses")
    print(f"Topic: {args.topic}")
    print(f"Model: {args.model}")
    print("=" * 50)

    try:
        results = run_content_strategist(
            args.topic,
            output_dir=args.output_dir,
            model=args.model,
        )
    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        sys.exit(1)

    print("\n" + "=" * 50)
    print("Pipeline complete. Strategy documents:")
    for stage in results:
        print(f"  - {stage}")


if __name__ == "__main__":
    main()
