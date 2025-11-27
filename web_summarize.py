#!/usr/bin/env python3

import os
from dotenv import load_dotenv
from scraper import fetch_website_contents
from openai import OpenAI

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich import box

# -----------------------------------------------------------
# INITIAL SETUP
# -----------------------------------------------------------

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise SystemExit("❌ No API key found. Add OPENAI_API_KEY to your .env file.")

openai = OpenAI()
console = Console()

# -----------------------------------------------------------
# PROMPTS
# -----------------------------------------------------------

system_prompt = """
You are a snarky assistant that analyzes the contents of a website
and provides a short, snarky, humorous summary, ignoring navigation text.
Respond in markdown (no code blocks).
"""

user_prompt_prefix = """
Here are the contents of a website.
Provide a short summary of this website.
If it includes news, announcements, or updates, summarize those too.

"""

# -----------------------------------------------------------
# FUNCTIONS
# -----------------------------------------------------------

def messages_for(website_text):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + website_text},
    ]


def summarize(url: str) -> str:
    """Fetch website text, send to GPT, return markdown summary."""
    console.print(f"[bold cyan]🌐 Fetching:[/bold cyan] {url}")

    contents = fetch_website_contents(url)

    console.print("[bold green]🤖 Summarising with OpenAI...[/bold green]")

    response = openai.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages_for(contents),
    )

    return response.choices[0].message.content


def display_summary(url: str):
    """Render the summary beautifully in the terminal using Rich."""
    summary_md = summarize(url)

    panel = Panel(
        Markdown(summary_md),
        title=f"[bold cyan]Summary for {url}[/bold cyan]",
        border_style="bright_magenta",
        padding=(1, 2),
        box=box.ROUNDED,
    )

    console.print(panel)


# -----------------------------------------------------------
# MAIN (FOR CLI EXECUTION)
# -----------------------------------------------------------

if __name__ == "__main__":
    import sys

    if len(sys.argv) == 1:
        console.print(
            "[bold yellow]Usage:[/bold yellow] python web-summarize.py <URL>\n"
        )
        raise SystemExit()

    url = sys.argv[1]
    display_summary(url)
