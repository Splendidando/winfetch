import psutil


def get_ram() -> str:
    mem = psutil.virtual_memory()

    total_gb = mem.total / (1024**3)
    used_gb = mem.used / (1024**3)
    percent = mem.percent

    return f"{used_gb:.1f} GiB / {total_gb:.1f} GiB ({percent}%)"
