# SKC Model Catalog

Machine-readable catalog of LLM models for SKC CLI's `/model` command.

## Usage

SKC CLI fetches this file to discover available models:

```
/model update    # fetches latest catalog from this repo
```

## Data Source

`model_catalog.json` is auto-generated from the [OpenRouter API](https://openrouter.ai/api/v1/models), which aggregates 300+ models across all major providers.

### Providers Included

| Key | Provider | Models |
|-----|----------|--------|
| `claude` | Anthropic | Claude Opus/Sonnet/Haiku series |
| `gemini` | Google (API key) | Gemini 3.x / 2.x series |
| `gemini-oauth` | Google (OAuth) | Subset for Code Assist API |
| `openai` | OpenAI | GPT-5.x / o-series |

### Schema

```json
{
  "claude": [
    {
      "id": "claude-sonnet-4.6",       // model ID to pass to API
      "name": "Claude Sonnet 4.6",     // human-readable name
      "ctx": 1000000,                  // context window (tokens)
      "price_in": "0.000003",          // USD per input token (optional)
      "price_out": "0.000015"          // USD per output token (optional)
    }
  ]
}
```

## Updating

To regenerate from OpenRouter:

```bash
curl -s https://openrouter.ai/api/v1/models | python catalog/generate.py > catalog/model_catalog.json
```

Or manually edit `model_catalog.json` and commit.
