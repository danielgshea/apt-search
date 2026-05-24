import asyncio
from typing import Any

from langgraph.errors import GraphRecursionError
from rich.live import Live
from rich.markdown import Markdown

from .rendering import (
    console,
    extract_text,
    render_error,
    render_tool_call,
    render_tool_result,
)

# Deep-research turns can issue many parallel internet_search calls across
# several model→tools cycles. The default of 25 trips the recursion limit
# before the agent decides to stop.
RECURSION_LIMIT = 100


async def stream_turn(agent: Any, user_input: str, thread_id: str) -> None:
    """Run one agent turn and surface tokens, tool calls, and sub-agents live."""
    config = {
        "configurable": {"thread_id": thread_id},
        "recursion_limit": RECURSION_LIMIT,
    }
    payload = {"messages": [{"role": "user", "content": user_input}]}

    live: Live | None = None
    current_text = ""
    pending_tool_names: dict[str, str] = {}

    def _close_live() -> None:
        nonlocal live, current_text
        if live is not None:
            live.__exit__(None, None, None)
            live = None
        current_text = ""

    try:
        async for event in agent.astream_events(payload, config=config, version="v2"):
            kind = event["event"]
            name = event.get("name", "")
            run_id = event.get("run_id", "")
            data = event.get("data", {}) or {}

            if kind == "on_chat_model_stream":
                text = extract_text(data.get("chunk"))
                if not text:
                    continue
                if live is None:
                    live = Live(
                        Markdown(""),
                        console=console,
                        refresh_per_second=12,
                        vertical_overflow="visible",
                    )
                    live.__enter__()
                current_text += text
                live.update(Markdown(current_text))

            elif kind == "on_chat_model_end":
                _close_live()

            elif kind == "on_tool_start":
                # If the model produced text before this tool call, finalize it.
                _close_live()
                pending_tool_names[run_id] = name
                tool_input = data.get("input", {})
                if isinstance(tool_input, dict) and "input" in tool_input and len(tool_input) == 1:
                    tool_input = tool_input["input"]
                render_tool_call(name, tool_input)

            elif kind == "on_tool_end":
                tool_name = pending_tool_names.pop(run_id, name)
                render_tool_result(tool_name, data.get("output"))

    except (KeyboardInterrupt, asyncio.CancelledError):
        _close_live()
        console.print("\n[yellow]· interrupted ·[/yellow]\n")
        return
    except GraphRecursionError as exc:
        # Partial output (if any) is preserved via _close_live in the finally
        # block — the user still sees what the agent had streamed so far.
        render_error(
            "agent ran out of steps",
            str(exc),
            hint=f"raise RECURSION_LIMIT (currently {RECURSION_LIMIT}) or "
                 "ask the agent to summarize what it has and stop.",
        )
        return
    except Exception as exc:
        render_error(
            f"{type(exc).__name__}",
            str(exc) or "(no message)",
            hint="the partial response above is what the agent produced "
                 "before the failure. you can try again or rephrase.",
        )
        return
    finally:
        _close_live()

    console.print()
