import json
from typing import Any

from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.text import Text

console = Console()


def extract_text(chunk: Any) -> str:
    """Pull plain text out of an AIMessageChunk regardless of content shape."""
    content = getattr(chunk, "content", "")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)
        return "".join(parts)
    return ""


def truncate(text: str, limit: int = 600) -> str:
    text = str(text)
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n… ({len(text) - limit} more chars)"


def render_tool_call(tool_name: str, tool_input: Any) -> None:
    is_subagent = tool_name == "task"
    label = "sub-agent" if is_subagent else "tool call"
    border = "magenta" if is_subagent else "yellow"

    if isinstance(tool_input, dict):
        body: Any = Syntax(
            json.dumps(tool_input, indent=2, default=str),
            "json",
            theme="ansi_dark",
            word_wrap=True,
            background_color="default",
        )
    else:
        body = Text(truncate(str(tool_input), 400), overflow="fold")

    console.print(
        Panel(
            body,
            title=f"[bold]{label}[/bold] · [cyan]{tool_name}[/cyan]",
            title_align="left",
            border_style=border,
            padding=(0, 1),
        )
    )


def render_tool_result(tool_name: str, output: Any) -> None:
    if hasattr(output, "content"):
        output = output.content
    if not isinstance(output, str):
        try:
            output = json.dumps(output, indent=2, default=str)
        except Exception:
            output = str(output)

    console.print(
        Panel(
            Text(truncate(output, 600), overflow="fold", style="dim"),
            title=f"[dim]result · [cyan]{tool_name}[/cyan][/dim]",
            title_align="left",
            border_style="green",
            padding=(0, 1),
        )
    )


def render_error(title: str, message: str, hint: str | None = None) -> None:
    body = Text(truncate(message, 800), overflow="fold")
    if hint:
        body.append("\n\n")
        body.append(hint, style="dim italic")
    console.print(
        Panel(
            body,
            title=f"[bold]· {title} ·[/bold]",
            title_align="left",
            border_style="red",
            padding=(0, 1),
        )
    )


def render_banner() -> None:
    console.print()
    console.print(
        Panel(
            Text.from_markup(
                "[bold cyan]NYC Apartment Search Agent[/bold cyan]\n"
                "[dim]Deep Agents · Claude Sonnet 4.6 · Tavily[/dim]\n\n"
                "Tell me about your apartment search and I'll help you find "
                "the perfect place in NYC."
            ),
            border_style="cyan",
            padding=(1, 2),
        )
    )
    console.print(
        "[dim]commands:  [bold]new[/bold] start a fresh session   "
        "[bold]quit[/bold] / [bold]exit[/bold] leave[/dim]\n"
    )
