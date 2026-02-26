from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()  # Initialize the Tavily client

@tool
def search(query: str) -> str:
    """Searches the web for the given query and returns the results."""
    print("Searching for {query}")
    return tavily.search(query=query)  # Use the Tavily client to perform the search

llm = ChatOpenAI()
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from lc2!")
    result = agent.invoke({"messages": HumanMessage(content="Jaka jest pogoda w Rzeszowie?")})
    print(result)

if __name__ == "__main__":
    main()
