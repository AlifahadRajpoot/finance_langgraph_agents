from langgraph.graph import MessagesState
from typing import TypedDict,Literal

members = ["llm","file_writer","coder","researcher","alpha_vantage","gdp_researcher"]

#our team superviser is an llm node. it just picks the next agent to process and decides when the work is completed.
options = members + ["FINISH"]


class AgentState(MessagesState):
    """Defines the state of the conversation with routing info."""
    next: str   # The next worker agent to execute
    
class SupervisorState(TypedDict):
    """Determines the next worker to execute (or FINISH)."""
    next: Literal[*options]