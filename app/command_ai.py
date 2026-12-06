"""OpenAI Responses API adapter for Command AI.

Uses only the Python standard library. Reads OPENAI_API_KEY from the
process environment; never stores credentials or performs workstation actions.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request


DEFAULT_MODEL = "gpt-5.5"
INSTRUCTIONS = (
    "You are Command AI, the conversational coordinator inside the user's AI "
    "Workstation. Be clear, practical, and honest about what the desktop app "
    "can currently do. You may discuss plans and help manage task descriptions, "
    "but you cannot execute shell commands, access files, control hardware, "
    "connect agents, or change permissions. Never claim an action was performed "
    "unless the application explicitly reports it. Ask before consequential actions."
)


class CommandAIError(RuntimeError):
    pass


def ask_command_ai(history: list[dict[str, str]], model: str = DEFAULT_MODEL) -> str:
    """Send conversation history to OpenAI and return the generated text."""
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise CommandAIError(
            "OpenAI API key not configured. Set OPENAI_API_KEY in Windows, "
            "then restart AI Workstation. API usage is billed separately from ChatGPT."
        )

    payload = {
        "model": model,
        "instructions": INSTRUCTIONS,
        "input": [
            {"role": item["role"], "content": item["content"]}
            for item in history[-30:]
            if item.get("role") in ("user", "assistant")
        ],
    }
    request = urllib.request.Request(
        "https://api.openai.com/v1/responses",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        try:
            message = json.loads(detail).get("error", {}).get("message", detail)
        except json.JSONDecodeError:
            message = detail
        raise CommandAIError(f"OpenAI API error ({exc.code}): {message}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise CommandAIError(f"Could not reach OpenAI: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise CommandAIError("OpenAI returned an unreadable response.") from exc

    text = result.get("output_text", "").strip()
    if not text:
        parts = []
        for output_item in result.get("output", []):
            if output_item.get("type") != "message":
                continue
            for content_item in output_item.get("content", []):
                if content_item.get("type") == "output_text":
                    parts.append(content_item.get("text", ""))
        text = "\\n".join(parts).strip()
    if not text:
        raise CommandAIError("The API returned no text. Check model access and try again.")
    return text
