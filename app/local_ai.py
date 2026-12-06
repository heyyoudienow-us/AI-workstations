"""Local-only Ollama chat adapter for Command AI.

This module contacts only the loopback interface. It never falls back to cloud AI.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request

OLLAMA_BASE_URL = "http://127.0.0.1:11434"
DEFAULT_LOCAL_MODEL = "qwen3:8b"
LOCAL_SYSTEM_PROMPT = (
    "You are Command AI, the local assistant inside the user's AI Workstation. "
    "Be practical, clear, and honest. You are running locally. You cannot execute "
    "commands, access files, control hardware, connect agents, or change permissions. "
    "Never claim an action was performed unless the application confirms it. "
    "Ask before consequential actions."
)


class LocalAIError(RuntimeError):
    """A local runtime or model error that can be shown safely in the UI."""


def _request_json(path: str, payload: dict | None = None, timeout: int = 300) -> dict:
    url = OLLAMA_BASE_URL + path
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url, data=data,
        headers={"Content-Type": "application/json"} if data is not None else {},
        method="POST" if data is not None else "GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        try:
            message = json.loads(detail).get("error", detail)
        except json.JSONDecodeError:
            message = detail
        raise LocalAIError(f"Local AI returned HTTP {exc.code}: {message}") from exc
    except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
        raise LocalAIError(
            "Ollama is not running on this PC. Install/start Ollama manually, then try again. "
            "No cloud service was contacted."
        ) from exc
    except json.JSONDecodeError as exc:
        raise LocalAIError("Ollama returned an invalid response.") from exc


def list_local_models() -> list[str]:
    """Return installed model tags from the local Ollama server."""
    result = _request_json("/api/tags", timeout=5)
    return [item.get("name", "") for item in result.get("models", []) if item.get("name")]


def ask_local_command_ai(
    history: list[dict[str, str]], model: str = DEFAULT_LOCAL_MODEL
) -> str:
    """Generate a reply using only the local Ollama server."""
    models = list_local_models()
    if model not in models:
        available = ", ".join(models) if models else "none detected"
        raise LocalAIError(
            f"Model '{model}' is not installed. Installed local models: {available}. "
            f"After setup, download it with: ollama pull {model}. "
            "This download requires internet; chatting after download works locally."
        )
    messages = [{"role": "system", "content": LOCAL_SYSTEM_PROMPT}]
    messages.extend(
        {"role": item["role"], "content": item["content"]}
        for item in history[-30:]
        if item.get("role") in ("user", "assistant")
    )
    result = _request_json(
        "/api/chat",
        {
            "model": model,
            "messages": messages,
            "stream": False,
            "options": {"num_ctx": 8192, "num_predict": 1024},
        },
    )
    content = result.get("message", {}).get("content", "").strip()
    if not content:
        raise LocalAIError("The local model returned an empty response.")
    return content
