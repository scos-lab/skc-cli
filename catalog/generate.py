#!/usr/bin/env python3
"""Generate model_catalog.json from OpenRouter API.

Usage:
    curl -s https://openrouter.ai/api/v1/models | python generate.py > model_catalog.json

Or run directly (requires httpx):
    python generate.py > model_catalog.json
"""

import json
import sys
from datetime import datetime


PROVIDER_MAP = {
    "anthropic": "claude",
    "google": "gemini",
    "openai": "openai",
}

SKIP_KEYWORDS = [":free", "gemma", "image", "audio", "embedding", "tts"]

# Gemini OAuth models (Code Assist scope — can't list via API, curate manually)
GEMINI_OAUTH_MODELS = [
    ("gemini-3.1-pro-preview", "Gemini 3.1 Pro", 1048576),
    ("gemini-3-flash-preview", "Gemini 3 Flash", 1048576),
    ("gemini-3.1-flash-lite-preview", "Gemini 3.1 Flash Lite", 1048576),
    ("gemini-2.5-pro", "Gemini 2.5 Pro", 1048576),
    ("gemini-2.5-flash", "Gemini 2.5 Flash", 1048576),
    ("gemini-2.0-flash", "Gemini 2.0 Flash", 1048576),
]


def generate(raw_data: dict) -> dict:
    models = raw_data.get("data", [])

    catalog = {
        "_comment": "Auto-generated from OpenRouter API. Edit freely or re-fetch via /model update.",
        "_source": "https://openrouter.ai/api/v1/models",
        "_updated": datetime.now().strftime("%Y-%m-%d"),
    }

    for or_prefix, cat_key in PROVIDER_MAP.items():
        entries = []
        provider_models = [m for m in models if m["id"].startswith(or_prefix + "/")]
        provider_models.sort(key=lambda m: m.get("created", 0), reverse=True)

        seen = set()
        for m in provider_models:
            mid = m["id"]
            if any(kw in mid.lower() for kw in SKIP_KEYWORDS):
                continue

            model_id = mid.split("/", 1)[1] if "/" in mid else mid
            if model_id in seen:
                continue
            seen.add(model_id)

            name = m.get("name", model_id)
            for prefix in ["Anthropic: ", "Google: ", "OpenAI: "]:
                if name.startswith(prefix):
                    name = name[len(prefix):]

            entry = {"id": model_id, "name": name, "ctx": m.get("context_length", 0)}

            pricing = m.get("pricing", {})
            if pricing.get("prompt") and pricing["prompt"] != "0":
                entry["price_in"] = pricing["prompt"]
                entry["price_out"] = pricing.get("completion", "0")

            entries.append(entry)

        catalog[cat_key] = entries

    # Gemini OAuth (curated subset)
    catalog["gemini-oauth"] = [
        {"id": mid, "name": name, "ctx": ctx}
        for mid, name, ctx in GEMINI_OAUTH_MODELS
    ]

    return catalog


def main():
    if not sys.stdin.isatty():
        raw = json.load(sys.stdin)
    else:
        try:
            import httpx
            resp = httpx.get("https://openrouter.ai/api/v1/models", timeout=10)
            resp.raise_for_status()
            raw = resp.json()
        except ImportError:
            print("Pipe OpenRouter JSON via stdin, or install httpx.", file=sys.stderr)
            sys.exit(1)

    catalog = generate(raw)
    print(json.dumps(catalog, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
