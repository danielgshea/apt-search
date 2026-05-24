from pathlib import Path

from deepagents import create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend
from langgraph.checkpoint.memory import MemorySaver

from .prompts import SYSTEM_PROMPT
from .tools import internet_search

# Project root — the directory above this package, which holds skills/ and
# is the working root for the agent's filesystem backend.
ROOT_DIR = str(Path(__file__).resolve().parent.parent)

checkpointer = MemorySaver()
backend = FilesystemBackend(root_dir=ROOT_DIR)

agent = create_deep_agent(
    model="anthropic:claude-sonnet-4-6",
    tools=[internet_search],
    system_prompt=SYSTEM_PROMPT,
    backend=backend,
    skills=[str(Path(ROOT_DIR) / "skills")],
    checkpointer=checkpointer,
    name="apt-search-agent",
)
