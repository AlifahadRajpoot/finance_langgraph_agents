import os
from langchain_core.tools import tool
from typing import Annotated
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",google_api_key=gemini_api_key)

@tool
def llm_tool(query:Annotated[str,"User's query for reasoning or explanation."]):
    """
    A reasoning and explanation tool.
    Use this tool when you want the LLM to directly answer user questions
    without involving external APIs or file operations.
    """
    try:
        result = llm.invoke(query)
        return result.content
    except Exception as e:
        return f"Error: {e}"