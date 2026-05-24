import asyncio

from dotenv import load_dotenv

# Load .env before importing the package — apt_search.tools reads
# TAVILY_API_KEY at import time.
load_dotenv()

from apt_search.agent import agent
from apt_search.cli import chat_loop


def main() -> None:
    try:
        asyncio.run(chat_loop(agent))
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
