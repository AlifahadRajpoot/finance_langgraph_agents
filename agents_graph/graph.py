import sqlite3
from langgraph.graph import StateGraph,START
from langgraph.checkpoint.sqlite import SqliteSaver
from agents_state.graph_state import AgentState
from nodes.graph_nodes import (
    supervisor_node,
    llm_node,
    file_node,
    code_node,
    researcher_node,
    alpha_vantage_node,
    gdp_node
)

members = ["llm","file_writer","coder","researcher","alpha_vantage","gdp_researcher"]


conn = sqlite3.connect(database="finance_agents.db",check_same_thread=False)
checkpointer = SqliteSaver(conn=conn)


builder = StateGraph(AgentState)
builder.add_node("supervisor",supervisor_node)
builder.add_node("llm",llm_node)
builder.add_node("file_writer",file_node)
builder.add_node("coder",code_node)
builder.add_node("researcher",researcher_node)
builder.add_node("alpha_vantage",alpha_vantage_node)
builder.add_node("gdp_researcher",gdp_node)

builder.add_edge(START,"supervisor")
for member in members:
    #we want our worker to always report back to the supervisor when it done
    builder.add_edge(member,"supervisor")
     
#the supervisor decides where to route next node based on the "next" field in the state or finishes the graph
builder.add_conditional_edges("supervisor",lambda state:state["next"])

workflow = builder.compile(checkpointer=checkpointer)