#!/usr/bin/env python3
# ==========================================================
# File: planner.py
# Author: Charles Webster
# Created: 20-Oct-2025
# Description:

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

"""from `langchain_ollama import OllamaLLM`from `langchain_ollama import OllamaLLM`
<Module-level docstring>

This script performs <task description>. It can be executed
as a standalone utility from the command line. All dependencies
should be installed in the active virtual environment.
"""

import warnings

warnings.filterwarnings(
    "ignore",
    category=UserWarning,
    module="langchain_core._api.deprecation",
)

import logging
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

logging.basicConfig(filename="logs/planner.log", level=logging.INFO)


def plan(goal: str):
    logging.info(f"Planner: Planning task for goal: {goal}")
    llm = OllamaLLM(model="mistral", temperature=0)
    prompt = PromptTemplate.from_template(
        "You are a planner agent. Break down this goal into steps: \n\n{goal}"
    )
    chain = prompt | llm | StrOutputParser()
    result = chain.invoke({"goal": goal})
    logging.info(f"Planner: Plan generated:\n{result}")
    return result


# Run only when executed directly (not when imported)
if __name__ == "__main__":
    import sys

    print(plan(sys.argv[1]))
