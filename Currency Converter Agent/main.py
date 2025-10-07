from Model.groq_model_api import Load_Groq_model
from Tools.agent_tools import get_conversion_factor,currency_convert
from langchain.agents import create_react_agent, AgentExecutor
from langsmith import Client
import os
from dotenv import load_dotenv

load_dotenv()


client = Client(api_key=os.getenv("LANGSMITH_API_KEY"))
prompt = client.pull_prompt("hwchase17/react", include_model=True)

agent = create_react_agent(
    llm=Load_Groq_model(),
    tools=[get_conversion_factor,currency_convert],
    prompt=prompt
)
agent_executor = AgentExecutor(
    agent=agent,
    tools=[get_conversion_factor,currency_convert],
    verbose=False,
    handle_parsing_errors=True # handlying output parsering error
)

def Currency_Agent(user_input="Convert 5 AFN currency to PKR Currency"):        
    query = {"input": user_input}
    response = agent_executor.invoke(query)
    return response['output']


if __name__ == "__main__":
    rate = Currency_Agent("Convert 5 AFN currency to PKR Currency")
    print(rate)