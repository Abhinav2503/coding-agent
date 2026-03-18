from langchain.tools import Tool
from llm import llm


# -----------------------------
# Code Generator
# -----------------------------
def generate_code(prompt: str):
    return llm.invoke(
        f"""
You are an expert software developer.

Your task is to generate programming code.

Instructions:
- Understand the user's request.
- Write clean and correct code.
- Add comments if helpful.
- Support multiple languages (Python, Java, C++, JavaScript).

User request:
{prompt}

Return only the code.
"""
    )


# -----------------------------
# Code Explainer
# -----------------------------
def explain_code(prompt: str):
    return llm.invoke(
        f"""
You are a programming tutor.

Explain the following code clearly.

Instructions:
- Describe what the code does.
- Explain important logic step by step.
- Mention the algorithm if applicable.
- Keep explanation simple.

Code:
{prompt}
"""
    )


# -----------------------------
# Code Debugger
# -----------------------------
def debug_code(prompt: str):
    return llm.invoke(
        f"""
You are a senior software engineer specializing in debugging.

Instructions:
- Identify errors in the code.
- Explain the issue.
- Provide corrected code.

Code to debug:
{prompt}
"""
    )


# -----------------------------
# Code Optimizer
# -----------------------------
def optimize_code(prompt: str):
    return llm.invoke(
        f"""
You are a software performance expert.

Instructions:
- Improve efficiency of the code.
- Improve readability.
- Suggest better logic if possible.

Code:
{prompt}
"""
    )


# -----------------------------
# Tool Definitions
# -----------------------------
tools = [
    Tool(
        name="Code Generator",
        func=generate_code,
        description="Use this when the user asks to write, generate, create, or implement programming code."
    ),
    Tool(
        name="Code Explainer",
        func=explain_code,
        description="Use this when the user asks to explain, understand, analyze, or describe programming code."
    ),
    Tool(
        name="Code Debugger",
        func=debug_code,
        description="Use this when the user asks to fix, debug, correct, or troubleshoot code errors."
    ),
    Tool(
        name="Code Optimizer",
        func=optimize_code,
        description="Use this when the user asks to optimize, improve, refactor, or make code faster or cleaner."
    )
]