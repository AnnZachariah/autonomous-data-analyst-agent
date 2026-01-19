from langchain_core.prompts import ChatPromptTemplate
from langchain_community.llms import Ollama

llm = Ollama(model="llama3")

planner_prompt = ChatPromptTemplate.from_template("""
You are a senior data analyst.

Break the following problem into clear analytical steps.
Problem: {problem}

Return steps as a numbered list.
""")

def create_plan(problem: str):
    return llm.invoke(planner_prompt.format(problem=problem))
