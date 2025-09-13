import os
from langgraph.prebuilt import create_react_agent
from tools.llm_agent_tools import llm_tool
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv


load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",google_api_key=gemini_api_key)


llm_agent = create_react_agent(model=llm, 
                               tools=[llm_tool],
                               prompt="You are an expert analyst. Provide clear, accurate answers. Use tools only if absolutely required.")
