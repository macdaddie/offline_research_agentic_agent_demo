#!/usr/bin/env python3
# ==========================================================
# File: <filename>.py
# Author: Charles Webster
# Created: <YYYY-MM-DD>
# Description:
#     <Briefly describe what the script does.>
#
# Environment:
#     Python 3.x (via ~/.venvs/base)
#     Activate with:
#         source ~/.venvs/base/bin/activate
#
# Usage:
#     python3 <filename>.py [--options]
#
# Dependencies:
#     <List libraries required, e.g., requests, pandas>
#
# Notes:
#     <Any additional notes about logging, error handling,
#     or how it interacts with external systems.>
# ==========================================================

"""
<Module-level docstring>

This script performs <task description>. It can be executed
as a standalone utility from the command line. All dependencies
should be installed in the active virtual environment.
"""

import logging
import warnings

warnings.filterwarnings(
    "ignore",
    category=UserWarning,
    module="langchain_core._api.deprecation",
)
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pathlib import Path

# Configure logging
logging.basicConfig(filename="logs/researcher.log", level=logging.INFO)


def research(plan: str):
    logging.info("Researcher: Starting research based on plan.")
    llm = OllamaLLM(model="mistral", temperature=0)
    data_dir = Path("data")
    text_files = list(data_dir.glob("*.txt"))

    if not text_files:
        logging.warning("Researcher: No text files found in 'data/' directory.")
        return "No data sources available for research."

    # Concatenate all text files
    corpus = ""
    for file in text_files:
        logging.info(f"Researcher: Reading file {file.name}")
        try:
            content = file.read_text(encoding="utf-8")
            corpus += f"\n---\nSource: {file.name}\n{content}\n"
        except Exception as e:
            logging.error(f"Researcher: Error reading {file.name}: {e}")

    prompt = PromptTemplate.from_template(
        "You are a research agent. Based on this plan:\n{plan}\n\n"
        "Analyze the following documents and extract relevant insights. "
        "Synthesize key themes, avoid redundancy, and highlight any contrasting points.\n\n"
        "{corpus}"
    )
    chain = prompt | llm | StrOutputParser()
    result = chain.invoke({"plan": plan, "corpus": corpus or ""})
    logging.info(f"Researcher: Research summary:\n{result}")
    return result


if __name__ == "__main__":
    import sys

    print(research(sys.argv[1]))
