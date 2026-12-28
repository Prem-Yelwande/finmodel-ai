"""Agent definitions for the financial modeling pipeline.

Uses Groq (for analysis) and Mistral (for document extraction).
API keys are loaded from environment variables via python-dotenv.

Import the factory functions Doc_extractor() and Fin_analyst() to obtain
ready-to-use agents. Both expect the corresponding environment variables
to be set before import.
"""

from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import *
import os
from dotenv import load_dotenv
from prompts import Extractor_prompt, Financial_prompt
from states import *
from langchain_core.globals import set_verbose, set_debug
from langgraph.graph import StateGraph
from langgraph.constants import END
from typing import Any

load_dotenv()

# Validate required API keys early for better error messages
# This fails fast at import time so developers know immediately if setup is incomplete.
if not os.getenv("GROQ_API_KEY"):
    raise ValueError(
        "GROQ_API_KEY environment variable is not set. "
        "Create a .env file with GROQ_API_KEY=your_key or export it in your shell. "
        "Get a key from https://console.groq.com/"
    )
if not os.getenv("MISTRA_AI_API_KEY"):
    raise ValueError(
        "MISTRA_AI_API_KEY environment variable is not set. "
        "Create a .env file with MISTRA_AI_API_KEY=your_key or export it in your shell. "
        "Get a key from the Mistral AI console."
    )

# Primary LLM for financial analysis (fast, via Groq)
# temperature=0 produces deterministic, reproducible outputs suitable for analysis
# Model choice: openai/gpt-oss-120b balances speed and capability on Groq.
# Note: temperature=0 is recommended for financial tasks to avoid non-deterministic numbers.
# Lower temperature reduces variability in numeric extractions and summaries.
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

# Secondary LLM for structured document extraction (via Mistral)
# temperature=0 for consistent extraction results
# mistral-small-latest is cost-effective for extraction tasks.
# Lower temperature reduces variability in structured outputs.
llm1 = ChatMistralAI(
    model="mistral-small-latest",
    api_key=os.getenv("MISTRA_AI_API_KEY"),
    temperature=0
)

def Doc_extractor() -> Any:
    """Create an agent that extracts structured financial data from documents.

    Returns a configured LangChain agent ready for document extraction tasks.
    Call this after ensuring MISTRA_AI_API_KEY is set.
    """
    return create_agent(
        model=llm1,
        tools=[file_type_detector, pdf_extractor],
        system_prompt=Extractor_prompt(),
        response_format=FinancialData
    )

def Fin_analyst() -> Any:
    """Create an agent that produces financial analysis from extracted data.

    Returns a configured LangChain agent ready for analysis tasks.
    Call this after ensuring GROQ_API_KEY is set.
    """
    return create_agent(
        model=llm,
        system_prompt=Financial_prompt(),
        response_format=FinancialAnalysisResult
    )
