from langchain.agents import create_react_agent, AgentExecutor
from dotenv import load_dotenv
import os

from langsmith import Client
from Model.groq_model_api import Load_GROQ_model
from Tools.tools_agent import get_stock_market

load_dotenv()


from langchain.agents import Tool


tools = [
    Tool(
        name="get_stock_market",
        func=get_stock_market,
        description="Get latest stock price by ticker symbol, e.g. AAPL, TSLA."
        # return_direct=True
    )
]




client = Client(api_key=os.getenv("LANGSMITH_API_KEY"))
prompt = client.pull_prompt("hwchase17/react", include_model=True)


agent = create_react_agent(
    llm=Load_GROQ_model(),
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)


def Stock_Market_Agent(user_input="What is the Stock Price of TESLA?"):
    query = {"input": user_input}
    response = agent_executor.invoke(query)
    return response['output']



if __name__ == "__main__":
    print(Stock_Market_Agent("What is the Stock Price of CNN news?"))
    # model = Load_GROQ_model()
    # response = model.invoke("What is the Stock Price of TESLA?")
    # print(response.content)

