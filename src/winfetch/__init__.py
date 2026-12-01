from .art import WIN10_LOGO
from .modules import cpu, gpu, host, os, ram, uptime, user_host
from .ui import render


def main() -> None:
    header = user_host.get_user_host()
    separator = "-" * len(header)

    info = [
        f"[bold cyan]{header}[/bold cyan]",
        separator,
        f"[bold cyan]OS:[/bold cyan] {os.get_os()}",
        f"[bold cyan]Host:[/bold cyan] {host.get_host()}",
        f"[bold cyan]Uptime:[/bold cyan] {uptime.get_uptime()}",
        "",
        f"[bold cyan]CPU:[/bold cyan] {cpu.get_cpu()}",
        f"[bold cyan]GPU:[/bold cyan] {', '.join(gpu.get_gpus())}",
        f"[bold cyan]Memory:[/bold cyan] {ram.get_ram()}",
    ]

    render(WIN10_LOGO, info)
