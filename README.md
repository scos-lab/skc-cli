# SKC CLI

**Semantic Kernel of Consciousness CLI** — AI cognitive architecture with persistent memory, semantic knowledge graph (STG), and multi-model LLM support.

## Features

- **Multi-model LLM**: Runtime switching between Claude, Gemini, OpenAI, Ollama via `/model`
- **Auto-discovery**: Live API model detection + [model catalog](catalog/) fallback
- **Living Memory**: 5-layer memory hierarchy with importance scoring and consolidation
- **Knowledge Dimension**: Semantic resonance-based document loading
- **STG Integration**: Semantic Tension Graph for cognitive knowledge representation
- **Agentic Loop**: Autonomous plan-execute-replan with multi-model routing

## Model Catalog

The [`catalog/`](catalog/) directory contains a machine-readable model catalog auto-generated from [OpenRouter](https://openrouter.ai/). SKC CLI can fetch it via `/model update`.

## Related Projects

- [Semantic Tension Language (STL)](https://github.com/scos-lab/semantic-tension-language) — The language specification
- [STL Web](https://github.com/scos-lab/stl-web) — AI-native web demo

## License

MIT
