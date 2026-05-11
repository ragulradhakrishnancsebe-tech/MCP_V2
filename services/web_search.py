from tavily import TavilyClient

from app.config import TAVILY_API_KEY


class WebSearchService:

    def __init__(self):

        self.tavily = (
            TavilyClient(api_key=TAVILY_API_KEY)
            if TAVILY_API_KEY
            else None
        )

    def search(self, user_query: str) -> str:

        try:

            if not self.tavily:
                return "Search service not configured."

            # Tavily Search
            search_results = self.tavily.search(
                query=user_query,
                max_results=5,
                search_depth="advanced"
            )

            results = search_results.get("results", [])

            if not results:
                return f"No search results found for '{user_query}'."

            combined_text = ""
            reference_links = []

            for i, result in enumerate(results, start=1):

                title = result.get("title", "")
                content = (result.get("content") or "")[:1500]
                url = result.get("url", "")

                combined_text += (
                    f"[{i}] {title}\n"
                    f"{content}\n\n"
                )

                if url:
                    reference_links.append(
                        f"[{i}] {title}: {url}"
                    )

            final_response = combined_text

            if reference_links:

                final_response += "\n---\nReferences:\n"

                for link in reference_links:
                    final_response += f"{link}\n"

            return final_response

        except Exception as e:

            return f"Web search error: {str(e)}"