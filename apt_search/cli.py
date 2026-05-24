import asyncio
from typing import Any

from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit.styles import Style as PTStyle
from rich.rule import Rule

from .rendering import console, render_banner, render_error
from .streaming import stream_turn

PROMPT_STYLE = PTStyle.from_dict({
    "prompt": "bold ansicyan",
})


async def chat_loop(agent: Any) -> None:
    session: PromptSession[str] = PromptSession(history=InMemoryHistory())
    render_banner()

    thread_counter = 1
    thread_id = f"session-{thread_counter}"

    while True:
        try:
            user_input = (await session.prompt_async([("class:prompt", "you ▸ ")], style=PROMPT_STYLE)).strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]goodbye![/dim]")
            return

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            console.print("[dim]goodbye! good luck with your search.[/dim]")
            return
        if user_input.lower() == "new":
            thread_counter += 1
            thread_id = f"session-{thread_counter}"
            console.print()
            console.print(Rule(f"[dim]new session ({thread_id})[/dim]", style="dim"))
            console.print()
            continue

        console.print()
        try:
            await stream_turn(agent, user_input, thread_id)
        except (KeyboardInterrupt, asyncio.CancelledError):
            console.print("\n[yellow]· interrupted ·[/yellow]\n")
        except Exception as exc:
            # Last-resort net so the REPL never dies on a single bad turn.
            # stream_turn already handles its own errors; anything reaching
            # here is unexpected (e.g. a render bug).
            render_error(
                f"unexpected error ({type(exc).__name__})",
                str(exc) or "(no message)",
                hint="the session is still alive — try another message.",
            )
