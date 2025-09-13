import os
from agents_state.graph_state import AgentState,SupervisorState
from langchain_core.messages import HumanMessage
from langgraph.graph import END
from prompts.sys_prompt import system_prompt
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from agents.file_react_agent import file_agent
from agents.llm_react_agent import llm_agent
from agents.code_react_agent import code_agent
from agents.researcher_react_agent import researcher_agent
from agents.alpha_react_agent import alpha_vantage_agent
from agents.gdp_react_agent import gdp_agent

load_dotenv()

gemini_api_key = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",google_api_key=gemini_api_key)



# Nodes:    
def supervisor_node(state:AgentState) -> AgentState:
    """Routes the task to the appropriate worker agent."""
    
    print("---------------------supervisor_node_start----------------------")
    messages = [{"role":"system","content":system_prompt},] + state["messages"]
    response = llm.with_structured_output(SupervisorState).invoke(messages)
    next_ = response["next"]
    if next_ == "FINISH":
        next_ = END
    print(f"Routing to {next_}")
    return {"next": next_}


def file_node(state: AgentState) -> AgentState:
    """
    Node: File Agent
    ----------------
    Purpose:
        Handles all file operations such as reading, writing, and saving content. 
        This node is used whenever the user's query involves file-related tasks 
        (e.g., saving CSV, writing reports, or reading stored files).

    Workflow:
        - Invokes the file_agent to process the file-related request.
        - Captures the latest message from the agent's response.
        - Returns the message back to the supervisor for further routing.

    Args:
        state (AgentState): The current conversation state containing user messages.

    Returns:
        AgentState: Updated state with the latest message from the file agent.
    """
    print("---------------------file_node_start----------------------")
    response = file_agent.invoke(state)
    return {"messages": [HumanMessage(content=response['messages'][-1].content)]}


def llm_node(state: AgentState) -> AgentState:
    """
    Node: General LLM Agent
    ------------------------
    Purpose:
        Handles natural language understanding and general Q&A. 
        This is the default node for answering user queries that do not 
        require specialized tools like coding, research, or data APIs.

    Workflow:
        - Invokes the llm_agent to process general knowledge or reasoning queries.
        - Extracts the latest message from the response.
        - Sends the result back to the supervisor.

    Args:
        state (AgentState): The current conversation state.

    Returns:
        AgentState: Updated state with the LLM agent's response.
    """
    print("---------------------llm_node_start----------------------")
    response = llm_agent.invoke(state)
    return {"messages": [HumanMessage(content=response['messages'][-1].content)]}


def code_node(state: AgentState) -> AgentState:
    """
    Node: Coder Agent
    ------------------
    Purpose:
        Handles programming and computational tasks. This includes:
        - Running Python code for math or logic.
        - Generating and processing CSV files.
        - Creating charts or performing calculations.

    Workflow:
        - Invokes the code_agent to execute code logic.
        - Retrieves the final output (latest message).
        - Returns result back to supervisor.

    Args:
        state (AgentState): The current conversation state.

    Returns:
        AgentState: Updated state with the coder agent's output.
    """
    print("---------------------code_node_start----------------------")
    response = code_agent.invoke(state)
    return {"messages": [HumanMessage(content=response['messages'][-1].content)]}


def researcher_node(state: AgentState) -> AgentState:
    """
    Node: Researcher Agent
    -----------------------
    Purpose:
        Handles tasks that require external or real-time information from the web. 
        Use this when the user’s query involves:
        - Searching for the latest data.
        - Retrieving fresh knowledge unavailable to the base LLM.

    Workflow:
        - Invokes the researcher_agent to perform a web search or query.
        - Extracts the newest message from the response.
        - Returns the result to the supervisor.

    Args:
        state (AgentState): The current conversation state.

    Returns:
        AgentState: Updated state with the researcher's findings.
    """
    print("---------------------researcher_node_start----------------------")
    response = researcher_agent.invoke(state)
    return {"messages": [HumanMessage(content=response['messages'][-1].content)]}


def alpha_vantage_node(state: AgentState) -> AgentState:
    """
    Node: Alpha Vantage Agent
    --------------------------
    Purpose:
        Fetches real-time and historical Natural Gas market data using 
        the Alpha Vantage API. This is used whenever the user asks for 
        market trends, prices, or analysis of natural gas.

    Workflow:
        - Invokes the alpha_vantage_agent to retrieve natural gas data.
        - Captures the agent’s response (latest message).
        - Passes the result to the supervisor for further handling.

    Args:
        state (AgentState): The current conversation state.

    Returns:
        AgentState: Updated state with natural gas market data.
    """
    print("---------------------alpha_vantage_node_start----------------------")
    response = alpha_vantage_agent.invoke(state)
    return {"messages": [HumanMessage(content=response['messages'][-1].content)]}


def gdp_node(state: AgentState) -> AgentState:
    """
    Node: GDP Researcher Agent
    ---------------------------
    Purpose:
        Provides GDP-related data for requested countries. 
        This node is triggered when the user asks for:
        - GDP values.
        - Economic comparisons across countries.
        - Economic growth analysis.

    Workflow:
        - Invokes the gdp_agent to fetch GDP data.
        - Extracts the agent’s final response.
        - Returns the result to the supervisor.

    Args:
        state (AgentState): The current conversation state.

    Returns:
        AgentState: Updated state with GDP data results.
    """
    print("---------------------gdp_node_start----------------------")
    response = gdp_agent.invoke(state)
    return {"messages": [HumanMessage(content=response['messages'][-1].content)]}

