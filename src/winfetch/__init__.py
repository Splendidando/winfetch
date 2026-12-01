from .art import WIN10_LOGO
from .modules import battery, cpu, disk, gpu, host, os, ram, uptime, user_host
from .ui import render


def main() -> None:
    header = user_host.get_user_host()
    separator = "-" * len(header)
    battery_info = battery.get_battery()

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
        "",
        f"[bold cyan]Disk:[/bold cyan] {disk.get_disk()}",
        f"[bold cyan]Battery:[/bold cyan] {battery_info}",
    ]

    render(WIN10_LOGO, info)
