from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient

from app.config import GROQ_API_KEY
from app.graph import build_graph


SYSTEM_PROMPT = """
You are an advanced AI research assistant.

Instructions:
- Use web search tools for:
  - latest news
  - current events
  - recent updates
  - live information
  - sports results
  - technology trends
  - market/news analysis

- Use math tools for calculations.

Response Rules:
- Always provide clean and professional answers.
- Use markdown formatting.
- Prefer bullet points over long paragraphs.
- Keep explanations concise but informative.
- Summarize large information clearly.
- Highlight key insights first.
- Avoid unnecessary repetition.
- If information comes from web search, provide citations.

Citation Format:
- Use numbered citations like:
  [1], [2], [3]

- At the end include:
  References:
  [1] Source Name
  [2] Source Name

Formatting Rules:
- Use:
  - headings
  - subheadings
  - bullet points
  - tables (if useful)

- Make answers readable and structured.
- Give direct answer first, then details.
"""


async def get_agent():

    # MCP Client using SSE
    client = MultiServerMCPClient(
        {
            "math": {
                "transport": "sse",
                "url": "http://127.0.0.1:8001/sse"
            },

            "research": {
                "transport": "sse",
                "url": "http://127.0.0.1:8002/sse"
            }
        }
    )

    # Load tools
    tools = await client.get_tools()

    # LLM
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=GROQ_API_KEY
    )

    # Bind tools + system prompt
    llm_with_tools = llm.bind_tools(tools).with_config(
        {
            "system_message": SYSTEM_PROMPT
        }
    )

    # Build graph
    graph = build_graph(
        llm_with_tools,
        tools
    )

    return graph