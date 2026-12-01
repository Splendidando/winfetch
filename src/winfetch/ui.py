from rich.console import Console
from rich.table import Table


def render(logo: str, info_lines: list[str]) -> None:
    console = Console()

    grid = Table.grid(padding=(0, 3))
    grid.add_column()
    grid.add_column()

    info_block = "\n".join(info_lines)
    grid.add_row(f"[cyan]{logo}[/cyan]", info_block)

    console.print(grid)
