import sqlite3
from rich import box
from rich.console import Console
from rich.table import Table
from rich.text import Text
from rich.panel import Panel
from constants import db_path
from db import search_word

def display_dict () :

    conn = sqlite3.connect(db_path)
    query = "SELECT word, meaning FROM dictionary ORDER BY word"
    res = conn.execute(query).fetchall()
    conn.close()

    console = Console()

    if not res:
        console.print("[yellow]The dictionary is empty.[/yellow]")
        return

    table = Table(
        title="My Dictionary",
        box=box.ROUNDED,
        show_lines=True,
        header_style="bold magenta",
    )
    table.add_column("Word", style="bold green on black", no_wrap=True)
    table.add_column("Meaning")

    for word, meaning in res:
        table.add_row(Text(str(word)), Text(str(meaning)))

    console.print(table)

    return


def display_word (word) :  # this is the word in my dictionary

    definition = search_word(word)

    if definition is None :
        print("Not Present")
        return

    console = Console()

    panel = Panel(
        Text(definition),
        title=Text(f" {word} ", style="bold green on black"),
        title_align="left",
        box=box.ROUNDED,
        border_style="magenta",
        padding=(1, 2),
    )
    console.print(panel)
    
    return