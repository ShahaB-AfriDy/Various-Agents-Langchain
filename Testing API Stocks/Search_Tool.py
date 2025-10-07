from langchain.agents import create_react_agent, AgentExecutor
from dotenv import load_dotenv
import os
from langsmith import Client
from langchain_groq import ChatGroq
from Tools.tools_agent import Search_Tool

load_dotenv()



search_tool = Search_Tool()




model = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    # model="llama-3.1-8b-instant"
    model="llama-3.3-70b-versatile",
    max_tokens=250
)


client = Client(api_key=os.getenv("LANGSMITH_API_KEY"))
prompt = client.pull_prompt("hwchase17/react", include_model=True)

agent = create_react_agent(
    llm=model,
    tools=[search_tool],
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool],
    verbose=True,
    handle_parsing_errors=True
)


def searching_agent(user_input="where is kabul city?"):
    query = {"input": user_input}
    response = agent_executor.invoke(query)
    return response['output']



if __name__ == "__main__":
    print(searching_agent("who is first army chief of Pakistan?"))

