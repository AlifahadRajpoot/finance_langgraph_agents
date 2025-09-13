import os
from langgraph.prebuilt import create_react_agent
from tools.code_agent_tools import python_repl_tool
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv


load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",google_api_key=gemini_api_key)



code_agent = create_react_agent(model=llm,
                                tools=[python_repl_tool],
                                prompt="You are a coding assistant. Run Python safely for data analysis, CSVs, and plots.")
