import os
from typing import Literal

from tavily import TavilyClient

_tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])


def internet_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = False,
) -> dict:
    """Run a web search using Tavily. Use this to find apartment listings,
    neighborhood information, rental market data, commute times, and any
    other real-time information needed for apartment research in NYC."""
    try:
        return _tavily_client.search(
            query,
            max_results=max_results,
            include_raw_content=include_raw_content,
            topic=topic,
        )
    except Exception as exc:
        # Return the error to the model rather than raising — that way the
        # agent can adapt (retry with a different query, skip this search,
        # or present findings it already has) instead of aborting the graph.
        return {
            "error": f"{type(exc).__name__}: {exc}",
            "query": query,
            "results": [],
        }
