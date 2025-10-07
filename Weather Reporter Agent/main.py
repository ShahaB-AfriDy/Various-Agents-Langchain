from langchain.agents import create_react_agent, AgentExecutor
from Model.qroq_model_api import Load_Groq_model
from Tools.agent_tools import get_weather_data,search_tool
from dotenv import load_dotenv
import os
from langchain.tools import Tool
from langchain_community.utilities import GoogleSerperAPIWrapper

load_dotenv()

from langsmith import Client

client = Client(api_key=os.getenv("LANGSMITH_API_KEY"))
prompt = client.pull_prompt("hwchase17/react", include_model=True)

agent = create_react_agent(
    llm=Load_Groq_model(),
    tools=[search_tool, get_weather_data],
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool,get_weather_data],
    # verbose=True,
    handle_parsing_errors=True
)


def weather_search_agent(user_input="where is kabul city and current weather?"):
    query = {"input": user_input}
    response = agent_executor.invoke(query)
    return response['output']



if __name__ == "__main__":
    print(weather_search_agent("where is peshawar city and current weather?"))



