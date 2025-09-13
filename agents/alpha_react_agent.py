import os
from langgraph.prebuilt import create_react_agent
from tools.alpha_agent_tools import alpha_vantage_tool
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv


load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",google_api_key=gemini_api_key)

alpha_vantage_agent = create_react_agent(model=llm,    
                                         tools=[alpha_vantage_tool],
                                         prompt="You are a financial data assistant. Fetch Natural Gas data via Alpha Vantage.")
