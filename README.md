📊 Finance LangGraph Agents

An AI-powered financial assistant built with LangGraph + FastAPI + Gemini LLM, designed to handle financial queries, execute code, fetch real-time data (Natural Gas & GDP), write files, and search the web.

This project demonstrates how to orchestrate multiple specialized agents (LLM, file writer, coder, researcher, API fetchers) under the supervision of a Supervisor Agent.

🚀 Features

Supervisor Agent:

Breaks down complex user queries into tasks.

Assigns tasks to specialized agents.

Ensures tasks complete in the correct order.

Agents:

🧠 llm (Gemini) → reasoning, answering questions, generating explanations.

📝 file_writer → saves results into .data/ folder (CSV, JSON, TXT, Markdown).

🖥️ coder → executes Python code (math, charts, dataset creation).

🌍 researcher → fetches fresh data from the web.

⛽ alpha_vantage → fetches Natural Gas market data.

📈 gdp_researcher → retrieves GDP data from IMF API.

APIs (FastAPI)

POST /chat/ → send queries and get AI responses.

🛠️ Tech Stack

LangGraph → Multi-agent orchestration

FastAPI → API layer

Gemini LLM (via Google API) → Core reasoning and language model

Alpha Vantage API → Natural Gas market data

IMF API → GDP data

Matplotlib → Charts & plots

Python-dotenv → Env management

📌 Notes

Files are saved automatically in the ./data/ folder.

Gemini is used as the default LLM for reasoning and task breakdown.

Supervisor ensures all multi-step workflows are executed in correct order.