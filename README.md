# finmodel-ai

AI-powered financial modeling and analysis pipeline.

## Overview
Multi-agent system for processing financial documents (e.g. 10-K filings) and generating insights.

**Note:** Full agent functionality requires API keys for the underlying LLMs. The agents use Groq (for analysis) and Mistral (for document extraction). Set `GROQ_API_KEY` and `MISTRA_AI_API_KEY` via environment variables (see agents.py). Without valid keys the agents will fail at runtime.

## Features
- Agent-based architecture
- Document processing pipeline
- State management and tools for financial analysis

## Getting Started
Recommended: Python 3.11+

```bash
uv sync
# Optional: create a .env file with your LLM keys, for example:
# GROQ_API_KEY=gsk-...
# MISTRA_AI_API_KEY=...
python main.py
```

Note: `main.py` is currently a placeholder entry point. Core logic lives in the modules listed below. Check individual modules for the actual agent implementations before running.

## Project Layout
- `agents.py` — agent definitions and orchestration
- `states.py` — shared state models
- `tools.py` — tools used by the agents (file extractors for PDF, DOCX, CSV, Excel)
- `prompts.py` — prompt templates
- `pipeline.py` — placeholder for the main processing pipeline (currently empty; implement the orchestration here)

Core logic currently lives in the agent/state/tool modules above. The empty `pipeline.py` is reserved for the end-to-end flow that wires agents, states, and tools together.

## Dependencies
Managed with [uv](https://docs.astral.sh/uv/). See `pyproject.toml` for the full list. Run `uv sync` to install everything in a virtual environment.

## Environment Variables
- `GROQ_API_KEY` is required for the financial analysis agent.
- `MISTRA_AI_API_KEY` is required for the document extraction agent. (Note: the variable name uses "MISTRA" as defined in agents.py; it is the key for the Mistral API.)
- Document paths and other settings can be passed programmatically or via the pipeline once implemented.
- **Security:** Never commit API keys to the repository. Use a `.env` file (add it to `.gitignore`) and load via `python-dotenv` or similar. Example `.env` is not included to avoid accidental key exposure.
- **Tip:** Quickly verify keys are loaded with `python -c "import os; print('GROQ:', bool(os.getenv('GROQ_API_KEY'))); print('MISTRAL:', bool(os.getenv('MISTRA_AI_API_KEY')))"`.
- **Tip:** Create a `.env.example` with placeholder values (e.g. `GROQ_API_KEY=your_key_here`) and commit that instead of a real `.env`.
- **Tip:** Wrap agent calls in try/except to gracefully handle missing keys or API rate limits during development.
- **Tip:** You can also load keys from a `.env` file using `uv run --env-file .env python main.py` if you prefer not to export them in the shell.
- **Tip:** Double-check the exact variable name `MISTRA_AI_API_KEY` (not MISTRAL) matches the code in agents.py to avoid runtime KeyError.
- **Tip:** Verify API key connectivity early with a minimal test call before running full document pipelines to catch authentication or rate-limit issues.
- **Tip:** After setting keys, run `uv run python -c "import os; assert os.getenv('GROQ_API_KEY'); assert os.getenv('MISTRA_AI_API_KEY'); print('Keys loaded successfully')"` to confirm they are available in the environment.

## Next Steps
- Implement the orchestration logic in `pipeline.py` to connect agents, states, and tools.
- Add tests for document extraction and agent responses.
- Extend tools for additional financial data sources if needed.
- Consider pinning dependencies more tightly in `pyproject.toml` for reproducible builds.
- Add type hints across modules for better maintainability.
- Document required environment variables more fully (sample `.env.example`).
- Add robust error handling for missing API keys or invalid documents.

Updated: 2026-12-30
