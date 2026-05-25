from __future__ import annotations

import json
import os
from pathlib import Path

import anthropic


def _load_env() -> None:
    env_path = Path(__file__).parent / ".env"
    if not env_path.exists():
        return
    with open(env_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key not in os.environ:
                    os.environ[key] = value


def suggest_recipes(ingredients: set[str]) -> str:
    _load_env()
    client = anthropic.Anthropic()

    tools: list[anthropic.types.ToolParam] = [
        {
            "name": "get_pantry_ingredients",
            "description": "Get the list of ingredients currently available in the pantry.",
            "input_schema": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        }
    ]

    messages: list[anthropic.types.MessageParam] = [
        {
            "role": "user",
            "content": (
                "Check what ingredients are available in my pantry and suggest "
                "3 possible recipes I could make using some of those ingredients. "
                "For each recipe, list which pantry ingredients it uses."
            ),
        }
    ]

    while True:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system=(
                "You are a creative chef assistant. Use the get_pantry_ingredients "
                "tool to check what's available, then suggest exactly 3 diverse and "
                "practical recipes. Be concise. Format each as a numbered item with "
                "the recipe name followed by the pantry ingredients it uses."
            ),
            tools=tools,
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            return next(
                (block.text for block in response.content if hasattr(block, "text")),
                "No recipes generated.",
            )

        if response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})
            tool_results: list[anthropic.types.ToolResultBlockParam] = []
            for block in response.content:
                if block.type == "tool_use" and block.name == "get_pantry_ingredients":
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": json.dumps(sorted(ingredients)),
                        }
                    )
            messages.append({"role": "user", "content": tool_results})
        else:
            break

    return "Could not generate recipes."
