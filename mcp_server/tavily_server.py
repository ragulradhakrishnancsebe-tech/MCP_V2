from fastmcp import FastMCP

from services.web_search import WebSearchService

mcp = FastMCP("TavilyServer")

web_search_service = WebSearchService()


@mcp.tool()
def web_search(query: str) -> str:
    """
    Search the web using Tavily AI search.
    """

    return web_search_service.search(query)


if __name__ == "__main__":

    mcp.run(
        transport="sse",
        host="0.0.0.0",
        port=8002
    )