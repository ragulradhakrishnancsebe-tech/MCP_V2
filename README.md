# MCP SSE Research Agent Backend

A production-style AI backend built using:

* FastAPI
* FastMCP
* LangGraph
* LangChain
* Tavily Search
* Groq LLM
* SSE Transport
* Multi MCP Server Architecture

This project demonstrates how to build scalable AI agents using the Model Context Protocol (MCP) with distributed tool servers.

---

# Architecture

```text
FastAPI API
    ↓
LangGraph Agent
    ↓
MultiServerMCPClient
    ↓
 ┌──────────────────────┐
 │ Math MCP Server      │
 └──────────────────────┘
            +
 ┌──────────────────────┐
 │ Tavily MCP Server    │
 └──────────────────────┘
```

---

# Features

* Custom LangGraph workflow
* FastMCP SSE servers
* Multiple MCP server integration
* Tavily web research tool
* Tool calling support
* Professional system prompts
* Structured markdown responses
* Modern scalable architecture
* FastAPI REST API

---

# Project Structure

```text
mcp_sse_project/
│
├── app/
│   ├── agent.py
│   ├── config.py
│   ├── graph.py
│   ├── main.py
│   ├── nodes.py
│   ├── schemas.py
│   └── __init__.py
│
├── mcp_server/
│   ├── math_server.py
│   ├── tavily_server.py
│   └── __init__.py
│
├── services/
│   ├── web_search.py
│   └── __init__.py
│
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone <your_repo_url>
cd mcp_sse_project
```

---

# Create Virtual Environment Using UV

## Install UV

### Windows PowerShell

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify installation:

```bash
uv --version
```

---

## Create Virtual Environment

```bash
uv venv
```

---

## Activate Virtual Environment

### Windows

```powershell
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

# Install Dependencies

```bash
uv pip install -r requirements.txt
```

---

# Environment Variables

Create `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

# Requirements

## requirements.txt

```txt
fastapi
uvicorn
fastmcp
langchain
langgraph
langchain-core
langchain-groq
langchain-mcp-adapters
python-dotenv
sse-starlette
tavily-python
```

---

# Running the Servers

This project uses 3 different servers:

| Server            | Port | Purpose      |
| ----------------- | ---- | ------------ |
| Math MCP Server   | 8001 | Math tools   |
| Tavily MCP Server | 8002 | Web research |
| FastAPI Backend   | 8000 | Main API     |

---

# 1. Start Math MCP Server

Open Terminal 1:

```bash
uv run python -m mcp_server.math_server
```

Server URL:

```text
http://127.0.0.1:8001/sse
```

---

# 2. Start Tavily MCP Server

Open Terminal 2:

```bash
uv run python -m mcp_server.tavily_server
```

Server URL:

```text
http://127.0.0.1:8002/sse
```

---

# 3. Start FastAPI Backend

Open Terminal 3:

```bash
uv run uvicorn app.main:app --reload
```

API URL:

```text
http://127.0.0.1:8000
```

Swagger Docs:

```text
http://127.0.0.1:8000/docs
```

---

# API Example

## POST Request

```http
POST /ask
```

### Request Body

```json
{
  "question": "latest mi vs rcb result"
}
```

---

# Example Response

```json
{
  "question": "latest mi vs rcb result",
  "response": "RCB defeated MI by 2 wickets..."
}
```

---

# How It Works

## Step 1

User sends question to FastAPI.

## Step 2

LangGraph agent analyzes the request.

## Step 3

Agent decides whether to:

* use math tools
* use Tavily web search

## Step 4

MCP server executes tool.

## Step 5

LLM summarizes final answer.

---

# Technologies Used

| Technology | Purpose                |
| ---------- | ---------------------- |
| FastAPI    | REST API               |
| FastMCP    | MCP Tool Servers       |
| LangGraph  | Workflow Orchestration |
| LangChain  | LLM Integration        |
| Tavily     | Web Search             |
| Groq       | LLM Provider           |
| SSE        | MCP Transport          |

---

# Production Upgrade Ideas

* Streaming responses
* Redis memory
* Authentication
* Docker support
* Kubernetes deployment
* Vector database integration
* Browser automation MCP server
* RAG pipeline
* Observability & tracing
* Rate limiting

---


-
