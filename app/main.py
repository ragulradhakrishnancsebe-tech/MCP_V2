from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from langchain_core.messages import HumanMessage

from app.schemas import QuestionRequest
from app.agent import get_agent

app = FastAPI()

# ── CORS ─────────────────────────────────────────────────────────────────────
# Allow the Vite dev server (port 5173) and any production origin.
# Tighten allow_origins in production to your actual domain.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vite dev server
        "http://localhost:4173",   # Vite preview
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Agent singleton ───────────────────────────────────────────────────────────
# Build the agent once at startup instead of on every request.
# This avoids re-initialising MCP connections on each call.
_agent = None

@app.on_event("startup")
async def startup():
    global _agent
    _agent = await get_agent()


@app.get("/")
async def root():
    return {"message": "Custom MCP Agent Running"}


@app.post("/ask")
async def ask_question(request: QuestionRequest):
    if _agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialised yet")

    try:
        response = await _agent.ainvoke(
            {
                "messages": [
                    HumanMessage(content=request.question)
                ]
            }
        )

        return {
            "question": request.question,
            "response": response["messages"][-1].content,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))