# agent_utils.py
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


def run_llm(prompt_text: str, input_key: str, value: str, temperature=0.0):
    llm = OllamaLLM(model="mistral", temperature=temperature)
    prompt = PromptTemplate.from_template(prompt_text)
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({input_key: value})
