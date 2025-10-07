from langchain.agents import create_react_agent, AgentExecutor
from dotenv import load_dotenv
import os

from langsmith import Client
from Model.groq_model_api import Load_GROQ_model
from Tools.tools_agent import unit_conversion_tool


load_dotenv()


client = Client(api_key=os.getenv("LANGSMITH_API_KEY"))
prompt = client.pull_prompt("hwchase17/react", include_model=True)


NINJAS_API_KEY = os.getenv("NINJAS_API_KEY")


agent = create_react_agent(
    llm=Load_GROQ_model(),
    tools=[unit_conversion_tool],
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[unit_conversion_tool],
    verbose=True,
    handle_parsing_errors=True
)


def Unit_Conversion_Agent(user_input="Convert 10 meters to feet"):
    query = {"input": user_input}
    response = agent_executor.invoke(query)
    return response['output']


if __name__ == "__main__":
    print(Unit_Conversion_Agent("Convert 2 Mile unit to Kilometer unit"))

