import os
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.agents import SequentialAgent
from google.adk.tools.langchain_tool import LangchainTool

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

load_dotenv()

model_name = os.getenv("MODEL")

# Wikipedia Tool
wiki_tool = LangchainTool(
    tool=WikipediaQueryRun(
        api_wrapper=WikipediaAPIWrapper()
    )
)

# Research Agent
research_agent = Agent(
    name="research_agent",

    model=model_name,

    instruction="""
Research the animal.
Use Wikipedia.
Give facts.
""",

    tools=[wiki_tool],

    output_key="research"
)

# Response Formatter
formatter = Agent(

    name="formatter",

    model=model_name,

    instruction="""
Convert research into friendly response.

Research:
{research}
"""
)

# Workflow
workflow = SequentialAgent(

    name="workflow",

    sub_agents=[
        research_agent,
        formatter
    ]
)

# Main Agent
root_agent = Agent(

    name="zoo_bot",

    model=model_name,

    instruction="""
Welcome user.
Ask which animal.
""",

    sub_agents=[workflow]
)