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

logging.basicConfig(filename="logs/writer.log", level=logging.INFO)


def write_report(research: str):
    logging.info("Writer: Composing final report.")
    llm = OllamaLLM(model="mistral", temperature=0)
    prompt = PromptTemplate.from_template(
        "You are a writer agent. Write a concise report based on these findings:\n{research}"
    )
    chain = prompt | llm | StrOutputParser()
    result = chain.invoke({"research": research})
    logging.info(f"Writer: Final report:\n{result}")
    return result


if __name__ == "__main__":
    import sys

    print(write_report(sys.argv[1]))
