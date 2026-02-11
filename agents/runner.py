"""Agent runner — executes a single sub-agent with the Anthropic API."""

import anthropic

from .tools import WEB_SEARCH_TOOL


def run_agent(
    client: anthropic.Anthropic,
    system_prompt: str,
    user_message: str,
    *,
    use_web_search: bool = False,
    model: str = "claude-sonnet-4-20250514",
) -> str:
    """Run a single agent and return its text response.

    Args:
        client: Anthropic API client.
        system_prompt: The agent's system prompt defining its role.
        user_message: The user/orchestrator message to process.
        use_web_search: Whether to enable web search for this agent.
        model: Model to use for this agent.

    Returns:
        The agent's text response.
    """
    kwargs: dict = {
        "model": model,
        "max_tokens": 4096,
        "system": system_prompt,
        "messages": [{"role": "user", "content": user_message}],
    }

    if use_web_search:
        kwargs["tools"] = [WEB_SEARCH_TOOL]

    response = client.messages.create(**kwargs)

    # Extract text blocks from the response
    text_parts = []
    for block in response.content:
        if block.type == "text":
            text_parts.append(block.text)

    return "\n".join(text_parts)
