from langchain.agents import initialize_agent
from langchain.agents import AgentType

from tools import tools
from llm import llm


agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    handle_parsing_errors=True   # IMPORTANT FIX
)