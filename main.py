from fastapi import FastAPI
from pydantic import BaseModel
import uuid

from agents_graph.graph import workflow  # your LangGraph workflow

# FastAPI app
app = FastAPI(title="Finance LangGraph Agents API")

# Request schema
class ChatRequest(BaseModel):
    query: str

# Health check
@app.get("/")
def health_check():
    return {"status": "ok", "message": "Finance LangGraph Agents API is running 🚀"}

# Chat endpoint
@app.post("/chat/")
def chat(request: ChatRequest):
    # Generate unique thread id for memory
    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    try:
        # Run the LangGraph workflow with user query
        result = workflow.invoke({"query": request.query}, config=config)

        return {
            "thread_id": thread_id,
            "query": request.query,
            "response": result,
        }
    except Exception as e:
        return {"error": str(e)}
    
def start():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000,reload=True)
    
if __name__ == "__main__":
    start()




#                             -______________________________________________________________________

            
# import uuid
# from agents_graph.graph import workflow
    
# config = {"configurable":{"thread_id":str(uuid.uuid4())}}

# def main_loop():
#     """Main interactive loop for user queries."""
#     while True:
#         user_input = input("Enter your query (or type 'exit' to quit): ")
#         if user_input.lower() in ["exit", "quit"]:
#             break

#         for event in workflow.stream(
#             {"messages": [("user", user_input)]},
#             config=config,
#             stream_mode="values"
#         ):
#             if "messages" in event and event["messages"]:
#                 last_msg = event["messages"][-1]
#                 print(f"\nAssistant: {last_msg.content}\n")

# if __name__ == "__main__":
#     main_loop()

