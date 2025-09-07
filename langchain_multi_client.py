import asyncio

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

load_dotenv()

servers = {
    "math": {
        "command": "python",
        "args": [
            "/Users/shubhamthakur/Documents/mcp-servers/mcp-crash-course/servers/math_server.py"
        ],
        "transport": "stdio",
    },
    "weather": {
        "url": "http://127.0.0.1:8000/sse",
        "transport": "sse",
    },
}
llm = ChatOpenAI()


async def main():
    print("Hello from langchain_multi_client!")
    # Fix: MultiServerMCPClient can't be used as a context manager
    client = MultiServerMCPClient(servers)
    tools = await client.get_tools()
    agent = create_react_agent(llm, tools)
    result = await agent.ainvoke({"messages": [HumanMessage(content="What is the weather in Delhi?")]})
    print(result["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())
