import os
from langgraph.prebuilt import create_react_agent
from tools.file_agent_tools import read_tool, write_tool, list_tool
from langchain_google_genai import ChatGoogleGenerativeAI


from dotenv import load_dotenv

load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", google_api_key=gemini_api_key)


file_agent = create_react_agent(
    model=llm,
    tools=[read_tool, write_tool, list_tool],
    prompt=(
        "You are a File Manager Agent. Your responsibilities:\n"
        "- Read, write, and list files only inside the .data folder.\n"
        "- Always confirm file paths before saving.\n"
        "- Save CSVs, reports, and charts exactly as instructed.\n"
        "- Never create imaginary file contents."
    )
)
