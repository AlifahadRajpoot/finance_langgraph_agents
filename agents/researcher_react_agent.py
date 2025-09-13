import os
from langgraph.prebuilt import create_react_agent
from tools.researcher_agent_tools import tavily_tool
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv


load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",google_api_key=gemini_api_key)


researcher_agent = create_react_agent(model=llm, 
                                      tools=[tavily_tool],
                                      prompt="You are a research assistant. Use web search to gather reliable, up-to-date information.")
