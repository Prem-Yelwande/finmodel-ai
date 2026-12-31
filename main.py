"""Placeholder entry point for the finmodel-ai project.

Core agent logic, state models, and tools live in:
- agents.py
- states.py
- tools.py
- prompts.py

See README.md for the project overview and getting started instructions.
The main processing pipeline is still to be implemented in pipeline.py.

Usage:
    python main.py

Next steps:
    1. Review and refine prompts in prompts.py
    2. Implement end-to-end flow in pipeline.py
    3. Add unit tests for document extraction tools
    4. Set required LLM API keys via environment variables (see tools/agents)
    5. Add input validation for uploaded financial documents
"""

import sys
from pathlib import Path


def main() -> None:
    """Print project overview and module locations."""
    print("finmodel-ai — AI-powered financial modeling & analysis pipeline")
    print("Placeholder entry point. Core logic lives in the agent modules.")
    print(f"Working directory: {Path.cwd()}")
    print("  agents.py   — agent definitions and orchestration")
    print("  states.py   — shared state models")
    print("  tools.py    — document extraction tools (PDF, DOCX, CSV, Excel)")
    print("  prompts.py  — prompt templates")
    print("  pipeline.py — (coming soon) end-to-end analysis flow")
    print()

    # Quick sanity check that expected modules are present
    expected = ["agents.py", "states.py", "tools.py", "prompts.py"]
    missing = [name for name in expected if not Path(name).is_file()]
    if missing:
        print(f"Warning: missing expected module(s): {', '.join(missing)}")
        print("Make sure you are running from the project root.")
    else:
        print("All core modules are present in the current directory.")

    # Helpful check for environment configuration
    env_example = Path(".env.example")
    if env_example.is_file():
        print("Found .env.example — copy it to .env and fill in your API keys.")
    else:
        print("Tip: create a .env.example documenting required keys (GROQ_API_KEY, MISTRAL_AI_API_KEY, etc.).")

    print()
    print("Suggested next steps:")
    print("  - Finalize extraction tools and add error handling")
    print("  - Wire agents into a LangGraph or sequential pipeline")
    print("  - Add sample input documents and expected outputs for testing")
    print("  - Ensure LLM API keys are set in the environment before running agents")
    print("  - Consider adding a .env.example file documenting required keys")
    print("See README.md for setup, dependencies, and more details.")
    print()
    print("Tip: create a .env file with GROQ_API_KEY and MISTRAL_AI_API_KEY before importing agents.")
    print("Tip: run this script from the repository root so relative paths resolve correctly.")
    print("Tip: Load keys with python-dotenv (pip install python-dotenv) for convenience.")
    print("Tip: Never commit real API keys; use .env (gitignored) and .env.example as a template.")


if __name__ == "__main__":
    main()
